# SPDX-License-Identifier: GPL-3.0-or-later
"""Write the kit scene as Maya ASCII (.ma) that Maya opens.

The DAG and the geometry are Maya's node form (``createNode transform / joint / mesh / camera / <light> / locator /
nurbsCurve``, ``setAttr`` with Maya's data types: meshes as baked ``.vt`` / ``.ed`` / ``.fc`` polyFaces / ``.uvst``,
curves as ``nurbsCurve`` data), animation as ``animCurveTL / TA / TU`` nodes wired with ``connectAttr``, materials as
shader + ``shadingEngine`` nodes. What Maya rebuilds best with its own commands is written as MEL after the nodes (a
.ma is a MEL file): shading group membership (``sets -e -forceElement``), object sets, display layers, skinCluster
and weights (``skinCluster`` / ``skinPercent``), blendShape targets, playback range and current time.

Values come from the kit's ``maya.cmds`` look-alike (Maya axes and the scene's units, like its Channel Box), so the
file is in Maya's axes whatever the kit's Up Axis. Construction history is baked (the evaluated mesh).
"""

import math
import os

import bpy

from . import ma_build

LINEAR = {"mm": "millimeter", "cm": "centimeter", "m": "meter", "km": "kilometer", "in": "inch", "ft": "foot",
          "yd": "yard", "mi": "mile"}
ANGLE = {"deg": "degree", "rad": "radian"}
TANGENT_CODES = {v: k for k, v in ma_build.TANGENTS.items()}
CURVE_TYPE = {"translate": "animCurveTL", "rotate": "animCurveTA"}
CHANNELS = [a + x for a in ("translate", "rotate", "scale") for x in "XYZ"] + ["visibility"]
LIGHT_TYPES = {"pointLight", "spotLight", "directionalLight", "ambientLight", "areaLight"}
LIGHT_WRITE = {"pointLight": ("in", "cl", "de"), "spotLight": ("in", "cl", "de", "ca", "pa", "dro"),
               "directionalLight": ("in", "cl"), "ambientLight": ("in", "cl", "as"), "areaLight": ("in", "cl", "de")}
STARTUP_CAMERAS = {"persp", "top", "front", "side"}


def _q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def _n(v):
    """A number as Maya writes it (shortest round trip; integers without a dot)."""
    if isinstance(v, bool):
        return "yes" if v else "no"
    f = float(v)
    if f == int(f) and abs(f) < 1e15:
        return str(int(f))
    return repr(f)


def _nums(vals, per_line=12):
    vals = [_n(v) for v in vals]
    lines = [" ".join(vals[i:i + per_line]) for i in range(0, len(vals), per_line)]
    return "\n\t\t ".join(lines)


