"""sweepMeshCreator defaults and the other interpolation modes (Start to End / EP to EP / Distance) on an open 5-span curve."""
from mhelp import *
import maya.mel as mel
from p42_sweep_params import params, line
if __name__ == "__main__":
    new(); c = cmds.circle(nr=(0, 1, 0), r=3, n='path')[0]; cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    show('defaults', {a: cmds.getAttr(node + '.' + a) for a in ('interpolationMode', 'interpolationSteps', 'interpolationPrecision', 'interpolationDistance', 'profilePolySides')})
    pts = [(0, 0, 0), (2, 1, 0), (4, 0, 0), (6, -1, 0), (8, 0, 0), (10, 2, 0)]
    for m in (1, 2, 3):
        show('arc_ep mode%d' % m, params(line(pts), mode=m))
        show('arc_ep d2 mode%d' % m, params(lambda: cmds.curve(d=2, p=pts, n='path'), mode=m))
    show('arc_ep d2 mode0', params(lambda: cmds.curve(d=2, p=pts, n='path')))
    show('arc_ep d5 mode0', params(lambda: cmds.curve(d=5, p=pts + [(12, 0, 0), (14, 1, 0)], n='path')))
    show('arc_ep d5 mode2', params(lambda: cmds.curve(d=5, p=pts + [(12, 0, 0), (14, 1, 0)], n='path'), mode=2))
    show('arc_ep mode2 st3', params(line(pts), mode=2, steps=3))
