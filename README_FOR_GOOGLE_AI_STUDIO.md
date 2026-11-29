# Pirate's Breath — Google AI Studio Project Handoff

The current implementation baseline is the recovered complete Pirate's Breath 76.1.2 source archive. The saved project Library contains the source ZIP and repaired MCAddon, including binary assets. The 76.1.3 overlay and its changes are documented in docs/IMPLEMENTATION_OVERLAY.md and docs/BUILD_76_1_3_CHANGELOG.md.

## Read these first

1. README.md
2. docs/BASELINE_76_1_2_RECOVERY.md
3. docs/BUILD_76_1_3_CHANGELOG.md
4. docs/GAMEPLAY_SYSTEM_SPEC.md
5. docs/NEXT_GEN_MASTER_PLAN.md
6. docs/IMPLEMENTATION_ROADMAP.md
7. docs/AI_STUDIO_HANDOFF.md

## Source files

- SOURCE_PART_01.txt through SOURCE_PART_09.txt: 3,400 text/code files with explicit source-path headers.
- FILE_INDEX.csv: inventory of 4,633 original pack files.
- Saved Library source ZIP: complete 4,697-file BP/RP source including binary assets.
- The 76.1.3 development build contains the reviewed code overlay and retains original BP/RP assets.

## Preservation rules

- Bedrock Edition only; target Minecraft Bedrock 26.30 on Android for this compatibility pass.
- Preserve original BP/RP UUIDs, op_asa: namespace, fruit IDs, player properties, scoreboards, tags and existing player save data.
- Preserve the source API baseline unless a separate migration is planned and tested.
- Do not replace the add-on wholesale.
- Read source and callers before editing.
- Never overwrite inventory blindly or lose player items.
- Keep the old status menu available until the radial selector has full feature parity.
- Implement cross-pack features fully; do not call a fruit complete because one script was added.
- Run static audit, Creator Tools validation, package checks and target-client tests.
- Report exact files changed, validation results and actual in-game tests. Static checks are not runtime proof.

## Current implementation

The 76.1.3 test build expands Gasu, Mero, Kage and Thunderbird with distinct attacks, fields, control effects and transformation mechanics. It also reserves hotbar slot 8 for the Status/Haki menu and prevents skill items or respawn restoration from overwriting player items.

## Remaining work

Complete Haki progression/visuals, a mobile-first radial selector, stat allocation/mastery, fighting-style expansion and broader RPG/world progression. Test the current build in Bedrock 26.30 on Android before expanding the feature set.
