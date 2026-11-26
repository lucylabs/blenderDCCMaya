from mhelp import *
def rs(tag, edit=None, **kw):
    new(); s = cmds.nurbsPlane(ax=(0, 1, 0), w=6, u=3, v=3, n='pl')[0]
    cmds.move(0, 2, 0, s + '.cv[1][1]', s + '.cv[2][2]', r=True)
    show(tag + '_in', srf(s))
    cmds.rebuildSurface(s, rpo=True, rt=0, kr=0, **kw); show(tag, srf(s))
rs('uv_u2v3', su=2, du=3, sv=3, dv=3, dir=2)
rs('uv_u3v2', su=3, du=3, sv=2, dv=3, dir=2)
rs('u_d1s6', su=6, du=1, sv=3, dv=3, dir=0)
rs('u_d1s3', su=3, du=1, sv=3, dv=3, dir=0)
rs('u_d2s3', su=3, du=2, sv=3, dv=3, dir=0)
rs('u_d1s6_v_d1s3', su=6, du=1, sv=3, dv=1, dir=2)
rs('u_d3s2_v_d3s2_dir0then1', su=2, du=3, sv=3, dv=3, dir=0)
