# Pirate's Breath 76.1.3 — Development Build Changelog

Status: Packaged static-test build; not yet runtime-certified.
Base: Recovered 76.1.2 complete BP/RP source.
Target: Bedrock 26.30 Android.

## Gameplay changes

A shared combat helper now handles fruit ownership checks, aimed target/block selection, forward-arc target filtering, particle lines/rings, damage/effects and knockback.

- Gasu: lingering poison cloud, moving concealment veil, piercing compressed-gas lance and oxygen-deprivation field.
- Mero: precise heart shot, piercing charm arrow, close-range Femur kick and wide Mero Mero Mellow charm pulse.
- Kage: shadow bind, forward bat swarm, piercing shadow spear and stealth/afterimage ability.
- Thunderbird: radial electric clap, dash attack, forward thunder roar and timed winged combat form with an electric aura.

The four fruit items, skill items, registry entries, Creative catalog entries, icons and existing animation references are retained from 76.1.2. No new binary art assets were fabricated.

## Hotbar and Status/Haki slot safety

- Skill grants now prefer free hotbar slots 0–7.
- Slot 8 remains reserved for the Status/Haki menu.
- When the visible hotbar is full, skill grants retain the original main-inventory fallback.
- On spawn/respawn, if a non-status item is found in reserved slot 8, the code moves it to another free inventory slot before installing the Status/Haki menu.
- If the inventory is completely full, the code preserves the player's item and tells them to free a slot instead of silently replacing it.

## Build outputs

- BP: 1,536 files.
- RP: 3,163 files.
- Combined MCAddon contains exactly the two nested BP/RP MCpack files.
- Separate BP and RP MCpack outputs.
- Full source ZIP for the 76.1.3 build.

## Validation performed

- 86 BP JavaScript files passed node --check.
- Five hotbar helper unit tests passed.
- 3,300 BP/RP JSON/JSONC files parsed successfully.
- Zero unresolved relative imports.
- Four fruit definitions, Creative catalog entries, 16 skill registry entries, 16 custom-component registrations and all related icon PNGs were present.
- Source overlay applied successfully and was confirmed idempotent.
- Package CRC, root MCAddon contents and BP-to-RP UUID/version dependency checks passed.

## Not yet verified

- No in-game test has been performed in Minecraft Bedrock 26.30 on Android.
- Mojang Creator Tools validation has not been run.
- New fruit moves reuse existing animations, sounds and vanilla particles; bespoke move animations/particles remain future work.
- Haki progression overhaul, radial selector, stat allocation, mastery/build system and broader RPG progression remain unimplemented or design-only.
