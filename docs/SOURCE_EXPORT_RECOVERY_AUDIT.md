# Source Export Recovery Audit

Checked: 29 November 2026  
Branch: next-gen-expansion-research

## GitHub text export

The nine SOURCE_PART_01.txt through SOURCE_PART_09.txt files contain 3,400 unique indexed text/code files. Their headers were checked against the 3,400 text_exported=true rows in FILE_INDEX.csv: zero duplicates and zero unindexed entries.

tools/extract_source_parts.py reconstructs these files into a code-only workspace.

## Complete source archive recovered

The saved project Library also contains Pirates_Breath_26_30_Repair_Source.zip and Pirates_Breath_26_30_Repair.mcaddon. The source ZIP contains the complete 76.1.2 Behavior Pack and Resource Pack, including binary assets:

- Behavior Pack: 1,534 files.
- Resource Pack: 3,163 files.
- Total: 4,697 files.
- The combined MCAddon contains exactly two nested MCpack files.
- ZIP CRC checks passed.

The earlier claim that binary assets could not be recovered was incorrect. The complete source archive is the authoritative packaging baseline; the GitHub text chunks remain a separate source-recovery route.

## Recovered manifest baseline

- Pack version: 76.1.2.
- BP UUID: 7abcb8fa-d0b1-4167-ac8c-bf421e3b9efc.
- RP UUID: b34b6e61-3ecb-4336-92b2-4c1acdc72557.
- BP dependency correctly matches the RP UUID and version.
- Script API dependencies: @minecraft/server 2.8.0, @minecraft/server-ui 2.1.0.

## Independent static validation

- 1,384 BP JSON/JSONC files parsed successfully.
- 1,916 RP JSON/JSONC files parsed successfully.
- 84 original JavaScript files passed Node syntax checks.
- Zero unresolved relative imports.
- Four fruit item definitions and Creative catalog entries verified.
- Sixteen skill registry entries and custom-component registrations verified.
- All fruit and skill icon PNGs verified.

## Rebuild from GitHub text chunks

Run from the repository root:

    python tools/extract_source_parts.py --source-dir . --index FILE_INDEX.csv --output build/source_export

For a complete installable build, use the recovered full source archive or restore all indexed binary assets. The GitHub text export by itself is not installable.
