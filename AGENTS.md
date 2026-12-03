# AGENTS.md — Rules for Any AI Working on Pirate's Breath

You are helping expand an existing Minecraft Bedrock Edition add-on called **Pirate's Breath** into a deeper One Piece-inspired experience.

## Hard Rules (Never Break These)

1. **Bedrock Edition only.** Do not introduce Java Edition concepts, Forge, Fabric, or NeoForge.
2. **Preserve the existing namespace** `op_asa:` and all current fruit IDs, player properties, scoreboards, and tags.
3. **Do not renumber or repurpose existing fruit IDs.**
4. **Do not rewrite the project wholesale.** Extend what already works.
5. **Read the actual source before changing it.**
6. **Never claim something is complete without testing evidence.** If you cannot test in-game, say so clearly.
7. **Never overwrite player inventory blindly.**
8. Keep the old status/skill menu working until any new selector has full feature parity.

## Required Reading Order
1. README.md
2. docs/PROJECT_BASELINE.md
3. docs/GAMEPLAY_SYSTEM_SPEC.md
4. docs/IMPLEMENTATION_ROADMAP.md
5. docs/KNOWN_ISSUES.md
6. docs/WORK_STATUS.md
7. The specific source files related to the task.

## Current Priority Order
1. Diagnose and fix the hotbar / fruit ability visibility issue (see docs/KNOWN_ISSUES.md).
2. Implement **Gasu Gasu no Mi** as the first complete new fruit (full vertical slice).
3. Add Mero Mero no Mi and Kage Kage no Mi.
4. Design and implement one original Mythical Zoan.
5. Broader systems (radial selector, inventory/equipment, Haki, XP, bounty, quests, islands).

## How to Work
- Make the smallest possible change that achieves the goal.
- Prefer copying and adapting an existing Logia pattern for new fruits.
- Report exactly what files you changed and why.
- If something is unclear, ask for the relevant source file instead of guessing.
