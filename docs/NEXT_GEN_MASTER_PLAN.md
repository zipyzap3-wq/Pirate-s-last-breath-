# Pirate's Breath — Next-Generation Expansion Master Plan

**Status:** Working implementation specification — not gameplay-tested  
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

As of 2026-11-29, the latest official Bedrock release evidence located is 26.63, following the 26.60 release. The 26.60 release notes state that `@minecraft/server 2.11.0` and `@minecraft/server-ui 2.3.0` became stable. Use the latest stable API set supported by the actual target client, not preview/beta modules by default.

**Target decision for implementation:** build against current stable Bedrock 26.63 / engine 1.26.60-compatible content and stable API versions, then test on the user's Android client. A legacy 26.30-compatible build is a separate compatibility target and must not be claimed unless the same feature set is verified against its older API surface. If the user's installed client is still 26.30, update it before testing the primary build or request a dedicated legacy build.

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

1. Rebuild the 3,400 indexed text/code files from the verified source chunks; restore the original binary BP/RP assets; verify manifests, assets and version.
2. Map Haki, fighting style, status menu, inventory/hotbar and runtime event paths from actual source.
3. Confirm hotbar defect through reproduction and trace acquisition → skill unlock → item grant → inventory slot → use event → ability dispatch.
4. Build and test a Haki vertical slice using the original state/property/event conventions.
5. Prototype the new quick-select while old menu remains available.
6. Build Gasu as the first full fruit vertical slice; then Mero, Kage and the original Zoan.
7. Expand fighting styles, stat allocation, mastery, equipment and RPG systems.
8. Add world progression, quests, bosses and island routes.
9. Run full audits, Creator Tools validation, packaging and Android in-game testing.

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
