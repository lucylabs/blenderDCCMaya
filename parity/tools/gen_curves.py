import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
CV = 'crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")\n'
H = 'PARITY = {"issues": %s, "tol": %s, "dump": ["nurbs"]}\n\nimport maya.cmds as cmds\n\n'
S = {}
def add(name, doc, body, issues="[114]", tol="{}"):
    S[name] = '"""%s"""\n' % doc + H % (issues, tol) + body

add("620_nc_rebuild_default", "Curves > Rebuild (rebuildCurve -rt 0 -s 4 -d 3 -kr 0, menu defaults) of a 5-CV cubic curve.",
    CV + "out_node = cmds.rebuildCurve(crv, ch=True, rpo=True, rt=0, end=1, kr=0, kcp=False, kep=True, kt=False, s=4, d=3, tol=0.01)\n"
    "out_spans = cmds.getAttr(crv + '.spans')\nout_range = cmds.getAttr(crv + '.minMaxValue')[0]\n")
add("621_nc_rebuild_linear8", "rebuildCurve -s 8 -d 1 (linear, 8 spans) with keepRange 1 (keep original parameter range).",
    CV + "cmds.rebuildCurve(crv, rpo=True, rt=0, kr=1, s=8, d=1)\n"
    "out_spans = cmds.getAttr(crv + '.spans')\nout_deg = cmds.getAttr(crv + '.degree')\nout_range = cmds.getAttr(crv + '.minMaxValue')[0]\n")
add("622_nc_rebuild_kr2", "rebuildCurve -s 3 -d 3 -kr 2 (parameter range 0 to #spans).",
    CV + "cmds.rebuildCurve(crv, rpo=True, rt=0, kr=2, s=3, d=3)\n"
    "out_range = cmds.getAttr(crv + '.minMaxValue')[0]\nout_spans = cmds.getAttr(crv + '.spans')\n")
add("623_nc_rebuild_keep_cps", "rebuildCurve -kcp 1 -d 2 (keep control points: one span per CV, degree 2).",
    CV + "cmds.rebuildCurve(crv, rpo=True, rt=0, kcp=True, d=2)\n"
    "out_spans = cmds.getAttr(crv + '.spans')\nout_deg = cmds.getAttr(crv + '.degree')\n")
add("624_nc_reverse", "Curves > Reverse Direction (reverseCurve) of a 5-CV curve: the CV order flips.",
    CV + "cmds.reverseCurve(crv, ch=True, rpo=True)\nout_first = cmds.pointPosition(crv + '.cv[0]')\nout_start = cmds.pointOnCurve(crv, pr=0.0, p=True)\n")
add("625_nc_offset_circle", "Curves > Offset > Offset Curve (offsetCurve -d 1) of a radius-3 circle: a radius-4 circle.",
    "c = cmds.circle(nr=(0, 1, 0), r=3, n='ring')[0]\nout_nodes = cmds.offsetCurve(c, d=1, ch=True)\n"
    "out_len = cmds.arclen(out_nodes[0])\n", tol='{"out": 1e-2}')
add("626_nc_offset_open", "offsetCurve -d 0.5 of an open planar CV curve in the XY plane (normal Z).",
    CV + "out_nodes = cmds.offsetCurve(crv, d=0.5, nr=(0, 0, 1))\nout_spans = cmds.getAttr(out_nodes[0] + '.spans')\n")
add("627_nc_fillet", "Curves > Fillet (filletCurve -r 1) between two crossing straight lines: a circular arc curve.",
    "a = cmds.curve(d=1, p=[(-5, 0, 0), (5, 0, 0)], n='lineA')\nb = cmds.curve(d=1, p=[(0, -5, 0), (0, 5, 0)], n='lineB')\n"
    "out_nodes = cmds.filletCurve(a + '.u[0.7]', b + '.u[0.7]', r=1)\n")
