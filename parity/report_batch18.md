# Maya parity report

Generated 2026-11-25T14:25:22. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-25T14:01:56).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 2900_ge_ripple_delete | LIMIT | 6 |  |  |
| 2901_ge_redundant_keys | PASS | 0 |  |  |
| 2902_ds_ripple_delete | LIMIT | 4 |  |  |
| 2903_ds_redundant_keys | PASS | 0 |  |  |
| 2904_ds_offset_keys | UNVERIFIED | 7 |  |  |
| 2905_ge_offset_curves | UNVERIFIED | 7 |  |  |
| 2906_ge_clamp_curves | UNVERIFIED | 4 |  |  |
| 2907_ge_buffer_curve_reference | UNVERIFIED | 6 | unsupported |  |
| 2908_trax_split | PASS | 0 |  |  |
| 2909_trax_merge | FAIL | 2 |  |  |
| 2910_trax_trim_before | UNVERIFIED | 4 |  |  |
| 2911_trax_trim_after | UNVERIFIED | 4 |  |  |
| 2912_trax_copy_channel_offsets | UNVERIFIED | 7 | unsupported |  |
| 2913_trax_group | UNVERIFIED | 8 | unsupported |  |
| 2914_trax_ungroup | UNVERIFIED | 8 | unsupported |  |
| 2915_trax_set_clip_ghost_root | FAIL | 8 | unsupported |  |
| 2916_trax_activate_keys | PASS | 0 |  |  |
| 2917_trax_match_clips | UNVERIFIED | 8 | unsupported |  |
| 2918_trax_time_warp | PASS | 0 |  |  |
| 2919_trax_cut | PASS | 0 |  |  |
| 2920_trax_copy_paste | FAIL | 14 |  |  |
| 2921_trax_geometry_cache | PASS | 0 |  |  |
| 2922_trax_merge_cache_clips | PASS | 0 |  |  |

## Details

### 2900_ge_ripple_delete: LIMIT

Graph Editor > Keys > Remove Key > Ripple Delete (pythonRunTimeCommand animcurve_tools.cmd.grapheditor.rippledelete 0): keys of tx (5, 20) and ty (10, 10) picked; the keys in the picked range go, later keys move back by its length.

- query out_keys: Maya (('translateX', (1, 5, 5, 10, 15, 20), (0, 4, 9, 2, 2, 2)), ('translateY', (1, 5, 5, 15), (1, 1, 1, 5))), ours (('translateX', (1, 5, 5.0101, 10, 15, 20), (0, 4, 9, 2, 2, 2)), ('translateY', (1, 5, 5.0101, 15), (1, 1, 1, 5)))
- query out_ksel: Maya (('translateX', (5)), ('translateY', ())), ours (('translateX', (5.0101)), ('translateY', ()))
- box.translateX key times: Maya (1, 5, 5, 10, 15, 20), ours (1, 5, 5.0101, 10, 15, 20)
- box.translateX in-between values differ on 7 frames (worst frame 7: Maya 6.536, ours 6.5482)
- box.translateY key times: Maya (1, 5, 5, 15), ours (1, 5, 5.0101, 15)
- box.translateY in-between values differ on 7 frames (worst frame 8: Maya 1.864, ours 1.8604)

- note: box.translateX tangents: Maya fixed/fixed, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya fixed/fixed, ours auto_clamped/free
- note: known limit: Maya closes the gap with two keys one tick (1/141120000 s) apart; Blender merges keys closer than 0.01 frame (FCurve.update), so the kit's second key sits 0.0101 frames after the first

### 2901_ge_redundant_keys: PASS

Graph Editor > Keys > Remove Key > Redundant Keys (pythonRunTimeCommand animcurve_tools.cmd.grapheditor.removeredundantkeys 0): picked keys whose value equals both neighbours' are removed.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2902_ds_ripple_delete: LIMIT

Dope Sheet > Keys > Remove Key > Ripple Delete (pythonRunTimeCommand animcurve_tools.cmd.dopesheet.rippledelete 0): keys of translateX 10-15 picked; the keys in the picked range go, later keys move back by its length.

- query out_keys: Maya (('translateX', (1, 5, 10, 10, 15, 20, 25, 30), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 20, 30), (1, 1, 1, 5))), ours (('translateX', (1, 5, 10, 10.0101, 15, 20, 25, 30), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 20, 30), (1, 1, 1, 5)))
- query out_ksel: Maya (('translateX', (10)), ('translateY', ())), ours (('translateX', (10.0101)), ('translateY', ()))
- box.translateX key times: Maya (1, 5, 10, 10, 15, 20, 25, 30), ours (1, 5, 10, 10.0101, 15, 20, 25, 30)
- box.translateX in-between values differ on 4 frames (worst frame 12: Maya 5.76, ours 5.7513)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: known limit: Maya closes the gap with two keys one tick (1/141120000 s) apart; Blender merges keys closer than 0.01 frame (FCurve.update), so the kit's second key sits 0.0101 frames after the first

### 2903_ds_redundant_keys: PASS

Dope Sheet > Keys > Remove Key > Redundant Keys (pythonRunTimeCommand animcurve_tools.cmd.dopesheet.removeredundantkeys 0): picked keys whose value equals both neighbours' are removed.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2904_ds_offset_keys: UNVERIFIED

Dope Sheet > Channels > Offset Keys (pythonRunTimeCommandWithArgs animcurve_tools.cmd.offsetcurves 0 "commandMode=animcurve_utilities.eCommandMode.kDopeSheet") of tx keys 5-15 and the ty key at 20.

- query out_err: Maya True, ours False
- query out_keys: Maya (('translateX', (1, 5, 10, 15, 20, 25, 30, 35), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 20, 30), (1, 1, 1, 5))), ours (('translateX', (1, 6, 11, 16, 20, 25, 30, 35), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 21, 30), (1, 1, 1, 5)))
- query out_ksel: Maya (('translateX', (5, 10, 15)), ('translateY', (20))), ours (('translateX', (6, 11, 16)), ('translateY', (21)))
- box.translateX key times: Maya (1, 5, 10, 15, 20, 25, 30, 35), ours (1, 6, 11, 16, 20, 25, 30, 35)
- box.translateX in-between values differ on 8 frames (worst frame 17: Maya 5.76, ours 4.7812)
- box.translateY key times: Maya (1, 10, 20, 30), ours (1, 10, 21, 30)
- box.translateY in-between values differ on 9 frames (worst frame 24: Maya 2.408, ours 2.037)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: unverified: the menu command needs the editor's UI (the offset-curves command evaluates its argument commandMode=animcurve_utilities.eCommandMode... in the Script Editor's namespace, where GUI Maya has animcurve_utilities imported; headless mayapy stops with NameError (with it imported, the selected keys move +1 frame)): record in GUI Maya (gui_record.py)

### 2905_ge_offset_curves: UNVERIFIED

Graph Editor > Curves > Offset Curves (pythonRunTimeCommandWithArgs animcurve_tools.cmd.offsetcurves 0 "commandMode=animcurve_utilities.eCommandMode.kGraphEditor") of tx keys 5-15 and the ty key at 20.

- query out_err: Maya True, ours False
- query out_keys: Maya (('translateX', (1, 5, 10, 15, 20, 25, 30, 35), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 20, 30), (1, 1, 1, 5))), ours (('translateX', (1, 6, 11, 16, 20, 25, 30, 35), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 21, 30), (1, 1, 1, 5)))
- query out_ksel: Maya (('translateX', (5, 10, 15)), ('translateY', (20))), ours (('translateX', (6, 11, 16)), ('translateY', (21)))
- box.translateX key times: Maya (1, 5, 10, 15, 20, 25, 30, 35), ours (1, 6, 11, 16, 20, 25, 30, 35)
- box.translateX in-between values differ on 8 frames (worst frame 17: Maya 5.76, ours 4.7812)
- box.translateY key times: Maya (1, 10, 20, 30), ours (1, 10, 21, 30)
- box.translateY in-between values differ on 9 frames (worst frame 24: Maya 2.408, ours 2.037)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: unverified: the menu command needs the editor's UI (the offset-curves command evaluates its argument commandMode=animcurve_utilities.eCommandMode... in the Script Editor's namespace, where GUI Maya has animcurve_utilities imported; headless mayapy stops with NameError (with it imported, the selected keys move +1 frame)): record in GUI Maya (gui_record.py)

### 2906_ge_clamp_curves: UNVERIFIED

Graph Editor > Curves > Clamp Curves (pythonRunTimeCommand animcurve_tools.cmd.clampcurves 0) of tx keys 5-20.

- query out_err: Maya False, ours True
- query out_keys: Maya (('translateX', (1, 5, 10, 15, 20, 25, 30, 35), (0, 0, 0, 0, 0, 2, 2, 2)), ('translateY', (1, 10, 20, 30), (1, 1, 1, 5))), ours (('translateX', (1, 5, 10, 15, 20, 25, 30, 35), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 20, 30), (1, 1, 1, 5)))
- box.translateX key values: Maya (0, 0, 0, 0, 0, 2, 2, 2), ours (0, 4, 4, 4, 9, 2, 2, 2)
- box.translateX in-between values differ on 23 frames (worst frame 20: Maya 0, ours 9)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: unverified: the menu command needs the editor's UI (Clamp Curves clamps the selected keys to the option box's min / max option variables, which GUI Maya initialises; headless mayapy clamps to 0): record in GUI Maya (gui_record.py)

### 2907_ge_buffer_curve_reference: UNVERIFIED

Graph Editor > Curves > Buffer Curve > Reference (makeReferenceBufferCurve graphEditor1GraphEd) after a Snapshot and a key edit, then Swap Buffer Curve.

- unsupported: mel makeReferenceBufferCurve
- query out_err: Maya True, ours not reached
- query out_keys: Maya (('translateX', (1, 5, 10, 15, 20, 25, 30, 35), (0, 4, 4, 4, 9, 2, 2, 2)), ('translateY', (1, 10, 20, 30), (1, 1, 1, 5))), ours not reached
- query out_ksel: Maya (('translateX', (1, 5, 10, 15, 20, 25, 30, 35)), ('translateY', ())), ours not reached
- box.translateX key values: Maya (0, 4, 4, 4, 9, 2, 2, 2), ours (0, 4, 4, 4, 12, 2, 2, 2)
- box.translateX in-between values differ on 9 frames (worst frame 20: Maya 9, ours 12)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: unverified: the menu command needs the editor's UI (makeReferenceBufferCurve is defined by the Graph Editor's UI scripts; headless mayapy: Cannot find procedure): record in GUI Maya (gui_record.py)

### 2908_trax_split: PASS

Trax Editor > Edit > Split (performSplitClip 0 clipEditorPanel1ClipEditor): clip1 picked, split at the current time 12.


### 2909_trax_merge: FAIL

Trax Editor > Edit > Merge (performBakeClip 0 clipEditorPanel1ClipEditor): two instances of clip1 (frames 1 and 30) picked, merged into one clip.

- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 12.7612, 19.0238, 20), ours (0, 2.053, 6, 8.6522, 10, 0, 2.7612, 9.0238, 10)
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5.8433, 9.3939, 10), ours (0, 0.6061, 2.3371, 4.1567, 5, 0, 0.8433, 4.3939, 5)

### 2910_trax_trim_before: UNVERIFIED

Trax Editor > Edit > Trim Before (traxTrim 0 {}): clip1 picked, trimmed at the current time 12.

- query out_err: Maya True, ours False
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours ('clip1,0,12.000000,12.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n')
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 10, 10, 10), ours (6, 6, 6, 8.6522, 10, 10, 10, 10, 10)
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5, 5, 5), ours (2.3371, 2.3371, 2.3371, 4.1567, 5, 5, 5, 5, 5)

- note: unverified: the menu command needs the editor's UI (traxTrim is defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure): record in GUI Maya (gui_record.py)

### 2911_trax_trim_after: UNVERIFIED

Trax Editor > Edit > Trim After (traxTrim 1 {}): clip1 picked, trimmed at the current time 12.

- query out_err: Maya True, ours False
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours ('clip1,0,1.000000,1.000000,12.000000,1.000000,0.000000,0.000000,0.000000\n')
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 10, 10, 10), ours (0, 2.053, 6, 6, 6, 6, 6, 6, 6)
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5, 5, 5), ours (0, 0.6061, 2.3371, 2.3371, 2.3371, 2.3371, 2.3371, 2.3371, 2.3371)

- note: unverified: the menu command needs the editor's UI (traxTrim is defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure): record in GUI Maya (gui_record.py)

### 2912_trax_copy_channel_offsets: UNVERIFIED

Trax Editor > Edit > Copy Channel Offsets (copyClipChannelOffsets): clip1 then clip2 picked.

- unsupported: mel copyClipChannelOffsets
- query out_clips: Maya ('clip1', 'clip1Source', 'clip2'), ours not reached
- query out_err: Maya True, ours not reached
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n', 'clip2,1,30.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_sel: Maya ('clip1', 'clip2'), ours not reached
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 12.7612, 19.0238, 20), ours not reached
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5.8433, 9.3939, 10), ours not reached

