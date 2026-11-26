# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya ASCII: file references, read and written.

A referencing file holds ``file -rdi 1 -ns "prop" -rfn "propRN" -typ "mayaAscii" "<path>";`` (the reference's
deferred-load record), ``file -r -ns "prop" -dr 1 -rfn "propRN" -typ "mayaAscii" "<path>";`` (the reference) and a
``reference`` node ``propRN`` whose ``.ed`` (``dataReferenceEdits``) lists the edits made on the referenced nodes:
after the node's name lines, ``2 "|prop:refbox" "translate" " -type \\"double3\\" 2 0 0"`` = a setAttr (mayapy
2027.3: a referenced cube moved to x 2).

- Read: when the kit's own scene of the path is there (``<path>.blend``, cmds_file.blend_path) the reference is the
  kit's real reference (``file -r -ns``: linked library overrides, operators/references.py); else the referenced
  .ma is read with the same reader and its nodes get the namespace (``prop:refbox``, shape ``prop:refboxShape``):
  an imported copy, since Blender links only .blend files (reported in the result). The setAttr edits are applied.
- Write: each kit reference becomes the two ``file`` statements (the .ma beside its .blend, the kit writes one when
  it saves a scene under a .ma name) and the reference node with setAttr edits for the translate / rotate / scale /
  visibility values of its top-level transforms; the referenced nodes themselves are not written (Maya loads them
  from the file).
"""

import os


VALUED = {"ns", "namespace", "rfn", "referenceNode", "typ", "type", "rdi", "dr", "deferReference", "op", "options",
          "shd", "sharedNodes", "mnc", "gl", "rpr"}


def _flags(tokens):
    """(flags dict, path) of a ``file`` statement's tokens (the path = the last quoted token)."""
    out, path, i = {}, None, 0
    toks = list(tokens)
    while i < len(toks):
        t = toks[i]
        quoted = type(t).__name__ == "Str"
        s = str(t)
        if not quoted and s.startswith("-"):
            name = s[1:]
            if name in VALUED and i + 1 < len(toks):
                out[name] = str(toks[i + 1])
                i += 2
                continue
            out[name] = True
        elif quoted:
            path = s
        i += 1
    return out, path


def _edits(node):
    """[(node, attribute, [numbers or strings])] of a reference node's setAttr edits."""
    from . import ma_file as F
    sa = node.get("ed", "edits") if node is not None else None
    if sa is None:
        return []
    vals = list(sa.values)
    out = []
    i = 0
    while i < len(vals):
        v = vals[i]
        if type(v).__name__ != "Str" and str(v).lstrip("-").isdigit() and int(v) == 2 and i + 3 < len(vals):
            target, attr, text = str(vals[i + 1]), str(vals[i + 2]), str(vals[i + 3])
            toks = [t for t in F.statements(text + ";")[0]] if text.strip() else []
            args, k = [], 0
            while k < len(toks):
                if str(toks[k]) == "-type":
                    k += 2
                    continue
                args.append(F.num(toks[k]) if type(toks[k]).__name__ != "Str" else str(toks[k]))
                k += 1
            out.append((target, attr, args))
            i += 4
            continue
        i += 1
    return out


def read(b):
    """Load the file's references (``b``: ma_build.Builder); returns the names made."""
    c = b.cmds
    for st in b.sc.references:
        fl, path = _flags(st)
        if not path or "rdi" in fl or "r" not in fl and "reference" not in fl:
            continue
        ns = fl.get("ns") or fl.get("namespace") or os.path.splitext(os.path.basename(path))[0]
        rfn = fl.get("rfn") or fl.get("referenceNode")
        from ..command_line.cmds_file import blend_path
        try:
            if os.path.isfile(blend_path(path)):
                c.file(path, r=True, namespace=ns)
            elif path.lower().endswith(".ma") and os.path.isfile(path):
                _import_ma(b, path, ns)
                b.warn(f"reference {path}: read into namespace {ns} (Blender links only .blend files)")
            else:
                b.warn(f"reference not loaded: {path} (file not found)")
                continue
        except Exception as ex:
            b.warn(f"reference {path}: {ex}")
            continue
        for target, attr, args in _edits(b.sc.node(rfn) if rfn else None):
            node = target.lstrip("|").rsplit("|", 1)[-1]
            try:
                c.setAttr(f"{node}.{attr}", *args)
            except Exception as ex:
                b.warn(f"reference edit setAttr {node}.{attr}: {ex}")


