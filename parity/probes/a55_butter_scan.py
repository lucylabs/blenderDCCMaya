"""Butterworth at samplingRate 24 (p18 auto ramp): scan the cutoff / internal grid that would explain Maya's ends."""
import json, numpy as np, contextlib, io, math
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
def curve(t):   # the auto ramp (keys 1..21 = 0..20, flat end tangents), exact
    t = np.asarray(t, float); y = t - 1
    u = t - 1; m = u < 1; y[m] = (-2 * u[m] ** 3 + 3 * u[m] ** 2) + (u[m] ** 3 - u[m] ** 2)
    u = t - 20; m = u > 0; y[m] = 19 + (u[m] ** 3 - 2 * u[m] ** 2 + u[m]) + (-2 * u[m] ** 3 + 3 * u[m] ** 2)
    return y
R = {}
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); R[k] = json.loads(j)
def model(t_out, M, fc, fs_hz, P=4000):
    h = 1.0 / M; n = int(round(20 / h)) + 1; ts = 1 + np.arange(n) * h; x = curve(ts)
    s0, s1 = x[1] - x[0], x[-1] - x[-2]
    e = np.r_[x[0] - s0 * np.arange(P, 0, -1), x, x[-1] + s1 * np.arange(1, P + 1)]
    secs = biquads(fc, fs_hz)
    y = np.array(run(run(list(e), secs)[::-1], secs)[::-1])[P:P + n]
    return np.interp(t_out, ts, y)
for key in ('sr24', 'sr48', 'sr480'):
    t = np.array(R[key]['t']); m = np.array(R[key]['v'])
    best = []
    for M in (1, 2, 5, 10, 20, 40):
        for fc in np.arange(1, 40, 0.5):
            fs = 24 * M
            if fc >= fs / 2:
                continue
            y = model(t, M, fc, fs, P=40 * M * 10)
            best.append((np.abs(y - m)[1:-1].max(), M, fc))
    best.sort()
    print(key, best[:4])
