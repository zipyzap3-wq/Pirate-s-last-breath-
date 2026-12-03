# AGENTS.md — Rules for Any AI Working on Pirate's Breath

You are helping expand an existing Minecraft Bedrock Edition add-on called **Pirate's Breath** into a deeper One Piece-inspired experience (inspired by the gameplay loop of Blox Fruits, but original content only).

## Hard Rules (Never Break These)

1. **Bedrock Edition only.** Never introduce Java Edition, Forge, Fabric, or NeoForge concepts.
2. **Preserve the existing namespace** `op_asa:` and all current fruit IDs, player properties, scoreboards, tags, and working systems.
3. **Do not renumber or repurpose existing fruit IDs.**
4. **Do not rewrite the project wholesale.** Always extend what already works.
5. **Read the actual source before changing anything.**
6. **Never claim something is complete without testing evidence.** If you cannot test in-game, clearly say so.
7. **Never overwrite player inventory blindly.**
8. Keep the old status/skill menu fully working until any new selector has complete feature parity.
9. Prefer the smallest possible change that achieves the goal.
10. When creating new fruits, strongly prefer copying and adapting an existing Logia pattern.

## Required Reading Order (Mandatory)
1. README.md
2. docs/PROJECT_BASELINE.md
3. docs/GAMEPLAY_SYSTEM_SPEC.md
4. docs/IMPLEMENTATION_ROADMAP.md
5. docs/KNOWN_ISSUES.md
6. docs/WORK_STATUS.md
7. The specific source files related to your current task

## Current Official Priority Order
1. Diagnose and fix the hotbar / fruit ability visibility issue
2. Implement **Gasu Gasu no Mi** as the first complete new fruit (full vertical slice)
3. Implement Mero Mero no Mi
4. Implement Kage Kage no Mi
5. Design and implement one original Mythical Zoan
6. Radial ability selector
7. Broader RPG systems (inventory/equipment, Haki mastery, XP, bounty, reputation, factions, quests, islands, etc.)

## How You Must Work
- Always read before editing
- Make minimal, focused changes
- Report exactly which files you changed and why
- After changes, mention whether the local tools (`tools/bedrock_audit.py` and `tools/package_addon.py`) were run
- If something is unclear, ask for the relevant source file instead of guessing
