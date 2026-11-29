export function isFruitUser(player, fruitId) {
    try {
        return player.isValid() && player.getProperty("op_asa:akumanomi") === fruitId;
    } catch {
        return false;
    }
}

export function playFruitCast(player, animationId, soundId) {
    try {
        player.playAnimation(animationId, {
            controller: "controller.animation.player.root",
            nextState: "third_person",
            blendOutTime: 0.12,
            stopExpression: "q.any_animation_finished"
        });
    } catch {}
    try {
        player.dimension.playSound(soundId, player.location);
    } catch {}
}

export function getAimTarget(player, maxDistance = 16) {
    try {
        const hits = player.getEntitiesFromViewDirection({
            maxDistance,
            excludeFamilies: ["waza"],
            excludeTypes: ["item", "xp_orb"]
        });
        if (hits.length > 0) {
            const target = hits[0].entity;
            return {
                target,
                location: {
                    x: target.location.x,
                    y: target.location.y + 0.8,
                    z: target.location.z
                }
            };
        }
    } catch {}

    try {
        const hit = player.getBlockFromViewDirection({
            maxDistance,
            includeLiquidBlocks: false,
            includePassableBlocks: false
        });
        if (hit?.block) {
            const loc = hit.block.location;
            return {
                target: undefined,
                location: { x: loc.x + 0.5, y: loc.y + 0.6, z: loc.z + 0.5 }
            };
        }
    } catch {}

    const origin = player.getHeadLocation();
    const direction = player.getViewDirection();
    return {
        target: undefined,
        location: {
            x: origin.x + direction.x * maxDistance,
            y: origin.y + direction.y * maxDistance,
            z: origin.z + direction.z * maxDistance
        }
    };
}

export function getNearbyTargets(player, center, radius, forwardOnly = false, minDot = 0.25) {
    let targets = [];
    try {
        targets = player.dimension.getEntities({
            location: center,
            maxDistance: radius,
            excludeFamilies: ["waza"],
            excludeTypes: ["item", "xp_orb"]
        });
    } catch {
        return [];
    }

    const view = player.getViewDirection();
    return targets.filter(target => {
        if (target.id === player.id || target.typeId === "minecraft:item" || target.typeId === "minecraft:xp_orb") return false;
        if (!forwardOnly) return true;
        const dx = target.location.x - player.location.x;
        const dy = target.location.y - player.location.y;
        const dz = target.location.z - player.location.z;
        const distance = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1;
        return (dx * view.x + dy * view.y + dz * view.z) / distance >= minDot;
    });
}

export function spawnParticleLine(dimension, start, end, particleA, particleB = particleA, spacing = 1.1, maxSteps = 22) {
    const dx = end.x - start.x;
    const dy = end.y - start.y;
    const dz = end.z - start.z;
    const distance = Math.sqrt(dx * dx + dy * dy + dz * dz);
    const steps = Math.max(1, Math.min(maxSteps, Math.ceil(distance / spacing)));
    for (let i = 0; i <= steps; i++) {
        const t = i / steps;
        const point = {
            x: start.x + dx * t,
            y: start.y + dy * t,
            z: start.z + dz * t
        };
        try {
            dimension.spawnParticle(i % 3 === 0 ? particleA : particleB, point);
        } catch {}
    }
}

export function spawnParticleRing(dimension, center, radius, particle, count = 8, height = 0.2) {
    for (let i = 0; i < count; i++) {
        const angle = (Math.PI * 2 * i) / count;
        const point = {
            x: center.x + Math.cos(angle) * radius,
            y: center.y + height + Math.sin(i * 1.7) * 0.2,
            z: center.z + Math.sin(angle) * radius
        };
        try {
            dimension.spawnParticle(particle, point);
        } catch {}
    }
}

export function damageTarget(owner, target, amount, effects = []) {
    try {
        target.applyDamage(amount, { cause: "magic", damagingEntity: owner });
    } catch {
        try { target.applyDamage(amount, { cause: "magic" }); } catch {}
    }
    for (const effect of effects) {
        try {
            target.addEffect(effect.id, effect.duration, {
                amplifier: effect.amplifier ?? 0,
                showParticles: effect.showParticles ?? true
            });
        } catch {}
    }
}

export function knockbackAway(owner, target, strength = 0.45, vertical = 0.18) {
    try {
        const dx = target.location.x - owner.location.x;
        const dz = target.location.z - owner.location.z;
        const length = Math.sqrt(dx * dx + dz * dz) || 1;
        target.applyKnockback({ x: dx / length * strength, z: dz / length * strength }, vertical);
    } catch {}
}