def _import_ma(b, path, ns):
    from . import ma_build, ma_file
    sub = ma_build.Builder(ma_file.read(path), b.cmds)
    sub.units = lambda: None
    sub.scene_settings = lambda: None
    sub.build()
    for msg in sub.skipped:
        b.warn(f"{os.path.basename(path)}: {msg}")
    for maya_name, obj in list(sub.made.items()):
        try:
            new = b.cmds.rename(obj, f"{ns}:{maya_name}")
        except Exception as ex:
            b.warn(f"rename {obj}: {ex}")
            continue
        shape = sub.shape_of.get(maya_name)
        if shape is not None:
            b._rename_shape(new, f"{ns}:{shape.name}")


# --- write --------------------------------------------------------------------------------------------------------

def plan(w):
    """[(reference node, namespace, .ma path, top-level objects)] of the kit's loaded references; their objects go
    in ``w.referenced`` (left out of the file's nodes)."""
    w.referenced = set()
    try:
        from ..operators import references as refs
        items = list(refs.references())
    except Exception:
        return []
    out = []
    for ref in items:
        try:
            path = refs.path_of(ref)
        except Exception:
            continue
        obs = list(getattr(ref, "all_objects", []))
        w.referenced.update(o.name for o in obs)
        if not path:
            continue
        ma = os.path.splitext(path)[0] + ".ma"
        try:
            from ..command_line import cmds_mel_ops
            if cmds_mel_ops.MA_PATH_HOOK is not None and not os.path.isfile(ma):
                ma = cmds_mel_ops.MA_PATH_HOOK(ma)
        except Exception:
            pass
        node = ref.get(refs.NODE) if hasattr(ref, "get") else None
        ns = ref.name
        top = [o for o in obs if o.parent is None or o.parent.name not in {x.name for x in obs}]
        out.append((node or f"{ns}RN", ns, ma.replace("\\", "/"), top))
    return out


def write_head(w, items):
    from .ma_writer import _q
    for node, ns, path, _top in items:
        w.emit(f"file -rdi 1 -ns {_q(ns)} -rfn {_q(node)} -typ \"mayaAscii\" {_q(path)};")
        w.emit(f"file -r -ns {_q(ns)} -dr 1 -rfn {_q(node)} -typ \"mayaAscii\" {_q(path)};")


def write_nodes(w, items):
    from .ma_writer import _nums, _q
    c = w.c
    for node, _ns, _path, top in items:
        edits = []
        for ob in top:
            for attr, default in (("translate", (0, 0, 0)), ("rotate", (0, 0, 0)), ("scale", (1, 1, 1))):
                try:
                    v = list(c.getAttr(f"{ob.name}.{attr}")[0])
                except Exception:
                    continue
                if any(abs(a - d) > 1e-9 for a, d in zip(v, default)):
                    text = ' -type "double3" ' + _nums(v)
                    edits.append(f'2 {_q("|" + ob.name)} {_q(attr)} {_q(text)}')
        w.emit(f"createNode reference -n {_q(node)};")
        body = [_q(node), f"{_q(node)} 0", f"{_q(node)} {len(edits)}"] + edits
        w.emit('\tsetAttr ".ed" -type "dataReferenceEdits" \n\t\t' + "\n\t\t".join(body) + ";")
        w.emit("lockNode -l 1 ;")

