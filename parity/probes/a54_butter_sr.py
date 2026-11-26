"""Butterworth at samplingRate != 10 x fps (p18, auto ramp): data = the curve sampled at samplingRate and linearly
interpolated onto the 0.1 grid; end pads sloped like the curve's own first / last 0.1 step?"""
import json, numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
secs = biquads(7, 240)
F = lambda e: np.array(run(run(list(e), secs)[::-1], secs)[::-1])
src = None
for l in open('p17_butter_dense.out'):
    k, j = l.split(' ', 1)
    if k == 'ramp_auto':
        src = np.array(json.loads(j)['src'])
n = len(src); ts = 1 + np.arange(n) / 10; P = 600
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); d = json.loads(j); t = np.array(d['t']); m = np.array(d['v'])
    sv = np.interp(t, ts, src)                       # the curve at the output times
    for name, data in (('true', src), ('lin_sr', np.interp(ts, t, sv))):
        for pk in ('true', 'data'):
            s0 = (src[1] - src[0]) if pk == 'true' else (data[1] - data[0])
            s1 = (src[-1] - src[-2]) if pk == 'true' else (data[-1] - data[-2])
            e = np.r_[data[0] - s0 * np.arange(P, 0, -1), data, data[-1] + s1 * np.arange(1, P + 1)]
            y = np.interp(t, ts, F(e)[P:P + n])
            print(k, 'data', name, 'pad', pk, 'max %.2e' % np.abs(y - m)[1:-1].max(), np.round(y[1:3], 4), np.round(m[1:3], 4))
