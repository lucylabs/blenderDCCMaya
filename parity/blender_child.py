"""Runs inside headless Blender (started by run_blender.py): one scenario per process.

    blender -b --factory-startup --python parity/blender_child.py -- <scenario.py> <out.json> [--no-adapters]

Sets up an artist's session: the extension enabled, Maya mode on, Up Axis Y, Maya Units (1 BU = 1 cm), an empty
scene; injects the kit's maya.cmds look-alike as ``maya.cmds``; runs the scenario and dumps the scene.
"""

import os
import shlex
import sys
import traceback
import types
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy  # noqa: E402

import common  # noqa: E402

MODULE = "bl_ext.user_default.allset"


def setup():
    bpy.ops.preferences.addon_enable(module=MODULE)
    if MODULE not in bpy.context.preferences.addons:
        raise RuntimeError("extension not enabled: %s" % MODULE)
    prefs = bpy.context.preferences.addons[MODULE].preferences
    prefs.display_up_axis = 'Y'
    import_module(MODULE + ".preferences").apply_up_axis(prefs)
    import_module(MODULE + ".switch").set_mode(True, layout=False)
    prefs.maya_units = True
    # an empty scene (factory startup has a cube, a camera and a light)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    # a Maya new scene: the kit's New Scene Options (playback 1-120, animation 1-200, units), as File > New gives
    ow = import_module(MODULE + ".operators.option_windows")
    values, full = ow.new_scene_values()
    ow.apply_new_scene(bpy.context.scene, values, full)
    # the Move / Rotate / Scale tool defaults the kit's startup template gives a new scene (tools/make_startup.py:
    # axis World / Object / Object, rotate step 15 degrees); factory startup has Blender's (read by the tool-context
    # scenarios 4200-4202)
    ts_mod = import_module(MODULE + ".ui.tool_settings")
    scene = bpy.context.scene
    for kind, axis in ts_mod.MAYA_AXIS.items():
        scene.transform_orientation_slots[ts_mod.SLOT[kind]].type = axis
    scene.tool_settings.snap_angle_increment_3d = ts_mod.MAYA_ROTATE_STEP
    bpy.context.scene.frame_set(1)
    return prefs


_FILES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
_ABC_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "b7abc")


def _abc_path(path):
    """A scenario's files/<name>.abc (Maya's golden export) -> out/b7abc/<name>.abc for the kit's own writer."""
    path = str(path)
    if os.path.dirname(os.path.abspath(path)) == _FILES and path.lower().endswith(".abc"):
        os.makedirs(_ABC_OUT, exist_ok=True)
        return os.path.join(_ABC_OUT, os.path.basename(path))
    return path


_MAYA_HOME = os.path.join(os.path.expanduser("~"), "maya")
_RUN = {"scenario": ""}     # the running scenario: its own copy of ~/maya (parallel runs don't share one)


def _maya_home_path(path):
    """A path under the user's Maya folder (~/maya, GUI Maya's projects) -> <out>/kit_files/maya_home/<scenario>/...:
    the kit's Blender runs never write there."""
    full = os.path.abspath(os.path.expanduser(str(path)))
    if full == _MAYA_HOME or full.startswith(_MAYA_HOME + os.sep):
        return os.path.join(common.OUT, "kit_files", "maya_home", _RUN["scenario"], os.path.relpath(full, _MAYA_HOME))
    return path


