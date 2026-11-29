# Work Status — 29 November 2026

## Authoritative baseline recovered

The complete repaired source was recovered from the saved project Library. The earlier claim that the original binary assets were unavailable was premature.

- Source archive: Pirates_Breath_26_30_Repair_Source.zip
- Combined baseline: Pirates_Breath_26_30_Repair.mcaddon
- Baseline pack version: 76.1.2
- BP files: 1,534
- RP files: 3,163
- Full source ZIP entries: 4,697
- The MCAddon contains exactly two nested MCpack files.
- ZIP CRC checks passed.
- BP/RP manifest UUID dependency matches.
- Stable Script API dependencies: @minecraft/server 2.8.0 and @minecraft/server-ui 2.1.0.
- Target for this test build: Minecraft Bedrock 26.30 on Android.

## Static audit of recovered 76.1.2

- 1,384 BP JSON/JSONC files parsed successfully.
- 1,916 RP JSON/JSONC files parsed successfully.
- All 84 original JavaScript files passed Node syntax checks.
- Zero unresolved relative imports.
- Fruit IDs 41–44 were present in item definitions and Creative item catalog.
- All 16 skill items were present in the skill registry and custom-component registration.
- All fruit and skill icon PNGs were present.

## Work completed in this branch

- Created isolated branch next-gen-expansion-research; main remains unchanged.
- Verified all nine GitHub source chunks: 3,400 unique text/code headers, zero duplicates and zero unindexed entries.
- Added tools/extract_source_parts.py to reconstruct the text/code export.
- Added tools/apply_source_overlay.py to copy reviewed modules and apply source patches.
- Added tools/package_mcaddon.py to build separate BP/RP MCpacks, combined MCAddon and source ZIP.
- Added source recovery, baseline, overlay and build changelog documentation.
- Added GitHub Actions validation for Python tests, source extraction and static audit.
- Replaced the four thin fruit prototypes with distinct ability mechanics:
  - Gasu: lingering poison cloud, moving gas veil, piercing gas lance, oxygen-deprivation field.
  - Mero: heart shot, charm arrow, close-range Femur kick, Mero Mero Mellow pulse.
  - Kage: shadow bind, forward bat swarm, piercing shadow spear, stealth/afterimage.
  - Thunderbird: electric clap, dash attack, thunder roar, timed winged combat form and electric aura.
- Added shared fruit combat helpers for targeting, forward arcs, particles, effects, damage and knockback.
- Fixed skill placement to prefer hotbar slots 0–7 while reserving slot 8 for the Status/Haki menu.
- Fixed spawn/respawn restoration so an item in slot 8 is moved safely before the status item is installed. If no inventory space exists, the player's item is preserved and a message is shown.

## 76.1.3 build and validation

- BP: 1,536 files.
- RP: 3,163 files.
- Combined MCAddon contains exactly the BP and RP MCpack files.
- Separate BP and RP MCpack outputs created.
- Full source ZIP created.
- 86 BP JavaScript files passed Node syntax checks.
- Five hotbar helper unit tests passed.
- 3,300 BP/RP JSON/JSONC files parsed successfully.
- Zero unresolved relative imports.
- Four fruit definitions, Creative catalog entries, 16 skill registry entries, 16 custom-component registrations and all related icon PNGs verified.
- Overlay applied successfully and was confirmed idempotent.
- ZIP CRC, manifest version and BP-to-RP UUID/version dependency checks passed.

## Remaining work and limitations

- No in-game test has been performed in Minecraft Bedrock 26.30 on Android.
- Mojang Creator Tools validation has not been performed.
- Fruit moves reuse existing animations, sounds and vanilla particles; bespoke per-move animation/particle assets remain future work.
- Haki progression/visual overhaul is not yet implemented. The original Haki system and acquired states remain preserved.
- The GTA-style radial selector is not yet implemented.
- Stat allocation, separate mastery tracks, fighting-style expansion and wider RPG/world progression remain design-only or incomplete.

## Next implementation sequence

1. Test the 76.1.3 package in a new Bedrock 26.30 world on Android.
2. Verify import/update behavior, Creative fruit visibility, skill placement, status slot, respawn/reconnect and full-inventory edge cases.
3. Test each of the 16 fruit abilities against mobs and players, including cooldowns, range, target filtering and transformation cleanup.
4. Complete the Haki vertical slice: Busoshoku/Ryuo, Kenbunshoku/Future Sight and Haoshoku/advanced coating, preserving existing saved state.
5. Prototype the mobile-first radial selector while retaining the old status menu.
6. Add stat allocation, mastery/build systems and fighting-style packages.
7. Continue island/sea progression, quests, bosses, factions, inventory/equipment and travel.
8. Run Creator Tools validation and a full final package audit.

**Status:** 76.1.3 is a packaged development/test build with static validation passed. It is not runtime-certified or finished as a complete next-generation RPG. The original main branch remains untouched.
