# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uirest lane e (parity/ui, GUI Maya 2027.3 editor menu recordings,
parity/ui/out/editors/maya_editors.jsonl); same spec as operators/option_windows_spec.py.

Editor menus: Graph Editor / Dope Sheet (Edit key windows without the main menu's Objects / Hierarchy / Channels
rows, Keys > Remove Key, Curves filters, Tangents > Auto Custom, View > Show Buffer Curves), UV Editor (View display
windows, Textures > Checker Map, Edit > Pin Selection, Modify > Match Grid / Map Border / Symmetrize,
UV Sets) and Shape Editor (Flip / Mirror Target, Set as Combination Target, In-Between and Combination targets).

Where the UV Editor runs the main UV menu's command (Cylindrical, Spherical, Camera-based, Normal-based, Contour
Stretch) its box opens that command's window (``_also``: the same window, the same saved values, like Maya's shared
option variables).
"""

import math

import bpy

from .option_windows_spec import F, Window

# --- Graph Editor / Dope Sheet: helpers -------------------------------------------------------------------------

_GE, _DS = "Graph Editor", "Dope Sheet"
_SCOPE = {"objects": "Selected", "hierarchy": "Selected", "channels": "All keyable", "driven": False, "shapes": True}
_TIME = ("All", "Start/End", "Time Slider")


def _gke():
    from . import graph_key_edits
    return graph_key_edits


def _edit():
    from . import option_windows_edit
    return option_windows_edit


def _range_fields(items=_TIME, label="Time range:", default=None, start=0.0, end=10.0):
    return [F("time_range", label, "enum", default or items[0], items=items),
            F("start", "Start time:", "float", start, lo=-1e6, hi=1e6),
            F("end", "End time:", "float", end, lo=-1e6, hi=1e6)]


def _custom_enabled(custom=("Start/End", "Custom")):
    def enabled(values, name):
        return name not in ("start", "end") or values.get("time_range") in custom
    return enabled


def _span(context, v):
    """(start, end) of a window's Time range: None = no limit (All / Selection)."""
    mode = v.get("time_range")
    sc = context.scene
    if mode in ("Start/End", "Custom"):
        a, b = float(v["start"]), float(v["end"])
        return (min(a, b), max(a, b))
    if mode in ("Time Slider", "Playback"):
        return ((sc.frame_preview_start, sc.frame_preview_end) if sc.use_preview_range
                else (sc.frame_start, sc.frame_end))
    if mode == "Frame":
        t = sc.frame_current + sc.frame_subframe
        return (t, t)
    return None


class _KeySelection:
    """Maya's Time range of a curve filter as the editor's key selection while the filter runs: Selection keeps the
    selected keys, All selects every key of the shown curves, Start/End and Time Slider the keys inside; the
    selection is put back afterwards."""

    EPS = 1e-4

    def __init__(self, context, v):
        self.context, self.v = context, v

    def __enter__(self):
        mode = self.v.get("time_range", "Selection")
        curves = [fc for fc in _gke().editor_curves(self.context) if not fc.lock]
        self.saved = [(kp, kp.select_control_point) for fc in curves for kp in fc.keyframe_points]
        if mode == "Selection":
            return self
        span = _span(self.context, self.v)
        for fc in curves:
            fc.select = True
            for kp in fc.keyframe_points:
                kp.select_control_point = span is None or span[0] - self.EPS <= kp.co.x <= span[1] + self.EPS
        return self

    def __exit__(self, *exc):
        if self.v.get("time_range", "Selection") == "Selection":
            return False
        for kp, sel in self.saved:
            try:
                kp.select_control_point = sel
            except ReferenceError:       # a key the filter removed
                pass
        return False


def _need_editor(context):
    if not _gke().in_key_editor(context):
        raise RuntimeError("Open the Graph Editor and select keys first.")


def _need_graph(context):
    space = getattr(context, "space_data", None)
    if space is None or space.type != 'GRAPH_EDITOR':
        raise RuntimeError("This filter works in the Graph Editor.")


def _done(context):
    for area in context.screen.areas if context.screen else ():
        area.tag_redraw()
    return {'FINISHED'}


# --- Edit: Cut / Copy / Delete / Scale / Snap (the editor windows) ---------------------------------------------
# Maya's editor key windows have no Objects / Hierarchy / Channels / Driven / Shapes rows: they act on the selected
# keys, else on the curves the editor shows (the selected objects' curves).

def _scoped(run):
    def scoped(context, v):
        return run(context, {**_SCOPE, **v})
    return scoped


def _delete_enabled(values, name):
    if name in ("start", "end"):
        return values["time_range"] == "Start/End"
    if name in ("method", "adjustment", "connect"):
        return values["time_range"] != "All"
    return True


def _snap_enabled(values, name):
    if name in ("start", "end"):
        return values["time_range"] == "Start/End"
    if name == "time_multiple":
        return values["snap"] in ("Times", "Both")
    if name == "value_multiple":
        return values["snap"] in ("Values", "Both")
    return True


def _editor_paths(edit):
    return (f"{_GE}/Edit/{edit}", f"{_DS}/Edit/{edit}")