add("628_nc_attach", "Curves > Attach (attachCurve, menu defaults: connect, keep multiple knots) of two end-to-end lines/curves.",
    "a = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='cA')\nb = cmds.curve(d=3, p=[(4, 0, 0), (5, -2, 0), (7, -2, 0), (8, 0, 0)], n='cB')\n"
    "out_nodes = cmds.attachCurve(a, b, ch=True, rpo=True, kmk=True, m=0)\nout_spans = cmds.getAttr(a + '.spans')\n")
add("629_nc_attach_blend", "attachCurve -m 1 -bb 0.5 (blend) of two curves with a gap between them.",
    "a = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='cA')\nb = cmds.curve(d=3, p=[(5, 0, 0), (6, -2, 0), (8, -2, 0), (9, 0, 0)], n='cB')\n"
    "out_nodes = cmds.attachCurve(a, b, rpo=True, m=1, bb=0.5, kmk=False)\nout_spans = cmds.getAttr(a + '.spans')\n")
add("630_nc_detach", "Curves > Detach (detachCurve at u=0.75 of a 2-span curve): two curves.",
    CV + "out_nodes = cmds.detachCurve(crv + '.u[0.75]', ch=True, rpo=True)\nout_curves = out_nodes[:2]\n")
add("631_nc_detach_two", "detachCurve at two parameters (u=0.5 and u=1.5): three pieces.",
    CV + "out_nodes = cmds.detachCurve(crv + '.u[0.5]', crv + '.u[1.5]', rpo=True)\n")
add("632_nc_extend", "Curves > Extend > Extend Curve (extendCurve -d 2, menu defaults: linear, end at end) of a CV curve.",
    CV + "out_nodes = cmds.extendCurve(crv, d=2, em=0, et=0, s=1, rpo=True)\nout_len = cmds.arclen(crv)\n", tol='{"out": 1e-2}')
add("633_nc_extend_circular_start", "extendCurve -et 1 (circular) -s 0 (start) -d 1.",
    CV + "cmds.extendCurve(crv, d=1, et=1, s=0, rpo=True)\nout_spans = cmds.getAttr(crv + '.spans')\n")
add("634_nc_insert_knot", "Curves > Insert Knot (insertKnotCurve -p 0.5 -nk 1) on a 2-span curve: shape kept, one more span.",
    CV + "cmds.insertKnotCurve(crv + '.u[0.5]', ch=True, rpo=True, nk=1, add=True)\nout_spans = cmds.getAttr(crv + '.spans')\n")
add("635_nc_insert_knot_between", "insertKnotCurve between two params (-ib 1 -nk 2): two knots evenly between u=0 and u=1.",
    CV + "cmds.insertKnotCurve(crv + '.u[0]', crv + '.u[1]', ib=True, nk=2, rpo=True)\nout_spans = cmds.getAttr(crv + '.spans')\n")
add("636_nc_smooth", "Curves > Smooth (smoothCurve -s 10) on all CVs of a zig-zag 7-CV curve, ends kept.",
    "z = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (2, -2, 0), (3, 2, 0), (4, -2, 0), (5, 2, 0), (6, 0, 0)], n='zig')\n"
    "cmds.smoothCurve(z + '.cv[*]', s=10, rpo=True)\nout_cv3 = cmds.pointPosition(z + '.cv[3]')\n", issues="[114]", tol='{"pos": 1e-3}')
add("637_nc_close", "Curves > Open/Close (closeCurve -ps 1, menu: preserve shape) of an open 5-CV curve: periodic.",
    CV + "cmds.closeCurve(crv, ch=True, ps=1, rpo=True, bb=0.5, bki=False, p=0.1)\nout_form = cmds.getAttr(crv + '.form')\nout_spans = cmds.getAttr(crv + '.spans')\n")
add("638_nc_close_blend", "closeCurve -ps 0 (ignore shape: move ends together) of an open curve.",
    CV + "cmds.closeCurve(crv, ps=0, rpo=True)\nout_form = cmds.getAttr(crv + '.form')\n")
