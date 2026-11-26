import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
H = 'PARITY = {"issues": %s, "tol": %s, "dump": ["nurbs"], "skip": ["uvs"]}\n\nimport maya.cmds as cmds\n\n'
S = {}
def add(name, doc, body, issues="[114, 138]", tol="{}"):
    S[name] = '"""%s"""\n' % doc + H % (issues, tol) + body
TWO = "a = cmds.circle(nr=(0, 1, 0), r=2, n='c0')[0]\nb = cmds.circle(nr=(0, 1, 0), r=1, n='c1')[0]\ncmds.move(0, 4, 0, b)\n"
THREE = TWO + "c = cmds.circle(nr=(0, 1, 0), r=3, n='c2')[0]\ncmds.move(0, 8, 0, c)\n"
PROF = "prof = cmds.curve(d=3, p=[(1, 0, 0), (3, 1, 0), (2, 3, 0), (3, 5, 0), (1, 6, 0)], n='profile')\n"
add("650_ns_loft_two", "Surfaces > Loft (loft, menu defaults) of two circles: radius 2 at y 0, radius 1 at y 4.",
    TWO + "out_nodes = cmds.loft(a, b, ch=True, u=True, c=False, ar=True, d=3, ss=1, rn=False, po=0, rsn=True)\n"
    "out_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]\n")
add("651_ns_loft_three", "loft of three circles (-u 1 -ss 1 -d 3): spans and degree.",
    THREE + "out_nodes = cmds.loft(a, b, c, u=True, d=3, ss=1)\nout_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]\nout_deg = cmds.getAttr(out_nodes[0] + '.degreeUV')[0]\n")
add("652_ns_loft_ss2_linear", "loft of three circles -d 1 -ss 2 (linear, two sections per span).",
    THREE + "out_nodes = cmds.loft(a, b, c, u=True, d=1, ss=2)\nout_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]\nout_deg = cmds.getAttr(out_nodes[0] + '.degreeUV')[0]\n")
add("653_ns_loft_nonuniform", "loft of three circles -u 0 (chord-length parameterization, not uniform) -d 3.",
    THREE + "out_nodes = cmds.loft(a, b, c, u=False, d=3)\nout_range = cmds.getAttr(out_nodes[0] + '.minMaxRangeV')[0]\n")
add("654_ns_revolve_default", "Surfaces > Revolve (revolve, menu defaults: Y axis, 0-360, 8 segments) of a profile curve.",
    PROF + "out_nodes = cmds.revolve(prof, ch=True, po=0, rn=False, ssw=0, esw=360, ut=False, tol=0.01, d=3, s=8, ulp=True, ax=(0, 1, 0))\n"
    "out_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]\n")
add("655_ns_revolve_half", "revolve -ssw 0 -esw 180 -s 4 (half revolution, 4 segments).",
    PROF + "out_nodes = cmds.revolve(prof, ssw=0, esw=180, s=4, ax=(0, 1, 0))\nout_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]\n")
add("656_ns_revolve_x_axis", "revolve -ax 1 0 0 (about X) of a profile curve, 6 segments.",
    PROF + "out_nodes = cmds.revolve(prof, ax=(1, 0, 0), s=6)\n")
add("657_ns_revolve_linear", "revolve -d 1 -s 6 (linear sweep: a faceted surface).",
    PROF + "out_nodes = cmds.revolve(prof, d=1, s=6, ax=(0, 1, 0))\nout_deg = cmds.getAttr(out_nodes[0] + '.degreeUV')[0]\n")
add("658_ns_extrude_tube", "Surfaces > Extrude (extrude, Tube, at path, component pivot) of a circle along a curved path.",
    "prof = cmds.circle(nr=(0, 1, 0), r=0.5, n='prof')[0]\npath = cmds.curve(d=3, p=[(0, 0, 0), (0, 3, 0), (3, 6, 0), (6, 6, 0)], n='path')\n"
    "out_nodes = cmds.extrude(prof, path, ch=True, rn=False, po=0, et=2, ucp=1, fpt=1, upn=1, rotation=0, scale=1, rsp=1)\n")
add("659_ns_extrude_distance", "extrude -et 0 (distance) -l 5 along Z of a CV curve.",
    "c = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0)], n='crv')\n"
    "out_nodes = cmds.extrude(c, et=0, d=(0, 0, 1), l=5)\nout_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]\n")
