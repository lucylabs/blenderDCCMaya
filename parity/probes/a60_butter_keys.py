"""Butterworth at samplingRate = fps (p18 sr24 auto ramp; golden 1208): hypotheses where the data are the curve
sampled at the output rate (not the 0.1 grid), pads of several kinds, filter at fs = sr or 10 x fps."""
import json, numpy as np, contextlib, io, math
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
from a55_butter_scan import curve
R = {}
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); R[k] = json.loads(j)
tgt = np.array(R['sr24']['v'])
t = np.arange(1, 22, dtype=float)
def filt(x, fs, padkind, P=400, fc=7.0):
    secs = biquads(fc, fs); n = len(x)
    if padkind == 'hold':
        pre = [x[0]] * P; post = [x[-1]] * P
    elif padkind == 'lin':
        s0, s1 = x[1] - x[0], x[-1] - x[-2]
        pre = [x[0] - s0 * i for i in range(P, 0, -1)]; post = [x[-1] + s1 * i for i in range(1, P + 1)]
    elif padkind == 'odd':
        idx = np.arange(1, P + 1)
        pre = list((2 * x[0] - x[np.minimum(idx, n - 1)])[::-1]); post = list(2 * x[-1] - x[np.maximum(n - 1 - idx, 0)])
    elif padkind == 'even':
        idx = np.arange(1, P + 1)
        pre = list((x[np.minimum(idx, n - 1)])[::-1]); post = list(x[np.maximum(n - 1 - idx, 0)])
    e = pre + list(x) + post
    y = run(run(e, secs)[::-1], secs)[::-1]
    return np.array(y[P:P + n])
x = curve(t)
for fs in (24.0, 240.0):
    for pk in ('hold', 'lin', 'odd', 'even'):
        y = filt(x, fs, pk); y[0], y[-1] = x[0], x[-1]
        print(fs, pk, 'maxerr', np.abs(y - tgt).max(), np.round(y[:5], 5))
print('tgt', np.round(tgt[:5], 5))
# upsample key-rate samples to 0.1 grid with linear interp, then filter at 240
ts = 1 + np.arange(201) * 0.1
for pk in ('hold', 'lin', 'odd', 'even'):
    xx = np.interp(ts, t, x); y = filt(xx, 240.0, pk, P=4000)[::10]; y[0], y[-1] = x[0], x[-1]
    print('up-lin', pk, np.abs(y - tgt).max(), np.round(y[:5], 5))
for pk in ('hold', 'lin', 'odd', 'even'):
    xx = curve(ts); y = filt(xx, 240.0, pk, P=4000)[::10]; y[0], y[-1] = x[0], x[-1]
    print('exact240', pk, np.abs(y - tgt).max(), np.round(y[:5], 5))
print('--- box-averaged samples at the output rate, filter at fs = sr')
fine = np.linspace(-1, 23, 24001)
cf = curve(np.clip(fine, 1, 21))
for lo, hi in ((-0.5, 0.5), (0, 1), (-1, 0)):
    xx = np.array([cf[(fine >= tt + lo) & (fine <= tt + hi)].mean() for tt in t])
    for pk in ('lin', 'odd', 'hold'):
        y = filt(xx, 24.0, pk); y[0], y[-1] = x[0], x[-1]
        print((lo, hi), pk, round(np.abs(y - tgt).max(), 6), np.round(y[:5], 5))
print('--- fs 24 on key values, pad slope scan')
def filt_s(x, fs, s0, s1, P=400, fc=7.0):
    secs = biquads(fc, fs); n = len(x)
    e = [x[0] - s0 * i for i in range(P, 0, -1)] + list(x) + [x[-1] + s1 * i for i in range(1, P + 1)]
    return np.array(run(run(e, secs)[::-1], secs)[::-1][P:P + n])
best = min(((np.abs(filt_s(x, 24.0, s, s)[1:-1] - tgt[1:-1]).max(), s) for s in np.linspace(0, 1.5, 1501)))
print(best)
s = best[1]; y = filt_s(x, 24.0, s, s); print(np.round(y[:6], 6), np.round(tgt[:6], 6))
print('--- sr24 from the sr240 dense output: window averages / other decimations')
dv = np.array(R['sr240']['v']); dt_ = np.array(R['sr240']['t'])
for w in (0.5, 1.0):
    for lo_off in (-w / 2, 0.0, -w):
        y = []
        for tt in t:
            m = (dt_ >= tt + lo_off - 1e-9) & (dt_ <= tt + lo_off + w + 1e-9)
            y.append(dv[m].mean())
        y = np.array(y); y[0], y[-1] = x[0], x[-1]
        print(w, lo_off, round(np.abs(y - tgt).max(), 5), np.round(y[:5], 5))
print('--- 0.1 grid of the exact curve, fs 240, pad slope from the first / last output-rate step')
def model2(sr, P=4000, fps=24.0):
    step = fps / sr
    ts = 1 + np.arange(201) * 0.1; xx = curve(ts)
    c2 = curve(np.array([1.0, 1 + step, 21 - step, 21.0])); s0 = (c2[1] - c2[0]) / step * 0.1; s1 = (c2[3] - c2[2]) / step * 0.1
    secs = biquads(7, 240)
    e = [xx[0] - s0 * i for i in range(P, 0, -1)] + list(xx) + [xx[-1] + s1 * i for i in range(1, P + 1)]
    y = np.array(run(run(e, secs)[::-1], secs)[::-1][P:P + 201])
    ot = R['sr%d' % sr]['t']
    yo = np.interp(ot, ts, y); yo[0], yo[-1] = xx[0], xx[-1]
    return yo
for sr in (24, 30, 48, 60, 80, 120, 240, 480):
    if 'sr%d' % sr in R:
        yo = model2(sr); print(sr, np.abs(yo - np.array(R['sr%d' % sr]['v'])).max())
