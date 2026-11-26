"""Fit a sort key to Maya's Boolean face order (p33): is the order sorted by a per-face scalar, as float bits?"""
import json, struct, sys
def fbits(x, dbl=False):
    if dbl:
        return struct.unpack('<Q', struct.pack('<d', x))[0]
    return struct.unpack('<I', struct.pack('<f', x))[0]
def feats(pts, f):
    vs = [pts[v] for v in f]
    c = [sum(p[i] for p in vs) / len(vs) for i in range(3)]
    lo = [min(p[i] for p in vs) for i in range(3)]
    hi = [max(p[i] for p in vs) for i in range(3)]
    return dict(c=c, lo=lo, hi=hi, s=pts[f[0]], mid=[(lo[i] + hi[i]) / 2 for i in range(3)])
KEYS = {}
for name in ('c', 'lo', 'hi', 's', 'mid'):
    KEYS[name + '_sum'] = lambda F, n=name: sum(F[n])
    for ax in range(3):
        KEYS['%s_%d' % (name, ax)] = lambda F, n=name, a=ax: F[n][a]
def score(vals, mode):
    ks = [fbits(v) if mode == 'bits' else v for v in vals]
    return sum(1 for a, b in zip(ks, ks[1:]) if a <= b) / max(1, len(ks) - 1)
for line in open(sys.argv[1] if len(sys.argv) > 1 else 'p33_bool_keys.out'):
    tag, j = line.split(' ', 1)
    d = json.loads(j)
    F = [feats(d['pts'], f) for f in d['faces']]
    res = []
    for k, fn in KEYS.items():
        vals = [fn(x) for x in F]
        for mode in ('bits', 'plain'):
            res.append((score(vals, mode), k, mode))
    res.sort(reverse=True)
    print(tag, len(F), ['%.2f %s %s' % r for r in res[:4]])
