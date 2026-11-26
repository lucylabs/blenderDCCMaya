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
