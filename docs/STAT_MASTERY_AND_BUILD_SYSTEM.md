# Character Builds, Stats and Mastery — System Design

**Status:** Proposed design. Exact numeric caps and property names are blocked until the original source data is available.

## 1. Design goal

Give players meaningful build choices without making one stat mandatory for every build. Separate character attributes from mastery of a specific combat discipline. A player can be physically strong without having mastered a fruit, and can have high fruit mastery without receiving free sword damage.

## 2. Proposed attributes

| Attribute | Governs | Does not directly govern |
|---|---|---|
| Strength | Unarmed/fighting-style physical damage, selected knockback scaling | Fruit mastery unlocks |
| Vitality | Maximum health and limited resilience | Haki resource pool |
| Endurance | Stamina pool and stamina recovery | Haki technique knowledge |
| Fruit | Fruit ability scaling and fruit resource efficiency | Weapon damage |
| Haki | Haki resource capacity, efficiency and advanced control | Automatic Haoshoku qualification |
| Weapon | Sword/gun damage and handling where applicable | Fruit damage |

If the current source has a compatible stat schema, map these concepts onto it instead of adding duplicate properties.

## 3. Allocation loop

- Players earn a defined number of stat points from the existing level progression.
- A mobile-friendly allocation page shows current value, point cost, preview and confirmation.
- Allocation is transactional: validate points, apply changes, then save; if a step fails, do not partially consume points.
- Respec is available through an in-world trainer/NPC or a clearly priced utility action. The cost should be visible before confirmation.
- Do not allow stat changes to silently delete equipped items or reset fruit/Haki mastery.

## 4. Balance rules

- Use diminishing returns after soft caps to prevent one-stat builds from dominating.
- Keep hard caps explicit and data-driven.
- Separate PvE and PvP multipliers only when necessary; avoid hidden combat rules.
- Apply a minimum baseline so a player who spreads points can still play.
- Use counters and trade-offs: high Strength does not grant high durability; high Fruit does not grant free mobility; high Haki does not grant infinite stamina.
- Avoid making the stat named Haki unlock Haoshoku; that qualification is a distinct trait/quest decision.

## 5. Mastery tracks

Track separate mastery for:
- each Devil Fruit;
- each fighting style;
- Busoshoku, Kenbunshoku and Haoshoku;
- each weapon discipline if supported.

Mastery unlocks techniques, variants, visual refinements and quality-of-life improvements. Character level grants the point budget; mastery grants familiarity with a discipline. Keep the two progression tracks separate.

## 6. Fruit mastery and visual evolution

Each fruit move should define its own progression curve:
- Early: basic cast, compact effect, limited range/duration.
- Mid: improved control, a new combo link or stronger field behaviour.
- High: advanced move variant, richer impact, more expressive animation.
- Mastered: signature form/field/awakening mechanic.

Damage, area, duration, cooldown, resource cost and visuals are independently configurable. Never scale every property together. The fruit's identity should remain recognizable at every tier.

## 7. Fighting-style mastery

A style package should define:
- acquisition path and trainer;
- move list and unlock requirements;
- attack chain/combos and hit reactions;
- resource cost and cooldowns;
- stance/idle/run/attack animations;
- particles, sounds and hit effects;
- weapon compatibility and style-switch rules;
- counterplay and PvP tuning.

New styles should be added as modular packages registered through the existing style index and menu, not as hardcoded exceptions in the main event loop.

## 8. Persistence and migration

Before adding any property or scoreboard:
1. Inventory every existing player property, dynamic property, scoreboard and tag.
2. Identify ownership, default values, type/range and all readers/writers.
3. Define migration and rollback behaviour.
4. Test existing world saves with old player data.
5. Confirm no stat point, mastery, item or equipped move is lost on death/reconnect/world reload.

## 9. Acceptance tests

- Points cannot go negative or be spent twice.
- Respec refunds and charges exactly once.
- Stat previews match applied values.
- Mastery remains after reconnect and fruit/style switching as intended.
- Switching styles/fruits does not wipe progress.
- PvP and PvE values stay within defined caps.
- Existing player saves load without resetting their data.
