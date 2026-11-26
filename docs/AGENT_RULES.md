# Rules for agents working on BlenderDCC / LucyMaya (read fully before starting)

Project: /DATA/lucylabs/experiments/BlenderDCC. Read CLAUDE.md there and parity/README.md first.
Product: LucyMaya, a Blender 5.2 add-on (kit/src/allset, internal id `allset`, branch `dcc`) that replicates Maya 2027.3 exactly.

## Hard rules
- Never write, modify or delete anything under ~/maya (the user's real Maya prefs/project). Redirect any Maya-home paths.
- Observe Maya only through behaviour: public maya.cmds / MEL / OpenMaya inputs and outputs, Autodesk public docs.
  Never inspect Maya's install files, binaries or internals; no reverse engineering. .mb is a closed binary
  format: do not decode it by inspecting bytes.
- Do NOT commit or push. The coordinator verifies and commits.
- PC safety: GPU 0 is the display GPU (keep heavy work off it); check `free -g` before heavy work; keep parallel
  Blender jobs at -j 6 or less; disk is tight (/DATA ~27 GB free, / ~43 GB free): clean your own scratch output.
- No data to Autodesk (user's order): every maya / mayapy launch must be prefixed with
  `env MAYA_DISABLE_CER=1 MAYA_DISABLE_CIP=1 MAYA_DISABLE_ADP=1 MAYA_DISABLE_CLIC_IPM=1` (no crash reports,
  no usage analytics). If Maya crashes, never run or allow senddmp / the crash-report dialog to send.
- Never trigger Maya items that open a web browser or go online (Help menu, "About ..." items such as
  Cache > Alembic Cache > About Alembic, Learning/Tutorials, Autodesk account, Content Browser downloads).
  The UI run once opened Firefox on the user's desktop this way (2026-11-26).
- Internet research is allowed and encouraged (user, 2026-11-26) when it makes an implementation exact:
  Autodesk's public Maya docs (help.autodesk.com: command/node references, MEL and .ma docs), the Alembic
  project, public specs, papers, forum answers. Use WebSearch/WebFetch from your own tools, not by triggering
  Maya's menus. Read only; never upload project files, scene data or user details anywhere.
- GUI Maya on :0 (user's screen): keep ONE persistent session per run and drive it through a local
  `cmds.commandPort` (Unix socket under /tmp/claude-1000); reset between items with file -new; auto-close modal
  dialogs from inside Maya. Never relaunch Maya per item or batch (user, 2026-11-27); restart only after a crash
  or a hang over 2 minutes.
- parity/run_maya.py sets MAYA_APP_DIR to parity/out/maya_app (seeded with a read-only copy of ~/maya/2027/prefs),
  so mayapy never writes FBX logs, projects or scripts into ~/maya. Any other mayapy or GUI Maya launch must also
  set a scratch MAYA_APP_DIR.
- Only one mayapy at a time: always `flock -o /tmp/claude-1000/mayapy.lock mayapy ...` (plain flock leaks the lock).
- GUI Maya on display :0 is owned by the UI-harness agent only. Others use mayapy.
- Kill Maya only with: `for p in $(pgrep -f "^/usr/autodesk/maya2027/bin/maya.bin"); do kill $p; done`
  (never `pkill -f "maya.bin -command"`: it matches your own shell).

## Shared-tree rules (several agents edit the same tree at once)
- Own your files. New shim commands go in NEW `command_line/cmds_<yourtag>_ops.py` modules registered
  append-only in cmds_shim.py. If you must edit a shared file, keep the edit small and local.
- Kit tests: `cd kit && flock /tmp/claude-1000/kitbuild.lock env ALLSET_SANDBOX=<yourtag> python3 tests/run.py -k <exact> --blender ~/apps/blender-5.2.4-linux-x64/blender`.
  Full suite: add `-j 8` (parallel workers, each in its own sandbox; minutes instead of hours). Timing tests
  (e.g. test_marquee_time_slider_cost) can fail under parallel load: re-run them alone before calling them broken.
  Tests may not use exec/eval/sys.modules lookups or write persistent preferences (step130). New user-visible
  strings need ja_JP, zh_HANS, zh_HANT translations (tools/i18n_strings.py --missing ja_JP; tools/gen_i18n_template.py).
- Parity runs: export PARITY_SANDBOX=<your scratch dir>, PARITY_OUT=$PARITY_SANDBOX/out, and
  `python3 compare.py --report <your own report file>`. `-k` is a SUBSTRING match: pass exact scenario names.
- Scenario headers: `limit` (documented Blender limit -> LIMIT, never PASS), `unverified` (no valid Maya
  recording -> UNVERIFIED). Never mark something accepted/limit just to make it pass; fix it or document why.
- Before handing back: run the full kit suite once (`tests/run.py` without -k) and the parity scenarios you
  touched; report exact numbers, files changed, and anything left open.