def _redirected(name, fn):
    """The kit's AbcExport / AbcImport write / read out/b7abc/, never Maya's files in files/."""
    if name == "AbcExport":
        def export(*args, **kw):
            for k in ("jobArg", "j"):
                if k in kw:
                    jobs = kw[k] if isinstance(kw[k], (list, tuple)) else [kw[k]]
                    out = []
                    for job in jobs:
                        toks = shlex.split(str(job))
                        for i, t in enumerate(toks[:-1]):
                            if t in ("-file", "-f"):
                                toks[i + 1] = _abc_path(toks[i + 1])
                        out.append(" ".join(shlex.quote(t) for t in toks))
                    kw[k] = out if isinstance(kw[k], (list, tuple)) else out[0]
            return fn(*args, **kw)
        return export
    if name == "AbcImport":
        def imp(*args, **kw):
            return fn(*[_abc_path(a) if isinstance(a, str) else a for a in args], **kw)
        return imp
    if name == "blendShape":
        def shapes(*args, **kw):
            # blendShape -export / -ip of a files/ path: the kit's own file, beside Maya's in out/
            for k in ("export", "ep", "ip", "importPath"):
                if isinstance(kw.get(k), str) and os.path.dirname(os.path.dirname(os.path.abspath(kw[k]))) == _FILES:
                    d = os.path.join(os.path.dirname(_ABC_OUT), "kit_files")
                    os.makedirs(d, exist_ok=True)
                    kw[k] = os.path.join(d, os.path.basename(kw[k]))
            return fn(*args, **kw)
        return shapes
    if name == "workspace":
        def ws(*args, **kw):
            # a file rule into files/ (Maya's cache folders): the kit's caches go under <out>/kit_files/ instead
            for k in ("fileRule", "fr"):
                v = kw.get(k)
                if isinstance(v, (list, tuple)) and len(v) == 2 and isinstance(v[1], str) \
                        and os.path.abspath(v[1]).startswith(_FILES + os.sep):
                    kw[k] = [v[0], os.path.join(common.OUT, "kit_files", os.path.relpath(os.path.abspath(v[1]), _FILES))]
                elif isinstance(v, (list, tuple)) and len(v) == 2 and isinstance(v[1], str):
                    kw[k] = [v[0], _maya_home_path(v[1])]
            # a project in the user's Maya folder (~/maya): the kit's copy under <out>/kit_files/maya_home/
            return fn(*[_maya_home_path(a) if isinstance(a, str) else a for a in args], **kw)
        return ws
    return fn


_MEL = {}     # this run's kit MEL interpreter (maya.mel.eval of anything the stand-ins above don't cover)


def _kit_ma_path(path):
    full = os.path.abspath(str(path))
    if full.startswith(_FILES + os.sep):
        out = os.path.join(common.OUT, "kit_files", os.path.relpath(full, _FILES))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        return out
    return _maya_home_path(path)


class _MissingCommand(common.Unsupported, AttributeError):
    """A command missing from the shim: unsupported when called, and ``hasattr(cmds, name)`` is False (Maya's own
    answer for a command it doesn't have, 2630)."""


