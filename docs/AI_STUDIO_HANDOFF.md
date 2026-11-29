# Google AI Studio Handoff

The authoritative working baseline is the recovered complete Pirate's Breath 76.1.2 source archive. The reviewed 76.1.3 overlay and packaged test build are documented in docs/BUILD_76_1_3_CHANGELOG.md.

## Source hierarchy

1. Complete recovered BP/RP source archive.
2. docs/BASELINE_76_1_2_RECOVERY.md.
3. docs/BUILD_76_1_3_CHANGELOG.md.
4. docs/GAMEPLAY_SYSTEM_SPEC.md.
5. docs/IMPLEMENTATION_ROADMAP.md.
6. Actual source files and callers.

## Mandatory rules

- Target Minecraft Bedrock 26.30 on Android for this compatibility pass.
- Preserve the original BP/RP UUIDs, op_asa: namespace, fruit IDs, player properties, scoreboards, tags and inventory.
- Preserve the source API dependencies unless a separate migration is tested.
- Read relevant source files and callers before editing.
- A new fruit is not complete if only one JS file or item definition was added.
- Extend existing helpers/event wiring; avoid duplicate subscriptions and parallel registries.
- Keep slot 8 reserved for the Status/Haki menu. Never overwrite a player's item.
- Keep the old status menu reachable until the radial selector has full feature parity.
- Run syntax, JSON, import, cross-pack, Creator Tools and target-client checks.
- Report exact changes and distinguish static validation from in-game tests.

## Current baseline

The 76.1.2 source archive contains 1,534 BP files and 3,163 RP files. The 76.1.3 development build expands Gasu, Mero, Kage and Thunderbird and includes hotbar/status-slot safety fixes. It passes static checks but has not yet been tested in Minecraft Bedrock 26.30.

## Next tasks

1. Runtime-test the 76.1.3 build.
2. Complete Haki progression and visual tiers.
3. Prototype the mobile-first radial selector without removing the old menu.
4. Implement stat allocation, mastery/build systems and fighting-style expansion.
5. Continue RPG/world progression.
