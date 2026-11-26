import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
S = {}
def add(name, doc, body, issues="[]", tol="{}", skip='["uvs"]', dump=None):
    p = '{"issues": %s, "tol": %s, "skip": %s%s}' % (issues, tol, skip, (', "dump": %s' % dump) if dump else "")
    S[name] = '"""%s"""\nPARITY = %s\n\nimport maya.cmds as cmds\n\n' % (doc, p) + body
END = "out_sel = cmds.ls(sl=True, fl=True)\nout_n = len(out_sel)\ncmds.polySelectConstraint(dis=True)\n"
add("710_xs_constraint_angle_edges", "polySelectConstraint -m 3 -t 0x8000 -a 1 -ab 80 100 (edges whose faces meet at 80-100 deg) on a cylinder.",
    "m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=0x8000, a=1, ab=(80, 100))\n" + END, issues="[435]")
add("711_xs_constraint_angle_propagation", "polySelectConstraint -pp 4 -ap 1 -at 30 (Select > Use Constraint angle propagation) from one sphere face.",
    "m = cmds.polyCube(n='box')[0]\ncmds.polyBevel3(m + '.e[*]', fraction=0.2, segments=1)\ncmds.select(m + '.f[0]')\n"
    "cmds.polySelectConstraint(pp=4, ap=1, at=30)\n" + END, issues="[435]")
add("712_xs_constraint_border_edges", "polySelectConstraint -m 3 -t 0x8000 -w 1 (border edges) on a 4 x 4 plane.",
    "m = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='pl')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=0x8000, w=1)\n" + END)
add("713_xs_constraint_border_verts", "polySelectConstraint -m 3 -t 1 -w 2 (inside vertices, not on a border) on a 4 x 4 plane.",
    "m = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='pl')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=1, w=2)\n" + END)
add("714_xs_constraint_area", "polySelectConstraint -m 3 -t 8 -ga 1 -gab 0 0.3 (faces with area up to 0.3) on a sphere.",
    "m = cmds.polySphere(r=1, sx=8, sy=6, n='ball')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=8, ga=1, gab=(0, 0.3))\n" + END)
add("715_xs_constraint_order", "polySelectConstraint -m 3 -t 1 -order 1 -orb 8 8 (vertices with 8 edges: the poles) on a sphere.",
    "m = cmds.polySphere(r=1, sx=8, sy=6, n='ball')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=1, order=1, orb=(8, 8))\n" + END)
add("716_xs_constraint_sides", "polySelectConstraint -m 3 -t 8 -sz 1 (triangles) on a sphere: the pole faces.",
    "m = cmds.polySphere(r=1, sx=8, sy=6, n='ball')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=8, sz=1)\n" + END)
add("717_xs_hard_edges", "Select > Select Hard Edges (polySelectConstraint -m 3 -t 0x8000 -sm 1) on a cylinder (caps hard, sides soft).",
    "m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=0x8000, sm=1)\n" + END)
add("718_xs_mesh_border_mel", "Select > Select Border Edge Tool's batch form: Select > Select Borders (polySelectConstraint -m 2 -t 0x8000 -w 1 on all edges) of a plane with a hole.",
    "m = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n='pl')[0]\ncmds.delete(m + '.f[4]')\ncmds.select(m + '.e[*]')\ncmds.polySelectConstraint(m=2, t=0x8000, w=1)\n" + END, issues="[463]")
add("719_xs_constraint_length", "polySelectConstraint -m 3 -t 0x8000 -l 1 -lb 1.5 3 (edges 1.5-3 long) on a 1 x 2 x 3 box.",
    "m = cmds.polyCube(w=1, h=2, d=3, n='box')[0]\ncmds.select(m)\ncmds.polySelectConstraint(m=3, t=0x8000, l=1, lb=(1.5, 3))\n" + END)
UVH = '{"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["uv_sets"]}'
def uv(name, doc, body):
    S[name] = '"""%s"""\nPARITY = %s\n\nimport maya.cmds as cmds\n\nm = cmds.polyCube(n="box")[0]\n' % (doc, UVH) + body
uv("720_xs_uvset_create", "UV Set Editor > New (polyUVSet -create -uvSet map2): sets listed, current stays map1.",
   "out_new = cmds.polyUVSet(m, create=True, uvSet='map2')\nout_all = cmds.polyUVSet(m, q=True, allUVSets=True)\nout_cur = cmds.polyUVSet(m, q=True, currentUVSet=True)\n")
uv("721_xs_uvset_rename", "polyUVSet -rename -uvSet map1 -newUVSet baseUV.",
   "cmds.polyUVSet(m, rename=True, uvSet='map1', newUVSet='baseUV')\nout_all = cmds.polyUVSet(m, q=True, allUVSets=True)\nout_cur = cmds.polyUVSet(m, q=True, currentUVSet=True)\n")
uv("722_xs_uvset_copy", "polyUVSet -copy -uvSet map1 -newUVSet map3: new set with map1's UVs.",
   "cmds.polyUVSet(m, copy=True, uvSet='map1', newUVSet='map3')\nout_all = cmds.polyUVSet(m, q=True, allUVSets=True)\n"
   "cmds.polyUVSet(m, currentUVSet=True, uvSet='map3')\nout_uv = cmds.polyEditUV(m + '.map[3]', q=True)\n")
uv("723_xs_uvset_delete", "polyUVSet -create map2 then -delete map2: back to map1 only.",
   "cmds.polyUVSet(m, create=True, uvSet='map2')\ncmds.polyUVSet(m, delete=True, uvSet='map2')\nout_all = cmds.polyUVSet(m, q=True, allUVSets=True)\n")
uv("724_xs_uvset_current", "polyUVSet -currentUVSet -uvSet map2 then query current and perInstance-less list.",
   "cmds.polyUVSet(m, create=True, uvSet='map2')\ncmds.polyUVSet(m, currentUVSet=True, uvSet='map2')\nout_cur = cmds.polyUVSet(m, q=True, currentUVSet=True)\n"
   "out_count = cmds.polyEvaluate(m, uv=True)\n")
for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