- note: unverified: the menu command needs the editor's UI (copyClipChannelOffsets is defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure): record in GUI Maya (gui_record.py)

### 2913_trax_group: UNVERIFIED

Trax Editor > Edit > Group (createCharacterSummary {}): two clips picked.

- unsupported: mel createCharacterSummary
- query out_chars: Maya ('char1'), ours not reached
- query out_clips: Maya ('clip1', 'clip1Source', 'clip2'), ours not reached
- query out_err: Maya True, ours not reached
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n', 'clip2,1,30.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_sel: Maya ('clip1', 'clip2'), ours not reached
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 12.7612, 19.0238, 20), ours not reached
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5.8433, 9.3939, 10), ours not reached

- note: unverified: the menu command needs the editor's UI (createCharacterSummary is defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure): record in GUI Maya (gui_record.py)

### 2914_trax_ungroup: UNVERIFIED

Trax Editor > Edit > Ungroup (removeFromCharacterSummary {}): two clips grouped (Edit > Group), then Ungroup.

- unsupported: mel createCharacterSummary
- query out_chars: Maya ('char1'), ours not reached
- query out_clips: Maya ('clip1', 'clip1Source', 'clip2'), ours not reached
- query out_err: Maya True, ours not reached
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n', 'clip2,1,30.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_sel: Maya ('clip1', 'clip2'), ours not reached
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 12.7612, 19.0238, 20), ours not reached
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5.8433, 9.3939, 10), ours not reached

- note: unverified: the menu command needs the editor's UI (createCharacterSummary / removeFromCharacterSummary are defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure): record in GUI Maya (gui_record.py)

### 2915_trax_set_clip_ghost_root: FAIL

Trax Editor > Edit > Set Clip Ghost Root (performSetOffsetObject; performSetHierarchyRoot;): char1 the current character, the box picked.

- unsupported: mel performSetOffsetObject
- query out_clips: Maya ('clip1', 'clip1Source'), ours not reached
- query out_gconn: Maya ('char1.message', 'clip1.postCycle', 'clip1.preCycle', 'clip1.sourceEnd', 'clip1.sourceStart', 'clipToGhostData1.character', 'clipToGhostData1.clipPostCycle[0]', 'clipToGhostData1.clipPreCycle[0]', 'clipToGhostData1.clipSourceEnd[0]', 'clipToGhostData1.clipSourceStart[0]'), ours not reached
- query out_ghost: Maya ('clipToGhostData1'), ours not reached
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_sel: Maya ('box'), ours not reached
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 10, 10, 10), ours not reached
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5, 5, 5), ours not reached

### 2916_trax_activate_keys: PASS

Trax Editor > Modify > Activate > Deactivate Keys (doActivateClipArgList 1 { "clipEditorPanel1ClipEditor","2"}): clip1 picked: its source clip's keys drive the character.


### 2917_trax_match_clips: UNVERIFIED

Trax Editor > Modify > Match Clips (performMatchClip 0): the box set as clip ghost root, clip1 and clip2 picked.

- unsupported: mel performSetOffsetObject
- query out_clips: Maya ('clip1', 'clip1Source', 'clip2'), ours not reached
- query out_err: Maya True, ours not reached
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n', 'clip2,1,30.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_sel: Maya ('clip1', 'clip2'), ours not reached
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 10, 12.7612, 19.0238, 20), ours not reached
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 5, 5.8433, 9.3939, 10), ours not reached
- selection: Maya ['clip1', 'clip2'], ours ['box']

- note: unverified: the menu command needs the editor's UI (doMatchClip needs the Trax Editor's match node; headless mayapy: No match node specified for char1): record in GUI Maya (gui_record.py)

### 2918_trax_time_warp: PASS

Trax Editor > Create > Time Warp (performCreateClipTimeWarp 0 clipEditorPanel1ClipEditor): clip1 picked: a clip1_timeWarp curve (identity, ease in / out).


### 2919_trax_cut: PASS

Trax Editor > Edit > Cut (doCutClipArgList 1 { "clipEditorPanel1ClipEditor" }): clip1 of two picked.


### 2920_trax_copy_paste: FAIL

Trax Editor > Edit > Paste (performPasteClip 0): Edit > Copy of clip1, then Paste with char1 picked (current time 50).

- query out_x: Maya (0, 4.1061, 12, 17.3043, 20, 20, 20, 20, 20), ours (0, 2.053, 6, 8.6522, 10, 10, 10, 10, 10)
- query out_y: Maya (0, 1.2123, 4.6741, 8.3135, 10, 10, 10, 10, 10), ours (0, 0.6061, 2.3371, 4.1567, 5, 5, 5, 5, 5)
- box translateX: Maya 20, ours 10; translateY: Maya 10, ours 5
- box rotate_pivot_wsX: Maya 20, ours 10; rotate_pivot_wsY: Maya 10, ours 5
- box world position: Maya (20, 10, 0), ours (10, 5, 3.775e-07)
- boxShape: 8 of 8 vertices differ (max 11.18 cm)
-   vertex 3: Maya (20.5, 10.5, 0.5), ours (10.5, 5.5, 0.5)
-   vertex 5: Maya (20.5, 10.5, -0.5), ours (10.5, 5.5, -0.5)
-   vertex 1: Maya (20.5, 9.5, 0.5), ours (10.5, 4.5, 0.5)
-   vertex 7: Maya (20.5, 9.5, -0.5), ours (10.5, 4.5, -0.5)
-   vertex 4: Maya (19.5, 10.5, -0.5), ours (9.5, 5.5, -0.5)
-   vertex 2: Maya (19.5, 10.5, 0.5), ours (9.5, 5.5, 0.5)
-   vertex 0: Maya (19.5, 9.5, 0.5), ours (9.5, 4.5, 0.5)
-   vertex 6: Maya (19.5, 9.5, -0.5), ours (9.5, 4.5, -0.5)

### 2921_trax_geometry_cache: PASS

Trax Editor > Create > Geometry Cache (geometryCache, default options) of a bent, keyed cube.


- note: ls -sl: Maya ['boxShape'], ours ['box']

### 2922_trax_merge_cache_clips: PASS

Trax Editor > Edit > Merge Cache Clips (performMergeCacheClip 0 clipEditorPanel1ClipEditor) of two geometry caches (Create > Geometry Cache twice) picked.

## Not scriptable

Untested menu items that only open a window / editor / tool or change UI state (no scriptable scene result): record nothing (974).

