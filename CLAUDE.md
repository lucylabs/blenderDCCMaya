# Research project: Maya and Nuke workflow replication in Blender

Separate research project (not MasterMove, not BFS). GPL-3 is fine.

## Goal
Fully replace both Maya and Nuke with Blender, so the user can drop both tools. Not just the look: same keymaps, layouts, menus, panels, naming and behaviour, plus the real features underneath (Nuke: channels, bbox/ROI, deep, 3D, RotoPaint, Tracker, expressions, gizmos, Python, .nk; Maya: Y-up, pivots, Channel Box, Outliner, Attribute Editor, marking menus, later .ma/.mb and MEL).

Nuke is installed on this machine: use it for side-by-side behaviour and pixel-output comparison only (no inspecting its files or internals). Maya: 2027.3 30-day trial installed 2026-11-24 (expires ~2026-12-24); same rule, behaviour comparison only. Plan Maya side-by-side checks inside the trial window, and keep building from docs and user feedback.
- Installed by hand on Ubuntu 24.04 (Autodesk supports RHEL/Rocky only): scripts and log in ~/Downloads/maya2027 (install_maya_ubuntu.sh, fix_maya_*.sh, install_ubuntu.log). Compat libs live in /opt/Autodesk/compat-* ; /etc/pki/tls/certs/ca-bundle.crt and /usr/tmp are symlinks Maya needs.
- Launch: `__GLX_VENDOR_LIBRARY_NAME=nvidia maya`. Works on the physical display :0; crashes on the Chrome Remote Desktop display :20 (viewport GL context), unresolved.

## Reference
- https://github.com/5hyuns/maya-workflow-kit-for-blender: pure-Python GPL-3 extension, Maya mode toggle, 1,069 of 1,911 Maya menu items. Its limits (original kit): Z-up, single pivot, Blender docking, no .ma/.mb, no MEL; this fork now has Y-up display, separate pivots, MEL and .ma.
  - User decision 2026-11-24: reuse it as the starting point for the Maya side (keep GPL credit, rename: no "Maya" in product name). Clone in reference/maya-workflow-kit-for-blender (package `allset`, ~270k lines of src).
  - Current version needs Blender 5.0+ (tested 5.2 LTS/5.3); v0.6.2 is the last for Blender 4.5. Shelf icons are code-drawn (no Autodesk icons); icons/blender_icons.zip is Blender's own.
- Build from Autodesk/Foundry public docs, tutorials, and artist feedback. No reverse engineering. No copied icons, artwork, themes or doc text; no Autodesk/Foundry brand names in the product name.
- User decision 2026-11-24 (overrides the line above for now): replicate Maya exactly, including names and artwork, to avoid confusion; revisit artwork/naming later before anything is shared. Proposed safeguard: load Maya artwork at runtime from the user's own install (/usr/autodesk/maya2027/icons etc.), never copy it into this repo or a distributed build.

## Decisions so far
- Keep Blender Z-up internally; present Y-up visually:
  1. Theme: swap the Y/Z axis colours (vertical axis green, floor depth axis blue).
  2. Add-on: hide the nav gizmo and draw a Y-up corner triad or ViewCube (gpu + blf draw handler), Maya-style view names, and a Y-up Channel Box (Maya Y = Blender Z, Maya Z = -Blender Y).
  3. Optional later: small fork to relabel axis text in C.
- Ortho views already match: Blender front/top/right = Maya front/top/side.
- Nuke: an add-on can give the workflow feel (Tab search, node names, Properties Bin, 1/2 viewer inputs). Real Nuke nodes (channels, bbox/ROI, deep, 3D, RotoPaint, .nk) cannot be added from Python, so a real engine is needed. Options: (1) fork Blender's compositor in C++, (2) own node tree + engine as an extension with a compiled core (C++/Rust wheel using OIIO, OpenEXR incl. deep, OCIO), (3) separate comp app linked to Blender. Recommended: option 2 (Nuke semantics, no fork to maintain). Not yet confirmed by the user.

## Plan (proposed; user will choose the starting point)
1. Shared base: one extension with a mode switch (Blender / Maya / Nuke) and a keymap/menu/theme swap system.
2. Maya Y-up prototype: theme preset, Y-up corner triad and view names, Y-up Channel Box.
3. Nuke engine spike (parallel to 2): design doc + tiny Read -> Grade -> Merge -> Write with real channels and bbox, compared to installed Nuke.
4. Alternate after that: Maya everyday workflows; Nuke viewer, cache, Transform, Roto, .nk import, etc.
Alternatives: Maya first and Nuke later (easier, risk left for last), or Nuke first (risk first, slow to show usable results).

