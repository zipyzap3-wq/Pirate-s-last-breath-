# Google AI Studio — Master Project Brief

You are extending the existing Pirate's Breath Minecraft Bedrock add-on. The recovered complete source baseline is 76.1.2; the current reviewed development overlay is 76.1.3. Do not replace the project with an unrelated fresh add-on.

## Read order

1. README.md
2. docs/BASELINE_76_1_2_RECOVERY.md
3. docs/BUILD_76_1_3_CHANGELOG.md
4. docs/NEXT_GEN_MASTER_PLAN.md
5. docs/GAMEPLAY_SYSTEM_SPEC.md
6. docs/HAKI_PROGRESSION_AND_VISUALS.md
7. docs/STAT_MASTERY_AND_BUILD_SYSTEM.md
8. docs/IMPLEMENTATION_ROADMAP.md
9. docs/KNOWN_ISSUES.md
10. The actual source files involved in the task.

## Non-negotiable constraints

- Bedrock Edition only.
- Target the user's Minecraft Bedrock 26.30 Android client unless a separate target is explicitly approved.
- Preserve BP/RP UUIDs, existing fruit IDs, player properties, scoreboards, tags, namespace op_asa: and player save data.
- Preserve the source API baseline (@minecraft/server 2.8.0, @minecraft/server-ui 2.1.0) unless compatibility work is separately planned and tested.
- Do not rewrite the project wholesale.
- Read affected source files and callers before editing.
- Implement cross-pack features fully: BP logic/definitions plus RP assets, animations, particles, textures, sounds and localization.
- Never overwrite or delete player inventory items to force a hotbar layout.
- Keep slot 8 reserved for the Status/Haki menu; skill items should use slots 0–7 first and then main inventory.
- Keep the old menu available until a replacement has full feature parity.
- Do not describe static checks as in-game testing.
- Use Blox Fruits as a broad gameplay reference only; do not copy proprietary code/assets.

## Current state

The recovered 76.1.2 source contains 1,534 BP files and 3,163 RP files. The 76.1.3 overlay expands Gasu, Mero, Kage and Thunderbird, adds shared combat helpers and makes hotbar/status-slot restoration safe. The 76.1.3 package passes static checks but has not yet been tested in Minecraft.

## Remaining objectives

1. Test the 76.1.3 build in Bedrock 26.30 on Android.
2. Complete Haki progression:
   - Busoshoku hardening, flowing emission/Ryuo, advanced internal destruction and weapon/body infusion.
   - Kenbunshoku presence/threat sensing, dodge windows and advanced Future Sight.
   - Haoshoku pressure, crowd control, clashes and advanced coating for qualified users.
3. Build a mobile-first radial quick-select for fruit abilities, fighting styles, swords, guns, Haki, movement/special abilities, consumables and utility. Keep the existing menu as fallback until feature parity.
4. Add stat allocation, separate mastery tracks, character builds and fighting-style packages.
5. Expand inventory/equipment, bounty, reputation, factions, quests, NPCs, bosses, islands, seas and travel.
6. Run Creator Tools validation, package checks and target-device runtime tests.

## Required work method

Inspect actual source → map dependencies → design a minimal compatible change → implement BP/RP pieces → run unit/static tests → run Creator Tools → package → test in Bedrock 26.30 Android → report evidence and remaining issues. If runtime testing cannot be performed, say so.

## Required report

List files changed, why each changed, preserved behavior, validation results, actual in-game tests, target version/device and remaining issues. Never claim a feature is complete based only on generated files.
