# Maya parity harness

Runs the same maya.cmds scenario in real Maya (headless mayapy) and in headless Blender with the kit
(`kit/src/allset`, its `maya.cmds` look-alike injected as `maya.cmds`), dumps the resulting scene from both into one
JSON schema (Maya axes, centimetres, degrees) and reports every difference.

## Run

```sh
cd /DATA/lucylabs/experiments/BlenderDCC/parity
# 1. record Maya golden files (only needed when a scenario changes; Maya trial ends ~2026-12-24)
/usr/autodesk/maya2027/bin/mayapy run_maya.py            # all, ~10 s after start-up
/usr/autodesk/maya2027/bin/mayapy run_maya.py -k bevel   # only names containing "bevel"
# 2. run the same scenarios in Blender (one headless process each, -j in parallel, ~1 s each)
python3 run_blender.py -j 12
python3 run_blender.py -k 12_ --no-adapters              # shim only, no stand-ins
# 3. compare -> console PASS/FAIL + report.md
python3 compare.py
```

- `golden/<name>.json`: Maya's result (+ Maya version and date). Committed results: keep them, they are the only
  Maya reference once the trial expires.
- `out/<name>.json`, `out/logs/<name>.log`: Blender's result and log.
- `report.md`: per-scenario table and the concrete differences.

Blender runs use a sandboxed user folder (`BLENDER_USER_RESOURCES`, the extension symlinked into
`extensions/user_default`; set `PARITY_SANDBOX` to move it), `-b --factory-startup`, software GL. The child
(`blender_child.py`) enables the extension, sets Up Axis Y, Maya mode on (`switch.set_mode(True, layout=False)`) and
**Maya Units** (1 BU = 1 cm), empties the scene, then runs the scenario.

## Files

| File | Runs in | Does |
|---|---|---|
| `common.py` | both | scenario list / header, exec with `Unsupported` handling, JSON helpers |
| `run_maya.py`, `dump_maya.py` | mayapy | fresh scene per scenario (`file -new -force`), dump with maya.cmds + OpenMaya API 2.0 |
| `run_blender.py` | python3 | launches Blender per scenario in parallel |
| `blender_child.py`, `dump_blender.py` | Blender | session setup, `maya.cmds` injection, dump |
| `blender_adapters.py` | Blender | stand-ins for commands the shim lacks, built on the kit's menu operators |
| `compare.py` | python3 | diff + `report.md` |

## What is compared

