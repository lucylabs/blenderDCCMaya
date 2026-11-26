import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
S = {}
def add(name, doc, body, issues="[]", tol="{}", skip='["uvs"]', dump=None):
    p = '{"issues": %s, "tol": %s, "skip": %s%s}' % (issues, tol, skip, (', "dump": %s' % dump) if dump else "")
    S[name] = '"""%s"""\nPARITY = %s\n\nimport maya.cmds as cmds\n\n' % (doc, p) + body
add("730_xo_freeze_normals", "Modify > Freeze Transformations with Normals (makeIdentity -a 1 -t 1 -r 1 -s 1 -n 1) of a rotated, non-uniformly scaled cube.",
    "m = cmds.polyCube(n='box')[0]\ncmds.rotate(30, 20, 0, m)\ncmds.scale(2, 1, 0.5, m)\ncmds.makeIdentity(m, apply=True, t=1, r=1, s=1, n=1)\n"
    "out_frozen = cmds.polyNormalPerVertex(m + '.vtx[0]', q=True, freezeNormal=True)\n", dump='["normals"]')
add("731_xo_freeze_normals_n2", "makeIdentity -a 1 -n 2 (freeze normals only for non-rigid) of a uniformly scaled, rotated cube.",
    "m = cmds.polyCube(n='box')[0]\ncmds.rotate(0, 45, 0, m)\ncmds.scale(2, 2, 2, m)\ncmds.makeIdentity(m, apply=True, t=1, r=1, s=1, n=2)\n"
    "out_frozen = cmds.polyNormalPerVertex(m + '.vtx[0]', q=True, freezeNormal=True)\n", dump='["normals"]')
add("732_xo_lock_normals", "Mesh Display > Lock Normals (polyNormalPerVertex -fn 1) on cube vertices 0-3, then move a vertex: locked normals stay.",
    "m = cmds.polyCube(n='box')[0]\ncmds.polyNormalPerVertex(m + '.vtx[0:3]', fn=True)\ncmds.move(0, 0.5, 0, m + '.vtx[2]', r=True)\n"
    "out_frozen = cmds.polyNormalPerVertex(m + '.vtx[0:7]', q=True, fn=True)\n", issues="[342]", dump='["normals"]')
add("733_xo_unlock_normals", "Set normal (polyNormalPerVertex -xyz 0 1 0) on vertex 2 then Unlock Normals (-ufn 1): back to face normals.",
    "m = cmds.polyCube(n='box')[0]\ncmds.polyNormalPerVertex(m + '.vtx[2]', xyz=(0, 1, 0))\nout_locked = cmds.polyNormalPerVertex(m + '.vtx[2]', q=True, fn=True)\n"
    "cmds.polyNormalPerVertex(m + '.vtx[2]', ufn=True)\nout_unlocked = cmds.polyNormalPerVertex(m + '.vtx[2]', q=True, fn=True)\n", issues="[342]", dump='["normals"]')
add("734_xo_set_normal_xyz", "polyNormalPerVertex -xyz 0 1 0 on the top vertices of a cube: a flat-shaded top look (locked).",
    "m = cmds.polyCube(n='box')[0]\ncmds.polyNormalPerVertex(m + '.vtx[2:5]', xyz=(0, 1, 0))\n", issues="[342]", dump='["normals"]')
TP = ("src = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='src')[0]\ncmds.move(0, 1, 0, src + '.vtx[12]', r=True)\ncmds.move(0, -0.5, 0, src + '.vtx[6]', r=True)\n"
      "dst = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='dst')[0]\ncmds.move(0, 0, 6, dst)\n")
add("735_xo_transfer_positions_component", "Mesh > Transfer Attributes, positions by component (transferAttributes -pos 1 -spa 3) between same-topology planes.",
    TP + "out_node = cmds.transferAttributes(src, dst, pos=1, nml=0, uvs=0, col=0, spa=3, sm=3)\nout_p = cmds.pointPosition(dst + '.vtx[12]')\n")
