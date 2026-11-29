#!/usr/bin/env python3
"""Package a validated extracted Pirate's Breath workspace as BP, RP and MCAddon."""
import argparse
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path


def strip_jsonc(source: str) -> str:
    out = []
    i = 0
    quote = None
    escaped = False
    while i < len(source):
        char = source[i]
        nxt = source[i + 1] if i + 1 < len(source) else ""
        if quote:
            out.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
            i += 1
        elif char in ('"', "'"):
            quote = char
            out.append(char)
            i += 1
        elif char == "/" and nxt == "/":
            i += 2
            while i < len(source) and source[i] not in "\r\n":
                i += 1
        elif char == "/" and nxt == "*":
            i += 2
            while i + 1 < len(source) and source[i:i + 2] != "*/":
                i += 1
            i = min(len(source), i + 2)
        else:
            out.append(char)
            i += 1

    source = "".join(out)
    out = []
    i = 0
    quote = None
    escaped = False
    while i < len(source):
        char = source[i]
        if quote:
            out.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
            i += 1
        elif char in ('"', "'"):
            quote = char
            out.append(char)
            i += 1
        elif char == ",":
            look = i + 1
            while look < len(source) and source[look].isspace():
                look += 1
            if look < len(source) and source[look] in "}]":
                i += 1
            else:
                out.append(char)
                i += 1
        else:
            out.append(char)
            i += 1
    return "".join(out)


def load_manifest(path: Path) -> dict:
    return json.loads(strip_jsonc(path.read_text(encoding="utf-8-sig")))


def update_manifest_version(path: Path, version: tuple[int, int, int]) -> dict:
    source = path.read_text(encoding="utf-8-sig")
    version_text = f"[{version[0]}, {version[1]}, {version[2]}]"
    updated, count = re.subn(
        r'("version"\s*:\s*)\[\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\]',
        lambda match: match.group(1) + version_text,
        source
    )
    if count == 0:
        raise ValueError(f"No version arrays found in {path}")
    path.write_text(updated, encoding="utf-8")
    return load_manifest(path)


def zip_directory(source: Path, destination: Path) -> int:
    count = 0
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(source).as_posix())
                count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, default=Path("build/source_export"))
    parser.add_argument("--output-dir", type=Path, default=Path("dist"))
    parser.add_argument("--version", default="76.1.3")
    args = parser.parse_args()

    try:
        version = tuple(int(part) for part in args.version.split("."))
        if len(version) != 3 or any(part < 0 for part in version):
            raise ValueError
    except ValueError:
        print("ERROR: version must be three non-negative integers, e.g. 76.1.3", file=sys.stderr)
        return 1

    workspace = args.workspace.resolve()
    output_dir = args.output_dir.resolve()
    bp = workspace / "behavior_packs" / "Pirate's_Breath_BP"
    rp = workspace / "resource_packs" / "Pirate's_Breath_RP"
    if not (bp / "manifest.json").is_file() or not (rp / "manifest.json").is_file():
        print("ERROR: workspace must contain both pack roots and root manifests.", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pirates-breath-build-") as temp_name:
        staging = Path(temp_name)
        staged_bp = staging / "Behavior_Pack"
        staged_rp = staging / "Resource_Pack"
        shutil.copytree(bp, staged_bp)
        shutil.copytree(rp, staged_rp)

        bp_manifest = update_manifest_version(staged_bp / "manifest.json", version)
        rp_manifest = update_manifest_version(staged_rp / "manifest.json", version)
        rp_uuid = rp_manifest["header"]["uuid"]
        if not any(
            dependency.get("uuid") == rp_uuid and dependency.get("version") == list(version)
            for dependency in bp_manifest.get("dependencies", [])
        ):
            raise ValueError("BP manifest does not depend on the matching RP UUID/version.")

        version_label = "_".join(str(part) for part in version)
        bp_pack = output_dir / f"Pirates_Breath_{version_label}_BP.mcpack"
        rp_pack = output_dir / f"Pirates_Breath_{version_label}_RP.mcpack"
        addon = output_dir / f"Pirates_Breath_{version_label}.mcaddon"
        source_zip = output_dir / f"Pirates_Breath_{version_label}_Source.zip"

        bp_count = zip_directory(staged_bp, bp_pack)
        rp_count = zip_directory(staged_rp, rp_pack)
        with zipfile.ZipFile(addon, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            archive.write(bp_pack, bp_pack.name)
            archive.write(rp_pack, rp_pack.name)
        with zipfile.ZipFile(source_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for root_name, source_root in (("Behavior_Pack", staged_bp), ("Resource_Pack", staged_rp)):
                for path in sorted(source_root.rglob("*")):
                    if path.is_file():
                        archive.write(path, (Path(root_name) / path.relative_to(source_root)).as_posix())

    for path in (bp_pack, rp_pack, addon, source_zip):
        with zipfile.ZipFile(path) as archive:
            bad = archive.testzip()
            if bad:
                raise ValueError(f"CRC failure in {path.name}: {bad}")

    with zipfile.ZipFile(addon) as archive:
        if sorted(archive.namelist()) != sorted([bp_pack.name, rp_pack.name]):
            raise ValueError("MCAddon must contain exactly the BP and RP mcpack files.")

    print(f"Built version {args.version}")
    print(f"BP files: {bp_count} -> {bp_pack}")
    print(f"RP files: {rp_count} -> {rp_pack}")
    print(f"MCAddon: {addon}")
    print(f"Source ZIP: {source_zip}")
    print("Archive CRC and BP/RP manifest dependency checks passed.")
    print("This is a packaged test build; Minecraft runtime certification still requires in-game testing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