def _key_windows():
    e = _edit()
    tail = [F("method", "Method:", "enum", "Keys", items=("Keys", "Segments", "Range")),
            F("adjustment", "Adjustment:", "enum", "None", items=("None", "Collapse")),
            F("connect", "Connect:", "bool", False)]
    return [
        Window("e_cut_keys", "Cut Keys Options", "Cut Keys", None, _range_fields() + tail, _scoped(e._run_cut),
               paths=_editor_paths("Cut"), enabled=e._cut_copy_enabled, missing=(e._CONTROL_POINTS,)),
        Window("e_copy_keys", "Copy Keys Options", "Copy Keys", None, _range_fields() + tail[:1],
               _scoped(e._run_copy), paths=_editor_paths("Copy"), enabled=e._cut_copy_enabled,
               missing=(e._CONTROL_POINTS,)),
        Window("e_delete_keys", "Delete Keys Options", "Delete Keys", None, _range_fields() + list(e._DELETE_TAIL),
               _scoped(e._run_delete), paths=_editor_paths("Delete"), enabled=_delete_enabled,
               missing=(e._CONTROL_POINTS,)),
        Window("e_scale_keys", "Scale Keys Options", "Scale Keys", None, _range_fields() + [
            F("method", "Method:", "enum", "Scale/Pivot", items=("Scale/Pivot", "Start/End")),
            F("only_specified", "Only scale specified keys:", "bool", True),
            F("time_scale_pivot", "Time scale/pivot:", "float2", (1.0, 0.0)),
            F("value_scale_pivot", "Value scale/pivot:", "float2", (1.0, 0.0)),
            F("new_start_end", "New start/end times:", "float2", (1.0, 10.0))], _scoped(e._run_scale),
            paths=_editor_paths("Scale"), enabled=e._scale_enabled, missing=(e._CONTROL_POINTS,)),
        Window("e_snap_keys", "Snap Keys Options", "Snap Keys", None, _range_fields() + [
            F("snap", "Snap:", "enum", "Times", items=("Times", "Values", "Both")),
            F("time_multiple", "Snap times to multiple of:", "float", 1.0, lo=0.0, hi=1000.0),
            F("value_multiple", "Snap values to multiple of:", "float", 1.0, lo=0.0, hi=1000.0)],
            _scoped(e._run_snap), paths=_editor_paths("Snap"), enabled=_snap_enabled, missing=(e._CONTROL_POINTS,)),
    ]


# --- Keys > Remove Key ------------------------------------------------------------------------------------------

_REMOVE_RANGES = ("All", "Frame", "Playback", "Custom")
BOUNDARY = "Set key(s) at boundary:"


def _work_curves(context):
    """Maya Remove Key: the curves with selected keys, else every curve the editor shows."""
    g = _gke()
    picked = [fc for fc, _pts in g.selected_keys(context)]
    return picked or [fc for fc in g.editor_curves(context) if not fc.lock]


def remove_unsnapped(context, span):
    """Remove Key > Unsnapped inside ``span`` ((start, end) or None = all). Count of removed keys."""
    g = _gke()
    n = 0
    for fc in _work_curves(context):
        gone = [kp.co.x for kp in fc.keyframe_points if abs(kp.co.x - round(kp.co.x)) > g.EPS
                and (span is None or span[0] - g.EPS <= kp.co.x <= span[1] + g.EPS)]
        g._remove_at(fc, gone)
        n += len(gone)
    return n


def remove_by_time(context, mode, boundary):
    """Remove Key > Before / After Current Frame, Outside Selected Range, Ripple Delete with Maya's Set key(s) at
    boundary: on = a key at the current frame (Before / After) or at the range ends (Outside / Ripple) keeps the
    curve's value there before the keys go. Count of removed keys, or None when the range needs selected keys."""
    g = _gke()
    if mode in ("OUTSIDE", "RIPPLE"):
        if boundary:
            return g.remove_keys(context, mode)
        rng = g.selected_range(context)
        if rng is None:
            return None
        a, b = rng
        n = 0
        for fc in [fc for fc, _pts in g.selected_keys(context)]:
            if mode == "OUTSIDE":
                gone = [kp.co.x for kp in fc.keyframe_points if kp.co.x < a - g.EPS or kp.co.x > b + g.EPS]
                g._remove_at(fc, gone)
            else:
                gone = [kp.co.x for kp in fc.keyframe_points if a + g.EPS < kp.co.x < b - g.EPS]
                g._remove_at(fc, gone)
                for kp in sorted((kp for kp in fc.keyframe_points if kp.co.x >= b - g.EPS), key=lambda k: k.co.x):
                    g.time_keys._move(kp, a - b + (g.RIPPLE_GAP if abs(kp.co.x - b) < g.EPS else 0.0))
                fc.update()
            n += len(gone)
        return n
    if boundary:
        sc = context.scene
        frame = sc.frame_current + sc.frame_subframe
        for fc in _work_curves(context):
            if fc.keyframe_points and (fc.keyframe_points[0].co.x < frame - g.EPS if mode == "BEFORE"
                                       else fc.keyframe_points[-1].co.x > frame + g.EPS):
                g._ensure_key(fc, frame)
    return g.remove_keys(context, mode)


def _run_remove(mode):
    def run(context, v):
        _need_editor(context)
        if mode == "UNSNAPPED":
            remove_unsnapped(context, _span(context, v))
        elif mode == "REDUNDANT":
            with _KeySelection(context, dict(v, time_range=v["time_range"] if v["time_range"] != "All"
                                             else "Start/End", start=-1e7, end=1e7)):
                op = bpy.ops.graph.clean if context.space_data.type == 'GRAPH_EDITOR' else bpy.ops.action.clean
                op('EXEC_DEFAULT', channels=False)
        elif remove_by_time(context, mode, v["boundary"]) is None:
            raise RuntimeError("Could not apply the command. No range has been selected")
        return _done(context)
    return run


