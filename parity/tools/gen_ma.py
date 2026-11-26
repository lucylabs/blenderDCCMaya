"""Write the Maya ASCII parity scenarios 3500-3599 (the kit's .ma reader and writer). python3 tools/gen_ma.py

Each row builds a scene with maya.cmds (bodies of existing rows, named in the docstring, plus a few of its own),
then: mayapy saves it as .ma (files/<row>.ma) -> the kit's File > Import of that .ma (row <name>@ma, history
compared: the reader replays it); the kit's shim run -> the kit's .ma (File > Export All) -> Maya File > Open
(row <name>@re-ma)."""

import ast
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(HERE, "..", "scenarios")

SOURCES = [300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320,
           350, 351, 352, 353, 355, 356, 357, 358]

OWN = [
    ("ma_history_chain", "polyCube -> polyExtrudeFacet -> vertex tweak -> polySmooth, a per-face blinn (history "
     "replayed from the .ma)", {"dump": ["materials"]}, '''
import maya.cmds as cmds

c = cmds.polyCube(n="ext")[0]
cmds.polyExtrudeFacet(c + ".f[1]", ltz=1)
cmds.move(0, 0.2, 0, c + ".vtx[0]", r=True)
cmds.polySmooth(c, dv=1)
m = cmds.shadingNode("blinn", asShader=True, n="bl")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="blSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
cmds.sets(c + ".f[0:3]", e=True, forceElement=sg)
cmds.select(clear=True)
'''),
    ("ma_primitives_history", "every polygon primitive with non-default creation flags, moved (creation nodes in the "
     ".ma)", {}, '''
import maya.cmds as cmds

cmds.polySphere(r=2, sx=10, sy=6, n="sph")
cmds.polyCylinder(r=1, h=3, sx=8, sy=2, n="cyl"); cmds.move(4, 0, 0, "cyl")
cmds.polyCone(r=1, h=2, sx=6, n="cone"); cmds.move(-4, 0, 0, "cone")
cmds.polyPlane(w=3, h=2, sx=3, sy=2, n="pln"); cmds.move(0, 0, 4, "pln")
cmds.polyTorus(r=2, sr=0.3, sa=12, sh=6, n="tor"); cmds.move(0, 0, -5, "tor")
cmds.polyCube(w=1, h=2, d=3, sx=2, sy=2, sz=2, n="box"); cmds.rotate(0, 30, 0, "box")
cmds.select(clear=True)
'''),
    ("ma_curves_locators", "NURBS curves (curve -d 3, circle history), a locator with a local position, a group "
     "with a pivot", {"dump": ["nurbs"]}, '''
import maya.cmds as cmds

cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0), (5, 1, 1)], n="arc")
cmds.circle(nr=(0, 1, 0), r=2, s=12, n="hoop")
cmds.move(0, 3, 0, "hoop")
cmds.spaceLocator(n="loc")
cmds.move(1, 2, 3, "loc")
g = cmds.group("arc", "loc", n="rig")
cmds.xform(g, piv=(1, 0, 0))
cmds.rotate(0, 45, 0, g)
cmds.select(clear=True)
'''),
    ("ma_custom_attrs_connections", "custom attributes (double / long / bool / enum / string) keyed and connected "
     "between transforms", {}, '''
import maya.cmds as cmds

a = cmds.polyCube(n="ctrl")[0]
b = cmds.polySphere(n="follow")[0]
cmds.addAttr(a, ln="power", at="double", min=0, max=10, dv=2.5, k=True)
cmds.addAttr(a, ln="count", at="long", dv=3, k=True)
cmds.addAttr(a, ln="enabled", at="bool", dv=True, k=True)
cmds.addAttr(a, ln="label", dt="string")
cmds.setAttr(a + ".label", "hello", type="string")
cmds.setAttr(a + ".power", 7.5)
cmds.setKeyframe(a, at="power", t=1, v=1)
cmds.setKeyframe(a, at="power", t=10, v=9)
cmds.connectAttr(a + ".translateX", b + ".translateY")
cmds.setAttr(a + ".translateX", 2)
cmds.currentTime(5)
cmds.select(clear=True)
'''),
    ("ma_deformer_stack", "a mesh with a blendShape and a skinCluster (Maya's deformer stack Orig -> blendShape -> "
     "skinCluster), a joint turned", {"dump": ["skin", "blendshape"]}, """
import maya.cmds as cmds

b = cmds.polyCube(n="body", sx=2, sy=2, sz=2)[0]
t = cmds.duplicate(b, n="tgt")[0]
cmds.move(0, 0.5, 0, t + ".vtx[0:5]", r=True)
cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, -1, 0))
j2 = cmds.joint(n="j2", p=(0, 1, 0))
cmds.select(clear=True)
bs = cmds.blendShape(t, b, n="bs")[0]
cmds.setAttr(bs + ".tgt", 0.5)
cmds.skinCluster(j1, j2, b, n="sk")
cmds.delete(t)
cmds.rotate(0, 0, 30, j2)
cmds.select(clear=True)
"""),
    ("ma_constraints", "parent (maintain offset), point (offset, weight 0.5), orient, scale and aim constraints",
     {}, """
import maya.cmds as cmds

a = cmds.polyCube(n="drv")[0]
cmds.move(1, 2, 3, a)
cmds.rotate(10, 20, 30, a)
cmds.scale(1, 2, 1, a)
o = cmds.polySphere(n="pc")[0]
cmds.move(5, 0, 0, o)
cmds.parentConstraint(a, o, mo=True, n="pcon")
p = cmds.polyCone(n="pt")[0]
cmds.pointConstraint(a, p, offset=(0, 1, 0), w=0.5)
r = cmds.polyCylinder(n="ori")[0]
cmds.orientConstraint(a, r)
s = cmds.polyPlane(n="sc")[0]
cmds.scaleConstraint(a, s)
m = cmds.polyTorus(n="aim")[0]
cmds.move(-3, 0, 0, m)
cmds.aimConstraint(a, m, aim=(0, 1, 0), u=(1, 0, 0), wut="scene")
cmds.select(clear=True)
"""),
    ("ma_nurbs_surfaces", "NURBS surfaces: nurbsPlane and sphere with history, a plane and a periodic sphere "
     "without (nurbsSurface .cc data)", {"dump": ["nurbs"]}, """
import maya.cmds as cmds

cmds.nurbsPlane(n="np", u=2, v=3, w=2, lr=1.5)
cmds.sphere(n="ns", r=2, s=6, nsp=4)
cmds.move(4, 0, 0, "ns")
cmds.nurbsPlane(n="npc", u=1, v=2, w=2, ax=(0, 1, 0), ch=False)
cmds.move(0, 3, 0, "npc")
cmds.sphere(n="nsc", s=4, nsp=2, ch=False)
cmds.move(-4, 0, 0, "nsc")
cmds.select(clear=True)
"""),
    ("ma_reference", "a referenced .ma (namespace prop) whose cube is moved: file -r and the reference node's "
     "setAttr edit", {"limit": "the kit's referenced mesh is the source file's data: its creation node keeps the "
                      "file's name (polyCube1), Maya's is prop:polyCube1"}, """
import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "ma_ref")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="refbox")[0]
cmds.move(0, 1, 0, b)
cmds.file(rename=os.path.join(D, "r3557.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, reference=True, namespace="prop")
cmds.move(2, 1, 0, "prop:refbox")
cmds.polySphere(n="own")
cmds.select(clear=True)
"""),
    ("ma_replay_flags", "polyExtrudeFacet -lsx / -lsy (local scale), move -ls on an object under a turned group, "
     "spaceLocator -p (local position) in the history replay", {}, """
import maya.cmds as cmds

c = cmds.polyCube(n="ext")[0]
cmds.polyExtrudeFacet(c + ".f[1]", ltz=1, lsx=0.5, lsy=0.7)
g = cmds.group(em=True, n="grp")
cmds.rotate(0, 45, 0, g)
k = cmds.polyCube(n="kid")[0]
cmds.parent(k, g)
cmds.rotate(0, 0, 30, k)
cmds.move(1, 0, 0, k, r=True, ls=True)
cmds.move(0, 2, 0, k, r=True, ls=True)
loc = cmds.spaceLocator(n="loc", p=(1, 2, 3))[0]
cmds.move(0, 0, 1, loc)
cmds.select(clear=True)
"""),
    ("ma_slow_fast_tangents", "Slow and Fast tangents (keyTangent -itt slow / fast), and one key of each on an "
     "Auto curve", {}, """
import maya.cmds as cmds

c = cmds.polyCube(n="k")[0]
for at in ("ty", "tx", "tz"):
    for t, v in ((1, 0), (10, 4), (20, 1)):
        cmds.setKeyframe(c, at=at, t=t, v=v)
cmds.keyTangent(c, at="ty", itt="slow", ott="slow")
cmds.keyTangent(c, at="tx", itt="fast", ott="fast")
cmds.keyTangent(c, at="tz", t=(10, 10), itt="slow", ott="fast")
out_types = [cmds.keyTangent("k.ty", q=True, itt=True), cmds.keyTangent("k.tx", q=True, ott=True),
             cmds.keyTangent("k.tz", q=True, itt=True), cmds.keyTangent("k.tz", q=True, ott=True)]
out_angles = [round(a, 3) for a in cmds.keyTangent("k.ty", q=True, ia=True) + cmds.keyTangent("k.tx", q=True, oa=True)]
cmds.select(clear=True)
"""),
]