Per transform (Maya's startup cameras excluded; kit joints = bones, the skeleton object is listed in
`extra_objects`): name, parent, type, shape name and type, translate / rotate / scale / rotateOrder / visibility
(the kit's `getAttr`, i.e. Channel Box numbers), world matrix (the kit's `maya_world`, pivot excluded like Maya's
`worldMatrix`), world rotate pivot (`xform -q -ws -rp`), joint world position / jointOrient / radius, camera and
locator shape attributes. Per mesh (evaluated, world space): counts, vertex positions (by index; if all match after
nearest-point matching: "same shape, different vertex order"), face vertex lists, edge ids, UV set name, UV count,
per face-corner UVs (a face whose UVs polyMapDel deleted: none, the kit's `uv_modify.unmapped_faces`). History (Maya `listHistory` minus DAG and shading-group nodes vs the kit's Channel Box INPUTS
list `marking/rmb_nodes.input_nodes`), animation curves (key times / values and every in-between frame; a kit custom
property's curve counts as the Maya attribute of its name, a `hide_viewport` curve as visibility), selection,
current time, and every module-level `out_*` variable of the scenario (query results).

Default tolerances: positions 1e-4 cm, angles 1e-3 deg (modulo 360), scale / matrix / UV 1e-4, query results 1e-3.

Not exactly comparable (by design):
- UV count: Maya shares UV ids; Blender stores UVs per face corner. Ours counts distinct (vertex, UV) pairs.
- Tangent types are listed as notes only (Maya auto vs Blender auto_clamped); the in-between values are compared.
- Shape attributes the kit's `getAttr` can't read are reported as such and, for cameras, compared from Blender data.

## Adding a scenario

Create `scenarios/<NN>_<name>.py` with plain maya.cmds code, exactly as an artist would write it:

```python
"""One line: what it does (shown in the report)."""
PARITY = {"issues": [532], "tol": {"pos": 1e-3}, "skip": ["uvs"]}   # optional

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.scale(4, 1, 1, cube)
out_node = cmds.polyBevel3(cube + ".e[1]", fraction=0.5)   # out_* variables are saved and compared
```

`tol` keys: pos, angle, scale, matrix, uv, out, normal, weight. `skip`: "uvs", "edge_ids" (for differences already
reported by another scenario), "points" (algorithm-dependent vertex placement such as polyReduce / booleans: counts and
bounding box only), "meshes" / "history" / "outputs" / "selection" (whole sections left out, with an `accepted` reason: a runtime
command that changes nothing when Maya runs it from a script, 1437, 1445; a selection order Maya itself doesn't keep, 2067). `unverified` (a reason string): no valid Maya recording yet; the row is always reported UNVERIFIED, never PASS. `limit` (a reason string): a row that still differs because of a documented Blender limit is reported as LIMIT, not FAIL, and counted apart (never as PASS). `accepted_skip` (with an `accepted` reason, for a golden that is a headless-mayapy artefact):
`{"outputs": [out_* names], "normals": [mesh shape names]}` leaves those query results / face-corner normals out
(65, 717). `"shape_names": {our shape: Maya shape}` compares our shape under Maya's name where Maya let two
transforms keep shapes of one name (the golden keeps the last one; Blender names are unique; 466). `"unevaluated": [transforms]` takes those transforms' channel values, world matrix, pivot and mesh points as ours where Maya left a channel keyed at another time un-evaluated until the time changes (Blender evaluates animation at once; keys and query results still compared; 818). `dump` (opt-in extra data, both dumpers): "normals" (per face-corner world normals), "creases"
(edge crease as Maya / OpenSubdiv sharpness; Blender's crease c is compared as 10 * c^2), "skin" (per-vertex skin
weights by joint), "blendshape" (target weights by alias / shape-key name), "nurbs" (per NURBS curve / surface shape: degree, spans, form,
unique CV counts and CV world positions; a periodic form's repeated CVs are left out; a surface whose U and V run the
other way in ours is compared transposed and reported). Light shapes (point / spot / directional / area / ambient)
dump intensity, color and their type's main attributes like cameras do. Driven keys (animCurveU*) are not listed
as animation (time curves only). Constraint nodes are never listed as
transforms; `constraints` lists (name, type, owner) and is compared by (owner, type).

`run_maya.py` loads the plug-ins a default Maya session has (Unfold3D for u3d*, modelingToolkit for polyPlatonic,
polyBoolean, matrixNodes, quatNodes). When Maya names a result mesh differently (polyCBoolOp's polySurface1), the
comparison pairs it with ours by the newest history node. The kit keeps a command's input shapes (polyCBoolOp,
polyUnite, polySeparate) as hidden mesh objects tagged ``allset_bool_input`` (Maya's ``transformN`` holding an
intermediate shape): `dump_blender.py` lists them as shapeless transforms. A displayed intermediate object (Deform > Display Intermediate Objects: the kit's `<shape>Orig` child object) is a shape of the deformed transform in Maya: not listed as a transform, and a selected one counts as its transform in `ls -sl -o`. Then record it in Maya (`run_maya.py -k <name>`), run it in Blender and compare.

Scenarios may call `maya.mel.eval("<runtime command or proc> ...")` for menu items that only exist as MEL (Select >
Grow, Create > Cameras > Camera and Aim, Search and Replace Names). On the Blender side `maya.mel.eval` runs a bare
runtime command (one capitalised word, no arguments) natively when the kit's shim has a command of that name (Maya
registers runtime commands as commands too, e.g. `SetRestPosition`), else the stand-in `ADAPTERS["mel:<first word>"]`
if there is one, else the scenario is "unsupported: mel <first word>".

Maya Python packages the kit has a module for are injected the same way: `maya.app.renderSetup.model.renderSetup`
(`command_line/render_setup.py`) and `maya.app.stereo.stereoCameraRig` (`command_line/stereo_camera_rig.py`, Create >
Cameras > Stereo Camera). The Blender dump lists nothing as selected while the kit is in component (Edit) mode with
no component picked (Maya: the objects are hilited, not selected; parity 2495).

On the Blender side a command missing from the shim makes the scenario "unsupported: <command>" (an unknown flag:
"unsupported: <cmd>: Invalid flag 'x'"), unless `blender_adapters.py` has a stand-in for it; stand-in runs are
marked "adapter" in the report. Use only Maya's public API in scenarios and in `dump_maya.py`.

## File interop (scenarios 300+)

A scenario builds a scene with maya.cmds as usual and declares the exchange formats in its header:

```python
PARITY = {"import": ["fbx", "obj", "abc"], "reexport": ["fbx", "obj"], "dump": ["normals", "materials"]}
```

- `import`: `run_maya.py` records the golden, then Maya exports the scene (File > Export All with the translator's
  default options: FBX with smoothing groups / skins / shapes, OBJ with groups, materials, normals, Alembic with
  `-uvWrite -writeFaceSets` over the keyed range) to `files/<name>.<ext>` (`io_maya.py`). `run_blender.py` adds one
  Blender process per format that runs the kit's **File > Import** (`allset.file_import`, Best Guess, Maya Units and
  Axes on) instead of the scenario body: row `<name>@<fmt>`. A string `"files/<name>.fbx"` is accepted too.
- `reexport`: after the normal shim run the child runs the kit's **File > Export All** (`allset.file_export_all`,
  Maya preset) to `out/reexport/<name>.<ext>`; when the shim run is incomplete, the `@fbx` import child's re-export
  (`<name>@rt.<ext>`, Maya -> FBX -> kit -> kit export) is used. `mayapy run_maya.py --reimport -k <pattern>` imports
  each into a fresh Maya scene and dumps `out_reimport/<name>@<fmt>.json`: row `<name>@re-<fmt>`.
- Control: `--reimport` also imports Maya's own files back into Maya (`out_reimport/<name>@ctl-<fmt>.json`).
  A difference that Maya's own round trip of the same format shows word for word is the format's, not the kit's:
  it is moved to a note ("also in Maya's own FBX round trip").
- Not compared in io rows: history, query results, selection (`compare.IO_SKIP`), edge ids; OBJ: transforms,
  animation; Alembic: animation (a cache, not keys). `PARITY["io_skip"] = {fmt or "*": [section]}` adds more;
  `PARITY["io_only"]` drops the shim row.
- USD: Maya 2027 here has no mayaUsd plug-in, so Maya can't write or read USD (format left out).