def _remove_windows():
    out = []
    for label, mode, title, command in (
            ("Unsnapped", "UNSNAPPED", "Remove Unsnapped Keys Options", "Remove Unsnapped"),
            ("Redundant Keys", "REDUNDANT", "Remove Redundant Keys Options", "Remove Redundant Keys")):
        out.append(Window(f"e_remove_{mode.lower()}", title, command, None,
                          _range_fields(_REMOVE_RANGES, "Time Range:"), _run_remove(mode),
                          paths=tuple(f"{ed}/Keys/Remove Key/{label}" for ed in (_GE, _DS)),
                          enabled=_custom_enabled()))
    for label, mode in (("Before Current Frame", "BEFORE"), ("After Current Frame", "AFTER"),
                        ("Outside Selected Range", "OUTSIDE"), ("Ripple Delete", "RIPPLE")):
        out.append(Window(f"e_remove_{mode.lower()}", f"{label} Options", "Apply and Close", None,
                          [F("boundary", BOUNDARY, "bool", True)], _run_remove(mode),
                          paths=tuple(f"{ed}/Keys/Remove Key/{label}" for ed in (_GE, _DS))))
    return out


# --- Curves menu ------------------------------------------------------------------------------------------------

_FILTER_RANGES = ("All", "Selection", "Start/End", "Time Slider")
_PRESERVE = ("Preserve Keys by Tangent: Fixed / Linear / Flat / Smooth / Step / Clamped / Plateau / StepNext / Auto "
             "(Blender's filter keeps no key by tangent type)")
_PREVIEW = "Preview (Blender's filters show their result when applied; Ctrl+Z undoes)"


def _filter_fields(label="Time range:", end=120.0, start=1.0):
    return _range_fields(_FILTER_RANGES, label, "Selection", start=start, end=end)


def _run_butterworth(context, v):
    _need_graph(context)
    fps = context.scene.render.fps / context.scene.render.fps_base
    with _KeySelection(context, v):
        bpy.ops.graph.butterworth_smooth('EXEC_DEFAULT', cutoff_frequency=max(0.001, float(v["cutoff"])),
                                         samples_per_frame=max(1, int(round(float(v["rate"]) / fps))))
    return _done(context)


def _value_span(context):
    ys = [kp.co.y for fc, pts in _gke().selected_keys(context) for kp in pts]
    return (max(ys) - min(ys)) if ys else 0.0


def _run_key_reducer(context, v):
    _need_graph(context)
    with _KeySelection(context, v):
        margin = float(v["precision"])
        if v["precision_mode"] == "Percentage":
            margin = margin / 100.0 * (_value_span(context) or 1.0)
        bpy.ops.graph.decimate('EXEC_DEFAULT', mode='ERROR', remove_error_margin=max(0.0, margin))
    return _done(context)


def _run_gaussian(context, v):
    _need_graph(context)
    with _KeySelection(context, v):
        bpy.ops.graph.gaussian_smooth('EXEC_DEFAULT', filter_width=max(1, int(round(float(v["width"])))))
    return _done(context)


def _run_curve_op(name):
    def run(context, v):
        _need_editor(context)
        with _KeySelection(context, v):
            getattr(bpy.ops.allset, name)('EXEC_DEFAULT')
        return _done(context)
    return run


def resample(context, span, step):
    """Maya Resample Curve: the curves (with selected keys, else shown) get a key every ``step`` frames inside
    ``span`` (None = each curve's own key range) at the curve's value there; the keys between go. Count of keys."""
    g = _gke()
    step = max(0.01, float(step))
    n = 0
    for fc in _work_curves(context):
        if not len(fc.keyframe_points):
            continue
        a, b = span if span is not None else (fc.keyframe_points[0].co.x, fc.keyframe_points[-1].co.x)
        times, t = [], a
        while t <= b + g.EPS:
            times.append(t)
            t += step
        vals = [fc.evaluate(t) for t in times]
        g._remove_at(fc, [kp.co.x for kp in fc.keyframe_points if a - g.EPS <= kp.co.x <= b + g.EPS])
        for t, val in zip(times, vals):
            kp = fc.keyframe_points.insert(t, val)
            kp.interpolation = 'BEZIER'
            kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
        fc.update()
        n += len(times)
    return n


def _run_resample(context, v):
    _need_editor(context)
    resample(context, _span(context, v), v["step"])
    return _done(context)


def _run_simplify(context, v):
    _need_graph(context)
    with _KeySelection(context, dict(v, time_range="Start/End", start=-1e7, end=1e7)
                       if v["time_range"] == "All" else v):
        bpy.ops.graph.decimate('EXEC_DEFAULT', mode='ERROR', remove_error_margin=max(0.0, float(v["value_tol"])))
    return _done(context)


_RANGE_OF = {"All": 'SELECTED', "Playback": 'TIME_SLIDER', "Custom": 'START_END', "Frame": 'START_END'}


def _range_args(context, v):
    mode = _RANGE_OF[v["time_range"]]
    a, b = (v["start"], v["end"])
    if v["time_range"] == "Frame":
        a = b = context.scene.frame_current + context.scene.frame_subframe
    return mode, float(a), float(b)


def _run_clamp(context, v):
    _need_editor(context)
    mode, a, b = _range_args(context, v)
    _gke().clamp_keys(context, float(v["limit"]), 'ABOVE' if v["side"] == "Upper Limit" else 'BELOW', mode, a, b)
    return _done(context)


def _run_offset(context, v):
    _need_editor(context)
    mode, a, b = _range_args(context, v)
    _gke().offset_keys(context, float(v["frames"]), 'RELATIVE' if v["how"] == "Offset by" else 'START', mode, a, b)
    return _done(context)


def _run_bake_channel(context, v):
    from .option_windows_basic import _run_bake
    if not context.selected_objects:
        raise RuntimeError("Select the objects whose channels to bake.")
    rng = v["time_range"]
    if rng == "Selection":
        sel = _gke().selected_range(context)
        if sel is None:
            raise RuntimeError("Select keys to set the bake range.")
        rng, v = "Start/End", dict(v, start=sel[0], end=sel[1])
    return _run_bake(context, {"hierarchy": "Selected", "time_range": rng, "start": v["start"], "end": v["end"],
                               "sample_by": v["sample_by"], "oversampling": v["oversampling"],
                               "keep_unbaked": v["keep_unbaked"], "sparse": v["sparse"],
                               "disable_implicit": True, "unroll": True})