HEAD = '''"""%s"""
PARITY = %r
'''


def body_of(path):
    src = open(path).read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "PARITY" for t in node.targets):
            end = node.end_lineno
            return "\n".join(src.splitlines()[end:]), ast.literal_eval(node.value), ast.get_docstring(tree)
    doc_end = tree.body[0].end_lineno if tree.body and isinstance(tree.body[0], ast.Expr) else 0
    return "\n".join(src.splitlines()[doc_end:]), {}, ast.get_docstring(tree)


def main():
    names = {int(f.split("_")[0]): f for f in os.listdir(SC) if f.endswith(".py") and f.split("_")[0].isdigit()}
    num = 3500
    for src in SOURCES:
        f = names[src]
        body, parity, doc = body_of(os.path.join(SC, f))
        keep = {k: v for k, v in parity.items() if k in ("dump", "tol", "skip", "limit", "accepted_skip", "accepted")}
        keep["import"] = ["ma"]
        keep["reexport"] = ["ma"]
        desc = "Maya ASCII: %s (scene of %s)" % ((doc or "").split("\n")[0].rstrip(".").replace("File interop: ", ""), f[:-3])
        name = "%d_ma_%s.py" % (num, f[:-3].split("_", 1)[1])
        with open(os.path.join(SC, name), "w") as fh:
            fh.write(HEAD % (desc, keep) + body.rstrip() + "\n")
        num += 1
    num = 3550
    for name, doc, parity, body in OWN:
        p = dict(parity, **{"import": ["ma"], "reexport": ["ma"]})
        with open(os.path.join(SC, "%d_%s.py" % (num, name)), "w") as fh:
            fh.write(HEAD % ("Maya ASCII: " + doc, p) + body)
        num += 1
    print("written", num)


if __name__ == "__main__":
    main()
