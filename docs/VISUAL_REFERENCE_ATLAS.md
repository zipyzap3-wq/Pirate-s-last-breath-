# Visual Reference Atlas — Haki and Combat

**Captured:** 2026-11-29  
**Purpose:** Translate public visual references into original, Minecraft Bedrock-friendly effects. This atlas records static visual cues only; it does not claim full video/animation inspection.

## One Piece — Haki

### Busoshoku / Armament hardening
- Reference: [Beebom — One Piece Haki types and subforms](https://beebom.com/one-piece-haki-types-and-subforms-explained/)
- Reference still: [Armament Haki image](https://static.beebom.com/wp-content/uploads/2022/11/armament.jpg?w=640)
- Observed visual cue: localized glossy dark coating on the arm, with a readable boundary between coated and uncoated body parts.
- Bedrock translation: apply a limb/weapon overlay or attachable only to the selected region; add a short edge glint and impact sparks. Avoid turning the entire player model into a permanently black silhouette.

### Kenbunshoku / Observation and future sight
- Reference: [Katakuri Future Sight still](https://www.myinstants.com/media/instants_images/future-sight-katakuri.jpeg)
- Reference: [One Piece Wiki — Observation Haki](https://onepiece.fandom.com/wiki/Haki/Observation_Haki)
- Observed visual cue: focused red eye highlight and directional red streaks; the power is a perception/focus effect, not a constant large body aura.
- Bedrock translation: brief eye/face cue where supported, thin directional scan, and a short translucent afterimage/attack-lane ghost for advanced future sight. Keep it local to the player and target direction.

### Haoshoku / advanced Conqueror's clash
- Reference: [ABEMA — One Piece Wano episode 1033 still](https://abema.tv/video/episode/5-38_s27_p1033)
- Reference still: [Haki clash image](https://image.p-c2-x.abema-tv.com/image/programs/5-38_s27_p1033/thumb002.png?background=000000&fit=fill&height=432&quality=75&version=1770438615&width=768)
- Observed visual cue: red-violet and dark lightning around the striking limb, strong contrast, concentrated energy at the contact/clash point.
- Bedrock translation: short black/dark-violet lightning arcs following the attack path; a central collision flash; an expanding pressure ring; dust and bounded cosmetic debris. Avoid continuous screen-filling lightning.

## Blox Fruits — modern action-game presentation

### Magnet transformation / Update 30 reference
- Reference: [Games.gg — Blox Fruits Update 30](https://games.gg/ru/roblox/guides/blox-fruits-update-30-%D0%B3%D0%B0%D0%B9%D0%B4-%D0%BF%D0%BE-magnet-fruit-%D0%B8-%D0%BF%D0%B5%D1%80%D0%B5%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B5-sea-1/)
- Reference still: [Magnet/mech update image](https://games.gg/cdn-cgi/image/width%3D1920%2Cquality%3D75%2Cformat%3Dauto%2Cfit%3Dscale-down%2Cmetadata%3Dnone%2Conerror%3Dredirect/https%3A/assets.games.gg/Meta_Image_2026_09_09_T044615_669_e0b2b61c9b.png)
- Observed visual cue: a distinct transformation silhouette, bright concentrated blue energy channels, metallic surfaces and an immediately readable power-state change.
- Bedrock translation: new Zoan forms should visibly change silhouette/geometry and use a consistent palette; charge/energy accents should be concentrated around active joints, wings or attack emitters rather than scattered randomly.

## Shared art direction rules

1. **Silhouette first:** transformation and weapon changes must be readable at Minecraft camera distance.
2. **One identity per discipline:** Busoshoku = material/coating; Kenbunshoku = perception/ghosting; Haoshoku = pressure/lightning/clash.
3. **Effects have phases:** anticipation → activation → travel → impact → lingering field → cleanup.
4. **Mastery changes presentation:** stronger tiers unlock richer signatures, not simply more particles.
5. **Performance budget:** cap emitters, particle rate, temporary entities, scan cadence and effect lifetime. Provide a reduced-effects fallback for Android.
6. **Mechanics remain authoritative:** particles and animations communicate a server-confirmed result; they do not decide hit detection.
7. **Create original assets:** use the references for shape language and timing ideas; do not extract and redistribute anime frames, soundtrack or proprietary game assets.

## Verification boundary

The images above are static stills found through public image search. The linked video showcases remain unwatched where direct frames were unavailable. Animation timing, exact frame sequence and sound design still require accessible footage or in-game testing.