def _bake_window(key, ed, menu, ranges):
    return Window(key, "Bake Channel Options", "Bake", None, _range_fields(ranges, end=24.0) + [
        F("sample_by", "Sample by:", "float", 1.0, lo=1.0, hi=100.0),
        F("oversampling", "Oversampling Rate:", "int", 1, lo=1, hi=100),
        F("keep_unbaked", "", "bool", True, text="Keep unbaked keys"),
        F("sparse", "", "bool", False, text="Sparse curve bake")], _run_bake_channel,
        paths=(f"{ed}/{menu}/Bake Channel",), enabled=_custom_enabled())


def _offset_window(key, path):
    return Window(key, "Offset Curve Options", "Offset", None, _range_fields(_REMOVE_RANGES, "Time Range:") + [
        F("frames", "Offset Frames:", "float", 1.0, lo=-1e6, hi=1e6),
        F("how", "", "enum", "Offset by", items=("Offset by", "Offset to"))], _run_offset, paths=(path,),
        enabled=_custom_enabled())


# Tangents > Auto Custom: Maya's coefficient weights the auto tangent; Blender's auto handle has none
_AUTO_CUSTOM = "Custom Coefficient (Blender's Auto Clamped handle has no coefficient)"


def _run_auto_custom(side):
    def run(context, v):
        return bpy.ops.allset.set_tangent('EXEC_DEFAULT', kind='AUTOCUSTOM', side=side)
    return run


def _run_curve_color(context, v):
    wm = context.window_manager
    return bpy.ops.allset.curve_color('EXEC_DEFAULT', action='CHANGE', color=tuple(wm.allset_e_curve_color))


def _draw_curve_color(layout, context):
    row = layout.row()
    row.prop(context.window_manager, "allset_e_curve_color", text="Color:")


def _run_show_buffers(context, v):
    from .. import preferences
    preferences.get(context).graph_show_buffers = True
    return _done(context)


def _curve_windows():
    out = [
        Window("e_change_curve_color", "Change Curve Color Options", "Color", None, [], _run_curve_color,
               paths=(f"{_GE}/Edit/Change Curve Color",), extra=_draw_curve_color),
        _bake_window("e_bake_channel_ge", _GE, "Curves", ("Time Slider", "Start/End")),
        _bake_window("e_bake_channel_ds", _DS, "Channels", ("Time Slider", "Start/End", "Selection")),
        Window("e_butterworth", "Smooth Filter (Butterworth) Options", "Apply and Close", None, _filter_fields() + [
            F("cutoff", "Cutoff Frequency", "float", 7.0, lo=0.001, hi=1000.0),
            F("rate", "Sampling Rate", "float", 30.0, lo=1.0, hi=1000.0)], _run_butterworth,
            paths=(f"{_GE}/Curves/Smooth Filter (Butterworth)",), enabled=_custom_enabled(("Start/End",)),
            missing=(_PREVIEW, "Keep Keys on Frame (Blender's filter resamples on frames)", _PRESERVE)),
        Window("e_key_reducer", "Key Reducer Filter Options", "Apply and Close", None, _filter_fields() + [
            F("precision_mode", "Precision Mode", "enum", "Percentage", items=("Absolute", "Percentage")),
            F("precision", "Precision", "float", 1.0, lo=0.0, hi=1e6)], _run_key_reducer,
            paths=(f"{_GE}/Curves/Key Reducer Filter",), enabled=_custom_enabled(("Start/End",)),
            missing=(_PREVIEW, "Sync Keys on Curves", _PRESERVE)),
        Window("e_gaussian", "Smooth (Gaussian) Curve Filter", "Apply and Close", None,
               _filter_fields("Time Range:", end=10.0, start=0.0) + [
                   F("width", "Filter Width:", "float", 3.0, lo=1.0, hi=1000.0)], _run_gaussian,
               paths=(f"{_GE}/Curves/Smooth Filter (Gaussian)",), enabled=_custom_enabled(("Start/End",)),
               missing=("Preview: (Blender's filter shows its result when applied)",
                        "Sample Count: (Blender samples each frame)",
                        "Use Quaternions: (Blender smooths each rotation curve on its own)")),
        Window("e_peak_removal", "Peak Removal Filter Options", "Apply and Close", None, _filter_fields(),
               _run_curve_op("peak_removal_filter"), paths=(f"{_GE}/Curves/Peak Removal Filter",),
               enabled=_custom_enabled(("Start/End",)), missing=(_PREVIEW,)),
        Window("e_key_sync", "Key Sync Filter Options", "Apply and Close", None, _filter_fields(),
               _run_curve_op("key_sync_filter"), paths=(f"{_GE}/Curves/Key Sync Filter",),
               enabled=_custom_enabled(("Start/End",))),
        Window("e_resample", "Resample Curve Options", "Resample", None, _range_fields() + [
            F("step", "Time step:", "float", 1.0, lo=0.01, hi=1000.0)], _run_resample,
            paths=(f"{_GE}/Curves/Resample Curve",), enabled=_custom_enabled(),
            missing=("Resample type: Closest sample / Linear interpolation / Box filter / Triangle filter / "
                     "Gaussian 2 / Gaussian 4 (the kit keys the curve's own value at each step)",)),
        Window("e_simplify", "Simplify Curve Options", "Simplify", None, _range_fields() + [
            F("value_tol", "Value tolerance:", "float", 0.01, lo=0.0, hi=1e6)], _run_simplify,
            paths=(f"{_GE}/Curves/Simplify Curve",), enabled=_custom_enabled(),
            missing=("Simplify method: Classic / Dense data (Blender's Decimate by error)",
                     "Time tolerance: (Blender's Decimate keeps the curve within the value tolerance only)")),
        Window("e_clamp_curves", "Clamp Curve Options", "Clamp", None, _range_fields(_REMOVE_RANGES, "Time Range:") + [
            F("limit", "Clamp:", "float", 0.0, lo=-1e6, hi=1e6),
            F("side", "", "enum", "Upper Limit", items=("Upper Limit", "Lower Limit"))], _run_clamp,
            paths=(f"{_GE}/Curves/Clamp Curves",), enabled=_custom_enabled()),
        _offset_window("e_offset_curves", f"{_GE}/Curves/Offset Curves"),
        _offset_window("e_offset_keys", f"{_DS}/Channels/Offset Keys"),
        Window("e_show_buffers", "Show Buffer Curve Options", "Show Buffer Curves", None, [], _run_show_buffers,
               paths=(f"{_GE}/View/Show Buffer Curves",), click_saved=False,
               missing=("Select param curves following key deletion (Blender's buffer curves are drawn only)",)),
    ]
    for side, sub, command in (("BOTH", "", "Auto Custom"), ("IN", "In Tangent/", "In Auto Custom"),
                               ("OUT", "Out Tangent/", "Out Auto Custom")):
        out.append(Window(f"e_auto_custom_{side.lower()}", "Auto Custom Tangent Options", command, None, [],
                          _run_auto_custom(side), paths=(f"{_GE}/Tangents/{sub}Auto/Auto Custom",),
                          missing=(_AUTO_CUSTOM,)))
    return out