- File/Save Preferences: writes the user preferences (savePrefs; no scene result)
- File/Export to Offline File...: opens a window / dialog or acts on the UI (no scene result)
- File/Assign Offline File...: opens a window / dialog or acts on the UI (no scene result)
- File/ATOM/Export Animation...: opens a window / dialog or acts on the UI (no scene result)
- File/ATOM/Import Animation...: opens a window / dialog or acts on the UI (no scene result)
- File/ATOM/Create ATOM Template...: opens a window / dialog or acts on the UI (no scene result)
- File/Reference Editor: opens a window / dialog or acts on the UI (no scene result)
- File/View Image...: opens a window / dialog or acts on the UI (no scene result)
- File/View Sequence...: opens a window / dialog or acts on the UI (no scene result)
- File/Recent Files: opens a window / dialog or acts on the UI (no scene result)
- File/Recent Increments: opens a window / dialog or acts on the UI (no scene result)
- File/Recent Projects: opens a window / dialog or acts on the UI (no scene result)
- File/Exit: opens a window / dialog or acts on the UI (no scene result)
- Edit/Repeat: opens a window / dialog or acts on the UI (no scene result)
- Edit/Recent Commands List: opens a window / dialog or acts on the UI (no scene result)
- Edit/Cut: opens a window / dialog or acts on the UI (no scene result)
- Edit/Copy: opens a window / dialog or acts on the UI (no scene result)
- Edit/Paste: opens a window / dialog or acts on the UI (no scene result)
- Edit/Delete by Type/Sounds/No sounds available: viewport / UI state or a submenu of a window (no scene result)
- Create/NURBS Primitives/Interactive Creation: opens a window / dialog or acts on the UI (no scene result)
- Create/NURBS Primitives/Exit On Completion: opens a window / dialog or acts on the UI (no scene result)
- Create/Polygon Primitives/Interactive Creation: opens a window / dialog or acts on the UI (no scene result)
- Create/Polygon Primitives/Exit On Completion: opens a window / dialog or acts on the UI (no scene result)
- Create/Cameras/Multi Stereo Rig: opens the Custom Multi Rig tool window (cameraSetTool.createIt)
- Create/Measure Tools/Parameter Tool: interactive tool (a context, no scriptable result)
- Create/Measure Tools/Arc Length Tool: interactive tool (a context, no scriptable result)
- Create/Scene Assembly/Assembly Definition...: opens a window / dialog or acts on the UI (no scene result)
- Create/Scene Assembly/Assembly Reference...: opens a window / dialog or acts on the UI (no scene result)
- Select/Shortest Edge Path Tool: interactive tool (a context, no scriptable result)
- Select/Use Constraints...: opens a window / dialog or acts on the UI (no scene result)
- Modify/Transformation Tools/Type Manipulator: viewport / UI state or a submenu of a window (no scene result)
- Modify/Transformation Tools/Universal Manipulator: viewport / UI state or a submenu of a window (no scene result)
- Modify/Transformation Tools/Move Normal Tool: interactive tool (a context, no scriptable result)
- Modify/Transformation Tools/Move/Rotate/Scale Tool: interactive tool (a context, no scriptable result)
- Modify/Transformation Tools/Show Manipulator Tool: interactive tool (a context, no scriptable result)
- Modify/Transformation Tools/Default Object Manipulator/None: viewport / UI state or a submenu of a window (no scene result)
- Modify/Transformation Tools/Default Object Manipulator/Move: viewport / UI state or a submenu of a window (no scene result)
- Modify/Transformation Tools/Default Object Manipulator/Rotate: viewport / UI state or a submenu of a window (no scene result)
- Modify/Transformation Tools/Default Object Manipulator/Scale: viewport / UI state or a submenu of a window (no scene result)
- Modify/Transformation Tools/Default Object Manipulator/Transform: viewport / UI state or a submenu of a window (no scene result)
- Modify/Transformation Tools/Proportional Modification Tool: interactive tool (a context, no scriptable result)
- Modify/Align Tool: interactive tool (a context, no scriptable result)
- Modify/Snap Together Tool: interactive tool (a context, no scriptable result)
- Modify/Prefix Hierarchy Names...: opens a window / dialog or acts on the UI (no scene result)
- Modify/Convert/Paint Effects to Polygons: interactive tool (a context, no scriptable result)
- Modify/Convert/Paint Effects to NURBS: interactive tool (a context, no scriptable result)
- Modify/Convert/Paint Effects to Curves: interactive tool (a context, no scriptable result)
- Modify/Paint Scripts Tool: interactive tool (a context, no scriptable result)
- Modify/Paint Attributes Tool: interactive tool (a context, no scriptable result)
- Modify/Asset/Export Proxy Asset...: opens a window / dialog or acts on the UI (no scene result)
- Modify/Asset/Assign Template...: opens a window / dialog or acts on the UI (no scene result)
- Display/Heads Up Display/Cache: viewport / UI state or a submenu of a window (no scene result)
- Display/Heads Up Display/Current Asset: viewport / UI state or a submenu of a window (no scene result)
- Display/Hide/Light Manipulators: viewport / UI state or a submenu of a window (no scene result)
- Display/Hide/Camera Manipulators: viewport / UI state or a submenu of a window (no scene result)
- Display/Show/Light Manipulators: viewport / UI state or a submenu of a window (no scene result)
- Display/Show/Camera Manipulators: viewport / UI state or a submenu of a window (no scene result)
- Display/Object Display/Fast Interaction: viewport / UI state or a submenu of a window (no scene result)
- Display/Polygons/Metadata/Visualize Metadata: viewport display toggle (toggleMetadata)
- Display/Polygons/Limit to Selected: viewport / UI state or a submenu of a window (no scene result)
- Display/Animation/IK Handle Size...: opens a window / dialog or acts on the UI (no scene result)
- Display/Rendering/Camera/Light Manipulator/Select Camera or Light: viewport / UI state or a submenu of a window (no scene result)
- Display/Rendering/Paint Effects Mesh Display: interactive tool (a context, no scriptable result)
- Display/Rendering/Stroke Display Quality/0%: viewport / UI state or a submenu of a window (no scene result)
- Display/Rendering/Stroke Display Quality/25%: viewport / UI state or a submenu of a window (no scene result)
- Display/Rendering/Stroke Display Quality/50%: viewport / UI state or a submenu of a window (no scene result)
- Display/Rendering/Stroke Display Quality/75%: viewport / UI state or a submenu of a window (no scene result)
- Display/Rendering/Stroke Display Quality/100%: viewport / UI state or a submenu of a window (no scene result)
- Display/Rendering/Stroke Display Quality/Custom...: opens a window / dialog or acts on the UI (no scene result)
- Display/Frame All in All Views: viewport / UI state or a submenu of a window (no scene result)
- Display/Frame Selection in All Views: viewport / UI state or a submenu of a window (no scene result)
- Display/Frame Selection with Children in All Views: viewport / UI state or a submenu of a window (no scene result)
- Windows/Home: opens an editor window
- Windows/Autodesk Assistant: opens an editor window
- Windows/Workspaces: opens an editor window
- Windows/General Editors/Attribute Editor: opens an editor window
- Windows/General Editors/Channel Box / Layer Editor: opens an editor window
- Windows/General Editors/Tool Settings: opens an editor window
- Windows/General Editors/Hypergraph: Hierarchy: opens an editor window
- Windows/General Editors/Hypergraph: Connections: opens an editor window
- Windows/General Editors/Viewport: opens an editor window
- Windows/General Editors/Adobe(R) After Effects(R) Live Link: opens an editor window
- Windows/General Editors/Asset Editor: opens an editor window
- Windows/General Editors/Attribute Spread Sheet: opens an editor window
- Windows/General Editors/Component Editor: opens an editor window
- Windows/General Editors/Connection Editor: opens an editor window
- Windows/General Editors/Channel Control: opens an editor window
- Windows/General Editors/Display Layer Editor: opens an editor window
- Windows/General Editors/File Path Editor: opens an editor window
- Windows/General Editors/Namespace Editor: opens an editor window
- Windows/General Editors/Script Editor: opens an editor window
- Windows/General Editors/Command Shell: opens an editor window
- Windows/General Editors/Profiler: opens an editor window
- Windows/General Editors/Evaluation Toolkit: opens an editor window
- Windows/Modeling Editors/Modeling Toolkit: opens an editor window
- Windows/Modeling Editors/Paint Effects: opens an editor window
- Windows/Modeling Editors/UV Editor: opens an editor window
- Windows/Modeling Editors/XGen Editor: opens an editor window
- Windows/Modeling Editors/Crease Sets: opens an editor window
- Windows/Animation Editors/Graph Editor: opens an editor window
- Windows/Animation Editors/Dope Sheet: opens an editor window
- Windows/Animation Editors/Time Editor: opens an editor window
- Windows/Animation Editors/MotionMaker Editor: opens an editor window
- Windows/Animation Editors/Sequencer: opens an editor window
- Windows/Animation Editors/Trax Editor: opens an editor window
- Windows/Animation Editors/Motion Trail Editor: opens an editor window
- Windows/Animation Editors/Ghosting Editor: opens an editor window
- Windows/Animation Editors/Quick Rig: opens an editor window
- Windows/Animation Editors/HumanIK: opens an editor window
- Windows/Animation Editors/Shape Editor: opens an editor window
- Windows/Animation Editors/Pose Editor: opens an editor window
- Windows/Animation Editors/Expression Editor: opens an editor window
- Windows/Rendering Editors/Render View: opens an editor window
- Windows/Rendering Editors/Render Settings: opens an editor window
- Windows/Rendering Editors/Hypershade: opens an editor window
- Windows/Rendering Editors/Render Setup: opens an editor window
- Windows/Rendering Editors/Light Editor: opens an editor window
- Windows/Rendering Editors/Custom Stereo Rig Editor: opens an editor window
- Windows/Rendering Editors/Rendering Flags: opens an editor window
- Windows/Rendering Editors/Shading Group Attributes: opens an editor window
- Windows/Relationship Editors/Animation Layers: opens an editor window
- Windows/Relationship Editors/Camera Sets: opens an editor window
- Windows/Relationship Editors/Character Sets: opens an editor window
- Windows/Relationship Editors/Deformer Sets: opens an editor window
- Windows/Relationship Editors/Display Layers: opens an editor window
- Windows/Relationship Editors/Dynamic Relationships: opens an editor window
- Windows/Relationship Editors/Light Linking/Light-Centric: opens an editor window
- Windows/Relationship Editors/Light Linking/Object-Centric: opens an editor window
- Windows/Relationship Editors/Partitions: opens an editor window
- Windows/Relationship Editors/Render Pass Sets: opens an editor window
- Windows/Relationship Editors/Sets: opens an editor window
- Windows/Relationship Editors/UV Linking/Texture-Centric: opens an editor window
- Windows/Relationship Editors/UV Linking/UV-Centric: opens an editor window
- Windows/Relationship Editors/UV Linking/Paint Effects/UV: opens an editor window
- Windows/Relationship Editors/UV Linking/Hair/UV: opens an editor window
- Windows/UI Elements/Status Line: opens an editor window
- Windows/UI Elements/Shelf: opens an editor window
- Windows/UI Elements/Time Slider: opens an editor window
- Windows/UI Elements/Cut Slider: opens an editor window
- Windows/UI Elements/Range Slider: opens an editor window
- Windows/UI Elements/Command Line: opens an editor window
- Windows/UI Elements/Help Line: opens an editor window
- Windows/UI Elements/Tool Box: opens an editor window
- Windows/UI Elements/Hide All UI Elements: opens an editor window
- Windows/UI Elements/Show All UI Elements: opens an editor window
- Windows/UI Elements/Restore UI Elements: opens an editor window
- Windows/Settings/Preferences/Preferences: opens an editor window
- Windows/Settings/Preferences/Hotkey Editor: opens an editor window
- Windows/Settings/Preferences/Color Settings: opens an editor window
- Windows/Settings/Preferences/Marking Menu Editor: opens an editor window
- Windows/Settings/Preferences/Shelf Editor: opens an editor window
- Windows/Settings/Preferences/Panel Editor: opens an editor window
- Windows/Settings/Preferences/ML Toolkit: opens an editor window
- Windows/Settings/Preferences/Plug-in Manager: opens an editor window
- Windows/Outliner: opens an editor window
- Windows/Node Editor: opens an editor window
- Windows/LookdevX Graph Editor: opens an editor window
- Windows/Bifrost Graph Editor: opens an editor window
- Windows/Bifrost Browser: opens an editor window
- Windows/Content Browser: opens an editor window
- Windows/Playblast: opens an editor window
- Windows/USD Layer Editor: opens an editor window
- Windows/Output Window: opens an editor window
- Windows/Minimize Application: opens an editor window
- Windows/Raise Main Window: opens an editor window
- Windows/Raise Application Windows: opens an editor window
- Mesh Tools/Hide Modeling Toolkit: opens a window / dialog or acts on the UI (no scene result)
- Mesh Tools/Paint Reduce Weights: interactive tool (a context, no scriptable result)
- Mesh Tools/Paint Transfer Attributes: interactive tool (a context, no scriptable result)
- Mesh Tools/Quad Draw: opens a window / dialog or acts on the UI (no scene result)
- Mesh Tools/Sculpting Tools/Smooth Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Relax Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Grab Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Pinch Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Flatten Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Foamy Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Spray Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Repeat Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Imprint Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Wax Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Scrape Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Fill Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Knife Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Smear Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Bulge Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Amplify Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Freeze Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Smooth Target Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Clone Target Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Mask Target Tool: interactive tool (a context, no scriptable result)
- Mesh Tools/Sculpting Tools/Erase Target Tool: interactive tool (a context, no scriptable result)
- Mesh Display/Vertex Normal Edit Tool: interactive tool (a context, no scriptable result)
- Mesh Display/Paint Vertex Color Tool: interactive tool (a context, no scriptable result)
- Mesh Display/Modify Current Set: opens the colour set modify dialog (colorSetEditCmd modify)
- Mesh Display/Color Set Editor: opens a window / dialog or acts on the UI (no scene result)
- Mesh Display/Assign Existing Set/No bakesets defined: viewport / UI state or a submenu of a window (no scene result)
- Mesh Display/Edit Assigned Set: opens the bake set in the Attribute Editor (polyOpenBakeSetAE)
- Curves/Add Points Tool: interactive tool (a context, no scriptable result)
- Curves/Edit Curve Tool: interactive tool (a context, no scriptable result)
- Surfaces/Birail/Birail 3+ Tool: interactive tool (a context, no scriptable result)
- Surfaces/Trim Tool: interactive tool (a context, no scriptable result)
- Surfaces/Round Tool: interactive tool (a context, no scriptable result)
- Surfaces/Stitch/Stitch Edges Tool: interactive tool (a context, no scriptable result)
- Surfaces/Surface Fillet/Fillet Blend Tool: interactive tool (a context, no scriptable result)
- Surfaces/Sculpt Geometry Tool: interactive tool (a context, no scriptable result)
- Surfaces/Surface Editing/Surface Editing Tool: interactive tool (a context, no scriptable result)
- Surfaces/Booleans/Union Tool: interactive tool (a context, no scriptable result)
- Surfaces/Booleans/Difference Tool: interactive tool (a context, no scriptable result)
- Surfaces/Booleans/Intersection Tool: interactive tool (a context, no scriptable result)
- Deform/Wrinkle: interactive tool (setToolTo wrinkleCtx)
- Deform/Pose Space Deformation/Pose Editor: opens a window / dialog or acts on the UI (no scene result)
- Deform/Jiggle/Jiggle Disk Cache Attributes: opens the disk cache attributes window (globalDiskCacheControl)
- Deform/Blend Shape/Edit Normalization Groups: opens the normalization groups window (editNormalizationGroups)
- Deform/Dynamic Geometry Attributes...: opens a window / dialog or acts on the UI (no scene result)
- Deform/Paint Weights/Blend Shape: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Cluster: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Delta Mush: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Tension: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Proximity Wrap: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Lattice: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/ShrinkWrap: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Wire: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Nonlinear: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Jiggle: interactive tool (a context, no scriptable result)
- Deform/Paint Weights/Texture Deformer: interactive tool (a context, no scriptable result)
- Deform/Edit Membership Tool: interactive tool (a context, no scriptable result)
- Deform/Paint Membership: interactive tool (a context, no scriptable result)
- UV/UV Editor: opens a window / dialog or acts on the UI (no scene result)
- UV/UV Set Editor: opens a window / dialog or acts on the UI (no scene result)
- UV/Best Plane: interactive tool (polyBestPlaneTexturingTool)
- UV/3D Cut and Sew UV Tool: interactive tool (a context, no scriptable result)
- UV/3D Grab UV Tool: interactive tool (a context, no scriptable result)
- Generate/Paint Effects Tool: interactive tool (a context, no scriptable result)
- Generate/Make Paintable: sets the Paint Effects tool's paint canvas (tool state)
- Generate/Get Brush...: opens a window / dialog or acts on the UI (no scene result)
- Generate/Template Brush Settings...: opens a window / dialog or acts on the UI (no scene result)
- Generate/Reset Template Brush: interactive tool (a context, no scriptable result)
- Generate/Paint on Paintable Objects: interactive tool (a context, no scriptable result)
- Generate/Paint on View Plane: interactive tool (a context, no scriptable result)
- Generate/Get Settings from Selected Stroke: copies a stroke's brush into the Paint Effects template brush (tool state)
- Generate/Share One Brush: interactive tool (a context, no scriptable result)
- Generate/Select Brush/Stroke Names Containing...: opens a window / dialog or acts on the UI (no scene result)
- Generate/Auto Paint/Paint Grid: interactive tool (a context, no scriptable result)
- Generate/Auto Paint/Paint Random: interactive tool (a context, no scriptable result)
- Generate/Paint Effects Globals: interactive tool (a context, no scriptable result)
- Generate/Mesh Quality Attributes: opens the Paint Effects mesh quality window (paintEffectsMeshQuality)
- Generate/Preset Blending: Visor preset blending window / option (brushPresetBlendWin, checkPresetBlend)
- Generate/Save Brush Preset...: opens a window / dialog or acts on the UI (no scene result)
- Skeleton/Enable IK/FK Control: global IK/FK manipulator toggle (UI option, no runtime command)
- Skin/Skin Tools...: opens a window / dialog or acts on the UI (no scene result)
- Skin/Paint Skin Weights: interactive tool (a context, no scriptable result)
- Skin/Export Weight Maps...: opens a window / dialog or acts on the UI (no scene result)
- Skin/Import Weights Maps...: opens a window / dialog or acts on the UI (no scene result)
- Skin/Interactive Bind Skin Tool: interactive tool (a context, no scriptable result)
- Skin/Bake Deformation to Skin Weights...: opens a window / dialog or acts on the UI (no scene result)
- Control/Attribute Editor: opens a window / dialog or acts on the UI (no scene result)
- Control/Set Current Character Set: submenu of the character sets (the current character, UI state for the key hotkeys)
- Key/Attribute Editor: opens a window / dialog or acts on the UI (no scene result)
- Key/Set Current Character Set: submenu of the character sets (the current character, UI state for the key hotkeys)
- Playback/Playblast: opens a window / dialog or acts on the UI (no scene result)
- Playback/Cached Playback/Cached Playback: viewport / UI state or a submenu of a window (no scene result)
- Playback/Cached Playback/Evaluation Cache: viewport / UI state or a submenu of a window (no scene result)
- Playback/Cached Playback/Viewport Software Cache: viewport / UI state or a submenu of a window (no scene result)
- Playback/Cached Playback/Viewport Hardware Cache: viewport / UI state or a submenu of a window (no scene result)
- Playback/Cached Playback/Flush cache: viewport / UI state or a submenu of a window (no scene result)
- Playback/Cached Playback/Cached Playback preferences: viewport / UI state or a submenu of a window (no scene result)
- Playback/Cached Playback/Color preferences: viewport / UI state or a submenu of a window (no scene result)
- Playback/Set Range to/Preferences: viewport / UI state or a submenu of a window (no scene result)
- Playback/Render Current Frame: opens a window / dialog or acts on the UI (no scene result)
- Playback/Render Settings: opens a window / dialog or acts on the UI (no scene result)
- Audio/Import Audio...: opens a window / dialog or acts on the UI (no scene result)
- Audio/Import Audio Clip to Time Editor...: opens a window / dialog or acts on the UI (no scene result)
- Audio/No sounds available: viewport / UI state or a submenu of a window (no scene result)
- Audio/Mute: Time Slider sound mute (UI state)
- Audio/Adjust Volume: opens a volume slider dialog
- Audio/Delete Sounds/No sounds available: viewport / UI state or a submenu of a window (no scene result)
- Audio/Waveform Display/Top: viewport / UI state or a submenu of a window (no scene result)
- Audio/Waveform Display/Bottom: viewport / UI state or a submenu of a window (no scene result)
- Audio/Waveform Display/Centered: viewport / UI state or a submenu of a window (no scene result)
- Visualize/Motion Trail Editor: opens a window / dialog or acts on the UI (no scene result)
- Visualize/Create Turntable...: opens a window / dialog or acts on the UI (no scene result)
- Visualize/Blue Pencil: opens a window / dialog or acts on the UI (no scene result)
- Visualize/Ghosting Editor: opens a window / dialog or acts on the UI (no scene result)
- Visualize/Time Slider Bookmarks/Edit: opens a window / dialog or acts on the UI (no scene result)
- Visualize/Time Slider Bookmarks/Unframe: opens a window / dialog or acts on the UI (no scene result)
- Visualize/Time Slider Bookmarks/Show Bookmarks: opens a window / dialog or acts on the UI (no scene result)
- Visualize/Time Slider Bookmarks/Bookmark Manager: opens a window / dialog or acts on the UI (no scene result)
- nParticles/Get nParticle Example...: opens a window / dialog or acts on the UI (no scene result)
- nParticles/nParticle Tool: interactive tool (a context, no scriptable result)
- nParticles/Paint Soft Body Weights Tool: interactive tool (a context, no scriptable result)
- nParticles/Create Options/Point: viewport / UI state or a submenu of a window (no scene result)
- nParticles/Create Options/Balls: viewport / UI state or a submenu of a window (no scene result)
- nParticles/Create Options/Cloud: viewport / UI state or a submenu of a window (no scene result)
- nParticles/Create Options/Thick Cloud: viewport / UI state or a submenu of a window (no scene result)
- nParticles/Create Options/Water: viewport / UI state or a submenu of a window (no scene result)
- nParticles/Particle Collision Event Editor: opens a window / dialog or acts on the UI (no scene result)
- nParticles/Sprite Wizard...: opens a window / dialog or acts on the UI (no scene result)
- nParticles/Particle Tool: interactive tool (a context, no scriptable result)
- Fluids/Add/Edit Contents/Paint Fluids Tool: interactive tool (a context, no scriptable result)
- Fluids/Add/Edit Contents/Initial States...: opens a window / dialog or acts on the UI (no scene result)
- Fluids/Get Example.../Fluid: viewport / UI state or a submenu of a window (no scene result)
- Fluids/Get Example.../Ocean/Pond: viewport / UI state or a submenu of a window (no scene result)
- nCloth/Get nCloth Example...: opens a window / dialog or acts on the UI (no scene result)
- nCloth/Paint Texture Properties/Bounce: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Collide Strength: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Field Magnitude: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Friction: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Stickiness: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Thickness: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Tangential Drag: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Bend: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Bend Angle Dropoff: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Compression: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Damp: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Deformability: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Drag: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Input Attract: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Lift: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Mass: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Rest Length Scale: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Restitution Angle: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Rigidity: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Stretch: interactive tool (a context, no scriptable result)
- nCloth/Paint Texture Properties/Wrinkle: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Bounce: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Collide Strength: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Field Magnitude: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Friction: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Stickiness: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Thickness: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Tangential Drag: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Bend: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Bend Angle Dropoff: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Compression: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Damp: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Deformability: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Drag: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Input Attract: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Lift: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Mass: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Rest Length Scale: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Restitution Angle: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Rigidity: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Stretch: interactive tool (a context, no scriptable result)
- nCloth/Paint Vertex Properties/Wrinkle: interactive tool (a context, no scriptable result)
- nHair/Get Hair Example...: opens a window / dialog or acts on the UI (no scene result)
- nHair/Paint Hair Follicles: interactive tool (a context, no scriptable result)
- nHair/Paint Hair Textures/Baldness: interactive tool (a context, no scriptable result)
- nHair/Paint Hair Textures/Hair Color: interactive tool (a context, no scriptable result)
- nHair/Paint Hair Textures/Specular Color: interactive tool (a context, no scriptable result)
- nHair/Assign Paint Effects Brush to Hair: interactive tool (a context, no scriptable result)
- nHair/Add Paint Effects Output to Hair: interactive tool (a context, no scriptable result)
- nHair/Scale Hair Tool: interactive tool (a context, no scriptable result)
- nConstraint/nConstraint Membership Tool: interactive tool (a context, no scriptable result)
- nConstraint/Paint Properties by Vertex Map/Strength: interactive tool (a context, no scriptable result)
- nConstraint/Paint Properties by Vertex Map/Glue Strength: interactive tool (a context, no scriptable result)
- nConstraint/Paint Properties by Vertex Map/Weight: interactive tool (a context, no scriptable result)
- nConstraint/Paint Properties by Texture Map/Strength: interactive tool (a context, no scriptable result)
- nConstraint/Paint Properties by Texture Map/Glue Strength: interactive tool (a context, no scriptable result)
- nConstraint/Paint Properties by Texture Map/Weight: interactive tool (a context, no scriptable result)
- nCache/Attach Cache...: opens a window / dialog or acts on the UI (no scene result)
- nCache/Paint Cache Weights Tool: interactive tool (a context, no scriptable result)
- nCache/Edit Oversampling or Cache Settings...: opens a window / dialog or acts on the UI (no scene result)
- Fields/Solvers/Initial State/Save State As Example...: opens a window / dialog or acts on the UI (no scene result)
- Fields/Solvers/Interactive Playback: opens a window / dialog or acts on the UI (no scene result)
- Fields/Solvers/Rigid Body Solver Attributes: opens a window / dialog or acts on the UI (no scene result)
- Fields/Solvers/Current Rigid Body Solver/No rigid solvers found: viewport / UI state or a submenu of a window (no scene result)
- Effects/Get Effects Asset...: opens a window / dialog or acts on the UI (no scene result)
- Lighting/Shading/Material Attributes: opens a window / dialog or acts on the UI (no scene result)
- Lighting/Shading/Assign Favorite Material: submenu of the user's Hypershade favourites (preference list)
- Lighting/Shading/Transfer Maps...: opens a window / dialog or acts on the UI (no scene result)
- Lighting/Shading/Light Linking Editor/Light-Centric: opens a window / dialog or acts on the UI (no scene result)
- Lighting/Shading/Light Linking Editor/Object-Centric: opens a window / dialog or acts on the UI (no scene result)
- Texturing/3D Paint Tool: interactive tool (a context, no scriptable result)
- Texturing/Create PSD Network...: opens a window / dialog or acts on the UI (no scene result)
- Texturing/Edit PSD Network...: opens a window / dialog or acts on the UI (no scene result)
- Texturing/NURBS Texture Placement Tool: interactive tool (a context, no scriptable result)
- Render/Render Using: opens a window / dialog or acts on the UI (no scene result)
- Render/Test Resolution: opens a window / dialog or acts on the UI (no scene result)
- Render/Run Render Diagnostics: viewport / UI state or a submenu of a window (no scene result)
- Render/Export Pre-Compositing: opens the pre-compositing export dialog (performPrecompExport)
- Render/Render Current Frame: opens a window / dialog or acts on the UI (no scene result)
- Render/Redo Previous Render: opens a window / dialog or acts on the UI (no scene result)
- Render/IPR Render Current Frame: opens a window / dialog or acts on the UI (no scene result)
- Render/Redo Previous IPR Render: opens a window / dialog or acts on the UI (no scene result)
- Render/Render Sequence: opens a window / dialog or acts on the UI (no scene result)
- Render/Batch Render: opens a window / dialog or acts on the UI (no scene result)
- Render/Cancel Batch Render: viewport / UI state or a submenu of a window (no scene result)
- Render/Show Batch Render: opens a window / dialog or acts on the UI (no scene result)
- Render/Create Backburner Job...: opens a window / dialog or acts on the UI (no scene result)
- Toon/Paint Line Attributes/Line Width: interactive tool (a context, no scriptable result)
- Toon/Paint Line Attributes/Line Offset: interactive tool (a context, no scriptable result)
- Toon/Paint Line Attributes/Line Opacity: interactive tool (a context, no scriptable result)
- Toon/Paint Line Attributes/Profile Color: interactive tool (a context, no scriptable result)
- Toon/Paint Line Attributes/Crease Color: interactive tool (a context, no scriptable result)
- Toon/Paint Line Attributes/Border Color: interactive tool (a context, no scriptable result)
- Toon/Assign Paint Effects Brush to Toon Lines: interactive tool (a context, no scriptable result)
- Toon/Get Toon Example...: opens a window / dialog or acts on the UI (no scene result)
- Stereo/Editors/Custom Stereo Rig...: opens a window / dialog or acts on the UI (no scene result)
- Stereo/Editors/Custom Multi Rig...: opens a window / dialog or acts on the UI (no scene result)
- Stereo/Create/Multi Stereo Rig: opens the Custom Multi Rig tool window (cameraSetTool.createIt)
- Cache/Alembic Cache/Reference Alembic...: opens a window / dialog or acts on the UI (no scene result)
- Cache/Alembic Cache/Replace Alembic...: opens a window / dialog or acts on the UI (no scene result)
- Cache/Alembic Cache/About Alembic...: opens a window / dialog or acts on the UI (no scene result)
- Cache/Geometry Cache/Import Cache...: opens a window / dialog or acts on the UI (no scene result)
- Cache/Geometry Cache/Paint Cache Weights Tool: interactive tool (a context, no scriptable result)
- Cache/GPU Cache/Import...: opens a window / dialog or acts on the UI (no scene result)
- Cache/GPU Cache/Export All...: opens a window / dialog or acts on the UI (no scene result)
- Cache/GPU Cache/Export Selection...: opens a window / dialog or acts on the UI (no scene result)
- Cache/GPU Cache/Refresh All...: opens a window / dialog or acts on the UI (no scene result)
- Help/Search: opens help / web pages
- Help/Maya Help: opens help / web pages
- Help/Quick Tour: opens help / web pages
- Help/Interactive Tutorials/Basic Skills: opens help / web pages
- Help/Interactive Tutorials/Intro to Modeling: opens help / web pages
- Help/Interactive Tutorials/Intro to Animation: opens help / web pages
- Help/Interactive Tutorials/Intro to Lighting and Shading: opens help / web pages
- Help/Interactive Tutorials/View All Interactive Tutorials...: opens help / web pages
- Help/YouTube Learning Channel: opens help / web pages
- Help/Scripting Reference/MEL Command Reference: opens help / web pages
- Help/Scripting Reference/Python Command Reference: opens help / web pages
- Help/Scripting Reference/Node and Attribute Reference: opens help / web pages
- Help/Services and Support/Autodesk Account: opens help / web pages
- Help/Services and Support/Release Notes Updates: opens help / web pages
- Help/Services and Support/Support Center: opens help / web pages
- Help/Feedback/Report a Problem...: opens help / web pages
- Help/Feedback/Maya Ideas Community...: opens help / web pages
- Help/Feedback/Join Product Research...: opens help / web pages
- Help/Feedback/Desktop Analytics Program...: opens help / web pages
- Help/Blender Extensions: opens help / web pages
- Help/About Maya: opens help / web pages
- Graph Editor/Edit/Undo: editor display / view state (no scene result)
- Graph Editor/Edit/Redo: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Scale Keys Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Lattice Deform Keys Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Region Keys Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Retime Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Grab Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Smooth Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Smear Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Key Reducer Tool: editor display / view state (no scene result)
- Graph Editor/Edit/Preferences: editor display / view state (no scene result)
- Graph Editor/View/Undo View Change: editor display / view state (no scene result)
- Graph Editor/View/Redo View Change: editor display / view state (no scene result)
- Graph Editor/View/Clip Time: editor display / view state (no scene result)
- Graph Editor/View/Frame/Frame All: editor display / view state (no scene result)
- Graph Editor/View/Frame/Frame Selection: editor display / view state (no scene result)
- Graph Editor/View/Frame/Frame Playback Range: editor display / view state (no scene result)
- Graph Editor/View/Center Current Time: editor display / view state (no scene result)
- Graph Editor/View/Auto Frame: editor display / view state (no scene result)
- Graph Editor/View/Auto Frame Time: editor display / view state (no scene result)
- Graph Editor/View/Show Results: editor display / view state (no scene result)
- Graph Editor/View/Show Buffer Curves: editor display / view state (no scene result)
- Graph Editor/View/Show Play Range Shades: editor display / view state (no scene result)
- Graph Editor/View/Lock Play Range Shades: editor display / view state (no scene result)
- Graph Editor/View/Highlight Affected Curves: editor display / view state (no scene result)
- Graph Editor/View/Show Pins: editor display / view state (no scene result)
- Graph Editor/View/Keys/Always: editor display / view state (no scene result)
- Graph Editor/View/Keys/Never: editor display / view state (no scene result)
- Graph Editor/View/Keys/Active Only: editor display / view state (no scene result)
- Graph Editor/View/Tangents/Always: editor display / view state (no scene result)
- Graph Editor/View/Tangents/Never: editor display / view state (no scene result)
- Graph Editor/View/Tangents/On Active Keys: editor display / view state (no scene result)
- Graph Editor/View/Infinity: editor display / view state (no scene result)
- Graph Editor/View/Curve Name/Always: editor display / view state (no scene result)
- Graph Editor/View/Curve Name/Never: editor display / view state (no scene result)
- Graph Editor/View/Curve Name/Active Only: editor display / view state (no scene result)
- Graph Editor/View/Key View/Detailed: editor display / view state (no scene result)
- Graph Editor/View/Key View/Simple: editor display / view state (no scene result)
- Graph Editor/View/Time Ruler Placement/Top: editor display / view state (no scene result)
- Graph Editor/View/Time Ruler Placement/Bottom: editor display / view state (no scene result)
- Graph Editor/View/Theme/Dark: editor display / view state (no scene result)
- Graph Editor/View/Theme/Light: editor display / view state (no scene result)
- Graph Editor/View/Theme/TRS Distinct: editor display / view state (no scene result)
- Graph Editor/View/Theme/Colorblind Compatible: editor display / view state (no scene result)
- Graph Editor/View/Theme/Classic: editor display / view state (no scene result)
- Graph Editor/View/Theme/Color Preferences: editor display / view state (no scene result)
- Graph Editor/View/Theme/Export Current Theme: editor display / view state (no scene result)
- Graph Editor/View/Absolute View: editor display / view state (no scene result)
- Graph Editor/View/Stacked View: editor display / view state (no scene result)
- Graph Editor/View/Normalized View: editor display / view state (no scene result)
- Graph Editor/View/Renormalize: editor display / view state (no scene result)
- Graph Editor/View/Simple Toolbar: editor display / view state (no scene result)
- Graph Editor/View/Channel Sets: editor display / view state (no scene result)
- Graph Editor/Select/Only Curve: a selection mask (selectType -animCurve true -animKeyframe false ...): UI state, headless mayapy's selectType -q -animCurve answers nothing
- Graph Editor/Select/Pre-Select Highlight: editor display / view state (no scene result)
- Graph Editor/Select/Prefer Selected Curves: editor display / view state (no scene result)
- Graph Editor/Select/Snap time to selection: editor display / view state (no scene result)
- Graph Editor/Curves/Isolate Curve: viewport / UI state or a submenu of a window (no scene result)
- Graph Editor/Curves/Pin Channel: viewport / UI state or a submenu of a window (no scene result)
- Graph Editor/Curves/Unpin Channel: viewport / UI state or a submenu of a window (no scene result)
- Graph Editor/Curves/Reorder Rotation...: opens a window / dialog or acts on the UI (no scene result)
- Graph Editor/Curves/Spreadsheet...: opens a window / dialog or acts on the UI (no scene result)
- Graph Editor/Keys/Add Key Tool: interactive tool (a context, no scriptable result)
- Graph Editor/List/Auto Load Selected Objects: editor display / view state (no scene result)
- Graph Editor/List/Load Selected Objects: editor display / view state (no scene result)
- Graph Editor/List/Add Selected Objects: editor display / view state (no scene result)
- Graph Editor/List/Bookmarks/Bookmark Current Objects: editor display / view state (no scene result)
- Graph Editor/List/Bookmarks/Bookmark Selected Curves: editor display / view state (no scene result)
- Graph Editor/List/Bookmarks/Remove All Bookmarks: editor display / view state (no scene result)
- Graph Editor/List/Show Upstream Curves: editor display / view state (no scene result)
- Graph Editor/List/Show Animated Shapes/All: editor display / view state (no scene result)
- Graph Editor/List/Show Animated Shapes/One: editor display / view state (no scene result)
- Graph Editor/List/Show Animated Shapes/None: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Clear Below: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Asset: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Geometry: editor display / view state (no scene result)
- Graph Editor/Show/Objects/NURBS Objects: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Polygon Objects: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Subdiv Objects: editor display / view state (no scene result)
- Graph Editor/Show/Objects/GPU Cache: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Cameras: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Joints: editor display / view state (no scene result)
- Graph Editor/Show/Objects/IkHandles: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Characters: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Clips: editor display / view state (no scene result)
- Graph Editor/Show/Objects/Sets: editor display / view state (no scene result)
- Graph Editor/Show/Objects/MASH: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Clear Below: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Hidden: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Driven by Anim Curve: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Driven by Expression: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Driven by Driven Key: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Keyable: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Scale: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Rotate: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Translate: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Scale Rotate Translate: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/User Defined: editor display / view state (no scene result)
- Graph Editor/Show/Attributes/Published: editor display / view state (no scene result)
- Graph Editor/Show/Invert Shown: editor display / view state (no scene result)
- Graph Editor/Show/Show All: editor display / view state (no scene result)
- Graph Editor/Show/Show Selected Type(s): editor display / view state (no scene result)
- Graph Editor/Show/Select Attributes...: editor display / view state (no scene result)
- Graph Editor/Show/Create Entry...: editor display / view state (no scene result)
- Graph Editor/Show/Delete Entry...: editor display / view state (no scene result)
- Graph Editor/Show/Show Auxiliary Nodes: editor display / view state (no scene result)
- Graph Editor/Show/Auxiliary Nodes...: editor display / view state (no scene result)
- Graph Editor/Help/Search: editor display / view state (no scene result)
- Graph Editor/Help/Find Menu: editor display / view state (no scene result)
- Graph Editor/Help/Maya Help: editor display / view state (no scene result)
- Graph Editor/Help/What's New/List of What's New: editor display / view state (no scene result)
- Graph Editor/Help/What's New/Highlight What's New: editor display / view state (no scene result)
- Graph Editor/Help/Help on Graph Editor: editor display / view state (no scene result)
- Graph Editor/Help/MEL Command Reference: editor display / view state (no scene result)
- Graph Editor/Help/Python Command Reference: editor display / view state (no scene result)
- Graph Editor/Help/Node and Attribute Reference: editor display / view state (no scene result)
- Graph Editor/Help/Maya Home Page: editor display / view state (no scene result)
- Dope Sheet/Edit/Undo: editor display / view state (no scene result)
- Dope Sheet/Edit/Redo: editor display / view state (no scene result)
- Dope Sheet/Edit/Transformation Tools/Select Tool: editor display / view state (no scene result)
- Dope Sheet/Edit/Transformation Tools/Select Keys: editor display / view state (no scene result)
- Dope Sheet/Edit/Transformation Tools/Move Nearest Picked Key: editor display / view state (no scene result)
- Dope Sheet/Edit/Transformation Tools/Scale Keys Tool: editor display / view state (no scene result)
- Dope Sheet/View/Frame All: editor display / view state (no scene result)
- Dope Sheet/View/Frame Selection: editor display / view state (no scene result)
- Dope Sheet/View/Frame Playback Range: editor display / view state (no scene result)
- Dope Sheet/View/Center Current Time: editor display / view state (no scene result)
- Dope Sheet/View/Show Key Values: editor display / view state (no scene result)
- Dope Sheet/View/Auto Frame: editor display / view state (no scene result)
- Dope Sheet/View/Scene Summary: editor display / view state (no scene result)
- Dope Sheet/View/Dope Sheet Summary: editor display / view state (no scene result)
- Dope Sheet/View/Channel Sets: editor display / view state (no scene result)
- Dope Sheet/Channels/Spreadsheet...: opens a window / dialog or acts on the UI (no scene result)
- Dope Sheet/List/Hierarchy Below: editor display / view state (no scene result)
- Dope Sheet/List/Auto Load Selected Objects: editor display / view state (no scene result)
- Dope Sheet/List/Load Selected Objects: editor display / view state (no scene result)
- Dope Sheet/List/Add Selected Objects: editor display / view state (no scene result)
- Dope Sheet/List/Show Animated Shapes/All: editor display / view state (no scene result)
- Dope Sheet/List/Show Animated Shapes/One: editor display / view state (no scene result)
- Dope Sheet/List/Show Animated Shapes/None: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Clear Below: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Asset: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Geometry: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/NURBS Objects: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Polygon Objects: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Subdiv Objects: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/GPU Cache: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Cameras: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Joints: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/IkHandles: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Characters: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Clips: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/Sets: editor display / view state (no scene result)
- Dope Sheet/Show/Objects/MASH: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Clear Below: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Hidden: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Driven by Anim Curve: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Driven by Expression: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Driven by Driven Key: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Keyable: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Scale: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Rotate: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Translate: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Scale Rotate Translate: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/User Defined: editor display / view state (no scene result)
- Dope Sheet/Show/Attributes/Published: editor display / view state (no scene result)
- Dope Sheet/Show/Invert Shown: editor display / view state (no scene result)
- Dope Sheet/Show/Show All: editor display / view state (no scene result)
- Dope Sheet/Show/Show Selected Type(s): editor display / view state (no scene result)
- Dope Sheet/Show/Select Attributes...: editor display / view state (no scene result)
- Dope Sheet/Show/Create Entry...: editor display / view state (no scene result)
- Dope Sheet/Show/Delete Entry...: editor display / view state (no scene result)
- Dope Sheet/Show/Show Auxiliary Nodes: editor display / view state (no scene result)
- Dope Sheet/Show/Auxiliary Nodes...: editor display / view state (no scene result)
- Dope Sheet/Help/Search: editor display / view state (no scene result)
- Dope Sheet/Help/Find Menu: editor display / view state (no scene result)
- Dope Sheet/Help/Maya Help: editor display / view state (no scene result)
- Dope Sheet/Help/What's New/List of What's New: editor display / view state (no scene result)
- Dope Sheet/Help/What's New/Highlight What's New: editor display / view state (no scene result)
- Dope Sheet/Help/Help on Dope Sheet: editor display / view state (no scene result)
- Dope Sheet/Help/MEL Command Reference: editor display / view state (no scene result)
- Dope Sheet/Help/Python Command Reference: editor display / view state (no scene result)
- Dope Sheet/Help/Node and Attribute Reference: editor display / view state (no scene result)
- Dope Sheet/Help/Maya Home Page: editor display / view state (no scene result)
- UV Editor/Edit/Reset UV Editor UI: viewport / UI state or a submenu of a window (no scene result)
- UV Editor/Create/Best Plane: interactive tool (polyBestPlaneTexturingTool)
- UV Editor/Select/Shortest Edge Path Tool: interactive tool (a context, no scriptable result)
- UV Editor/Modify/Symmetrize: interactive tool (the UV Symmetrize brush)
- UV Editor/Modify/Warp Image: opens the Warp Image options window (performPolyWarpImage 1 for the item too)
- UV Editor/Tools/Hide UV Toolkit: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Select: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Move: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Rotate: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Scale: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Lattice: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Move UV Shell: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Smooth: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Smudge: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Tweak: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Optimize: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Unfold: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Cut: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Grab: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Pin: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Pinch: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Sew: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Smear: interactive tool (a context, no scriptable result)
- UV Editor/Tools/Symmetrize: interactive tool (a context, no scriptable result)
- UV Editor/View/Wireframe: editor display / view state (no scene result)
- UV Editor/View/Shaded: editor display / view state (no scene result)
- UV Editor/View/UV Distortion: editor display / view state (no scene result)
- UV Editor/View/Toggle Shell Borders: editor display / view state (no scene result)
- UV Editor/View/Texture Borders: editor display / view state (no scene result)
- UV Editor/View/Grid: editor display / view state (no scene result)
- UV Editor/View/Toolbar: editor display / view state (no scene result)
- UV Editor/View/Custom Shelf: editor display / view state (no scene result)
- UV Editor/View/Heads-Up Display/Isolate Select: editor display / view state (no scene result)
- UV Editor/View/Heads-Up Display/UV Position: editor display / view state (no scene result)
- UV Editor/View/Heads-Up Display/UV Statistics: editor display / view state (no scene result)
- UV Editor/View/Isolate Select/View Selected: editor display / view state (no scene result)
- UV Editor/View/Isolate Select/Load Set: editor display / view state (no scene result)
- UV Editor/View/Isolate Select/Add Selected: editor display / view state (no scene result)
- UV Editor/View/Isolate Select/Remove Selected: editor display / view state (no scene result)
- UV Editor/View/Isolate Select/Remove All: editor display / view state (no scene result)
- UV Editor/View/Frame All: editor display / view state (no scene result)
- UV Editor/View/Frame Selection: editor display / view state (no scene result)
- UV Editor/View/Undo View Change: editor display / view state (no scene result)
- UV Editor/View/Redo View Change: editor display / view state (no scene result)
- UV Editor/Image/Display: editor display / view state (no scene result)
- UV Editor/Image/Dim: editor display / view state (no scene result)
- UV Editor/Image/Unfiltered: editor display / view state (no scene result)
- UV Editor/Image/RGB: editor display / view state (no scene result)
- UV Editor/Image/RGBA: editor display / view state (no scene result)
- UV Editor/Image/Alpha: editor display / view state (no scene result)
- UV Editor/Image/Image Range: editor display / view state (no scene result)
- UV Editor/Image/Image Ratio: editor display / view state (no scene result)
- UV Editor/Image/Pixel Snap: editor display / view state (no scene result)
- UV Editor/Image/UV Editor Baking: editor display / view state (no scene result)
- UV Editor/Image/Measure Pixel Distance: editor display / view state (no scene result)
- UV Editor/Image/Create PSD Network...: editor display / view state (no scene result)
- UV Editor/Image/UV Snapshot...: editor display / view state (no scene result)
- UV Editor/Textures/Checker Map: editor display / view state (no scene result)
- UV Editor/Textures/No texture found: editor display / view state (no scene result)
- UV Editor/UV Sets/UV Set Editor: opens a window / dialog or acts on the UI (no scene result)
- UV Editor/UV Sets/Auto-Load Textures: viewport / UI state or a submenu of a window (no scene result)
- UV Editor/Help/Search: editor display / view state (no scene result)
- UV Editor/Help/Find Menu: editor display / view state (no scene result)
- UV Editor/Help/Maya Help: editor display / view state (no scene result)
- UV Editor/Help/What's New/List of What's New: editor display / view state (no scene result)
- UV Editor/Help/What's New/Highlight What's New: editor display / view state (no scene result)
- UV Editor/Help/Help on UV Editor: editor display / view state (no scene result)
- UV Editor/Help/MEL Command Reference: editor display / view state (no scene result)
- UV Editor/Help/Python Command Reference: editor display / view state (no scene result)
- UV Editor/Help/Node and Attribute Reference: editor display / view state (no scene result)
- UV Editor/Help/Maya Home Page: editor display / view state (no scene result)
- UV Toolkit/Options/Reset All UV Toolkit Panel Settings: UV Toolkit panel layout
- UV Toolkit/Options/Reset Layout: UV Toolkit panel layout
- UV Toolkit/Help/Help on UV Toolkit: UV Toolkit panel layout
- Hypershade/File/Import...: opens a window / dialog or acts on the UI (no scene result)
- Hypershade/Edit/Revert Selected Swatches: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Edit/Create PSD Network...: opens a window / dialog or acts on the UI (no scene result)
- Hypershade/Edit/Edit PSD Network...: opens a window / dialog or acts on the UI (no scene result)
- Hypershade/Edit/Edit Texture: opens the image in an external editor
- Hypershade/Edit/Test Texture: renders a texture test into the Render View (performCompositeTest)
- Hypershade/Edit/Render Texture Range: renders texture frames to image files (performComposite)
- Hypershade/View/Frame All: editor display / view state (no scene result)
- Hypershade/View/Frame Selected: editor display / view state (no scene result)
- Hypershade/View/As Icons: editor display / view state (no scene result)
- Hypershade/View/As List: editor display / view state (no scene result)
- Hypershade/View/As Small Swatches: editor display / view state (no scene result)
- Hypershade/View/As Medium Swatches: editor display / view state (no scene result)
- Hypershade/View/As Large Swatches: editor display / view state (no scene result)
- Hypershade/View/As Extra Large Swatches: editor display / view state (no scene result)
- Hypershade/View/By Name: editor display / view state (no scene result)
- Hypershade/View/By Type: editor display / view state (no scene result)
- Hypershade/View/By Time: editor display / view state (no scene result)
- Hypershade/View/Reverse Order: editor display / view state (no scene result)
- Hypershade/Create/2D Textures/2D Normal: Hypershade create mode for 2D textures (Normal / As Projection / As Stencil): UI option
- Hypershade/Create/Create Render Node...: opens a window / dialog or acts on the UI (no scene result)
- Hypershade/Create/Create Options/Include Shading Group with Materials: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Create/Create Options/Include Placement with Textures: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Tabs/Create New Tab...: editor display / view state (no scene result)
- Hypershade/Tabs/Move Tab Left: editor display / view state (no scene result)
- Hypershade/Tabs/Move Tab Right: editor display / view state (no scene result)
- Hypershade/Tabs/Rename Tab...: editor display / view state (no scene result)
- Hypershade/Tabs/Remove Tab: editor display / view state (no scene result)
- Hypershade/Tabs/Current Tab/No options available: editor display / view state (no scene result)
- Hypershade/Graph/Graph Materials on Selected Objects: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Clear Graph: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Input and Output Connections: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Input Connections: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Output Connections: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Add Selected to Graph: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Remove Selected from Graph: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Rearrange Graph: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Graph/Crosshair Cursor While Connecting: viewport / UI state or a submenu of a window (no scene result)
- Hypershade/Window/Browser...: editor display / view state (no scene result)
- Hypershade/Window/Property Editor...: editor display / view state (no scene result)
- Hypershade/Window/Material Viewer...: editor display / view state (no scene result)
- Hypershade/Window/Create...: editor display / view state (no scene result)
- Hypershade/Window/Bins...: editor display / view state (no scene result)
- Hypershade/Window/Viewport...: editor display / view state (no scene result)
- Hypershade/Window/Render View...: editor display / view state (no scene result)
- Hypershade/Window/Outliner...: editor display / view state (no scene result)
- Hypershade/Window/UV Editor...: editor display / view state (no scene result)
- Hypershade/Window/Graph Editor...: editor display / view state (no scene result)
- Hypershade/Window/Attribute Spread Sheet...: editor display / view state (no scene result)
- Hypershade/Window/Connection Editor...: editor display / view state (no scene result)
- Hypershade/Window/Connect Selected...: editor display / view state (no scene result)
- Hypershade/Options/Bins Sort Hypershade Nodes Only: editor display / view state (no scene result)
- Hypershade/Options/Keep Swatches at Current Resolution: editor display / view state (no scene result)
- Hypershade/Options/Swatch prefer batch images: editor display / view state (no scene result)
- Hypershade/Options/Swatch Camera: editor display / view state (no scene result)
- Hypershade/Options/Show Relationship Connections: editor display / view state (no scene result)
- Hypershade/Options/Merge Connections: editor display / view state (no scene result)
- Hypershade/Help/Search: editor display / view state (no scene result)
- Hypershade/Help/Find Menu: editor display / view state (no scene result)
- Hypershade/Help/Maya Help: editor display / view state (no scene result)
- Hypershade/Help/What's New/List of What's New: editor display / view state (no scene result)
- Hypershade/Help/What's New/Highlight What's New: editor display / view state (no scene result)
- Hypershade/Help/Help on Hypershade: editor display / view state (no scene result)
- Hypershade/Help/Help on Shader Library: editor display / view state (no scene result)
- Hypershade/Help/MEL Command Reference: editor display / view state (no scene result)
- Hypershade/Help/Python Command Reference: editor display / view state (no scene result)
- Hypershade/Help/Node and Attribute Reference: editor display / view state (no scene result)
- Hypershade/Help/Maya Home Page: editor display / view state (no scene result)
- Script Editor/File/Open Script...: Script Editor UI
- Script Editor/File/Source Script...: Script Editor UI
- Script Editor/File/Save Script...: Script Editor UI
- Script Editor/File/Save All Script Tabs: Script Editor UI
- Script Editor/File/Save Script to Shelf...: Script Editor UI
- Script Editor/Edit/Undo: Script Editor UI
- Script Editor/Edit/Redo: Script Editor UI
- Script Editor/Edit/Cut: Script Editor UI
- Script Editor/Edit/Copy: Script Editor UI
- Script Editor/Edit/Paste: Script Editor UI
- Script Editor/Edit/Select All: Script Editor UI
- Script Editor/Edit/Goto line...: Script Editor UI
- Script Editor/Edit/Search and Replace...: Script Editor UI
- Script Editor/Edit/Indent Selection: Script Editor UI
- Script Editor/Edit/Unindent Selection: Script Editor UI
- Script Editor/Edit/Clear History: Script Editor UI
- Script Editor/Edit/Clear Input: Script Editor UI
- Script Editor/Edit/Clear All: Script Editor UI
- Script Editor/History/Batch Render Messages: Script Editor UI
- Script Editor/History/Echo All Commands: Script Editor UI
- Script Editor/History/Line numbers in errors: Script Editor UI
- Script Editor/History/Show Stack Trace: Script Editor UI
- Script Editor/History/History Output/Show Both: Script Editor UI
- Script Editor/History/History Output/Show MEL Only: Script Editor UI
- Script Editor/History/History Output/Show Python Only: Script Editor UI
- Script Editor/History/Suppress Command Results: Script Editor UI
- Script Editor/History/Suppress Info Messages: Script Editor UI
- Script Editor/History/Suppress Warning Messages: Script Editor UI
- Script Editor/History/Suppress Error Messages: Script Editor UI
- Script Editor/History/Suppress Duplicate Variable Messages: Script Editor UI
- Script Editor/History/Suppress Stack Window: Script Editor UI
- Script Editor/Command/Show line numbers: Script Editor UI
- Script Editor/Command/Use tabs for indent: Script Editor UI
- Script Editor/Command/Show tabs and spaces: Script Editor UI
- Script Editor/Command/Auto-close braces: Script Editor UI
- Script Editor/Command/Command Completion: Script Editor UI
- Script Editor/Command/Object Path Completion: Script Editor UI
- Script Editor/Command/Show Tooltip Help: Script Editor UI
- Script Editor/Command/Show quick help: Script Editor UI
- Script Editor/Command/Execute: Script Editor UI
- Script Editor/Tabs/New Tab...: Script Editor UI
- Script Editor/Tabs/Rename Tab...: Script Editor UI
- Script Editor/Tabs/Go to Previous Tab: Script Editor UI
- Script Editor/Tabs/Go to Next Tab: Script Editor UI
- Script Editor/Tabs/Delete Tab: Script Editor UI
- Script Editor/Tabs/Delete All Other Tabs: Script Editor UI
- Script Editor/Help/Search: Script Editor UI
- Script Editor/Help/Find Menu: Script Editor UI
- Script Editor/Help/Maya Help: Script Editor UI
- Script Editor/Help/What's New/List of What's New: Script Editor UI
- Script Editor/Help/What's New/Highlight What's New: Script Editor UI
- Script Editor/Help/Help on MEL: Script Editor UI
- Script Editor/Help/Help on Python: Script Editor UI
- Script Editor/Help/Help on Selected Command: Script Editor UI
- Script Editor/Help/Help on Script Editor: Script Editor UI
- Script Editor/Help/MEL Command Reference: Script Editor UI
- Script Editor/Help/Python Command Reference: Script Editor UI
- Script Editor/Help/Node and Attribute Reference: Script Editor UI
- Script Editor/Help/Maya Home Page: Script Editor UI
- Reference Editor/File/Export Selection ...: opens a window / dialog or acts on the UI (no scene result)
- Reference Editor/File/Export to Offline File...: opens a window / dialog or acts on the UI (no scene result)
- Reference Editor/File/Assign Offline File...: opens a window / dialog or acts on the UI (no scene result)
- Reference Editor/File/List Unknown Edits...: opens a window / dialog or acts on the UI (no scene result)
- Reference Editor/Reference/Recently Replaced Files: opens a window / dialog or acts on the UI (no scene result)
- Reference Editor/Proxy/Export Proxy Asset...: opens a window / dialog or acts on the UI (no scene result)
- Reference Editor/View/View Selected References: editor display / view state (no scene result)
- Reference Editor/View/View All References: editor display / view state (no scene result)
- Reference Editor/Help/Search: editor display / view state (no scene result)
- Reference Editor/Help/Find Menu: editor display / view state (no scene result)
- Reference Editor/Help/Maya Help: editor display / view state (no scene result)
- Reference Editor/Help/What's New/List of What's New: editor display / view state (no scene result)
- Reference Editor/Help/What's New/Highlight What's New: editor display / view state (no scene result)
- Reference Editor/Help/Help on Reference Editor: editor display / view state (no scene result)
- Reference Editor/Help/MEL Command Reference: editor display / view state (no scene result)
- Reference Editor/Help/Python Command Reference: editor display / view state (no scene result)
- Reference Editor/Help/Node and Attribute Reference: editor display / view state (no scene result)
- Reference Editor/Help/Maya Home Page: editor display / view state (no scene result)
- Component Editor/Options/Auto Update: editor display option
- Component Editor/Options/Hide Zero Columns: editor display option
- Component Editor/Options/Right Justify Headers: editor display option
- Component Editor/Options/Show Namespaces: editor display option
- Component Editor/Options/Sort Alphabetically: editor display option
- Component Editor/Options/Show Path Name: editor display option
- Component Editor/Options/Change Precision...: editor display option
- Component Editor/Options/Remember This Layout...: editor display option
- Component Editor/Options/Delete Current Layout: editor display option
- Component Editor/Layout/Load Selected Components: editor display option
- Component Editor/Layout/Show Selected Columns: editor display option
- Component Editor/Layout/Show Selected Objects: editor display option
- Component Editor/Layout/Show All Columns: editor display option
- Component Editor/Help/Search: editor display option
- Component Editor/Help/Find Menu: editor display option
- Component Editor/Help/Maya Help: editor display option
- Component Editor/Help/What's New/List of What's New: editor display option
- Component Editor/Help/What's New/Highlight What's New: editor display option
- Component Editor/Help/Help on Component Editor: editor display option
- Component Editor/Help/MEL Command Reference: editor display option
- Component Editor/Help/Python Command Reference: editor display option
- Component Editor/Help/Node and Attribute Reference: editor display option
- Component Editor/Help/Maya Home Page: editor display option
- Shape Editor/Options/Show Edit HUD: editor display / view state (no scene result)
- Shape Editor/Help/Search: editor display / view state (no scene result)
- Shape Editor/Help/Find Menu: editor display / view state (no scene result)
- Shape Editor/Help/Maya Help: editor display / view state (no scene result)
- Shape Editor/Help/What's New/List of What's New: editor display / view state (no scene result)
- Shape Editor/Help/What's New/Highlight What's New: editor display / view state (no scene result)
- Shape Editor/Help/Help on Shape Authoring: editor display / view state (no scene result)
- Shape Editor/Help/MEL Command Reference: editor display / view state (no scene result)
- Shape Editor/Help/Python Command Reference: editor display / view state (no scene result)
- Shape Editor/Help/Node and Attribute Reference: editor display / view state (no scene result)
- Shape Editor/Help/Maya Home Page: editor display / view state (no scene result)
- Connection Editor/Options/Auto-connect: editor display option
- Connection Editor/Options/Channel Names/Nice: editor display option
- Connection Editor/Options/Channel Names/Long: editor display option
- Connection Editor/Options/Channel Names/Short: editor display option
- Connection Editor/Options/Attribute Order/Default: editor display option
- Connection Editor/Options/Attribute Order/Alphabetical, ascend: editor display option
- Connection Editor/Options/Attribute Order/Alphabetical, descend: editor display option
- Connection Editor/Left Display/Show Readable: editor display option
- Connection Editor/Left Display/Show Outputs Only: editor display option
- Connection Editor/Left Display/Show Inputs Only: editor display option
- Connection Editor/Left Display/Show Published Only: editor display option
- Connection Editor/Left Display/Show Non-Keyable: editor display option
- Connection Editor/Left Display/Show Connected Only: editor display option
- Connection Editor/Left Display/Show Hidden: editor display option
- Connection Editor/Right Display/Show Readable: editor display option
- Connection Editor/Right Display/Show Outputs Only: editor display option
- Connection Editor/Right Display/Show Inputs Only: editor display option
- Connection Editor/Right Display/Show Published Only: editor display option
- Connection Editor/Right Display/Show Non-Keyable: editor display option
- Connection Editor/Right Display/Show Connected Only: editor display option
- Connection Editor/Right Display/Show Hidden: editor display option
- Connection Editor/Help/Search: editor display option
- Connection Editor/Help/Find Menu: editor display option
- Connection Editor/Help/Maya Help: editor display option
- Connection Editor/Help/What's New/List of What's New: editor display option
- Connection Editor/Help/What's New/Highlight What's New: editor display option
- Connection Editor/Help/Help on Connection Editor: editor display option
- Connection Editor/Help/MEL Command Reference: editor display option
- Connection Editor/Help/Python Command Reference: editor display option
- Connection Editor/Help/Node and Attribute Reference: editor display option
- Connection Editor/Help/Maya Home Page: editor display option
- Trax Editor/File/Import Animation Clip...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/File/Import Animation Clip to Characters...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/File/Import Audio...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/File/Import Cache...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/File/Export Animation Clip...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/File/Character Mapper...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/File/Export Character Map...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/File/Visor...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/Edit/Undo: editor display / view state (no scene result)
- Trax Editor/Edit/Redo: editor display / view state (no scene result)
- Trax Editor/Edit/Quick Select Sets/No Quick Select Sets Defined: viewport / UI state or a submenu of a window (no scene result)
- Trax Editor/View/Frame All: editor display / view state (no scene result)
- Trax Editor/View/Frame Selection: editor display / view state (no scene result)
- Trax Editor/View/Frame Playback Range: editor display / view state (no scene result)
- Trax Editor/View/Center Current Time: editor display / view state (no scene result)
- Trax Editor/View/Frame All Scene Clips: editor display / view state (no scene result)
- Trax Editor/View/Graph Anim Curves...: editor display / view state (no scene result)
- Trax Editor/Modify/Attribute Editor...: opens a window / dialog or acts on the UI (no scene result)
- Trax Editor/Library/Insert Clip/No clips on characters loaded in Trax: viewport / UI state or a submenu of a window (no scene result)
- Trax Editor/Library/Insert Pose/No poses on characters loaded in Trax: viewport / UI state or a submenu of a window (no scene result)
- Trax Editor/List/Auto Load Selected Characters: editor display / view state (no scene result)
- Trax Editor/List/Load Selected Characters: editor display / view state (no scene result)
- Trax Editor/List/Add Selected Characters: editor display / view state (no scene result)
- Trax Editor/List/Bookmarks/Bookmark Current Characters: editor display / view state (no scene result)
- Trax Editor/List/Bookmarks/Remove All Bookmarks: editor display / view state (no scene result)
- Trax Editor/Help/Search: editor display / view state (no scene result)
- Trax Editor/Help/Find Menu: editor display / view state (no scene result)
- Trax Editor/Help/Maya Help: editor display / view state (no scene result)
- Trax Editor/Help/What's New/List of What's New: editor display / view state (no scene result)
- Trax Editor/Help/What's New/Highlight What's New: editor display / view state (no scene result)
- Trax Editor/Help/Help on Trax: editor display / view state (no scene result)
- Trax Editor/Help/MEL Command Reference: editor display / view state (no scene result)
- Trax Editor/Help/Python Command Reference: editor display / view state (no scene result)
- Trax Editor/Help/Node and Attribute Reference: editor display / view state (no scene result)
- Trax Editor/Help/Maya Home Page: editor display / view state (no scene result)
- Arnold/Utilities/Generate VDB LODs...: opens a window / dialog or acts on the UI (no scene result)
- Arnold/Utilities/Light Editor: opens a window / dialog or acts on the UI (no scene result)
- Control/Set Current Character Set/Character Set Editor: opens a window / dialog or acts on the UI (no scene result)
- Control/Set Current Character Set/None: viewport / UI state or a submenu of a window (no scene result)
- Help/Autodesk App Store: opens help / web pages
- Key/Set Current Character Set/Character Set Editor: opens a window / dialog or acts on the UI (no scene result)
- Key/Set Current Character Set/None: viewport / UI state or a submenu of a window (no scene result)
- Lighting/Shading/Assign Existing Material/Hypershade/openPBR_shader1: viewport / UI state or a submenu of a window (no scene result)
- Lighting/Shading/Assign Existing Material/Hypershade/particleCloud1: viewport / UI state or a submenu of a window (no scene result)
- Lighting/Shading/Assign Favorite Material/Automatic Attribute Editor: opens a window / dialog or acts on the UI (no scene result)
- Lighting/Shading/Assign New Material/Hypershade: viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/10% Settings (96x54): viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/110% Settings (1056x594): viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/125% Settings (1200x675): viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/150% Settings (1440x810): viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/25% Settings (240x135): viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/50% Settings (480x270): viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/75% Settings (720x405): viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/Camera Panel: viewport / UI state or a submenu of a window (no scene result)
- Render/Test Resolution/Render Settings (960x540): viewport / UI state or a submenu of a window (no scene result)
- Windows/Workspaces/Animation: opens an editor window
- Windows/Workspaces/Delete Current Workspace: opens an editor window
- Windows/Workspaces/Disable Docking/Undocking: opens an editor window
- Windows/Workspaces/General: opens an editor window
- Windows/Workspaces/Import Workspace Files...: opens an editor window
- Windows/Workspaces/MASH: opens an editor window
- Windows/Workspaces/Modeling - Expert: opens an editor window
- Windows/Workspaces/Modeling - Standard: opens an editor window
- Windows/Workspaces/Motion Graphics: opens an editor window
- Windows/Workspaces/Pose Sculpting: opens an editor window
- Windows/Workspaces/Rendering - Expert: opens an editor window
- Windows/Workspaces/Rendering - Standard: opens an editor window
- Windows/Workspaces/Reset "General" to Factory Default: opens an editor window
- Windows/Workspaces/Rigging: opens an editor window
- Windows/Workspaces/Save Current Workspace As...: opens an editor window
- Windows/Workspaces/Sculpting: opens an editor window
- Windows/Workspaces/Sequencer: opens an editor window
- Windows/Workspaces/UV Editing: opens an editor window
- Windows/Workspaces/XGen: opens an editor window
- Windows/Workspaces/XGen - Interactive Groom: opens an editor window