class Writer:
    def __init__(self, cmds, selection=False):
        self.c = cmds
        self.out = []
        self.tail = []           # MEL run after the nodes
        self.connects = []
        self.selection = selection
        self.names = []
        self.key_values = {}
        self.set_parts = {}
        self.assign = {}
        self.count = {"groupId": 0}
        self.skipped = []
        self.referenced = set()

    def emit(self, line):
        self.out.append(line)

    # --- scene enumeration ----------------------------------------------------------------------------------------
    def transforms(self):
        c = self.c
        names = [n for n in (c.ls(type="transform") or []) if n not in STARTUP_CAMERAS]
        # constraint nodes are transforms in Maya's ls too: written by ma_constraints under their owners
        names = [n for n in names if not str(c.nodeType(n)).endswith("Constraint")]
        if self.selection:
            keep = set()
            for s in c.ls(selection=True, type="transform") or []:
                keep.add(s)
                keep.update(c.listRelatives(s, allDescendents=True, type="transform") or [])
            names = [n for n in names if n in keep]
        parent = {}
        for n in names:
            p = c.listRelatives(n, parent=True) or []
            parent[n] = p[0] if p and p[0] in names else None
        ordered, done = [], set()

        def visit(n):
            if n in done:
                return
            if parent[n] is not None:
                visit(parent[n])
            done.add(n)
            ordered.append(n)
        for n in names:
            visit(n)
        return ordered, parent

    # --- header ---------------------------------------------------------------------------------------------------
    def header(self, path):
        c = self.c
        name = os.path.basename(path)
        self.emit("//Maya ASCII 2027 scene")
        self.emit(f"//Name: {name}")
        self.emit("//Codeset: UTF-8")
        self.emit('requires maya "2027";')
        lin = c.currentUnit(q=True, linear=True)
        ang = c.currentUnit(q=True, angle=True)
        tim = c.currentUnit(q=True, time=True)
        self.emit(f"currentUnit -l {LINEAR.get(lin, lin)} -a {ANGLE.get(ang, ang)} -t {tim};")
        self.emit('fileInfo "application" "maya";')
        self.emit('fileInfo "exportedBy" "DCC Workflows for Blender";')

    # --- nodes ----------------------------------------------------------------------------------------------------
    def write_transform(self, name, parent):
        c = self.c
        typ = c.nodeType(name)
        is_joint = typ == "joint"
        line = f"createNode {'joint' if is_joint else 'transform'} -n {_q(name)}"
        if parent:
            line += f" -p {_q(parent)}"
        self.emit(line + ";")
        get = self._get3
        t, r, s = get(name, "translate"), get(name, "rotate"), get(name, "scale", (1, 1, 1))
        ro = self._get1(name, "rotateOrder", 0)
        if ro:
            self.emit(f'\tsetAttr ".ro" {int(ro)};')
        if t and any(abs(v) > 1e-12 for v in t):
            self.emit(f'\tsetAttr ".t" -type "double3" {_nums(t)} ;')
        if r and any(abs(v) > 1e-12 for v in r):
            self.emit(f'\tsetAttr ".r" -type "double3" {_nums(r)} ;')
        if s and any(abs(v - 1) > 1e-12 for v in s):
            self.emit(f'\tsetAttr ".s" -type "double3" {_nums(s)} ;')
        if is_joint:
            jo = get(name, "jointOrient")
            if jo and any(abs(v) > 1e-12 for v in jo):
                self.emit(f'\tsetAttr ".jo" -type "double3" {_nums(jo)} ;')
            rad = self._get1(name, "radius", None)
            if rad is not None:
                self.emit(f'\tsetAttr ".radi" {_n(rad)};')
        vis = self._get1(name, "visibility", True)
        if vis is not None and not vis:
            self.emit('\tsetAttr ".v" no;')
        if not is_joint:
            try:
                rp = c.xform(name, q=True, objectSpace=True, rotatePivot=True)
                sp = c.xform(name, q=True, objectSpace=True, scalePivot=True)
                if rp and any(abs(v) > 1e-9 for v in rp):
                    self.emit(f'\tsetAttr ".rp" -type "double3" {_nums(rp)} ;')
                if sp and any(abs(v) > 1e-9 for v in sp):
                    self.emit(f'\tsetAttr ".sp" -type "double3" {_nums(sp)} ;')
            except Exception:
                pass
        self.custom_attrs(name)
        if not is_joint:
            self.write_shape(name)

    def _get3(self, name, attr, default=None):
        try:
            v = self.c.getAttr(f"{name}.{attr}")
        except Exception:
            return default
        if isinstance(v, (list, tuple)) and v and isinstance(v[0], (list, tuple)):
            v = v[0]
        return [float(x) for x in v] if isinstance(v, (list, tuple)) else default

    def _get1(self, name, attr, default=None):
        try:
            v = self.c.getAttr(f"{name}.{attr}")
        except Exception:
            return default
        if isinstance(v, (list, tuple)):
            return default
        return v

    def custom_attrs(self, name):
        c = self.c
        try:
            attrs = c.listAttr(name, userDefined=True) or []
        except Exception:
            return
        for a in attrs:
            try:
                typ = c.getAttr(f"{name}.{a}", type=True)
            except Exception:
                typ = None
            try:
                v = c.getAttr(f"{name}.{a}")
            except Exception:
                continue
            try:
                keyable = bool(c.getAttr(f"{name}.{a}", keyable=True))
            except Exception:
                keyable = True
            k = " -k true" if keyable else ""
            if typ == "string" or isinstance(v, str):
                self.emit(f'\taddAttr -ci true -sn {_q(a)} -ln {_q(a)} -dt "string";')
                self.emit(f'\tsetAttr ".{a}" -type "string" {_q(v or "")};')
            elif typ in ("bool",) or isinstance(v, bool):
                self.emit(f'\taddAttr -ci true{k} -sn {_q(a)} -ln {_q(a)} -at "bool";')
                self.emit(f'\tsetAttr ".{a}" {"yes" if v else "no"};')
            elif typ in ("long", "short", "byte", "enum") or isinstance(v, int):
                at = typ if typ in ("long", "short", "byte") else "long"
                if typ == "enum":
                    try:
                        en = c.attributeQuery(a, node=name, listEnum=True)[0]
                        self.emit(f'\taddAttr -ci true{k} -sn {_q(a)} -ln {_q(a)} -at "enum" -en {_q(en)};')
                    except Exception:
                        self.emit(f'\taddAttr -ci true{k} -sn {_q(a)} -ln {_q(a)} -at "long";')
                else:
                    self.emit(f'\taddAttr -ci true{k} -sn {_q(a)} -ln {_q(a)} -at "{at}";')
                self.emit(f'\tsetAttr{" -k on" if keyable else ""} ".{a}" {int(v)};')
            elif isinstance(v, float):
                self.emit(f'\taddAttr -ci true{k} -sn {_q(a)} -ln {_q(a)} -at "double";')
                self.emit(f'\tsetAttr{" -k on" if keyable else ""} ".{a}" {_n(v)};')

    def write_shape(self, name):
        c = self.c
        shapes = c.listRelatives(name, shapes=True) or []
        if not shapes:
            return
        shape = shapes[0]
        typ = c.nodeType(shape)
        ob = bpy.data.objects.get(name)
        if typ == "mesh" and ob is not None and ob.type == 'MESH':
            self.write_mesh(name, shape, ob)
        elif typ == "camera":
            self.emit(f"createNode camera -n {_q(shape)} -p {_q(name)};")
            for short, long in ma_build.CAMERA_ATTRS.items():
                v = self._get1(shape, long)
                if v is None:
                    continue
                if short == "o":
                    self.emit(f'\tsetAttr ".o" {"yes" if v else "no"};')
                elif short == "ff":
                    self.emit(f'\tsetAttr ".ff" {int(v)};')
                else:
                    self.emit(f'\tsetAttr ".{short}" {_n(v)};')
        elif typ in LIGHT_TYPES:
            self.emit(f"createNode {typ} -n {_q(shape)} -p {_q(name)};")
            for short in LIGHT_WRITE[typ]:
                long = ma_build.LIGHT_ATTRS[short]
                if short == "cl":
                    v = self._get3(shape, long)
                    if v:
                        self.emit(f'\tsetAttr ".cl" -type "float3" {_nums(v)} ;')
                    continue
                v = self._get1(shape, long)
                if v is not None:
                    self.emit(f'\tsetAttr ".{short}" {_n(v)};')
            self.connects.append(f'connectAttr "{shape}.ltd" ":lightList1.l" -na;')
            self.connects.append(f'connectAttr "{name}.iog" ":defaultLightSet.dsm" -na;')
        elif typ == "locator":
            self.emit(f"createNode locator -n {_q(shape)} -p {_q(name)};")
            lp = self._get3(shape, "localPosition")
            if lp and any(abs(v) > 1e-12 for v in lp):
                self.emit(f'\tsetAttr ".lp" -type "double3" {_nums(lp)} ;')
            ls = self._get3(shape, "localScale")
            if ls and any(abs(v - 1) > 1e-12 for v in ls):
                self.emit(f'\tsetAttr ".los" -type "double3" {_nums(ls)} ;')
        elif typ == "nurbsCurve" and ob is not None and ob.type == 'CURVE':
            self.write_curve(name, shape, ob)
        elif typ == "nurbsSurface" and ob is not None and ob.type == 'SURFACE':
            from . import ma_surfaces
            ma_surfaces.write(self, name, shape, ob)
        elif _arnold().write_shape(self, name, shape, typ):
            pass
        else:
            self.skipped.append(f"{typ} {shape}: not written")

    # --- mesh -----------------------------------------------------------------------------------------------------
    def _local_maya(self, ob):
        """Blender local point -> Maya object-space point (Maya units / axes)."""
        from ..command_line import cmds_shim as shim
        k = shim.linear_factor()
        conv = shim.maya_world(ob).inverted() @ ob.matrix_world

        def f(co):
            v = shim.to_maya(conv @ co)
            return [v[0] / k, v[1] / k, v[2] / k]
        return f

    def write_mesh(self, name, shape, ob):
        dfm = self.deformers.get(name)
        hist = None
        try:
            from ..operators import history as hist
        except Exception:
            hist = None
        hidden = [md for md in ob.modifiers if md.show_viewport and (
            md.type == 'ARMATURE' or (hist is not None and hasattr(hist, "is_preview") and hist.is_preview(md)))]
        keys = ob.data.shape_keys
        key_vals = []
        if keys is not None:
            self.key_values = {kb.name: kb.value for kb in keys.key_blocks}
            for kb in keys.key_blocks:
                key_vals.append((kb, kb.value))
                if kb != keys.reference_key:
                    kb.value = 0.0
        for md in hidden:
            md.show_viewport = False
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        try:
            if dfm is None:
                self._mesh_data(name, shape, ob, me)
                self.shape_shading(name, shape, len(me.polygons))
            else:
                # the deformed shape (its geometry comes from the deformer) then the intermediate Orig shape
                self.emit(f"createNode mesh -n {_q(shape)} -p {_q(name)};")
                for si, layer in enumerate(me.uv_layers):
                    self.emit(f'\tsetAttr ".uvst[{si}].uvsn" -type "string" {_q(layer.name)};')
                self.shape_shading(name, shape, len(me.polygons))
                self._mesh_data(name, shape + "Orig", ob, me, intermediate=True)
                dfm.write(self, name, shape, ob, me)
        finally:
            ev.to_mesh_clear()
            for md in hidden:
                md.show_viewport = True
            for kb, v in key_vals:
                kb.value = v
            bpy.context.view_layer.update()

    def _mesh_data(self, name, shape, ob, me, intermediate=False):
        conv = self._local_maya(ob)
        pts = [conv(v.co) for v in me.vertices]
        self.emit(f"createNode mesh -n {_q(shape)} -p {_q(name)};")
        if intermediate:
            self.emit('\tsetAttr -k off ".v";')
            self.emit('\tsetAttr ".io" yes;')
        # UV sets: Maya shares a UV between the corners of one vertex with the same coordinates
        uv_ids = []
        for si, layer in enumerate(me.uv_layers):
            self.emit(f'\tsetAttr ".uvst[{si}].uvsn" -type "string" {_q(layer.name)};')
            data = layer.uv
            index, coords, per_loop = {}, [], [0] * len(me.loops)
            for loop in me.loops:
                u, v = data[loop.index].vector
                key = (loop.vertex_index, round(u, 6), round(v, 6))
                j = index.get(key)
                if j is None:
                    j = len(coords)
                    index[key] = j
                    coords.append((u, v))
                per_loop[loop.index] = j
            uv_ids.append(per_loop)
            if coords:
                flat = [x for uv in coords for x in uv]
                self.emit(f'\tsetAttr -s {len(coords)} ".uvst[{si}].uvsp[0:{len(coords) - 1}]" -type "float2" '
                          f'{_nums(flat)};')
        if me.uv_layers:
            act = me.uv_layers.active or me.uv_layers[0]
            self.emit(f'\tsetAttr ".cuvs" -type "string" {_q(act.name)};')
        if pts:
            self.emit(f'\tsetAttr -s {len(pts)} ".vt[0:{len(pts) - 1}]" {_nums([x for p in pts for x in p])};')
        sharp = me.attributes.get("sharp_edge")
        sharp_vals = [False] * len(me.edges)
        if sharp is not None and sharp.domain == 'EDGE':
            sharp.data.foreach_get("value", sharp_vals)
        flat_edges = set()
        for p in me.polygons:
            if not p.use_smooth:
                flat_edges.update(me.loops[li].edge_index for li in p.loop_indices)
        eds = []
        for e in me.edges:
            smooth = 0 if (sharp_vals[e.index] or e.index in flat_edges) else 1
            eds += [e.vertices[0], e.vertices[1], smooth]
        if eds:
            self.emit(f'\tsetAttr -s {len(me.edges)} ".ed[0:{len(me.edges) - 1}]" {_nums(eds, 15)};')
        if me.polygons:
            lines = []
            for p in me.polygons:
                es = []
                for li in p.loop_indices:
                    loop = me.loops[li]
                    e = me.edges[loop.edge_index]
                    es.append(loop.edge_index if e.vertices[0] == loop.vertex_index else ~loop.edge_index)
                lines.append(f"f {len(es)} " + " ".join(str(x) for x in es))
                for si, per_loop in enumerate(uv_ids):
                    ids = [per_loop[li] for li in p.loop_indices]
                    lines.append(f"mu {si} {len(ids)} " + " ".join(str(x) for x in ids))
            n = len(me.polygons)
            self.emit(f'\tsetAttr -s {n} -ch {len(me.loops)} ".fc[0:{n - 1}]" -type "polyFaces" \n\t\t'
                      + "\n\t\t".join(lines) + ";")
        self.emit('\tsetAttr ".vir" yes;')
        self.emit('\tsetAttr ".vif" yes;')

    # --- curves ---------------------------------------------------------------------------------------------------
    def write_curve(self, name, shape, ob):
        cu = ob.data
        if not cu.splines:
            return
        sp = cu.splines[0]
        conv = self._local_maya(ob)
        from mathutils import Vector
        if sp.type == 'BEZIER':
            pts = []
            for i, bp in enumerate(sp.bezier_points):
                if i:
                    pts.append(conv(sp.bezier_points[i - 1].handle_right))
                    pts.append(conv(bp.handle_left))
                pts.append(conv(bp.co))
            degree = 3
            periodic = False
        else:
            pts = [conv(Vector(p.co[:3])) for p in sp.points]
            degree = max(1, sp.order_u - 1)
            periodic = bool(sp.use_cyclic_u)
        if periodic:
            ncv = len(pts) + degree
            pts = pts + pts[:degree]
            spans = ncv - degree
            knots = list(range(-(degree - 1), spans + degree))
            form = 2
        else:
            ncv = len(pts)
            spans = ncv - degree
            knots = [0] * (degree - 1) + list(range(0, spans + 1)) + [spans] * (degree - 1)
            form = 0
        self.emit(f"createNode nurbsCurve -n {_q(shape)} -p {_q(name)};")
        body = [f"{degree} {spans} {form} no 3", f"{len(knots)} " + " ".join(_n(k) for k in knots), str(ncv)]
        body += [" ".join(_n(x) for x in p) for p in pts]
        self.emit('\tsetAttr ".cc" -type "nurbsCurve" \n\t\t' + "\n\t\t".join(body) + "\n\t\t;")

    # --- animation ------------------------------------------------------------------------------------------------
    def animation(self, names):
        c = self.c
        for name in names:
            attrs = list(CHANNELS)
            if c.nodeType(name) == "joint":
                pass
            try:
                attrs += [a for a in (c.listAttr(name, userDefined=True, keyable=True) or []) if a not in attrs]
            except Exception:
                pass
            joint_times = None
            for a in attrs:
                plug = f"{name}.{a}"
                vals = None
                try:
                    times = c.keyframe(plug, q=True, timeChange=True)
                except Exception:
                    # a joint: the kit answers per joint only; its channels are sampled at the key times
                    if joint_times is None:
                        try:
                            joint_times = sorted(set(c.keyframe(name, q=True, timeChange=True) or []))
                        except Exception:
                            joint_times = []
                    times = joint_times
                    if times:
                        vals = self._sample(plug, times)
                        if not vals or max(vals) - min(vals) < 1e-5:
                            continue
                if not times:
                    continue
                if vals is None:
                    vals = c.keyframe(plug, q=True, valueChange=True) or []
                try:
                    itt = c.keyTangent(plug, q=True, inTangentType=True) or []
                    ott = c.keyTangent(plug, q=True, outTangentType=True) or []
                except Exception:
                    itt, ott = [], []
                base = next((b for b in CURVE_TYPE if a.startswith(b)), None)
                ctype = CURVE_TYPE.get(base, "animCurveTU")
                node = f"{name}_{a}"
                try:
                    weighted = bool(c.keyTangent(plug, q=True, weightedTangents=True)[0])
                except Exception:
                    weighted = False
                self.emit(f"createNode {ctype} -n {_q(node)};")
                self.emit('\tsetAttr ".tan" 18;')
                self.emit(f'\tsetAttr ".wgt" {"yes" if weighted else "no"};')
                if a == "visibility":
                    vals = [1.0 if v else 0.0 for v in vals]
                kv = [x for t, v in zip(times, vals) for x in (t, v)]
                n = len(times)
                self.emit(f'\tsetAttr -s {n} ".ktv[0:{n - 1}]" {_nums(kv)};')
                codes_in = [TANGENT_CODES.get(_tt(t), 18) for t in itt]
                codes_out = [TANGENT_CODES.get(_tt(t), 18) for t in ott]
                if codes_in and len(codes_in) == n and any(x != 18 for x in codes_in):
                    self.emit(f'\tsetAttr -s {n} ".kit[0:{n - 1}]" {" ".join(str(x) for x in codes_in)};')
                if codes_out and len(codes_out) == n and any(x != 18 for x in codes_out):
                    self.emit(f'\tsetAttr -s {n} ".kot[0:{n - 1}]" {" ".join(str(x) for x in codes_out)};')
                if "fixed" in [_tt(t) for t in list(itt) + list(ott)]:
                    self.fixed_angles(plug, times, itt, ott, ctype == "animCurveTA", weighted)
                self.connects.append(f'connectAttr "{node}.o" "{name}.{_short(a)}";')

    def _sample(self, plug, times):
        """Values of ``plug`` at ``times`` (the scene's frame changes and comes back)."""
        c = self.c
        try:
            now = c.currentTime(q=True)
        except Exception:
            return None
        out = []
        try:
            for t in times:
                c.currentTime(t)
                v = c.getAttr(plug)
                out.append(float(v[0] if isinstance(v, (list, tuple)) else v))
        except Exception:
            out = None
        finally:
            c.currentTime(now)
        return out

    def fixed_angles(self, plug, times, itt, ott, angular, weighted):
        """.kix / .kiy / .kox / .koy of fixed tangents: x in seconds, y in internal units (radians on an angular
        curve); on a weighted curve the vector's length is 3 x the weight (in frames / UI units), else unit length."""
        c = self.c
        fps = self._fps()
        to_internal = math.radians(1.0) if angular and c.currentUnit(q=True, angle=True).startswith("deg") else 1.0
        for which, types, xs, ys in (("in", itt, "kix", "kiy"), ("out", ott, "kox", "koy")):
            for i, (t, typ) in enumerate(zip(times, types)):
                if _tt(typ) != "fixed":
                    continue
                try:
                    ang = c.keyTangent(plug, q=True, t=(t, t), **{which + "Angle": True})[0]
                    wt = c.keyTangent(plug, q=True, t=(t, t), **{which + "Weight": True})[0] if weighted else 1.0
                except Exception:
                    continue
                dx = 3.0 * wt * math.cos(math.radians(ang))
                dy = 3.0 * wt * math.sin(math.radians(ang))
                x, y = dx / fps, dy * to_internal
                if not weighted:
                    ln = math.hypot(x, y) or 1.0
                    x, y = x / ln, y / ln
                self.emit(f'\tsetAttr ".{xs}[{i}]" {_n(x)};')
                self.emit(f'\tsetAttr ".{ys}[{i}]" {_n(y)};')

    def _fps(self):
        t = self.c.currentUnit(q=True, time=True)
        return {"game": 15.0, "film": 24.0, "pal": 25.0, "ntsc": 30.0, "show": 48.0, "palf": 50.0,
                "ntscf": 60.0}.get(t, 24.0)

    # --- shading, sets, layers (native node form) ----------------------------------------------------------------
    def plan_shading(self, names):
        """{transform: [(shading group, faces or None)]} from the kit's shading groups; a mesh with a per-face
        assignment gets every assignment per face (a whole-object one takes the faces left)."""
        c = self.c
        keep = set(names)
        plan, self.materials_out = {}, []
        try:
            sgs = [sg for sg in (c.ls(type="shadingEngine") or []) if sg != "initialParticleSE"]
        except Exception:
            sgs = []
        for sg in sgs:
            mat = None
            if sg != "initialShadingGroup":
                try:
                    mats = c.listConnections(sg + ".surfaceShader", source=True, destination=False) or []
                except Exception:
                    mats = []
                mat = mats[0] if mats else None
                self.materials_out.append((sg, mat))
            try:
                members = c.sets(sg, q=True) or []
            except Exception:
                members = []
            for m in members:
                obj = self._member_object(m)
                if obj not in keep:
                    continue
                faces = None
                if "." in m:
                    faces = set(_face_ids(m.split(".", 1)[1]))
                plan.setdefault(obj, []).append([sg, faces])
        for obj, entries in plan.items():
            if all(f is None for _sg, f in entries):
                continue
            ob = bpy.data.objects.get(obj)
            n = len(ob.data.polygons) if ob is not None and ob.type == 'MESH' else 0
            claimed = set()
            for e in entries:
                if e[1] is not None:
                    claimed |= e[1]
            for e in entries:
                if e[1] is None:
                    e[1] = set(range(n)) - claimed
        self.assign = plan
        # component members of object sets: written on the shape (.iog[0].og[k]) like Maya
        self.set_parts = {}
        skip = {"defaultLightSet", "defaultObjectSet", "initialParticleSE", "initialShadingGroup"}
        try:
            sets = [x for x in (c.ls(type="objectSet") or []) if x not in skip and x not in set(sgs)]
        except Exception:
            sets = []
        for st in sets:
            try:
                members = c.sets(st, q=True) or []
            except Exception:
                members = []
            for m in members:
                if "." in m and self._member_object(m) in keep:
                    self.set_parts.setdefault(self._member_object(m), {}).setdefault(st, []).append(
                        m.split(".", 1)[1])

    def _member_object(self, m):
        """The transform a set member (object, shape or component) belongs to."""
        c = self.c
        node = m.split(".", 1)[0]
        try:
            if c.nodeType(node) not in ("transform", "joint"):
                p = c.listRelatives(node, parent=True) or []
                return p[0] if p else node
        except Exception:
            pass
        return node

    def write_materials(self):
        for sg, mat in self.materials_out:
            if mat and _arnold().write_material(self, sg, mat):
                pass
            elif mat:
                mtype = self.c.nodeType(mat)
                if mtype not in ma_build.SHADERS:
                    mtype = "lambert"
                self.emit(f"createNode {mtype} -n {_q(mat)};")
                attr, short = {"standardSurface": ("baseColor", "bc"), "openPBRSurface": ("baseColor", "bc"),
                               "surfaceShader": ("outColor", "oc")}.get(mtype, ("color", "c"))
                col = self._get3(mat, attr)
                if col:
                    self.emit(f'\tsetAttr ".{short}" -type "float3" {_nums(col)} ;')
                self.connects.append(f'connectAttr "{mat}.oc" "{sg}.ss";')
                self.connects.append(f'connectAttr "{mat}.msg" ":defaultShaderList1.s" -na;')
            self.emit(f"createNode shadingEngine -n {_q(sg)};")
            self.emit('\tsetAttr ".ihi" 0;')
            self.emit('\tsetAttr ".ro" yes;')
            self.connects.append(f'connectAttr "{sg}.pa" ":renderPartition.st" -na;')

    def shape_shading(self, name, shape, nfaces):
        """setAttr / connectAttr lines of one mesh shape's shading (whole object, or per face with groupIds)."""
        entries = self.assign.get(name) or []
        per_face = [e for e in entries if e[1] is not None and e[1]]
        whole = [e for e in entries if e[1] is None]
        for sg, _f in whole[:1]:
            self.connects.append(f'connectAttr "{shape}.iog" "{_sgplug(sg)}.dsm" -na;')
        parts = sorted((self.set_parts.get(name) or {}).items())
        if per_face or parts:
            self.emit(f'\tsetAttr -s {len(per_face) + len(parts)} ".iog[0].og";')
            for k, (st, comps) in enumerate(parts, len(per_face)):
                self.emit(f'\tsetAttr ".iog[0].og[{k}].gcl" -type "componentList" {len(comps)} '
                          + " ".join(_q(x) for x in comps) + ";")
                self.count["groupId"] += 1
                gid = f"groupId{self.count['groupId']}"
                self.later.append(f"createNode groupId -n {_q(gid)};")
                self.later.append('\tsetAttr ".ihi" 0;')
                self.connects.append(f'connectAttr "{gid}.id" "{shape}.iog.og[{k}].gid";')
                self.connects.append(f'connectAttr "{shape}.iog.og[{k}]" "{st}.dsm" -na;')
                self.connects.append(f'connectAttr "{gid}.msg" "{st}.gn" -na;')
            for k, (sg, faces) in enumerate(per_face):
                comps = _ranges("f", sorted(faces))
                self.emit(f'\tsetAttr ".iog[0].og[{k}].gcl" -type "componentList" {len(comps)} '
                          + " ".join(_q(x) for x in comps) + ";")
                self.count["groupId"] += 1
                gid = f"groupId{self.count['groupId']}"
                self.later.append(f"createNode groupId -n {_q(gid)};")
                self.later.append('\tsetAttr ".ihi" 0;')
                self.connects.append(f'connectAttr "{gid}.id" "{shape}.iog.og[{k}].gid";')
                self.connects.append(f'connectAttr "{_sgplug(sg)}.mwc" "{shape}.iog.og[{k}].gco";')
                self.connects.append(f'connectAttr "{shape}.iog.og[{k}]" "{_sgplug(sg)}.dsm" -na;')
                self.connects.append(f'connectAttr "{gid}.msg" "{_sgplug(sg)}.gn" -na;')

    def object_sets(self, names):
        c = self.c
        keep = set(names)
        skip = {"defaultLightSet", "defaultObjectSet", "initialParticleSE", "initialShadingGroup"}
        try:
            sets = c.ls(type="objectSet") or []
            sgs = set(c.ls(type="shadingEngine") or [])
        except Exception:
            return
        for s in sets:
            if s in skip or s in sgs:
                continue
            try:
                members = [m for m in (c.sets(s, q=True) or []) if self._member_object(m) in keep]
            except Exception:
                members = []
            self.emit(f"createNode objectSet -n {_q(s)};")
            self.emit('\tsetAttr ".ihi" 0;')
            for m in members:
                if "." in m:
                    continue            # written on the shape (shape_shading)
                self.connects.append(f'connectAttr "{m}.iog" "{s}.dsm" -na;')

    def layers(self, names):
        c = self.c
        keep = set(names)
        try:
            lays = [x for x in (c.ls(type="displayLayer") or []) if x != "defaultLayer"]
        except Exception:
            return
        self.emit('createNode displayLayerManager -n "layerManager";')
        self.emit(f'\tsetAttr -s {len(lays) + 1} ".dli[1:{len(lays)}]" ' + " ".join(str(i + 1) for i in range(len(lays)))
                  + ";" if lays else '\tsetAttr ".cdl" 0;')
        self.emit('createNode displayLayer -n "defaultLayer";')
        self.connects.append('connectAttr "layerManager.dli[0]" "defaultLayer.id";')
        for i, lay in enumerate(lays, 1):
            self.emit(f"createNode displayLayer -n {_q(lay)};")
            self.emit(f'\tsetAttr ".do" {i};')
            for long, short, default in (("displayType", "dt", 0), ("visibility", "v", True),
                                         ("hideOnPlayback", "hfp", False)):
                try:
                    v = c.getAttr(f"{lay}.{long}")
                except Exception:
                    continue
                if int(v) != int(default):
                    self.emit(f'\tsetAttr ".{short}" {int(v) if short == "dt" else ("yes" if v else "no")};')
            self.connects.append(f'connectAttr "layerManager.dli[{i}]" "{lay}.id";')
            try:
                members = [m for m in (c.editDisplayLayerMembers(lay, q=True) or []) if m in keep]
            except Exception:
                members = []
            for m in members:
                self.connects.append(f'connectAttr "{lay}.di" "{m}.do";')

    def scene(self):
        c = self.c
        try:
            mn = c.playbackOptions(q=True, minTime=True)
            mx = c.playbackOptions(q=True, maxTime=True)
            ast = c.playbackOptions(q=True, animationStartTime=True)
            aet = c.playbackOptions(q=True, animationEndTime=True)
            self.emit('createNode script -n "sceneConfigurationScriptNode";')
            self.emit(f'\tsetAttr ".b" -type "string" "playbackOptions -min {_n(mn)} -max {_n(mx)} -ast {_n(ast)} '
                      f'-aet {_n(aet)} ";')
            self.emit('\tsetAttr ".st" 6;')
        except Exception:
            pass
        try:
            t = c.currentTime(q=True)
            self.emit("select -ne :time1;")
            self.emit(f'\tsetAttr ".o" {_n(t)};')
            self.emit(f'\tsetAttr ".unw" {_n(t)};')
        except Exception:
            pass

    # --- all ------------------------------------------------------------------------------------------------------
    def write(self, path):
        self.header(path)
        from . import ma_refs
        refs = ma_refs.plan(self)
        ma_refs.write_head(self, refs)
        names, parent = self.transforms()
        if self.referenced:     # Maya loads a reference's nodes from its file
            names = [n for n in names if n not in self.referenced]
            parent = {n: (p if p not in self.referenced else None) for n, p in parent.items()}
        self.later = []
        self.plan_shading(names)
        self.deformers = self.plan_deformers(names)
        for n in names:
            try:
                self.write_transform(n, parent[n])
            except Exception as ex:
                self.skipped.append(f"{n}: {ex}")
        ma_refs.write_nodes(self, refs)
        from . import ma_constraints
        ma_constraints.write(self, names)
        self.write_materials()
        _arnold().write_rest(self, names)
        self.out.extend(self.later)
        self.animation(names)
        self.object_sets(names)
        self.layers(names)
        self.scene()
        text = "\n".join(self.out + self.connects + self.tail) + f"\n// End of {os.path.basename(path)}\n"
        os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        self.names = names
        return self

    def plan_deformers(self, names):
        from . import ma_writer_deform
        return ma_writer_deform.plan(self, names)


