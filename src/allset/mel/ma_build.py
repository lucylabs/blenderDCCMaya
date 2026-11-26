# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the kit scene of a Maya ASCII graph (``ma_file.parse``) through the kit's ``maya.cmds`` look-alike.

Maya nodes -> what the kit's commands make (names kept):

- transforms / groups (``group -em``), joints (``joint``; translate, rotate, jointOrient, rotateOrder, radius),
  parents, pivots, visibility, locks, custom attributes (``addAttr``);
- meshes: construction history replayed with the same commands and the node's attributes as flags (``polyCube`` ...
  then ``polyExtrudeFacet`` / ``polyBevel3`` / ``polySmooth`` ... on the node's component list, ``polyTweak``
  vertex moves, ``groupParts`` / ``groupId`` passed through), or the baked shape data (``.vt`` points, ``.ed`` edges
  with their smoothing, ``.fc`` polyFaces with UV ids per UV set, ``.uvst`` UV sets, ``.pt`` tweaks);
- cameras, point / spot / directional / ambient / area lights, locators, NURBS curves (``.cc`` data,
  ``makeNurbCircle``);
- skinCluster (joints and the per-vertex weights ``.wl``), blendShape (targets and weights);
- animCurveTL / TA / TU (keys, tangent types, the curve's default tangent ``.tan``) on transform channels;
- materials (lambert, blinn, phong, phongE, standardSurface, openPBRSurface, surfaceShader: colour), shadingEngines
  with whole objects and face ranges, objectSets, display layers;
- connections between scene attributes (``connectAttr``), the scene's units, current time and playback range.

Anything else is listed in the result's ``skipped`` (node types the kit can't make, references).
"""

import math
import re

import bpy

from . import ma_file as F

SHAPES = {"mesh", "camera", "pointLight", "spotLight", "directionalLight", "ambientLight", "areaLight", "locator",
          "nurbsCurve", "volumeLight", "nurbsSurface"}
CREATORS = {"polyCube": "polyCube", "polySphere": "polySphere", "polyCylinder": "polyCylinder",
            "polyCone": "polyCone", "polyPlane": "polyPlane", "polyTorus": "polyTorus", "polyPipe": "polyPipe",
            "polyPrism": "polyPrism", "polyPyramid": "polyPyramid", "polyHelix": "polyHelix",
            "polyPlatonic": "polyPlatonic", "polyDisc": "polyDisc", "polyGear": "polyGear",
            "polySuperShape": "polySuperShape"}
MODIFIERS = {"polyExtrudeFace": "polyExtrudeFacet", "polySmoothFace": "polySmooth", "polyBevel3": "polyBevel3",
             "polyBevel": "polyBevel", "polyExtrudeEdge": "polyExtrudeEdge", "polySplitRing": "polySplitRing",
             "polyMergeVert": "polyMergeVertex", "polyTriangulate": "polyTriangulate", "polyQuad": "polyQuad",
             "polySoftEdge": "polySoftEdge", "polyNormal": "polyNormal", "polyAutoProj": "polyAutoProjection",
             "polyCylProj": "polyCylindricalProjection",
             "polySphProj": "polySphericalProjection", "polyMapCut": "polyMapCut", "polyMapSew": "polyMapSew",
             "polyReduce": "polyReduce", "polyMirror": "polyMirrorFace", "polyCloseBorder": "polyCloseBorder",
             "polyChipOff": "polyChipOff", "polyPoke": "polyPoke", "polySubdFace": "polySubdivideFacet",
             "polyDelEdge": "polyDelEdge", "polyDelVertex": "polyDelVertex", "polyDelFacet": "polyDelFacet",
             "polyCrease": "polyCrease", "polyBridgeEdge": "polyBridgeEdge", "polyExtrudeVertex": "polyExtrudeVertex",
             "polyMoveVertex": "polyMoveVertex", "polyMoveFace": "polyMoveFacet", "polyMoveEdge": "polyMoveEdge",
             "polyFlipEdge": "polyFlipEdge", "polyCollapseEdge": "polyCollapseEdge",
             "polyNormalizeUV": "polyNormalizeUV", "polyLayoutUV": "polyLayoutUV", "polyMapDel": "polyMapDel",
             "polyEditEdgeFlow": "polyEditEdgeFlow", "polyCircularize": "polyCircularize",
             "polyRemesh": "polyRemesh", "polyRetopo": "polyRetopo", "polyWedgeFace": "polyWedgeFace",
             "polySmoothProxy": "polySmooth", "polyContourProj": "polyContourProjection",
             "polyUnsmooth": "polyUnsmooth", "polyHoleFace": "polyHole", "polyCut": "polyCut"}
PASS_THROUGH = {"groupParts": ("ig", "inputGeometry"), "polyTweak": ("ip", "inputPolymesh"),
                "polyTweakUV": ("ip", "inputPolymesh")}
NODE_ATTRS_SKIP = {"ics", "ix", "mp", "ip", "uopa", "cch", "ihi", "nds", "fzn", "ch", "n", "rs", "c", "cbn", "cbx",
                   "out", "o", "op", "wm", "uvtk", "tk", "dc", "ic", "irc", "gi"}
TANGENTS = {1: "fixed", 2: "linear", 3: "flat", 5: "step", 6: "slow", 7: "fast", 9: "spline", 10: "clamped",
            16: "plateau", 17: "stepnext", 18: "auto", 27: "automix", 28: "autoease", 29: "autocustom"}
# (Autodesk Node and Attribute Reference, animCurve: keyTanInType / keyTanOutType / tangentType)
SHADERS = {"lambert", "blinn", "phong", "phongE", "standardSurface", "openPBRSurface", "surfaceShader",
           "anisotropic", "rampShader", "aiStandardSurface"}
DEFORMERS = {"skinCluster", "blendShape", "tweak", "cluster", "nonLinear", "ffd", "wire"}
DEFAULT_NODES = {"persp", "top", "front", "side", "perspShape", "topShape", "frontShape", "sideShape"}
TRANSFORM_LONG = {"t": "translate", "r": "rotate", "s": "scale", "sh": "shear", "ro": "rotateOrder",
                  "v": "visibility", "jo": "jointOrient", "radi": "radius", "ra": "rotateAxis"}
_COMP = {"x": "X", "y": "Y", "z": "Z"}
LIGHT_ATTRS = {"in": "intensity", "cl": "color", "de": "decayRate", "ca": "coneAngle", "pa": "penumbraAngle",
               "dro": "dropoff", "as": "ambientShade", "emd": "emitDiffuse", "ems": "emitSpecular"}
CAMERA_ATTRS = {"fl": "focalLength", "hfa": "horizontalFilmAperture", "vfa": "verticalFilmAperture",
                "ncp": "nearClipPlane", "fcp": "farClipPlane", "o": "orthographic", "ow": "orthographicWidth",
                "coi": "centerOfInterest", "lsr": "lensSqueezeRatio", "fs": "fStop", "fd": "focusDistance",
                "ff": "filmFit"}


def _f(v):
    return float(F.num(v))


def _vals(sa):
    return [F.num(v) for v in sa.values] if sa is not None else []


def _plug(plug):
    """("node", "attr") of a plug (DAG paths -> the short name)."""
    n, _, a = plug.partition(".")
    return n.rsplit("|", 1)[-1].lstrip(":"), a


class Builder:
    def __init__(self, scene, cmds, report=None):
        self.sc = scene
        self.cmds = cmds
        self.made = {}           # Maya node name -> kit object name
        self.skipped = []
        self.report = report or (lambda msg: None)
        self.shape_of = {}       # transform node name -> its shape Node
        self.locks = []

    def warn(self, msg):
        self.skipped.append(msg)
        self.report(msg)

    # --- run ----------------------------------------------------------------------------------------------------
    def build(self):
        c = self.cmds
        self.units()
        from . import ma_refs
        ma_refs.read(self)
        dag = [n for n in self.sc.order if self._is_dag_transform(n)]
        from . import ma_arnold          # Arnold (MtoA) nodes (tag arnold)
        ma_arnold.pre_objects(self)
        for n in dag:
            if n.name in self.made:
                continue
            try:
                self.make_object(n)
            except Exception as ex:      # one node the kit can't make must not stop the file
                self.warn(f"{n.type} {n.name}: {ex}")
        for n in dag:
            if n.name in self.made and n.parent is not None and n.parent.name in self.made:
                try:
                    self.parent(n)
                except Exception as ex:
                    self.warn(f"parent {n.name}: {ex}")
        for n in dag:
            if n.name in self.made:
                try:
                    self.transform_attrs(n)
                except Exception as ex:
                    self.warn(f"attributes of {n.name}: {ex}")
        for n in dag:
            if n.name in self.made:
                self.custom_attrs(n)
        # deformers in stack order: blend shapes first (Blender evaluates shape keys before the skin's modifier)
        for n in sorted(self.sc.order, key=lambda n: n.type != "blendShape"):
            try:
                if n.type == "skinCluster":
                    self.skin(n)
                elif n.type == "blendShape":
                    self.blend_shape(n)
            except Exception as ex:
                self.warn(f"{n.type} {n.name}: {ex}")
        from . import ma_constraints
        ma_constraints.read(self)
        ma_arnold.read(self)
        self.materials()
        self.sets_and_layers()
        self.animation()
        self.connections()
        ma_arnold.connect(self)
        self.scene_settings()
        for plug in self.locks:
            try:
                c.setAttr(plug, lock=True)
            except Exception:
                pass
        try:
            c.select(clear=True)
        except Exception:
            pass
        return self

    def _is_dag_transform(self, n):
        if n.type not in ("transform", "joint") or n.name in DEFAULT_NODES:
            return False
        return True

    # --- units ----------------------------------------------------------------------------------------------------
    def units(self):
        u = self.sc.units
        c = self.cmds
        for key in ("linear", "angle", "time"):
            if key in u:
                try:
                    c.currentUnit(**{key: u[key]})
                except Exception as ex:
                    self.warn(f"currentUnit -{key} {u[key]}: {ex}")

    # --- objects --------------------------------------------------------------------------------------------------
    def shapes(self, n):
        return [s for s in self.sc.children(n) if s.type in SHAPES or s.type not in ("transform", "joint")]

    def make_object(self, n):
        c = self.cmds
        if n.type == "joint":
            c.select(clear=True)
            par = n.parent
            if par is not None and par.type == "joint" and par.name in self.made:
                c.select(self.made[par.name], replace=True)
            t = n.value("t", "translate")
            t = tuple(float(x) for x in t) if isinstance(t, list) else (0.0, 0.0, 0.0)
            for i, ax in enumerate(("tx", "ty", "tz")):
                v = n.value(ax)
                if isinstance(v, (int, float)):
                    t = t[:i] + (float(v),) + t[i + 1:]
            kw = {}                     # jointOrient is set with the other channels (transform_attrs)
            if par is not None and par.type == "joint":
                name = c.joint(n=n.name, p=t, relative=True, **kw)
            elif par is not None:
                name = c.joint(n=n.name, p=t, **kw)          # under a transform: parented later (relative)
            else:
                name = c.joint(n=n.name, p=t, **kw)
            self.made[n.name] = name if isinstance(name, str) else name[0]
            c.select(clear=True)
            return
        shapes = [s for s in self.shapes(n) if not F.num(s.value("io", "intermediateObject", default=0))]
        shape = next((s for s in shapes if s.type in SHAPES), None)
        if shape is None and shapes:
            self.warn(f"{shapes[0].type} {shapes[0].name}: the kit can't make this shape (transform kept)")
        if shape is None:
            name = c.group(em=True, n=n.name)
            self.made[n.name] = name
            return
        self.shape_of[n.name] = shape
        t = shape.type
        if t == "mesh":
            self.make_mesh(n, shape)
        elif t == "camera":
            r = c.camera()
            obj = c.rename(r[0], n.name)
            self.made[n.name] = obj
            self._rename_shape(obj, shape.name)
            for short, long in CAMERA_ATTRS.items():
                v = shape.value(short, long)
                if v is not None:
                    self._set(f"{shape.name}.{long}", v)
        elif t in ("pointLight", "spotLight", "directionalLight", "ambientLight", "areaLight", "volumeLight"):
            if t == "areaLight":
                made = c.shadingNode("areaLight", asLight=True)
            else:
                made = getattr(c, t)()
            tr = c.listRelatives(made, parent=True) or [made]
            obj = c.rename(tr[0] if c.nodeType(made) != "transform" else made, n.name)
            self.made[n.name] = obj
            self._rename_shape(obj, shape.name)
            for short, long in LIGHT_ATTRS.items():
                v = shape.value(short, long)
                if v is not None:
                    self._set(f"{shape.name}.{long}", v)
        elif t == "locator":
            lp = shape.value("lp", "localPosition")
            kw = {"p": tuple(lp)} if isinstance(lp, list) else {}
            obj = c.spaceLocator(n=n.name, **kw)
            obj = obj[0] if isinstance(obj, (list, tuple)) else obj
            self.made[n.name] = obj
            self._rename_shape(obj, shape.name)
            ls = shape.value("los", "localScale")
            if isinstance(ls, list):
                self._set(f"{obj}.localScale", ls)
        elif t == "nurbsCurve":
            self.make_curve(n, shape)
        elif t == "nurbsSurface":
            from . import ma_surfaces
            ma_surfaces.make(self, n, shape)
        else:
            self.warn(f"{t} {shape.name}: not made")
            self.made[n.name] = c.group(em=True, n=n.name)

    def _rename_shape(self, obj, shape_name):
        """Give the kit object's shape (its data) the file's shape name."""
        ob = bpy.data.objects.get(obj)
        if ob is None:
            return
        from ..command_line import cmds_shim as shim
        if shim.shape_of(ob) == shape_name:
            return
        if ob.data is not None and ob.type in ('MESH', 'CURVE', 'CAMERA', 'LIGHT', 'SURFACE', 'LATTICE'):
            ob.data.name = shape_name
            if ob.data.name != shape_name:       # another datablock holds the name: swap them
                other = type(ob.data).__name__
                del other
        else:
            ob["allset_shape_name"] = shape_name

    def _set(self, plug, v):
        c = self.cmds
        try:
            if isinstance(v, list):
                c.setAttr(plug, *v, type="double3" if len(v) == 3 else None) if len(v) == 3 else c.setAttr(plug, *v)
            else:
                c.setAttr(plug, v)
        except Exception as ex:
            self.warn(f"setAttr {plug}: {ex}")

    # --- meshes ---------------------------------------------------------------------------------------------------
    def upstream(self, node_name, attrs):
        """The source plug feeding ``node_name.<one of attrs>``, else None."""
        for src, dst in self.sc.incoming(node_name):
            _n, a = _plug(dst)
            if a in attrs:
                return src
        return None

    def history_chain(self, shape):
        """[(node, kind)] from the creator to the shape, kind in creator / modifier / tweak / pass, or a mesh
        source; None when the chain has a node the kit can't replay."""
        chain = []
        src = self.upstream(shape.name, ("i", "inMesh"))
        seen = set()
        while src is not None:
            name, _a = _plug(src)
            if name in seen:
                return None
            seen.add(name)
            node = self.sc.node(name)
            if node is None:
                return None
            if node.type in CREATORS:
                chain.append((node, "creator"))
                return list(reversed(chain))
            if node.type == "mesh":
                up = self.upstream(node.name, ("i", "inMesh"))
                if node.get("vt") is not None or node.chunks("vt") or up is None:
                    chain.append((node, "mesh"))
                    return list(reversed(chain))
                src = up                     # an intermediate (Orig) shape with its own history
                continue
            if node.type == "polyTweak":
                chain.append((node, "tweak"))
            elif node.type in PASS_THROUGH:
                chain.append((node, "pass"))
            elif node.type in MODIFIERS:
                chain.append((node, "modifier"))
            elif node.type in ("skinCluster", "blendShape", "tweak", "cluster", "nonLinear", "ffd", "wire"):
                chain.append((node, "deformer"))
                src = self.upstream(node.name, ("ip[0].ig", "input[0].inputGeometry", "ip.ig"))
                if src is None:
                    orig = self._orig_input(node)
                    src = orig
                continue
            elif node.type in SPECIAL:
                chain.append((node, "special"))
            else:
                self.warn(f"history node {node.type} {node.name}: not replayed (skipped)")
                up = self.upstream(node.name, ("ip", "inputPolymesh", "ig", "inputGeometry", "i", "inMesh"))
                if up is None:
                    return list(reversed(chain)) if chain else None
                src = up
                continue
            ins = PASS_THROUGH.get(node.type, ("ip", "inputPolymesh", "ig", "inputGeometry"))
            src = self.upstream(node.name, ins)
        return list(reversed(chain)) if chain else None

    def _orig_input(self, node):
        for src, dst in self.sc.incoming(node.name):
            _n, a = _plug(dst)
            if a.startswith("ip[") or a.startswith("input["):
                return src
        return None

    def make_mesh(self, n, shape):
        chain = self.history_chain(shape)
        if chain and chain[0][1] == "creator":
            self.replay_creator(n, chain[0][0])
            rest = chain[1:]
        elif chain and chain[0][1] == "mesh":
            self.make_baked(n, chain[0][0])
            rest = chain[1:]
        else:
            self.make_baked(n, shape)
            rest = []
        obj = self.made[n.name]
        self._rename_shape(obj, shape.name)
        for node, kind in rest:
            try:
                if kind == "modifier":
                    self.replay_modifier(obj, node)
                elif kind == "special":
                    SPECIAL[node.type](self, obj, node)
                elif kind == "tweak":
                    self.apply_tweaks(obj, node.multi("tk"))
            except Exception as ex:
                self.warn(f"{node.type} {node.name} on {obj}: {ex}")
        pts = shape.multi("pt")
        if pts and chain:
            self.apply_tweaks(obj, pts)
        cur = shape.value("cuvs", "currentUVSet")
        if chain and isinstance(cur, str) and cur:
            try:
                self.cmds.polyUVSet(obj, currentUVSet=True, uvSet=cur)
            except Exception as ex:
                self.warn(f"polyUVSet -cuv {obj}: {ex}")

    def _flag_value(self, cmd, flag, values):
        from .commands import syntax
        table = syntax(cmd) or {}
        spec = table.get(flag)
        codes = spec[2] if spec else ""
        vals = [F.num(v) for v in values]
        if not codes:
            return None if not spec else (bool(vals[0]) if vals else True)
        out = []
        for code, v in zip(codes, vals):
            if code == "B":
                out.append(bool(v))
            elif code == "I":
                out.append(int(v))
            elif code == "F":
                out.append(float(v))
            else:
                out.append(str(v))
        if not out:
            return None
        return out[0] if len(out) == 1 else tuple(out)

    def node_flags(self, cmd, node):
        from .commands import syntax
        table = syntax(cmd) or {}
        kw = {}
        for sa in node.attrs:
            a = sa.attr
            if a in NODE_ATTRS_SKIP or "[" in a or "." in a or a not in table:
                continue
            if sa.type in ("matrix", "componentList", "string") and table[a][2] not in ("S",):
                continue
            v = self._flag_value(cmd, a, sa.values)
            if v is not None:
                kw[a] = v
        return kw

    def _call(self, cmd, args, kw):
        """Run a kit command, dropping (or splitting x / y / z) a flag the kit doesn't take."""
        c = self.cmds
        fn = getattr(c, cmd)
        kw = dict(kw)
        for _ in range(40):
            try:
                return fn(*args, **kw)
            except TypeError as ex:
                m = re.search(r"Invalid flag '(\w+)'", str(ex))
                if not m or m.group(1) not in kw:
                    raise
                bad = m.group(1)
                v = kw.pop(bad)
                from .commands import syntax
                table = syntax(cmd) or {}
                if isinstance(v, tuple) and len(v) == 3 and all(bad + ax in table for ax in "xyz"):
                    for ax, comp in zip("xyz", v):
                        kw[bad + ax] = comp
        raise RuntimeError(f"{cmd}: too many unsupported flags")

    def replay_creator(self, n, node):
        cmd = CREATORS[node.type]
        kw = self.node_flags(cmd, node)
        r = self._call(cmd, (), dict(kw, n=n.name, ch=True))
        obj = r[0] if isinstance(r, (list, tuple)) else r
        self.made[n.name] = obj

    def use_uv_set(self, obj, node):
        """A UV node working in another UV set (``.uvs``): make that set current first, like the artist did."""
        uvs = node.value("uvs", "uvSetName")
        if isinstance(uvs, str) and uvs:
            try:
                self.cmds.polyUVSet(obj, currentUVSet=True, uvSet=uvs)
            except Exception as ex:
                self.warn(f"polyUVSet -cuv {uvs} on {obj}: {ex}")

    def replay_modifier(self, obj, node):
        cmd = MODIFIERS[node.type]
        self.use_uv_set(obj, node)
        comps = F.component_list(node.get("ics", "inputComponents").values) \
            if node.get("ics", "inputComponents") else []
        args = [f"{obj}.{cmp}" for cmp in comps] or [obj]
        kw = self.node_flags(cmd, node)
        self._call(cmd, args, kw)

    def apply_tweaks(self, obj, tweaks):
        """Relative object-space vertex moves (polyTweak .tk / mesh .pt)."""
        c = self.cmds
        for i, vals in sorted(tweaks.items()):
            d = [_f(v) for v in vals[:3]]
            if not any(abs(x) > 1e-12 for x in d):
                continue
            c.move(d[0], d[1], d[2], f"{obj}.vtx[{i}]", relative=True, objectSpace=True)

    def make_baked(self, n, shape):
        """A mesh from the shape's stored data (.vt / .ed / .fc / .uvst / .pt)."""
        c = self.cmds
        r = c.polyCube(n=n.name, ch=False)
        obj = r[0] if isinstance(r, (list, tuple)) else r
        self.made[n.name] = obj
        ob = bpy.data.objects[obj]
        pts = []
        for i, v in sorted(shape.multi("vt").items()):
            pts.append([_f(x) for x in v[:3]])
        for i, d in shape.multi("pt").items():
            if i < len(pts):
                pts[i] = [pts[i][k] + _f(d[k]) for k in range(3)]
        edges = []
        smooth = []
        for i, v in sorted(shape.multi("ed").items()):
            edges.append((int(F.num(v[0])), int(F.num(v[1]))))
            smooth.append(bool(F.num(v[2])) if len(v) > 2 else True)
        faces_raw = []
        for sa in shape.chunks("fc"):
            faces_raw.extend(F.poly_faces(sa.values))
        faces = []
        for fr in faces_raw:
            loop = []
            for e in fr["edges"]:
                if e >= 0:
                    loop.append(edges[e][0])
                else:
                    loop.append(edges[~e][1])
            faces.append(loop)
        self._fill_mesh(ob, pts, edges, faces, smooth, faces_raw, shape)

    def _fill_mesh(self, ob, pts, edges, faces, smooth, faces_raw, shape):
        from .. import axis_display  # noqa: F401  (the shim's axis helpers below use it)
        from ..command_line import cmds_shim as shim
        k = shim.linear_factor()
        me = ob.data
        local = self._maya_local_to_blender(ob)
        verts = [local(p, k) for p in pts]
        me.clear_geometry()
        me.from_pydata(verts, edges, faces)
        me.update(calc_edges=False)
        # Maya's smoothing flag per edge: 0 = hard
        if len(me.edges) == len(edges):
            sharp = me.attributes.get("sharp_edge") or me.attributes.new("sharp_edge", 'BOOLEAN', 'EDGE')
            index = {tuple(sorted(e.vertices)): e.index for e in me.edges}
            vals = [False] * len(me.edges)
            for (a, b), sm in zip(edges, smooth):
                j = index.get((min(a, b), max(a, b)))
                if j is not None:
                    vals[j] = not sm
            sharp.data.foreach_set("value", vals)
        for p in me.polygons:
            p.use_smooth = True
        # UV sets
        sets = {}
        for sa in shape.attrs:
            m = re.match(r"^uvst\[(\d+)\]\.uvsn$", sa.attr)
            if m:
                sets[int(m.group(1))] = str(sa.values[0]) if sa.values else "map1"
        coords = {}
        for sa in shape.attrs:
            m = re.match(r"^uvst\[(\d+)\]\.uvsp\[(\d+)(?::(\d+))?\]$", sa.attr)
            if m:
                s_i, a = int(m.group(1)), int(m.group(2))
                vals = [_f(v) for v in sa.values]
                d = coords.setdefault(s_i, {})
                for j in range(len(vals) // 2):
                    d[a + j] = (vals[2 * j], vals[2 * j + 1])
        while me.uv_layers:
            me.uv_layers.remove(me.uv_layers[0])
        for s_i in sorted(sets) or []:
            name = sets[s_i]
            layer = me.uv_layers.new(name=name)
            cd = coords.get(s_i, {})
            data = layer.uv
            for p, fr in zip(me.polygons, faces_raw):
                ids = fr["uv"].get(s_i)
                if not ids:
                    continue
                for li, uid in zip(p.loop_indices, ids):
                    if uid in cd:
                        data[li].vector = cd[uid]
        cur = shape.value("cuvs", "currentUVSet")
        if isinstance(cur, str) and cur in me.uv_layers:
            me.uv_layers.active = me.uv_layers[cur]
        me.update()

    def _maya_local_to_blender(self, ob):
        """Maya object-space point (Maya units, axes) -> Blender local coordinates of ``ob``."""
        from ..command_line import cmds_shim as shim
        bpy.context.view_layer.update()
        mw = ob.matrix_world.copy()
        mm = shim.maya_world(ob)
        conv = mw.inverted() @ mm

        def f(p, k):
            v = shim.from_maya([p[0] * k, p[1] * k, p[2] * k])
            return conv @ v
        return f

    # --- curves ---------------------------------------------------------------------------------------------------
    def make_curve(self, n, shape):
        c = self.cmds
        src = self.upstream(shape.name, ("cr", "create"))
        node = self.sc.node(_plug(src)[0]) if src else None
        if node is not None and node.type == "makeNurbCircle":
            kw = {}
            for a in ("r", "nr", "s", "d", "sw", "c", "fp"):
                v = node.value(a)
                if v is not None:
                    kw[a] = tuple(v) if isinstance(v, list) else v
            if "s" in kw:
                kw["s"] = int(kw["s"])
            if "d" in kw:
                kw["d"] = int(kw["d"])
            r = self._call("circle", (), dict(kw, n=n.name, ch=True))
            obj = r[0] if isinstance(r, (list, tuple)) else r
            self.made[n.name] = obj
            self._rename_shape(obj, shape.name)
            return
        sa = shape.get("cc", "cached")
        if sa is None:
            self.warn(f"nurbsCurve {shape.name}: no curve data")
            self.made[n.name] = c.group(em=True, n=n.name)
            return
        d = F.nurbs_curve(sa.values)
        cvs = [tuple(p[:3]) for p in d["cvs"]]
        kw = {"d": d["degree"], "p": cvs}
        knots = d["knots"]
        if d["form"] == 2:
            kw["per"] = True
            kw["p"] = cvs
        if knots:
            kw["k"] = knots
        obj = c.curve(n=n.name, **kw)
        self.made[n.name] = obj
        self._rename_shape(obj, shape.name)

    # --- transforms -----------------------------------------------------------------------------------------------
    def parent(self, n):
        c = self.cmds
        child, par = self.made[n.name], self.made[n.parent.name]
        if n.type == "joint" and n.parent.type == "joint":
            return                                      # made under its parent
        cur = c.listRelatives(child, parent=True) or []
        if cur and cur[0] == par:
            return
        c.parent(child, par, relative=True)

    def transform_attrs(self, n):
        c = self.cmds
        obj = self.made[n.name]
        vals = {}
        for sa in n.attrs:
            a = sa.attr
            if a in TRANSFORM_LONG:
                v = _vals(sa)
                vals[a] = v if len(v) > 1 else (v[0] if v else None)
            elif len(a) == 2 and a[0] in "trs" and a[1] in "xyz" or a in ("jox", "joy", "joz", "rax", "ray", "raz"):
                base = a[:-1]
                cur = vals.get(base)
                if not isinstance(cur, list):
                    cur = [0.0, 0.0, 0.0] if base != "s" else [1.0, 1.0, 1.0]
                cur = list(cur)
                v = _vals(sa)
                if v:
                    cur["xyz".index(a[-1])] = v[0]
                vals[base] = cur
            if sa.flags.get("l") and str(sa.flags["l"][0]) in ("on", "true", "yes", "1"):
                self.locks.append(f"{obj}.{a}")
        order = ["ro", "jo", "t", "r", "s", "sh", "ra", "radi", "v"]
        for a in order:
            if a not in vals or vals[a] is None:
                continue
            long = TRANSFORM_LONG[a]
            v = vals[a]
            try:
                if isinstance(v, list):
                    c.setAttr(f"{obj}.{long}", *[float(x) for x in v], type="double3")
                elif a == "ro":
                    c.setAttr(f"{obj}.{long}", int(v))
                elif a == "v":
                    c.setAttr(f"{obj}.{long}", bool(v))
                else:
                    c.setAttr(f"{obj}.{long}", float(v))
            except Exception as ex:
                self.warn(f"setAttr {obj}.{long}: {ex}")
        rp = n.value("rp", "rotatePivot")
        sp = n.value("sp", "scalePivot")
        for vals_, long in ((rp, "rotatePivot"), (sp, "scalePivot")):
            if isinstance(vals_, list):
                try:      # the attribute itself (Maya's setAttr: no compensation, unlike xform -piv)
                    c.setAttr(f"{obj}.{long}", *[float(x) for x in vals_], type="double3")
                except Exception as ex:
                    self.warn(f"setAttr {obj}.{long}: {ex}")
        for a in ("rpt", "spt"):
            v = n.value(a)
            if isinstance(v, list) and any(abs(float(x)) > 1e-9 for x in v):
                self.warn(f"{obj}.{a} (pivot translate) not kept: the kit has one pivot")

    def custom_attrs(self, n):
        c = self.cmds
        obj = self.made[n.name]
        for spec in n.added:
            ln = spec.get("ln") or spec.get("longName")
            sn = spec.get("sn") or spec.get("shortName")
            if not ln or ln in ("lockInfluenceWeights",) or "p" in spec or "parent" in spec:
                continue
            kw = {"ln": str(ln)}
            if sn and sn != ln:
                kw["sn"] = str(sn)
            at = spec.get("at") or spec.get("attributeType")
            dt = spec.get("dt") or spec.get("dataType")
            if at:
                kw["at"] = str(at)
            elif dt:
                kw["dt"] = str(dt)
            for flag, key in (("dv", "dv"), ("min", "min"), ("max", "max"), ("smn", "smn"), ("smx", "smx")):
                if flag in spec:
                    kw[key] = float(F.num(spec[flag]))
            if "k" in spec:
                kw["k"] = str(spec["k"]) in ("true", "1", "on", "yes")
            if "en" in spec:
                kw["en"] = str(spec["en"])
            if "h" in spec and str(spec["h"]) in ("true", "1"):
                kw["h"] = True
            try:
                if not c.attributeQuery(str(ln), node=obj, exists=True):
                    c.addAttr(obj, **kw)
            except Exception as ex:
                self.warn(f"addAttr {obj}.{ln}: {ex}")
                continue
            sa = n.get(str(ln), str(sn) if sn else str(ln))
            if sa is not None:
                try:
                    if sa.type == "string":
                        c.setAttr(f"{obj}.{ln}", str(sa.values[0]) if sa.values else "", type="string")
                    elif sa.values:
                        vals = _vals(sa)
                        c.setAttr(f"{obj}.{ln}", *vals) if len(vals) > 1 else c.setAttr(f"{obj}.{ln}", vals[0])
                except Exception as ex:
                    self.warn(f"setAttr {obj}.{ln}: {ex}")

    # --- deformers ------------------------------------------------------------------------------------------------
    def _deformed_shape(self, node, seen=None):
        """The shape a deformer's output reaches, through the deformers after it in a stack (Orig -> blendShape ->
        skinCluster -> shape)."""
        seen = seen if seen is not None else set()
        seen.add(node.name)
        for src, dst in self.sc.outgoing(node.name):
            _n, a = _plug(src)
            if a.startswith("og[") or a.startswith("outputGeometry["):
                nxt = self.sc.node(_plug(dst)[0])
                if nxt is None or nxt.name in seen:
                    continue
                if nxt.parent is not None:
                    return nxt
                if nxt.type in DEFORMERS:
                    got = self._deformed_shape(nxt, seen)
                    if got is not None:
                        return got
        return None

    def skin(self, node):
        c = self.cmds
        shape = self._deformed_shape(node)
        if shape is None or shape.parent.name not in self.made:
            self.warn(f"skinCluster {node.name}: no geometry")
            return
        joints = {}
        for src, dst in self.sc.incoming(node.name):
            _n, a = _plug(dst)
            m = re.match(r"^(?:ma|matrix)\[(\d+)\]$", a)
            if m:
                jn = _plug(src)[0]
                if jn in self.made:
                    joints[int(m.group(1))] = self.made[jn]
        if not joints:
            self.warn(f"skinCluster {node.name}: no joints")
            return
        geo = self.made[shape.parent.name]
        order = [joints[i] for i in sorted(joints)]
        mi = node.value("mi", "maxInfluences")
        kw = {"n": node.name, "toSelectedBones": True}
        if isinstance(mi, (int, float)) and mi:
            kw["maximumInfluences"] = int(mi)
        sk = c.skinCluster(order, geo, **kw)
        sk = sk[0] if isinstance(sk, (list, tuple)) else sk
        weights = self.skin_weights(node)
        idx = sorted(joints)
        for v, pairs in weights.items():
            tv = [(joints[j], w) for j, w in pairs if j in joints]
            if not tv:
                continue
            # zero the others first: skinPercent normalises
            tv_all = [(jn, 0.0) for jn in order if jn not in dict(tv)] + tv
            try:
                c.skinPercent(sk, f"{geo}.vtx[{v}]", transformValue=tv_all, normalize=False)
            except Exception as ex:
                self.warn(f"skinPercent {geo}.vtx[{v}]: {ex}")
                break
        del idx

    def skin_weights(self, node):
        """{vertex: [(influence index, weight)]} from ``.wl[a:b].w`` sparse lists or ``.wl[i].w[j]`` values."""
        out = {}
        for sa in node.attrs:
            m = re.match(r"^wl\[(\d+)(?::(\d+))?\]\.w$", sa.attr)
            if m:
                a = int(m.group(1))
                b = int(m.group(2)) if m.group(2) else a
                vals = sa.values
                i = 0
                for v in range(a, b + 1):
                    if i >= len(vals):
                        break
                    cnt = int(F.num(vals[i]))
                    i += 1
                    pairs = []
                    for _ in range(cnt):
                        pairs.append((int(F.num(vals[i])), float(F.num(vals[i + 1]))))
                        i += 2
                    out[v] = pairs
                continue
            m = re.match(r"^wl\[(\d+)\]\.w\[(\d+)(?::(\d+))?\]$", sa.attr)
            if m:
                v, a = int(m.group(1)), int(m.group(2))
                for k, val in enumerate(sa.values):
                    out.setdefault(v, []).append((a + k, float(F.num(val))))
        return out

    def blend_shape(self, node):
        c = self.cmds
        shape = self._deformed_shape(node)
        if shape is None or shape.parent.name not in self.made:
            self.warn(f"blendShape {node.name}: no base geometry")
            return
        base = self.made[shape.parent.name]
        targets = {}
        for src, dst in self.sc.incoming(node.name):
            _n, a = _plug(dst)
            m = re.match(r"^(?:it|inputTarget)\[\d+\]\.(?:itg|inputTargetGroup)\[(\d+)\]\.(?:iti|inputTargetItem)\[6000\]"
                         r"\.(?:igt|inputGeomTarget)$", a)
            if m:
                tshape = self.sc.node(_plug(src)[0])
                if tshape is not None and tshape.parent is not None and tshape.parent.name in self.made:
                    targets[int(m.group(1))] = self.made[tshape.parent.name]
        alias = {}
        sa = node.get("aal", "attributeAliasList")
        if sa is not None:
            vals = [str(v) for v in sa.values[1:]]
            for k in range(0, len(vals) - 1, 2):
                m = re.match(r"^weight\[(\d+)\]$", vals[k + 1])
                if m:
                    alias[int(m.group(1))] = vals[k]
        if not targets:
            # targets deleted after the blend shape was made: the deltas live in the node (inputPointsTarget)
            self.blend_shape_deltas(node, base, alias)
            return
        order = [targets[i] for i in sorted(targets)]
        bs = c.blendShape(order, base, n=node.name)
        bs = bs[0] if isinstance(bs, (list, tuple)) else bs
        for i, w in node.multi("w").items():
            try:
                c.setAttr(f"{bs}.w[{i}]", float(F.num(w[0])) if w else 0.0)
            except Exception as ex:
                self.warn(f"setAttr {bs}.w[{i}]: {ex}")

    def blend_shape_deltas(self, node, base, alias):
        """A blendShape whose target meshes were deleted: each target's ``.ipt`` point deltas on the listed
        ``.ict`` components, made as a duplicate moved by the deltas, then deleted (Maya's own state)."""
        c = self.cmds
        made = []
        groups = {}
        for sa in node.attrs:
            m = re.match(r"^(?:it|inputTarget)\[0\]\.(?:itg|inputTargetGroup)\[(\d+)\]\.(?:iti|inputTargetItem)\[6000\]"
                         r"\.(ipt|ict)$", sa.attr)
            if m:
                groups.setdefault(int(m.group(1)), {})[m.group(2)] = sa
        for i in sorted(groups):
            g = groups[i]
            if "ipt" not in g or "ict" not in g:
                continue
            pts = F.counted(g["ipt"].values[0:], float) if False else None
            vals = [F.num(v) for v in g["ipt"].values]
            n = int(vals[0])
            deltas = [vals[1 + 4 * k:1 + 4 * k + 3] for k in range(n)]
            comps = F.component_list(g["ict"].values)
            verts = []
            for cmp in comps:
                m = re.match(r"^vtx\[(\d+)(?::(\d+))?\]$", cmp)
                if m:
                    a = int(m.group(1))
                    b = int(m.group(2)) if m.group(2) else a
                    verts.extend(range(a, b + 1))
            name = alias.get(i, f"{base}_target{i}")
            t = c.duplicate(base, n=name)[0]
            for v, d in zip(verts, deltas):
                c.move(float(d[0]), float(d[1]), float(d[2]), f"{t}.vtx[{v}]", relative=True, objectSpace=True)
            made.append(t)
            del pts
        if not made:
            self.warn(f"blendShape {node.name}: no targets")
            return
        bs = c.blendShape(made, base, n=node.name)
        bs = bs[0] if isinstance(bs, (list, tuple)) else bs
        c.delete(made)
        for i, w in node.multi("w").items():
            try:
                c.setAttr(f"{bs}.w[{i}]", float(F.num(w[0])) if w else 0.0)
            except Exception as ex:
                self.warn(f"setAttr {bs}.w[{i}]: {ex}")

    # --- materials ------------------------------------------------------------------------------------------------
    def materials(self):
        c = self.cmds
        made_mats = dict(getattr(self, "ai_materials", {}))      # Arnold shaders made by ma_arnold.read
        for n in self.sc.order:
            if n.type in SHADERS and n.name not in made_mats:
                try:
                    m = c.shadingNode(n.type, asShader=True, n=n.name)
                    made_mats[n.name] = m
                    col = n.value("c", "color", "bc", "baseColor", "oc", "outColor")
                    attr = {"standardSurface": "baseColor", "openPBRSurface": "baseColor",
                            "surfaceShader": "outColor"}.get(n.type, "color")
                    if isinstance(col, list) and len(col) == 3:
                        c.setAttr(f"{m}.{attr}", *[float(x) for x in col], type="double3")
                except Exception as ex:
                    self.warn(f"{n.type} {n.name}: {ex}")
        for n in self.sc.order:
            if n.type != "shadingEngine" or n.name.startswith(("initial",)):
                continue
            try:
                sg = c.sets(renderable=True, noSurfaceShader=True, empty=True, n=n.name)
            except Exception as ex:
                self.warn(f"shadingEngine {n.name}: {ex}")
                continue
            src = self.upstream(n.name, ("ss", "surfaceShader"))
            if src and _plug(src)[0] in made_mats:
                try:
                    c.connectAttr(made_mats[_plug(src)[0]] + ".outColor", sg + ".surfaceShader", force=True)
                except Exception as ex:
                    self.warn(f"connect {src} -> {sg}.surfaceShader: {ex}")
            members = self.set_members(n)
            whole = [m for m in members if "." not in m]
            parts = [m for m in members if "." in m]
            for group in (whole, parts):
                if group:
                    try:
                        c.sets(*group, e=True, forceElement=sg)
                    except Exception as ex:
                        self.warn(f"sets -forceElement {sg}: {ex}")

    def set_members(self, set_node):
        """Kit names of a set's members: ``obj.iog`` / ``shape.iog`` -> the object, ``shape.iog.og[k]`` -> its face
        range (the shape's ``.iog[0].og[k].gcl`` or the groupParts of its groupId)."""
        out = []
        for src, dst in self.sc.incoming(set_node.name):
            _n, a = _plug(dst)
            if not (a.startswith("dsm") or a.startswith("dagSetMembers") or a.startswith("dnsm")):
                continue
            node_name, sa = _plug(src)
            node = self.sc.node(node_name)
            if node is None:
                continue
            tr = node.parent if node.type in SHAPES else node
            if tr is None or tr.name not in self.made:
                continue
            obj = self.made[tr.name]
            m = re.match(r"^(?:iog|instObjGroups)(?:\[\d+\])?\.(?:og|objectGroups)\[(\d+)\]$", sa)
            if m:
                for comp in self.group_components(node, int(m.group(1))):
                    out.append(f"{obj}.{comp}")
            elif sa.startswith(("iog", "instObjGroups")):
                out.append(obj)
        return out

    def group_components(self, shape, k):
        sa = None
        for s in shape.attrs:
            if re.match(r"^(?:iog|instObjGroups)\[0\]\.(?:og|objectGroups)\[%d\]\.(?:gcl|objectGrpCompList)$" % k,
                        s.attr):
                sa = s
        if sa is not None:
            return F.component_list(sa.values)
        # with history: the groupId wired to the shape's og[k].gid feeds a groupParts holding the components
        gid = None
        for src, dst in self.sc.incoming(shape.name):
            _n, a = _plug(dst)
            if re.match(r"^(?:iog|instObjGroups)(?:\[\d+\])?\.(?:og|objectGroups)\[%d\]\.(?:gid|objectGroupId)$" % k,
                        a):
                gid = _plug(src)[0]
        if gid is None:
            return []
        for src, dst in self.sc.outgoing(gid):
            node = self.sc.node(_plug(dst)[0])
            if node is not None and node.type == "groupParts":
                ic = node.get("ic", "inputComponents")
                if ic is not None:
                    return F.component_list(ic.values)
        return []

    # --- sets and layers ------------------------------------------------------------------------------------------
    def sets_and_layers(self):
        c = self.cmds
        for n in self.sc.order:
            if n.type == "objectSet":
                members = self.set_members(n)
                try:
                    if members:
                        c.sets(*members, n=n.name)
                    else:
                        c.sets(empty=True, n=n.name)
                except Exception as ex:
                    self.warn(f"objectSet {n.name}: {ex}")
            elif n.type == "displayLayer" and n.name != "defaultLayer":
                members = []
                for src, dst in self.sc.outgoing(n.name, "di"):
                    node = self.sc.node(_plug(dst)[0])
                    if node is not None and node.name in self.made:
                        members.append(self.made[node.name])
                try:
                    c.select(clear=True)
                    if members:
                        c.select(members, replace=True)
                        lay = c.createDisplayLayer(name=n.name, noRecurse=True)
                    else:
                        lay = c.createDisplayLayer(name=n.name, empty=True)
                    c.select(clear=True)
                    for short, long in (("v", "visibility"), ("dt", "displayType"), ("hfp", "hideOnPlayback"),
                                        ("do", "displayOrder")):
                        v = n.value(short, long)
                        if v is not None and short != "do":
                            c.setAttr(f"{lay}.{long}", int(v) if short == "dt" else bool(v))
                except Exception as ex:
                    self.warn(f"displayLayer {n.name}: {ex}")

    # --- animation ------------------------------------------------------------------------------------------------
    def animation(self):
        c = self.cmds
        for n in self.sc.order:
            if not n.type.startswith("animCurveT"):
                continue
            targets = [dst for src, dst in self.sc.outgoing(n.name)
                       if _plug(src)[1] in ("o", "output")]
            if not targets:
                continue
            obj_name, attr = _plug(targets[0])
            node = self.sc.node(obj_name)
            if node is None or (node.name not in self.made and node.parent is None):
                continue
            obj = self.made.get(node.name)
            if obj is None and node.type in SHAPES and node.parent is not None:
                obj = node.name
            if obj is None:
                continue
            attr = self._long_attr(attr)
            keys = []
            for i, v in sorted(n.multi("ktv").items()):
                if len(v) >= 2:
                    keys.append((float(F.num(v[0])), float(F.num(v[1]))))
            default_t = TANGENTS.get(int(F.num(n.value("tan", default=18))), "auto")
            kit = n.multi("kit")
            kot = n.multi("kot")
            for i, (t, v) in enumerate(keys):
                try:
                    if n.type == "animCurveTU" and attr == "visibility":
                        v = bool(v)
                    c.setKeyframe(obj, attribute=attr, t=t, v=v)
                except Exception as ex:
                    self.warn(f"setKeyframe {obj}.{attr}: {ex}")
                    break
            for i, (t, _v) in enumerate(keys):
                itt = TANGENTS.get(int(F.num(kit[i][0])), default_t) if i in kit and kit[i] else default_t
                ott = TANGENTS.get(int(F.num(kot[i][0])), default_t) if i in kot and kot[i] else default_t
                kw = {}
                if itt not in ("fixed", "stepnext"):
                    kw["itt"] = itt
                if ott not in ("fixed", "stepnext"):
                    kw["ott"] = ott
                if not kw:
                    continue
                try:
                    c.keyTangent(obj, attribute=attr, t=(t, t), **kw)
                except Exception as ex:
                    self.warn(f"keyTangent {obj}.{attr} at {t:g}: {ex}")
            # fixed tangents: angle (and weight on a weighted curve) from .kix / .kiy / .kox / .koy: x in seconds,
            # y in internal units (radians on an angular curve); angle = atan(y / (x * fps)), weight = length / 3
            weighted = n.get("wgt", "weightedTangents") is None or bool(F.num(n.value("wgt", "weightedTangents")))
            fps = self._fps()
            conv = math.degrees(1.0) if n.type == "animCurveTA" and self.sc.units.get("angle", "degree") \
                .startswith("deg") else 1.0
            if weighted and (n.multi("kix") or n.multi("kox")):
                try:
                    c.keyTangent(obj, attribute=attr, weightedTangents=True)
                except Exception as ex:
                    self.warn(f"keyTangent -wt {obj}.{attr}: {ex}")
            for name_x, name_y, side in (("kix", "kiy", "in"), ("kox", "koy", "out")):
                xs, ys = n.multi(name_x), n.multi(name_y)
                tt = kit if side == "in" else kot
                for i in sorted(set(xs) & set(ys)):
                    if i >= len(keys):
                        continue
                    code = int(F.num(tt[i][0])) if i in tt and tt[i] else int(F.num(n.value("tan", default=18)))
                    if code != 1:
                        continue
                    x = float(F.num(xs[i][0])) * fps
                    y = float(F.num(ys[i][0])) * conv
                    kw = {side + "Angle": math.degrees(math.atan2(y, x))}
                    if weighted:
                        kw[side + "Weight"] = math.hypot(x, y) / 3.0
                    try:
                        c.keyTangent(obj, attribute=attr, t=(keys[i][0], keys[i][0]), **kw)
                    except Exception as ex:
                        self.warn(f"keyTangent {obj}.{attr}: {ex}")

    def _fps(self):
        t = self.sc.units.get("time", "film")
        return {"game": 15.0, "film": 24.0, "pal": 25.0, "ntsc": 30.0, "show": 48.0, "palf": 50.0,
                "ntscf": 60.0}.get(t, float(t.rstrip("fps")) if t.rstrip("fps").replace(".", "").isdigit() else 24.0)

    def _long_attr(self, a):
        if a in TRANSFORM_LONG:
            return TRANSFORM_LONG[a]
        if len(a) == 2 and a[0] in "trs" and a[1] in "xyz":
            return TRANSFORM_LONG[a[0]] + a[1].upper()
        return a

    # --- connections ----------------------------------------------------------------------------------------------
    def connections(self):
        """Connections between two scene objects' attributes (driven channels, connectAttr in a rig)."""
        c = self.cmds
        for src, dst, _f in self.sc.connections:
            sn, sa = _plug(src)
            dn, da = _plug(dst)
            snode, dnode = self.sc.node(sn), self.sc.node(dn)
            if snode is None or dnode is None:
                continue
            if snode.name not in self.made or dnode.name not in self.made:
                continue
            if "[" in sa or "[" in da or sa in ("iog", "msg", "wm", "pm", "s", "do", "di") or da in ("is", "do"):
                continue
            if snode.type == "joint" and dnode.type == "joint" and sa in ("s", "scale") and da in ("is",):
                continue
            try:
                c.connectAttr(f"{self.made[sn]}.{self._long_attr(sa)}", f"{self.made[dn]}.{self._long_attr(da)}",
                              force=True)
            except Exception as ex:
                self.warn(f"connectAttr {src} {dst}: {ex}")

    # --- scene ----------------------------------------------------------------------------------------------------
    def scene_settings(self):
        c = self.cmds
        for n in self.sc.order:
            if n.type == "script" and n.name == "sceneConfigurationScriptNode":
                text = n.value("b", "before")
                if isinstance(text, str) and text.strip().startswith("playbackOptions"):
                    try:
                        from . import interp, commands
                        it = interp.Interpreter(commands=commands.ShimCommands(shim=c))
                        it.run(text)
                    except Exception as ex:
                        self.warn(f"sceneConfigurationScriptNode: {ex}")
        t = self.sc.defaults.get(":time1")
        if t is not None:
            v = t.value("o", "outTime")
            if isinstance(v, (int, float)):
                try:
                    c.currentTime(float(v))
                except Exception:
                    pass


def _copy_uv_set(b, obj, node):
    src = node.value("uvs", "uvSetName")
    b.cmds.polyUVSet(obj, copy=True, uvSet=src if isinstance(src, str) and src else "map1",
                     newUVSet=str(node.value("uv2", "uvSetName2") or "uvSet1"))


def _planar(b, obj, node):
    """polyPlanarProj: the projection's rotation as Maya's -md (x / y / z / camera-less best plane) when it is an
    axis, else the node's centre / rotation / scale."""
    b.use_uv_set(obj, node)
    kw = b.node_flags("polyPlanarProjection", node)
    kw.pop("uvs", None)
    ro = node.value("ro", "rotate")
    axes = {(-90, 0, 0): "y", (0, 0, 0): "z", (0, 90, 0): "x", (90, 0, 0): "y", (0, -90, 0): "x"}
    if isinstance(ro, list):
        key = tuple(int(round(float(v))) for v in ro)
        if key in axes:
            for k in ("ro", "pc", "ps"):
                kw.pop(k, None)
            kw["md"] = axes[key]
    comps = F.component_list(node.get("ics", "inputComponents").values) if node.get("ics", "inputComponents") else []
    args = [f"{obj}.{cmp}" for cmp in comps] or [obj]
    b._call("polyPlanarProjection", args, kw)


SPECIAL = {"copyUVSet": _copy_uv_set, "polyPlanarProj": _planar}


def build(scene, cmds=None, report=None):
    if cmds is None:
        from ..command_line import cmds_shim as cmds
    return Builder(scene, cmds, report).build()
