"""p54 sculpt (stretch, defaults md 1, dd 1): displacement of each sphere point vs its geometry (dx = sculptor x)."""
import json, numpy as np
R = {}
for l in open('p54_sculpt.out'):
    if ' ' in l and l.split(' ', 1)[0][:2] in ('dx', 'md', 'dd', 'fl', 'pr', 'ri'):
        k, j = l.split(' ', 1); R[k] = np.array(json.loads(j))
P = R['dx0'] / 2.0          # dx 0: every point on the unit sculptor -> doubled (pushed out by md 1)
for key in ('dx0.3', 'dx0.8', 'dx1.5', 'dx2.5', 'md0.1', 'md0.5', 'dd0.5'):
    if key not in R: continue
    dx = {'md0.1': .8, 'md0.5': .8, 'dd0.5': .8}.get(key, float(key[2:]) if key.startswith('dx') else .8)
    c = np.array([dx, 0, 0])
    print('==', key)
    for i in (0, 2, 5, 20, 41, 50, 85):
        if i >= len(P): continue
        p = P[i]; q = R[key][i]; d = q - p
        r = np.linalg.norm(p - c)
        print(i, np.round(p, 3), '->', np.round(q, 4), 'd', np.round(d, 4), '|p-c| %.4f |d| %.4f' % (r, np.linalg.norm(d)),
              'q-c', np.round(q - c, 4), '|q-c| %.4f' % np.linalg.norm(q - c))
