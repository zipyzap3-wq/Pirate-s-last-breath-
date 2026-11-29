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
- Confirmed the GitHub text-export repository's nine `SOURCE_PART_*.txt` files are currently empty in the branch; they cannot serve as actual source code in this workspace.
- Searched Dropbox and the current Library for the original MCAddon; no matching original pack archive was found.
- Researched the current Bedrock release line and official stable Script API changes.
- Researched Blox Fruits Update 30 systems as high-level design references.
- Researched canon Haki mechanics and separated core, advanced and rare applications.
- Retrieved static visual references for Armament coating, Observation/Future Sight cues, Conqueror's lightning and the Blox Fruits Magnet transformation.
- Added master plan, Haki progression/visuals, stat/mastery design, research register and visual reference atlas.
- Added `tools/expansion_contract_audit.py` to detect hidden fruit items, duplicate identifiers, missing item atlas/PNG references and unregistered item custom components.
- Added unit tests for the cross-pack audit.

## Current verified findings
- Current release index lists Bedrock 26.63 / 26.62 hotfixes above 26.60.
- Bedrock 26.60 release notes say stable `@minecraft/server 2.11.0` and `@minecraft/server-ui 2.3.0` were released.
- The old project baseline records the original pack at engine minimum 1.21.60 with `@minecraft/server 2.8.0` and `@minecraft/server-ui 2.1.0`.
- The previous report's 1.26.70 minimum was a separate prototype target and is not the main source-pack baseline.
- Blox Fruits Update 30 references include Magnet, Advanced Combat, First Sea rework and Island Secrets; these are gameplay-system references, not assets/code to copy.
- Haki design distinguishes Busoshoku hardening/flow/internal destruction, Kenbunshoku presence/threat/future sight, and Haoshoku release/clash/advanced infusion.

## Not yet completed
- No gameplay source code has been changed in this branch.
- No Haki implementation has been integrated.
- No radial selector has been implemented.
- No new fruit has been integrated into the original add-on.
- The hotbar symptom still has no confirmed root cause.
- Mojang Creator Tools validation has not completed.
- No current in-game import/world-load/runtime test has been performed.
- The uploaded audit tool has not yet been run against the full original BP/RP because those archives are not currently available in this workspace.

## Blocking dependency
The current GitHub repository stores the project documentation and file index, but its nine source-part text files are empty and the original BP/RP archives are not present in the repository tree. A Dropbox and Library search did not locate the original archive. Actual code integration requires the original/clean Behavior Pack and Resource Pack files to be accessible again. Do not fabricate source or overwrite the original pack without them.

## Next implementation sequence
1. Restore the actual original BP/RP source archives into the development workspace.
2. Run the new cross-pack audit and re-run the full source inventory.
3. Inspect Haki, fighting-style, status-menu, fruit and hotbar files directly.
4. Reproduce and isolate the hotbar issue before changing inventory code.
5. Implement Haki as the first complete vertical slice using existing state and event conventions.
6. Prototype the mobile-first quick selector while retaining the old menu.
7. Implement Gasu, Mero, Kage and the original Mythical Zoan as full BP/RP vertical slices.
8. Add stats, discipline mastery, fighting styles and broader RPG systems.
9. Run static audit, Creator Tools validation, package checks and target Android in-game tests.

**Status:** Research/design branch and static audit tool created. Actual gameplay implementation is blocked on missing original BP/RP archives. Static and runtime completion must be reported separately.
