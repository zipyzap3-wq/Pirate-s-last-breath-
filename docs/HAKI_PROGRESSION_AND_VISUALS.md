# Haki — Progression, Mechanics and Visual Direction

**Status:** Research-backed design specification; implementation pending source recovery and runtime validation.

## 1. Design principles

Haki is a trained expression of will, not a generic damage toggle. Its three colours have distinct jobs, different feedback, and different counters. Haki consumes a shared or clearly budgeted resource; continuous high-output use must have a cost. Haki mastery grows through use and training, but higher tiers require deliberate milestones, not unlimited passive grinding.

Preserve existing Pirate's Breath Haki acquisition, Ryuo, infusion items, player properties and menu routes after their exact implementation is inspected. Do not add a second competing Haki state system.

## 2. Busoshoku — Armament

### Core loop
- Toggle or timed activation for body/weapon hardening.
- Defensive mitigation and offensive enhancement use separate tuning values.
- Hardening visual coverage follows the selected limb/weapon and equipped item.
- Logia interaction is handled by the established Armament rule; do not make every Haki tier a universal Devil Fruit nullifier.

### Advanced progression
1. **Hardening:** dark, glossy coating with restrained edge highlights; clear activation cue.
2. **Flow / Ryuo emission:** Haki leaves the contact surface and forms a short-range pressure shell or controlled strike trail. The attack can connect without direct contact.
3. **Internal destruction:** a precise charged impact produces a brief inward pulse/crack effect at the hit target. This is not just a larger explosion.
4. **Weapon/body infusion:** sustained coating, distinct weapon edge highlights and impact sparks. The most advanced applications require separate mastery/unlock gates.

### Visual language
- Main material: deep charcoal/black, not flat opaque black.
- Secondary detail: subtle dark-purple/steel sheen, thin edge glints, short black impact sparks.
- Emission: tight compressed rings and a short directional pressure trail.
- Internal destruction: target-centred inward flash followed by a delayed fracture pulse.
- Weapon infusion: blade/weapon surface coating, edge glint and impact-only sparks; no permanent full-screen glow.

## 3. Kenbunshoku — Observation

### Core loop
- Detect nearby hostile entities within a bounded radius.
- Distinguish presence, approximate direction, threat and intent where supported.
- Provide a short dodge/evade timing window or a readable incoming-attack tell.
- Sensing is weaker under disruption, crowded combat, excessive damage or other defined counterplay.

### Advanced progression
1. **Presence sense:** subtle directional pulse or brief outline/ripple; avoid permanent wallhack highlighting.
2. **Threat reading:** incoming hostile intent creates a short, readable warning cue and a small dodge timing bonus.
3. **Advanced future sight:** only high mastery; show a brief ghost/afterimage or predicted attack lane for a fraction of a second. It predicts near-term intent, not arbitrary future events or hidden loot.
4. **Combat focus:** accuracy and reaction benefits while calm; taking repeated hits, being stunned or overusing Haki disrupts focus.

### Visual language
- Primary cue: brief low-opacity ripple/scan ring and directional glint.
- Threat cue: one short pulse near the source or predicted attack lane.
- Future sight: translucent offset afterimage / ghosted trajectory; no giant aura.
- Keep observation visually quieter than Armament and Haoshoku so each colour reads differently.

## 4. Haoshoku — Conqueror's

### Core loop
- Qualification is rare and explicit; do not grant it to every player by default.
- Basic release is a pressure pulse that can stagger or incapacitate weak-willed NPCs within a bounded range.
- Strong targets resist, brace, interrupt the user or trigger a clash; bosses and players are not automatically deleted.
- Repeated use costs substantial Haki/stamina and may leave a recovery window.

### Advanced progression
1. **Presence / burst:** brief pressure wave, low-tier NPC reaction, dust/loose-particle response.
2. **Focused release:** directional cone or ring with stronger stagger and a visible pressure front.
3. **Clash:** when two qualified users release or coat attacks at close timing, create a bounded shockwave, camera-safe screen cue and distinctive sound.
4. **Advanced infusion:** coating on limb/weapon, black lightning arcs, non-contact impact and heavy pressure trails. It is a rare advanced application, not a standard unlock.

### Visual language
- Black lightning with controlled red-violet accents; arcs should travel along the attack/weapon, not randomly fill the screen.
- Pressure front: short distortion/ring plus ground dust and block-safe debris particles.
- Clash: opposing arcs, brief central flash, expanding ring and strong but short sound cue.
- Environment response must be bounded and cosmetic by default; no unbounded block destruction.

## 5. Mastery and level-based presentation

Use data-driven tiers rather than hardcoded checks scattered through scripts. Proposed tier names:
- Initiate
- Practiced
- Skilled
- Advanced
- Mastered

Exact XP thresholds must be mapped to the existing progression system before implementation. Each Haki technique defines:
- unlock tier and optional quest/trainer milestone;
- resource cost and recovery;
- duration/cooldown;
- effect radius/range;
- power/defence/dodge values;
- visual tier and particle budget;
- PvP scaling and counterplay.

The visual tier may upgrade at a different threshold from damage. This allows an experienced character to look more refined without making every early ability useless.

## 6. Multiplayer and performance safeguards

- Server-authoritative target selection, damage, status and cooldowns.
- Client-side particles/animation must not decide hit outcomes.
- Bound all scans by radius, count and cadence; do not scan every entity every tick.
- Cap simultaneous particle emitters and temporary entities per player.
- Clean temporary tags, properties, entities and effects on death, logout, dimension change and ability cancellation.
- Test with touch controls and low-end Android settings.

## 7. Acceptance tests

- Each Haki colour has distinct mechanics and visual language.
- Advanced skills cannot be used before their unlock requirements.
- Resource drains and recovery are observable and persistent where intended.
- Future sight is brief, bounded and counterable.
- Haoshoku does not incapacitate high-tier targets indiscriminately.
- Armament, Ryuo and advanced infusion preserve their distinct interaction rules.
- Haki visuals scale by mastery tier without unbounded particle spam.
- Existing status-menu Haki actions remain accessible during UI migration.