## Plug-ins skipped

Heavy or missing plug-ins (Muscle, MASH, XGen, Bifrost, mayaUsd, HumanIK, live links) (164).

- File/Game Exporter: Game Exporter plug-in
- File/Send To Unity/All: Unity live link
- File/Send To Unity/Selection: Unity live link
- File/Send To Unity/Set Unity Project: Unity live link
- File/Send To Unreal/All: Unreal live link
- File/Send To Unreal/Selection: Unreal live link
- File/Send To Unreal/Set Unreal Project: Unreal live link
- File/Adobe(R) After Effects(R) Live Link: After Effects live link
- Create/Open Flow Studio: web service
- Create/SVG: SVG plug-in
- Create/Adobe(R) Illustrator(R) Object...: Illustrator import
- Create/Universal Scene Description (USD)/Stage with New Layer: mayaUsd (not installed)
- Create/Universal Scene Description (USD)/Stage From File...: mayaUsd (not installed)
- Create/MaterialX Stack: MaterialX plug-in
- Select/USD Selection Mode/(None): mayaUsd (not installed)
- Select/USD Selection Mode/Model: mayaUsd (not installed)
- Select/USD Selection Mode/Group: mayaUsd (not installed)
- Select/USD Selection Mode/Assembly: mayaUsd (not installed)
- Select/USD Selection Mode/Component: mayaUsd (not installed)
- Select/USD Selection Mode/Subcomponent: mayaUsd (not installed)
- Select/USD Selection Mode/Point Instancer: mayaUsd (not installed)
- Select/USD Selection Mode/Instances: mayaUsd (not installed)
- Select/USD Selection Mode/Prototypes: mayaUsd (not installed)
- Modify/Convert/Convert XGen Primitives to Polygons: XGen
- Display/Heads Up Display/XGen Info: XGen
- Deform/ML Deformer: ML Deformer plug-in
- Deform/Muscle/Muscles / Bones/Muscle Creator...: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Convert Surface to Muscle/Bone: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Make Capsule: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Make Capsule with End Locator: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Add End Locator to Capsule: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Generate Polygon Cylinders from Capsules: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Delete Muscle Jiggle Cache...: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Fix Invalid Muscle Object nodes...: Maya Muscle plug-in
- Deform/Muscle/Muscles / Bones/Setup Master Muscle Control...: Maya Muscle plug-in
- Deform/Muscle/Simple Muscles/Muscle Builder...: Maya Muscle plug-in
- Deform/Muscle/Simple Muscles/Set Muscle Parameters...: Maya Muscle plug-in
- Deform/Muscle/Simple Muscles/Apply Muscle Spline Deformer...: Maya Muscle plug-in
- Deform/Muscle/Simple Muscles/Custom Muscle Shapes...: Maya Muscle plug-in
- Deform/Muscle/Simple Muscles/Reset Base Pose for Muscle Spline Deformer: Maya Muscle plug-in
- Deform/Muscle/Simple Muscles/Apply Muscle Stretch Deformer: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Apply Muscle System Skin Deformer: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Convert Smooth Skin to Muscle System: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Re-Initialize Setup Data on Muscle System: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Bind Fat on Muscle System: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Auto-Fix Invalid Sticky Bind Points: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Auto-Fix Deleted/Missing Muscles: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Safe Delete History: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Disconnect all Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Disconnect all Muscle Directions: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Disconnect all Muscle Displaces: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Disconnect all Muscle Smart Collides: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Setup for Relative Sticky Deformation: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Set selected Muscles/Bones as Not Relative: Maya Muscle plug-in
- Deform/Muscle/Skin Setup/Set selected Muscles/Bones as Relative: Maya Muscle plug-in
- Deform/Muscle/Muscle Objects/Connect selected Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Muscle Objects/Disconnect selected Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Muscle Objects/Delete selected Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Muscle Objects/Reset Base Pose for selected Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Muscle Objects/Create Base for selected Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Muscle Objects/Re-Bind Sticky for selected Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Muscle Objects/Visualize Sticky Bind Distance for selected Muscle Objects: Maya Muscle plug-in
- Deform/Muscle/Paint Muscle Weights...: Maya Muscle plug-in
- Deform/Muscle/Weighting/Apply Default Weights...: Maya Muscle plug-in
- Deform/Muscle/Weighting/Load/Save Weights...: Maya Muscle plug-in
- Deform/Muscle/Weighting/Mirror Weights...: Maya Muscle plug-in
- Deform/Muscle/Weighting/Transfer Weights...: Maya Muscle plug-in
- Deform/Muscle/Weighting/Prune Weights...: Maya Muscle plug-in
- Deform/Muscle/Direction/Make Muscle Direction: Maya Muscle plug-in
- Deform/Muscle/Direction/Connect selected Muscle Directions: Maya Muscle plug-in
- Deform/Muscle/Direction/Disconnect selected Muscle Directions: Maya Muscle plug-in
- Deform/Muscle/Displace/Create Muscle Displace: Maya Muscle plug-in
- Deform/Muscle/Displace/Connect selected Muscle Displace nodes: Maya Muscle plug-in
- Deform/Muscle/Displace/Disconnect selected Muscle Displace nodes: Maya Muscle plug-in
- Deform/Muscle/Displace/Connect NURBs Curve to Muscle Displace: Maya Muscle plug-in
- Deform/Muscle/Displace/Disconnect NURBs Curve from Muscle Displace: Maya Muscle plug-in
- Deform/Muscle/Displace/Create Maya Muscle Shader Network: Maya Muscle plug-in
- Deform/Muscle/Smart Collision/Create Muscle Smart Collide: Maya Muscle plug-in
- Deform/Muscle/Smart Collision/Connect selected Muscle Smart Collide nodes: Maya Muscle plug-in
- Deform/Muscle/Smart Collision/Disconnect selected Muscle Smart Collide nodes: Maya Muscle plug-in
- Deform/Muscle/Self / Multi Collision/Self Collision Grouping...: Maya Muscle plug-in
- Deform/Muscle/Self / Multi Collision/Apply Muscle Multi Collide Deformer: Maya Muscle plug-in
- Deform/Muscle/Self / Multi Collision/Rig selection for KeepOut: Maya Muscle plug-in
- Deform/Muscle/Self / Multi Collision/Connect Muscles to KeepOut: Maya Muscle plug-in
- Deform/Muscle/Self / Multi Collision/Disconnect Muscles from KeepOut: Maya Muscle plug-in
- Deform/Muscle/Caching/Set Location of File Cache...: Maya Muscle plug-in
- Deform/Muscle/Caching/Create Cache...: Maya Muscle plug-in
- Deform/Muscle/Caching/Delete Node Cache...: Maya Muscle plug-in
- Deform/Muscle/Caching/Delete Per-Point Skin Jiggle Cache...: Maya Muscle plug-in
- Deform/Muscle/Selection/Select connected muscleObjects from selected muscleSystems: Maya Muscle plug-in
- Deform/Muscle/Selection/Select connected muscleDirections from selected muscleSystems: Maya Muscle plug-in
- Deform/Muscle/Selection/Select connected muscleSystems from selected muscleObjects: Maya Muscle plug-in
- Deform/Muscle/Selection/Select connected muscleSystems from muscleDirectons: Maya Muscle plug-in
- Deform/Muscle/Bonus Rigging/Create Muscle Spline...: Maya Muscle plug-in
- Deform/Muscle/Bonus Rigging/Surface Attach: Maya Muscle plug-in
- Deform/Muscle/Bonus Rigging/Fix Surface Attach to allow for Poly Smooth: Maya Muscle plug-in
- Generate/XGen Editor: XGen
- Generate/XGen Library: XGen
- Generate/Import Collections or Descriptions...: XGen
- Generate/Export Selection as Archive(s)...: XGen
- Generate/Batch Convert Scenes to Archives...: XGen
- Generate/Convert XGen Primitives to Polygons...: XGen
- Generate/Convert to Interactive Groom...: XGen
- Generate/Import Preset...: XGen
- Generate/Export as Preset...: XGen
- Generate/Interactive Grooming Tools/Density Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Place Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Length Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Cut Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Width Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Comb Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Grab Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Twist Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Smooth Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Noise Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Clump Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Part Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Freeze Brush: XGen interactive groom
- Generate/Interactive Grooming Tools/Select Brush: XGen interactive groom
- Generate/Cache/Create New Cache: XGen cache
- Generate/Cache/Import Cache: XGen cache
- Generate/Cache/Disable All Caches On Selected: XGen cache
- Generate/Cache/Enable All Caches On Selected: XGen cache
- Generate/Cache/Replace Cache: XGen cache
- Generate/Cache/Delete Cache: XGen cache
- Generate/Cache/Delete Nodes Ahead of Cache: XGen cache
- Generate/Display HUD: XGen
- Generate/Character Generator: web service
- Generate/ReCap: ReCap plug-in
- Skeleton/Quick Rig: Quick Rig window
- Skeleton/HumanIK: HumanIK window
- Control/Create Control Rig: HumanIK
- Control/Character Mapper: HumanIK
- Control/Redirect: HumanIK
- Key/Character Mapper: HumanIK
- Key/Redirect: HumanIK
- MASH/Create MASH Network: MASH plug-in
- MASH/MASH Editor: MASH plug-in
- MASH/Utilities/Cache MASH network: MASH plug-in
- MASH/Utilities/Create MASH Deformer: MASH plug-in
- MASH/Utilities/Create MASH Blend Deformer: MASH plug-in
- MASH/Utilities/Create Jiggle Deformer: MASH plug-in
- MASH/Utilities/Create Mesh from MASH Points: MASH plug-in
- MASH/Utilities/Connect MASH to Type/ SVG: MASH plug-in
- MASH/Utilities/Use nParticles to distribute MASH points: MASH plug-in
- MASH/Utilities/Set up nParticles with an initial state from MASH: MASH plug-in
- MASH/Utilities/Add Trails to Particles: MASH plug-in
- MASH/Utilities/Switch MASH Geometry Type: MASH plug-in
- MASH/Utilities/Bake Instancer to objects: MASH plug-in
- MASH/Utilities/Create Instancer Pivot: MASH plug-in
- MASH/Dynamics/Add Shell Dynamics: MASH plug-in
- MASH/Dynamics/Add Solver: MASH plug-in
- MASH/Dynamics/Assign Solver: MASH plug-in
- Hypershade/Create/Materials/Usd Preview Surface: mayaUsd (not installed)
- Hypershade/Create/General Utilities/Xgm Hair Mapping: XGen
- Hypershade/Create/General Utilities/Xgm Se Expr: XGen
- Hypershade/Create/Lights/Ufe Light Area: mayaUsd (not installed)
- Hypershade/Create/Lights/Ufe Light Cylinder: mayaUsd (not installed)
- Hypershade/Create/Lights/Ufe Light Default: mayaUsd (not installed)
- Hypershade/Create/Lights/Ufe Light Directional: mayaUsd (not installed)
- Hypershade/Create/Lights/Ufe Light Disk: mayaUsd (not installed)
- Hypershade/Create/Lights/Ufe Light Dome: mayaUsd (not installed)
- Hypershade/Create/Lights/Ufe Light Sphere: mayaUsd (not installed)
- Hypershade/Create/Lights/Ufe Light Spot: mayaUsd (not installed)

