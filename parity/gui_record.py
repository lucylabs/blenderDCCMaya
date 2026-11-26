"""Record chosen scenarios in GUI Maya (not mayapy), for rows where headless Maya behaves differently from the
interactive application (e.g. IK handle snapping, runtime commands that only act with a UI).

    DISPLAY=:0 __GLX_VENDOR_LIBRARY_NAME=nvidia TMPDIR=/tmp maya -command \
      'python("import sys; sys.argv=[\"gui\", \"973_,974_\"]; exec(open(\"/DATA/lucylabs/experiments/BlenderDCC/parity/gui_record.py\").read())")'

Writes parity/golden_gui/<name>.json with the same dump as run_maya.py, then quits Maya.
Public maya.cmds / OpenMaya only.
"""

import os
import sys
import traceback

HERE = "/DATA/lucylabs/experiments/BlenderDCC/parity"
sys.path.insert(0, HERE)

import maya.cmds as cmds  # noqa: E402


def record(pattern):
    import common
    import dump_maya
    out_dir = os.path.join(HERE, "golden_gui")
    os.makedirs(out_dir, exist_ok=True)
    version = cmds.about(version=True)
    for name, path in common.scenario_files(pattern):
        cmds.file(new=True, force=True)
        if "_uve_" in name:
            # UV Editor commands act on the open UV Editor (an artist runs them from it)
            import maya.mel as mel
            mel.eval("TextureViewWindow")
            cmds.refresh(force=True)
        if "_al_merge" in name:
            # Merge Layers acts on the Animation Layer Editor's selection: the Channel Box / Layer Editor Anim tab
            # must exist (an artist merges from it)
            import maya.mel as mel
            for c in ('if (!`isChannelBoxVisible`) ToggleChannelsLayers;', 'ChannelBoxLayerEditor',
                      'setChannelBoxLayerEditorTab "Anim"', 'layerEditorShowAnimationTab'):
                try:
                    mel.eval(c)
                except Exception:
                    pass
            cmds.refresh(force=True)
        desc, parity = common.header(path)
        g, info = common.run_scenario(path)
        cmds.refresh(force=True)          # let the UI-side callbacks (snapping, evaluation) run like an artist's session
        try:
            data = dump_maya.dump(parity.get("dump") or ())
        except Exception as ex:
            data = {"dump_error": repr(ex)}
        data.update({"scenario": name, "description": desc, "parity": parity, "app": "maya-gui",
                     "version": version, "date": common.now(), "outputs": common.outputs(g)})
        data.update(info)
        common.write_json(os.path.join(out_dir, name + ".json"), data)


def run():
    try:
        record(sys.argv[1] if len(sys.argv) > 1 else None)
    except Exception:
        with open(os.path.join(HERE, "golden_gui", "error.txt"), "w") as f:
            f.write(traceback.format_exc())
    cmds.quit(force=True)


cmds.evalDeferred(run, lowestPriority=True)
