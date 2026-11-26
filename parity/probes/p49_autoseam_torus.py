"""u3dAutoSeam -s 0 -p 1 on tori: which edges does Maya cut (vertex pairs, ring / section index), with the default UVs
and with every UV sewn first."""
from mhelp import *
cmds.loadPlugin('Unfold3D', quiet=True)
def run(sx, sy, sew=False):
    new(); t = cmds.polyTorus(n='ring', sx=sx, sy=sy)[0]
    if sew:
        cmds.polyMapSew(t + '.e[*]')
    before = cmds.polyEvaluate(t, uvShell=True)
    cmds.select(cl=True)
    cmds.u3dAutoSeam(t, s=0, p=1)
    sel = cmds.ls(sl=True, fl=True)
    edges = []
    for e in sel:
        if '.e[' in e:
            vs = cmds.polyInfo(e, edgeToVertex=True)[0].split()[2:4]
            edges.append((int(e.split('[')[1][:-1]), [int(v) for v in vs]))
    return dict(before=before, after=cmds.polyEvaluate(t, uvShell=True), hist=cmds.listHistory(t), edges=edges)
if __name__ == "__main__":
    show('12x8', run(12, 8))
    show('12x8sew', run(12, 8, True))
    show('20x20', run(20, 20))
    show('8x6', run(8, 6))
