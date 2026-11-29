# Pirate's Breath — Bedrock Add-on Project

This repository contains the source export, development tools and specifications for the Pirate's Breath Minecraft Bedrock add-on.

## Current development baseline

The complete repaired 76.1.2 BP/RP source archive was recovered from the saved project Library. The 76.1.3 development overlay expands the four existing fruit prototypes and fixes hotbar/status-slot item preservation. See docs/BASELINE_76_1_2_RECOVERY.md, docs/IMPLEMENTATION_OVERLAY.md and docs/BUILD_76_1_3_CHANGELOG.md.

## Project documents

- docs/BASELINE_76_1_2_RECOVERY.md — recovered complete BP/RP source and independent audit.
- docs/BUILD_76_1_3_CHANGELOG.md — changes and validation for the 76.1.3 test build.
- docs/IMPLEMENTATION_OVERLAY.md — how to rebuild and apply the reviewed overlay.
- docs/SOURCE_EXPORT_RECOVERY_AUDIT.md — verified 3,400-file GitHub text export.
- docs/HOTBAR_INVESTIGATION.md — source-backed hotbar diagnosis and safe placement fix.
- docs/NEXT_GEN_MASTER_PLAN.md — next-generation scope and preservation contract.
- docs/GAMEPLAY_SYSTEM_SPEC.md — requested gameplay systems.
- docs/HAKI_PROGRESSION_AND_VISUALS.md — Haki mechanics, mastery and visual progression.
- docs/STAT_MASTERY_AND_BUILD_SYSTEM.md — stat allocation, mastery and builds.
- docs/VISUAL_REFERENCE_ATLAS.md — visual references and Bedrock art-direction notes.
- docs/RESEARCH_REGISTER.md — platform, Blox Fruits and One Piece research sources.
- docs/RADIAL_SELECTOR_DESIGN.md — radial menu mapping and UI constraints.
- docs/WORLD_PROGRESSION_BLUEPRINT.md — sea/island progression route.
- docs/IMPLEMENTATION_ROADMAP.md — staged implementation and acceptance gates.
- docs/AI_STUDIO_HANDOFF.md — Google AI Studio handoff rules.
- docs/TOOLS.md — development and validation tools.

## Source exports

The nine SOURCE_PART_*.txt files contain 3,400 indexed text/code exports. The complete 76.1.2 source archive is separately available in the saved project Library and contains all 4,697 BP/RP files, including binary assets. The GitHub text chunks alone are not installable.

## Development tools

- tools/extract_source_parts.py — rebuilds the code-only workspace from GitHub source chunks.
- tools/apply_source_overlay.py — copies reviewed code overlays and applies source patches.
- tools/package_mcaddon.py — packages a workspace as separate BP/RP MCpacks, combined MCAddon and source ZIP.
- tools/expansion_contract_audit.py — checks Creative item registration, identifiers, icons and custom components.
- .github/workflows/validate-source-export.yml — runs source extraction, overlay, unit and static checks.

## Preservation rules

Keep the existing op_asa: namespace, fruit identifiers, pack UUIDs, player properties, scoreboards, tags and working systems stable. Read affected source and callers before changing them. Never clear or overwrite player inventory to force a hotbar layout. Do not claim runtime completion without target-client testing.
