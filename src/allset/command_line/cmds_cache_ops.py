# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Alembic (Cache > Alembic Cache) ``AbcExport`` / ``AbcImport`` and ``loadPlugin``.

- loadPlugin: the kit's translators are built in; loading a plug-in succeeds and returns its name (Maya returns
  the plug-in names loaded).
- AbcExport -jobArg "...": the kit's Alembic writer with the Maya preset (centimetres, Y up: ``file_io.write``) on the
  -root nodes and everything below them (all objects without -root). -frameRange start end (default: the current
  frame), -uvWrite (Blender writes UVs only when asked, like Maya), -worldSpace, -stripNamespaces. Maya writes each
  root as a top node: with -worldSpace it carries the root's world matrix, without it only its local transform
  (the root's parents are not written either way); the nodes below a root keep their hierarchy. Blender's writer
  would write the parents (or flatten everything), so each root is detached from its parent while writing.
  Namespaces: Blender's writer turns ':' into '_'; the file gets Maya's ``ns:name`` back unless -stripNamespaces
  (then just ``name``).
- AbcImport file [-mode import]: File > Import of the file (Best Guess, Maya Units and Axes): the kit keys the
  cached transform channels (Maya drives them with an AlembicNode) and reads ``ns:name`` back into the namespace.
  Like Maya the selection is left empty.
"""

import os
import shlex

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_NS_MARK = "~"          # stands for ':' while Blender's writer runs (it would write '_'); patched back in the file


def loadPlugin(*args, **kwargs):
    f = _Flags("loadPlugin", kwargs)
    f.get("quiet", "qt", False)
    f.get("addCallback", "ac")
    f.get("removeCallback", "rc")
    f.get("name", "n")
    f.get("allPlugins", "a", False)
    f.done()
    names = [os.path.splitext(os.path.basename(str(n)))[0] for n in _flatten(args)]
    return names or None


def _job_tokens(job):
    jobs = job if isinstance(job, (list, tuple)) else [job]
    if len(jobs) != 1:
        raise RuntimeError("AbcExport: the kit writes one -jobArg at a time")
    return shlex.split(str(jobs[0]))


def _parse_job(toks):
    opts = {"start": None, "end": None, "uvs": False, "world": False, "strip": False, "roots": [], "file": None,
            "step": 1.0, "normals": True, "visibility": False, "face_sets": False}
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in ("-frameRange", "-fr"):
            opts["start"], opts["end"] = float(toks[i + 1]), float(toks[i + 2])
            i += 3
            continue
        if t in ("-root", "-rt", "-file", "-f", "-step", "-s", "-attr", "-a", "-attrPrefix", "-atp",
                 "-userAttr", "-u", "-userAttrPrefix", "-uatp", "-dataFormat", "-df", "-frameRelativeSample",
                 "-frs", "-preRollStartFrame", "-prs", "-melPerFrameCallback", "-mpc", "-melPostJobCallback",
                 "-mpjc", "-pythonPerFrameCallback", "-ppc", "-pythonPostJobCallback", "-ppjc"):
            if i + 1 >= len(toks):
                raise RuntimeError(f"AbcExport: {t} needs a value")
            v = toks[i + 1]
            if t in ("-root", "-rt"):
                opts["roots"] += [r for r in v.split(" ") if r]
            elif t in ("-file", "-f"):
                opts["file"] = v
            elif t in ("-step", "-s"):
                opts["step"] = float(v)
            elif t in ("-dataFormat", "-df") and v.lower() != "ogawa":
                raise RuntimeError("AbcExport: the kit writes Ogawa Alembic files only")
            i += 2
            continue
        flag = {"-uvWrite": "uvs", "-uv": "uvs", "-worldSpace": "world", "-ws": "world",
                "-stripNamespaces": "strip", "-sn": "strip", "-noNormals": "nonormals", "-nn": "nonormals",
                "-writeVisibility": "visibility", "-wv": "visibility", "-writeFaceSets": "face_sets",
                "-wfs": "face_sets"}.get(t)
        if flag == "nonormals":
            opts["normals"] = False
        elif flag is not None:
            opts[flag] = True
        elif t in ("-eulerFilter", "-ef", "-renderableOnly", "-ro", "-selection", "-sl", "-writeColorSets",
                   "-wcs", "-writeUVSets", "-wuvs", "-wholeFrameGeo", "-wfg", "-writeCreases", "-wc",
                   "-autoSubd", "-as", "-dontSkipUnwrittenFrames", "-dsuf", "-verbose", "-v", "-preRoll", "-pr",
                   "-writeUVSets", "-writeCurvesGroup"):
            pass
        else:
            raise TypeError(f"AbcExport: Invalid flag '{t.lstrip('-')}'")
        i += 1
    if opts["file"] is None:
        raise RuntimeError("AbcExport: -file is required")
    return opts


class _Detached:
    """While writing, each root hangs from nothing: its world matrix (-worldSpace) or its local transform."""

    def __init__(self, roots, world):
        self.roots, self.world, self.saved = roots, world, []

    def __enter__(self):
        for ob in self.roots:
            if ob.parent is None:
                continue
            self.saved.append((ob, ob.parent, ob.parent_type, ob.parent_bone, ob.matrix_parent_inverse.copy(),
                               ob.matrix_basis.copy()))
            mw = ob.matrix_world.copy()
            local = ob.matrix_basis.copy()         # the kit's channels = Maya's local transform
            ob.parent = None
            ob.matrix_basis = mw if self.world else local
        return self

    def __exit__(self, *exc):
        for ob, parent, ptype, pbone, pinv, basis in reversed(self.saved):
            ob.parent = parent
            ob.parent_type = ptype
            if pbone:
                ob.parent_bone = pbone
            ob.matrix_parent_inverse = pinv
            ob.matrix_basis = basis
        return False


class _Renamed:
    """Namespaced names while writing: ``ns:name`` -> ``name`` (-stripNamespaces) or ``ns~name`` (patched back to
    ``ns:name`` in the file afterwards; same byte length)."""

    def __init__(self, obs, strip):
        self.obs, self.strip, self.saved, self.marks = obs, strip, [], []

    def __enter__(self):
        for ob in self.obs:
            if ":" not in ob.name:
                continue
            data = ob.data if ob.data is not None and ob.data.users == 1 else None
            self.saved.append((ob, ob.name, data, data.name if data is not None else None))
        for ob, name, data, dname in self.saved:
            new = name.rsplit(":", 1)[-1] if self.strip else name.replace(":", _NS_MARK)
            ob.name = new
            if not self.strip:
                self.marks.append((ob.name, name))
            if data is not None and ":" in dname:
                data.name = dname.rsplit(":", 1)[-1] if self.strip else dname.replace(":", _NS_MARK)
                if not self.strip:
                    self.marks.append((data.name, dname))
        return self

    def __exit__(self, *exc):
        for ob, name, data, dname in self.saved:
            ob.name = name
            if data is not None:
                data.name = dname
        return False

    def patch(self, path):
        if not self.marks or not os.path.isfile(path):
            return
        with open(path, "rb") as fh:
            raw = fh.read()
        new = raw
        for marked, real in self.marks:
            a, b = marked.encode("utf-8"), real.encode("utf-8")
            if len(a) == len(b):
                new = new.replace(a, b)
        if new != raw:
            with open(path, "wb") as fh:
                fh.write(new)


def AbcExport(*args, **kwargs):
    f = _Flags("AbcExport", kwargs)
    job = f.get("jobArg", "j")
    f.get("verbose", "v", False)
    f.get("preRollStartFrame", "prs")
    f.get("dontSkipUnwrittenFrames", "dsf", False)
    f.done()
    if job is None:
        raise RuntimeError("AbcExport: -jobArg is required")
    opts = _parse_job(_job_tokens(job))
    from ..operators import file_io, units, dag
    from ..operators.control_shapes import excluded as shapes_excluded
    ctx = bpy.context
    scene = ctx.scene
    if ctx.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    keep_sel = list(_shim._selection())
    roots = [_shim._object(r) for r in opts["roots"]]
    k = units.maya_unit(scene)
    op, a = file_io.export_args('ABC', k, bool(roots), True)
    frame, sub = scene.frame_current, scene.frame_subframe
    start = opts["start"] if opts["start"] is not None else frame
    end = opts["end"] if opts["end"] is not None else frame
    a.update(start=int(round(start)), end=int(round(end)), uvs=opts["uvs"], flatten=False,
             normals=opts["normals"], face_sets=opts["face_sets"])
    if opts["step"] != 1.0:
        if opts["step"] > 1.0:
            raise RuntimeError("AbcExport: -step above 1 isn't supported (Blender writes every frame)")
        a.update(xsamples=int(round(1.0 / opts["step"])), gsamples=int(round(1.0 / opts["step"])))
    path = bpy.path.abspath(opts["file"])
    if roots:
        _shim._select_only(roots)
        sel_cm = dag.selected_hierarchy(ctx)
        written = set(roots)
        for r in roots:
            written.update(r.children_recursive)
    else:
        from .cmds_r12b_ops import StartupCamerasWritten       # Maya's Export All writes persp / top / front / side
        sel_cm = StartupCamerasWritten(scene, ctx.view_layer)
        written = set(scene.objects)
    renamed = _Renamed(list(written), opts["strip"])
    try:
        with sel_cm, shapes_excluded(scene, ctx.view_layer), _Detached(roots, opts["world"]), renamed:
            ctx.view_layer.update()
            file_io.write(ctx, 'ABC', path, op, a, True, k)
        renamed.patch(path)
    finally:
        scene.frame_set(frame, subframe=sub)
        if keep_sel:
            _shim._select_only(keep_sel)
        else:
            _shim.select(clear=True)
    return None


def AbcImport(*args, **kwargs):
    """File > Import of the Alembic file (-mode import; open / replace aren't the kit's)."""
    f = _Flags("AbcImport", kwargs)
    mode = f.get("mode", "m", "import")
    f.get("debug", "d", False)
    f.get("fitTimeRange", "ftr", False)
    f.get("setToStartFrame", "sts", False)
    f.get("filterObjects", "ft")
    f.get("excludeFilterObjects", "eft")
    f.get("reparent", "rpr")
    f.get("connect", "ct")
    f.get("createIfNotFound", "crt", False)
    f.get("removeIfNoUpdate", "rm", False)
    f.done()
    if mode != "import":
        raise RuntimeError(f"AbcImport: -mode {mode} isn't supported (import only)")
    paths = [bpy.path.abspath(str(p)) for p in _flatten(args)]
    if len(paths) != 1 or not os.path.isfile(paths[0]):
        raise RuntimeError(f"AbcImport: no such file {paths[0] if paths else ''}")
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    before = set(bpy.data.objects)
    res = bpy.ops.allset.file_import('EXEC_DEFAULT', filepath=paths[0], import_type='AUTO', maya_conversion=True)
    if 'FINISHED' not in res:
        raise RuntimeError(f"AbcImport: the import failed ({sorted(res)})")
    new = [o for o in bpy.data.objects if o not in before]
    _namespaces(new)
    _shim.select(clear=True)
    bpy.context.view_layer.update()
    return paths[0]


def _namespaces(obs):
    """Names read as ``ns:name`` go into Maya namespace ``ns`` (made when missing, like Maya's import)."""
    spaces = {o.name.rsplit(":", 1)[0] for o in obs if ":" in o.name}
    if not spaces:
        return
    from . import cmds_edit_ops
    have = set(cmds_edit_ops.namespaces())
    for ns in sorted(spaces):
        if ns not in have:
            try:
                _shim.namespace(add=":" + ns)
            except RuntimeError:
                pass


__all__ = ["loadPlugin", "AbcExport", "AbcImport"]


def _extend_shim():
    pass