## Long-term engine decision (2026-11-24)
- Stay on Blender's original code for now. Later, if needed: profile, move slow algorithms to compiled Rust (PyO3) or C++ modules shipped as extension wheels; a small C/C++ Blender fork only for true Python limits (separate pivots, docking, field drag, C-drawn axis text, Nuke-grade comp internals). No full Rust rewrite.

## Exact-replication check (built 2026-11-24)
- `parity/`: scenarios are plain maya.cmds files (`scenarios/*.py`); `mayapy run_maya.py` writes `golden/*.json` (Maya 2027.3 reference, keep after the trial), `python3 run_blender.py -j 12` runs them in headless Blender with the fork (Maya mode, Up Axis Y, Maya units), `python3 compare.py` writes `report.md`. `blender_adapters.py` covers commands the kit's cmds shim lacks (marked "adapter"). See parity/README.md.
- `master/`: master list of all Maya menu items (2,793 incl. editor menus), 495 hotkeys, 64 known gaps and scenario results. Rebuild with `python3 master/build_master.py` after each harness run; page https://claude.ai/artifact/NxPEXUVREdW4srfqr7iAL2 (republish master/page/index.html with data.json).
- Kit menu data is now Maya 2027 (tools/gen_menu_data.py merges master/maya2027_ui.json, dumped from GUI Maya by master/maya_dump_ui.py; menus don't exist in mayapy standalone).
- Menu item command strings (all 1,895 main-menu items, all menu sets): master/maya2027_menu_commands.json, dumped in GUI Maya by master/maya_dump_commands.py; use it to script items without a runtime command (48 of the 74 left untested after batch 16; the other 26 are editor-menu items needing the editor open).
- Status 2026-11-27 (round 22, on `dcc`, pushed to lucylabs/blenderDCCMaya): kit suite 5551/0 (`tests/run.py -j 8`); parity 2520/2735 PASS, 179 LIMIT, 11 UNVERIFIED, 24 TODO (header `todo`: Maya recorded ahead, kit not built yet), 1 open (3627: Maya labels one key 'fixed' with identical numbers). Round 22: plug-ins Arnold/MtoA 5.6.4 (3800-3892; MtoA unpacked from the Maya bundle to ~/apps/mtoa2027, run_maya.py adds it), MASH on Geometry Nodes + Python engine (3900-3999), XGen/Interactive Groom (4000-4058; Bifrost NOT installed in this Maya: 4080-4083 need the user to install it), tool contexts (4200-4216, GUI goldens), round-21 gaps closed (bevel numbering, extrude wall UVs, override static values, Trax Match Clips, .ma constraints/refs/NURBS surfaces/deformer stacks/Open Scene, FBX/Alembic pivots, rebuild degree 7). UI layer: option boxes 409/416 match, tools field by field 736/1826 fields, editor menus recorded, Arnold menu in the bar; GUI Maya is driven as one persistent session via commandPort (parity/ui/run_maya_session.py). Maya UI recordings (JSON, no screenshots) kept in parity/ui/maya_rec/. run_maya.py uses MAYA_APP_DIR=parity/out/maya_app so ~/maya is never written. Master: 2949 menu items (63 Arnold), 1727 tested, 1580 match. Open user decisions: Bake Simulation 'Keep' doubling; nConstraint items mapped to stand-in nodes vs greyed; adding menu-bar data for Hypergraph/Node Editor/Outliner/etc. (89 editor rows); keep MtoA in ~/apps/mtoa2027; install Bifrost before the trial ends.
- Round 21 status 2026-11-27 (kit commit 3107b62b, round 21, on `dcc`, pushed to lucylabs/blenderDCCMaya): kit suite 5421/0 (`tests/run.py -j 8`, minutes not hours); parity 2321/2450 PASS, 116 LIMIT, 2 UNVERIFIED (1437, 1445), 11 open: 3409 + 3550 x3 (kit bevel/smooth UV diffs exposed by MEL/.ma rows), 3605/3612/3615/3626/3627/3628/3630 (anim-layer smart bake: Maya's Fixed/Auto tangent pick, Increase Fidelity keys, Override-layer static value). Round 21: Trax clips accumulate like Maya (operators/trax_eval.py), Smooth Proxy = Maya's second mesh, separate pivots in the add-on (maya_pivots.py, docs/pivots_design.md; no longer a Blender limit), MEL interpreter (src/allset/mel) + .ma read/write (.mb: closed format, convert in Maya), option windows 302/315 match GUI Maya (parity/ui/, report_ui.md; Maya screenshots in parity/ui/out are local only), anim-layer Merge/Smart/Sparse bake (3600-3631), time settings kept across mode switches (switch_time.py). Scenario ranges: 2923-2930 Trax, 3100 UI, 3300-3304 pivots, 3400-3429 MEL, 3500-3553 .ma, 3600-3631 anim layers, 3700-3701 uifix. Agent rules: docs/AGENT_RULES.md; artist feedback: docs/FEEDBACK.md. Master: 1716 menu items tested, 1576 match. Open user decision: Bake Simulation 'Keep' (Maya 2027 leaves layers active = doubled playback; kit menu avoids it, kit issue #143).
- Earlier status 2026-11-25 (commit 6be817e3, round 20):, round 20, on `dcc`, local only): kit suite 5302/0; parity 2147/2277 PASS, 118 LIMIT, 6 UNVERIFIED (header `unverified`: no valid Maya recording, never PASS), 6 open (2909, 2912–2915, 2920: Trax clip-model redesign, user decision); batch 19 = 3000–3006 (UV/Shape Editor menus all accounted for); UV Editor and Shape Editor menus are Qt-built, not visible to lsUI, so their commands need Maya docs; master: 984 menu items not scriptable, 171 plug-in, 86 scriptable left untested (74 need a GUI menuItem -q -command dump) (Maya->kit imports 43/43, kit exports re-imported in Maya 28 PASS + 2 LIMIT of 30); batch 11 = 1600–1729, batch 12 = 1800–1984, batch 13 = 2000–2148, batch 14 = 2200–2362, batch 15 = 2400–2568 (gen15.py --notes appends the not-scriptable lists to report_batch15.md after compare); 252 GUI goldens; batch 17 = 2800–2855, batch 18 = 2900–2922; editor menu commands in master/maya2027_editor_commands.json (master/maya_dump_editor_commands.py; Graph Editor, Dope Sheet, Trax found, UV Editor and Shape Editor menus not yet); batch 16 = 2600–2761. A scenario header `limit` (reason) reports a documented Blender limit as LIMIT, counted apart, never PASS; coverage batches 8–10 (830–1553); generator scripts in parity/tools/. Batch 7 scenarios 750–826 added; NURBS fit probes in parity/probes/. Scenario batches 01–121, 130–271, 300–360 (file I/O), 400–479 (workflows), 500–611, 620–746. Batch reports: parity/report_batch*.md.
- Parallel-agent rules that worked: each agent owns files; new shim commands go in new command_line/cmds_*_ops*.py modules registered append-only in cmds_shim.py; kit test runs use `flock /tmp/claude-1000/kitbuild.lock env ALLSET_SANDBOX=<own>`; parity runs use their own PARITY_SANDBOX, PARITY_OUT=$PARITY_SANDBOX/out and `compare.py --report <own file>`; only one agent runs mayapy at a time.
- Accepted differences (marked "accepted" in scenario PARITY headers): UV Cut 2e-4 nudge (Blender UV islands), currentRenderer (headless mayapy has no Arnold). Headless-vs-GUI: `parity/gui_record.py` records chosen scenarios in GUI Maya on :0 into golden_gui/; where GUI differs from mayapy the GUI result becomes the golden (headless copy kept in golden_headless/): 973, 974, 1504, 1442, 1450, 1455, 1456, 1461, 1462, 1148, 932, 1127, 1007, 1143; UV Editor scenarios open the UV Editor first. 1437/1445 accepted: their runtime commands do nothing when called from a script, even in GUI Maya. 1156/1157 (joint-label commands) behave the same in GUI Maya, so those are real kit differences. Known Blender limits: two meshes (or objects) can't share a name, BMesh can't hold duplicate faces, Bezier lattice, Maya's Unfold3D/curve refit algorithms, polyReduce face counts (Maya's quadric tie-break order; vertex counts match), boolean self-touching faces (Blender splits them), chamfer-off bevel strip order. `accepted_skip` keys in compare.py (per scenario, documented in parity/README.md): face_uvs, normals, anim_samples, parents, shape_names, unevaluated.

## Before any commercial release of the Maya side (not legal advice; get a lawyer to review)
- Licence: the fork is GPL-3 (Blender API + kit). Selling is allowed, but every buyer gets full source and may share it; no closed or per-seat licensing; keep 5hyuns' credit. Any compiled module shipped inside must be GPL-compatible.
- Remove all Autodesk artwork (icons, splash, theme) and anything loaded from the user's Maya install; use own or the kit's code-drawn icons.
- No "Maya"/"Autodesk" in product name, logo or branding; descriptive wording only; check the final name for conflicts.
- Check the Maya trial licence terms on storing Maya output as golden test data and publishing comparisons.

## Constraints
- PC safety: GPU 0 is the display GPU; keep heavy jobs off it. Check RAM before heavy work.
- Never write, modify or delete anything under ~/maya from tests or agents (the user's real Maya prefs and default project; a kit test once overwrote ~/maya/projects/default/workspace.mel, restored 2026-11-25 by letting GUI Maya regenerate it). GUI Maya recordings may write there as Maya normally does.
- No data to Autodesk (user, 2026-11-26): launch maya/mayapy with `env MAYA_DISABLE_CER=1 MAYA_DISABLE_CIP=1 MAYA_DISABLE_ADP=1 MAYA_DISABLE_CLIC_IPM=1`; never send crash reports.
- Commit or push only when the user asks.
- Discuss, then implement; present 2-3 options for design choices.

## Repo: https://github.com/lucylabs/blenderDCCMaya (private, created 2026-11-26)
- `main` = this project folder (parity/, master/, docs/, dcc_workflows/, CLAUDE.md); `kit/` is a submodule = branch `dcc` of the same repo. Clone with `git clone --recurse-submodules`. Not tracked: parity/out*, reference/maya-workflow-kit-for-blender.

## Fork (main code from 2026-11-24): kit/
- `kit/` = git clone of the Maya Workflow Kit, remote `upstream`, our branch `dcc`. Extension source `kit/src/allset`; internal package/operator names stay `allset` (930+ operators, saved props) so upstream fixes can still merge; only the visible name is "DCC Workflows".
- Runs on Blender 5.2.4 LTS at ~/apps/blender-5.2.4-linux-x64 (`~/.local/bin/blender52`); linked into ~/.config/blender/5.2/extensions/user_default/allset.
- Kit already has ViewCube, triad and view names (ui/view_furniture*.py) and a Channel Box (ui/cb_*.py, channels in ui/cb_keys.py MAIN), all Z-up by design.
- Issue study of all 444 kit issues: reference/kit-issues/KIT_ISSUES.md, kit_issues.csv; page https://claude.ai/artifact/7KAenzcVGWTKJVcdHu3X3a

## Prototype (dcc_workflows/, Blender 4.2+ extension, tested on 4.5.1 LTS at /opt/blender; superseded by the fork, kept as reference for the Y-up code)
- `prefs.py`: mode (Blender / Maya / Nuke placeholder), orientation widget (triad / view cube / both), Maya theme toggle. Mode switch also in the top bar.
- `modes.py`: enter/leave per mode; re-applies on file load.
- `maya/axes.py`: Y-up mapping. Maya default rotate order xyz = Blender 'XZY' with euler (rx, -rz, ry).
- `maya/channel_box.py`: computed get/set Object props (nothing stored), sidebar tab + Properties Object-tab panel (re-registers Blender's Object panels so it sits first).
- `maya/overlay.py`: POST_PIXEL triad, view names, view cube; invisible per-part gizmos do the cube's hover/click.
- `maya/theme.py`: axis swap + greys; backup JSON in the extension user folder, restored on leave.
- `maya/workspace.py`: "Maya" workspace, Properties area on the Object tab.

## Testing without touching the user's Blender
- Isolated user folder: `BLENDER_USER_RESOURCES=<scratch>/userres` with the extension symlinked into `extensions/user_default/`.
- GUI on CPU, off GPU 0: `__GLX_VENDOR_LIBRARY_NAME=mesa LIBGL_ALWAYS_SOFTWARE=1 xvfb-run blender ...`; capture with `ffmpeg -f x11grab` (Blender's own screenshot is black under software GL).
