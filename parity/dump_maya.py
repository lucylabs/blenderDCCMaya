"""Dump the current Maya scene to the parity JSON schema (runs in mayapy; public maya.cmds / maya.api.OpenMaya only).

Schema (shared with dump_blender.py; Maya axes, centimetres, degrees):
  transforms: {name: {path, parent, type, shape, shape_type, translate, rotate, scale, rotateOrder, visibility,
                      world_matrix (16, row-major, translation in the last row), rotate_pivot_ws,
                      [joint: world_position, jointOrient, radius], [shape_attrs]}}
  meshes:     {shape: {transform, vertices, edges, faces, points (world), face_vertices, edge_vertices, uv_set, uv_count, uvs,
                       face_uvs (per face corner [u, v] or null)}}
  history:    {shape or transform: [[node name, node type], ...] newest first}
  anim:       {"node.attribute": {times, values, samples: {frame: value}}}
  selection:  ls -sl;  selection_objects: transforms of the selection
  scene:      {time, linear, angle, up}
Opt-in per scenario (PARITY["dump"], list of names):
  "normals":     meshes[shape]["face_normals"]: per face corner normal (world, unit), like face_uvs
  "creases":     meshes[shape]["creases"]: {"v0-v1" (sorted vertex ids): edge crease (Maya / OpenSubdiv sharpness)}
  "skin":        meshes[shape]["skin"]: {influences: [joint, ...], weights: [{joint: w (> 1e-6)} per vertex]}
  "blendshape":  meshes[shape]["blendshape"]: {target alias: weight} over every blendShape node in the history
  "nurbs":       data["nurbs"]: {shape: {transform, type (nurbsCurve / nurbsSurface), degree [u(, v)], spans, form
                 ("open" / "closed" / "periodic"), cv_counts (unique CVs: a periodic form's repeated CVs left out),
                 cvs (world, u-major for surfaces)}}
  constraints (always): constraint nodes are not listed as transforms; data["constraints"]: [{name, type, owner}]
"""

import maya.cmds as cmds
import maya.api.OpenMaya as om

import common


def _short(path):
    return path.rsplit("|", 1)[-1] if path else path


def _is_startup(path):
    top = path.strip("|").split("|")[0]
    return top in common.STARTUP_CAMERAS


def _vec(v):
    return [float(x) for x in v]


def _transform(path):
    name = _short(path)
    par = cmds.listRelatives(path, parent=True, fullPath=True)
    shapes = cmds.listRelatives(path, shapes=True, noIntermediate=True, fullPath=True) or []
    shape = shapes[0] if shapes else None
    d = {
        "path": path,
        "parent": _short(par[0]) if par else None,
        "type": cmds.nodeType(path),
        "shape": _short(shape) if shape else None,
        "shape_type": cmds.nodeType(shape) if shape else None,
        "translate": _vec(cmds.getAttr(path + ".translate")[0]),
        "rotate": _vec(cmds.getAttr(path + ".rotate")[0]),
        "scale": _vec(cmds.getAttr(path + ".scale")[0]),
        "rotateOrder": common.ROTATE_ORDERS[cmds.getAttr(path + ".rotateOrder")],
        "visibility": bool(cmds.getAttr(path + ".visibility")),
        "world_matrix": _vec(cmds.getAttr(path + ".worldMatrix[0]")),
        "rotate_pivot_ws": _vec(cmds.xform(path, q=True, ws=True, rotatePivot=True)),
    }
    if d["type"] == "joint":
        d["joint"] = {
            "world_position": _vec(cmds.xform(path, q=True, ws=True, translation=True)),
            "jointOrient": _vec(cmds.getAttr(path + ".jointOrient")[0]),
            "radius": float(cmds.getAttr(path + ".radius")),
        }
    attrs = common.SHAPE_ATTRS.get(d["shape_type"])
    if attrs:
        sa = {}
        for a in attrs:
            try:
                v = cmds.getAttr(shape + "." + a)
                sa[a] = common.jsonable(v[0] if isinstance(v, list) and len(v) == 1 and isinstance(v[0], tuple) else v)
            except Exception as ex:
                sa[a] = "error: %s" % ex
        d["shape_attrs"] = sa
    return name, d