add("660_ns_planar", "Surfaces > Planar (planarSrf) of a closed linear square curve: a trimmed planar surface.",
    "sq = cmds.curve(d=1, p=[(0, 0, 0), (4, 0, 0), (4, 0, 4), (0, 0, 4), (0, 0, 0)], n='sq')\n"
    "out_nodes = cmds.planarSrf(sq, ch=True, d=3, ko=False, tol=0.01, rn=False, po=0)\nout_type = cmds.nodeType(cmds.listRelatives(out_nodes[0], s=True)[0])\n")
add("661_ns_birail1", "Surfaces > Birail > Birail 1 (singleProfileBirailSurface): one profile between two straight rails.",
    "r1 = cmds.curve(d=1, p=[(0, 0, 0), (0, 0, 10)], n='rail1')\nr2 = cmds.curve(d=1, p=[(4, 0, 0), (4, 0, 10)], n='rail2')\n"
    "pr = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='prof')\n"
    "out_nodes = cmds.singleProfileBirailSurface(pr, r1, r2, ch=True, po=0, tm=1, tp1=1)\n")
add("662_ns_birail2", "Birail 2 (doubleProfileBirailSurface): two profiles (arc and flat) at the rail ends.",
    "r1 = cmds.curve(d=1, p=[(0, 0, 0), (0, 0, 10)], n='rail1')\nr2 = cmds.curve(d=1, p=[(4, 0, 0), (4, 0, 10)], n='rail2')\n"
    "p1 = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='prof1')\n"
    "p2 = cmds.curve(d=3, p=[(0, 0, 10), (1, 0.5, 10), (3, 0.5, 10), (4, 0, 10)], n='prof2')\n"
    "out_nodes = cmds.doubleProfileBirailSurface(p1, p2, r1, r2, ch=True, po=0, tm=1, tp1=1, tp2=1, bl=0.5)\n")
B4 = ("e1 = cmds.curve(d=1, p=[(0, 0, 0), (4, 0, 0)], n='e1')\ne2 = cmds.curve(d=3, p=[(4, 0, 0), (5, 1, 1.5), (5, 1, 2.5), (4, 0, 4)], n='e2')\n"
      "e3 = cmds.curve(d=1, p=[(4, 0, 4), (0, 0, 4)], n='e3')\ne4 = cmds.curve(d=1, p=[(0, 0, 4), (0, 0, 0)], n='e4')\n")
add("663_ns_boundary", "Surfaces > Boundary (boundary, menu defaults) of four curves meeting at corners.",
    B4 + "out_nodes = cmds.boundary(e1, e2, e3, e4, ch=True, po=0, order=True, ept=0.01, ep=0)\n")
add("664_ns_square", "Surfaces > Square (squareSurface) of the same four corner-meeting curves.",
    B4 + "out_nodes = cmds.squareSurface(e1, e2, e3, e4, ch=True, po=0, ct1=0, ct2=0, ct3=0, ct4=0)\n")
add("665_ns_rebuild_surface", "Surfaces > Rebuild (rebuildSurface -su 4 -sv 4 -du 3 -dv 3, menu defaults) of a NURBS sphere.",
    "s = cmds.sphere(n='ball')[0]\ncmds.rebuildSurface(s, ch=True, rpo=True, rt=0, end=1, kr=0, kcp=False, kc=False, su=4, du=3, sv=4, dv=3, tol=0.01, fr=0, dir=2)\n"
    "out_spans = cmds.getAttr(s + '.spansUV')[0]\n")
add("666_ns_rebuild_surface_linear", "rebuildSurface -du 1 -dv 1 -su 6 -sv 3 of a NURBS plane bent by moving CVs.",
    "p = cmds.nurbsPlane(ax=(0, 1, 0), w=6, u=3, v=3, n='pl')[0]\ncmds.move(0, 2, 0, p + '.cv[1][1]', p + '.cv[2][2]', r=True)\n"
    "cmds.rebuildSurface(p, rpo=True, rt=0, kr=0, su=6, du=1, sv=3, dv=1)\nout_spans = cmds.getAttr(p + '.spansUV')[0]\n")
