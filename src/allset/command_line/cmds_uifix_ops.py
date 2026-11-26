# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, uifix lane (commands the parity UI layer found missing; values from Maya 2027.3):

- ``timeControl -q / -e -sound <audio node> -displaySound <bool>``: the sound the Time Slider displays (scene
  ``TS_SOUND``). ``sound`` alone doesn't display it (Maya); Audio > Import Audio does (operators/menu_items).
- Playback > Set Range to > Sound Length (``PlaybackRangeSound``): the playback range spans the sound the Time Slider
  displays, from its offset to its end; no displayed sound: the range stays (Maya 2027.3 GUI, parity 2672).
- Hypershade > File > Export Selected Network (``HypershadeExportSelectedNetwork``): Maya opens the Export Selection
  file dialog; a script can't answer it, so the scene is left as it was (parity 2761). The menu item writes the file
  (operators/uifix_z_ops.ALLSET_OT_hs_export_network, ``export_network``).
- Modify > Asset > Publish Node (``PublishNode``): each selected asset member is published under the name Maya's
  prompt asks for (default "name") and bound to it (parity 3100). ``containerPublish -q -publishNode`` lists the
  published names only, without their types (Maya).
- Trax Editor > Modify > Match Clips (``performMatchClip 0``): Maya's checks with the saved Match Clips options: no
  match node -> "No match node specified for <character>", a match node that isn't one of the character's objects ->
  "Invalid character or match element selected.", no offset object (clip ghost root) -> "No offset object has been
  specified for the selected character." (measured in mayapy, parity 2917). Past the checks the two picked clips are
  matched like ``clipMatching`` (cmds_gaps_trax_ops): the later one's start onto the earlier one's end at the match
  node, with the option's Match Translation / Rotation (0 None, 1 Full, 2 Projected). Which clip moves and the
  option defaults are the docs' description, not a GUI recording (the GUI run raised at the checks).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["containerPublish"]
_RUNTIME = ["PlaybackRangeSound", "HypershadeExportSelectedNetwork", "PublishNode"]
_PROCS = ["performMatchClip"]
__all__ = _WRAPPED + _RUNTIME + _PROCS + ["timeControl"]
MEL_PROCS = tuple(_PROCS)

_BASE = {}
TS_SOUND = "allset_ts_sound"          # scene: the audio node (sound strip name) the Time Slider displays
PUBLISH_DEFAULT = "name"              # Maya's Publish Node prompt text
# Trax Editor > Modify > Match Clips options (Maya's factory values: no match node picked)
MATCH_OPTIONS = {"match_node": "", "translation": 1, "rotation": 1}
MSG_NO_MATCH = "No match node specified for {}"
MSG_BAD_MATCH = "Invalid character or match element selected."
MSG_NO_OFFSET = "No offset object has been specified for the selected character."
MSG_MATCH_PICK = "Select two clips to match."


def _extend_shim():
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- Time Slider sound -----------------------------------------------------------------------------------------------

def displayed_sound(scene=None):
    """The sound strip the Time Slider displays, or None."""
    scene = scene or bpy.context.scene
    name = scene.get(TS_SOUND)
    if not name:
        return None
    return next((s for s in _scene_sounds(scene) if s.name == name), None)


def _scene_sounds(scene):
    from .. import compat
    if scene.sequence_editor is None:
        return []
    return [s for s in compat.strips(scene.sequence_editor) if s.type == 'SOUND']


def display_sound(scene, name):
    """Show ``name`` in the Time Slider (None / "" = no sound)."""
    if name:
        scene[TS_SOUND] = str(name)
    elif TS_SOUND in scene:
        del scene[TS_SOUND]


