import random

# Gacha Simulator
BASE_5, SOFT_START, HARD_PITY = 0.006, 74, 90

def five_star_prob(pity):
    if pity < SOFT_START:
        return BASE_5
    return min(1.0, BASE_5 + 0.0585 * (pity - (SOFT_START - 1)))

def simulate_warps(rng, n):
    # returns the raw 32-bit draws the client consumes, only these carry state info
    draws, pity, guaranteed = [], 0, False
    for _ in range(n):
        u = rng.getrandbits(32)
        draws.append(u)
        pity += 1
        if u / 2**32 < five_star_prob(pity) or pity >= HARD_PITY:
            pity = 0
            if not guaranteed:
                flip = rng.getrandbits(32)
                draws.append(flip)
                guaranteed = flip / 2**32 >= 0.5
            else:
                guaranteed = False
    return draws

# Invert the MT19937 tempering (all steps are linear over GF(2))
def _unshift_right(y, shift, mask=0xffffffff):
    x = 0
    for _ in range(0, 32, shift):
        x = y ^ ((x >> shift) & mask)
    return x & 0xffffffff

def _unshift_left(y, shift, mask):
    x = 0
    for _ in range(0, 32, shift):
        x = y ^ ((x << shift) & mask)
    return x & 0xffffffff

def untemper(y):
    y = _unshift_right(y, 18)
    y = _unshift_left(y, 15, 0xefc60000)
    y = _unshift_left(y, 7, 0x9d2c5680)
    y = _unshift_right(y, 11)
    return y & 0xffffffff

# Recover State from 624 consecutive outputs ---
def recover_state(outputs_624):
    assert len(outputs_624) >= 624
    state = [untemper(o) for o in outputs_624[:624]]
    return (3, tuple(state) + (624,), None)

def main():
    secret = random.Random(20261220)

    observed = [secret.getrandbits(32) for _ in range(624)]

    clone = random.Random()
    clone.setstate(recover_state(observed))

    # predict the next outputs and compare against the real generator
    N = 10000
    future    = [secret.getrandbits(32) for _ in range(N)]
    predicted = [clone.getrandbits(32)  for _ in range(N)]
    hits = sum(a == b for a, b in zip(future, predicted))

    print("pulls observed         :", 624)
    print("next %d predicted      : %d / %d" % (N, hits, N))
    print("recovery successful    :", hits == N)

if __name__ == "__main__":
    main()