def _mesh(shape_path, extras=()):
    sel = om.MSelectionList()
    sel.add(shape_path)
    fn = om.MFnMesh(sel.getDagPath(0))
    pts = fn.getPoints(om.MSpace.kWorld)
    d = {
        "transform": _short(cmds.listRelatives(shape_path, parent=True, fullPath=True)[0]),
        "vertices": fn.numVertices,
        "edges": fn.numEdges,
        "faces": fn.numPolygons,
        "points": [[p.x, p.y, p.z] for p in pts],
        "face_vertices": [list(fn.getPolygonVertices(i)) for i in range(fn.numPolygons)],
        "edge_vertices": [list(fn.getEdgeVertices(i)) for i in range(fn.numEdges)],
    }
    sets = fn.getUVSetNames()
    uvset = fn.currentUVSetName() if sets else None
    d["uv_sets"] = list(sets)
    d["uv_set"] = uvset
    if uvset:
        us, vs = fn.getUVs(uvset)
        d["uv_count"] = fn.numUVs(uvset)
        d["uvs"] = [[float(u), float(v)] for u, v in zip(us, vs)]
        counts, ids = fn.getAssignedUVs(uvset)
        face_uvs, k = [], 0
        for i in range(fn.numPolygons):
            n = counts[i]
            if n == 0:
                face_uvs.append(None)
            else:
                face_uvs.append([[float(us[j]), float(vs[j])] for j in ids[k:k + n]])
            k += n
        d["face_uvs"] = face_uvs
    else:
        d["uv_count"], d["uvs"], d["face_uvs"] = 0, [], [None] * fn.numPolygons
    if "normals" in extras:
        d["face_normals"] = [[[float(n.x), float(n.y), float(n.z)] for n in
                              (om.MVector(v).normal() for v in fn.getFaceVertexNormals(i, om.MSpace.kWorld))]
                             for i in range(fn.numPolygons)]
    if "creases" in extras:
        cr = {}
        try:
            ids, vals = fn.getCreaseEdges()
        except Exception:
            ids, vals = [], []
        for e, v in zip(ids, vals):
            a, b = sorted(fn.getEdgeVertices(e))
            if v > 0:
                cr["%d-%d" % (a, b)] = float(v)
        d["creases"] = cr
    hist = cmds.listHistory(shape_path) or []
    if "skin" in extras:
        scs = cmds.ls(hist, type="skinCluster") or []
        if scs:
            sc = scs[0]
            infl = cmds.skinCluster(sc, q=True, influence=True) or []
            weights = []
            for i in range(fn.numVertices):
                ws = cmds.skinPercent(sc, "%s.vtx[%d]" % (shape_path, i), q=True, value=True) or []
                weights.append({_short(j): float(w) for j, w in zip(infl, ws) if abs(w) > 1e-6})
            d["skin"] = {"influences": [_short(j) for j in infl], "weights": weights}
        else:
            d["skin"] = None
    if "blendshape" in extras:
        bw = {}
        for bs in cmds.ls(hist, type="blendShape") or []:
            al = cmds.aliasAttr(bs, q=True) or []
            for alias in al[0::2]:
                bw[alias] = float(cmds.getAttr(bs + "." + alias))
        d["blendshape"] = bw
    return d


_FORMS = {1: "open", 2: "closed", 3: "periodic"}


