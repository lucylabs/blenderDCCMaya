from proto import *
R = {}
for f in ('p01_rebuild_basic.out', 'p02_rebuild_linear.out', 'p03_rebuild_density.out'): R.update(load(f))
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
Z = [(0,0,0),(1,0,0),(2,1,0),(3,1,0)]; L = [(0,0,0),(1,0,0),(1,1,0)]
Zs = [(0,0,0),(0.5,0,0),(1,0,0),(1.5,.5,0),(2,1,0),(2.5,1,0),(3,1,0)]
Zu = [(0,0,0),(0.25,0,0),(1,0,0),(1.5,.5,0),(2,1,0),(2.5,1,0),(3,1,0)]
inputs = {'c_': (P, [0,0,0,1,2,2,2], 3), 'b_': (P, [0,0,0,1,2,2,2], 3), 'e_': (P, [0,1,2,3,4], 1),
          'L_': (L, [0,1,2], 1), 'Lnu_': (L, [0,1,3], 1), 'Z_': (Z, [0,1,2,3], 1), 'Zs_': (Zs, list(range(7)), 1),
          'Zu_': (Zu, list(range(7)), 1), 'Znu_': (Z, [0,1,5,6], 1), 'Z2_': ([(2*x,2*y,0) for x,y,_ in Z], [0,1,2,3], 1),
          'par_': ([(0,0,0),(1,1,0),(2,0,0)], [0,0,1,1], 2)}
import re
for tag, r in R.items():
    pre = next((k for k in sorted(inputs, key=len, reverse=True) if tag.startswith(k)), None)
    if pre is None or tag.startswith('Zc3') or tag.startswith('d_'): continue
    cvs, mk, p = inputs[pre]
    m = re.search(r'_s(\d+)', tag); s = int(m.group(1)) if m else 4
    dm = re.search(r'_d(\d)_', tag); d = int(dm.group(1)) if dm else (1 if tag.startswith(('L_s','Lnu_s','Z_s')) else 3)
    if tag.startswith('c_s4_kr'): s = 4
    if tag == 'e_lin_s4': d = 3
    if d == 1 and s == 1: print(tag, 'special'); continue
    X, s2 = rebuild(cvs, mk, p, s, d)
    tgt = np.array(r['cvs'])
    err = np.abs(X - tgt).max() if X.shape == tgt.shape else 'shape %s vs %s' % (X.shape, tgt.shape)
    print('%-12s s=%d d=%d -> %s' % (tag, s, d, err))
