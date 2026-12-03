# Current Tasks

This checklist follows the official priority order in `AGENTS.md`. The full staging and acceptance gates are documented in `IMPLEMENTATION_ROADMAP.md`.

## Completed foundation baseline

- [x] Recover and inventory the original Behavior Pack and Resource Pack.
- [x] Establish the project baseline, manifests, namespace, fruit-ID and architecture map.
- [x] Complete the documented static JSON/JavaScript audit and packaging baseline.
- [x] Document gameplay direction, known issues, implementation roadmap and work status.
- [x] Add mandatory repository-wide AI rules in `AGENTS.md`.
- [x] Add AI onboarding, Bedrock-only scope, source-export warning and Codespaces guidance to `README.md`.
- [x] Create prioritized task tracking and GitHub work issues.

> Baseline completion refers to the documented source audit and repository foundation. It does **not** mean the add-on has passed an in-game import, world-load or runtime test.

## Official implementation priorities

- [ ] **1. Diagnose and fix hotbar / fruit ability visibility.**
  - [ ] Trace fruit acquisition, exact fruit IDs, skill unlocks, skill-item grants and item-use dispatch.
  - [ ] Inspect inventory-add results, hotbar placement and full/empty inventory behavior.
  - [ ] Check item identifiers, registries, Resource Pack references and pack UUID/version state.
  - [ ] Reproduce and test empty/full inventory, death/respawn, reconnect, fruit switching and awakening.
  - [ ] Record the confirmed root cause and regression evidence before/after the minimal fix.
- [ ] **2. Implement Gasu Gasu no Mi as the first complete new-fruit vertical slice.**
  - [ ] Study the closest existing Logia pattern before editing.
  - [ ] Complete registry, fruit item, skills, scripts, needed entities, Resource Pack assets, localization, cooldowns and mastery progression.
  - [ ] Run static validation and target-client tests; document anything that cannot be tested.
- [ ] **3. Implement Mero Mero no Mi.**
- [ ] **4. Implement Kage Kage no Mi.**
- [ ] **5. Design and implement one original Mythical Zoan.** Thunderbird remains provisional until explicitly selected.
- [ ] **6. Research and implement the radial ability selector.** Preserve the existing menu until complete feature parity is proven.
- [ ] **7. Expand broader RPG systems:** inventory/equipment, Haki mastery, XP, bounty, reputation, factions, quests, islands and progression.

## Completion and safety checks

- [ ] Preserve `op_asa:`, all existing fruit IDs, player properties, scoreboards, tags and working systems.
- [ ] Never overwrite player inventory blindly.
- [ ] Keep the old status/skill menu fully working until a replacement has complete feature parity.
- [ ] Record changed files, audit/package tool results, validation evidence, target-client tests and limitations in `docs/WORK_STATUS.md`.
