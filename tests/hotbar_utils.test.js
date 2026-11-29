import test from "node:test";
import assert from "node:assert/strict";
import {
    findFirstEmptySkillHotbarSlot,
    findFirstEmptyInventorySlot
} from "../implementation_overlay/Behavior_Pack/scripts/hotbar_utils.js";

function makeContainer(emptySlots = []) {
    const slots = Array.from({ length: 36 }, () => ({ typeId: "test:occupied" }));
    for (const slot of emptySlots) slots[slot] = undefined;
    return { getItem(slot) { return slots[slot]; } };
}

test("skill grants use the first free visible hotbar slot", () => {
    assert.equal(findFirstEmptySkillHotbarSlot(makeContainer([3, 8])), 3);
});

test("skill grants never use reserved status slot 8", () => {
    assert.equal(findFirstEmptySkillHotbarSlot(makeContainer([8, 12])), -1);
});

test("a full visible hotbar falls back instead of replacing an item", () => {
    assert.equal(findFirstEmptySkillHotbarSlot(makeContainer([9, 10])), -1);
});

test("status-slot recovery finds another free slot and skips slot 8", () => {
    assert.equal(findFirstEmptyInventorySlot(makeContainer([8, 9, 12]), 8, 36), 9);
});

test("status-slot recovery reports full inventory when no safe slot exists", () => {
    assert.equal(findFirstEmptyInventorySlot(makeContainer([8]), 8, 36), -1);
});