def make_cmds(use_adapters, adapted):
    shim = import_module(MODULE + ".command_line.cmds_shim")
    import blender_adapters

    class Cmds(types.ModuleType):
        def __getattr__(self, name):
            if name.startswith("__"):
                raise AttributeError(name)
            try:
                fn = getattr(shim, name)
            except AttributeError:
                pass
            else:
                return _redirected(name, fn)
            if use_adapters and name in blender_adapters.ADAPTERS:
                fn, how = blender_adapters.ADAPTERS[name]
                if [name, how] not in adapted:
                    adapted.append([name, how])
                return fn
            raise _MissingCommand(name)

    cmds = Cmds("maya.cmds")
    mel = types.ModuleType("maya.mel")

    def mel_eval(text):
        """maya.mel.eval: a stand-in keyed "mel:<first word>" in blender_adapters.ADAPTERS, else unsupported."""
        # several plain statements ("performSetOffsetObject; performSetHierarchyRoot;"): each in turn
        parts = [p.strip() for p in text.split(";") if p.strip()]
        if len(parts) > 1 and not any(c in text for c in '{}"()'):
            res = None
            for p in parts:
                res = mel_eval(p)
            return res
        word = text.strip().split()[0].rstrip(";") if text.strip() else ""
        # MEL function-call syntax with an empty argument list or array: texStackShells({}) == texStackShells
        if "(" in word and text.strip().rstrip(";").strip() == word and word.endswith(")") and \
                word[word.index("(") + 1:-1].strip() in ("", "{}"):
            text = word = word[:word.index("(")]
        # a bare runtime command the kit's shim has natively (Maya registers runtime commands as commands), or a
        # MEL procedure the shim lists in MEL_PROCS (texGatherShells ...)
        if word and text.strip().rstrip(";").strip() == word and hasattr(shim, word) and (
                word[:1].isupper() or word in getattr(shim, "MEL_PROCS", ())):
            return getattr(shim, word)()
        # a MEL procedure the shim lists in MEL_PROCS, with its arguments (performMaxInfluences 0)
        if word and word in getattr(shim, "MEL_PROCS", ()) and hasattr(shim, word):
            return getattr(shim, word)(*text.strip().rstrip(";").split()[1:])
        key = "mel:" + word
        if use_adapters and key in blender_adapters.ADAPTERS:
            fn, how = blender_adapters.ADAPTERS[key]
            if [key, how] not in adapted:
                adapted.append([key, how])
            return fn(text)
        return kit_mel(text)

    def kit_mel(text):
        """Any other MEL: the kit's MEL interpreter (mel/), its commands = this run's maya.cmds (adapters too)."""
        interp = _MEL.get("interp")
        if interp is None:
            commands_mod = import_module(MODULE + ".mel.commands")
            interp_mod = import_module(MODULE + ".mel.interp")

            class Commands(commands_mod.ShimCommands):
                passthrough = (common.Unsupported,)

                def has(self, name):
                    return hasattr(cmds, name)

                def function(self, name):
                    return getattr(cmds, name)

            def unknown(_it, name, _args):
                raise common.Unsupported("mel " + name)
            interp = interp_mod.Interpreter(commands=Commands(shim=cmds))
            interp.unknown.append(unknown)
            _MEL["interp"] = interp
        values = import_module(MODULE + ".mel.values")
        try:
            return values.to_python(interp.run(text))
        except values.MelError as ex:
            py = getattr(ex, "python", None)
            if isinstance(py, TypeError) and "Invalid flag" in str(py):
                raise py from None              # the shim lacks a flag: "unsupported: <cmd>: Invalid flag" (harness)
            where = "line %s: " % ex.line if ex.line else ""
            raise RuntimeError("Error occurred during execution of MEL script\n" + where + ex.message) from None
    mel.eval = mel_eval
    maya = types.ModuleType("maya")
    maya.cmds = cmds
    maya.mel = mel
    maya.__path__ = []
    sys.modules["maya"] = maya
    sys.modules["maya.cmds"] = cmds
    sys.modules["maya.mel"] = mel
    # Maya's Render Setup Python API: the kit's command_line/render_setup.py, when it has one
    try:
        rs = import_module(MODULE + ".command_line.render_setup")
    except ImportError:
        rs = None
    if rs is not None:
        parent = maya
        for part in ("app", "renderSetup", "model"):
            pkg = types.ModuleType(parent.__name__ + "." + part)
            pkg.__path__ = []
            setattr(parent, part, pkg)
            sys.modules[pkg.__name__] = pkg
            parent = pkg
        parent.renderSetup = rs
        sys.modules[parent.__name__ + ".renderSetup"] = rs
    # Maya's stereo camera rig API (maya.app.stereo.stereoCameraRig): the kit's command_line/stereo_camera_rig.py
    try:
        stereo = import_module(MODULE + ".command_line.stereo_camera_rig")
    except ImportError:
        stereo = None
    if stereo is not None:
        app = sys.modules.get("maya.app")
        if app is None:
            app = types.ModuleType("maya.app")
            app.__path__ = []
            maya.app = app
            sys.modules["maya.app"] = app
        pkg = types.ModuleType("maya.app.stereo")
        pkg.__path__ = []
        pkg.stereoCameraRig = stereo
        app.stereo = pkg
        sys.modules["maya.app.stereo"] = pkg
        sys.modules["maya.app.stereo.stereoCameraRig"] = stereo
    # Maya's MASH Python API (MASH.api): the kit's command_line/mash_api.py (tag mash)
    try:
        mash_api = import_module(MODULE + ".command_line.mash_api")
    except ImportError:
        mash_api = None
    if mash_api is not None:
        mash_pkg = types.ModuleType("MASH")
        mash_pkg.__path__ = []
        mash_pkg.api = mash_api
        sys.modules["MASH"] = mash_pkg
        sys.modules["MASH.api"] = mash_api
    # Maya's XGen Python API (import xgenm): the kit's command_line/xgenm_api.py (legacy collections, tag groom)
    try:
        sys.modules["xgenm"] = import_module(MODULE + ".command_line.xgenm_api")
    except ImportError:
        pass
    # MtoA's Python package (mtoa.core / mtoa.utils / mtoa.aovs): the kit's command_line/mtoa_api.py (tag arnold)
    try:
        import_module(MODULE + ".command_line.mtoa_api").install_modules(sys.modules)
    except ImportError:
        pass
    return cmds


