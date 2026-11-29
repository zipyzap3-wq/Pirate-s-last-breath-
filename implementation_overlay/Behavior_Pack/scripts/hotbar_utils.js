/**
 * Find a free skill slot in the visible hotbar.
 * Slot 8 is intentionally reserved for the Status/Haki menu.
 */
export function findFirstEmptySkillHotbarSlot(container) {
    if (!container) return -1;
    for (let slot = 0; slot < 8; slot++) {
        if (container.getItem(slot) == null) return slot;
    }
    return -1;
}

/**
 * Find a free inventory slot without touching a reserved slot.
 */
export function findFirstEmptyInventorySlot(container, reservedSlot = 8, slotCount = 36) {
    if (!container) return -1;
    for (let slot = 0; slot < slotCount; slot++) {
        if (slot === reservedSlot) continue;
        if (container.getItem(slot) == null) return slot;
    }
    return -1;
}
