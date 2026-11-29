#!/usr/bin/env python3
"""Apply the reviewed source overlay to an extracted BP/RP workspace."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

PACK_MAP = {
    "Behavior_Pack": Path("behavior_packs") / "Pirate's_Breath_BP",
    "Resource_Pack": Path("resource_packs") / "Pirate's_Breath_RP",
}


def run_git_apply(repo_root: Path, workspace_rel: Path, patch: Path) -> str:
    command = ["git", "apply", "--ignore-whitespace", f"--directory={workspace_rel.as_posix()}"]
    relative_patch = str(patch.relative_to(repo_root))
    check = subprocess.run(
        command + ["--check", relative_patch],
        cwd=repo_root, capture_output=True, text=True
    )
    if check.returncode == 0:
        apply = subprocess.run(
            command + [relative_patch],
            cwd=repo_root, capture_output=True, text=True
        )
        if apply.returncode != 0:
            raise RuntimeError(apply.stderr or apply.stdout)
        return "applied"

    reverse = subprocess.run(
        command + ["--reverse", "--check", relative_patch],
        cwd=repo_root, capture_output=True, text=True
    )
    if reverse.returncode == 0:
        return "already applied"
    raise RuntimeError(check.stderr or check.stdout or f"Cannot apply {patch.name}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, default=Path("build/source_export"))
    parser.add_argument("--overlay", type=Path, default=Path("implementation_overlay"))
    parser.add_argument("--patches", type=Path, default=Path("patches"))
    args = parser.parse_args()

    repo_root = Path.cwd().resolve()
    workspace_rel = args.workspace
    if workspace_rel.is_absolute():
        try:
            workspace_rel = workspace_rel.resolve().relative_to(repo_root)
        except ValueError:
            print("ERROR: workspace must be inside the repository.", file=sys.stderr)
            return 1

    workspace = repo_root / workspace_rel
    overlay = (repo_root / args.overlay).resolve()
    patch_dir = (repo_root / args.patches).resolve()

    if not workspace.is_dir():
        print(f"ERROR: workspace does not exist: {workspace}", file=sys.stderr)
        return 1
    if not overlay.is_dir():
        print(f"ERROR: overlay does not exist: {overlay}", file=sys.stderr)
        return 1

    copied = 0
    for overlay_pack, target_pack in PACK_MAP.items():
        source_root = overlay / overlay_pack
        target_root = workspace / target_pack
        if not source_root.exists():
            continue
        if not target_root.is_dir():
            print(f"ERROR: target pack does not exist: {target_root}", file=sys.stderr)
            return 1
        for source_file in source_root.rglob("*"):
            if not source_file.is_file():
                continue
            relative = source_file.relative_to(source_root)
            destination = target_root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, destination)
            copied += 1

    patch_results = []
    try:
        for patch in sorted(patch_dir.glob("*.patch")):
            patch_results.append((patch.name, run_git_apply(repo_root, workspace_rel, patch)))
    except (OSError, RuntimeError) as error:
        print(f"ERROR applying patch: {error}", file=sys.stderr)
        return 1

    print(f"Copied {copied} reviewed overlay files.")
    for name, status in patch_results:
        print(f"{name}: {status}")
    print("Overlay applied. Run static checks before packaging.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
