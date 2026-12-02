# 76.1.3 Patch Manifest

The 76.1.3 patch changes 60 text files relative to the 76.1.2 repair source:

- 51 files under `Behavior_Pack/items/00akumanomi/`: Creative inventory category declarations.
- `Behavior_Pack/manifest.json` and `Resource_Pack/manifest.json`: synchronized version bump to 76.1.3; UUIDs unchanged.
- `Behavior_Pack/scripts/akumanomi/new_fruit_common.js`: new shared combat/targeting/effect utility.
- `Behavior_Pack/scripts/akumanomi/gasu.js`
- `Behavior_Pack/scripts/akumanomi/mero.js`
- `Behavior_Pack/scripts/akumanomi/kage.js`
- `Behavior_Pack/scripts/akumanomi/tori_thunderbird.js`
- `Behavior_Pack/scripts/main.js`: Thunderbird hybrid jump-flap.
- `Behavior_Pack/scripts/status_akumanomi.js`: mastery persistence for IDs 0–44 and hotbar-first skill equip that protects slot 8.

No binary assets were changed in this patch. The existing 76.1.2 resource assets, fruit icons, skill icons, Thunderbird wing model and animation assets are reused.

The patch must be applied to the 76.1.2 repair source, not directly to the unmodified 76.0.0 original export.