add("736_xo_transfer_positions_world", "transferAttributes -pos 1 -spa 0 (world, closest point) from a radius-1 sphere onto an overlapping radius-1.5 sphere.",
    "src = cmds.polySphere(r=1, sx=12, sy=8, n='src')[0]\ndst = cmds.polySphere(r=1.5, sx=8, sy=6, n='dst')[0]\n"
    "cmds.transferAttributes(src, dst, pos=1, spa=0, sm=0)\nout_p = cmds.pointPosition(dst + '.vtx[0]')\n", tol='{"pos": 1e-3}')
add("737_xo_transfer_uvs", "transferAttributes -uvs 2 -spa 0 (UVs, world) from a planar-projected plane to an identical plane.",
    "src = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n='src')[0]\ncmds.polyEditUV(src + '.map[*]', u=0.25, v=0.1)\ndst = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n='dst')[0]\n"
    "cmds.transferAttributes(src, dst, uvs=2, pos=0, spa=0, sus='map1', tus='map1')\nout_uv = cmds.polyEditUV(dst + '.map[0]', q=True)\n", skip="[]")
add("738_xo_poly_transfer_vertices", "polyTransfer -v 1 -ao src (vertex positions from an alternate object of the same topology).",
    TP + "out_node = cmds.polyTransfer(dst, ao=src, v=True, uv=False, vc=False)\nout_p = cmds.pointPosition(dst + '.vtx[12]')\n")
add("739_xo_poly_transfer_uvs", "polyTransfer -uv 1 -ao src (UVs only) from a plane whose UVs were moved.",
    "src = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='src')[0]\ncmds.polyEditUV(src + '.map[*]', u=0.5, v=0.0)\ndst = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='dst')[0]\n"
    "cmds.polyTransfer(dst, ao=src, uv=True, v=False)\nout_uv = cmds.polyEditUV(dst + '.map[4]', q=True)\n", skip="[]")
add("740_xo_smooth_exponential_c05", "Mesh > Smooth, exponential (polySmooth -mth 0 -dv 1 -c 0.5 continuity) of a cube.",
    "m = cmds.polyCube(n='box')[0]\ncmds.polySmooth(m, mth=0, dv=1, c=0.5)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n")
add("741_xo_smooth_linear", "Mesh > Smooth, linear (polySmooth -mth 1 -dv 1, 'Linear' method: quads from each n-gon, no rounding) of a cube.",
    "m = cmds.polyCube(n='box')[0]\ncmds.polySmooth(m, mth=1, dv=1)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n")
add("742_xo_smooth_linear_dv2", "polySmooth -mth 1 -dv 2 -peh 0 of a 1 x 2 x 1 box (linear, two levels).",
    "m = cmds.polyCube(h=2, n='box')[0]\ncmds.polySmooth(m, mth=1, dv=2)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n")
add("743_xo_smooth_exp_keep_border_off", "polySmooth -mth 0 -dv 1 -kb 0 (border not kept) of a 2 x 2 plane.",
    "m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='pl')[0]\ncmds.polySmooth(m, mth=0, dv=1, kb=0)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n")
add("744_xo_smooth_exp_keep_border_on", "polySmooth -mth 0 -dv 1 -kb 1 (keep border, default) of a 2 x 2 plane.",
    "m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='pl')[0]\ncmds.polySmooth(m, mth=0, dv=1, kb=1)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n")
add("745_xo_reduce_30", "Mesh > Reduce (polyReduce -ver 1 -p 30) of a 20 x 20 sphere: counts and bounds.",
    "m = cmds.polySphere(sx=20, sy=20, n='ball')[0]\ncmds.polyReduce(m, ver=1, p=30)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", skip='["uvs", "points"]', tol='{"out": 0.5}')
add("746_xo_reduce_30_triangulate_off", "polyReduce -ver 1 -p 30 -kqp 1 (keep quads) of a 12 x 12 plane.",
    "m = cmds.polyPlane(w=4, h=4, sx=12, sy=12, n='pl')[0]\ncmds.move(0, 1, 0, m + '.vtx[84]', r=True)\ncmds.polyReduce(m, ver=1, p=30, kqp=True)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", skip='["uvs", "points"]', tol='{"out": 0.5}')
for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