# --- UV Editor --------------------------------------------------------------------------------------------------

_UV = "UV Editor"
# the UV Editor display values the kit draws (ui/uv_display.py, ui/uv_hud.py): the applied / saved window values,
# else Maya's defaults; cached, reset by the window's run
_STYLE = {}
_STYLE_KEYS = ("e_uv_shaded", "e_uv_texture_borders", "e_uv_statistics")


def style(key):
    """The current values of the UV display window ``key`` (saved over Maya's defaults)."""
    if key not in _STYLE:
        from . import option_windows
        try:
            _STYLE[key] = option_windows.current(key)
        except (KeyError, AttributeError):
            return next(w for w in WINDOWS if w.key == key).defaults()
    return _STYLE[key]


def _restyle(key, v):
    _STYLE[key] = dict(v)


def face_alphas():
    """(front, back) alpha of the UV Editor's Shaded faces (Maya Front / Back facing alpha)."""
    v = style("e_uv_shaded")
    return float(v["front_alpha"]), float(v["back_alpha"])


def border_px():
    """Texture Borders line width in pixels (Maya Edge Width)."""
    return float(style("e_uv_texture_borders")["edge_width"])


_HUD_PARTS = ("shells", "overlapping", "reversed")


def hud_statistics(text):
    """The UV Statistics HUD line with only the counts its window shows (UV Shell / Overlapping UV / Reversed UV)."""
    v = style("e_uv_statistics")
    parts = text.split(", ")
    if len(parts) != len(_HUD_PARTS):
        return text
    return ", ".join(p for p, name in zip(parts, _HUD_PARTS) if v.get(name, True))


def _uv_spaces(context):
    wm = context.window_manager
    for win in wm.windows if wm else ():
        for area in win.screen.areas:
            if area.type == 'IMAGE_EDITOR':
                yield area, area.spaces.active


def _run_uv_display(key, apply):
    def run(context, v):
        _restyle(key, v)
        for area, space in _uv_spaces(context):
            apply(context, space, v)
            area.tag_redraw()
        return {'FINISHED'}
    return run


def _wireframe(context, space, v):
    context.window_manager.allset_uv_face_colors = False
    space.uv_editor.uv_opacity = float(v["object_alpha"])
    space.uv_editor.uv_edge_opacity = float(v["component_alpha"])


def _shaded(context, space, v):
    context.window_manager.allset_uv_face_colors = True


def _distortion(context, space, v):
    space.uv_editor.show_stretch = True
    space.uv_editor.stretch_opacity = float(v["alpha"])


def _borders(context, space, v):
    context.window_manager.allset_uv_texture_borders = True


def _statistics(context, space, v):
    context.window_manager.allset_uv_hud_statistics = True


CHECKS = 32          # checks across one density step of the kit's checker image
_SIZES = ("2", "4", "8", "16", "32", "64", "128", "256", "512", "1024", "Custom")


def _run_checker(context, v):
    from . import uv_checker
    # Maya's Size = checks across the 0-1 square; the kit's checker image (Blender's UV Grid) has 32 per density
    # step, so sizes below 32 show 32
    size = int(v["custom"]) if v["size"] == "Custom" else int(v["size"])
    res = bpy.ops.allset.checker_toggle('EXEC_DEFAULT') if not uv_checker.checker_on(context) else {'FINISHED'}
    uv_checker.set_checker_density(max(1, round(size / CHECKS)))
    return res


def _run_pin(context, v):
    return bpy.ops.uv.pin('EXEC_DEFAULT', clear=float(v["value"]) <= 0.0)


_MAP_PRESETS = {"Custom/Non Square": None, "1024 Map": 1024, "512 Map": 512, "256 Map": 256, "128 Map": 128,
                "64 Map": 64, "32 Map": 32, "16 Map": 16}


def _match_grid_values(v):
    n = _MAP_PRESETS.get(v["preset"].strip())
    return (n, n) if n else (int(v["grid_u"]), int(v["grid_v"]))


def _run_match_grid(context, v):
    gu, gv = _match_grid_values(v)
    return bpy.ops.allset.uv_match_grid('EXEC_DEFAULT', grid_u=max(1, gu), grid_v=max(1, gv),
                                        centre=v["move_to"] == "Pixel center")


