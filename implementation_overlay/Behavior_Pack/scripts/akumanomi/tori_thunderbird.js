import { system } from "@minecraft/server";
import {
    isFruitUser,
    playFruitCast,
    getNearbyTargets,
    spawnParticleLine,
    spawnParticleRing,
    damageTarget,
    knockbackAway
} from "./new_fruit_combat";

const FRUIT_ID = 44;

/** Thunderbird Clap: an electric shockwave that throws back nearby enemies. */
export function thunderbird_clap(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.tori_thunderbird.cast", "ambient.weather.thunder");
    const center = { x: player.location.x, y: player.location.y + 0.7, z: player.location.z };
    spawnParticleRing(player.dimension, center, 4.5, "minecraft:electric_spark_particle", 16, 0);
    for (const target of getNearbyTargets(player, center, 7)) {
        damageTarget(player, target, 6, [
            { id: "slowness", duration: 45, amplifier: 1 },
            { id: "weakness", duration: 35, amplifier: 0 }
        ]);
        knockbackAway(player, target, 0.85, 0.28);
    }
}

/** Thunderbird Dive: a short aerial dash that cuts a charged path through foes. */
export function thunderbird_dive(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.tori_thunderbird.cast", "elytra.loop");

    const start = { x: player.location.x, y: player.location.y + 0.7, z: player.location.z };
    const direction = player.getViewDirection();
    try {
        player.applyKnockback(
            { x: direction.x * 1.35, z: direction.z * 1.35 },
            Math.max(0.2, direction.y * 1.0)
        );
    } catch {}

    system.runTimeout(() => {
        try {
            if (!player.isValid()) return;
            const stop = { x: player.location.x, y: player.location.y + 0.7, z: player.location.z };
            spawnParticleLine(player.dimension, start, stop, "minecraft:electric_spark_particle", "minecraft:critical_hit_emitter", 0.8, 18);
            const dx = stop.x - start.x;
            const dy = stop.y - start.y;
            const dz = stop.z - start.z;
            const travel = Math.sqrt(dx * dx + dy * dy + dz * dz);
            const midpoint = {
                x: (start.x + stop.x) / 2,
                y: (start.y + stop.y) / 2,
                z: (start.z + stop.z) / 2
            };
            for (const target of getNearbyTargets(player, midpoint, travel / 2 + 2.5)) {
                damageTarget(player, target, 8, [
                    { id: "weakness", duration: 50, amplifier: 1 },
                    { id: "slowness", duration: 35, amplifier: 0 }
                ]);
                knockbackAway(player, target, 0.55, 0.2);
            }
        } catch {}
    }, 4);
}

/** Thunderbird Roar: a forward thunder cone that breaks enemy momentum. */
export function thunderbird_roar(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.tori_thunderbird.cast", "ambient.weather.thunder");
    const center = player.location;
    for (const target of getNearbyTargets(player, center, 10, true, 0.35)) {
        damageTarget(player, target, 10, [
            { id: "nausea", duration: 40, amplifier: 0 },
            { id: "weakness", duration: 65, amplifier: 1 },
            { id: "slowness", duration: 45, amplifier: 1 }
        ]);
        knockbackAway(player, target, 1.0, 0.3);
        try {
            player.dimension.spawnParticle("minecraft:electric_spark_particle", {
                x: target.location.x, y: target.location.y + 1, z: target.location.z
            });
        } catch {}
    }
}

/** Thunderbird Form: a temporary winged combat form with a damaging electric aura. */
export function thunderbird_form(player) {
    if (!isFruitUser(player, FRUIT_ID)) return;
    playFruitCast(player, "animation.player.tori_thunderbird.cast", "ambient.weather.thunder");

    const duration = 280;
    try {
        player.setProperty("op_asa:akumanomi_type", 2);
        player.addEffect("speed", duration, { amplifier: 2, showParticles: false });
        player.addEffect("jump_boost", duration, { amplifier: 3, showParticles: false });
        player.addEffect("slow_falling", duration, { amplifier: 0, showParticles: false });
        player.addEffect("resistance", duration, { amplifier: 0, showParticles: false });
    } catch {}

    let elapsed = 0;
    const runId = system.runInterval(() => {
        elapsed += 10;
        try {
            if (!player.isValid() || player.getProperty("op_asa:akumanomi") !== FRUIT_ID) {
                system.clearRun(runId);
                return;
            }

            const center = player.location;
            const angle = Math.random() * Math.PI * 2;
            const radius = 0.7 + Math.random() * 0.9;
            player.dimension.spawnParticle("minecraft:electric_spark_particle", {
                x: center.x + Math.cos(angle) * radius,
                y: center.y + Math.random() * 1.8,
                z: center.z + Math.sin(angle) * radius
            });

            if (elapsed % 20 === 0) {
                for (const target of getNearbyTargets(player, center, 3.4)) {
                    damageTarget(player, target, 2, [
                        { id: "slowness", duration: 25, amplifier: 0 }
                    ]);
                }
            }
        } catch {}

        if (elapsed >= duration) {
            system.clearRun(runId);
            try {
                if (player.isValid() &&
                    player.getProperty("op_asa:akumanomi") === FRUIT_ID &&
                    player.getProperty("op_asa:akumanomi_type") === 2) {
                    player.setProperty("op_asa:akumanomi_type", 0);
                }
            } catch {}
        }
    }, 10);
}
