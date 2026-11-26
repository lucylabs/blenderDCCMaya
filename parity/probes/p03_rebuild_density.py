from mhelp import *
def rb(pts, din, knots, tag, **kw):
    new()
    c = cmds.curve(d=din, p=pts, k=knots, n='c')
    cmds.rebuildCurve(c, rpo=True, rt=0, kr=0, **kw)
    show(tag, crv(c))
Z = [(0,0,0),(1,0,0),(2,1,0),(3,1,0)]
Zs = [(0,0,0),(0.5,0,0),(1,0,0),(1.5,.5,0),(2,1,0),(2.5,1,0),(3,1,0)]
Zu = [(0,0,0),(0.25,0,0),(1,0,0),(1.5,.5,0),(2,1,0),(2.5,1,0),(3,1,0)]
rb(Z, 1, [0,1,2,3], 'Z_d3_s1', s=1, d=3)
rb(Zs, 1, list(range(7)), 'Zs_d3_s1', s=1, d=3)
rb(Zu, 1, list(range(7)), 'Zu_d3_s1', s=1, d=3)
rb(Z, 1, [0,1,5,6], 'Znu_d3_s1', s=1, d=3)
# scaled copy
rb([(2*x, 2*y, 2*z) for x, y, z in Z], 1, [0,1,2,3], 'Z2_d3_s1', s=1, d=3)
# Z as a degree-3 curve with multiple knots (exact polyline)
rb([(0,0,0),(1/3.,0,0),(2/3.,0,0),(1,0,0),(4/3.,1/3.,0),(5/3.,2/3.,0),(2,1,0),(7/3.,1,0),(8/3.,1,0),(3,1,0)], 3,
   [0,0,0,1,1,1,2,2,2,3,3,3], 'Zc3_d3_s1', s=1, d=3)
# sample-count probes: tiny smooth bump
rb([(0,0,0),(1,1,0),(2,0,0)], 2, [0,0,1,1], 'par_d3_s1', s=1, d=3)
rb([(0,0,0),(1,1,0),(2,0,0)], 2, [0,0,1,1], 'par_d3_s2', s=2, d=3)
rb([(0,0,0),(1,1,0),(2,0,0)], 2, [0,0,1,1], 'par_d1_s3', s=3, d=1)
rb([(0,0,0),(1,1,0),(2,0,0)], 2, [0,0,1,1], 'par_d2_s2', s=2, d=2)
