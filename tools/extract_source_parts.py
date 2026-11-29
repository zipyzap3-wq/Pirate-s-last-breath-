#!/usr/bin/env python3
"""Rebuild the text/code portion of Pirate's Breath from SOURCE_PART_*.txt.

Binary files are intentionally absent from the text export. This tool creates a
code-only workspace; it does not create an installable add-on.
"""
import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

HEADER_RE = re.compile(
    r"\n={10,}\r?\nFILE: (?P<header>[^\r\n]+)\r?\n={10,}\r?\n"
)
PART_RE = re.compile(r"^SOURCE_PART_(\d+)\.txt$")


@dataclass(frozen=True)
class ExportedFile:
    archive: str
    internal_path: str
    content: str
    source_part: str


def read_index(index_path: Path) -> dict[tuple[str, str], dict[str, str]]:
    with index_path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        required = {"archive", "internal_path", "text_exported"}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError(f"FILE_INDEX.csv must contain columns: {sorted(required)}")
        return {
            (row["archive"], row["internal_path"]): row
            for row in rows
            if row["text_exported"].strip().lower() == "true"
        }


def read_parts(source_dir: Path, expected: dict) -> list[ExportedFile]:
    part_paths = sorted(
        (p for p in source_dir.glob("SOURCE_PART_*.txt") if PART_RE.match(p.name)),
        key=lambda p: int(PART_RE.match(p.name).group(1)),
    )
    if not part_paths:
        raise FileNotFoundError(f"No SOURCE_PART_*.txt files found in {source_dir}")

    exported: list[ExportedFile] = []
    seen: set[tuple[str, str]] = set()

    for part_path in part_paths:
        source = part_path.read_text(encoding="utf-8-sig")
        matches = list(HEADER_RE.finditer(source))
        for index, match in enumerate(matches):
            header = match.group("header")
            if " :: " not in header:
                raise ValueError(f"Malformed file header in {part_path.name}: {header}")
            archive, internal_path = header.split(" :: ", 1)
            key = (archive, internal_path)
            if key not in expected:
                raise ValueError(f"Source entry is not marked text_exported in FILE_INDEX.csv: {key}")
            if key in seen:
                raise ValueError(f"Duplicate source entry: {key}")
            next_start = matches[index + 1].start() if index + 1 < len(matches) else len(source)
            content = source[match.end():next_start]
            exported.append(ExportedFile(archive, internal_path, content, part_path.name))
            seen.add(key)

    missing = set(expected) - seen
    if missing:
        sample = sorted(missing)[:10]
        raise ValueError(f"{len(missing)} indexed text files are missing from source parts; examples: {sample}")
    if len(seen) != len(expected):
        raise ValueError(f"Index/source count mismatch: {len(expected)} indexed, {len(seen)} extracted")
    return exported


def destination_for(output_root: Path, entry: ExportedFile) -> Path:
    archive_name = Path(entry.archive).name
    pack_name = Path(archive_name).stem
    if pack_name.endswith("_BP"):
        pack_group = "behavior_packs"
    elif pack_name.endswith("_RP"):
        pack_group = "resource_packs"
    else:
        raise ValueError(f"Unrecognized pack archive suffix: {entry.archive}")

    internal = PurePosixPath(entry.internal_path)
    if internal.is_absolute() or ".." in internal.parts:
        raise ValueError(f"Unsafe internal path: {entry.internal_path}")
    if not internal.parts or internal.parts[0] != pack_name:
        raise ValueError(
            f"Internal path root {internal.parts[0] if internal.parts else '<empty>'!r} "
            f"does not match archive {pack_name!r}"
        )
    relative = PurePosixPath(*internal.parts[1:])
    if not relative.parts:
        raise ValueError(f"Internal path does not name a file: {entry.internal_path}")
    return output_root / pack_group / pack_name / Path(*relative.parts)


def extract(source_dir: Path, index_path: Path, output_root: Path, overwrite: bool = False) -> dict:
    expected = read_index(index_path)
    entries = read_parts(source_dir, expected)
    destinations = [(entry, destination_for(output_root, entry)) for entry in entries]

    existing = [str(path) for _, path in destinations if path.exists()]
    if existing and not overwrite:
        raise FileExistsError(
            f"{len(existing)} output files already exist. Choose a fresh --output directory "
            "or pass --overwrite."
        )

    for entry, destination in destinations:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(entry.content, encoding="utf-8")

    return {
        "indexed_text_files": len(expected),
        "extracted_files": len(entries),
        "behavior_pack_files": sum(Path(e.archive).stem.endswith("_BP") for e in entries),
        "resource_pack_files": sum(Path(e.archive).stem.endswith("_RP") for e in entries),
        "binary_assets_included": False,
        "output": str(output_root.resolve()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=Path("."))
    parser.add_argument("--index", type=Path, default=Path("FILE_INDEX.csv"))
    parser.add_argument("--output", type=Path, default=Path("build/source_export"))
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    try:
        report = extract(args.source_dir, args.index, args.output, args.overwrite)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(
        f"Extracted {report['extracted_files']} text/code files "
        f"({report['behavior_pack_files']} BP, {report['resource_pack_files']} RP)."
    )
    print("Binary assets included: no. This output is not an installable add-on.")
    print(f"Output: {report['output']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
