from mhelp import *
def rb(pts, din, knots, tag, **kw):
    new()
    c = cmds.curve(d=din, p=pts, k=knots, n='c')
    cmds.rebuildCurve(c, rpo=True, rt=0, kr=0, **kw)
    show(tag, crv(c))
L = [(0,0,0),(1,0,0),(1,1,0)]
for s in (2, 3, 4, 5, 6, 8):
    rb(L, 1, [0,1,2], 'L_s%d' % s, s=s, d=1)
    rb(L, 1, [0,1,3], 'Lnu_s%d' % s, s=s, d=1)   # same geometry, non-uniform parameter
    rb(L, 1, [0,1,2], 'L_d3_s%d' % s, s=s, d=3)
    rb(L, 1, [0,1,3], 'Lnu_d3_s%d' % s, s=s, d=3)
# straight line, nonuniform parameter speed, cubic: does output stay on line uniformly?
Z = [(0,0,0),(1,0,0),(2,1,0),(3,1,0)]
for s in (1, 2, 3, 4):
    rb(Z, 1, [0,1,2,3], 'Z_s%d' % s, s=s, d=1)
    rb(Z, 1, [0,1,2,3], 'Z_d3_s%d' % s, s=s, d=3)
    rb(Z, 1, [0,1,2,3], 'Z_d2_s%d' % s, s=s, d=2)
