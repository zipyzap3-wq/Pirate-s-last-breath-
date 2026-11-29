# Google AI Studio — Master Project Brief

You are extending the existing Pirate's Breath Minecraft Bedrock add-on. Use its actual BP/RP package as the exact architectural template. Do not replace it with an unrelated fresh project.

## Read order
1. README.md
2. docs/PROJECT_BASELINE.md
3. docs/NEXT_GEN_MASTER_PLAN.md
4. docs/GAMEPLAY_SYSTEM_SPEC.md
5. docs/HAKI_PROGRESSION_AND_VISUALS.md
6. docs/STAT_MASTERY_AND_BUILD_SYSTEM.md
7. docs/IMPLEMENTATION_ROADMAP.md
8. docs/KNOWN_ISSUES.md
9. docs/RESEARCH_REGISTER.md
10. The actual source files involved in the task.

## Non-negotiable constraints
- Bedrock Edition only.
- Preserve namespace `op_asa:`, pack UUIDs, fruit IDs, player properties, scoreboards, tags and working systems.
- Do not renumber or repurpose existing fruit IDs.
- Do not rewrite the project wholesale.
- Read affected source files and callers before editing.
- Implement cross-pack features fully: BP logic/definitions plus RP assets, animations, particles, textures, sounds and localization.
- No fake/placeholder functionality described as complete.
- Never overwrite inventory blindly or lose player items.
- Keep old menu access until the new selector has full feature parity.
- Verify API availability against official Bedrock documentation and exact target version.
- Use Blox Fruits as a broad gameplay reference only; do not copy proprietary code/assets.
- Haki, fruit and fighting-style visuals must evolve with mastery while respecting mobile performance budgets.
- Add stat allocation and separate mastery tracks only after mapping existing saved player data.

## First objectives
1. Recover the 3,400 indexed text/code files with `python tools/extract_source_parts.py --source-dir . --index FILE_INDEX.csv --output build/source_export`. The nine source chunks are verified and non-empty. The complete original BP/RP archives and binary assets are still missing; do not claim the extracted code-only workspace is installable.
2. Find the exact cause of fruit abilities missing from the hotbar. Trace acquisition, fruit state, skill unlock, item grant, inventory slot, hotbar display, use event and ability dispatch.
3. Preserve and improve Busoshoku, Kenbunshoku, Haoshoku, Ryuo and existing infusion states.
4. Design a GTA V-inspired mobile-first radial quick-select with categories for fruit abilities, fighting styles, swords, guns, Haki, special abilities/movement, consumables and utility. Prototype supported UI first; do not assume a true floating overlay exists.
5. Build Gasu Gasu no Mi as the first complete new fruit vertical slice.
6. Add Mero Mero no Mi and Kage Kage no Mi.
7. Finalize and implement one original Mythical Zoan; Thunderbird is the current candidate, not a permanently locked decision.
8. Add fighting styles, stat allocation, mastery, inventory/equipment, XP, bounty, factions, quests, NPCs, bosses, islands, seas and travel.

## Required work method
Inspect source → map dependencies → design minimal compatible change → implement BP/RP assets → run static audit → run official Creator Tools validation → package → test in Bedrock → report exact results. If runtime testing cannot be performed, say so.

## Deterministic tools
- `python tools/bedrock_audit.py --project .`
- `python tools/package_addon.py --project .`
- Mojang Minecraft Creator Tools: https://mctools.dev
- Blockbench: https://www.blockbench.net/
- Snowstorm: https://snowstorm.app/

## Required report
List files changed, why each changed, features added, preserved behavior, validation output, actual in-game tests, target version/device, and remaining issues. Static checks are not runtime proof.
