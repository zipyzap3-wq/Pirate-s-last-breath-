# Work Status — 29 November 2026

## Baseline already completed (from the prior verified workspace)
- Recovered the original uploaded MCAddon and saved clean BP/RP packages.
- Extracted all 4,633 BP/RP files into a normalized development workspace.
- Confirmed BP/RP manifests and dependency UUID relationship.
- Parsed 3,277 JSON/JSONC files successfully.
- Scanned 80 JavaScript files; no unresolved relative imports were found.
- Created local audit and packaging tools.
- Built a fresh MCAddon with two nested .mcpack files at the root, plus separate BP and RP .mcpack outputs.
- Added project baseline, gameplay spec, roadmap, known issues, tool list and Google AI Studio handoff/brief.

## Work completed in this branch today
- Created isolated branch `next-gen-expansion-research`; main was not changed.
- Read the current project README, baseline, gameplay spec, roadmap, known-issues list, radial selector design, world progression blueprint, AI Studio brief/handoff, audit tool and packager.
- Corrected the earlier false finding that the nine source-part files were empty. Read all nine through the GitHub Contents API and matched their 3,400 unique file headers against the 3,400 `text_exported=true` rows in `FILE_INDEX.csv`; zero duplicates and zero unindexed entries.
- Searched Dropbox and the current Library for the original MCAddon; no matching original pack archive was found.
- Researched the current Bedrock release line and official stable Script API changes.
- Researched Blox Fruits Update 30 systems as high-level design references.
- Researched canon Haki mechanics and separated core, advanced and rare applications.
- Retrieved static visual references for Armament coating, Observation/Future Sight cues, Conqueror's lightning and the Blox Fruits Magnet transformation.
- Added master plan, Haki progression/visuals, stat/mastery design, research register and visual reference atlas.
- Added `tools/expansion_contract_audit.py` to detect hidden fruit items, duplicate identifiers, missing item atlas/PNG references and unregistered item custom components.
- Added unit tests for the cross-pack audit.
- Added a source-part extractor and extraction tests; neither test suite has been run in this environment.
- Traced fruit skill selection through `status_akumanomi.js`, `function.js`, `skill_item_index.js` and custom-component registration.
- Confirmed that `giveSkillItem()` delegates to `giveCommand()`, which uses `Container.addItem()` without explicitly prioritizing hotbar slots; the ownership check scans all 36 inventory slots.
- Added a proposed hotbar-first patch that fills only empty slots 0–8 and preserves the original inventory fallback. It is not applied to the authoritative source and has not been runtime-tested.

## Current verified findings
- Current release index lists Bedrock 26.63 / 26.62 hotfixes above 26.60.
- Bedrock 26.60 release notes say stable `@minecraft/server 2.11.0` and `@minecraft/server-ui 2.3.0` were released.
- The old project baseline records the original pack at engine minimum 1.21.60 with `@minecraft/server 2.8.0` and `@minecraft/server-ui 2.1.0`.
- The previous report's 1.26.70 minimum was a separate prototype target and is not the main source-pack baseline.
- Blox Fruits Update 30 references include Magnet, Advanced Combat, First Sea rework and Island Secrets; these are gameplay-system references, not assets/code to copy.
- Haki design distinguishes Busoshoku hardening/flow/internal destruction, Kenbunshoku presence/threat/future sight, and Haoshoku release/clash/advanced infusion.

## Not yet completed
- No gameplay source code has yet been changed in this branch. The source chunks are now verified as recoverable text/code; a deterministic extractor and its unit tests have been added, but the extractor tests have not yet been run.
- No Haki implementation has been integrated.
- No radial selector has been implemented.
- No new fruit has been integrated into the original add-on.
- The hotbar symptom has a likely source-level explanation (skill items may be placed in main inventory when the hotbar has no free slot), but this is not yet confirmed in Minecraft.
- Mojang Creator Tools validation has not completed.
- No current in-game import/world-load/runtime test has been performed.
- The uploaded audit tool has not yet been run against the full original BP/RP because those archives are not currently available in this workspace.

## Blocking dependency
The nine source-part files are present and contain all 3,400 indexed text/code exports. `tools/extract_source_parts.py` and `tests/test_source_part_extractor.py` now provide a reproducible extraction path. The complete original BP/RP archives and binary assets are still not present in the repository tree. The code can be reconstructed for inspection and patch development, but a complete installable build still requires the binary assets. Do not fabricate or substitute missing assets.

## Next implementation sequence
1. Run the repository validation workflow and resolve any extraction, unit-test, JSON or import failures.
2. Apply the proposed hotbar-first patch only to the extracted development copy; validate it statically and test inventory edge cases.
3. Restore the original binary assets and verify the reconstructed tree against the original pack inventory.
4. Complete the Haki vertical slice using existing player state, event and animation conventions.
5. Prototype the mobile-first quick selector while retaining the old menu.
6. Implement Gasu Gasu no Mi, Mero Mero no Mi, Kage Kage no Mi and the original Mythical Zoan as complete BP/RP vertical slices.
7. Add stats, discipline mastery, fighting styles and broader RPG systems.
8. Run Creator Tools validation, package checks and target Android in-game tests.

**Status:** Source export recovery and source-level hotbar diagnosis are documented. Extraction, unit tests and automated static validation are now wired into a GitHub Actions workflow but have not yet been observed passing. Gameplay implementation remains incomplete; the missing binary assets prevent a complete installable build. Static and runtime completion must be reported separately.