## Not attempted yet

Scriptable but still untested (69).

- Effects/Apply Effect: not in the main-menu dump (Content Browser effects-asset items); read the command string in GUI Maya (menuItem -q -command) first
- Effects/Collide with Effect: not in the main-menu dump (Content Browser effects-asset items); read the command string in GUI Maya (menuItem -q -command) first
- UV Editor/Select/Filter Selection/Faces of Selected Images: UV Editor menu commands aren't in master/maya2027_editor_commands.json yet (read them in GUI Maya first)
- UV Editor/Select/Filter Selection/Connected Faces: UV Editor menu commands aren't in master/maya2027_editor_commands.json yet (read them in GUI Maya first)
- Hypershade/Edit/Convert PSD to Layered Texture: Maya 2027's PSD reader finds no layer sets in a hand-written layered PSD (layer names read as garbage without a 'luni' block, none at all with it): needs a PSD saved by Photoshop
- Hypershade/Create/Color Utilities/Cpv Color: no cpvColor node type in this Maya (a renderer plug-in node)
- Reference Editor/Proxy/Switch Tag for Active Proxy to: the tag-switch submenus' command strings aren't in the main-menu dump (Reference Editor); read them in GUI Maya first
- Reference Editor/Proxy/Switch Tag for Proxy: the tag-switch submenus' command strings aren't in the main-menu dump (Reference Editor); read them in GUI Maya first
- Arnold/About
- Arnold/Curve Collector
- Arnold/Flush Caches/All
- Arnold/Flush Caches/Quad Lights
- Arnold/Flush Caches/Selected Textures
- Arnold/Flush Caches/Skydome Lights
- Arnold/Flush Caches/Textures
- Arnold/Gaussian Splat
- Arnold/Help/Arnold Community
- Arnold/Help/Arnold for Maya Forum
- Arnold/Help/Arnold Renderer Website
- Arnold/Help/Developer Guide
- Arnold/Help/Learning Scenes
- Arnold/Help/Release Notes
- Arnold/Help/Support Blog
- Arnold/Help/Tutorials
- Arnold/Help/User Guide
- Arnold/Licensing/License Manager
- Arnold/Licensing/Licensing Help
- Arnold/Licensing/Purchase Subscription
- Arnold/Lights/Area Light
- Arnold/Lights/Light Portal
- Arnold/Lights/Mesh Light
- Arnold/Lights/Photometric Light
- Arnold/Lights/Physical Sky
- Arnold/Lights/Skydome Light
- Arnold/Open Arnold RenderView
- Arnold/Open RenderView Logs
- Arnold/Operators/aiCollection
- Arnold/Operators/aiDisable
- Arnold/Operators/aiIncludeGraph
- Arnold/Operators/aiLookSwitch
- Arnold/Operators/aiMaterialx
- Arnold/Operators/aiMerge
- Arnold/Operators/aiSetParameter
- Arnold/Operators/aiSetTransform
- Arnold/Operators/aiStringReplace
- Arnold/Operators/aiSwitchOperator
- Arnold/Operators/Export Operator Graph
- Arnold/Operators/Import Operator Graph
- Arnold/Render
- Arnold/Scene Export/Export All to .ASS..
- Arnold/Scene Export/Export All to Alembic ..
- Arnold/Scene Export/Export All to USD ..
- Arnold/Scene Export/Export Selection to .ASS..
- Arnold/Scene Export/Export Selection to Alembic ..
- Arnold/Scene Export/Export Selection to USD ..
- Arnold/Shaders/Convert All Standard Surface to OpenPBR Surface
- Arnold/Shaders/Convert Legacy Shaders to Arnold
- Arnold/Shaders/Convert Selected Standard Surface to OpenPBR Surface
- Arnold/Shaders/Export Selected Shaders
- Arnold/Shaders/Import Arnold Shaders
- Arnold/Shaders/Reload Shaders
- Arnold/StandIn
- Arnold/Utilities/Arnold Denoiser (noice)
- Arnold/Utilities/Bake Selected Geometry
- Arnold/Utilities/Export Selection to MaterialX
- Arnold/Utilities/Render Selection To Texture
- Arnold/Utilities/TX Manager
- Arnold/Utilities/Update TX Files
- Arnold/Volume