add("667_ns_reverse_u", "Surfaces > Reverse Direction (reverseSurface -d 0, U) of a NURBS plane with one raised CV.",
    "p = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=2, v=2, n='pl')[0]\ncmds.move(0, 2, 0, p + '.cv[0][1]', r=True)\n"
    "cmds.reverseSurface(p, d=0, ch=True, rpo=True)\nout_cv = cmds.pointPosition(p + '.cv[0][1]')\n")
add("668_ns_reverse_swap", "reverseSurface -d 3 (swap U and V) of a NURBS plane with 3 x 1 spans.",
    "p = cmds.nurbsPlane(ax=(0, 1, 0), w=6, lr=0.5, u=3, v=1, n='pl')[0]\ncmds.reverseSurface(p, d=3, rpo=True)\n"
    "out_spans = cmds.getAttr(p + '.spansUV')[0]\n")
add("669_ns_insert_isoparm", "Surfaces > Insert Isoparms (insertKnotSurface -d 0 -p 0.5) on a NURBS plane: one more U span.",
    "p = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=2, v=2, n='pl')[0]\ncmds.move(0, 2, 0, p + '.cv[2][2]', r=True)\n"
    "cmds.insertKnotSurface(p + '.u[0.25]', ch=True, nk=1, add=True, ib=False, rpo=True)\nout_spans = cmds.getAttr(p + '.spansUV')[0]\n")
add("670_ns_point_on_surface", "pointOnSurface -u 0.3 -v 0.6 on a NURBS sphere: position, normalized normal, tangents.",
    "s = cmds.sphere(r=2, n='ball')[0]\nout_p = cmds.pointOnSurface(s, u=0.3, v=0.6, p=True)\nout_nn = cmds.pointOnSurface(s, u=0.3, v=0.6, nn=True)\n"
    "out_ntu = cmds.pointOnSurface(s, u=0.3, v=0.6, ntu=True)\nout_ntv = cmds.pointOnSurface(s, u=0.3, v=0.6, ntv=True)\n", tol='{"out": 1e-3}')
add("671_ns_point_on_surface_param", "pointOnSurface -top 1 (turnOnPercentage) at 0.5 0.5 on a bent NURBS plane.",
    "p = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=2, v=2, n='pl')[0]\ncmds.move(0, 2, 0, p + '.cv[2][2]', r=True)\n"
    "out_p = cmds.pointOnSurface(p, top=True, u=0.5, v=0.5, p=True)\nout_n = cmds.pointOnSurface(p, top=True, u=0.5, v=0.5, nn=True)\n", tol='{"out": 1e-3}')
N2P = "s = cmds.sphere(r=2, n='ball')[0]\n"
add("672_nt_n2p_general", "nurbsToPoly -f 2 (general) -pt 1 (quads) -un 3 -vn 3 -ut 1 -vt 1 (per span # of isoparms) of a NURBS sphere.",
    N2P + "out_poly = cmds.nurbsToPoly(s, f=2, pt=1, un=3, vn=3, ut=1, vt=1)\nout_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)\n", issues="[114]")
add("673_nt_n2p_count_tris", "nurbsToPoly -f 0 (count) -pt 0 (triangles) -pc 200 of a NURBS sphere.",
    N2P + "out_poly = cmds.nurbsToPoly(s, f=0, pt=0, pc=200)\nout_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)\n", issues="[114]")
add("674_nt_n2p_standard_chord", "nurbsToPoly -f 1 (standard fit) -ch 1 -cht 0.1 -ucr 0 -chr 0.9 of a NURBS sphere.",
    N2P + "out_poly = cmds.nurbsToPoly(s, f=1, pt=1, cht=0.1, chr=0.9, ft=0.01, mel=0.001, d=0.1, ucr=False)\nout_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)\n", issues="[114]")
add("675_nt_n2p_general_uniform", "nurbsToPoly -f 2 -ut 3 -vt 3 (general, # of isoparms in 3D) -un 6 -vn 6 of a NURBS plane.",
    "p = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=2, v=2, n='pl')[0]\nout_poly = cmds.nurbsToPoly(p, f=2, pt=1, un=6, vn=6, ut=3, vt=3)\n"
    "out_counts = cmds.polyEvaluate(out_poly[0], v=True, f=True)\n", issues="[114]")
for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
