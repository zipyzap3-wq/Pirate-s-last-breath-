# Source Export Recovery Audit

**Checked:** 29 November 2026  
**Branch:** \`next-gen-expansion-research\`

## Verified repository evidence

The nine \`SOURCE_PART_01.txt\` through \`SOURCE_PART_09.txt\` files are present and non-empty. They were read through the GitHub Contents API because the repository file-fetch endpoint returned an empty body for these large files.

| Check | Result |
|---|---:|
| Indexed rows marked \`text_exported=true\` | 3,400 |
| File headers found across nine chunks | 3,400 |
| Unique source headers | 3,400 |
| Duplicate source headers | 0 |
| Headers absent from the text-export index | 0 |

The earlier statement that the nine source files were empty was incorrect. The repository README and AI Studio handoff documents repeated that incorrect statement and are being corrected.

## What is available

- All 3,400 indexed text/code files, including the original BP and RP manifests, JavaScript, JSON/JSONC and other exported text resources.
- \`FILE_INDEX.csv\`, which inventories 4,633 original pack files.
- Exact original script patterns for fruit registration, skill menus, inventory helpers, Haki, status menus and custom item components.

## What is still missing

The source chunks do not embed binary assets. The index marks those assets as not text-exported. The original full BP/RP archives are not present in this repository tree, so a code-only extraction cannot produce a complete installable MCAddon.

## Rebuild the text/code workspace

Run from the repository root:

\`\`\`bash
python tools/extract_source_parts.py --source-dir . --index FILE_INDEX.csv --output build/source_export
\`\`\`

The tool validates every extracted header against the file index, rejects duplicates and missing indexed text files, blocks unsafe paths, and refuses to overwrite an existing output by default.

The resulting folders are:

- \`build/source_export/behavior_packs/Pirate's_Breath_BP/\`
- \`build/source_export/resource_packs/Pirate's_Breath_RP/\`

**Important:** this is a source-recovery workspace, not a complete Bedrock pack. Restore the original binary assets before packaging or claiming runtime readiness.

## Next implementation work

1. Extract the 3,400 text/code files into a reproducible workspace.
2. Audit the actual source files and their callers before editing.
3. Diagnose the hotbar issue through fruit acquisition, skill unlock, item grant, inventory placement, item-use dispatch and ability handler.
4. Implement changes as a separate overlay/patch against the recovered source tree.
5. Restore binary assets, then run cross-pack audit, Creator Tools validation, packaging and Android in-game tests.
