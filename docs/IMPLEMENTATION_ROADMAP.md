# Implementation Roadmap — Next Generation

1. **Recover and preserve baseline — complete:** recovered 76.1.2 complete BP/RP source, verified manifests/UUID relationship and static file inventory. Keep original UUIDs and save-data identifiers.
2. **Hotbar and Status/Haki safety — implemented, runtime pending:** skill items prefer hotbar slots 0–7; slot 8 is reserved; respawn restoration preserves items and reports full inventory instead of overwriting.
3. **First fruit batch — implemented, runtime pending:** Gasu, Mero, Kage and Thunderbird now have distinct attacks/fields/control/stealth/form mechanics. Existing fruit registry, skill items, custom components and icons remain integrated.
4. **Target-client validation — next:** import the 76.1.3 package into Minecraft Bedrock 26.30 on Android. Test Creative fruit visibility, skill acquisition, hotbar placement, status slot, full inventory, respawn/reconnect, all 16 moves, cooldowns and transformation cleanup.
5. **Haki vertical slice:** preserve current acquired/infusion states; implement mastery-aware Busoshoku, Kenbunshoku and Haoshoku progression with distinct effects, costs, cooldowns, counterplay and mobile particle budgets.
6. **Radial selector:** map every existing status-menu action. Prototype a mobile-friendly supported UI. Investigate a true overlay only after checking target-client support. Keep old menu until feature parity.
7. **Character builds and fighting styles:** map existing properties; implement safe stat allocation/respec; add style-specific move packages, animations, mastery, effects and counterplay.
8. **Core RPG and world loop:** inventory/equipment, swords/ranged weapons, XP, bounty, reputation, factions, titles, quests, NPCs, bosses, drops, respawns, islands/seas and travel.
9. **Stabilization:** Creator Tools validation, asset/reference checks, compatibility builds, import/world-load tests and multiplayer checks. Deliver separate BP/RP and combined MCAddon with a test report.

Work from a reversible development copy. Preserve existing player saves and identifiers. Completion requires evidence, not just generated files. Do not overwrite working systems wholesale.
