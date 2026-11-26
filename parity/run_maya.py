"""Record golden results in real Maya (headless).

    /usr/autodesk/maya2027/bin/mayapy parity/run_maya.py [-k pattern[,pattern]]

One fresh scene per scenario (file -new -force); writes parity/golden/<name>.json.
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402


PLUGINS = ["Unfold3D", "modelingToolkit", "polyBoolean", "matrixNodes", "quatNodes"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-k", help="only scenarios whose name contains this (comma: any of several)")
    ap.add_argument("--reimport", action="store_true",
                    help="no goldens: import the kit's re-exported files (PARITY reexport) and dump out_reimport/")
    args = ap.parse_args()
    import maya.standalone
    maya.standalone.initialize(name="python")
    import maya.cmds as cmds
    for plug in PLUGINS:          # loaded in a default Maya GUI session (u3d* UV commands, polyPlatonic, booleans)
        try:
            cmds.loadPlugin(plug, quiet=True)
        except Exception as ex:
            print("plug-in %s not loaded: %s" % (plug, ex))
    import dump_maya
    version = cmds.about(version=True)
    full = cmds.about(installedVersion=True)
    if args.reimport:
        reimport(args.k, cmds, dump_maya)
        maya.standalone.uninitialize()
        return
    import io_maya
    for name, path in common.scenario_files(args.k):
        cmds.file(new=True, force=True)
        desc, parity = common.header(path)
        g, info = common.run_scenario(path)
        try:
            data = dump_maya.dump(parity.get("dump") or ())
        except Exception as ex:
            data = {"dump_error": repr(ex)}
        data.update({"scenario": name, "description": desc, "parity": parity, "app": "maya",
                     "version": version, "installed": full, "date": common.now(), "outputs": common.outputs(g)})
        data.update(info)
        exported = {}
        for fmt in common.import_formats(parity):      # file interop: Maya writes the scene for the kit to import
            try:
                err = io_maya.export(fmt, common.import_file(name, fmt))
            except Exception as ex:
                err = repr(ex)
            exported[fmt] = err or "ok"
        if exported:
            data["exported"] = exported
        common.write_json(os.path.join(common.GOLDEN, name + ".json"), data)
        print("%-28s %s %s" % (name, info["status"], info.get("error") or ""), flush=True)
    maya.standalone.uninitialize()


def reimport(pattern, cmds, dump_maya):
    """The kit's File > Export (Maya preset) read back by Maya's File > Import: out_reimport/<name>@<fmt>.json."""
    import io_maya
    for name, path in common.scenario_files(pattern):
        desc, parity = common.header(path)
        for fmt in common.import_formats(parity):
            # control: Maya's own round trip (Maya -> file -> Maya) shows what the format itself loses
            src = common.import_file(name, fmt)
            out = os.path.join(common.OUT_REIMPORT, "%s@ctl-%s.json" % (name, fmt))
            data = {"scenario": name, "app": "maya-control", "format": fmt, "file": src, "date": common.now(),
                    "status": "ok", "error": None, "unsupported": []}
            cmds.file(new=True, force=True)
            try:
                io_maya.import_file(fmt, src)
                data.update(dump_maya.dump(parity.get("dump") or ()))
            except Exception as ex:
                data.update(status="error", error="Maya import: %r" % ex)
            common.write_json(out, data)
            print("%-28s %s %s" % ("%s@ctl-%s" % (name, fmt), data["status"], data.get("error") or ""), flush=True)
        for fmt in common.reexport_formats(parity):
            src = common.reexport_file(name, fmt)
            out = os.path.join(common.OUT_REIMPORT, "%s@%s.json" % (name, fmt))
            data = {"scenario": name, "description": desc, "parity": parity, "app": "maya-reimport",
                    "format": fmt, "file": src, "date": common.now(), "status": "ok", "error": None,
                    "unsupported": []}
            data["source"] = "the kit's shim run of the scenario"
            if not os.path.exists(src) and os.path.exists(common.reexport_file(name, fmt, roundtrip=True)):
                src = common.reexport_file(name, fmt, roundtrip=True)
                data.update(file=src, source="the kit's FBX import of Maya's file (round trip; the shim run "
                                             "did not complete)")
            cmds.file(new=True, force=True)
            if not os.path.exists(src):
                data.update(status="error", error="no kit export %s (shim run incomplete and no round trip)" % src)
            else:
                try:
                    io_maya.import_file(fmt, src)
                    data.update(dump_maya.dump(parity.get("dump") or ()))
                except Exception as ex:
                    data.update(status="error", error="Maya import: %r" % ex)
            common.write_json(out, data)
            print("%-28s %s %s" % ("%s@re-%s" % (name, fmt), data["status"], data.get("error") or ""), flush=True)


if __name__ == "__main__":
    main()