def _new_uv_set(context, name, empty):
    obs = [o for o in (context.objects_in_mode or context.selected_objects) if o.type == 'MESH']
    if not obs:
        raise RuntimeError("Select a mesh to add the UV set to.")
    for ob in obs:
        me = ob.data
        layer = me.uv_layers.new(name=name.strip() or "uvSet", do_init=not empty)
        if layer is None:
            raise RuntimeError(f"{ob.name}: Blender holds at most 8 UV sets.")
        if empty:
            for d in layer.uv:
                d.vector = (0.0, 0.0)
        me.uv_layers.active = layer
    return {'FINISHED'}


def _edit_object_mode(context, fn):
    """Run ``fn`` in Object Mode (mesh UV layers can't be added while BMesh edits them), back to Edit after."""
    was_edit = context.mode == 'EDIT_MESH'
    if was_edit:
        bpy.ops.object.mode_set(mode='OBJECT')
    try:
        return fn()
    finally:
        if was_edit:
            bpy.ops.object.mode_set(mode='EDIT')


def _uv_windows():
    return [
        Window("e_uv_checker", "Checker Map Options", "Apply and Close", None, [
            F("size", "Size:", "enum", "64", items=_SIZES),
            F("custom", "", "int", 64, lo=1, hi=4096)], _run_checker, paths=(f"{_UV}/Textures/Checker Map",),
            click_saved=False, enabled=lambda values, name: name != "custom" or values["size"] == "Custom",
            missing=("Color Mode: 2-Color / Multi-Color, Checker 1 / Checker 2 colours (the kit's checker image)",
                     "Gradient Overlay, Gradient 1 / Gradient 2",
                     "Tile Labels: (the kit's checker image has no tile numbers)")),
        Window("e_uv_wireframe", "Wireframe Options", "Apply and Close", None, [
            F("object_alpha", "Object Wireframe Alpha:", "float", 0.8, lo=0.0, hi=1.0),
            F("component_alpha", "Component Wireframe Alpha:", "float", 0.8, lo=0.0, hi=1.0)],
            _run_uv_display("e_uv_wireframe", _wireframe), paths=(f"{_UV}/View/Wireframe",), click_saved=False),
        Window("e_uv_shaded", "UV Map Shading Options", "Apply and Close", None, [
            F("front_alpha", "Front facing alpha:", "float", 0.25, lo=0.0, hi=1.0),
            F("back_alpha", "Back facing alpha:", "float", 0.25, lo=0.0, hi=1.0)],
            _run_uv_display("e_uv_shaded", _shaded), paths=(f"{_UV}/View/Shaded",), click_saved=False,
            missing=("Color Mode: Multi-Color (front-facing blue, back-facing red only), Multi-Color Seed, "
                     "Multi-Color Alpha", "Display in 3D viewport (the UV Editor only)",
                     "Draw active selection on top")),
        Window("e_uv_distortion", "UV Distortion Options", "Apply and Close", None, [
            F("alpha", "Alpha:", "float", 0.8, lo=0.0, hi=1.0)],
            _run_uv_display("e_uv_distortion", _distortion), paths=(f"{_UV}/View/UV Distortion",), click_saved=False,
            missing=("Evaluation: Per UV shell / Per object (Blender's stretch is per face)",
                     "Draw active selection on top")),
        Window("e_uv_texture_borders", "Texture Borders Options", "Apply and Close", None, [
            F("edge_width", "Edge Width:", "int", 2, lo=1, hi=10)],
            _run_uv_display("e_uv_texture_borders", _borders), paths=(f"{_UV}/View/Texture Borders",),
            click_saved=False, missing=("Color: (the theme's UV edge colour)",
                                        "Display in 3D viewport (the UV Editor only)")),
        Window("e_uv_statistics", "UV Statistics HUD Options", "Apply and Close", None, [
            F("shells", "", "bool", True, text="UV Shell count", heading="Display:"),
            F("overlapping", "", "bool", True, text="Overlapping UV count"),
            F("reversed", "", "bool", True, text="Reversed UV count")],
            _run_uv_display("e_uv_statistics", _statistics), paths=(f"{_UV}/View/Heads-Up Display/UV Statistics",),
            click_saved=False, missing=("Percentage of used UV space, U: / V: range (not counted by the kit's HUD)",)),
        Window("e_uv_pin", "Pin Selection Options", "Pin UVs", None, [
            F("value", "Value:", "float", 1.0, lo=0.0, hi=1.0)], _run_pin, paths=(f"{_UV}/Edit/Pin Selection",),
            missing=("(Blender's pins are on or off: a Value above 0 pins, 0 unpins)",)),
        Window("e_uv_match_grid", "Match Grid Options", "Apply and Close", None, [
            F("preset", "Map size presets:", "enum", "Custom/Non Square", items=tuple(_MAP_PRESETS)),
            F("grid_u", "Grid U:", "int", 256, lo=1, hi=8192),
            F("grid_v", "Grid V:", "int", 256, lo=1, hi=8192),
            F("move_to", "Move UVs to:", "enum", "Pixel border", items=("Pixel border", "Pixel center"))],
            _run_match_grid, paths=(f"{_UV}/Modify/Match Grid",),
            enabled=lambda values, name: name not in ("grid_u", "grid_v")
            or values["preset"].strip() == "Custom/Non Square"),
        Window("e_uv_map_border", "Map UV Border Options", "Map", None, [],
               lambda context, v: bpy.ops.allset.uv_map_border('EXEC_DEFAULT'), paths=(f"{_UV}/Modify/Map Border",),
               missing=("Border target shape: Square (Circle is not in Blender: the border goes on the 0-1 square)",
                        "Automatic", "Preserve original shape: (the border is spaced by its 3D edge lengths)")),
        Window("e_uv_copy_set", "Copy Current UV Set Options", "Apply and Close", None, [
            F("set_name", "New UV Set name:", "string", "uvSet")],
            lambda context, v: _edit_object_mode(context, lambda: _new_uv_set(context, v["set_name"], False)),
            paths=(f"{_UV}/UV Sets/Copy UVs to UV Set/Copy into New UV Set",)),
        Window("e_uv_empty_set", "Create UV Set Options", "Create", None, [
            F("set_name", "Create UV Set name:", "string", "uvSet")],
            lambda context, v: _edit_object_mode(context, lambda: _new_uv_set(context, v["set_name"], True)),
            paths=(f"{_UV}/UV Sets/Create Empty UV Set",),
            missing=("UV Set Sharing: Shared / Per Instance (Blender's UV sets belong to the mesh data)",)),
    ]


