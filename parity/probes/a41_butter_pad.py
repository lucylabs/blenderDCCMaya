"""Fit the end-padding slope Maya must have used on the p15 auto-tangent curves (the filter is linear in it)."""
import json, numpy as np
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
R = {}
for l in open('p15_butter_auto.out'):
    k, j = l.split(' ', 1); R[k] = json.loads(j)
secs = biquads(7, 240)
def filt(xs, s0, s1, L=2000):
    n = len(xs)
    ext = [xs[0] - s0 * i for i in range(L, 0, -1)] + list(xs) + [xs[-1] + s1 * i for i in range(1, L + 1)]
    return np.array(run(run(ext, secs)[::-1], secs)[::-1][L:L + n])
for name, d in R.items():
    src = np.array(d['src']); n = (len(d['v']) - 1) * 10 + 1
    xs = src[30:30 + n]; m = np.array(d['v'])
    y0 = filt(xs, 0, 0)[::10]; ya = filt(xs, 1, 0)[::10] - y0; yb = filt(xs, 0, 1)[::10] - y0
    A = np.c_[ya, yb][1:-1]; r = (m - y0)[1:-1]
    sol, *_ = np.linalg.lstsq(A, r, rcond=None)
    print(name, 'slope per sample', sol, 'per frame', sol * 10, 'resid %.1e' % np.abs(A @ sol - r).max())
    print('   key chord start', (src[40] - src[30]), 'end', src[30 + n - 1] - src[30 + n - 11],
          ' curve deriv start', (src[31] - src[30]) * 10, 'end', (src[30 + n - 1] - src[30 + n - 2]) * 10)
print('--- per-key residual with zero-slope padding')
for name, d in R.items():
    src = np.array(d['src']); n = (len(d['v']) - 1) * 10 + 1
    xs = src[30:30 + n]; m = np.array(d['v'])
    print(name, np.round(filt(xs, 0, 0)[::10] - m, 4))
    print('   key vals', np.round(xs[::10], 3))
print('--- odd / even reflection pads, full length, + zi steady-state')
from scipy import signal
b2, a2 = signal.butter(4, 7 / 120)
def refl(xs, kind, L):
    xs = np.asarray(xs)
    if kind == 'odd':
        pre = 2 * xs[0] - xs[L:0:-1]; post = 2 * xs[-1] - xs[-2:-L - 2:-1]
    else:
        pre = xs[L:0:-1]; post = xs[-2:-L - 2:-1]
    return np.r_[pre, xs, post]
for name, d in R.items():
    src = np.array(d['src']); n = (len(d['v']) - 1) * 10 + 1
    xs = src[30:30 + n]; m = np.array(d['v'])
    for kind in ('odd', 'even'):
        for L in (n - 1, 100, 60, 30, 12, 3):
            for zi in (0, 1):
                ext = refl(xs, kind, L)
                if zi:
                    y = signal.filtfilt(b2, a2, ext, padlen=0)
                else:
                    y = run(run(list(ext), secs)[::-1], secs)[::-1]
                y = np.array(y)[L:L + n][::10]
                print(name, kind, L, zi, '%.1e' % np.abs(y - m)[1:-1].max())
print('--- detrend + zero pad; key-chord slope pad')
for name, d in R.items():
    src = np.array(d['src']); n = (len(d['v']) - 1) * 10 + 1
    xs = src[30:30 + n]; m = np.array(d['v'])
    line = xs[0] + (xs[-1] - xs[0]) * np.arange(n) / (n - 1)
    y = filt(xs - line, 0, 0) + line
    print(name, 'detrend %.1e' % np.abs(y[::10] - m)[1:-1].max(), end=' ')
    y = filt(xs, (xs[10] - xs[0]) / 10, (xs[-1] - xs[-11]) / 10)
    print('chord %.1e' % np.abs(y[::10] - m)[1:-1].max(), np.round(y[::10] - m, 4)[-6:])
print('--- other interpolations of the keys as filter input (flat/linex pads)')
def herm(kv, m):
    out = []
    for i in range(len(kv) - 1):
        for j in range(10):
            u = j / 10
            out.append((2*u**3-3*u*u+1)*kv[i] + (u**3-2*u*u+u)*m[i] + (-2*u**3+3*u*u)*kv[i+1] + (u**3-u*u)*m[i+1])
    out.append(kv[-1]); return np.array(out)
for name, d in R.items():
    src = np.array(d['src']); n = (len(d['v']) - 1) * 10 + 1
    xs = src[30:30 + n]; m = np.array(d['v']); kv = xs[::10]
    lin = np.interp(np.arange(n) / 10, np.arange(len(kv)), kv)
    cr = np.r_[kv[1] - kv[0], (kv[2:] - kv[:-2]) / 2, kv[-1] - kv[-2]]
    for tag, inp_ in (('linear', lin), ('catmull', herm(kv, cr)), ('maya', xs)):
        for pad in ('flat', 'linex'):
            s0, s1 = ((0, 0) if pad == 'flat' else (inp_[1] - inp_[0], inp_[-1] - inp_[-2]))
            y = filt(inp_, s0, s1)[::10]
            e = np.abs(y - m)[1:-1]
            print(name, tag, pad, 'max %.1e' % e.max(), 'mid %.1e' % e[3:-3].max())
print('--- fit offset+slope pads (4 params) and quadratic pads (6)')
def filt_g(xs, pre, post, L=2000):
    n = len(xs); i = np.arange(1, L + 1)
    ext = list((xs[0] + pre[0] + pre[1] * i + pre[2] * i * i)[::-1]) + list(xs) + list(xs[-1] + post[0] + post[1] * i + post[2] * i * i)
    return np.array(run(run(ext, secs)[::-1], secs)[::-1][L:L + n])
for name in ('noisy', 'ramp_end', 'quad'):
    d = R[name]; src = np.array(d['src']); n = (len(d['v']) - 1) * 10 + 1
    xs = src[30:30 + n]; m = np.array(d['v'])
    for npar in (2, 3):
        base = filt_g(xs, (0, 0, 0), (0, 0, 0))[::10]
        cols = []
        for k in range(2 * npar):
            p = [0, 0, 0, 0, 0, 0]; p[(k // npar) * 3 + k % npar] = 1e-3 if k % npar == 2 else 1
            cols.append((filt_g(xs, p[:3], p[3:])[::10] - base))
        A = np.array(cols).T[1:-1]; r = (m - base)[1:-1]
        sol, *_ = np.linalg.lstsq(A, r, rcond=None)
        print(name, npar, np.round(sol, 4), 'resid %.1e' % np.abs(A @ sol - r).max())
