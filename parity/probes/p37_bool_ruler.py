"""Effective sort key of cut faces: rank them among tiny 'ruler' cubes (known centroid sums) placed far away."""
from mhelp import *
from p29_bool_order import mesh, plane
def run(tag, t, rulers, op=1, size=0.002):
    new()
    a = cmds.polyCube()[0]
    b = cmds.polyCube()[0]; cmds.move(t[0], t[1], t[2], b)
    ia, ib = mesh(a), mesh(b)
    rs = []
    for k in rulers:
        r = cmds.polyCube(w=size, h=size, d=size)[0]; cmds.move(20 + k, -20, 0, r); rs.append(r)   # centre sum = k
    b = cmds.polyUnite([b] + rs, ch=0)[0]
    res = cmds.polyCBoolOp(a, b, op=op, ch=1)[0]
    pts, faces = mesh(res)
    seq = []
    for f in faces:
        ctr = [sum(pts[v][i] for v in f) / len(f) for i in range(3)]
        if ctr[1] < -10:
            seq.append('r%.2f' % (ctr[0] - 20 + ctr[1] + 20 + ctr[2]))
            continue
        n, d = plane(pts, f)
        lab = '?'
        for nm, (ip, ifs) in (('A', ia), ('B', ib)):
            for j, g in enumerate(ifs):
                m, e = plane(ip, g)
                if (m - n).length() < 1e-3 and abs(d - e) < 1e-3:
                    lab = '%s%d(%.3f)' % (nm, j, sum(ctr))
        seq.append(lab)
    # compress ruler runs
    out = []
    for s in seq:
        if s.startswith('r') and out and out[-1].startswith('r'):
            out[-1] = out[-1].split('..')[0] + '..' + s
        else:
            out.append(s)
    show(tag, out)
if __name__ == "__main__":
    rul = [i / 10.0 for i in range(-30, 61)]
    for t in (0.1, 0.3, 0.4, 0.5, 0.7, 0.9):
        run('t%.1f' % t, (t, t, t), rul)
    run('mix', (.5, -.3, .2), rul)
