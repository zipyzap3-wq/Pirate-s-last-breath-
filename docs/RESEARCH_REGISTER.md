# Research Register — Pirate's Breath Next Generation

**Research date:** 2026-11-29  
**Purpose:** Track verified sources and the specific design decisions they support. Public sources are research references, not permission to copy proprietary code, assets or exact animation frames.

## 1. Minecraft Bedrock platform

### Current release and stable API
- Microsoft/Minecraft Feedback, **Bedrock 26.60 Changelog**, posted 2026-10-27: https://feedback.minecraft.net/hc/en-us/articles/49852828563853-Minecraft-Bedrock-Edition-26-60-Changelog
  - States that `@minecraft/server 2.11.0` and `@minecraft/server-ui 2.3.0` were released as stable in 26.60.
  - 26.60 tightened several JSON schemas. All entities, movement, rideable, transformation and related definitions must be revalidated against the stricter schemas.
  - The changelog also notes Android/touch UI fixes and performance changes; target-device testing remains required.
- Official release changelog index: https://feedback.minecraft.net/hc/en-us/sections/360001186971-Release-Changelogs
  - At research time the index lists 26.63 and 26.62 hotfixes above 26.60, with 26.30 still listed as an earlier release.
- Microsoft Learn, Script API Reference: https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/?view=minecraft-bedrock-stable
  - Use official API reference for each event, method and UI class. Do not invent methods or assume beta APIs are stable.
- Microsoft Learn, Script Module Versioning: https://learn.microsoft.com/en-us/minecraft/creator/documents/scripting/versioning?view=minecraft-bedrock-stable
  - Stable, beta and internal module tracks differ; prefer stable APIs for distributable packs.
- Microsoft Learn, Item Definition Properties: https://learn.microsoft.com/en-us/minecraft/creator/reference/content/itemreference/examples/itemdefinition?view=minecraft-bedrock-stable
  - Creative category is an item-definition property. Explicitly set the intended category for every fruit item; keep menu-granted move items hidden only where intended.

### Compatibility decision
Primary development target is the current 26.63 release line using stable APIs available from 26.60. Do not claim compatibility with a user's older 26.30 client unless a dedicated compatibility build passes. The original pack baseline has a 1.21.60 minimum and stable API dependencies 2.8.0/2.1.0; the project must be tested before raising or lowering these values.

## 2. Blox Fruits as a systems reference

- Blox Fruits Update 30 tracker: https://rblxguide.com/games/blox-fruits/update-tracker
- Update 30 notes: https://bloxfruitswiki.org/wiki/update-30/
- Pro Game Guides Update 30 overview: https://progameguides.com/roblox/blox-fruits-update-30-release-date/

Research findings from the latest indexed update:
- Update 30 is reported as the latest numbered major update in the current tracker, with a First Sea rework, Magnet fruit, Advanced Combat and Island Secrets/extended progression.
- Use these as system-design references: ability-specific forms, a power/charge resource, distinct style progression, world exploration secrets, trainer/boss milestone unlocks, and a progression route with more than raw level grinding.
- Do not reproduce Roblox UI, proprietary assets, game code or exact numerical balance. Translate the underlying design patterns to Bedrock and One Piece lore.

### Video reference status
Public showcase search surfaced short Combat V2 / Advanced Combat clips and Magnet fruit showcase listings. The current research session could index pages and metadata but could not reliably retrieve the actual frames. These are **unwatched references**, not visually verified observations. Do not claim to have studied their animation frame-by-frame.

## 3. One Piece Haki mechanics

- One Piece Wiki, Observation Haki: https://onepiece.fandom.com/wiki/Haki/Observation_Haki
  - Presence, strength/emotion sensing and limited precognition; anime/manga visual cues vary, so Observation should not be represented as a permanent giant aura.
- The Grand Line Archives, Chapter 894 / Future Sight: https://www.grandlinearchives.com/chapters/894
  - Rayleigh's explanation establishes sensing intent and limited future sight; Katakuri's composure is an important condition.
- The Grand Line Archives, Haki: https://www.grandlinearchives.com/world/haki
  - Summarizes Ryuo flow/emission and internal destruction (Wano chapters 940 and 947), and advanced Conqueror's infusion (chapter 1010).
- One Piece Wiki, Armament Haki: https://onepiece.fandom.com/wiki/Haki/Armament_Haki
  - Notes stamina/depletion limits and the need for physical strength independent of Haki.
- One Piece Wiki, Haki: https://onepiece.fandom.com/wiki/Haki
  - Overview of three colours and their broad roles.

### Translation rules for this add-on
- Busoshoku: physical hardening, emission/flow and internal destruction are distinct mastery stages.
- Kenbunshoku: presence/threat reading and future sight are distinct tiers; future sight is short and requires focus.
- Haoshoku: basic release pressures weaker-willed opponents; advanced infusion is a rare high-tier application. A clash should be more than a large damage radius.
- Haki has costs, recovery and counterplay. Do not turn every advanced effect into universal Devil Fruit cancellation.

## 4. Fruit research queue

Each fruit must have a separate research sheet before implementation:
- Canon source scene/ability and name.
- Core fantasy and gameplay role.
- Move list and unlock order.
- Range, area, duration, targeting, resource cost and cooldown.
- Visual sequence: idle/passive, activation, charge, travel, impact, lingering field, end/cleanup.
- Counters, limitations and environmental interactions.
- Minecraft implementation path and low-end device fallback.

Priority: Gasu Gasu, Mero Mero, Kage Kage, then the original Mythical Zoan concept. No ability is considered researched merely because its name is known.

## 5. Visual asset research and production

Use anime/manga panels and public gameplay showcases as visual analysis references, then create original Bedrock-friendly assets:
- Blockbench for geometry, player attachments and custom entities.
- Snowstorm for particle prototyping.
- Resource Pack animation controllers for state transitions.
- Sound design through original/appropriately licensed audio.
- Avoid frame extraction or redistributing copyrighted footage/audio/textures.

Every effect needs a low-end Android budget: particle count, emitter rate, lifetime, render distance, entity count, tick frequency and cleanup plan.
