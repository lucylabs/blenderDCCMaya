# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya ASCII: point / orient / scale / parent / aim constraints, read and written in Maya's node form.

A constraint node is a DAG child of the object it drives (``createNode parentConstraint -n "pcon" -p "pc"``); its
targets feed ``.tg[i]`` (``target.t -> .tg[i].tt``, ``.r -> .tr``, ``.s -> .ts``, ``.pm -> .tpm`` ...), the weight
of target i is the node's dynamic attribute ``w<i>`` (long name ``<target>W<i>``, connected to ``.tg[i].tw``) and
its outputs drive the owner's channels (``.ctx -> owner.tx``, ``.crx -> .rx``, ``.csx -> .sx``; a skipped axis is
not connected). Offsets: point / orient / scale / aim ``.o`` (double3), parent ``.tg[i].tot`` / ``.tg[i].tor`` (the
owner's world matrix = offset x target world matrix, Maya's row-vector order; rotation in xyz order, degrees). Aim:
``.a`` aim vector, ``.u`` up vector, ``.wut`` world up type (0 scene, 1 object, 2 objectrotation, 3 vector, 4 none),
``.wu`` world up vector, ``worldUpObject.wm -> .wum``.

Reading replays the kit's constraint commands with those values: a parent constraint's owner is first put where the
offset says (``xform -ws -m``) and constrained with ``-mo``, so the offset is Maya's whatever the owner's own channel
values in the file (Maya leaves the driven channels unwritten).
"""

import math
import re

TYPES = ("pointConstraint", "orientConstraint", "scaleConstraint", "parentConstraint", "aimConstraint")
OUTS = {"pointConstraint": ("ct", "t"), "orientConstraint": ("cr", "r"), "scaleConstraint": ("cs", "s"),
        "aimConstraint": ("cr", "r")}
WUT = ["scene", "object", "objectrotation", "vector", "none"]
# target plugs per type (target attribute -> .tg[i] attribute), owner plugs (owner attribute -> node attribute)
TARGET_PLUGS = {
    "parentConstraint": (("t", "tt"), ("rp", "trp"), ("rpt", "trt"), ("r", "tr"), ("ro", "tro"), ("s", "ts"),
                         ("pm", "tpm")),
    "pointConstraint": (("t", "tt"), ("rp", "trp"), ("rpt", "trt"), ("pm", "tpm")),
    "orientConstraint": (("r", "tr"), ("ro", "tro"), ("pm", "tpm")),
    "scaleConstraint": (("s", "ts"), ("pm", "tpm")),
    "aimConstraint": (("t", "tt"), ("rp", "trp"), ("rpt", "trt"), ("pm", "tpm")),
}
OWNER_PLUGS = {
    "parentConstraint": (("ro", "cro"), ("pim", "cpim"), ("rp", "crp"), ("rpt", "crt")),
    "pointConstraint": (("pim", "cpim"), ("rp", "crp"), ("rpt", "crt")),
    "orientConstraint": (("ro", "cro"), ("pim", "cpim")),
    "scaleConstraint": (("pim", "cpim"),),
    "aimConstraint": (("pim", "cpim"), ("t", "ct"), ("rp", "crp"), ("rpt", "crt"), ("ro", "cro")),
}


def _n(v):
    from .ma_writer import _n as n
    return n(v)


def _rows(flat):
    from mathutils import Matrix
    return Matrix([flat[0:4], flat[4:8], flat[8:12], flat[12:16]])


def _flat(m):
    return [m[i][j] for i in range(4) for j in range(4)]


def _rigid(m):
    """A Maya row matrix without its scale (Maya's parent constraint follows the target's translate and rotation)."""
    from mathutils import Matrix
    c = m.transposed()
    t, q, _s = c.decompose()
    return (Matrix.Translation(t) @ q.to_matrix().to_4x4()).transposed()


def offset_of(owner_flat, target_flat):
    """Parent constraint offset (translate, rotate degrees xyz) of an owner / target pair of Maya world matrices:
    the translate offset is in the target's full (scaled) space, the rotate offset against its rotation alone
    (mayapy 2027.3: a target scaled 1 2 1 halves the offset's Y)."""
    from mathutils import Vector
    om, tm = _rows(owner_flat), _rows(target_flat)
    d = Vector(om[3][:3]) - Vector(tm[3][:3])
    tot = d @ tm.to_3x3().inverted_safe()
    r = _rigid(om).to_3x3() @ _rigid(tm).to_3x3().inverted_safe()
    e = r.transposed().to_euler('XYZ')
    return list(tot), [math.degrees(x) for x in e]


def owner_place(tot, tor, target_flat):
    """(world translate, world rotate degrees xyz) of the owner from a parent constraint offset and the target's
    world matrix (``offset_of`` backwards)."""
    from mathutils import Euler, Vector
    tm = _rows(target_flat)
    t = Vector(tot) @ tm.to_3x3() + Vector(tm[3][:3])
    ro = Euler([math.radians(a) for a in tor], 'XYZ').to_matrix().transposed()     # Maya row form
    w = ro @ _rigid(tm).to_3x3()
    e = w.transposed().to_euler('XYZ')
    return list(t), [math.degrees(a) for a in e]


# --- read ---------------------------------------------------------------------------------------------------------

def _plug(p):
    n, _, a = p.partition(".")
    return n.lstrip("|").rsplit("|", 1)[-1], a


def read(b):
    """Replay the file's constraints (``b``: ma_build.Builder)."""
    c = b.cmds
    for node in b.sc.order:
        if node.type not in TYPES or node.parent is None:
            continue
        owner = b.made.get(node.parent.name)
        if owner is None:
            b.warn(f"{node.type} {node.name}: no owner")
            continue
        targets = {}
        for src, dst in b.sc.incoming(node.name):
            _dn, a = _plug(dst)
            m = re.match(r"^(?:tg|target)\[(\d+)\]\.(\w+)$", a)
            if m and m.group(2) not in ("tw", "targetWeight"):
                sn = _plug(src)[0]
                if sn in b.made:
                    targets.setdefault(int(m.group(1)), b.made[sn])
        if not targets:
            b.warn(f"{node.type} {node.name}: no targets")
            continue
        order = sorted(targets)
        tlist = [targets[i] for i in order]
        weights = []
        for i in order:
            w = node.value(f"w{i}")
            weights.append(float(w) if isinstance(w, (int, float)) else 1.0)
        # skipped axes: the outputs not connected to the owner
        driven = {_plug(src)[1] for src, _dst in b.sc.outgoing(node.name)}
        kw = {"n": node.name}
        if node.type == "parentConstraint":
            st = [a for a in "xyz" if "ct" + a not in driven and "constraintTranslate" + a.upper() not in driven]
            sr = [a for a in "xyz" if "cr" + a not in driven and "constraintRotate" + a.upper() not in driven]
            if st and len(st) < 3:
                kw["skipTranslate"] = st
            if sr and len(sr) < 3:
                kw["skipRotate"] = sr
            tot = node.value(f"tg[{order[0]}].tot")
            tor = node.value(f"tg[{order[0]}].tor")
            if isinstance(tot, list) or isinstance(tor, list):
                tot = tot if isinstance(tot, list) else [0.0, 0.0, 0.0]
                tor = tor if isinstance(tor, list) else [0.0, 0.0, 0.0]
                try:
                    tm = c.xform(tlist[0], q=True, worldSpace=True, matrix=True)
                    wt, wr = owner_place(tot, tor, tm)
                    c.xform(owner, worldSpace=True, translation=wt)
                    c.xform(owner, worldSpace=True, rotation=wr)
                    kw["maintainOffset"] = True
                except Exception as ex:
                    b.warn(f"{node.name} offset: {ex}")
        else:
            out, _attr = OUTS[node.type]
            sk = [a for a in "xyz" if out + a not in driven]
            if sk and len(sk) < 3:
                kw["skip"] = sk
            o = node.value("o", "offset")
            if isinstance(o, list) and any(abs(float(x)) > 1e-12 for x in o):
                kw["offset"] = [float(x) for x in o]
        if node.type == "aimConstraint":
            for short, flag in (("a", "aimVector"), ("u", "upVector"), ("wu", "worldUpVector")):
                v = node.value(short)
                if isinstance(v, list):
                    kw[flag] = [float(x) for x in v]
            wut = node.value("wut", "worldUpType")
            kw["worldUpType"] = WUT[int(wut)] if isinstance(wut, (int, float)) and 0 <= int(wut) < 5 else "vector"
            for src, dst in b.sc.incoming(node.name):
                if _plug(dst)[1] in ("wum", "worldUpMatrix") and _plug(src)[0] in b.made:
                    kw["worldUpObject"] = b.made[_plug(src)[0]]
        try:
            made = getattr(c, node.type)(tlist, owner, **kw)
            name = made[0] if isinstance(made, (list, tuple)) else made
            if any(abs(w - 1.0) > 1e-12 for w in weights):
                for t, w in zip(tlist, weights):
                    getattr(c, node.type)(t, owner, e=True, w=w)
            if name and name != node.name:
                b.warn(f"{node.type} {node.name}: made as {name}")
        except Exception as ex:
            b.warn(f"{node.type} {node.name}: {ex}")


# --- write --------------------------------------------------------------------------------------------------------

def _owner(name):
    from ..command_line import cmds_rig_common
    got = cmds_rig_common.find_node(name)
    return got[0].name if got else None


def write(w, names):
    """Emit the constraints whose owners the file writes (``w``: ma_writer.Writer)."""
    c = w.c
    keep = set(names)
    from .ma_writer import _q, _nums
    for typ in TYPES:
        try:
            nodes = c.ls(type=typ) or []
        except Exception:
            continue
        for node in nodes:
            try:
                owner = _owner(node)
                if owner is None:
                    continue
                owner_t = owner
                if owner_t not in keep:
                    continue
                cmd = getattr(c, typ)
                targets = [t for t in (cmd(node, q=True, targetList=True) or [])]
                aliases = cmd(node, q=True, weightAliasList=True) or [f"{t}W{i}" for i, t in enumerate(targets)]
                weights = cmd(node, q=True, weight=True) or [1.0] * len(targets)
                if not isinstance(weights, (list, tuple)):
                    weights = [weights]
                if not targets:
                    continue
                w.emit(f"createNode {typ} -n {_q(node)} -p {_q(owner_t)};")
                for i, al in enumerate(aliases):
                    w.emit(f'\taddAttr -dcb 0 -ci true -k true -sn "w{i}" -ln {_q(al)} -dv 1 -min 0 -at "double";')
                w.emit('\tsetAttr ".erp" yes;')
                if typ == "parentConstraint":
                    om = c.xform(owner_t, q=True, worldSpace=True, matrix=True)
                    for i, t in enumerate(targets):
                        tm = c.xform(t, q=True, worldSpace=True, matrix=True)
                        tot, tor = offset_of(om, tm)
                        w.emit(f'\tsetAttr ".tg[{i}].tot" -type "double3" {_nums(tot)} ;')
                        w.emit(f'\tsetAttr ".tg[{i}].tor" -type "double3" {_nums(tor)} ;')
                else:
                    try:
                        o = cmd(node, q=True, offset=True)
                    except Exception:
                        o = None
                    if o and any(abs(float(x)) > 1e-12 for x in o):
                        w.emit(f'\tsetAttr ".o" -type "double3" {_nums(o)} ;')
                if typ == "aimConstraint":
                    for flag, short in (("aimVector", "a"), ("upVector", "u"), ("worldUpVector", "wu")):
                        try:
                            v = cmd(node, q=True, **{flag: True})
                        except Exception:
                            v = None
                        if v:
                            w.emit(f'\tsetAttr ".{short}" -type "double3" {_nums(v)} ;')
                    try:
                        wut = str(cmd(node, q=True, worldUpType=True))
                    except Exception:
                        wut = "vector"
                    w.emit(f'\tsetAttr ".wut" {WUT.index(wut) if wut in WUT else 3};')
                    try:
                        wuo = cmd(node, q=True, worldUpObject=True)
                    except Exception:
                        wuo = None
                    if wuo:
                        wuo = wuo[0] if isinstance(wuo, (list, tuple)) else wuo
                        w.connects.append(f'connectAttr "{wuo}.wm" "{node}.wum";')
                for i, wt in enumerate(weights):
                    w.emit(f'\tsetAttr -k on ".w{i}" {_n(float(wt))};')
                outs = [("ct", "t"), ("cr", "r")] if typ == "parentConstraint" else [OUTS[typ]]
                for out, attr in outs:
                    for a in "xyz":
                        w.connects.append(f'connectAttr "{node}.{out}{a}" "{owner_t}.{attr}{a}";')
                for oa, na in OWNER_PLUGS[typ]:
                    w.connects.append(f'connectAttr "{owner_t}.{oa}" "{node}.{na}";')
                for i, t in enumerate(targets):
                    for ta, na in TARGET_PLUGS[typ]:
                        w.connects.append(f'connectAttr "{t}.{ta}" "{node}.tg[{i}].{na}";')
                    w.connects.append(f'connectAttr "{node}.w{i}" "{node}.tg[{i}].tw";')
            except Exception as ex:
                w.skipped.append(f"{typ} {node}: {ex}")
