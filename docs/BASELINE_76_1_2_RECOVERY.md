# Recovered Working Baseline — Pirate's Breath 76.1.2

Recovery date: 29 November 2026
Source artifacts: saved Library files Pirates_Breath_26_30_Repair_Source.zip and Pirates_Breath_26_30_Repair.mcaddon
Target client: Minecraft Bedrock 26.30 Android test target

## Recovered files and integrity

The complete repaired source was recovered. The earlier report that binary assets were unavailable was premature.

| Artifact | Verified contents |
|---|---:|
| Behavior Pack | 1,534 files |
| Resource Pack | 3,163 files |
| Full source ZIP | 4,697 files |
| Repaired MCAddon | 2 nested MCpack files |
| ZIP CRC checks | Passed |

The source ZIP contains the complete BP and RP, including non-text assets. The combined MCAddon contains the BP and RP MCpack archives at its root.

## Manifest baseline

- Pack version: 76.1.2
- BP UUID: 7abcb8fa-d0b1-4167-ac8c-bf421e3b9efc
- RP UUID: b34b6e61-3ecb-4336-92b2-4c1acdc72557
- BP dependency points to the matching RP UUID and version.
- Stable Script API dependencies: @minecraft/server 2.8.0 and @minecraft/server-ui 2.1.0.

These identifiers and API versions are preserved in the 76.1.3 test build. The target is the user's Bedrock 26.30 client; do not silently upgrade the API baseline without a separate compatibility pass.

## Independent static audit

- 1,384 BP JSON/JSONC files parsed successfully.
- 1,916 RP JSON/JSONC files parsed successfully.
- 84 original BP JavaScript files passed Node syntax checks.
- Zero unresolved relative imports in the original BP script tree.
- Four added fruit items (IDs 41–44) were found in item definitions and the Creative item catalog.
- All 16 fruit skill items were found in the skill registry and custom-component registration.
- All four fruit icons and all 16 skill icon PNGs were present.

## Four-fruit state in 76.1.2

The recovered build already integrates:
1. Gasu Gasu no Mi — fruit ID 41, Logia.
2. Mero Mero no Mi — fruit ID 42.
3. Kage Kage no Mi — fruit ID 43.
4. Thunderbird Mythical Zoan — fruit ID 44.

The 76.1.2 versions of these modules were thin generic area-strike prototypes. The 76.1.3 overlay replaces those handlers with distinct aimed, area, field, control, stealth and transformation mechanics while reusing existing RP assets.

## Recovery correction

The GitHub source-part export and the complete saved source archive are different resources:
- GitHub source chunks: 3,400 indexed text/code files; no embedded binary assets.
- Saved Library source ZIP: full 4,697-file BP/RP source including binary assets.

The full source ZIP is the correct packaging baseline. The GitHub text chunks remain useful for repository-side code recovery and history.
