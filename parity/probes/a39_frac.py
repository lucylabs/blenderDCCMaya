"""Why does the p14 'frac' case (keys at 1, 2.5, 4, 5.5, 7) miss by 1.8e-4? Scan sample grids."""
import numpy as np
from a38_butter import R, biquads, run
m = np.array(R['frac']['v'])
kt, kv = [1, 2.5, 4, 5.5, 7], [0, 1, 0, 0, 0]
def go(t0, t1, h, fs=240.0, L=400, fc=7):
    ts = np.arange(t0, t1 + 1e-9, h)
    xs = np.interp(ts, kt, kv)
    s0 = (xs[1] - xs[0]); s1 = (xs[-1] - xs[-2])
    pad = [xs[0] - s0 * i for i in range(L, 0, -1)] + list(xs) + [xs[-1] + s1 * i for i in range(1, L + 1)]
    secs = biquads(fc, fs)
    y = run(run(pad, secs)[::-1], secs)[::-1][L:L + len(ts)]
    ov = np.interp(np.arange(1, 8), ts, y); ov[0] = 0; ov[-1] = 0
    return np.abs(ov - m).max()
for t0, t1 in ((1, 7), (0, 8), (-5, 13), (1, 7.5)):
    for h in (0.1, 0.05, 1 / 12, 0.125, 1 / 6):
        print(t0, t1, round(h, 4), '%.1e' % go(t0, t1, h, fs=24 / h))
