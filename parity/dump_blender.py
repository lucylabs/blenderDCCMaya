"""Dump the current Blender scene to the parity JSON schema (see dump_maya.py), in Maya axes, Maya units, degrees.

Ground truth comes from Blender data (matrix_world, evaluated meshes, F-curves) converted with the fixed Y-up change
of basis (Maya = C^-1 Blender, C = +90 deg about X) and the scene's Maya unit (``cmds_shim.linear_factor``). The
Channel Box numbers (translate / rotate / scale / rotateOrder / visibility / jointOrient / shape attributes) and the
pivot are read through the kit's own ``getAttr`` / ``xform``: they are what an artist sees, so they are compared too.
"""

import math
from importlib import import_module

import bpy
from mathutils import Matrix, Vector

import common

MODULE = "bl_ext.user_default.allset"
C = Matrix.Rotation(math.pi / 2, 4, 'X')
C_INV = C.inverted()


def _mod(name):
    return import_module(MODULE + "." + name)


def _k():
    return _mod("command_line.cmds_shim").linear_factor()


def _flat(m_blender):
    """Maya flat matrix (row-major, translation in the last row) of a Blender world matrix."""
    k = _k()
    m = C_INV @ m_blender @ C
    return [m[i][j] / k if (i < 3 and j == 3) else m[i][j] for j in range(4) for i in range(4)]


def _pt(p_world):
    k = _k()
    q = C_INV @ Vector(p_world)
    return [q.x / k, q.y / k, q.z / k]


def _get(cmds, plug):
    try:
        return common.jsonable(cmds.getAttr(plug))
    except Exception as ex:      # the kit's getAttr can't read it
        return "error: %s" % ex


def _vec3(v):
    if isinstance(v, list) and len(v) == 1 and isinstance(v[0], list):
        return v[0]
    return v


def _node_type(cmds, ob):
    """The kit's nodeType of a transform (an IK handle / effector empty: 'ikHandle' / 'ikEffector')."""
    try:
        t = cmds.nodeType(ob.name)
    except Exception:
        return "transform"
    return t if isinstance(t, str) and t else "transform"


def _object_entry(cmds, ob):
    shim = _mod("command_line.cmds_shim")
    shape = shim.shape_of(ob)
    par = ob.parent
    parent = None
    if par is not None:
        parent = ob.parent_bone if (par.type == 'ARMATURE' and ob.parent_type == 'BONE') else par.name
        if ob.get("allset_shape_type") in ("positionMarker", "dropoffLocator"):
            parent = shim.shape_of(par) or parent      # Maya parents a positionMarker under the curve shape
    ro = _get(cmds, ob.name + ".rotateOrder")
    d = {
        "path": ob.name,
        "parent": parent,
        "type": _node_type(cmds, ob),
        "shape": shape,
        "shape_type": shim.shape_type(ob),
        "translate": _vec3(_get(cmds, ob.name + ".translate")),
        "rotate": _vec3(_get(cmds, ob.name + ".rotate")),
        "scale": _vec3(_get(cmds, ob.name + ".scale")),
        "rotateOrder": common.ROTATE_ORDERS[ro] if isinstance(ro, int) and 0 <= ro < 6 else ro,
        "visibility": _get(cmds, ob.name + ".visibility"),
        # Maya's worldMatrix leaves the pivot out; the kit keeps the pivot as the object origin + delta_location:
        # the kit's own Maya world matrix (cmds_shim.maya_world) is the comparable one
        "world_matrix": _flat(shim.maya_world(ob)),
        "rotate_pivot_ws": _rp(cmds, ob.name),
        "blender": {"name": ob.name, "type": ob.type, "rotation_mode": ob.rotation_mode,
                    "location": list(ob.location), "delta_location": list(ob.delta_location),
                    "matrix_world_maya_axes": _flat(ob.matrix_world),
                    "parent_inverse_identity": ob.matrix_parent_inverse == Matrix.Identity(4)},
    }
    attrs = common.SHAPE_ATTRS.get(d["shape_type"])
    if attrs:
        sa = {a: _vec3(_get(cmds, "%s.%s" % (shape, a))) for a in attrs}
        missing = [a for a, v in sa.items() if isinstance(v, str) and v.startswith("error")]
        if missing:
            d["getattr_unsupported"] = missing
            fallback = _shape_attrs_from_data(ob)
            for a in missing:
                if a in fallback:
                    sa[a] = fallback[a]
        d["shape_attrs"] = sa
    return d


_FILM_FIT = {'AUTO': 0, 'HORIZONTAL': 1, 'VERTICAL': 2}     # Maya filmFit: 0 Fill, 1 Horizontal, 2 Vertical, 3 Overscan


def _shape_attrs_from_data(ob):
    """Shape attributes read from Blender data when the kit's getAttr can't (camera only)."""
    if ob.type != 'CAMERA':
        return {}
    cam, k = ob.data, _k()
    return {"focalLength": cam.lens, "horizontalFilmAperture": cam.sensor_width / 25.4,
            "verticalFilmAperture": cam.sensor_height / 25.4, "nearClipPlane": cam.clip_start / k,
            "farClipPlane": cam.clip_end / k, "orthographic": cam.type == 'ORTHO',
            "orthographicWidth": cam.ortho_scale / k, "fStop": cam.dof.aperture_fstop,
            "focusDistance": cam.dof.focus_distance / k, "lensSqueezeRatio": 1.0,
            "filmFit": _FILM_FIT.get(cam.sensor_fit)}