def _sgplug(sg):
    return ":initialShadingGroup" if sg == "initialShadingGroup" else sg


def _face_ids(comp):
    """"f[0:2]" -> [0, 1, 2]."""
    import re
    m = re.match(r"^f\[(\d+)(?::(\d+))?\]$", comp)
    if not m:
        return []
    a = int(m.group(1))
    b = int(m.group(2)) if m.group(2) else a
    return list(range(a, b + 1))


def _ranges(prefix, ids):
    out, i = [], 0
    while i < len(ids):
        j = i
        while j + 1 < len(ids) and ids[j + 1] == ids[j] + 1:
            j += 1
        out.append(f"{prefix}[{ids[i]}]" if i == j else f"{prefix}[{ids[i]}:{ids[j]}]")
        i = j + 1
    return out


def _tt(t):
    t = str(t).lower()
    return {"auto_clamped": "auto"}.get(t, t)


def _short(a):
    m = {"translateX": "tx", "translateY": "ty", "translateZ": "tz", "rotateX": "rx", "rotateY": "ry",
         "rotateZ": "rz", "scaleX": "sx", "scaleY": "sy", "scaleZ": "sz", "visibility": "v"}
    return m.get(a, a)


def _arnold():
    from . import ma_arnold          # Arnold (MtoA) nodes (tag arnold)
    return ma_arnold


def write(path, selection=False, cmds=None):
    if cmds is None:
        from ..command_line import cmds_shim as cmds
    return Writer(cmds, selection).write(path)
