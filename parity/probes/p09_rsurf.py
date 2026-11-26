from mhelp import *
def rs(tag, make, edit=None, **kw):
    new(); s = make()
    if edit: edit(s)
    show(tag + '_in', srf(s))
    try:
        cmds.rebuildSurface(s, rpo=True, rt=0, kr=0, **kw); show(tag, srf(s))
    except Exception as e: print(tag, 'FAILED', e)
mk = lambda: cmds.nurbsPlane(ax=(0, 1, 0), w=6, u=3, v=3, n='pl')[0]
bend = lambda p: cmds.move(0, 2, 0, p + '.cv[1][1]', p + '.cv[2][2]', r=True)
rs('pl666', mk, bend, su=6, du=1, sv=3, dv=1)
rs('pl_u', mk, bend, su=2, du=3, sv=3, dv=3, dir=0)
rs('pl_v', mk, bend, su=2, du=3, sv=2, dv=3, dir=1)
rs('pl_uv', mk, bend, su=2, du=3, sv=2, dv=3, dir=2)
rs('pl_u4', mk, bend, su=4, du=3, sv=3, dv=3, dir=0)
rs('flat_u', mk, lambda p: cmds.move(0.7, 0, 0, p + '.cv[2][*]', r=True), su=2, du=3, sv=3, dv=3, dir=0)
rs('bump1_u', mk, lambda p: cmds.move(0, 1, 0, p + '.cv[2][2]', r=True), su=2, du=3, sv=3, dv=3, dir=0)
rs('sphere', lambda: cmds.sphere(n='ball')[0], None, su=4, du=3, sv=4, dv=3, dir=2)
rs('sphere_u', lambda: cmds.sphere(n='ball')[0], None, su=4, du=3, sv=4, dv=3, dir=0)
rs('sphere_v', lambda: cmds.sphere(n='ball')[0], None, su=4, du=3, sv=4, dv=3, dir=1)
