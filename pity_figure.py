# Draws the soft-pity probability figure
import numpy as np
import matplotlib.pyplot as plt

BASE_5, SOFT_START, HARD_PITY = 0.006, 74, 90

def five_star_prob(n):
    if n < SOFT_START:
        return BASE_5
    return min(1.0, BASE_5 + 0.0585 * (n - (SOFT_START - 1)))

n = np.arange(1, HARD_PITY + 1)
p = np.array([five_star_prob(i) for i in n])
cum = 1 - np.cumprod(1 - p)

# Average warps per 5-star under this model (should be around ~1.6%)
exp = sum(i * p[i-1] * np.prod(1 - p[:i-1]) for i in n)
print("expected warps per 5-star:", round(exp, 2), " -> rate %.3f%%" % (100/exp))

fig, ax = plt.subplots(figsize=(3.4, 2.3))
ax.plot(n, p*100, label="Per-warp probability (model)")
ax.plot(n, cum*100, "--", label="Cumulative probability")
ax.axvline(74, ls=":", lw=.8, color="0.4"); ax.axvline(90, ls=":", lw=.8, color="0.4")
ax.set_xlabel("Warps since last five-star"); ax.set_ylabel("Five-star probability (%)")
ax.legend(fontsize=7, frameon=False, loc="upper left")
fig.tight_layout(); fig.savefig("fig_pity.png", dpi=200)
print("wrote fig_pity.png")
