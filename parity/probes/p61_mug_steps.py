"""401_wf_mug step by step: the last 16 points after each extrude (to find where the handle points part from the kit)."""
from mhelp import *
def pts(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    return [[round(c, 5) for c in (p.x, p.y, p.z)] for p in f.getPoints()]
new()
mug = cmds.polyCylinder(r=1, h=2, sx=12, sy=4, n="mug")[0]
rim = cmds.ls(cmds.polyListComponentConversion(mug + ".f[49]", fromFace=True, toEdge=True), flatten=True)
cmds.polyExtrudeFacet(mug + ".f[49]", offset=0.1, ch=1)
cmds.polyExtrudeFacet(mug + ".f[49]", localTranslateZ=-1.7, ch=1)
show('s2', pts(mug))
cmds.polyExtrudeFacet(mug + ".f[12]", mug + ".f[24]", keepFacesTogether=True, localTranslateZ=0.6, ch=1)
show('s3', pts(mug))
cmds.polyExtrudeFacet(mug + ".f[12]", mug + ".f[24]", keepFacesTogether=True, localTranslateZ=0.3, ch=1)
show('s4', pts(mug))
cmds.polyBevel3(rim, fraction=0.3, offsetAsFraction=True, segments=2, ch=1)
show('s5', pts(mug))
show('rim', rim)