# --- Shape Editor -----------------------------------------------------------------------------------------------

_SE = "Shape Editor"
_TYPES = "Type: Automatic / Object Space / Tangent Space / Transform Space (Blender's shape keys are object space)"
_TRANSFORM = "Transform Name: (Transform Space only)"
_TOPOLOGY = "Check topology (always on: a Blender shape key needs the base's vertex count)"
_COMBO_METHODS = {"Multiplication": 'MULTIPLY', "Lowest weighting": 'LOWEST', "Smooth": 'SMOOTH'}


def _run_se_blend_shape(context, v):
    """Shape Editor Create Blend Shape Deformer: with targets selected (base last) Deform > Blend Shape's command,
    else an empty blendShape node on the selected meshes; BlendShape node = its name."""
    base = context.active_object
    targets = [o for o in context.selected_objects if o is not base and o.type == 'MESH']
    node = v["node_name"].strip()
    if targets:
        return bpy.ops.allset.blend_shape('EXEC_DEFAULT', node_name=node, origin=v["origin"].upper(),
                                          check_topology=v["check_topology"], delete_targets=v["delete_targets"])
    meshes = [o for o in context.selected_objects if o.type == 'MESH'] or (
        [base] if base is not None and base.type == 'MESH' else [])
    fresh = [o for o in meshes if o.data.shape_keys is None]
    res = bpy.ops.allset.shape_create('EXEC_DEFAULT')
    if node and res == {'FINISHED'}:
        for o in fresh:
            if o.data.shape_keys is not None:
                o.data.shape_keys.name = node
    return res


def _current_target(context):
    from . import blend_shapes_227
    key, target = blend_shapes_227._resolve(context, type("Pick", (), {"key": "", "target": ""})())
    return key, target


def _run_inbetween(selection):
    def run(context, v):
        key, target = _current_target(context)
        if key is None or target is None:
            raise RuntimeError("Select a target in the Shape Editor to add an in-between to.")
        if v["influence"] == "Custom":
            w = float(v["weight"])
        else:
            w = float(key.key_blocks[target].value)
        if not 0.0 < w < 1.0:
            raise RuntimeError(f"In-between weight {w:g}: set the target's weight (or a Custom weight) between 0 and 1.")
        return bpy.ops.allset.shape_add_inbetween('EXEC_DEFAULT', key=key.name, target=target, weight=w,
                                                  selection=selection)
    return run


def _run_combination(mode):
    def run(context, v):
        return bpy.ops.allset.shape_add_combination('EXEC_DEFAULT', method=_COMBO_METHODS[v["method"]], mode=mode)
    return run


def _run_flip(context, v):
    return bpy.ops.allset.shape_flip('EXEC_DEFAULT', axis=v["axis"][-1])


def _run_mirror(context, v):
    return bpy.ops.allset.shape_mirror('EXEC_DEFAULT', axis=v["axis"][-1],
                                       direction='NEGATIVE' if v["direction"] == "-" else 'POSITIVE')


_SYM_AXES = ("Object X", "Object Y", "Object Z")
_SYM_MISSING = ("Symmetry Axis: Topology (Blender mirrors across an object axis)",
                "Store topological symmetry seam edges")


def _shape_windows():
    inbetween = [
        F("influence", "Maximum Influence Weight:", "enum", "Use current target shape weight",
          items=("Use current target shape weight", "Custom")),
        F("weight", "", "float", 0.0, lo=0.0, hi=1.0)]
    combo = [F("method", "Method:", "enum", "Multiplication", items=tuple(_COMBO_METHODS))]
    return [
        Window("e_se_blend_shape", "Blend Shape Options", "Create", None, [
            F("node_name", "BlendShape node:", "string", ""),
            F("origin", "Origin:", "enum", "Local", items=("Local", "World")),
            F("check_topology", "", "bool", True, text="Check topology"),
            F("delete_targets", "", "bool", False, text="Delete targets")], _run_se_blend_shape,
            paths=(f"{_SE}/Create/Blend Shape Deformer",),
            missing=("Envelope (Blender shape keys have no envelope)", "Target shape options: In-between",
                     "Advanced: Deformation order (shape keys come first)")),
        Window("e_se_add_target", "Add Blend Shape Target Options", "Apply and Close", None, [],
               lambda context, v: bpy.ops.allset.shape_add_target('EXEC_DEFAULT'),
               paths=(f"{_SE}/Create/Add Target",), missing=(_TYPES, _TRANSFORM)),
        Window("e_se_add_selection", "Add Selection as Blend Shape Target Options", "Apply and Close", None, [],
               lambda context, v: bpy.ops.allset.shape_add_selection('EXEC_DEFAULT'),
               paths=(f"{_SE}/Create/Add Selection as Target",), missing=(_TYPES, _TRANSFORM, _TOPOLOGY)),
        Window("e_se_inbetween", "Add Blend Shape In-Between Target Options", "Apply and Close", None,
               list(inbetween), _run_inbetween(False), paths=(f"{_SE}/Create/Add In-Between Target",),
               enabled=lambda values, name: name != "weight" or values["influence"] == "Custom",
               missing=("Target Type: Absolute (Relative in-betweens are not in Blender)", _TOPOLOGY)),
        Window("e_se_inbetween_sel", "Add Blend Shape In-Between Target Options", "Apply and Close", None,
               list(inbetween), _run_inbetween(True), paths=(f"{_SE}/Create/Add Selection as In-Between Target",),
               enabled=lambda values, name: name != "weight" or values["influence"] == "Custom",
               missing=("Target Type: Absolute (Relative in-betweens are not in Blender)", _TOPOLOGY)),
        Window("e_se_combination", "Add Combination Target Options", "Apply and Close", None, list(combo),
               _run_combination('NEW'), paths=(f"{_SE}/Create/Add Combination Target",),
               missing=(_TYPES, _TRANSFORM)),
        Window("e_se_combination_sel", "Add Selection as Combination Target Options", "Apply and Close", None,
               list(combo), _run_combination('SELECTION'),
               paths=(f"{_SE}/Create/Add Selection as Combination Target",), missing=(_TYPES, _TRANSFORM)),
        Window("e_se_set_combination", "Set as Combination Target Options", "Apply and Close", None, list(combo),
               _run_combination('SET'), paths=(f"{_SE}/Shapes/Set as Combination Target",)),
        Window("e_se_flip", "Flip Target Options", "Apply and Close", None, [
            F("axis", "Symmetry Axis:", "enum", "Object X", items=_SYM_AXES)], _run_flip,
            paths=(f"{_SE}/Shapes/Flip Target",), missing=_SYM_MISSING),
        Window("e_se_mirror", "Mirror Target Options", "Apply and Close", None, [
            F("direction", "Mirror Direction:", "enum", "-", items=("-", "+")),
            F("axis", "Symmetry Axis:", "enum", "Object X", items=_SYM_AXES)], _run_mirror,
            paths=(f"{_SE}/Shapes/Mirror Target",), missing=_SYM_MISSING),
    ]


