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

const FRUIT_ID = 43;

/** Kage Bind: pins the target's shadow and sharply limits movement. */
export function kage_bind(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.kage.cast", "mob.endermen.portal");
    const aim = getAimTarget(player, 15);
    spawnParticleRing(player.dimension, aim.location, 1.6, "minecraft:large_smoke_particle", 8, 0);
    if (aim.target) {
        damageTarget(player, aim.target, 3, [
            { id: "slowness", duration: 100, amplifier: 4 },
            { id: "weakness", duration: 80, amplifier: 1 }
        ]);
    }
}

/** Kage Bat: sends a swarm through the forward arc, striking several enemies. */
export function kage_bat(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.kage.cast", "mob.phantom.flap");
    const center = player.location;
    for (const target of getNearbyTargets(player, center, 9, true, 0.2)) {
        damageTarget(player, target, 7, [
            { id: "wither", duration: 45, amplifier: 0 },
            { id: "weakness", duration: 50, amplifier: 0 }
        ]);
        try {
            player.dimension.spawnParticle("minecraft:critical_hit_emitter", {
                x: target.location.x, y: target.location.y + 1, z: target.location.z
            });
        } catch {}
        knockbackAway(player, target, 0.35, 0.12);
    }
}

/** Kage Spear: a compressed shadow lance that pierces the first target. */
export function kage_spear(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.kage.cast", "random.explode");
    const aim = getAimTarget(player, 19);
    spawnParticleLine(player.dimension, player.getHeadLocation(), aim.location, "minecraft:large_smoke_particle", "minecraft:basic_smoke_particle", 0.9, 24);
    if (aim.target) {
        damageTarget(player, aim.target, 10, [
            { id: "wither", duration: 80, amplifier: 0 },
            { id: "weakness", duration: 60, amplifier: 1 }
        ]);
        knockbackAway(player, aim.target, 0.9, 0.22);
    }
}

/** Kage Doppel: a shadow afterimage that hides the user and disrupts nearby foes. */
export function kage_doppel(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.kage.cast", "mob.endermen.portal");
    const center = player.location;
    try {
        player.addEffect("invisibility", 100, { amplifier: 0, showParticles: false });
        player.addEffect("speed", 100, { amplifier: 2, showParticles: false });
        player.addEffect("resistance", 60, { amplifier: 0, showParticles: false });
        player.dimension.spawnParticle("minecraft:large_smoke_particle", {
            x: center.x, y: center.y + 1, z: center.z
        });
        spawnParticleRing(player.dimension, center, 2.0, "minecraft:large_smoke_particle", 12, 0.5);
    } catch {}
    for (const target of getNearbyTargets(player, center, 5)) {
        try {
            target.addEffect("blindness", 45, { amplifier: 0, showParticles: false });
            target.addEffect("slowness", 45, { amplifier: 1, showParticles: false });
        } catch {}
    }
}
