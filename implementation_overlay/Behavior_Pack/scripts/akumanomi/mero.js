import {
    isFruitUser,
    playFruitCast,
    getAimTarget,
    getNearbyTargets,
    spawnParticleLine,
    spawnParticleRing,
    damageTarget,
    knockbackAway
} from "./new_fruit_combat";

const FRUIT_ID = 42;

/** Mero Mero Pistol: a precise heart shot that charms one target. */
export function mero_pistol(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.mero.cast", "random.orb");
    const aim = getAimTarget(player, 16);
    spawnParticleLine(player.dimension, player.getHeadLocation(), aim.location, "minecraft:heart_particle", "minecraft:heart_particle", 1.2, 18);
    if (aim.target) {
        damageTarget(player, aim.target, 4, [
            { id: "slowness", duration: 70, amplifier: 1 },
            { id: "weakness", duration: 60, amplifier: 0 }
        ]);
    }
}

/** Mero Mero Arrow: a stronger piercing shot with a longer charm lock. */
export function mero_arrow(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.mero.cast", "random.anvil_land");
    const aim = getAimTarget(player, 19);
    spawnParticleLine(player.dimension, player.getHeadLocation(), aim.location, "minecraft:heart_particle", "minecraft:critical_hit_emitter", 1.0, 22);
    if (aim.target) {
        damageTarget(player, aim.target, 7, [
            { id: "slowness", duration: 100, amplifier: 3 },
            { id: "weakness", duration: 80, amplifier: 1 },
            { id: "blindness", duration: 35, amplifier: 0, showParticles: false }
        ]);
    }
}

/** Mero Mero Femur: a close-range sweeping kick that knocks targets away. */
export function mero_femur(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.mero.cast", "mob.player.attack.strong");
    const center = player.location;
    spawnParticleRing(player.dimension, center, 3.5, "minecraft:heart_particle", 12, 0.9);
    for (const target of getNearbyTargets(player, center, 5, true, 0.1)) {
        damageTarget(player, target, 9, [
            { id: "nausea", duration: 30, amplifier: 0 },
            { id: "slowness", duration: 25, amplifier: 1 }
        ]);
        knockbackAway(player, target, 1.0, 0.25);
    }
}

/** Mero Mero Mellow: a wide charm pulse that briefly petrifies the crowd. */
export function mero_mellow(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.mero.cast", "random.levelup");
    const center = { x: player.location.x, y: player.location.y + 0.8, z: player.location.z };
    spawnParticleRing(player.dimension, center, 6.5, "minecraft:heart_particle", 18, 0);
    try { player.dimension.spawnParticle("minecraft:heart_particle", center); } catch {}
    for (const target of getNearbyTargets(player, center, 8.0)) {
        damageTarget(player, target, 5, [
            { id: "slowness", duration: 120, amplifier: 4 },
            { id: "weakness", duration: 80, amplifier: 1 },
            { id: "blindness", duration: 45, amplifier: 0, showParticles: false }
        ]);
    }
}
