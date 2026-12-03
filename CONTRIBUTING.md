# Contributing to Pirate's Breath

Pirate's Breath is a **Minecraft Bedrock Edition** add-on project. Contributions must extend the existing implementation without damaging working systems.

## Required AI / contributor workflow

1. Read [AGENTS.md](AGENTS.md) before doing any work.
2. Follow the mandatory reading order and official priority list in `AGENTS.md`.
3. Read the relevant source files before editing them.
4. Diagnose the hotbar / fruit ability visibility issue before implementing new fruits.
5. Make small, focused, reversible changes. Preserve the `op_asa:` namespace, fruit IDs, player properties, scoreboards, tags and existing menu behavior.
6. Never overwrite player inventory blindly.
7. Run the available validation tools when their required extracted pack folders are present:
   - `python tools/bedrock_audit.py --project .`
   - `python tools/package_addon.py --project .`
8. Report exactly which files changed, why they changed, which tools ran, validation results and any untested behavior.
9. Never claim in-game completion without testing evidence from the target Minecraft Bedrock client.

## Source exports and binary assets

The root `SOURCE_PART_01.txt` through `SOURCE_PART_09.txt` files are text exports, not extracted pack directories or installable packs. Binary assets must come from the original clean Behavior Pack and Resource Pack archives. See [README.md](README.md) and [docs/PROJECT_BASELINE.md](docs/PROJECT_BASELINE.md).

## Work tracking

Use [docs/CURRENT_TASKS.md](docs/CURRENT_TASKS.md) and the GitHub Issues to track work. Update [docs/WORK_STATUS.md](docs/WORK_STATUS.md) with evidence and limitations. Do not silently change project scope or mark tasks complete without verification.
