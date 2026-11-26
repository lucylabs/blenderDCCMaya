"""p54 sculpt stretch: test ray models (source, point space, hit choice, radius, push) against all dx samples."""
import json, numpy as np, itertools
R = {l.split(' ', 1)[0]: np.array(json.loads(l.split(' ', 1)[1])) for l in open('p54_sculpt.out') if l[:2] in ('dx', 'md')}
P = R['dx0'] / 2
cases = [('dx0.3', .3, 1.), ('dx0.8', .8, 1.), ('dx1.5', 1.5, 1.), ('dx2.5', 2.5, 1.), ('md0.1', .8, .1), ('md0.5', .8, .5)]
def hits(S, d, rad):
    b = S @ d; cc = S @ S - rad * rad; disc = b * b - cc
    if disc < 0: return None
    s = np.sqrt(disc); return (-b - s, -b + s)
best = []
for src, pt, choice, rmode, push in itertools.product(('Oc', 'O', 'c0'), ('pc', 'p'), ('min', 'max', 'absmax', 'farfromS'), ('r', 'R'), ('norm', 'dir')):
    err = 0; ok = True
    for key, cx, md in cases:
        c = np.array([cx, 0, 0])
        for i in range(len(P)):
            p = P[i]
            S = {'Oc': -c, 'O': np.zeros(3), 'c0': np.zeros(3)}[src]
            pl = p - c if pt == 'pc' else p
            d = pl - S
            if np.linalg.norm(d) < 1e-9: continue
            d = d / np.linalg.norm(d)
            rad = 1.0 if rmode == 'r' else 1.0 + md
            h = hits(S, d, rad)
            if h is None: ok = False; break
            t = {'min': min(h), 'max': max(h), 'absmax': max(h, key=abs), 'farfromS': max(h, key=abs)}[choice]
            hit = S + t * d
            if rmode == 'r':
                ql = hit / np.linalg.norm(hit) * (1 + md) if push == 'norm' else hit + md * d
            else:
                ql = hit
            q = ql + c
            err = max(err, np.abs(q - R[key][i]).max())
        if not ok: break
    if ok: best.append((err, src, pt, choice, rmode, push))
for b in sorted(best)[:8]: print(b)