def _rp(cmds, name):
    try:
        return common.jsonable(cmds.xform(name, q=True, ws=True, rp=True))
    except Exception as ex:
        return "error: %s" % ex


def _joint_entries(cmds, arm):
    rc = _mod("command_line.cmds_rig_common")
    out = {}
    for bone in arm.data.bones:
        n = bone.name
        parent = bone.parent.name if bone.parent else (arm.parent.name if arm.parent else None)
        wm = rc.joint_world(arm, bone)
        out[n] = {
            "path": n, "parent": parent, "type": "joint", "shape": None, "shape_type": None,
            "translate": _vec3(_get(cmds, n + ".translate")),
            "rotate": _vec3(_get(cmds, n + ".rotate")),
            "scale": _vec3(_get(cmds, n + ".scale")),
            "rotateOrder": "xyz",
            "visibility": _get(cmds, n + ".visibility"),
            "world_matrix": _flat(wm),
            "rotate_pivot_ws": _pt(wm.translation),
            "joint": {"world_position": _pt(wm.translation),
                      "jointOrient": _vec3(_get(cmds, n + ".jointOrient")),
                      "radius": _get(cmds, n + ".radius")},
            "blender": {"armature": arm.name},
        }
    return out


def _crease_sharpness(c):
    """Blender edge crease (0..1) as an OpenSubdiv / Maya crease sharpness (Blender's crease_to_sharpness)."""
    return c * c * 10.0


def _mesh_extras(ob, me, mw, d, extras):
    if "normals" in extras:
        nm = C_INV.to_3x3() @ mw.to_3x3().inverted_safe().transposed()
        cn = me.corner_normals
        d["face_normals"] = [[list((nm @ Vector(cn[li].vector)).normalized()) for li in p.loop_indices]
                             for p in me.polygons]
    if "creases" in extras:
        cr = {}
        att = me.attributes.get("crease_edge")
        if att is not None:
            for e, v in zip(me.edges, att.data):
                if v.value > 0:
                    a, b = sorted(e.vertices)
                    cr["%d-%d" % (a, b)] = _crease_sharpness(v.value)
        d["creases"] = cr
    if "skin" in extras:
        arm = None
        for md in ob.modifiers:
            if md.type == 'ARMATURE' and md.object is not None:
                arm = md.object
                break
        if arm is None:
            d["skin"] = None
        else:
            bones = [b.name for b in arm.data.bones]
            gi = {g.index: g.name for g in ob.vertex_groups if g.name in bones}
            # weights from the original mesh (same vertex ids as the evaluated one for a deform-only stack)
            weights = []
            for v in ob.data.vertices:
                weights.append({gi[g.group]: float(g.weight) for g in v.groups
                                if g.group in gi and abs(g.weight) > 1e-6})
            d["skin"] = {"influences": [gi[i] for i in sorted(gi)], "weights": weights,
                         "blender": {"armature": arm.name}}
    if "blendshape" in extras:
        keys = ob.data.shape_keys
        bs = _mod("operators.blend_shapes_227")       # in-between / combination helper keys are not targets
        d["blendshape"] = {} if keys is None else {kb.name: float(kb.value) for kb in keys.key_blocks
                                                   if kb != keys.reference_key and not bs.is_helper(keys, kb.name)}


def _mesh(ob, extras=()):
    # Maya's shape is the cage: the kit's Smooth Mesh Preview (a display-only Subsurf) is left out, as in polyEvaluate
    hist = _mod("operators.history")
    hidden = [md for md in ob.modifiers if md.show_viewport and hist.is_preview(md)]
    for md in hidden:
        md.show_viewport = False
    if hidden:
        bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    for md in hidden:
        md.show_viewport = True
    try:
        mw = ob.matrix_world
        d = {
            "transform": ob.name,
            "vertices": len(me.vertices),
            "edges": len(me.edges),
            "faces": len(me.polygons),
            "points": [_pt(mw @ v.co) for v in me.vertices],
            "face_vertices": [list(p.vertices) for p in me.polygons],
            "edge_vertices": [list(e.vertices) for e in me.edges],
            "uv_sets": [uv.name for uv in me.uv_layers],
        }
        layer = me.uv_layers.active
        d["uv_set"] = layer.name if layer else None
        if layer is None:
            d["uv_count"], d["uvs"], d["face_uvs"] = 0, [], [None] * len(me.polygons)
        else:
            data = layer.uv
            seen, uvs = {}, []
            face_uvs = []
            gone = _mod("operators.uv_modify").unmapped_faces(me, layer)     # polyMapDel: faces without UVs
            for p in me.polygons:
                if p.index in gone:
                    face_uvs.append(None)
                    continue
                corners = []
                for li in p.loop_indices:
                    u, v = data[li].vector
                    corners.append([u, v])
                    key = (me.loops[li].vertex_index, round(u, 5), round(v, 5))
                    if key not in seen:
                        seen[key] = len(uvs)
                        uvs.append([u, v])
                face_uvs.append(corners)
            # Blender keeps UVs per face corner; Maya shares UV ids. Count = distinct (vertex, uv) pairs.
            d["uv_count"] = len(uvs)
            d["uvs"] = uvs
            d["face_uvs"] = face_uvs
        _mesh_extras(ob, me, mw, d, extras)
        return d
    finally:
        ev.to_mesh_clear()


