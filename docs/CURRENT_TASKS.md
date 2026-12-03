# Current Tasks

This checklist tracks the active implementation order defined in `AGENTS.md`. The broader roadmap remains in `IMPLEMENTATION_ROADMAP.md`.

## Completed baseline

- [x] Recover and inventory the original Behavior Pack and Resource Pack.
- [x] Establish the project baseline, manifests, namespace, fruit-ID and architecture map.
- [x] Complete the documented static JSON/JavaScript audit and packaging baseline.
- [x] Document gameplay direction, known issues, implementation roadmap and work status.

> Baseline completion means the repository/source audit is documented. It does **not** mean the add-on has passed an in-game import, world-load or runtime test.

## Active priorities

- [ ] Diagnose the hotbar / fruit skill visibility issue; identify and document the root cause before changing code.
  - [ ] Trace fruit acquisition, skill unlocks, skill-item grants, inventory placement and item-use dispatch.
  - [ ] Check item identifiers, registry entries, RP references and inventory-add results.
  - [ ] Test empty/full inventory, death/respawn, reconnect, fruit switching and awakening in the target Bedrock client.
- [ ] Implement Gasu Gasu no Mi as the first complete new-fruit vertical slice.
  - [ ] Map the closest existing Logia implementation before adapting it.
  - [ ] Complete registry, fruit item, skills, scripts, entities, RP assets, localization, cooldowns and mastery.
  - [ ] Run static validation and record in-game test evidence or explicitly list untested items.
- [ ] Implement Mero Mero no Mi.
- [ ] Implement Kage Kage no Mi.
- [ ] Design and implement one original Mythical Zoan. Thunderbird remains provisional until explicitly selected.
- [ ] Expand broader systems in roadmap order: radial selector, inventory/equipment, Haki mastery, XP, bounty, quests, islands and progression.

## Completion rules

- [ ] Preserve the `op_asa:` namespace, existing fruit IDs, player properties, scoreboards and tags.
- [ ] Keep the existing status/skill menu working until a replacement has full feature parity.
- [ ] Never overwrite player inventory blindly.
- [ ] Record changed files, validation results, target-client tests and remaining limitations in `docs/WORK_STATUS.md`.
