# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya ASCII writer: deformers in Maya's node form.

- skinCluster: the bind mesh as the intermediate ``<shape>Orig`` (``.io yes``), ``.wl[...].w`` sparse weights
  ("count index weight ..." per vertex, normalised), ``.pm[i]`` bind pre-matrices (the inverse of each joint's world
  matrix in the kit's rest pose), ``.gm`` the geometry matrix, ``joint.wm -> .ma[i]``, ``Orig.w -> .ip[0].ig``,
  ``.og[0] -> shape.i``.
- blendShape: the base as ``<shape>Orig``, each target's point deltas (``.it[0].itg[i].iti[6000].ipt`` pointArray and
  ``.ict`` componentList, Maya's form for a target whose mesh was deleted), weights ``.w[i]``, target names as
  aliases (``.aal``).

A mesh with both is written as Maya's deformer stack (``Stack``): Orig -> blendShape -> skinCluster -> shape (Maya's
order when the blend shape is made before the skin, the only order Blender evaluates: shape keys before modifiers).
"""

import bpy
from mathutils import Matrix

from .ma_writer import _n, _nums, _q


def _maya_matrix(flat):
    """Maya's flat matrix (row vectors, translation in the last row) -> mathutils Matrix of the same rows."""
    return Matrix([flat[0:4], flat[4:8], flat[8:12], flat[12:16]])


def _flat(m):
    return [m[i][j] for i in range(4) for j in range(4)]


class Skin:
    def __init__(self, name, joints):
        self.name, self.joints = name, joints

    def write(self, w, name, shape, ob, me, inp=None, out=None):
        c = w.c
        joints = self.joints
        nv = len(me.vertices)
        me = ob.data              # weights from the mesh's vertex groups (the evaluated copy goes on an update)
        # bind matrices: the joints in the kit's rest pose
        arm = next((md.object for md in ob.modifiers if md.type == 'ARMATURE' and md.object is not None), None)
        old = None
        if arm is not None:
            old = arm.data.pose_position
            arm.data.pose_position = 'REST'
            bpy.context.view_layer.update()
        try:
            pms = []
            for j in joints:
                wm = _maya_matrix(c.xform(j, q=True, worldSpace=True, matrix=True))
                pms.append(wm.inverted_safe())
            gm = _maya_matrix(c.xform(name, q=True, worldSpace=True, matrix=True))
        finally:
            if arm is not None and old is not None:
                arm.data.pose_position = old
                bpy.context.view_layer.update()
        groups = {g.index: joints.index(g.name) for g in ob.vertex_groups if g.name in joints}
        rows = []
        for v in me.vertices:
            pairs = [(groups[g.group], g.weight) for g in v.groups if g.group in groups and g.weight > 0]
            total = sum(wt for _i, wt in pairs)
            if total > 0:
                pairs = [(i, wt / total) for i, wt in sorted(pairs)]
            rows.append(f"{len(pairs)} " + " ".join(f"{i} {_n(wt)}" for i, wt in pairs))
        w.emit(f"createNode skinCluster -n {_q(self.name)};")
        w.emit(f'\tsetAttr -s {nv} ".wl";')
        if nv:
            w.emit(f'\tsetAttr ".wl[0:{nv - 1}].w"\n\t\t' + "\n\t\t".join(rows) + ";")
        for i, pm in enumerate(pms):
            w.emit(f'\tsetAttr ".pm[{i}]" -type "matrix" {_nums(_flat(pm), 16)};')
        w.emit(f'\tsetAttr ".gm" -type "matrix" {_nums(_flat(gm), 16)};')
        n = len(joints)
        w.emit(f'\tsetAttr -s {n} ".ma";')
        w.emit(f'\tsetAttr -s {n} ".dpf[0:{n - 1}]" ' + " ".join("4" for _ in joints) + ";")
        w.emit(f'\tsetAttr -s {n} ".lw";')
        mi = max((len([g for g in v.groups if g.group in groups and g.weight > 0]) for v in me.vertices), default=0)
        if mi:
            w.emit(f'\tsetAttr ".mi" {mi};')
        w.emit('\tsetAttr ".ucm" yes;')
        _chain(w, self.name, shape, inp, out)
        for i, j in enumerate(joints):
            w.connects.append(f'connectAttr "{j}.wm" "{self.name}.ma[{i}]";')