def _form(cyclic, pts):
    if cyclic:
        return "periodic"
    return "closed" if len(pts) > 1 and max(abs(a - b) for a, b in zip(pts[0], pts[-1])) < 1e-6 else "open"


def _kit_form(first, last, periodic):
    if periodic:
        return "periodic"
    return "closed" if all(max(abs(x - y) for x, y in zip(p, q)) < 1e-6 for p, q in zip(first, last)) else "open"


def _kit_nurbs(ob, index):
    """Degree / spans / form / CVs from the kit's own Maya reading of the spline (curves_maya.maya_curve: the Maya
    knots and CVs the kit recorded for a Bezier-decomposed or re-ranged curve; surfaces_maya.read_surface for a
    surface, Bezier-decomposed directions included), or None when the kit has no reader."""
    try:
        if ob.type == 'SURFACE':
            if index:
                return None
            s = _mod("operators.surfaces_maya").read_surface(ob)          # world space, cvs[u][v]
            nu, nv = len(s.cvs), len(s.cvs[0])
            ku = nu - (s.degree_u if s.periodic_u else 0)
            kv = nv - (s.degree_v if s.periodic_v else 0)
            fu = _kit_form(s.cvs[0], s.cvs[-1], s.periodic_u)
            fv = _kit_form([r[0] for r in s.cvs], [r[-1] for r in s.cvs], s.periodic_v)
            return {"degree": [s.degree_u, s.degree_v], "spans": [nu - s.degree_u, nv - s.degree_v],
                    "form": [fu, fv], "cv_counts": [ku, kv],
                    "cvs": [_pt(s.cvs[u][v]) for u in range(ku) for v in range(kv)]}
        cmaya = _mod("operators.curves_maya")
        if not hasattr(cmaya, "maya_curve"):
            return None
        c = cmaya.maya_curve(ob, world=True, index=index)
        n = len(c.cvs) - (c.degree if c.periodic else 0)
        return {"degree": [c.degree], "spans": [len(c.cvs) - c.degree],
                "form": ["periodic" if c.periodic else "closed" if getattr(c, "closed", False) else "open"],
                "cv_counts": [n],
                "cvs": [_pt(p) for p in c.cvs[:n]]}
    except Exception:
        return None


def _nurbs(ob):
    """Opt-in "nurbs" (see dump_maya._nurbs): {shape: {...}} for a curve / surface object, one entry per spline
    (a second spline is keyed "<shape>#<i>")."""
    mw = ob.matrix_world
    shape = _mod("command_line.cmds_shim").shape_of(ob) or ob.name
    out = {}
    for i, sp in enumerate(ob.data.splines):
        key = shape if i == 0 else "%s#%d" % (shape, i)
        d = {"transform": ob.name, "type": "nurbsSurface" if ob.type == 'SURFACE' else "nurbsCurve",
             "blender": {"spline_type": sp.type, "use_endpoint_u": sp.use_endpoint_u,
                         "use_bezier_u": sp.use_bezier_u}}
        kit = _kit_nurbs(ob, i)
        if kit is not None:
            d.update(kit)
        elif sp.type == 'BEZIER':
            bp = sp.bezier_points
            pts = []
            for j, b in enumerate(bp):
                if j > 0 or sp.use_cyclic_u:
                    pts.append(_pt(mw @ b.handle_left))
                pts.append(_pt(mw @ b.co))
                if j < len(bp) - 1 or sp.use_cyclic_u:
                    pts.append(_pt(mw @ b.handle_right))
            n = len(pts)
            d.update(degree=[3], spans=[len(bp) if sp.use_cyclic_u else len(bp) - 1],
                     form=[_form(sp.use_cyclic_u, pts)], cv_counts=[n], cvs=pts)
        elif ob.type == 'SURFACE':
            pu, pv = sp.point_count_u, sp.point_count_v
            pts = [_pt(mw @ Vector(p.co[:3])) for p in sp.points]
            grid = [pts[v * pu + u] for u in range(pu) for v in range(pv)]
            du, dv = sp.order_u - 1, sp.order_v - 1
            fu = "periodic" if sp.use_cyclic_u else "open"
            fv = "periodic" if sp.use_cyclic_v else "open"
            d.update(degree=[du, dv], spans=[pu if sp.use_cyclic_u else pu - du, pv if sp.use_cyclic_v else pv - dv],
                     form=[fu, fv], cv_counts=[pu, pv], cvs=grid)
        else:
            pts = [_pt(mw @ Vector(p.co[:3])) for p in sp.points]
            deg = 1 if sp.type == 'POLY' else sp.order_u - 1
            n = len(pts)
            d.update(degree=[deg], spans=[n if sp.use_cyclic_u else n - deg], form=[_form(sp.use_cyclic_u, pts)],
                     cv_counts=[n], cvs=pts)
        out[key] = d
    return out