def import_via_kit(path):
    """File > Import (allset.file_import, Best Guess, Maya Units and Axes on): {status, error, unsupported}."""
    info = {"status": "ok", "error": None, "unsupported": []}
    if not os.path.exists(path):
        return dict(info, status="error", error="no Maya export %s (run run_maya.py first)" % path)
    try:
        res = bpy.ops.allset.file_import('EXEC_DEFAULT', filepath=path, import_type='AUTO', maya_conversion=True)
        if 'FINISHED' not in res:
            info.update(status="error", error="allset.file_import returned %s" % sorted(res))
        bpy.context.view_layer.update()
    except Exception:
        info.update(status="error", error=traceback.format_exc().strip().splitlines()[-1],
                    traceback=traceback.format_exc())
    return info


def _drop(path, why):
    for p in (path, os.path.splitext(path)[0] + ".mtl"):
        if os.path.exists(p):
            os.remove(p)
    return "not exported: shim run %s" % why


_EXPORT_TYPE = {"fbx": "FBX", "obj": "OBJ", "abc": "ABC", "usd": "USD", "ma": "MA"}


def export_via_kit(path, fmt):
    """File > Export All (allset.file_export_all, Maya preset) after the shim run; "ok" or the error."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        os.remove(path)
    try:
        if bpy.context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        res = bpy.ops.allset.file_export_all('EXEC_DEFAULT', filepath=path, export_type=_EXPORT_TYPE[fmt],
                                             maya_conversion=True)
        if 'FINISHED' not in res:
            return "allset.file_export_all returned %s" % sorted(res)
        return "ok" if os.path.exists(path) else "no file written"
    except Exception:
        return traceback.format_exc().strip().splitlines()[-1]


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    path, out = argv[0], argv[1]
    use_adapters = "--no-adapters" not in argv
    name = os.path.splitext(os.path.basename(path))[0]
    _RUN["scenario"] = name
    desc, parity = common.header(path)
    data = {"scenario": name, "description": desc, "parity": parity, "app": "blender",
            "version": bpy.app.version_string, "date": common.now()}
    try:
        prefs = setup()
        data["setup"] = {"display_up_axis": prefs.display_up_axis, "maya_units": prefs.maya_units}
        adapted = []
        cmds = make_cmds(use_adapters, adapted)
        # the kit's .ma writes (file -save / -exportAll of a .ma) of a path under files/ go to <out>/kit_files/:
        # files/ holds Maya's own .ma (references, interop sources)
        mel_ops = import_module(MODULE + ".command_line.cmds_mel_ops")
        mel_ops.MA_PATH_HOOK = _kit_ma_path
        # the kit's default project is Maya's (~/maya/projects/default): images the kit writes there (nCloth
        # Convert Vertex to Texture Map, PSD conversion) would land beside GUI Maya's own; open the kit's copy of
        # that project under <out>/kit_files/maya_home/ (private to this scenario) instead
        cmds.workspace(os.path.join(_MAYA_HOME, "projects", "default"), newWorkspace=True)
        fmt = argv[argv.index("--import") + 1] if "--import" in argv else None
        if fmt:
            # file interop: the kit's File > Import (Maya preset) of the file Maya wrote, instead of the body
            g, info = {}, import_via_kit(common.import_file(name, fmt))
            data.update(scenario="%s@%s" % (name, fmt), format=fmt)
        else:
            g, info = common.run_scenario(path)
        data["adapted"] = adapted
        try:
            import dump_blender
            data.update(dump_blender.dump(cmds, parity.get("dump") or ()))
        except Exception:
            data["dump_error"] = traceback.format_exc()
        data["outputs"] = common.outputs(g)
        data.update(info)
        if fmt == "fbx" and info["status"] == "ok":
            # round trip for the reverse check when the shim run can't build the scene
            data["reexport_roundtrip"] = {f: export_via_kit(common.reexport_file(name, f, roundtrip=True), f)
                                          for f in common.reexport_formats(parity)}
        if not fmt and common.reexport_formats(parity):
            # only a complete shim run is re-exported (a stale file from an earlier run is removed)
            data["reexport"] = {f: export_via_kit(common.reexport_file(name, f), f) if info["status"] == "ok"
                                else _drop(common.reexport_file(name, f), info["status"])
                                for f in common.reexport_formats(parity)}
    except Exception:
        data.update({"status": "error", "error": traceback.format_exc().strip().splitlines()[-1],
                     "traceback": traceback.format_exc()})
    common.write_json(out, data)
    sys.stdout.flush()
    os._exit(0)       # skip Blender's exit (faster; nothing to save)


main()
