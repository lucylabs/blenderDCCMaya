"""Butterworth sr != 240 (p18 auto ramp): the curve sampled at the output times, linear onto the 0.1 grid, pads
sloped by the curve's own end tangents (flat here) -> hold?  Pad slope scan."""
import json, numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
from a55_butter_scan import curve
R = {}
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); R[k] = json.loads(j)
def model(t, slope, M=10, fs=240.0, P=3000, interp='lin'):
    h = 1.0 / M; n = int(round(20 / h)) + 1; ts = 1 + np.arange(n) * h
    x = np.interp(ts, t, curve(t)) if interp == 'lin' else curve(ts)
    e = np.r_[x[0] - slope * h * np.arange(P, 0, -1), x, x[-1] + slope * h * np.arange(1, P + 1)]
    secs = biquads(7, fs)
    y = np.array(run(run(list(e), secs)[::-1], secs)[::-1])[P:P + n]
    return np.interp(t, ts, y)
for key in ('sr24', 'sr30', 'sr48', 'sr120', 'sr480'):
    t = np.array(R[key]['t']); m = np.array(R[key]['v'])
    for slope in (0.0, 0.5, 1.0):
        y = model(t, slope)
        print(key, 'slope', slope, 'max %.2e' % np.abs(y - m)[1:-1].max(), np.round(y[1:3], 4), np.round(m[1:3], 4))