def _unloaded_reference_objects():
    """Names of the objects of the kit's unloaded references (operators/references.py)."""
    refs = _mod("operators.references")
    return {ob.name for r in refs.references() if not refs.is_loaded(r) for ob in r.all_objects}


def _creation_node(name):
    """Is ``name`` a kit creation node (polyCube1 ...)?"""
    ph = _mod("operators.prim_history")
    for ob in bpy.context.scene.objects:
        node = ph.node_dict(ph.owner_of(ob))
        if node is not None and node.get("name") == name:
            return True
    return False


def _intermediate_owner(name):
    """The deformed object of the kit's displayed intermediate object ``name`` (``<shape>Orig``), else ``name``."""
    ob = bpy.data.objects.get(name)
    owner = ob.get("allset_intermediate_of") if ob is not None else None
    return owner.name if isinstance(owner, bpy.types.Object) else name


def _type_of(cmds, name):
    try:
        return cmds.nodeType(name)
    except Exception:
        return None


def _is_node(cmds, name):
    """A non-DAG node the shim knows (joints are DAG: the pose-mode branch below lists them)."""
    try:
        t = cmds.nodeType(name)
    except Exception:
        return False
    return bool(t) and t != "joint"


def _history(ob):
    try:
        rmb = _mod("marking.rmb_nodes")
        # a constraint node is a DAG node in Maya (a child of its object): dump_maya leaves DAG nodes out
        nodes = getattr(rmb, "history_nodes", rmb.input_nodes)(ob)     # INPUTS + upstream anim curves / caches
        out = [[n, t] for n, t, _o, key, *_ in nodes if not str(key).startswith("C:")]
        try:      # Maya's listHistory of a display layer member shape without history lists the layer
            lay = _mod("command_line.cmds_layers_ops").shape_layer(ob)
            if lay is not None and not out:
                out.append([lay.name, "displayLayer"])
        except ImportError:
            pass
        return out
    except Exception as ex:
        return ["error: %s" % ex]


_ATTR = {"location": ("translate", "LOC"), "rotation_euler": ("rotate", "ROT"), "scale": ("scale", "SCALE")}


