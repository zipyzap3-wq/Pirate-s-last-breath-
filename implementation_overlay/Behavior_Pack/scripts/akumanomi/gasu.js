import { system } from "@minecraft/server";
import {
    isFruitUser,
    playFruitCast,
    getAimTarget,
    getNearbyTargets,
    spawnParticleRing,
    spawnParticleLine,
    damageTarget,
    knockbackAway
} from "./new_fruit_combat";

const FRUIT_ID = 41;

/** Gasu Cloud: a lingering poison field placed at the aimed location. */
export function gasu_cloud(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.gasu.cast", "random.fizz");

    const dimension = player.dimension;
    const aim = getAimTarget(player, 15);
    const center = { x: aim.location.x, y: aim.location.y + 0.25, z: aim.location.z };
    let elapsed = 0;

    const runId = system.runInterval(() => {
        elapsed += 10;
        try {
            dimension.spawnParticle("minecraft:basic_smoke_particle", center);
            spawnParticleRing(dimension, center, 2.4, "minecraft:large_smoke_particle", 7, 0.1);

            if (elapsed % 20 === 0) {
                for (const target of getNearbyTargets(player, center, 3.4)) {
                    damageTarget(player, target, 1, [
                        { id: "poison", duration: 35, amplifier: 0 },
                        { id: "slowness", duration: 30, amplifier: 0, showParticles: false }
                    ]);
                }
            }
        } catch {}

        if (elapsed >= 120) system.clearRun(runId);
    }, 10);
}

/** Gasu Veil: concealment and a moving weakening gas shroud. */
export function gasu_veil(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.gasu.cast", "mob.endermen.portal");

    const duration = 100;
    try {
        player.addEffect("invisibility", duration, { amplifier: 0, showParticles: false });
        player.addEffect("speed", duration, { amplifier: 1, showParticles: false });
        player.addEffect("slow_falling", duration, { amplifier: 0, showParticles: false });
    } catch {}

    let elapsed = 0;
    const dimension = player.dimension;
    const runId = system.runInterval(() => {
        elapsed += 10;
        try {
            if (!player.isValid()) {
                system.clearRun(runId);
                return;
            }
            const center = player.location;
            dimension.spawnParticle("minecraft:basic_smoke_particle", {
                x: center.x, y: center.y + 1, z: center.z
            });
            spawnParticleRing(dimension, center, 1.5, "minecraft:mobspell_emitter", 6, 0.8);

            for (const target of getNearbyTargets(player, center, 3.2)) {
                target.addEffect("slowness", 25, { amplifier: 1, showParticles: false });
                target.addEffect("weakness", 25, { amplifier: 0, showParticles: false });
            }
        } catch {}

        if (elapsed >= duration) system.clearRun(runId);
    }, 10);
}

/** Gasu Lance: a narrow compressed-gas jet that pierces the first target. */
export function gasu_lance(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.gasu.cast", "mob.blaze.shoot");

    const aim = getAimTarget(player, 19);
    const start = player.getHeadLocation();
    spawnParticleLine(player.dimension, start, aim.location, "minecraft:mobspell_emitter", "minecraft:large_smoke_particle", 1.0, 24);

    if (aim.target) {
        damageTarget(player, aim.target, 10, [
            { id: "poison", duration: 80, amplifier: 0 },
            { id: "weakness", duration: 60, amplifier: 1 }
        ]);
        knockbackAway(player, aim.target, 0.7, 0.18);
        try { player.dimension.spawnParticle("minecraft:huge_explosion_emitter", aim.location); } catch {}
    } else {
        try { player.dimension.spawnParticle("minecraft:large_smoke_particle", aim.location); } catch {}
    }
}

/** Gasu Oxygen: an oxygen-deprivation field that suppresses and damages targets. */
export function gasu_oxygen(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.gasu.cast", "mob.wither.spawn");

    const dimension = player.dimension;
    const center = getAimTarget(player, 14).location;
    let elapsed = 0;

    const runId = system.runInterval(() => {
        elapsed += 10;
        try {
            dimension.spawnParticle("minecraft:mobspell_emitter", center);
            spawnParticleRing(dimension, center, 3.2, "minecraft:large_smoke_particle", 10, 0.1);

            if (elapsed % 20 === 0) {
                for (const target of getNearbyTargets(player, center, 4.4)) {
                    damageTarget(player, target, 2, [
                        { id: "blindness", duration: 25, amplifier: 0, showParticles: false },
                        { id: "weakness", duration: 30, amplifier: 1, showParticles: false },
                        { id: "slowness", duration: 30, amplifier: 2, showParticles: false },
                        { id: "mining_fatigue", duration: 30, amplifier: 1, showParticles: false }
                    ]);
                }
            }
        } catch {}

        if (elapsed >= 80) {
            try { dimension.spawnParticle("minecraft:huge_explosion_emitter", center); } catch {}
            system.clearRun(runId);
        }
    }, 10);
}