class Blend:
    def __init__(self, name, key):
        self.name, self.key = name, key

    def write(self, w, name, shape, ob, me, inp=None, out=None):
        key = self.key
        try:
            from ..operators import blend_shapes_227 as helper
        except Exception:
            helper = None
        targets = [kb for kb in key.key_blocks if kb != key.reference_key
                   and not (helper is not None and hasattr(helper, "is_helper") and helper.is_helper(key, kb.name))]
        conv = w._local_maya(ob)
        ref = key.reference_key
        w.emit(f"createNode blendShape -n {_q(self.name)};")
        w.emit('\taddAttr -ci true -h true -sn "aal" -ln "attributeAliasList" -dt "attributeAlias";')
        n = len(targets)
        if n:
            w.emit(f'\tsetAttr -s {n} ".w[0:{n - 1}]" '
                   + " ".join(_n(w.key_values.get(kb.name, kb.value)) for kb in targets) + ";")
        for i, kb in enumerate(targets):
            pts, comps = [], []
            for vi, (a, b) in enumerate(zip(ref.data, kb.data)):
                pa, pb = conv(a.co), conv(b.co)
                d = [pb[k] - pa[k] for k in range(3)]
                if any(abs(x) > 1e-9 for x in d):
                    pts.append(d)
                    comps.append(f"vtx[{vi}]")
            base = f".it[0].itg[{i}].iti[6000]"
            w.emit(f'\tsetAttr "{base}.ipt" -type "pointArray" {len(pts)} '
                   + " ".join(f"{_n(p[0])} {_n(p[1])} {_n(p[2])} 1" for p in pts) + " ;")
            w.emit(f'\tsetAttr "{base}.ict" -type "componentList" {len(comps)} '
                   + " ".join(_q(x) for x in comps) + ";")
        alias = []
        for i, kb in enumerate(targets):
            alias += [_q(kb.name), _q(f"weight[{i}]")]
        if alias:
            w.emit(f'\tsetAttr ".aal" -type "attributeAlias" {len(alias)} ' + " ".join(alias) + " ;")
        _chain(w, self.name, shape, inp, out)


def _chain(w, node, shape, inp=None, out=None):
    """A deformer's geometry connections: ``inp`` (default the Orig shape's world mesh) -> .ip[0].ig, .og[0] ->
    ``out`` (default the shape's .i), the Orig mesh as .orggeom[0]."""
    inp = inp or shape + "Orig.w"
    if out is None:             # the last deformer feeds the shape; the others are the next one's input
        w.connects.append(f'connectAttr "{node}.og[0]" "{shape}.i";')
    w.connects.append(f'connectAttr "{inp}" "{node}.ip[0].ig";')
    w.connects.append(f'connectAttr "{shape}Orig.o" "{node}.orggeom[0]";')


class Stack:
    """Several deformers on one mesh, first (next to Orig) to last (feeding the shape)."""
    def __init__(self, items):
        self.items = list(items)

    def write(self, w, name, shape, ob, me):
        n = len(self.items)
        for k, d in enumerate(self.items):
            inp = None if k == 0 else f"{self.items[k - 1].name}.og[0]"
            out = None if k == n - 1 else f"{self.items[k + 1].name}.ip[0].ig"
            d.write(w, name, shape, ob, me, inp, out)


def plan(w, names):
    """{transform: Skin / Blend} for the meshes the file writes."""
    c = w.c
    keep = set(names)
    out = {}
    try:
        sks = c.ls(type="skinCluster") or []
    except Exception:
        sks = []
    for sk in sks:
        try:
            geo = (c.skinCluster(sk, q=True, geometry=True) or [None])[0]
            infl = c.skinCluster(sk, q=True, influence=True) or []
        except Exception as ex:
            w.skipped.append(f"skinCluster {sk}: {ex}")
            continue
        tr = w._member_object(geo) if geo else None
        if tr in keep and infl:
            out[tr] = Skin(sk, list(infl))
    for ob in bpy.data.objects:
        if ob.type != 'MESH' or ob.data.shape_keys is None or ob.name not in keep:
            continue
        key = ob.data.shape_keys
        if len(key.key_blocks) < 2:
            continue
        if ob.name in out:          # Maya's stack: the blend shape before the skin
            out[ob.name] = Stack([Blend(key.name, key), out[ob.name]])
            continue
        out[ob.name] = Blend(key.name, key)
    return out
