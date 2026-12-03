# Pirate's Breath — Minecraft Bedrock Edition Add-on

## For AI Assistants (ChatGPT, Claude, Gemini, Grok, etc.)

**Read `AGENTS.md` first before doing any work.** Follow its mandatory reading order and official priority list. Do not begin implementing new fruits or other feature code until the hotbar / fruit ability visibility issue has been properly understood and its root cause documented.

This repository is for a **Minecraft Bedrock Edition** add-on. Java Edition mod loaders and APIs are out of scope. Preserve the existing `op_asa:` namespace, IDs, player properties, scoreboards, tags and working systems.

## Project overview

Pirate's Breath is being expanded into an original One Piece-inspired open-world action RPG. Blox Fruits is a broad gameplay-loop reference only; do not copy its code or proprietary assets.

## Start here — project documents

- [AI working rules](AGENTS.md)
- [Project baseline](docs/PROJECT_BASELINE.md)
- [Gameplay system specification](docs/GAMEPLAY_SYSTEM_SPEC.md)
- [Implementation roadmap](docs/IMPLEMENTATION_ROADMAP.md)
- [Known issues and investigation queue](docs/KNOWN_ISSUES.md)
- [Current task checklist](docs/CURRENT_TASKS.md)
- [Work status](docs/WORK_STATUS.md)
- [Radial selector design](docs/RADIAL_SELECTOR_DESIGN.md)
- [World progression blueprint](docs/WORLD_PROGRESSION_BLUEPRINT.md)
- [Google AI Studio handoff](docs/AI_STUDIO_HANDOFF.md)
- [Development tools](docs/TOOLS.md)
- [Contribution and AI workflow](CONTRIBUTING.md)

## Open the project in GitHub Codespaces

1. Open this repository on GitHub.
2. Select the green **Code** button.
3. Open the **Codespaces** tab.
4. Select **Create codespace on main** (or choose the intended development branch if you are continuing staged work).

Codespaces provides a browser-based development environment. It does not replace testing the add-on in the target Minecraft Bedrock client.

## Source-pack and asset note

`SOURCE_PART_01.txt` through `SOURCE_PART_09.txt` are large **text exports** of source content, not installable Behavior Pack or Resource Pack folders. Binary assets (including textures, models, sounds and other binary resources) are indexed in `FILE_INDEX.csv` but are not embedded in those text exports. Obtain binary assets from the original clean Behavior Pack and Resource Pack archives. Do not fabricate missing binary files from the text exports.

## Project preservation rules

Keep the existing `op_asa:` namespace, fruit identifiers, player properties, scoreboards, tags and working systems stable. Read the implementation before changing it. Do not overwrite player inventory blindly. Do not claim completion without static validation and target-client testing evidence.
