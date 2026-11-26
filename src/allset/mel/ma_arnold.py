# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya ASCII read / write of Arnold (MtoA) nodes, hooked into ma_build.Builder and ma_writer.Writer (tag arnold).

Read (``pre_objects`` before the DAG is built, ``read`` before the materials, ``connect`` after the connections):
- Arnold DAG shapes (aiAreaLight, aiSkyDomeLight, aiPhotometricLight, aiMeshLight, aiLightPortal, aiLightBlocker,
  aiStandIn ...) under their transforms, with the transform's own name;
- every other Arnold node (shaders as kit materials, textures / utilities, aiOptions / aiAOVDriver / aiAOVFilter /
  aiAOV / imagers ...) with ``shadingNode -asShader / -asTexture / -asUtility`` when the file lists it in Maya's
  default shader / texture / utility list, else ``createNode``; their setAttr values (short or long names);
- the ai* attributes Maya's own nodes carry (mesh aiSubdivType, light aiExposure ...);
- every connection with an Arnold node on one side (Maya's list / set bookkeeping and the colour-management plugs
  aiImage gets by itself left out).
Write (``write_shape`` for an Arnold shape, ``write_material`` for an Arnold shader on a shading group,
``write_rest`` after the materials): ``requires "mtoa"``, createNode + setAttr of the values set, the Arnold
connections, Maya's default-list / light-list / defaultLightSet connections, ai* attributes of written Maya nodes
(``select -ne <node>`` blocks)."""

from ..command_line import arnold_data as ad

_LISTS = {":defaultShaderList1.s": "shader", ":defaultShaderList1.shaders": "shader",
          ":defaultTextureList1.tx": "texture", ":defaultTextureList1.textures": "texture",
          ":defaultRenderUtilityList1.u": "utility", ":defaultRenderUtilityList1.utilities": "utility",
          ":lightList1.l": "light", ":lightList1.lights": "light"}
_SKIP_DST = (":defaultLightSet", ":lightList1", ":defaultShaderList1", ":defaultTextureList1",
             ":defaultRenderUtilityList1", ":renderPartition", ":initialShadingGroup", ":defaultObjectSet")
_MAYA_LONG = {"o": "outMesh", "v": "visibility", "msg": "message", "wm": "worldMatrix", "iog": "instObjGroups",
              "ltd": "lightData", "w": "worldMesh"}
_PLUGIN_LINE = 'requires -nodeType "aiStandardSurface" "mtoa" "%s";'


def _ops():
    from ..command_line import cmds_arnold_ops
    return cmds_arnold_ops


def _plug(text):
    n, _, a = str(text).partition(".")
    return n.rsplit("|", 1)[-1].lstrip(":"), a


def _uses_arnold(sc):
    return any(ad.is_type(n.type) for n in sc.order) or any("mtoa" in str(r) for r in sc.requires)


# --- read ----------------------------------------------------------------------------------------------------------------

def _list_kind(b, name):
    for src, dst, _f in b.sc.connections:
        if _plug(src)[0] == name and dst.split("[")[0] in _LISTS:
            return _LISTS[dst.split("[")[0]]
    return None


def _apply_attrs(b, kit_name, node, key=None):
    """The node's setAttr lines through the kit's setAttr (unknown / read-only attributes are skipped)."""
    c = b.cmds
    tkey = key or node.type
    for sa in node.attrs:
        attr = sa.attr
        if attr.startswith("."):
            attr = attr[1:]
        rf = ad.resolve(tkey, attr)
        if rf is None or rf.rec.get("w") == 0:
            continue
        vals = list(sa.values)
        try:
            if sa.type == "string" or ad.kind_of(rf.rec) == "string":
                c.setAttr(f"{kit_name}.{rf.name}", str(vals[0]) if vals else "", type="string")
            else:
                from .ma_file import num
                nums = [num(v) for v in vals]
                if not nums or any(isinstance(v, str) for v in nums):
                    continue
                c.setAttr(f"{kit_name}.{rf.name}", *nums)
        except Exception as ex:
            b.report(f"setAttr {kit_name}.{attr}: {ex}")


def pre_objects(b):
    """Arnold DAG shapes and their transforms (before ma_build makes the other transforms)."""
    if not _uses_arnold(b.sc):
        return
    ops = _ops()
    ops.set_loaded(True)
    for n in b.sc.order:
        if not ad.is_type(n.type) or not ad.is_dag(n.type) or n.parent is None:
            continue
        tr = n.parent
        if tr.name in b.made:
            continue
        try:
            light = _list_kind(b, n.name) == "light"
            node = ops.create(n.type, None, "locator" if light else None, select=False, transform=tr.name,
                              shape=n.name)
            b.made[tr.name] = node.owner.name
            b.ai_made = getattr(b, "ai_made", {})
            b.ai_made[n.name] = node.name
            _apply_attrs(b, node.name, n)
            ops._sync(node)
        except Exception as ex:
            b.warn(f"{n.type} {n.name}: {ex}")


def read(b):
    """Arnold non-DAG nodes and their values; ai* attributes of Maya nodes (before ma_build's materials)."""
    if not _uses_arnold(b.sc):
        return
    ops = _ops()
    ops.set_loaded(True)
    c = b.cmds
    b.ai_made = getattr(b, "ai_made", {})
    b.ai_materials = {}
    for n in b.sc.order:
        if not ad.is_type(n.type) or ad.is_dag(n.type) or n.name in b.ai_made:
            continue
        try:
            kind = _list_kind(b, n.name)
            if n.name.startswith("defaultArnold") or kind is None:
                name = c.createNode(n.type, n=n.name, skipSelect=True)
            else:
                flag = {"shader": "asShader", "texture": "asTexture", "utility": "asUtility"}[kind]
                name = c.shadingNode(n.type, n=n.name, skipSelect=True, **{flag: True})
            b.ai_made[n.name] = name
            if ad.is_material(n.type):
                b.ai_materials[n.name] = name
            _apply_attrs(b, name, n)
        except Exception as ex:
            b.warn(f"{n.type} {n.name}: {ex}")
    # ai* attributes of Maya's own nodes
    for n in b.sc.order:
        if ad.is_type(n.type) or ad.ext(n.type) is None:
            continue
        kit = b.made.get(n.name)
        if kit is None and n.parent is not None and n.parent.name in b.made:
            kit = n.name
        if kit is None:
            continue
        ai = [sa for sa in n.attrs if ad.resolve("ext:" + n.type, sa.attr.lstrip(".")) is not None]
        if not ai:
            continue
        holder = type("N", (), {"attrs": ai, "type": n.type})
        _apply_attrs(b, kit, holder, key="ext:" + n.type)


def connect(b):
    """Every connection with an Arnold node on one side (after ma_build's materials and connections)."""
    made = getattr(b, "ai_made", None)
    if not made:
        return
    c = b.cmds
    ops = _ops()
    for src, dst, _f in b.sc.connections:
        sn, sa = _plug(src)
        dn, da = _plug(dst)
        if sn not in made and dn not in made:
            continue
        if dst.startswith(_SKIP_DST) or src.startswith(":defaultColorMgtGlobals"):
            continue
        if da in ("ss", "surfaceShader") and sn in made and ad.is_material(b.sc.node(sn).type):
            continue                      # done by ma_build's materials (shading group)
        s_name = made.get(sn) or b.made.get(sn) or sn
        d_name = made.get(dn) or b.made.get(dn) or dn
        if sn not in made:
            sa = _MAYA_LONG.get(sa, sa)
        if dn not in made:
            da = _MAYA_LONG.get(da, da)
        try:
            if ops._source_of(f"{d_name}.{da}") is None:
                c.connectAttr(f"{s_name}.{sa}", f"{d_name}.{da}", force=True)
        except Exception as ex:
            b.warn(f"connectAttr {src} {dst}: {ex}")


# --- write -----------------------------------------------------------------------------------------------------------------

def _q(s):
    return '"%s"' % str(s).replace("\\", "\\\\").replace('"', '\\"')


def _val(v):
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        return repr(round(v, 9))
    return str(v)


def _value_lines(node):
    ops = _ops()
    st = node.store()
    out = []
    for key in sorted(st.keys(), key=lambda k: (k.split("[")[0], k)):
        if key.startswith("__"):
            continue
        rf = ops.ref(node, key)
        if rf is None or rf.rec.get("w") == 0:
            continue
        v = ops._plain(st[key])
        plug = rf.name if rf.index is not None or rf.child else ad.real_name(node.type, rf.name)
        if ad.kind_of(rf.rec) == "string":
            out.append(f'\tsetAttr ".{plug}" -type "string" {_q(v)};')
        else:
            out.append(f'\tsetAttr ".{plug}" {_val(v)};')
    return out


def _require(w):
    if getattr(w, "_ai_required", False):
        return
    w._ai_required = True
    line = _PLUGIN_LINE % ad.version()
    for i, text in enumerate(w.out):
        if text.startswith("requires maya"):
            w.out.insert(i + 1, line)
            return
    w.out.insert(0, line)


def write_shape(w, name, shape, typ):
    """An Arnold shape under transform ``name``: True when written."""
    if not ad.is_type(typ):
        return False
    ops = _ops()
    node = ops.find(shape)
    if node is None:
        return False
    _require(w)
    w.emit(f"createNode {typ} -n {_q(shape)} -p {_q(name)};")
    for line in _value_lines(node):
        w.emit(line)
    lst = node.meta(ops.LIST)
    if isinstance(lst, str) and lst.startswith("lightList1"):
        own = "ltd" if ops.ref(node, "lightData") is not None else "msg"
        w.connects.append(f'connectAttr "{shape}.{own}" ":lightList1.l" -na;')
        w.connects.append(f'connectAttr "{name}.iog" ":defaultLightSet.dsm" -na;')
    w._ai_written = getattr(w, "_ai_written", set()) | {node.name}
    return True


def write_material(w, sg, mat):
    """An Arnold shader on shading group ``sg``: True when written (createNode, values, SG and list connections)."""
    ops = _ops()
    node = ops.find(mat)
    if node is None:
        return False
    _require(w)
    _write_node(w, node)
    w.connects.append(f'connectAttr "{mat}.outColor" "{sg}.ss";')
    return True


def _write_node(w, node):
    ops = _ops()
    if node.name in getattr(w, "_ai_written", set()):
        return
    shared = " -s" if node.name.startswith("defaultArnold") else ""
    w.emit(f"createNode {node.type}{shared} -n {_q(node.name)};")
    for line in _value_lines(node):
        w.emit(line)
    lst = node.meta(ops.LIST)
    if isinstance(lst, str) and not lst.startswith("lightList1"):
        short = {"defaultShaderList1": "s", "defaultTextureList1": "tx",
                 "defaultRenderUtilityList1": "u"}.get(lst.split(".")[0])
        if short:
            w.connects.append(f'connectAttr "{node.name}.msg" ":{lst.split(".")[0]}.{short}" -na;')
    w._ai_written = getattr(w, "_ai_written", set()) | {node.name}


def _written_names(w):
    return set(getattr(w, "names", None) or []) | set(getattr(w, "_ai_written", set()))


def write_rest(w, names):
    """The Arnold nodes not written yet, the Arnold connections and the ai* attributes of written Maya nodes."""
    ops = _ops()
    nodes = ops.all_nodes()
    exts = []
    c = w.c
    keep = set(names)
    for n in names:
        try:
            shapes = c.listRelatives(n, shapes=True) or []
        except Exception:
            shapes = []
        for s in shapes:
            e = ops.find_ext(s)
            if e is not None and e.store():
                exts.append(e)
    if not nodes and not exts and not ops.conns():
        return
    _require(w)
    order = sorted((n for n in nodes if n.kind != 'shape'),
                   key=lambda n: (0 if n.name.startswith("defaultArnold") else 1, n.meta(ops.ORDER, 0) or 0))
    for n in order:
        _write_node(w, n)
    for e in exts:
        w.emit(f"select -ne {_q(e.name)};")
        for key in sorted(e.store().keys()):
            rf = ad.resolve(e.key, key)
            if rf is None:
                continue
            v = ops._plain(e.store()[key])
            if ad.kind_of(rf.rec) == "string":
                w.emit(f'\tsetAttr ".{rf.name}" -type "string" {_q(v)};')
            else:
                w.emit(f'\tsetAttr ".{rf.name}" {_val(v)};')
    written = _written_names(w) | keep
    for _s, src, dst in ops.conns():
        sn = src.split(".", 1)[0]
        dn = dst.split(".", 1)[0]
        if sn.startswith("defaultColorMgtGlobals"):
            w.connects.append(f'connectAttr ":{src}" "{dst}";')
            continue
        if ops.find(sn) is None and sn not in written and not _is_shape_of(c, sn, keep):
            continue
        if ops.find(dn) is None and dn not in written and not _is_shape_of(c, dn, keep):
            continue
        w.connects.append(f'connectAttr "{src}" "{dst}";')


def _is_shape_of(c, name, keep):
    try:
        p = c.listRelatives(name, parent=True) or []
    except Exception:
        return False
    return bool(p) and p[0] in keep