def timeControl(*args, **kwargs):
    """``timeControl [-q | -e] -sound <audio node> -displaySound <bool>``: the Time Slider's displayed sound."""
    f = _Flags("timeControl", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    sound = f.get("sound", "s", None)
    show = f.get("displaySound", "ds", None)
    for long_name, short in (("forceRedraw", "fr"), ("forceRefresh", "frf"), ("globalTime", "gt"),
                             ("range", "rng"), ("rangeVisible", "rv"), ("mainListConnection", "mlc")):
        f.get(long_name, short, None)
    f.done()
    scene = bpy.context.scene
    if query:
        if sound is not None:
            s = displayed_sound(scene)
            return s.name if s is not None else ""
        if show is not None:
            return displayed_sound(scene) is not None
        return None
    if not edit:
        return "timeControl1"
    if sound is not None:
        name = str(sound)
        if name and _shim.objExists(name) is False:
            raise RuntimeError(f"timeControl: No object matches name: {name}")
        if show is None or show:
            display_sound(scene, name)
        else:
            scene["allset_ts_sound_hidden"] = name
    if show is not None:
        if show and not scene.get(TS_SOUND) and scene.get("allset_ts_sound_hidden"):
            display_sound(scene, scene["allset_ts_sound_hidden"])
        elif not show and scene.get(TS_SOUND):
            scene["allset_ts_sound_hidden"] = scene[TS_SOUND]
            display_sound(scene, None)
    return None


def sound_range(scene):
    """(first, last) playback frame of the displayed sound: its offset to its end frame (offset + length, Maya's
    ``endFrame``), or None."""
    s = displayed_sound(scene)
    if s is None:
        return None
    return float(s.frame_final_start), float(s.frame_final_end)


def PlaybackRangeSound(*args, **kwargs):
    """Playback > Set Range to > Sound Length: the range of the sound the Time Slider displays (none: unchanged)."""
    _runtime("PlaybackRangeSound", args, kwargs)
    span = sound_range(bpy.context.scene)
    if span is not None:
        _shim.playbackOptions(min=span[0], max=span[1])
    return None


# --- Hypershade > File > Export Selected Network ------------------------------------------------------------------------

def HypershadeExportSelectedNetwork(*args, **kwargs):
    """Hypershade > File > Export Selected Network: Maya asks for the file (Export Selection dialog); from a script
    nothing answers it, so nothing is written and the scene stays as it was."""
    _runtime("HypershadeExportSelectedNetwork", args, kwargs)
    return None


def export_network(path, materials, cmds=None):
    """Write ``materials`` (Maya material names) with their shading groups as Maya ASCII at ``path`` (the kit's .ma
    writer: shader type and colour; Maya's own file also holds the upstream texture nodes)."""
    from ..mel import ma_writer
    if cmds is None:
        cmds = _shim
    if not materials:
        raise RuntimeError("Nothing selected to export.")
    if path.lower().endswith(".mb"):
        raise RuntimeError("The kit writes Maya ASCII only: save as .ma (Maya opens it and can save it as .mb)")
    w = ma_writer.Writer(cmds)
    w.header(path)
    w.materials_out = []
    for mat in materials:
        try:
            sgs = [s for s in (cmds.listConnections(mat + ".outColor", source=False, destination=True) or [])
                   if cmds.nodeType(s) == "shadingEngine"]
        except (RuntimeError, ValueError):       # a material no shading group uses (no surface)
            sgs = []
        w.materials_out.append((sgs[0] if sgs else mat + "SG", mat))
    w.write_materials()
    import os
    text = "\n".join(w.out + w.connects) + f"\n// End of {os.path.basename(path)}\n"
    os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


# --- Modify > Asset > Publish Node ---------------------------------------------------------------------------------------

def publish_node(name):
    """Publish every selected asset member under ``name`` and bind it (Maya: one name per asset)."""
    from . import cmds_cov15_ops
    if not name:
        raise RuntimeError("PublishNode: enter a name")
    done = []
    for asset, node in cmds_cov15_ops._selected_members("PublishNode"):
        _BASE["containerPublish"](asset, publishNode=(name, ""))
        _BASE["containerPublish"](asset, bindNode=(name, node))
        done.append((asset, node))
    return done


def PublishNode(*args, **kwargs):
    """Modify > Asset > Publish Node: the selected asset member published and bound under the name Maya's prompt
    asks for; a script takes the prompt's default ("name")."""
    _runtime("PublishNode", args, kwargs)
    publish_node(PUBLISH_DEFAULT)
    return None


def containerPublish(*args, **kwargs):
    """``containerPublish -q -publishNode`` lists the published names only, never their types (Maya 2027.3,
    measured in mayapy: published ("pub", "") and ("pub2", "transform") query as ['pub', 'pub2'])."""
    res = _BASE["containerPublish"](*args, **kwargs)
    if (kwargs.get("query") or kwargs.get("q")) and (kwargs.get("publishNode") or kwargs.get("pn")) and res:
        res = list(res[0::2]) or None
    return res


# --- Trax Editor > Modify > Match Clips ----------------------------------------------------------------------------------

def match_clips(options=None):
    """Maya's Match Clips with ``options`` (MATCH_OPTIONS): the checks Maya makes, in its order."""
    from ..operators import character_sets as cs
    from . import cmds_trax_ops
    opts = {**MATCH_OPTIONS, **(options or {})}
    scene = bpy.context.scene
    ks = cs.current(scene)
    if ks is None:
        raise RuntimeError(cmds_trax_ops.MSG_NO_CHARACTER)
    char = ks.bl_label
    node = str(opts.get("match_node") or "")
    if not node:
        raise RuntimeError(MSG_NO_MATCH.format(char))
    members = {str(m).split(".", 1)[0] for m in (_shim.character(char, q=True) or [])}
    if node not in members:
        raise RuntimeError(MSG_BAD_MATCH)
    if not (scene.get(cmds_trax_ops.ROOT) or {}).get(char):
        raise RuntimeError(MSG_NO_OFFSET)
    from ..operators import trax_clips
    from . import cmds_gaps_trax_ops
    picked = []
    for ob, _tr, st in trax_clips.clip_strips(scene):
        if st.select and st.name not in [p.name for p in picked]:
            picked.append(st)
    if len(picked) != 2:
        raise RuntimeError(MSG_MATCH_PICK)
    dst, src = sorted(picked, key=lambda st: st.frame_start)
    cmds_gaps_trax_ops.clipMatching(char, node, clipSrc=(src.name, 0.0), clipDst=(dst.name, 1.0),
                                    matchTranslation=int(opts.get("translation", 1)),
                                    matchRotation=int(opts.get("rotation", 1)))
    return None


def performMatchClip(option_box=0, *args):
    """``performMatchClip 0``: Match Clips with the saved options (1 = its option box, not in a script)."""
    if str(option_box).strip() not in ("0", "", "False"):
        return None
    return match_clips()
