# Pirate's Breath — Next-Generation Expansion Master Plan

**Status:** Working implementation specification; 76.1.3 static-test build exists, runtime test pending  
**Working branch:** `next-gen-expansion-research`  
**Source of truth:** The original Pirate's Breath BP/RP package. This branch is an isolated planning/work branch; `main` and the original add-on remain untouched.

## 1. Product decision

Build the next generation as a faithful extension of the existing Pirate's Breath add-on, not as an unrelated replacement. Use the original add-on as the exact architectural template: retain its BP/RP division, namespace, registries, item-driven skill dispatch, player-state model, status/skill menus, cooldown and progression conventions, event wiring, animation-controller approach, custom entities, particle definitions, sounds, localization, and pack relationship.

"Exact template" means preserve and extend the existing architecture and working behaviours. It does **not** mean blindly copying broken code, overwriting the original package, or importing Blox Fruits proprietary code/assets. Every existing subsystem must be mapped before it is changed.

## 2. Preservation contract

- Keep the original project/package immutable as the baseline.
- Work on a reversible development copy and this isolated branch.
- Preserve `op_asa:`, existing fruit IDs, player properties, scoreboards, tags, item identifiers, UUID relationships, and save data unless a documented migration proves a change necessary.
- Do not duplicate event subscriptions or introduce parallel registries for systems that already exist.
- Keep old menus reachable until the replacement has feature parity.
- Never clear/overwrite a player's inventory to force a hotbar layout.
- New features are not complete until BP logic, RP presentation, localization, packaging, static validation and target-client tests all agree.

## 3. Target release

**Current compatibility target:** Minecraft Bedrock 26.30 on Android. The recovered 76.1.2 source pack declares stable Script API dependencies `@minecraft/server 2.8.0` and `@minecraft/server-ui 2.1.0`; the 76.1.3 development build preserves those dependencies and the original pack UUIDs.

Newer Bedrock releases and stable API versions exist, but they are not silently substituted into this compatibility build. A newer API migration is a separate task requiring its own compatibility branch and tests.

## 4. Feature pillars

### A. Devil Fruits
First demo batch:
1. Gasu Gasu no Mi — canon Logia.
2. Mero Mero no Mi — canon Paramecia.
3. Kage Kage no Mi — canon Paramecia.
4. One original Mythical Zoan — Thunderbird remains the current working candidate, not permanently locked until the fruit design sheet is approved.

Each fruit must be a complete vertical slice: fruit item and Creative category, registry entry, skill list/unlock rules, move items, cooldowns, mastery, runtime handlers, attack/field entities, RP geometry/animations/controllers, particles, textures, sounds, localization, cleanup, and test cases.

### B. Haki
Rework all three colours while preserving existing acquired/infusion states:
- Busoshoku: hardening, flowing emission/Ryuo, internal-destruction tier, weapon/body infusion.
- Kenbunshoku: presence sensing, threat reads, dodge/evade windows, advanced future-sight.
- Haoshoku: pressure/presence, weak-will crowd control, clash response, advanced coating/infusion for rare qualified users.

### C. Fighting styles and weapons
Retain existing style framework and add styles as data-driven packages. Each style needs its own move identity, animation language, hit profile, mastery, unlock path, cooldowns, sound/VFX, and counterplay. Integrate swords and ranged weapons through existing item/animation architecture.

### D. Character builds and RPG systems
Add player stat allocation, mastery progression, equipment/inventory organization, bounty/reputation/factions, titles/achievements, quests/NPCs/bosses, island/sea progression and travel. Reuse existing systems only after their stored properties and semantics are mapped.

### E. Quick-select UI
Develop a mobile-first radial-style selector with the eight documented categories: Devil Fruit, Fighting Style, Swords, Guns/Ranged, Haki, Special/Movement, Items/Consumables, Utility/Status. Preserve every old status-menu action. A true floating overlay is an optional technical milestone, not an assumption; ship a robust supported selector if Bedrock's target client cannot host a stable overlay.

## 5. Visual progression rule

Power growth must be visible and mechanically earned. The same move should evolve in a readable way as mastery increases:
- Early mastery: compact cast tell, modest particles, short/limited effect, basic hit feedback.
- Intermediate mastery: stronger trails, richer impact, improved control/range/duration where balance allows.
- High mastery: signature animation, more elaborate but bounded particles, stronger impact presentation, advanced move variants.
- Mastered/awakened tier: distinctive form/field/clash effects and a meaningful mechanical upgrade.

Do not make every level simply increase particle count or damage. Tie visuals to the actual move state, charge, mastery tier, target interaction and environment. Maintain a mobile particle/entity budget and provide a reduced-effects fallback.

## 6. Build sequence

1. Preserve the recovered 76.1.2 full BP/RP source and 76.1.3 development overlay.
2. Runtime-test the 76.1.3 hotbar/status-slot fixes and all 16 fruit abilities on Bedrock 26.30 Android.
3. Build and test a Haki vertical slice using the original state/property/event conventions.
4. Prototype the new quick-select while the old menu remains available.
5. Expand fighting styles, stat allocation, mastery, equipment and RPG systems.
6. Add world progression, quests, bosses and island routes.
7. Run full audits, Creator Tools validation, packaging and Android in-game testing.

## 7. Evidence and completion labels

Use these labels in every report:
- **SOURCE-VERIFIED:** read from actual original pack file.
- **RESEARCH-BACKED:** supported by cited public documentation or source reference.
- **IMPLEMENTED:** code/assets exist in the development package.
- **STATIC-PASS:** parser/reference/lint checks pass.
- **RUNTIME-PASS:** feature tested inside the stated Bedrock version/device.
- **PROPOSED:** design not yet approved or implemented.
- **BLOCKED:** requires missing source, asset, client test or author decision.

A file being present in GitHub is not proof that it is integrated. A successful static audit is not proof of gameplay functionality.


## 8. Current implementation checkpoint

The complete 76.1.2 source was recovered from the saved project Library: 1,534 BP files, 3,163 RP files, and 4,697 total source files. The 76.1.3 development overlay expands Gasu, Mero, Kage and Thunderbird with distinct combat mechanics and adds safe hotbar/status-slot behavior. Static validation passed; target-client runtime testing is still required.

Haki overhaul, radial selector, stat allocation/mastery, fighting-style expansion and broader RPG/world progression remain the next major workstreams.