def _nurbs(shape_path):
    """Degree, spans, form and unique CV world positions of a NURBS curve or surface (opt-in "nurbs")."""
    sel = om.MSelectionList()
    sel.add(shape_path)
    dag = sel.getDagPath(0)
    t = cmds.nodeType(shape_path)
    d = {"transform": _short(cmds.listRelatives(shape_path, parent=True, fullPath=True)[0]), "type": t}
    if t == "nurbsCurve":
        fn = om.MFnNurbsCurve(dag)
        deg, form = fn.degree, _FORMS.get(fn.form, str(fn.form))
        pts = fn.cvPositions(om.MSpace.kWorld)
        n = fn.numCVs - (deg if form == "periodic" else 0)
        d.update(degree=[deg], spans=[fn.numSpans], form=[form], cv_counts=[n],
                 cvs=[[p.x, p.y, p.z] for p in list(pts)[:n]])
    else:
        fn = om.MFnNurbsSurface(dag)
        du, dv = fn.degreeInU, fn.degreeInV
        fu, fv = _FORMS.get(fn.formInU, str(fn.formInU)), _FORMS.get(fn.formInV, str(fn.formInV))
        nu, nv = fn.numCVsInU, fn.numCVsInV
        pts = fn.cvPositions(om.MSpace.kWorld)
        ku = nu - (du if fu == "periodic" else 0)
        kv = nv - (dv if fv == "periodic" else 0)
        d.update(degree=[du, dv], spans=[fn.numSpansInU, fn.numSpansInV], form=[fu, fv], cv_counts=[ku, kv],
                 cvs=[[pts[u * nv + v].x, pts[u * nv + v].y, pts[u * nv + v].z] for u in range(ku) for v in range(kv)])
    return d


def _history(path):
    hist = cmds.listHistory(path) or []
    dag = set(cmds.ls(dag=True, long=False) or [])
    out = []
    for h in hist:
        if h in dag or _short(h) in dag:
            continue
        if cmds.nodeType(h) in ("groupId", "groupParts", "shadingEngine"):
            continue          # shading-group bookkeeping, not modelling history
        out.append([h, cmds.nodeType(h)])
    return out


