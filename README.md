# Predicting Gacha Results: Reconstructing the Mersenne Twister State

Code for the IF2123 Aljabar Linier dan Geometri paper. Everything runs on a
self-built simulator with the published HSR warp rates; no real game involved.

## Files
- `mt_recovery.py` — the gacha simulator, the tempering inverse, and state
  recovery from 624 observed outputs. Checks that the next 10,000 pulls are
  then predicted exactly.
- `pity_figure.py` — the soft-pity figure, plus the theoretical average warps
  per 5-star (computed from the formula, so always 62.34).
- `empirical_pity.py` — the same average measured by actually pulling gacha
  many times. Varies slightly per trial and converges on ~62.3, matching the
  theoretical value and the official 1.6%.

## Run
```
python mt_recovery.py      # -> next 10000 predicted : 10000 / 10000
python pity_figure.py      # -> writes fig_pity.png, prints 62.34
python empirical_pity.py   # -> 5 trials, each near 62.3
```
Needs Python 3; the figure also needs numpy and matplotlib.

## Notes
- Numbers are specific to CPython's 32-bit MT19937. Record your `python --version`.
- Truncated-observation runs (Table IV, k = 8/4/2/1) aren't here yet. They
  extend `mt_recovery.py` by turning each observed bit into a GF(2) equation
  and solving with Gaussian elimination.
