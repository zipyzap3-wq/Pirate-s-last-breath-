# Reviewed Source Overlay

The overlay is based on the recovered complete Pirate's Breath 76.1.2 source archive. It contains the expanded first fruit batch and safe hotbar/status-slot handling.

## Rebuild and apply

From the repository root, after extracting the GitHub source chunks:

    python tools/extract_source_parts.py --source-dir . --index FILE_INDEX.csv --output build/source_export
    python tools/apply_source_overlay.py --workspace build/source_export

The first command reconstructs the indexed text/code workspace. The second copies reviewed fruit modules and applies two small patches to the original main.js and status_akumanomi.js.

For a complete installable build, use the recovered full source archive because the GitHub text chunks do not contain binary assets. The packaged 76.1.3 test build was built from the recovered full source ZIP.

## Changes

- Shared combat helpers for aimed attacks, forward arcs, particle trails/rings, effects, damage and knockback.
- Gasu: persistent poison cloud, moving gas veil, piercing gas lance and oxygen-deprivation field.
- Mero: heart shot, charm arrow, Femur kick and Mero Mero Mellow pulse.
- Kage: shadow bind, bat swarm, shadow spear and stealth/afterimage.
- Thunderbird: electric clap, dash, thunder roar and timed combat form.
- Skill grants prefer hotbar slots 0–7; slot 8 is reserved.
- Startup slot-8 restoration preserves an existing item by moving it to another empty slot. If the inventory is full, it does not overwrite the item.

The overlay reuses existing RP assets and vanilla particles. It does not fabricate new binary art.

## Validation and packaging

    python -m unittest discover -s tests -v
    node --experimental-default-type=module --test tests/hotbar_utils.test.js
    python tools/bedrock_audit.py --project build/source_export --report build/audit-report.json
    python tools/package_mcaddon.py --workspace build/source_export --version 76.1.3

Static validation is not a substitute for launching the add-on in Minecraft Bedrock 26.30 on Android.
