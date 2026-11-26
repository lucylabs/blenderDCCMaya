# SPDX-License-Identifier: GPL-3.0-or-later
"""The scene's time settings across a Maya <-> Blender switch (artist feedback: the frame range must never change
when the mode changes; only how the time slider shows it may).

Maya's animation range is the scene's frame start / end, its playback range the preview range (``use_preview_range``
off: playback = animation range); fps, the current frame and the frame step are the scene's too. A switch only
registers / unregisters the Maya mode modules and swaps workspaces, so nothing should write them; this guard makes
it a rule: ``snapshot`` before the switch, ``restore`` right after it and once more after the layout timers of the
switch have run (``restore_later``), for every scene of the open file. A file opened meanwhile (another
scene datablock, e.g. the new Maya scene the welcome flow opens on an untouched file) is left alone.
"""

import bpy

FIELDS = ("frame_start", "frame_end", "frame_preview_start", "frame_preview_end", "use_preview_range",
          "frame_current", "frame_step")
RENDER = ("fps", "fps_base")
LATER = (0.5, 2.0)          # seconds after the switch: the layout timers (switch_layout, switch_keep) have run


def snapshot():
    """{scene name: values} of every scene, plus the file it belongs to."""
    out = {"file": bpy.data.filepath, "scenes": {}}
    for sc in bpy.data.scenes:
        vals = {f: getattr(sc, f) for f in FIELDS}
        vals.update({"render." + f: getattr(sc.render, f) for f in RENDER})
        vals["frame_subframe"] = sc.frame_subframe
        out["scenes"][sc.name_full] = vals
        out.setdefault("ptr", {})[sc.name_full] = sc.session_uid
    return out


def changed(snap):
    """[(scene name, field, before, now)] of the values that differ from ``snap`` (same file only)."""
    if snap is None or snap.get("file") != bpy.data.filepath:
        return []
    out = []
    for name, vals in snap["scenes"].items():
        sc = bpy.data.scenes.get(name)
        if sc is None or sc.session_uid != snap.get("ptr", {}).get(name):
            continue                # another file (a new Maya scene replaced the untouched one): not ours
        for k, v in vals.items():
            now = getattr(sc.render, k[7:]) if k.startswith("render.") else getattr(sc, k)
            if now != v:
                out.append((name, k, v, now))
    return out


def _set_pair(sc, lo_attr, hi_attr, lo, hi):
    """Write a start / end pair in the order Blender's clamping keeps (end first when moving up)."""
    if lo > getattr(sc, hi_attr):
        setattr(sc, hi_attr, hi)
        setattr(sc, lo_attr, lo)
    else:
        setattr(sc, lo_attr, lo)
        setattr(sc, hi_attr, hi)


def restore(snap):
    """Put back every value that differs from ``snap``. Returns the number of values written."""
    diff = changed(snap)
    if not diff:
        return 0
    for name in {d[0] for d in diff}:
        sc = bpy.data.scenes.get(name)
        vals = snap["scenes"][name]
        for k in RENDER:
            if getattr(sc.render, k) != vals["render." + k]:
                setattr(sc.render, k, vals["render." + k])
        if (sc.frame_start, sc.frame_end) != (vals["frame_start"], vals["frame_end"]):
            _set_pair(sc, "frame_start", "frame_end", vals["frame_start"], vals["frame_end"])
        if (sc.frame_preview_start, sc.frame_preview_end) != (vals["frame_preview_start"], vals["frame_preview_end"]):
            _set_pair(sc, "frame_preview_start", "frame_preview_end", vals["frame_preview_start"],
                      vals["frame_preview_end"])
        for k in ("use_preview_range", "frame_step"):
            if getattr(sc, k) != vals[k]:
                setattr(sc, k, vals[k])
        if sc.frame_current != vals["frame_current"] or sc.frame_subframe != vals["frame_subframe"]:
            sc.frame_set(vals["frame_current"], subframe=vals["frame_subframe"])
    return len(diff)


_pending = []


def _later():
    snap = _pending[0] if _pending else None
    if snap is not None:
        restore(snap)
        snap["_runs"] = snap.get("_runs", 0) + 1
        if snap["_runs"] < len(LATER):
            return LATER[snap["_runs"]] - LATER[snap["_runs"] - 1]
    _pending.clear()
    return None


def restore_later(snap):
    """``restore`` again once the switch's layout timers have run (GUI only)."""
    if bpy.app.background:
        return
    _pending[:] = [snap]
    if bpy.app.timers.is_registered(_later):
        bpy.app.timers.unregister(_later)
    bpy.app.timers.register(_later, first_interval=LATER[0])
