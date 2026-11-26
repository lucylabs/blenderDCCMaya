"""Final model of Maya's butterworth filterCurve, checked on every linear-tangent p14 case:
curve sampled every 0.1 frame from the first key, padded both sides by linear extrapolation (end segment slopes),
4th-order Butterworth (two bilinear biquads, cutoff fc Hz at 10 * fps) forwards then backwards, output keys every
fps / samplingRate frames from the first key plus the last key time, end keys keep their values, Auto tangents."""
import json, math, numpy as np
R = {}
for l in open('p14_butter.out'):
    if l[:1].isalpha() and ' {' in l:
        k, j = l.split(' ', 1); R[k] = json.loads(j)
def biquads(fc, fs):
    K = math.tan(math.pi * fc / fs); out = []
    for Q in (1 / (2 * math.cos(math.pi / 8)), 1 / (2 * math.cos(3 * math.pi / 8))):
        n = 1 / (1 + K / Q + K * K); b0 = K * K * n
        out.append(((b0, 2 * b0, b0), (2 * (K * K - 1) * n, (1 - K / Q + K * K) * n)))
    return out
def run(xs, secs):
    for (b0, b1, b2), (a1, a2) in secs:
        x1 = x2 = y1 = y2 = 0.0; o = []
        for x in xs:
            y = b0 * x + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
            x2, x1, y2, y1 = x1, x, y1, y; o.append(y)
        xs = o
    return xs
def model(kt, kv, fc=7.0, sr=24.0, fps=24.0, M=10, L=None, interp='linear'):
    h = 1.0 / M
    n = int(math.floor((kt[-1] - kt[0]) / h + 1e-9)) + 1
    ts = [kt[0] + i * h for i in range(n)]
    xs = list(np.interp(ts, kt, kv))
    s0 = (kv[1] - kv[0]) / (kt[1] - kt[0]) * h; s1 = (kv[-1] - kv[-2]) / (kt[-1] - kt[-2]) * h
    L = L or 40 * M
    pad = [xs[0] - s0 * i for i in range(L, 0, -1)] + xs + [xs[-1] + s1 * i for i in range(1, L + 1)]
    secs = biquads(fc, fps * M)
    y = run(run(pad, secs)[::-1], secs)[::-1][L:L + n]
    step = fps / sr
    ot = []; i = 0
    while kt[0] + i * step < kt[-1] - 1e-6: ot.append(kt[0] + i * step); i += 1
    ot.append(kt[-1])
    ov = list(np.interp(ot, ts, y)) if interp == 'linear' else None
    ov[0] = kv[0]; ov[-1] = kv[-1]
    return np.array(ot), np.array(ov)
def inp(name):
    if name == 'imp_sparse': return [1, 5, 9, 13, 17], [0, 0, 1, 0, 0]
    if name == 'frac': return [1, 2.5, 4, 5.5, 7], [0, 1, 0, 0, 0]
    if name.startswith('imp_long'): return list(range(1, 62)), list(np.eye(61)[30])
    base = name.split('_cf')[0].split('_sr')[0]
    v = {'imp_lin': np.eye(21)[10], 'step_lin': np.r_[np.zeros(10), np.ones(11)], 'ramp_lin': np.arange(21.0),
         'const_lin': np.ones(11)}[base]
    return list(range(1, len(v) + 1)), list(v)
for name, kw in [('imp_lin', {}), ('imp_long', {}), ('step_lin', {}), ('ramp_lin', {}), ('const_lin', {}),
                 ('imp_lin_cf3', dict(fc=3)), ('imp_lin_cf1', dict(fc=1)), ('imp_lin_cf11', dict(fc=11)),
                 ('imp_lin_sr48', dict(sr=48)), ('imp_lin_sr12', dict(sr=12)), ('imp_lin_sr100', dict(sr=100)),
                 ('imp_sparse', {}), ('frac', {})]:
    kt, kv = inp(name); ot, ov = model(kt, kv, **kw); m = R[name]
    if len(ot) != len(m['t']):
        print(name, 'COUNT', len(ot), len(m['t'])); continue
    e = np.abs(ov - m['v']); print(name, 't err %.1e' % np.abs(ot - m['t']).max(), 'v err %.1e' % e.max(), 'at', m['t'][int(e.argmax())])
print('--- internal rate scan for sr100 / frac / cf1 pad')
for M in ():
    for name, kw in (('imp_lin_sr100', dict(sr=100)), ('frac', {})):
        kt, kv = inp(name); ot, ov = model(kt, kv, M=M, **kw); print(round(M, 3), name, '%.1e' % np.abs(ov - R[name]['v']).max())
for L in (400, 1000, 3000):
    kt, kv = inp('imp_lin'); ot, ov = model(kt, kv, fc=1, L=L); print('cf1 L', L, '%.1e' % np.abs(ov - R['imp_lin_cf1']['v']).max())
for name, kw in (('imp_lin_sr100', dict(sr=100)), ('frac', {})):
    kt, kv = inp(name); ot, ov = model(kt, kv, **kw)
    print(name, np.round(ov - R[name]['v'], 6)[:30])
    print(np.round(ov, 6)[:12]); print(np.round(R[name]['v'], 6)[:12])
print('--- hypothesis: curve sampled at samplingRate first, then linear onto the 0.1 grid')
def model2(kt, kv, fc=7.0, sr=24.0, fps=24.0, M=10):
    step = fps / sr
    ot = []; i = 0
    while kt[0] + i * step < kt[-1] - 1e-6: ot.append(kt[0] + i * step); i += 1
    ot.append(kt[-1])
    sv = list(np.interp(ot, kt, kv))
    return model(ot, sv, fc=fc, sr=sr, fps=fps, M=M)
for name, kw in (('imp_lin_sr100', dict(sr=100)), ('frac', {}), ('imp_lin_sr48', dict(sr=48)), ('imp_lin_sr12', dict(sr=12))):
    kt, kv = inp(name)
    for M in (10,):
        ot, ov = model2(kt, kv, M=M, **kw); print(name, M, '%.1e' % np.abs(ov - R[name]['v']).max())
