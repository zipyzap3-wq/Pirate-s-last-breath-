# Implementation Roadmap — Next Generation

1. **Baseline and preservation — prior work complete:** extract/map BP/RP; preserve IDs/UUIDs; establish audit and packaging workflow.
2. **Recover source and lock compatibility — text/code recovered, binary assets still blocked:** extract the 3,400 indexed text/code files with `tools/extract_source_parts.py`; restore the original non-text BP/RP assets; verify exact manifests/API and asset baseline. Primary target is current Bedrock 26.63 using stable APIs supported by the client. A 26.30 legacy build is a separate compatibility target and must be tested independently.
3. **Hotbar/runtime diagnosis:** trace `status_akumanomi.js`, `index/skill_item_index.js`, `items.js`, `customComp/customComp_item.js`, `sneak.js` and inventory helpers. Reproduce empty/full inventory, respawn, reconnect, fruit switching and awakening before editing.
4. **Haki vertical slice:** preserve current Haki properties/items/menus; implement mastery-aware Busoshoku, Kenbunshoku and Haoshoku progression with distinct effects, costs, cooldowns, counterplay and mobile particle budgets.
5. **Radial selector:** inventory every current status-menu action. Prototype mobile-friendly supported UI. Investigate a true overlay only after checking target-client support. Keep old menu until feature parity.
6. **First fruit vertical slice:** implement Gasu Gasu no Mi using the closest existing Logia pattern. Complete registry, skills, items, scripts, entities, assets, localization, cooldowns and mastery. Validate/test.
7. **First fruit batch:** implement Mero Mero, Kage Kage and the original Mythical Zoan. Thunderbird remains the current candidate, not permanently locked.
8. **Character builds and fighting styles:** map existing stats/properties; implement transactional stat allocation/respec; style-specific move packages, mastery, animations, effects and counterplay.
9. **Core RPG and world loop:** inventory/equipment, swords/ranged weapons, XP, bounty, reputation, factions, titles, quests, NPCs, bosses, drops, respawns, islands/seas and travel.
10. **Stabilization:** full validation, asset/reference checks, compatibility builds, import/world-load tests and multiplayer checks where possible. Deliver separate BP/RP and combined MCAddon with test report.

Work from a reversible development copy. Preserve existing player saves and identifiers. Completion requires evidence, not just generated files. Do not overwrite working systems wholesale.