def _anim(path):
    out = {}
    con = cmds.listConnections(path, source=True, destination=False, type="animCurve", connections=True,
                               plugs=True) or []
    for dst, src in zip(con[0::2], con[1::2]):
        curve = src.split(".")[0]
        if not cmds.nodeType(curve).startswith("animCurveT"):
            continue          # driven keys (animCurveU*): not time curves
        attr = dst.split(".", 1)[1]
        long_attr = cmds.attributeQuery(attr, node=path, longName=True)
        times = cmds.keyframe(curve, q=True, timeChange=True) or []
        values = cmds.keyframe(curve, q=True, valueChange=True) or []
        samples = {}
        if times:
            lo, hi = int(min(times)), int(max(times))
            step = max(1, (hi - lo) // 50)
            for f in range(lo, hi + 1, step):
                samples[str(f)] = float(cmds.getAttr(path + "." + long_attr, time=f))
        out[_short(path) + "." + long_attr] = {
            "times": _vec(times), "values": _vec(values), "samples": samples,
            "tangents_in": cmds.keyTangent(curve, q=True, inTangentType=True) or [],
            "tangents_out": cmds.keyTangent(curve, q=True, outTangentType=True) or []}
    return out


def _constraints():
    out = []
    for c in cmds.ls(type="constraint", long=True) or []:
        par = cmds.listRelatives(c, parent=True) or [None]
        out.append({"name": _short(c), "type": cmds.nodeType(c), "owner": par[0]})
    return out


def _material_color(mat):
    for a in ("baseColor", "color", "outColor"):
        if cmds.attributeQuery(a, node=mat, exists=True):
            try:
                return _vec(cmds.getAttr(mat + "." + a)[0])
            except Exception:
                pass
    return None


def _materials(meshes):
    """Opt-in "materials" (scenarios 300+): {shape: {faces: [material per face id], colors: {material: rgb}}}; the
    material is the surface shader of the face's shading group (MFnMesh.getConnectedShaders)."""
    out = {}
    for shape in meshes:
        paths = cmds.ls(shape, long=True) or []
        if not paths:
            continue
        sel = om.MSelectionList()
        sel.add(paths[0])
        dag = sel.getDagPath(0)
        fn = om.MFnMesh(dag)
        sgs, idx = fn.getConnectedShaders(dag.instanceNumber())
        names = []
        for sg in sgs:
            sgn = om.MFnDependencyNode(sg).name()
            mats = cmds.listConnections(sgn + ".surfaceShader") or [None]
            names.append(mats[0])
        faces = [names[i] if 0 <= i < len(names) else None for i in idx]
        out[shape] = {"faces": faces, "colors": {m: _material_color(m) for m in set(faces) if m}}
    return out


_DEFAULT_SETS = {"defaultLightSet", "defaultObjectSet", "initialShadingGroup", "initialParticleSE",
                 "initialVolumeShadingGroup", "initialMaterialInfo"}


def _layers_sets():
    """Opt-in "layers": display layers (not defaultLayer) and object sets (not shading groups / default sets)."""
    layers = {}
    for lay in cmds.ls(type="displayLayer") or []:
        if lay == "defaultLayer" or cmds.referenceQuery(lay, isNodeReferenced=True):
            continue
        # transforms / joints only: a layer made from the selection also lists their shapes (the kit has no shape
        # nodes; the scenario's own -q query still shows Maya's full list)
        mem = [n for n in cmds.editDisplayLayerMembers(lay, q=True, fullNames=False) or []
               if not cmds.objectType(n, isAType="shape")]
        layers[lay] = {"members": sorted(mem), "visibility": bool(cmds.getAttr(lay + ".visibility")),
                       "displayType": int(cmds.getAttr(lay + ".displayType")),
                       "hideOnPlayback": bool(cmds.getAttr(lay + ".hideOnPlayback"))}
    sets = {}
    for st in cmds.ls(sets=True) or []:
        if st in _DEFAULT_SETS or cmds.nodeType(st) != "objectSet":
            continue
        sets[st] = {"members": sorted(cmds.sets(st, q=True) or [])}
    return {"display_layers": layers, "sets": sets}


def dump(extras=()):
    data = {"transforms": {}, "meshes": {}, "history": {}, "anim": {}}
    for path in cmds.ls(type="transform", long=True) or []:
        if _is_startup(path):
            continue
        if cmds.objectType(path, isAType="constraint"):
            continue          # listed in data["constraints"]
        name, d = _transform(path)
        if name in data["transforms"]:
            name = path
        data["transforms"][name] = d
        data["anim"].update(_anim(path))
        if d["shape"] and d["shape_type"] == "mesh":
            shape = cmds.listRelatives(path, shapes=True, noIntermediate=True, fullPath=True)[0]
            data["meshes"][d["shape"]] = _mesh(shape, extras)
            data["history"][d["shape"]] = _history(shape)
        if "nurbs" in extras and d["shape_type"] in ("nurbsCurve", "nurbsSurface"):
            data.setdefault("nurbs", {})
            for shape in cmds.listRelatives(path, shapes=True, noIntermediate=True, fullPath=True) or []:
                if cmds.nodeType(shape) in ("nurbsCurve", "nurbsSurface"):
                    data["nurbs"][_short(shape)] = _nurbs(shape)
    data["constraints"] = _constraints()
    if "materials" in extras:
        data["materials"] = _materials(data["meshes"])
    if "layers" in extras:
        data.update(_layers_sets())
    sel = cmds.ls(selection=True) or []
    data["selection"] = sel
    objs = []
    for s in cmds.ls(selection=True, objectsOnly=True, long=True) or []:
        if cmds.objectType(s, isAType="shape"):
            s = cmds.listRelatives(s, parent=True, fullPath=True)[0]
        if _short(s) not in objs:
            objs.append(_short(s))
    data["selection_objects"] = objs
    import mash_dump                # opt-in MASH per-point output ("mash" / "mash@frames")
    if mash_dump.wanted(extras):
        data["mash"] = mash_dump.dump_maya(extras)
    data["scene"] = {"time": float(cmds.currentTime(q=True)), "linear": cmds.currentUnit(q=True, linear=True),
                     "angle": cmds.currentUnit(q=True, angle=True), "up": cmds.upAxis(q=True, axis=True)}
    if "xgen" in extras:            # opt-in Interactive Groom descriptions (xgen_dump.py); last: it imports and
        import xgen_dump            # deletes an Alembic of the splines
        data["xgen"] = xgen_dump.maya(cmds, _history)
    return data