add("639_nc_open_circle", "Open/Close on a periodic circle (closeCurve opens it): form open, CVs kept.",
    "c = cmds.circle(nr=(0, 1, 0), r=2, n='ring')[0]\ncmds.closeCurve(c, ps=1, rpo=True)\nout_form = cmds.getAttr(c + '.form')\nout_spans = cmds.getAttr(c + '.spans')\n")
add("640_nc_curve_on_surface", "curveOnSurface (degree 3, 4 UV points) on a default NURBS plane: CV count, arc length.",
    "p = cmds.nurbsPlane(ax=(0, 1, 0), w=10, n='pl')[0]\n"
    "out_cos = cmds.curveOnSurface(p, d=3, uv=[(0.1, 0.1), (0.3, 0.6), (0.6, 0.4), (0.9, 0.9)])\n"
    "out_count = cmds.getAttr(out_cos + '.spans')\nout_len = cmds.arclen(out_cos)\n", tol='{"out": 1e-2}')
add("641_nc_bezier", "Bezier curve (curve -bezier, one segment) then bezierCurveToNurbs: shape type and CVs.",
    "b = cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 3, 0), (4, 3, 0), (5, 0, 0)], k=[0, 0, 0, 1, 1, 1], n='bez')\n"
    "out_type = cmds.nodeType(cmds.listRelatives(b, s=True)[0])\ncmds.bezierCurveToNurbs(b)\n"
    "out_type2 = cmds.nodeType(cmds.listRelatives(b, s=True)[0])\nout_spans = cmds.getAttr(b + '.spans')\n")
add("642_nc_bezier_two_segments", "Bezier curve with two segments (7 points) converted with bezierCurveToNurbs: midpoint position.",
    "b = cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)], "
    "k=[0, 0, 0, 1, 1, 1, 2, 2, 2], n='bez')\ncmds.bezierCurveToNurbs(b)\nout_mid = cmds.pointOnCurve(b, pr=1.0, p=True)\n")
add("643_nc_arclen", "arclen of a CV curve, a radius-2 circle and a 10-unit line.",
    CV + "c = cmds.circle(r=2, n='ring')[0]\nl = cmds.curve(d=1, p=[(0, 0, 0), (10, 0, 0)], n='line')\n"
    "out_crv = cmds.arclen(crv)\nout_circle = cmds.arclen(c)\nout_line = cmds.arclen(l)\n", tol='{"out": 1e-3}')
add("644_nc_point_on_curve", "pointOnCurve -pr 0.5 queries: position, normalized tangent, tangent, normal, curvature.",
    CV + "out_p = cmds.pointOnCurve(crv, pr=0.5, p=True)\nout_nt = cmds.pointOnCurve(crv, pr=0.5, nt=True)\n"
    "out_t = cmds.pointOnCurve(crv, pr=0.5, t=True)\nout_nn = cmds.pointOnCurve(crv, pr=0.5, nn=True)\n"
    "out_k = cmds.pointOnCurve(crv, pr=0.5, cr=True)\n", tol='{"out": 1e-3}')
add("645_nc_point_on_curve_percent", "pointOnCurve -top 1 (turnOnPercentage) at 25 / 50 / 100 percent of a curve.",
    CV + "out_p25 = cmds.pointOnCurve(crv, top=True, pr=0.25, p=True)\nout_p50 = cmds.pointOnCurve(crv, top=True, pr=0.5, p=True)\n"
    "out_p100 = cmds.pointOnCurve(crv, top=True, pr=1.0, p=True)\n", tol='{"out": 1e-3}')
add("646_nc_point_on_curve_node", "pointOnCurve -ch 1 creates a pointOnCurveInfo node: its position attribute at u=1.2.",
    CV + "info = cmds.pointOnCurve(crv, ch=True, pr=1.2)\nout_type = cmds.nodeType(info)\nout_pos = cmds.getAttr(info + '.position')[0]\n", tol='{"out": 1e-3}')
for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
