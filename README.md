# Pirate's Breath — Bedrock Add-on Project

This repository contains the exported source and project references for the Pirate's Breath Minecraft Bedrock add-on.

## Project direction
Expand the existing add-on into a One Piece-inspired open-world action RPG. Use the original Pirate's Breath BP/RP architecture as the exact template to preserve and extend. Blox Fruits is a broad gameplay reference for exploration, island progression, quests, bosses, fruit mastery and combat loops; do not copy its code or proprietary assets.

## Project documents
- `docs/PROJECT_BASELINE.md` — inspected pack structure, versions and source map.
- `docs/SOURCE_EXPORT_RECOVERY_AUDIT.md` — verified 3,400-file text export and extraction instructions.
- `docs/HOTBAR_INVESTIGATION.md` — source-backed skill-item placement diagnosis and proposed safe fix.
- `docs/NEXT_GEN_MASTER_PLAN.md` — next-generation scope and preservation contract.
- `docs/GAMEPLAY_SYSTEM_SPEC.md` — requested gameplay systems.
- `docs/HAKI_PROGRESSION_AND_VISUALS.md` — Haki mechanics, mastery and visual progression.
- `docs/STAT_MASTERY_AND_BUILD_SYSTEM.md` — stat allocation, mastery and builds.
- `docs/VISUAL_REFERENCE_ATLAS.md` — researched static visual references and Bedrock art-direction notes.
- `docs/RESEARCH_REGISTER.md` — current platform, Blox Fruits and One Piece research sources.
- `docs/RADIAL_SELECTOR_DESIGN.md` — radial menu mapping and UI constraints.
- `docs/WORLD_PROGRESSION_BLUEPRINT.md` — sea/island progression route.
- `docs/IMPLEMENTATION_ROADMAP.md` — staged implementation and acceptance gates.
- `docs/AI_STUDIO_HANDOFF.md` — instructions for later Google AI Studio work.
- `docs/TOOLS.md` — development and validation tools.
- `tools/extract_source_parts.py` — reconstructs the code-only BP/RP workspace from the nine source chunks.

## Source-pack note
The nine `SOURCE_PART_*.txt` files contain all 3,400 indexed text/code exports. A repository audit on 29 November 2026 found 3,400 unique headers, zero duplicates and zero unindexed entries. `tools/extract_source_parts.py` rebuilds these files into a code-only BP/RP workspace. Binary assets are indexed in `FILE_INDEX.csv` but are not embedded in the text exports; the original complete BP/RP archives are not present in this repository. The extracted workspace is not installable until those binary assets are restored. See `docs/SOURCE_EXPORT_RECOVERY_AUDIT.md`.

## Preservation rules
Keep the existing `op_asa:` namespace, fruit identifiers, player properties, scoreboards, tags and working systems stable. Read the implementation before changing it. Do not mark work complete without static validation and target-client testing.