# --- Trax Editor ------------------------------------------------------------------------------------------------

def _run_split(context, v):
    sc = context.scene
    if v["split_time"] == "Current time":
        return bpy.ops.allset.trax_clip_edit('EXEC_DEFAULT', action='SPLIT')
    keep = sc.frame_current
    sc.frame_set(int(round(float(v["time"]))))
    try:
        return bpy.ops.allset.trax_clip_edit('EXEC_DEFAULT', action='SPLIT')
    finally:
        sc.frame_set(keep)


def _trax_windows():
    return [
        Window("e_trax_split", "Split Clip Options", "Split Clip", None, [
            F("split_time", "Split time:", "enum", "Current time", items=("Current time", "Specify time")),
            F("time", "Time value:", "float", 0.0, lo=-1e6, hi=1e6)], _run_split,
            paths=("Trax Editor/Edit/Split",),
            enabled=lambda values, name: name != "time" or values["split_time"] == "Specify time",
            missing=("Source clip: Keep original source (a split clip keeps its source action)",)),
        Window("e_trax_duplicate", "Duplicate Clip Options", "Duplicate Clip", None, [],
               lambda context, v: bpy.ops.allset.trax_clip_edit('EXEC_DEFAULT', action='DUPLICATE'),
               paths=("Trax Editor/Edit/Duplicate",),
               missing=("Duplicate input connections (a kit clip has none)",
                        "Copy: Put copy in Trax Editor and Visor (always)",
                        "Time warp: (the kit's clips have no time warp curve)")),
        Window("e_trax_blend", "Blend Clip Options", "Create Blend", None, [],
               lambda context, v: bpy.ops.allset.trax_clip_edit('EXEC_DEFAULT', action='BLEND'),
               paths=("Trax Editor/Create/Blend",),
               missing=("Initial weight curve: Linear (the kit's blend is linear)",
                        "Rotation interpolation: Quaternion / Euler (the kit blends each channel)")),
    ]


WINDOWS = _key_windows() + _remove_windows() + _curve_windows() + _uv_windows() + _shape_windows() + _trax_windows()


def _also(module, key, *paths):
    """The UV Editor item runs the main menu's command: its box opens that command's window (same saved values)."""
    w = next(w for w in module.WINDOWS if w.key == key)
    w.paths = tuple(w.paths) + tuple(p for p in paths if p not in w.paths)


def _link():
    from . import option_windows_misc196, option_windows_uifix_a
    _also(option_windows_uifix_a, "uv_normal_based", f"{_UV}/Create/Normal-based")
    _also(option_windows_uifix_a, "uv_cylindrical", f"{_UV}/Create/Cylindrical")
    _also(option_windows_uifix_a, "uv_spherical", f"{_UV}/Create/Spherical")
    _also(option_windows_uifix_a, "uv_camera_based", f"{_UV}/Create/Camera-based")
    _also(option_windows_misc196, "contour_stretch", f"{_UV}/Create/Contour Stretch")
    _also(option_windows_misc196, "character_set", "Trax Editor/Create/Character Set")
    from . import option_windows_uirest_a
    _also(option_windows_uirest_a, "a_create_reference", "Reference Editor/File/Create Reference...")
    _also(option_windows_uirest_a, "a_assign_offline", "Reference Editor/File/Assign Offline File...")


_link()


# texts the windows above build from tables / loops (tools/i18n_strings.py reads I18N_TEXTS)
I18N_TEXTS = (
    '16 Map',
    'After Current Frame Options',
    'Before Current Frame Options',
    'Custom/Non Square',
    'In Auto Custom',
    'Lowest weighting',
    'Multiplication',
    'Out Auto Custom',
    'Outside Selected Range Options',
    'Remove Redundant Keys',
    'Remove Redundant Keys Options',
    'Remove Unsnapped',
    'Remove Unsnapped Keys Options',
    'Ripple Delete Options',
)