Opt-in dumps added for batch 3: `materials` (material per face id and colour), `layers` (display layers: members
without shapes, visibility, displayType, hideOnPlayback; object sets: members), `uv_sets` (UV set names compared),
`joint_anim` (Blender: animated joint channels sampled through the kit's `getAttr` per frame).

Run order: `run_maya.py -k X` -> `run_blender.py -k X` -> `run_maya.py --reimport -k X` -> `compare.py -k X`
(use `--report <path>` when other runs share `report.md`).

## Batch 7 (scenarios 750-826): units / time, Cache, Audio, rendering, skin layers, keys, rig control

- Audio (776-781): mayapy's `sound` needs `libaudiofile.so`, which Ubuntu 24.04 doesn't install. Without sudo:
  `apt-get download libaudiofile1 && dpkg-deb -x libaudiofile1_*.deb <dir>`, `ln -s libaudiofile.so.1
  <dir>/usr/lib/x86_64-linux-gnu/libaudiofile.so`, then record with
  `LD_LIBRARY_PATH=<dir>/usr/lib/x86_64-linux-gnu mayapy run_maya.py -k _au_`. Test clips: `files/b7_tone_2s.wav`,
  `files/b7_tone_1s.wav` (8 kHz mono sine, generated with Python's `wave`).
- Alembic (766-774) runs AbcExport / AbcImport in the scenario body (Maya writes `files/b7_*.abc`; the Blender
  stand-ins write / read `out/b7abc/`). Maya's AbcImport drives transforms with an AlembicNode (no animCurves); the
  kit's import keys the channels, so "animation ... only in ours" in those rows is that difference.
- Skin layers (791-793): Maya 2027's Initialize Skin Layers is the bundled ngSkinTools2 plug-in; layers are read with
  its `ngst2Layers` command (`-q -listLayers` JSON, `-q -vertexInfluenceWeights -layerId -vertexId`). Delete Skin
  Layers left the layer data node in mayapy (not recorded).
- Muted channels (806, 808): Maya's dump doesn't list a channel whose curve goes through a mute node, so
  "animation ... only in ours" there is the dumper's, not the kit's.
- Not covered (GUI): gpuCache, Toon (assignNewPfxToon), Key > Bake Channel / Hold Current Keys as runtime commands
  (they read the Graph Editor / animationList; scenarios use bakeResults / setKeyframe -insert instead).

## Batch 9 (scenarios 1100-1319): untested menu and editor items

`report_batch9.md` (report.md stays the PASS baseline; `master/build_master.py` reads report_batch9.md for the rows
report.md lacks, `EXTRA_REPORTS`). Editor menu items (Graph Editor, Dope Sheet, UV Editor, Hypershade) are linked by
`PARITY["menu"]` and by the batch-9 CMD_PATHS / FLAG_PATHS entries. mayapy keeps `keyTangent -g` and
`symmetricModelling` between scenarios: a scenario that changes them restores them at its end. Headless-incompatible
items (hideShow, ghosting, hyperShade -assign, Snap Point to Point, Move Seam) are listed in report_batch9.md.

## Batch 10 (scenarios 1400-1553): editor menu bars, remaining main-menu items, option variants

`report_batch10.md` (in `EXTRA_REPORTS`; report.md untouched). Graph Editor / UV Editor / Shape Editor / Trax /
Hypershade editor items and main-menu items, plus 2-3 non-default option variants of the most-used commands
("ov_" rows). Adapters in the "batch 10" section of blender_adapters.py. Headless-incompatible items (texStackShells and
the other getComponentMask procedures, cutCopyPaste, LOD, Add / Remove Inbetween) are listed in report_batch10.md.

## Batch 11 (scenarios 1600-1729): untested menu items, coverage round

`report_batch11.md` (in `EXTRA_REPORTS`; generator `tools/gen11.py`, gaps = dropped rows). Runtime command strings were
read in mayapy (`runTimeCommand -q -command`). Rows marked `unverified` are no-ops in headless mayapy (hideShow /
showLastHidden, LOD group, Evaluate Nodes > Expressions, UV Pin, Curve Warp, Pose Interpolator, light-link
selection, Playback Start/End, Reset Display, Rigid Body Interpenetration): record them in GUI Maya with
gui_record.py. Record with `flock -o` (plain flock leaks the lock to Autodesk's ADPClientService for minutes).
`-k 16,17` also matches older rows (substring): pass the exact names (`ls scenarios | grep -E '^1[67][0-9][0-9]_'`).

## Batch 13 (scenarios 2000-2148): untested menu items and option variants

`report_batch13.md` (in `EXTRA_REPORTS`; generator `tools/gen13.py`, dropped rows in its `DROP`). File (new / open /
save / project), Edit / Modify / Deform / Select / Graph Editor / Visualize bookmarks / Trax / Render / Display /
Alembic menu items, plus "ov13_" non-default option variants of everyday modelling, rigging, constraint, key and UV
commands. Scenarios write their files under `/tmp/claude-1000/parity13` (Alembic: `files/b13_*.abc`). Rows marked
`unverified` (component masks / Object-Component, Heads Up Display toggles, Frame Bookmark, Create bookmark) act on
UI state that headless mayapy leaves unchanged: record them in GUI Maya with gui_record.py.

## Batch 14 (scenarios 2200-2362): references, assets, Display, Hypershade, editor items, option variants

`report_batch14.md` (in `EXTRA_REPORTS`; generator `tools/gen14.py`, dropped rows in its `DROP`). File > Create
Reference and the Reference Editor (each scenario saves its own source scene under `files/b14/`: Maya writes `.ma`, the
kit the same path with `.blend`), Export All / Selection and Import, Create / Modify > Asset, Display polygon / NURBS /
object display options, Graph Editor + Dope Sheet key items, Hypershade nodes and Select / Delete All by Type, Shape
Editor, Texturing, "ov14_" option variants of Edit > Duplicate / Group / Parent and Modify > Freeze / Reset / Center
Pivot / Match / Add Attribute / Search and Replace. Layer Editor / Channel Box / Render Settings / Render Layer Editor
rows use `menu` paths outside the master list (those editor menus aren't in the dump). Referenced rows are LIMIT: the
kit's referenced mesh is the source's linked data, so its creation node keeps the file's name. `dump_blender.py` leaves
out an unloaded reference's objects (Maya has no such nodes). Rows marked `unverified` (Hide / Show by type via
hideShow, the Heads Up Display toggles whose set*Visibility procedures aren't in mayapy, Select Next / Previous Key)
need a GUI recording. Headless mayapy lacks setPolygonDisplaySettings / ignoreHardwareShader / doFastInteractionItem
/ incrementAndSaveScene / setPlaybackRangeTo*: those rows use the commands the items set, or are dropped.

## Batch 15 (scenarios 2400-2568): dynamics, Toon, Hypershade, assets, untested-menu sweep

`report_batch15.md` (in `EXTRA_REPORTS`; generator `tools/gen15.py`, dropped rows in its `DROP`). nCloth (create,
remove, rest shape, output space, display mesh), nConstraint (every constraint kind, members), nHair (Create Hair,
Modify Curves, hair system items), Fluids (containers, emitters, ocean / pond locators and boats), Toon fill shaders
and camera background colours, Shrink Wrap target / inner / surfaces, Hypershade delete / select by type and create
items, Select > To Face Path / Cluster Curve / component masks, Fields/Solvers, nParticles, Effects, Modify > Asset
anchors / Publish Connections, Modify > Convert, File > Archive Scene, Create > Stereo Camera. Scenarios write their
files under `files/b15/`. After `compare.py --report report_batch15.md`, run `python3 tools/gen15.py --notes`: it
appends the untested items that are pure window / tool openers or UI state ("Not scriptable", with a reason), the
skipped plug-ins and the items not attempted yet. Rows marked `unverified` (hideShow, doEnableNodeItems,
hyperShadePanelMenuCommand, doShrinkWrapArgList removals, setSelectMode masks, play, Delete current bookmark) are
headless no-ops: record them in GUI Maya with gui_record.py.

## Parallel runs

Set `PARITY_OUT=$PARITY_SANDBOX/out` (with your own `PARITY_SANDBOX`) so `run_blender.py` and `compare.py` read and write a private results folder; without it both use `parity/out`, shared by every run. `-k` is a substring match: pass exact scenario names to avoid re-running (or re-recording) other rows.

## Batch 16 (scenarios 2600-2761): the rest of the scriptable menu items

`report_batch16.md` (in `EXTRA_REPORTS`; generator `tools/gen16.py`, dropped rows in its `DROP`, rows that recorded
as headless no-ops in its `UNV`). Batch 15's "Not attempted yet" items: File > Increment and Save, LOD, Polygon Type,
Modify > Convert subdiv / type / texture / displacement, asset lock / unpublish, Display hide / show of strokes, hair
systems, markers and CVs, Paint Effects (Generate) strokes, brushes, modifiers and curve utilities, Toon outlines,
Skin, Set Motion Path Key, Playback ranges, ghosting, Fluids, nHair conversions / display / dynamic curves, nCache and
geometry cache items, Fields/Solvers initial state, Effects, NURBS tessellation, Stereo links, Graph Editor key
selection, UV Editor stack / snap / instance sharing, Convert to File Texture, Save Reference Edits, Trax constraint /
expression clips. Record with the batch-7 `LD_LIBRARY_PATH` (2672 makes a sound node). Cache rows point the
workspace's `fileCache` rule at `files/b16/cache_<row>` and restore it. On the Blender side `blender_child.py` points a file rule into `files/` at `<PARITY_OUT>/kit_files/` instead (the kit's PC2 caches never land beside Maya's), and `dump_blender.py` leaves out a modifier input's key curve (a deformer attribute: Maya keys the deformer node, `bend1_curvature`, not the transform). Ghosting (2673-2675) hangs headless mayapy:
those rows raise under `about -batch` and are GUI-only. `python3 tools/gen16.py --notes` rewrites the "Not
scriptable" (gen15's classifier plus `NOT_SCRIPTABLE16`), "Plug-ins skipped" and "Not attempted yet" (`LEFT16`, with
a reason each) sections of report_batch16.md.

## Batch 17 (scenarios 2800-2855): menu items with a known command string

`report_batch17.md` (in `EXTRA_REPORTS`; generator `tools/gen17.py`). Each scenario runs the exact command string
of its menu item from `master/maya2027_menu_commands.json` (dumped in GUI Maya with `menuItem -q -command`) through
`maya.mel.eval`: nCloth / nConstraint > Convert Texture to Vertex Map (a black-grey-white V ramp on the map sampled at
the vertex UVs) and Convert Vertex to Texture Map, nConstraint > Tearable Surface, Texturing / Hypershade > Update PSD
Networks and Convert PSD to File Texture (`files/b17/layers2.psd`, written by gen17: two raw 8x8 layers; Maya writes
`files/b17/images/layers2_Composite.iff`, the scenario points the images rule there and restores it), Reference
Editor > Proxy (`proxyAdd` / `proxySwitch` / `proxyRemove`, sources saved under `files/b17/`) and Shape Editor > Edit >
Group. Rows marked `unverified` (Convert Vertex to Texture Map: the 3D Paint file texture fails in headless mayapy;
proxyRemove: deferred; ShapeEditorNewGroup: Shape Editor selection) need a GUI recording. Convert PSD to Layered
Texture is left out: Maya's PSD reader finds no layer sets in a hand-written PSD. `python3 tools/gen17.py --notes`
rewrites the untested-item lists at the end of report_batch17.md (`LEFT17`).

## Batch 19 (scenarios 3000-3006): UV Editor and Shape Editor menu bars

`report_batch19.md` (in `EXTRA_REPORTS`; generator `tools/gen19.py`). These menus are Qt-built in Maya 2027, so the GUI
`menuItem -q -command` dump has no strings for them: commands come from Maya's public docs and runtime command names
(`runTimeCommand -q -command` in mayapy). UV Editor > Modify > Stack and Orient Shells (UVOrientShells then
texStackShells, unverified: the string is assumed and headless mayapy stops in getComponentMask), Image > Update PSD
Networks (UpdatePSDTextureItem), Shape Editor > Shapes > Merge Targets (`blendShape -e -mergeSource ... -mergeTarget`),
Create > Add Combination Target and Edit > Deselect All (unverified: they read the Shape Editor's selection / call UI
procedures). Every other UV Editor / Shape Editor item is a tool, view toggle, window or Help item: listed with a reason
under "Not scriptable" by `python3 tools/gen19.py --notes`.

## UI layer (parity/ui/): windows, option boxes and tools

The scripted harness can't check the ~1,000 menu items that only open a window, an option box or a tool. `parity/ui/`
compares those structurally, GUI Maya against the kit, and writes `report_ui.md` (rows are not scenarios: not in
report.md / EXTRA_REPORTS; `master/build_master.py` reads the committed `ui/ui_summary.json` into each item's `ui` field).

```sh
cd parity/ui
python3 targets.py                 # targets.json: every main-menu option box + the "Not scriptable" main-menu items
python3 run_maya_ui.py             # GUI Maya on :0 (UI agent only), ~1 h: out/maya_ui.jsonl + out/shots/maya/
./run_blender_ui.sh                # headless Blender + kit: out/kit_ui.json
./run_blender_shots.sh             # kit option windows under xvfb (software GL): out/shots/kit/
python3 compare_ui.py              # -> ../report_ui.md, out/ui_compare.json
python3 gallery.py                 # out/gallery.html: Maya | kit screenshots side by side (local only)
```

- `run_maya_ui.py` launches GUI Maya with a scratch `MAYA_APP_DIR` (factory option values; `~/maya` untouched) and
  crash reporting / analytics off, and watches `out/progress.txt`: an item that opens a modal dialog stalls Maya,
  so after 45 s it kills Maya, records the item as "modal / hang" and restarts after it (resume from the JSONL).
- `maya_ui_record.py` (in GUI Maya) runs each item's `menuItem -q -command` (option boxes included), then records
  every new window / workspace control: title, menu bar, the maya.cmds control tree, the visible Qt widgets in
  layout order (labels, field values, radio / check states, combo items, disabled state) and a screenshot (Qt
  `grab`); for tools the context (`contextInfo -c/-t`) and its Tool Settings.
- `blender_ui_record.py` records the kit side: the option window spec (`operators/option_windows*`: title, command
  button, fields with the defaults the window shows, choices, greyed "Not in Blender" lines), the operator / tool the
  item runs (tool label from the tool system).
- `compare_ui.py`: a Maya label starts a field; values after it belong to it; a labelled check box is its own field.
  Fields are matched by normalised label (or the kit check box text); reported: title, command button, missing /
  kit-only fields, defaults, choices, order. Not every "missing" field is a kit gap: hidden-tab fields Maya keeps
  visible to Qt and the kit's documented "Not in Blender" lines are listed apart.
- `gui_drive_record.py` records scenarios through the real menus and dialogs (golden_gui/, like gui_record.py): a Qt
  timer answers modal dialogs with their default (file dialogs get a path) and logs them in `gui_dialogs`; UV Editor
  runtime commands listed in `MENU_ACTIONS` trigger the editor's Qt menu action. `python3 run_maya_ui.py --script
  gui_drive_record.py --out <dir>` with `UIREC_SCENARIOS=name1,name2`.
- `gui_probe.py`: plain-click checks of option defaults the layer flagged (does the menu click use the window value).
- Screenshots of Maya show Autodesk UI: `out/` is git-ignored; never commit or share them.

### One persistent GUI Maya session, tools field by field, editor menus (uirest lane, 2026-11-26)

- `run_maya_session.py` (use it instead of `run_maya_ui.py`; the user asked that Maya stop reopening on their screen):
  launches GUI Maya ONCE (scratch MAYA_APP_DIR, no-Autodesk variables) with `maya_session_boot.py`: a local command port
  (Unix socket `/tmp/claude-1000/maya_uirest.sock`) and a Qt timer that records each modal dialog (title, texts,
  buttons) and cancels it, so a dialog never blocks Maya. The runner execs a recorder in that session (`prepare()`) and
  sends one target at a time (`next_target()` / `one(target)`); the recorder resets with `file -new -force` and closes
  what the target opened. Maya is restarted only after a crash or a target that got no answer for 120 s (logged in
  `<out>/session.log`, the target recorded as "maya exited" / "modal / hang"). `--quit` closes the port and Maya.
  The command port can hand the same code over twice: `one()` ignores a target it already ran.
- Tools: `tool_settings_record.py` (GUI Maya) records every tool a menu item / option box starts: context name / class
  / title, the context command's flags queried on it (`help <cmd>` -> `<cmd> -q -<flag>`; only commands named after
  the class are probed: probing an unrelated context command crashed Maya), and the Tool Settings with every frame
  open -> `out/tools/maya_tools.jsonl`. Kit side: `run_blender_tools.sh` (`blender_tool_record.py`: runs the kit's
  item, draws the kit dock and Blender's Tool-category panels into a recording layout) -> `out/kit_tools.json`;
  `compare_tools.py` -> `out/tools_section.md`, which `compare_ui.py` appends to report_ui.md.
- Tool contexts from scripts: scenarios 4200-4216 (`tools/gen_uirest_ctx.py`) read a tool's settings through its
  context command on Maya's own context ("Move", "jointContext", ...), edit some and read back. Contexts exist only
  in GUI Maya (mayapy's context commands return False): goldens from `gui_record.py`, copied to golden/.
- Editor menus: `editor_menu_record.py` opens each editor (Graph Editor, Dope Sheet, Trax, Time Editor, Camera
  Sequencer, UV Editor, Shape Editor, Hypershade, Node Editor, Outliner, Render View, Hypergraph, Script Editor,
  Connection / Component / Reference Editor, Channel Box, Attribute Editor) on a small keyed scene, walks its menus
  (maya.cmds menus; Qt menus as a fallback) and runs every item and option box except check / radio toggles, Help and
  online items -> `out/editors/maya_editor_menus.json` (all paths) and `out/editors/maya_editors.jsonl`. Several UV
  Editor Image items (Image Range, Pixel Snap, UV Editor Baking) crash Maya 2027.3 with no image loaded (logged).
  Compare: `python3 compare_ui.py --maya out/editors/maya_editors.jsonl --kit <kit json of targets_editors_rec.json>
  --targets targets_editors_rec.json --section "Editor menus" --report out/editors_section.md --no-summary`.
- Workers: `compare_ui.py --json <own> --no-summary` keeps the shared out/ui_compare.json and ui_summary.json.

## Trax clip evaluation and Smooth Proxy (scenarios 2923-2930)

- 2923-2928 pin Maya's Trax clip scheduler rules (measured in mayapy through `getAttr -time`): relative translate /
  scale / custom channels vs absolute rotations and booleans, chains of clips, overlap, weights, hold, pre / post
  cycles, scale, `-allAbsolute` / `-allRelative`, disabled clips and Create Blend. The kit evaluates clips itself
  (`kit/src/allset/operators/trax_eval.py`) and keeps the result on a generated `Trax Result` NLA track; the rules
  are listed in that module's docstring.
- 2929-2930: Mesh > Smooth Proxy builds Maya's second mesh (`operators/smooth_proxy.py`): group, smoothed mesh with
  Maya's vertex / edge numbering, border corners kept, first picked mesh only, live update from the cage.
- `blender_child.mel_eval` runs several plain `;`-separated statements in turn (`performSetOffsetObject;
  performSetHierarchyRoot;`, 2915).

## Trax Match Clips (scenarios 2931-2935)

`clipMatching` (Trax Editor > Modify > Match Clips) needs the character's clip ghost root (Set Clip Ghost Root). It
writes the source clip's `offsetXform` as Maya does: Full rotation = R_s^-1 R_d; Projected = a turn about Y by the
difference of the two poses' quaternion twists about Y; Full translation = T_d - T_s Rm; Projected translation without
Y. The clip plays the offset by adding its translation to the ghost root's translate (not rotated); for a turn about Y
only it plays rx, ry + yaw, atan2(sin rz, cos rz cos yaw); any other offset uses the rigid product (open: Maya's rule
for Full matches between tilted poses, and for yaws beyond 90 degrees on tilted poses). `getAttr <clip>.offsetXform`
reads it; the current time ends at the destination's match time. Kit: `operators/trax_eval.py` with
`operators/trax_match.py`, command in `command_line/cmds_gaps_trax_ops.py`. Rows: 2931 full on a yaw-only clip, 2932
projected on a tilted clip at 20 % / 90 %, 2933 translation only, 2934 rotation only, 2935 projected translation only.

## Separate pivots (scenarios 3300-3304)

The kit keeps Maya's rotatePivot / scalePivot / their translates / rotateAxis / shear (`kit/src/allset/maya_pivots.py`,
design: `docs/pivots_design.md`). `dump_blender.py` treats the transform's own Pivot constraint `allset_pivot` as a
kit part (no Maya constraint node) and reports a keyed `["allset_rotatePivot"]` (etc.) curve as Maya's rotatePivotX /
... / shearYZ curve. Rows 3300-3304 cover xform -ws -piv on a scaled object, rotateAxis + shear + Freeze with a child,
scale / rotate -p with a partial Freeze and Reset, keyed pivots, and spaceLocator -p. 3305: Group under World with
Center pivot (also the Group option window's path). 3306: Rebuild Surface to degree 7 (Blender draws order 6 at most;
the kit's surface record keeps Maya's degree-7 surface; the fit space of a degree change is the union of the knots at
their degree-elevated multiplicities). 3307: separate pivots through FBX and Alembic both ways: `xform -os -rp` sets the
rotate pivot to the object-space point's place in the rotate pivot's space (`-q -os -rp` reads it back), parenting a
turned child under a non-uniformly scaled parent gives Maya's shear split, the kit's FBX / Alembic import reads
RotationPivot / RotationOffset / ScalingPivot / ScalingOffset and Alembic's pivot and shear ops into the pivot model,
and its exports write them (Alembic: Maya's whole op stack with the mesh in Maya's object space). FBX has no shear:
Maya's own FBX round trip loses it the same way (control). `compare.py` now also moves a difference into the control
note when ours matches Maya's own round trip on that item within tolerance (float noise made the lines differ).

## MEL (scenarios 3400-3429) and Maya ASCII (scenarios 3500-3553)

MEL rows (`tools/gen_mel.py`): each scenario runs a MEL script with `maya.mel.eval` (mayapy: real MEL; Blender: the
kit's MEL interpreter, `kit/src/allset/mel/`, its commands = this run's `maya.cmds`, stand-ins included) and compares
the scene and the returned values (`out_*`). `blender_child.py` keeps the old fast paths of `maya.mel.eval` (bare
runtime commands, `MEL_PROCS`, `mel:` stand-ins) and hands everything else to the interpreter; a command the shim
lacks is "unsupported: mel <name>", a flag it lacks "unsupported: <cmd>: Invalid flag". mayapy keeps top-level MEL
variables for the whole session (across scenarios, and a variable declared again keeps its first type), so the
generator wraps proc-free scripts in `{ }`. `files/mel/lucy_ring.mel` is the sourced file of 3426.

Maya ASCII rows (`tools/gen_ma.py`): `PARITY["import"] = ["ma"]` and `["reexport"] = ["ma"]` (format "ma" in
`common.IO_EXT`): mayapy saves the scene with `file -exportAll -type mayaAscii` to `files/<row>.ma`; row `<row>@ma`
is the kit's File > Import of that file (history compared: the reader replays construction history,
`compare.IO_KEEP_IMPORT`); row `<row>@re-ma` is the kit's File > Export All (.ma) opened in Maya (`file -open`), and
`@ctl-ma` Maya's own .ma round trip (control). 3500-3528 reuse the scenes of rows 300-320 / 350-358, 3550-3553 are
their own (history chain with a per-face material, primitives with creation flags, curves / locators / pivots, custom
attributes and connections). The kit writes its .ma files of paths under `files/` (`file -save` / `-exportAll` of a
.ma) to `<PARITY_OUT>/kit_files/` (`cmds_mel_ops.MA_PATH_HOOK`), never over Maya's files.
.mb (Maya Binary) is a closed format: not read; convert in Maya with `file -type "mayaAscii"` (Save As .ma).
Rows 3554-3559 (`tools/gen_ma.py`): deformer stacks (Orig -> blendShape -> skinCluster: the writer chains
`bs.og[0] -> sk.ip[0].ig`, the reader follows a deformer's output through the next ones; the kit binds a skin to the
blend-shaped mesh like Maya), constraints (`mel/ma_constraints.py`: point / orient / scale / parent / aim as Maya nodes
under their owners, weights, `.o` offsets, parent `tg[i].tot` in the target's scaled space and `.tor` against its
rotation only, aim vectors / world up), NURBS surfaces (`mel/ma_surfaces.py`: makeNurb* history replayed, else `.cc`
data with V fastest and periodic CVs repeated; written as `.cc`), references (`mel/ma_refs.py`: `file -r` loads the kit
reference when a .blend twin exists, else reads the .ma into the namespace; the reference node's `.ed` edits applied;
written as `file -rdi` / `file -r` plus a reference node with transform edits; 3557 is LIMIT for the creation node name
like 2200), replay flags (`polyExtrudeFacet -lsx/-lsy/-lsz/-lt`, `move -ls` on objects; `command_line/cmds_gaps_ma_ops.py`)
and Slow / Fast tangents (Maya: tan 30 / 60 degrees per second whatever the keys; codes 6 / 7). File > Open Scene lists
and opens .blend and .ma. Not written yet: cluster / nonLinear / lattice / wire deformers (skipped with a warning).

The command flag table of the MEL parser comes from Maya's public `help` output:
`mayapy ../master/maya_dump_cmd_syntax.py` -> `master/maya2027_cmd_syntax.json` -> `kit/tools/gen_mel_syntax.py`.

## Animation-layer bakes and Merge Layers (scenarios 3600-3631, tag alayer)

Generated by `tools/gen_alayer.py`. 3600-3615: `bakeResults` Smart Bake (`-smart`, `-smart true <tol>`), Sparse Curve
Bake, `-oversamplingRate` and the animation-layer flags (`-bakeOnOverrideLayer`, `-removeBakedAttributeFromLayer`,
`-removeBakedAnimFromLayer`, `-destinationLayer` / `-resolveWithoutLayer`), recorded in mayapy. 3620-3631: the Animation
Layer Editor's Layers > Merge Layers (`performAnimLayerMerge 0` with Maya's `animLayerMerge*` option variables); the
procedure needs the Layer Editor, so these goldens come from GUI Maya (`gui_record.py` opens the Channel Box / Layer
Editor first for `_al_merge` names; copies in golden_gui/). Layered curves are read with
`animLayer -q -findCurveForPlug` (the kit answers with a curve name its `keyframe` / `keyTangent` queries accept).
GUI probe of the option windows and dialogs: `ui/alayer_gui_probe.py` (out/alayer*, screenshots; Maya shows no
dialog while merging or baking layered objects). The Blender dump lists a BaseAnimation curve of an attribute no
layer blends any more as the attribute's animation (Maya connects it directly).
Smart bake of layered channels: Maya turns some keys Fixed (both sides, numerical slope over 1/30 frame) by a rule
not fully identified; the kit fixes a key when, on a side, |numerical - Auto slope| > 0.5 |Auto| and > 0.12 |secant to
that neighbour| (`anim_bake_smart.layered_fixed`; 87 of 132 probe curve sets exact, 3612 / 3615 / 3626 exact;
constraint-driven channels stay Auto). Increase Fidelity: one pass, a segment straying more than tol % of its value
change gets one key at its middle sample (3605, 3630); Maya's deeper splits at low tolerances (0.5 %, 0.2 %) are not
identified. An Override layer holds a static value (the attribute's value at the current time when the object joined
the layer, Maya's animBlendNode inputB) for member attributes it has no curve for: a one-key F-curve listed in the
action's `allset_static` that the kit's curve readers skip and a key replaces (3628). Open: 3627 (Maya labels a
constant merged curve's key 8 out side Fixed; same slope and values).

## TODO rows (recorded ahead)
A scenario header key `todo: <what is missing>` marks a row whose Maya golden was recorded ahead (while the Maya
trial runs) for a feature the kit does not have yet. A failing TODO row reports as TODO (counted apart, never PASS);
once the kit matches, it reports PASS and the key should be removed.

## XGen / Interactive Groom / Bifrost (scenarios 4000-4099, tag groom)

Generated by `tools/gen_groom.py`. `run_maya.py` loads `xgenToolkit` (autoloaded in GUI Maya, pluginPrefs). Opt-in dump
`"xgen"` (`xgen_dump.py`, compared by `compare_xgen.py`): per `xgmSplineDescription` shape the spline count, every
spline's CVs (Maya: Generate > Cache > Export Cache, `xgmSplineCache -export`, read back with AbcImport into a namespace
that is deleted again; the dump runs last), history, the xgm nodes' attribute values, the shape's width attributes
and bound meshes.

- 4000-4044 Interactive Groom: `xgmCreateSplineDescription` (`-name` required, count = world area x density, CVs
  evenly along the root normal, base baked at creation), `xgmSplineQuery`, Rebuild (`-cvMode global`; Maya refuses
  < 4 CVs and says "unitLength" is not supported yet), density scale, the modifiers inserted the Node Editor way
  (`createNode xgmModifier<Type>` between `sculpt.outSplineData` and `<shape>.inSplineData`): Scale (length x scale x
  mask), Cut, Displacement, Noise, Clump / Collision / Linear Wire / Guide (no change headless), mute; Convert to
  Polygons (`xgmSplineGeometryConvert`), Curve to Spline (`xgmCurveToSpline`: the curves replace the splines, every
  spline gets the largest CV count), Export Cache -> NURBS curves. Kit: `kit/src/allset/command_line/cmds_groom_ops.py`
  (hair Curves object + data nodes), menu items `operators/groom.py`.
  LIMIT: root placement is XGen's own seeded generator (it also drops a few roots: 49 of 50 at density 0.5, 96 for
  99.4 on the sphere); Noise is XGen's noise function. TODO: Displacement `base` rule (4028), Convert to Polygons
  guide / strip joints (4041), Curve to Spline root snapping (4042, 4043: Maya moves a root up to 0.03 cm towards
  the plane centre), `xgmSplineCache` export / import (4044).
- 4050-4058 legacy XGen through the public `xgenm` API (createDescription, objects, get/setAttr, addFXModule,
  exportPalette, deleteDescription). Each sets `xgenm.setProjectPath` to `files/b40/xgproj/` first: XGen makes
  folders under the project (the default project would be the user's ~/maya). Kit: `command_line/xgenm_api.py`
  (injected as `xgenm` by `blender_child.py`), defaults in `command_line/xgen_legacy_data.py` (read from the goldens).
  Primitive generation itself is not built.
- 4080-4083 Bifrost Graph / BOSS: Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in, no
  bifrost module): rows written ahead (`unverified` + `todo`), to record once Bifrost is installed.

## MASH (scenarios 3900-3999, tag mash)

Generated by `tools/gen_mash.py`; report `report_mash.md` (in `EXTRA_REPORTS`). Rows build networks with Maya's public
MASH Python API (`MASH.api.Network` / `Node`; `blender_child.py` injects the kit's `command_line/mash_api.py` as
`MASH.api`) and dump every network's per-point output with the opt-in `"mash"` / `"mash@<frames>"` dump
(`mash_dump.py`: mayapy reads the waiter's `outputPoints` array data through the API 1 `MFnArrayAttrsData`, since
the plug-in rebinds `maya.api.OpenMaya`; Blender reads the waiter points the Geometry Nodes output instances; compared
per point: position, rotation, scale, id, visibility, objectIndex, frame, colour and the Color node's `cs_<set>`).
Kit: `operators/mash_nodes.py` (engine + Geometry Nodes output), `mash_ops.py` (menu items, MASH Editor, sidebar
MASH tab), `command_line/cmds_mash_ops.py`. Record with `MAYA_APP_DIR` pointing at a scratch folder.
- Maya rules measured here: Linear `amp * i / (n - 1)` (+ ramped Rotate / Scale amounts, Linear only); Radial
  `R (sin a, cos a, 0)`, `a = angle * i / n`, rotate Z `-a`; Grid X / Z centred, Y from 0, X fastest then Z then Y;
  mesh Vertex / Face / Edge frames: Y = normal (angle-weighted vertex normals; face centre = outline centroid),
  Z = minus the summed per-corner gradient of U made perpendicular, X = Y x Z (edges: Y = from the second vertex
  to the first, Z = surface normal); Voxel cells of voxelDensity over the bounding box; Signal Trigonometry phase
  `stepAmount / 10 * (1, 0.7, 0.3)[axis] * (id + 1) * signalScale + 0.1 * timeScale * frame`; falloff weight
  sphere `1 - (d^2/r^2 - inner) / (1 - inner)`, cube linear in the largest local coordinate; Visibility weight > 0.5;
  Delay re-evaluates the chain `timeStep * id + offset` frames earlier; Replicator copy k turns / scales the points
  about the origin by `k / replicants` of its amounts; Repro meshes list copies object by object, edges in face
  corner order.
- `limit` rows: Maya's random streams (Random node, Spherical / Volume / Scatter / random mesh modes, ID Cycle,
  Signal / Noise noise types). `todo` rows: Curve, Influence, Python, Breakout, Spring, World, Explode, Points,
  Flight, Trails, radial offset, deformers, dynamics, nParticles, Rename, Instancer Pivot. `unverified`: Switch
  MASH Geometry Type (a no-op in mayapy), Trig / Blend / Inherit / Maths (`addNode` fails in mayapy: the waiter's
  Attribute Editor template refresh raises) - record in GUI Maya. Maya 2027 has no MASH_Merge node type.

## Arnold / MtoA (scenarios 3800-3892, tag arnold)

Generated by `tools/gen_arnold.py`. Maya 2027.3's bundle ships MtoA 5.6.4 (Arnold 7.5.4) but the Ubuntu install
skipped it: the bundle's package (`~/Downloads/maya2027/Packages/package.tgz`, the installer's "extract" mode) is
unpacked to `~/apps/mtoa2027` (no root, no system change). `run_maya.py` adds it to `MAYA_MODULE_PATH` when the
folder exists (and sets `ARNOLD_ADP_DISABLE=1`); every scenario runs `loadPlugin mtoa` itself, so only the 38xx rows
load Arnold (record them alone: `run_maya.py -k _ai_`). `master/maya_dump_arnold.py` (mayapy) dumps every MtoA node
type's attributes (listAttr / attributeQuery / getAttr / aliasAttr, plus the ai* attributes on Maya's node types and
the createOptions nodes) to `master/mtoa2027_nodes.json`; `kit/tools/gen_arnold_data.py` turns it into the kit's
`command_line/arnold_nodes.json`.

- 3800-3837: node tables (listAttr, -k, getAttr type and value of every attribute, nodeType -inherited,
  getClassification, connections, selection) of all 175 MtoA node types, by family.
- 3838-3855: attributeQuery ranges / short names / enums, setAttr of every aiStandardSurface group, range errors,
  shading-group assignment (object / faces), networks (aiImage / aiNormalMap / aiNoise / aiColorCorrect / aiRange /
  aiBump2d / aiRampRgb), aiMixShader, aiLayerShader, ramps, ai* attributes on Maya shaders / meshes / curves /
  cameras, displacement, a Maya file texture on an Arnold shader, rename / delete, duplicate -upstreamNodes.
- 3860-3868: Arnold lights (mtoa.utils.createLocator / createMeshLight, shadingNode -asLight), light values, ai*
  attributes on Maya lights, light filters. 3870-3879: createOptions, render options, AOVs (mtoa.aovs), drivers,
  flush caches, atmosphere / imagers, light-group and Cryptomatte AOVs, operators, keys (todo).
- 3890-3892: Maya ASCII import / re-export of Arnold networks, lights and render settings.
- `mtoa.core` / `mtoa.utils` / `mtoa.aovs` are injected on the Blender side from the kit's `command_line/mtoa_api.py`.
- Pixels are not compared: the kit renders Arnold shaders / lights / settings with Cycles through documented
  equivalents (`kit/src/allset/operators/arnold_build.py`).
- 3870 `accepted_skip` out_renderer: headless mayapy keeps mayaSoftware (accepted difference, as before).
