# Empirical counterpart to pity_figure.py:
# From the formula, actually pull gacha many times and measure it.
# Each trial uses a different seed, so the numbers vary a bit run to run but stay close to the theoretical 62.3 warps (1.6%).
import random

BASE_5, SOFT_START, HARD_PITY = 0.006, 74, 90

def five_star_prob(pity):
    if pity < SOFT_START:
        return BASE_5
    return min(1.0, BASE_5 + 0.0585 * (pity - (SOFT_START - 1)))

def avg_warps_per_5star(rng, target_5stars):
    warps = pity = got = 0
    while got < target_5stars:
        warps += 1
        pity += 1
        if rng.random() < five_star_prob(pity) or pity >= HARD_PITY:
            pity = 0
            got += 1
    return warps / got

if __name__ == "__main__":
    print("theoretical: 62.34 warps per 5-star (1.604%)")
    print("-" * 46)
    for seed in range(5):
        avg = avg_warps_per_5star(random.Random(seed), 100000)
        print("trial %d: %.2f warps per 5-star  (%.3f%%)" % (seed, avg, 100/avg))
