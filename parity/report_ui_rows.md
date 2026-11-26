# Maya parity report

Generated 2026-11-26T18:16:42. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T22:03:39).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 1437_uve_unstack_shells | UNVERIFIED | 0 |  |  |
| 1445_uve_align | UNVERIFIED | 0 |  |  |
| 2672_pb_range_sound_length | FAIL | 1 |  |  |
| 2761_hs_export_selected_network | FAIL | 2 | unsupported |  |
| 2854_ref_remove_proxy | LIMIT | 3 |  |  |
| 2917_trax_match_clips | FAIL | 7 | unsupported |  |
| 3100_mo_publish_node | FAIL | 3 | unsupported |  |

## Details

### 1437_uve_unstack_shells: UNVERIFIED

UV Editor > Modify > Unstack Shells (UVUnstackShells) on two combined planes whose UV shells overlap.


- note: not compared (scenario header): history, meshes, outputs
- note: unverified: no valid Maya recording: the runtime command changes nothing from a script (GUI and headless), and triggering the UV Editor's real Modify menu action (Qt QAction, parity/ui/gui_drive_record.py, 2026-11-26) changes nothing either; needs an artist's click with the UV Editor focused

### 1445_uve_align: UNVERIFIED

UV Editor > Modify > Align (AlignUV, default options: U min) on a plane's top row.


- note: not compared (scenario header): history, meshes, outputs
- note: unverified: no valid Maya recording: the runtime command changes nothing from a script (GUI and headless), and triggering the UV Editor's real Modify menu action (Qt QAction, parity/ui/gui_drive_record.py, 2026-11-26) changes nothing either; needs an artist's click with the UV Editor focused

### 2672_pb_range_sound_length: FAIL

Playback > Set Range to > Sound Length (PlaybackRangeSound) with a 2 s clip at frame 1.

- query out_r: Maya (1, 120), ours (1, 48)

### 2761_hs_export_selected_network: FAIL

Hypershade > File > Export Selected Network (HypershadeExportSelectedNetwork) of a selected material.

- unsupported: mel HypershadeExportSelectedNetwork
- query out_mat: Maya ('lambert1', 'matA', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached

### 2854_ref_remove_proxy: LIMIT

Reference Editor > Proxy > Remove Proxy (proxyRemove <proxy ref node>) of the inactive lo proxy.

- query out_pm: Maya (), ours ('propPM')
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1
- selection: Maya [], ours ['propPM']

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2917_trax_match_clips: FAIL

Trax Editor > Modify > Match Clips (performMatchClip 0): the box set as clip ghost root, clip1 and clip2 picked.

- unsupported: mel performMatchClip
- query out_clips: Maya ('clip1', 'clip1Source', 'clip2'), ours not reached
- query out_err: Maya True, ours not reached
- query out_sched: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n', 'clip2,1,30.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_sel: Maya ('clip1', 'clip2'), ours not reached
- query out_x: Maya (0, 2.053, 6, 8.6522, 10, 0, 2.7612, 9.0238, 10), ours not reached
- query out_y: Maya (0, 0.6061, 2.3371, 4.1567, 5, 0, 0.8433, 4.3939, 5), ours not reached

### 3100_mo_publish_node: FAIL

Modify > Asset > Publish Node (PublishNode) of the selected box in an asset: the name prompt answered with its default.

- unsupported: mel PublishNode
- query out_bn: Maya ('name', 'box'), ours not reached
- query out_pn: Maya ('name'), ours not reached
