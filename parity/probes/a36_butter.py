"""Maya butterworth = curve sampled 10x per frame (linear keys: linear interp), scipy-style butter(4) bilinear at
that rate, forward-backward (a35: 3.7e-10 on the impulse middle). Here: end padding and the other flags (p14)."""
import json, numpy as np
from scipy import signal
R = {}
for l in open('p14_butter.out'):
    if l[:1].isalpha() and ' {' in l:
        k, j = l.split(' ', 1); R[k] = json.loads(j)
def bw(kt, kv, fc=7.0, sr=24.0, fps=24.0, M=10, pad=('odd', None)):
    t = np.arange(0, round((kt[-1] - kt[0]) * M) + 1) / M + kt[0]
    x = np.interp(t, kt, kv)
    b, a = signal.butter(4, fc / fps * 2 / M)
    if pad[0] == 'gust':
        y = signal.filtfilt(b, a, x, method='gust')
    else:
        y = signal.filtfilt(b, a, x, padtype=pad[0], padlen=pad[1])
    step = fps / sr
    ot = list(np.arange(kt[0], kt[-1] - 1e-9, step)) + [kt[-1]]
    return np.array(ot), np.interp(ot, t, y)
cases = {'imp_lin': {}, 'step_lin': {}, 'ramp_lin': {}, 'imp_lin_cf3': dict(fc=3), 'imp_lin_cf1': dict(fc=1),
         'imp_lin_cf11': dict(fc=11), 'imp_lin_sr48': dict(sr=48), 'imp_lin_sr12': dict(sr=12), 'imp_lin_sr100': dict(sr=100),
         'imp_sparse': {}, 'frac': {}}
inputs = {'imp_lin': np.eye(21)[10], 'step_lin': np.r_[np.zeros(10), np.ones(11)], 'ramp_lin': np.arange(21.0),
          'imp_sparse': None, 'frac': None}
def inp(name):
    if name == 'imp_sparse': return [1, 5, 9, 13, 17], [0, 0, 1, 0, 0]
    if name == 'frac': return [1, 2.5, 4, 5.5, 7], [0, 1, 0, 0, 0]
    base = name.split('_cf')[0].split('_sr')[0]
    v = inputs[base]; return list(range(1, len(v) + 1)), list(v)
pads = [(p, l) for p in ('odd', 'even', 'constant') for l in (None, 0, 10, 20, 30, 50, 100, 200, 300)] + [('gust', None)]
for pad in pads:
    errs = []
    for name, kw in cases.items():
        kt, kv = inp(name)
        try:
            ot, y = bw(kt, kv, pad=pad, **kw)
        except Exception as e:
            errs.append(9); continue
        m = R[name]
        if len(ot) != len(m['t']) or np.abs(ot - m['t']).max() > 1e-4:
            errs.append(8); continue
        errs.append(np.abs(y - m['v']).max())
    print(pad, ' '.join('%.1e' % e for e in errs))