def _anim(cmds, ob):
    axd = _mod("axis_display")
    compat = _mod("compat")
    out = {}
    try:
        fcs = compat.id_fcurve_collection(ob)
    except Exception:
        fcs = None
    k = _k()
    scene = bpy.context.scene
    try:
        al = _mod("operators.anim_layers")
        if al.has_layers(ob):
            # Maya: layered channels go through animBlend nodes, no curve on the attribute itself; a BaseAnimation
            # curve of an attribute no layer blends (removed from the layers by a bake) drives it directly
            others = [n for n in al.tracks(ob) if n != al.BASE]
            fcs = [fc for fc in al.layer_curves(ob, al.BASE)
                   if not any(al.is_member(ob, n, fc.data_path, fc.array_index) for n in others)]
            if not fcs:
                return out
    except Exception:
        pass
    if not fcs:
        return out
    # Maya: a character set member's curve connects to the character node, not to the attribute
    in_char = set()
    for ks in scene.keying_sets:
        for p in ks.paths:
            if p.id == ob:
                in_char.add((p.data_path, None if p.use_entire_array else p.array_index))
    for fc in fcs:
        if (fc.data_path, None) in in_char or (fc.data_path, fc.array_index) in in_char:
            continue
        if fc.mute:
            continue          # Maya: a muted channel's curve feeds a mute node, not the attribute
        if fc.data_path in _ATTR and isinstance(ob.get("allset_alembic_node"), str):
            continue          # Maya: an imported Alembic cache drives the channel (AlembicNode), no animCurve
        if fc.data_path.startswith('["allset_w_'):
            continue          # a constraint target weight: Maya keys it on the constraint node, not the transform
        if fc.data_path.startswith("rigid_body."):
            continue          # a rigidBody's active key: Maya keys the rigidBody node, not the transform
        if fc.data_path.startswith("modifiers["):
            continue          # a deformer attribute's key (bend1.curvature): Maya keys the deformer node (bend1_curvature)
        if fc.data_path.startswith('constraints["motionPath') and "allset_motion_path" in ob.keys():
            continue          # the motionPath node's uValue: Maya keys the node, not the transform
        dp = fc.data_path
        prop = dp[2:-2] if dp.startswith('["') and dp.endswith('"]') else None
        piv = _mod("maya_pivots")
        if prop is not None and piv is not None and piv.attr_of_prop(prop):
            # a keyed pivot attribute (maya_pivots: Maya axes, BU / degrees): rotatePivotX ... shearYZ
            pa = piv.attr_of_prop(prop)
            attr = ("shearXY", "shearXZ", "shearYZ")[fc.array_index] if pa == "shear" else pa + "XYZ"[fc.array_index]
            base, kind = None, ("PROPLEN" if pa in piv.LENGTHS else "PROP")
        elif prop is not None and prop.isidentifier() and not prop.startswith("allset_"):
            base, kind, attr = None, "PROP", prop        # a custom attribute (Maya: its own animCurve)
        elif dp == "hide_viewport":
            base, kind, attr = None, "HIDE", "visibility"
        elif dp not in _ATTR:
            out["%s.%s[%d]" % (ob.name, fc.data_path, fc.array_index)] = {"unmapped": True}
            continue
        else:
            base, kind = _ATTR[fc.data_path]
            mi, sign = axd.maya_index(kind, fc.array_index)
            attr = base + "XYZ"[mi]

        def conv(v):
            if kind == "HIDE":
                return 0.0 if v >= 0.5 else 1.0
            if kind == "PROP":
                return v
            if kind == "PROPLEN":
                return v / k
            if kind == "LOC":
                return v * sign / k
            if kind == "ROT":
                return math.degrees(v) * sign
            return v

        times = [kp.co[0] for kp in fc.keyframe_points]
        values = [conv(kp.co[1]) for kp in fc.keyframe_points]
        samples = {}
        if times:
            lo, hi = int(min(times)), int(max(times))
            step = max(1, (hi - lo) // 50)
            frame, sub = scene.frame_current, scene.frame_subframe
            for f in range(lo, hi + 1, step):
                samples[str(f)] = conv(fc.evaluate(f))
            scene.frame_set(frame, subframe=sub)
        out["%s.%s" % (ob.name, attr)] = {
            "times": times, "values": values, "samples": samples,
            "tangents_in": [kp.handle_left_type.lower() for kp in fc.keyframe_points],
            "tangents_out": [kp.handle_right_type.lower() for kp in fc.keyframe_points],
            "interpolation": [kp.interpolation.lower() for kp in fc.keyframe_points]}
    return out


_CONSTRAINT_TYPES = {'COPY_TRANSFORMS': "parentConstraint", 'CHILD_OF': "parentConstraint",
                     'COPY_LOCATION': "pointConstraint", 'COPY_ROTATION': "orientConstraint",
                     'COPY_SCALE': "scaleConstraint", 'TRACK_TO': "aimConstraint", 'DAMPED_TRACK': "aimConstraint",
                     'ARMATURE': "parentConstraint"}


def _kit_part(c):
    """Blender constraints that are part of a kit node, not a Maya constraint node: a skin's follow (skin_follow),
    an Object up aim's Locked Track (rig_tools), an IK handle's IK constraint and the RP solver's rotations."""
    if c.type == 'PIVOT' and c.name == "allset_pivot":
        return True          # separate pivots (maya_pivots): the rotatePivot / scalePivot term of the transform
    if c.type in ('IK', 'SPLINE_IK') or c.name.startswith("Maya IK RP") or c.name == "Maya IK Spline handle":
        return True          # a Spline IK handle: its constraint and the handle's Child Of the end joint
    if c.type == 'FOLLOW_PATH' and "allset_motion_path" in c.id_data.keys():
        return True          # the kit's motionPath node (operators/motion_path_228): not a Maya constraint
    if c.type == 'CHILD_OF' and c.name.startswith("Skin Follow"):
        return True
    t0 = getattr(c, "target", None)
    if c.type == 'COPY_TRANSFORMS' and t0 is not None and "allset_pin" in t0.keys():
        return True          # a uvPin / proximityPin node (operators/pin_create): Maya drives offsetParentMatrix
    node = c.id_data.get("allset_closest_point_node") if hasattr(c.id_data, "get") else None
    if isinstance(node, str) and c.name.startswith(node):
        return True          # Constrain > Closest Point: Maya's closestPointOnMesh node, not a constraint
    t = getattr(c, "target", None)
    if c.type in ('TRACK_TO', 'LOCKED_TRACK') and t is not None and t.parent is not None \
            and _RIG_GROUP in t.parent.keys():
        return True          # a Camera and Aim rig: its group is Maya's lookAt node (dump below)
    return c.type == 'LOCKED_TRACK' and c.name.endswith(" up") and t is not None and "allset_aim_up" in t.keys()


# operators/create.py _aim_rig (ui/camera_aim_lines.mark): the group of a Camera and Aim rig = Maya's lookAt node
_RIG_GROUP = "allset_display_connector"


def _constraints(ob):
    # a kit multi-target node (operators/constrain_multi: one Blender constraint per target and channel group, an
    # Interp Type blend) is one Maya node: listed once, by its head, with the group's Maya type
    multi, interp = _mod("operators.constrain_multi"), _mod("operators.constrain_interp")
    # the cmds shim's node registry (command_line/cmds_rig_common.NODES): {Blender constraint / group: (node, type)}
    reg = ob.get("allset_cmds_nodes")
    shim = {}
    for node, entry in (reg.to_dict().items() if hasattr(reg, "to_dict") else ()):
        for cname in (list(entry.get("targets", {})) + ([entry["group"]] if entry.get("group") else [])
                      + list(entry.get("limits", []))):
            shim[cname] = (node, entry["type"])
    out, seen = [], set()
    for c in ob.constraints:
        if _kit_part(c) or interp.is_blend(c):
            continue
        mb = multi.member(c, ob)
        hit = shim.get(mb.group if mb is not None else c.name)
        if hit is not None:
            if hit[0] not in seen:
                seen.add(hit[0])
                out.append({"name": hit[0], "type": hit[1], "owner": ob.name, "blender_type": c.type})
            continue
        if multi.member(c, ob) is not None:
            if not multi.is_head(c, ob):
                continue
            mb = multi.member(c, ob)
            out.append({"name": "%s_%s" % (ob.name, mb.group), "type": multi.group_type(c, ob), "owner": ob.name,
                        "blender_type": c.type})
            continue
        out.append({"name": c.name, "type": _CONSTRAINT_TYPES.get(c.type, c.type), "owner": ob.name,
                    "blender_type": c.type})
    return out


_BONE_PATH = {"location": "translate", "rotation_euler": "rotate", "rotation_quaternion": "rotate",
              "rotation_axis_angle": "rotate", "scale": "scale", '["allset_preferred_angle"]': "preferredAngle"}


def _joint_anim(cmds, arm):
    """Opt-in "joint_anim": a joint's animated channels (F-curves on its pose bone) as Maya channels, read through the
    kit's ``getAttr`` at the key times and in-between frames (frame_set; the kit's ``getAttr -time`` doesn't evaluate
    joints; pose bone F-curves are not Maya channels 1:1)."""
    compat = _mod("compat")
    try:
        fcs = compat.id_fcurve_collection(arm)
    except Exception:
        fcs = None
    out = {}
    if not fcs:
        return out
    chans, keyed = {}, {}
    for fc in fcs:
        dp = fc.data_path
        if not dp.startswith('pose.bones["'):
            continue
        bone = dp.split('"')[1]
        prop = '["allset_preferred_angle"]' if dp.endswith('["allset_preferred_angle"]') else dp.rsplit(".", 1)[-1]
        if prop not in _BONE_PATH:
            continue
        times = chans.setdefault((bone, _BONE_PATH[prop]), set())
        times.update(kp.co[0] for kp in fc.keyframe_points)
        keyed.setdefault((bone, _BONE_PATH[prop]), set()).add(fc.array_index)
    scene = bpy.context.scene
    frame, sub = scene.frame_current, scene.frame_subframe
    for (bone, base), times in sorted(chans.items()):
        times = sorted(times)
        lo, hi = int(min(times)), int(max(times))
        step = max(1, (hi - lo) // 50)
        # some components keyed (a shim setKeyframe of one channel): only the Maya channels that move are keyed
        partial = len(keyed.get((bone, base), ())) < 3
        for ax in "XYZ":
            attr = "%s.%s%s" % (bone, base, ax)
            def at(t):
                scene.frame_set(int(t), subframe=float(t) - int(t))
                return float(cmds.getAttr(attr))
            try:
                values = [at(t) for t in times]
                samples = {str(f): at(f) for f in range(lo, hi + 1, step)}
            except Exception as ex:
                out[attr] = {"times": times, "values": [], "samples": {}, "error": str(ex)}
                continue
            if partial and max(samples.values()) - min(samples.values()) < 1e-3:
                continue
            out[attr] = {"times": times, "values": values, "samples": samples, "sampled": True}
    scene.frame_set(frame, subframe=sub)
    return out


def _material_color(mat):
    # like dump_maya: baseColor, else color, else outColor. A kit Maya type with neither colour attribute
    # (rampShader's color is a multi, useBackground, layeredShader) reads outColor: 0 unrendered, like Maya's
    try:                    # an Arnold shader (tag arnold): its attributes through the kit's getAttr, like Maya's
        ai = _mod("command_line.cmds_arnold_ops")
        node = ai.find(mat.name)
        if node is not None:
            cmds = _mod("command_line.cmds_shim")
            for a in ("baseColor", "color", "outColor"):
                if ai.ref(node, a) is not None:
                    return list(cmds.getAttr(mat.name + "." + a)[0])
    except Exception:
        pass
    try:
        mo = _mod("command_line.cmds_material_ops")
        table = mo._table(mat)
    except Exception:
        table = None
    if table is not None and not any(table.get(a, ("",))[0] == mo._C for a in ("baseColor", "color")):
        return list(mo.value(mat, "outColor")[0]) if "outColor" in table else [0.0, 0.0, 0.0]
    if mat.use_nodes and mat.node_tree is not None:
        for n in mat.node_tree.nodes:
            if n.type == 'BSDF_PRINCIPLED':
                return list(n.inputs["Base Color"].default_value[:3])
    return list(mat.diffuse_color[:3])


def _materials(ob):
    """Opt-in "materials": the material of every face (slot of the face's material index) and each one's colour."""
    names = [s.material.name if s.material else None for s in ob.material_slots]
    faces = [names[p.material_index] if p.material_index < len(names) else None for p in ob.data.polygons] \
        if names else [None] * len(ob.data.polygons)
    mats = {s.material.name: s.material for s in ob.material_slots if s.material}
    return {"faces": faces, "colors": {n: _material_color(m) for n, m in mats.items()}}


def _layers_sets(cmds):
    """Opt-in "layers": the kit's display layers (ui/display_layers.py) and sets (operators/sets.py) in the
    dump_maya schema."""
    scene = bpy.context.scene
    layers, sets_out = {}, {}
    try:
        dl = _mod("ui.display_layers")
        lj = _mod("ui.layer_joints")
        types = [t[0] for t in dl.TYPES]
        for coll in dl.layers(scene):
            pg = coll.allset_layer
            mem = [o.name for o in coll.objects] + [j for names in lj.members(coll, scene).values() for j in names]
            layers[coll.name] = {"members": sorted(mem), "visibility": bool(pg.visible),
                                 "displayType": types.index(pg.display_type),
                                 "hideOnPlayback": not pg.playback}
    except Exception as ex:
        layers = {"error": str(ex)}
    try:
        ks = _mod("operators.sets")
        for coll in ks.all_sets():
            sets_out[coll.name] = {"members": sorted(cmds.sets(coll.name, q=True) or [])}
    except Exception as ex:
        sets_out = {"error": str(ex)}
    return {"display_layers": layers, "sets": sets_out}


def dump(cmds, extras=()):
    shim = _mod("command_line.cmds_shim")
    vl = bpy.context.view_layer
    vl.update()
    # selection first (mode changes below may change it)
    try:
        selection = common.jsonable(cmds.ls(sl=True))
    except Exception as ex:
        selection = ["error: %s" % ex]
    objs = [o.name for o in shim._selection()]
    # Maya's ls -sl -objectsOnly also lists selected non-DAG nodes (a material / texture / utility shadingNode
    # selected) and objects Blender can't keep selected (templated / Reference drawing override: the kit keeps them)
    tagged = {g.name for g in bpy.data.node_groups if g.get("allset_shading_node")}
    objs += [s for s in selection if isinstance(s, str) and "." not in s and "[" not in s and s not in objs
             and (bpy.data.materials.get(s) is not None or s in tagged or bpy.data.objects.get(s) is not None)]
    # a displayed intermediate object (Deform > Display Intermediate Objects: the kit's <shape>Orig child) is a shape
    # of the deformed transform in Maya: ls -sl -objectsOnly gives that transform
    objs = list(dict.fromkeys(_intermediate_owner(n) for n in objs))
    # a selected plug of a non-DAG node (select bs.t0: a blendShape target weight): Maya's ls -sl -objectsOnly
    # gives the node
    objs += list(dict.fromkeys(
        s.partition(".")[0] for s in selection if isinstance(s, str) and "." in s and "[" not in s
        and bpy.data.objects.get(s.partition(".")[0]) is None and s.partition(".")[0] not in objs
        and _is_node(cmds, s.partition(".")[0])))
    # a command that selects a node with no Blender object (deltaMush1, tension1, jiggle1Cache): the shim's ls -sl
    # is the selection (the deformed object stays selected in Blender)
    plain = [s for s in selection if isinstance(s, str) and "." not in s and "[" not in s]

    def shape_owner(s):
        """The transform of a selected shape (select box0Shape, hyperShade -objects), like Maya's dump."""
        try:
            ob = shim._object(s.rsplit("|", 1)[-1])
        except Exception:
            return None
        return ob.name if shim.shape_of(ob) == s.rsplit("|", 1)[-1] else None
    if plain and not any(bpy.data.objects.get(s.rsplit("|", 1)[-1]) is not None or bpy.data.materials.get(s)
                         is not None or s in tagged or shape_owner(s) for s in plain) and \
            all(_is_node(cmds, s) for s in plain):
        # components selected beside the node (SmartExtrude: box.f[1] polySmartExtrude1): their objects stay, in
        # the selection's order, like Maya's ls -sl -objectsOnly
        ordered = []
        for s in selection:
            name = s.split(".")[0] if isinstance(s, str) and "." in s and s.split(".")[0] in objs else s
            if isinstance(name, str) and name not in ordered and (name in plain or name in objs):
                ordered.append(name)
        objs = ordered
    elif plain and objs:
        # select -all also selects the creation nodes (polyCube1 ...): Maya's ls -sl -objectsOnly lists them, in
        # the selection's order
        # ... and so do the kit's non-DAG nodes a command left selected beside objects (Rivet: uvPin1 pinOutput)
        nodes_mod = _mod("command_line.cmds_nodes")
        kept = set(nodes_mod.extra_selection()) if hasattr(nodes_mod, "extra_selection") else set()
        hist = [s for s in plain if s not in objs and bpy.data.objects.get(s.rsplit("|", 1)[-1]) is None
                and bpy.data.materials.get(s) is None and s not in tagged and _is_node(cmds, s)
                and (_creation_node(s) or s in kept)]
        if hist:
            objs = [s for s in plain if s in hist or s in objs] + [o for o in objs if o not in plain]
    active = vl.objects.active
    if active is not None and active.mode != 'OBJECT':
        mode = active.mode
        if active.type == 'ARMATURE' and mode == 'POSE':
            # selected joints are the Maya selection
            cb = _mod("command_line.cmds_rig_common")._cb()
            objs = [o for o in objs if o != active.name] + [pb.name for pb in active.pose.bones
                                                            if cb.bone_selected(pb)]
        else:
            if mode == 'EDIT' and selection == []:
                # Maya's component mode: the objects are hilited, not selected (ls -sl -objectsOnly: nothing
                # while no component is picked, parity 2495)
                objs = []
            # joints picked beside components (Skin > Move Weights to Influences: the vertices, then the joints):
            # Maya's ls -sl -objectsOnly lists them after the meshes, in the selection's order (parity 2667)
            objs += [s for s in plain if s not in objs and _type_of(cmds, s) == "joint"]
            bpy.ops.object.mode_set(mode='OBJECT')
    # the kit's ls -sl lists them in Maya's selection order (joints among objects: Select All by Type > Transforms;
    # pieces before their curve: Curves > Cut): keep it, like Maya's ls -sl -objectsOnly
    pos = {s: i for i, s in enumerate(selection) if isinstance(s, str)}
    if objs and all(o in pos for o in objs):
        objs.sort(key=pos.get)
    data = {"transforms": {}, "meshes": {}, "history": {}, "anim": {}, "extra_objects": [], "constraints": []}
    unloaded = _unloaded_reference_objects()
    for ob in bpy.context.scene.objects:
        if ob.name in common.STARTUP_CAMERAS or ob.name in unloaded:
            continue          # (an unloaded reference's objects: Maya has no such nodes)
        if getattr(shim, "internal", None) is not None and shim.internal(ob):
            continue          # a kit helper with no Maya node (an RP handle's pole target ...)
        data["constraints"].extend(_constraints(ob))
        if isinstance(ob.get("allset_pv_node"), str):     # the kit's poleVectorConstraint node on an IK handle
            data["constraints"].append({"name": ob["allset_pv_node"], "type": "poleVectorConstraint",
                                        "owner": ob.name})
        if _intermediate_owner(ob.name) != ob.name:
            continue          # the kit's displayed <shape>Orig: a shape of its deformed transform in Maya
        if ob.type == 'EMPTY' and _RIG_GROUP in ob.keys():
            data["constraints"].append({"name": ob.name, "type": "lookAt", "owner": None})
            continue
        if ob.type == 'ARMATURE':
            for pb in ob.pose.bones:
                for c in pb.constraints:
                    if _kit_part(c):
                        continue
                    data["constraints"].append({"name": c.name, "type": _CONSTRAINT_TYPES.get(c.type, c.type),
                                                "owner": pb.name, "blender_type": c.type})
            data["transforms"].update(_joint_entries(cmds, ob))
            data["extra_objects"].append({"name": ob.name, "type": ob.type,
                                          "note": "skeleton object (joints dumped as transforms)"})
            continue
        d = _object_entry(cmds, ob)
        if ob.get("allset_bool_input"):
            # a kit Boolean's hidden input mesh: Maya's shapeless transformN holding the intermediate shape
            d["shape"] = d["shape_type"] = None
        data["transforms"][ob.name] = d
        data["anim"].update(_anim(cmds, ob))
        if ob.type == 'MESH' and d["shape"]:
            data["meshes"][d["shape"]] = _mesh(ob, extras)
            data["history"][d["shape"]] = _history(ob)
        if "nurbs" in extras and ob.type in ('CURVE', 'SURFACE'):
            data.setdefault("nurbs", {}).update(_nurbs(ob))
    if "joint_anim" in extras:
        for ob in bpy.context.scene.objects:
            if ob.type == 'ARMATURE':
                data["anim"].update(_joint_anim(cmds, ob))
    if "materials" in extras:
        data["materials"] = {shim.shape_of(ob): _materials(ob) for ob in bpy.context.scene.objects
                             if ob.type == 'MESH' and ob.name not in common.STARTUP_CAMERAS}
    if "layers" in extras:
        data.update(_layers_sets(cmds))
    import mash_dump                # opt-in MASH per-point output ("mash" / "mash@frames")
    if mash_dump.wanted(extras):
        data["mash"] = mash_dump.dump_blender(extras)
    if "xgen" in extras:            # opt-in Interactive Groom descriptions (xgen_dump.py, tag groom)
        import xgen_dump
        try:
            data["xgen"] = xgen_dump.blender(cmds, bpy, _pt)
        except Exception as ex:
            data["xgen"] = {"error": repr(ex)}
    data["selection"] = selection
    data["selection_objects"] = objs
    us = bpy.context.scene.unit_settings
    data["scene"] = {"time": round(bpy.context.scene.frame_current + bpy.context.scene.frame_subframe, 5), "linear": us.length_unit.lower(),
                     "scale_length": us.scale_length, "maya_unit_bu": _k(),
                     "angle": us.system_rotation.lower(), "up": "y" if _mod("axis_display").on() else "z"}
    return data
