"""Auto-tangent inputs (p15): Maya's own sampled curve fed to the a38 model; which end slope for the padding?"""
import json, numpy as np
from a38_butter import biquads, run
R = {}
for l in open('p15_butter_auto.out'):
    k, j = l.split(' ', 1); R[k] = json.loads(j)
for name, d in R.items():
    src = np.array(d['src']); n = (len(d['v']) - 1) * 10 + 1
    xs = src[30:30 + n]; pre = src[:30]; post = src[30 + n:]
    print(name, 'pre-infinity', pre[:3], 'post', post[-3:])
    for mode in ('samp', 'chord', 'flat', 'deriv'):
        if mode == 'samp': s0, s1 = xs[1] - xs[0], xs[-1] - xs[-2]
        elif mode == 'chord': s0, s1 = (xs[10] - xs[0]) / 10, (xs[-1] - xs[-11]) / 10
        elif mode == 'flat': s0 = s1 = 0
        else: s0, s1 = (-3 * xs[0] + 4 * xs[1] - xs[2]) / 2, (3 * xs[-1] - 4 * xs[-2] + xs[-3]) / 2
        L = 2000
        ext = [xs[0] - s0 * i for i in range(L, 0, -1)] + list(xs) + [xs[-1] + s1 * i for i in range(1, L + 1)]
        secs = biquads(7, 240)
        y = np.array(run(run(ext, secs)[::-1], secs)[::-1][L:L + n])[::10]
        y[0], y[-1] = xs[0], xs[-1]
        e = np.abs(y - d['v']); print('  ', mode, '%.1e' % e.max(), 'interior(3:-3) %.1e' % e[3:-3].max())
