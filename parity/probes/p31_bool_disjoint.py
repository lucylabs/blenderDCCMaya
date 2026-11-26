"""Boolean face order with disjoint / touching inputs: the base ordering of uncut faces (centroids)."""
from mhelp import *
from p29_bool_order import mesh, moved
def run(tag, ma, mb, op=1):
    new(); a = ma(); b = mb()
    ia = mesh(a); ib = mesh(b)
    res = cmds.polyCBoolOp(a, b, op=op, ch=1)[0]
    pts, faces = mesh(res)
    def key(p, f): return tuple(sorted(p[v] for v in f))
    ka = {key(*ia[:1], f) if False else key(ia[0], f): i for i, f in enumerate(ia[1])}
    kb = {key(ib[0], f): i for i, f in enumerate(ib[1])}
    out = []
    for f in faces:
        k = key(pts, f)
        out.append('A%d' % ka[k] if k in ka else 'B%d' % kb[k] if k in kb else '?')
    show(tag, dict(order=out, starts=[pts[f[0]] for f in faces]))
if __name__ == "__main__":
  run('c1_far', lambda: cmds.polyCube()[0], moved(3, 0, 0))
  run('c1_far_neg', lambda: cmds.polyCube()[0], moved(-3, 0, 0))
  run('c1_far_y', lambda: cmds.polyCube()[0], moved(0, 3, 0))
  run('c3_far', lambda: cmds.polyCube(sx=3, sy=3, sz=3)[0], moved(3, 0, 0))
  run('c3_far_op2', lambda: cmds.polyCube(sx=3, sy=3, sz=3)[0], moved(3, 0, 0), 2)
  run('c1_far_A_moved', moved(5, 1, 2), moved(-3, 0, 0))
  run('pl_far', lambda: cmds.polyPlane(sx=4, sy=4)[0], moved(3, 0, 0))
