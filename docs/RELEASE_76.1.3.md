# Pirate's Breath — Build 76.1.3

**Target:** Minecraft Bedrock 26.30 on Android  
**Base:** user-uploaded `Pirate-s_Breath(2).mcaddon` and the existing 76.1.2 repair source.  
**Pack UUIDs and existing fruit IDs are preserved.**

## Implemented

- Added a shared ability utility and distinct mechanics for Gasu Gasu no Mi, Mero Mero no Mi, Kage Kage no Mi, and the provisional Tori Tori no Mi, Model: Thunderbird.
- Gasu: gas cone, stealth veil, piercing gas lance, oxygen-deprivation burst.
- Mero: targeted love shot, multi-target heart arrows, close-range strike, wide-area Mellow control.
- Kage: shadow bind, radial shadow bat, piercing shadow spear, stealth/doppelganger escape.
- Thunderbird: thunderclap, forward dive, cone roar, hybrid form with wing rendering and jump-flap.
- Added Creative inventory categories to all 51 fruit/reset/golden item definitions under `items/00akumanomi/`.
- Fixed mastery persistence for fruit IDs 41–44.
- Skill selection now fills empty hotbar slots 0–7 first, preserves reserved status/Haki slot 8, then uses main inventory slots 9–35. Existing items are never overwritten.
- Retained the 76.1.2 status/Haki item restoration and item-use fallback.

## Validation evidence

- 3,300 BP/RP JSON files audited: **0 errors**.
- Behavior Pack script imports: **0 missing**.
- BP/RP dependency UUID and version: **passed**.
- 85 Behavior Pack JavaScript files: Node syntax validation **passed**.
- All 16 new fruit skill item definitions, custom-component registrations, texture atlas entries and texture files: **passed**.
- All 51 fruit/reset/golden items: Creative category present.
- Mocked ability harness: **16/16 passed**.
- Package layout: exactly two nested `.mcpack` files at the `.mcaddon` root, each with a root `manifest.json`.

## Not certified

Minecraft was not launched in this environment. The build has not been certified in a live Android world. Static checks and mocked tests do not prove in-game rendering, animation, combat balance, import behaviour or multiplayer performance.

Thunderbird remains a provisional original Mythical Zoan concept, not a locked author decision. The wider RPG roadmap (radial selector, quests, NPCs, bosses, islands/seas, travel, broader equipment and progression expansion) is not represented as complete by this build.

The companion patch is based on the 76.1.2 repair source and applies the 76.1.3 changes to that source tree.
