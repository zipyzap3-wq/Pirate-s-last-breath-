# Hotbar Skill-Item Investigation

**Status:** Source diagnosis confirmed; fix is proposed and not yet applied to the original pack.

## Actual source files inspected

All source below was retrieved from the verified SOURCE_PART_02.txt export on next-gen-expansion-research.

### Current selection path

1. BP/scripts/status_akumanomi.js builds the fruit skill form from getMySkillData(player, akuma, akumaType).
2. A skill is listed when its required fruit mastery level is met.
3. The menu checks whether the skill item exists anywhere in the player's inventory/equipment.
4. Selecting a skill calls giveSkillItem() when the item is not already present.
5. giveSkillItem() chooses the normal or _end transformation item and calls giveCommand(player, giveItemId, 1, true, "inventory").
6. BP/scripts/function.js implements giveCommand() with inventoryComp.container.addItem(giveItemStack). It does not select a hotbar slot.
7. hasSkillItemInInventory() scans inventory slots 0 through 35, then equipment. Therefore it considers a skill owned even when it is in the main inventory rather than the hotbar.
8. Item use is dispatched by custom components registered in BP/scripts/customComp/customComp_item.js; the corresponding fruit handlers are already part of the existing architecture.

## Confirmed behavior and likely symptom

**Confirmed:** the current skill grant path does not explicitly prioritize hotbar slots. It delegates placement to Container.addItem(). The menu's ownership check includes all 36 inventory slots, not just the nine hotbar slots.

**Likely explanation:** if the hotbar has no free slot but the main inventory does, a newly selected skill can be stored in the main inventory. The skill then appears as owned in the fruit menu but is not immediately visible on the hotbar.

This is a source-level explanation, not proof that it is the only cause of every reported missing-skill case. Item definitions, component registration, pack load errors and the exact player's inventory state still need runtime checks.

## Proposed minimal fix

patches/hotbar_skill_hotbar_first.patch changes only giveSkillItem():

- Prefer the first empty hotbar slot (0–8).
- Never overwrite an occupied slot.
- Preserve the original main-inventory fallback when the hotbar is full.
- Preserve the existing keep-on-death and inventory-lock settings.
- Leave general-purpose giveCommand() unchanged so unrelated systems do not change their item-placement behavior.

The patch is a proposal. It has not been applied to the authoritative source or tested in Minecraft. After source extraction, run `git apply patches/hotbar_skill_hotbar_first.patch` from the repository root to apply it only to the generated development copy at `build/source_export/behavior_packs/Pirate's_Breath_BP/`. Then run static checks and test:
- empty hotbar;
- partially occupied hotbar;
- full hotbar with free main inventory;
- completely full inventory;
- toggling a skill off and on;
- transformed skills that use the _end item;
- death and reconnect persistence.

## Remaining diagnostic checks

- Confirm every affected item JSON uses the expected op_asa: identifier and custom component.
- Confirm the custom component is registered once and calls the intended handler.
- Confirm the relevant item atlas key and PNG exist in the restored RP.
- Test the same scenarios on the user's target Android Bedrock build.

No item should be deleted, replaced or silently moved to force a hotbar layout.