# Maya parity report

Generated 2026-11-24T22:07:54. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T22:02:29).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 1400_ge_in_tangent_auto | PASS | 0 |  |  |
| 1401_ge_in_tangent_autoease | PASS | 0 |  |  |
| 1402_ge_in_tangent_automix | PASS | 0 |  |  |
| 1403_ge_in_tangent_autocustom | PASS | 0 |  |  |
| 1404_ge_in_tangent_clamped | PASS | 0 |  |  |
| 1405_ge_in_tangent_step | PASS | 0 |  |  |
| 1406_ge_in_tangent_stepnext | PASS | 0 |  |  |
| 1407_ge_in_tangent_fixed | PASS | 0 |  |  |
| 1408_ge_out_tangent_auto | PASS | 0 |  |  |
| 1409_ge_out_tangent_autoease | PASS | 0 |  |  |
| 1410_ge_out_tangent_automix | PASS | 0 |  |  |
| 1411_ge_out_tangent_autocustom | PASS | 0 |  |  |
| 1412_ge_out_tangent_spline | PASS | 0 |  |  |
| 1413_ge_out_tangent_stepnext | PASS | 0 |  |  |
| 1414_ge_out_tangent_fixed | PASS | 0 |  |  |
| 1415_ge_out_tangent_plateau | PASS | 0 |  |  |
| 1416_ge_default_in_autoease | FAIL | 1 |  |  |
| 1417_ge_default_in_automix | FAIL | 1 |  |  |
| 1418_ge_default_in_autocustom | FAIL | 1 |  |  |
| 1419_ge_default_in_spline | PASS | 0 |  |  |
| 1420_ge_default_in_flat | FAIL | 3 |  |  |
| 1421_ge_default_in_plateau | PASS | 0 |  |  |
| 1422_ge_default_out_autoease | FAIL | 1 |  |  |
| 1423_ge_default_out_automix | FAIL | 1 |  |  |
| 1424_ge_default_out_autocustom | FAIL | 1 |  |  |
| 1425_ge_default_out_spline | PASS | 0 |  |  |
| 1426_ge_default_out_linear | PASS | 0 |  |  |
| 1427_ge_default_out_clamped | PASS | 0 |  |  |
| 1428_ge_default_out_plateau | PASS | 0 |  |  |
| 1429_ge_euler_filter | PASS | 0 |  |  |
| 1430_ge_key_sync | FAIL | 8 |  |  |
| 1431_ge_rot_interp_quaternion_cubic | FAIL | 5 |  |  |
| 1432_ge_buffer_snapshot_swap | FAIL | 2 | adapter |  |
| 1433_ge_select_unsnapped | FAIL | 2 | adapter |  |
| 1434_ge_default_weighted | FAIL | 1 |  |  |
| 1435_ge_default_nonweighted | PASS | 0 |  |  |
| 1437_uve_unstack_shells | FAIL | 3 | adapter |  |
| 1439_uve_orient_to_edges | PASS | 0 | adapter |  |
| 1440_uve_gather_shells | FAIL | 7 | adapter |  |
| 1441_uve_distribute_shells | FAIL | 3 | adapter |  |
| 1442_uve_stack_similar | FAIL | 8 | adapter |  |
| 1444_uve_linear_align | FAIL | 5 | adapter |  |
| 1445_uve_align | FAIL | 5 | adapter |  |
| 1446_uve_match_uvs | PASS | 0 | adapter |  |
| 1447_uve_map_border | FAIL | 1 | adapter |  |
| 1448_uve_straighten_shell | FAIL | 4 | adapter |  |
| 1449_uve_straighten_uvs | PASS | 0 | adapter |  |
| 1450_uve_layout_along | FAIL | 10 | adapter |  |
| 1451_uve_distribute_uvs | PASS | 0 | adapter |  |
| 1452_uve_cycle | FAIL | 1 | adapter |  |
| 1453_uve_split | FAIL | 4 |  |  |
| 1454_uve_stitch_together | FAIL | 3 | adapter |  |
| 1455_uve_grid_shell | FAIL | 3 | adapter |  |
| 1456_uve_normal_based | FAIL | 8 | adapter |  |
| 1457_uve_delete_uvs | FAIL | 3 | adapter |  |
| 1458_uve_copy_paste | FAIL | 10 | adapter |  |
| 1461_uve_select_unmapped | FAIL | 2 | adapter |  |
| 1462_uve_select_texture_borders | FAIL | 1 | adapter |  |
| 1463_uve_contained_faces | PASS | 0 | adapter |  |
| 1464_uve_uvset_copy_map1 | FAIL | 1 | adapter |  |
| 1465_uve_uvset_current_map1 | PASS | 0 |  |  |
| 1466_sh_create_blend_shape | FAIL | 8 | adapter |  |
| 1467_sh_add_selection_target | FAIL | 4 |  |  |
| 1468_sh_add_target | FAIL | 3 | adapter |  |
| 1469_sh_add_inbetween | FAIL | 2 | unsupported |  |
| 1470_sh_flip_target | FAIL | 5 | unsupported |  |
| 1471_sh_mirror_target | FAIL | 5 | unsupported |  |
| 1472_sh_rebuild_target | FAIL | 5 | unsupported |  |
| 1473_sh_key | FAIL | 3 |  |  |
| 1474_ky_blend_shape_target_keys | FAIL | 3 | adapter |  |
| 1475_hs_math_comparison | FAIL | 2 |  |  |
| 1476_hs_math_operation | FAIL | 2 |  |  |
| 1477_hs_math_rounding | FAIL | 2 |  |  |
| 1478_hs_math_transformation | FAIL | 2 |  |  |
| 1479_hs_math_trig | FAIL | 2 |  |  |
| 1480_hs_mathdl_comparison | FAIL | 2 |  |  |
| 1481_hs_mathdl_operation | FAIL | 2 |  |  |
| 1482_hs_mathdl_rounding | FAIL | 2 |  |  |
| 1483_hs_mathdl_transformation | FAIL | 2 |  |  |
| 1484_hs_mathdl_trig | FAIL | 2 |  |  |
| 1485_hs_scalar_utilities | FAIL | 2 |  |  |
| 1486_hs_color_utilities | FAIL | 2 |  |  |
| 1487_hs_env_textures | FAIL | 2 |  |  |
| 1488_hs_simplex_noise | FAIL | 2 |  |  |
| 1489_hs_uv_chooser | FAIL | 2 |  |  |
| 1490_hs_env_fog | FAIL | 2 |  |  |
| 1491_hs_particle_sampler | FAIL | 2 |  |  |
| 1492_hs_select_materials_from_objects | FAIL | 3 | unsupported |  |
| 1493_hs_create_camera | PASS | 0 |  |  |
| 1494_tx_create_character | PASS | 0 |  |  |
| 1495_tx_create_clip | FAIL | 4 | unsupported |  |
| 1497_ed_delete_all_clips | FAIL | 2 | unsupported |  |
| 1501_cr_sweep_mesh | FAIL | 6 | adapter |  |
| 1502_se_all_image_planes | FAIL | 3 | adapter |  |
| 1503_se_to_shell_border | FAIL | 1 | adapter |  |
| 1504_mo_evaluate_ik_solvers | FAIL | 1 | adapter |  |
| 1505_mo_evaluate_constraints | FAIL | 1 | adapter |  |
| 1506_mo_evaluate_ignore_all | PASS | 0 | adapter |  |
| 1507_me_clear_clipboard | FAIL | 3 | adapter |  |
| 1508_em_smart_bevel | FAIL | 11 | adapter |  |
| 1509_em_smart_extrude | FAIL | 6 | adapter |  |
| 1510_mt_offset_edge_loop | FAIL | 2 | unsupported |  |
| 1511_md_key_vertex_color | FAIL | 2 | adapter |  |
| 1512_df_solidify | FAIL | 1 | adapter |  |
| 1513_df_texture | FAIL | 2 | adapter |  |
| 1514_df_prune_cluster | FAIL | 10 | unsupported |  |
| 1515_df_prune_lattice | FAIL | 4 | unsupported |  |
| 1516_sn_copy_paste_vertex_weights | FAIL | 1 | adapter |  |
| 1517_sn_hammer_weights | FAIL | 1 | adapter |  |
| 1518_sn_substitute_geometry | FAIL | 4 | adapter |  |
| 1519_ky_next_driven_key | FAIL | 27 | adapter |  |
| 1520_ky_previous_driven_key | FAIL | 27 | adapter |  |
| 1521_ky_move_ik_to_fk | FAIL | 18 |  |  |
| 1522_ky_connect_ikfk | FAIL | 1 | adapter |  |
| 1523_ky_merge_character_sets | FAIL | 4 |  |  |
| 1524_ov_bevel_absolute_offset | PASS | 0 |  |  |
| 1525_ov_bevel_depth_inward | PASS | 0 |  |  |
| 1526_ov_bevel_whole_object | PASS | 0 |  |  |
| 1527_ov_extrude_thickness | PASS | 0 |  |  |
| 1528_ov_extrude_offset | PASS | 0 |  |  |
| 1529_ov_extrude_local_scale | PASS | 0 |  |  |
| 1530_ov_bridge_div0 | PASS | 0 |  |  |
| 1531_ov_bridge_div2_twist | FAIL | 10 |  |  |
| 1532_ov_bridge_offset1 | FAIL | 9 |  |  |
| 1533_ov_smooth_dv3 | PASS | 0 |  |  |
| 1534_ov_smooth_keep_hard | FAIL | 4 |  |  |
| 1535_ov_smooth_no_uvs | PASS | 0 |  |  |
| 1536_ov_dupspecial_input_graph | FAIL | 15 |  |  |
| 1537_ov_dupspecial_input_conn | FAIL | 2 |  |  |
| 1538_ov_dupspecial_parent_only | PASS | 0 |  |  |
| 1539_ov_freeze_scale_only | PASS | 0 |  |  |
| 1540_ov_freeze_child_of_moved | PASS | 0 |  |  |
| 1541_ov_freeze_joint_rotate | FAIL | 9 |  |  |
| 1542_ov_group_world | PASS | 0 |  |  |
| 1543_ov_group_under_parent | PASS | 0 |  |  |
| 1544_ov_parent_multi | PASS | 0 |  |  |
| 1545_ov_parent_world_relative | PASS | 0 |  |  |
| 1546_ov_combine_uvsets_none | FAIL | 10 |  |  |
| 1547_ov_combine_center_pivot | PASS | 0 |  |  |
| 1548_ov_combine_object_pivot | FAIL | 2 |  |  |
| 1549_ov_separate_no_history | FAIL | 1 |  |  |
| 1550_ov_separate_three | PASS | 0 |  |  |
| 1551_ov_mirror_negative_x | FAIL | 4 |  |  |
| 1552_ov_mirror_bridge | FAIL | 6 |  |  |
| 1553_ov_mirror_world_offset | FAIL | 5 |  |  |

## Batch 10 notes

145 scenarios (1400-1553, gaps = dropped ones), generated by one script (default options unless the description says
otherwise): editor menu bars (Graph Editor tangents / curves / weights / select, UV Editor Create / Edit / Select /
Cut/Sew / Modify / UV Sets, Shape Editor, Trax, Hypershade Create sub-menus as one scenario per sub-menu, Hypershade
Edit), remaining Edit / Create / Select / Modify / Mesh / Edit Mesh / Mesh Tools / Mesh Display / Deform / Skin / Key
items, and 30 option variants of Bevel / Extrude / Bridge / Smooth / Duplicate Special / Freeze / Group / Parent /
Unparent / Combine / Separate / Mirror ("ov_" rows). Runtime commands / MEL procedures the shim lacks run the kit's
menu operator (blender_adapters.py "batch 10"); selectKey, bufferCurve and polyCopyUV have stand-ins too.

Recording gotchas: `keyTangent -g` (in / out type and weightedTangents) and the Evaluate Nodes state persist in one
mayapy session; 1416-1428, 1434-1435 and 1504-1505 restore them at their end. `sweep` (Create > Sweep Mesh) and
`lookdevKit` (Float / Color utilities, Simplex Noise) are loaded by the scenarios (loaded in a GUI session).

Left out (headless mayapy can't record them; not a kit verdict):
- UV Editor > Modify > Stack Shells, Stack and Orient Shells, Orient Shells, Snap and Stack, Randomize Shells,
  Select > Overlapping / Non-Overlapping: their MEL procedures call getComponentMask, which fails in batch mode.
- Trax Editor > Edit > Split / Trim / Duplicate: `clip -e -split` wants the Trax selection.
- Edit > Cut / Copy / Paste (cutCopyPaste is a no-op in mayapy), Edit > LOD > Generate LOD Meshes ("no active view").
- Graph Editor / Dope Sheet > Keys > Add / Remove Inbetween (doInbetweenKeyEdit isn't defined in mayapy), Mute /
  Unmute Key, Remove Key > ..., Curves > Clamp / Offset Curves, Dope Sheet Offset Keys: no public command found.
- View-dependent: UV Editor Create > Camera-based / Best Plane, Select > Back-Facing / Front-Facing.
- Hypershade Edit > Delete / Delete All by Type and Graph items (hyperShadePanelMenuCommand needs the panel).
- UI-only: View / Show / List / Help / Tools / Image / Textures menus, Component and Connection Editor options,
  Reference Editor (all file-based), Script Editor, transformation / sculpt / paint tools, Modify > Prefix Hierarchy
  Names (prompt dialog), Mesh Tools > Offset Edge Loop is a kit tool (no stand-in: "unsupported").

Goldens to re-check in GUI Maya: 1504 / 1505 (DisableIKSolvers / DisableConstraints left the IK / constraint
evaluating in mayapy; DisableAll in 1506 did block), 1456 (Maya's normal-based projection made a persp1 camera in
mayapy). 1453 / 1463 run batch-8's stand-ins for SplitUV / ConvertSelectionToContainedFaces (UV > Split UVs, Select >
Convert Selection > To Contained Faces), not the UV Editor items' operators.

## Details

### 1400_ge_in_tangent_auto: PASS

Graph Editor > Tangents > In Tangent > Auto > Auto Span on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1401_ge_in_tangent_autoease: PASS

Graph Editor > Tangents > In Tangent > Auto > Auto Ease on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1402_ge_in_tangent_automix: PASS

Graph Editor > Tangents > In Tangent > Auto > Auto Mix on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1403_ge_in_tangent_autocustom: PASS

Graph Editor > Tangents > In Tangent > Auto > Auto Custom on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1404_ge_in_tangent_clamped: PASS

Graph Editor > Tangents > In Tangent > Clamped on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1405_ge_in_tangent_step: PASS

Graph Editor > Tangents > In Tangent > Stepped on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1406_ge_in_tangent_stepnext: PASS

Graph Editor > Tangents > In Tangent > Stepped Next on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1407_ge_in_tangent_fixed: PASS

Graph Editor > Tangents > In Tangent > Fixed on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1408_ge_out_tangent_auto: PASS

Graph Editor > Tangents > Out Tangent > Auto > Auto Span on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1409_ge_out_tangent_autoease: PASS

Graph Editor > Tangents > Out Tangent > Auto > Auto Ease on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1410_ge_out_tangent_automix: PASS

Graph Editor > Tangents > Out Tangent > Auto > Auto Mix on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1411_ge_out_tangent_autocustom: PASS

Graph Editor > Tangents > Out Tangent > Auto > Auto Custom on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1412_ge_out_tangent_spline: PASS

Graph Editor > Tangents > Out Tangent > Spline on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1413_ge_out_tangent_stepnext: PASS

Graph Editor > Tangents > Out Tangent > Stepped Next on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1414_ge_out_tangent_fixed: PASS

Graph Editor > Tangents > Out Tangent > Fixed on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1415_ge_out_tangent_plateau: PASS

Graph Editor > Tangents > Out Tangent > Plateau on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1416_ge_default_in_autoease: FAIL

Graph Editor > Tangents > Default In Tangent > Auto Ease, then keys set.

- query out_itt: Maya ('autoease', 'autoease', 'autoease', 'autoease'), ours ('auto', 'auto', 'auto', 'auto')

- note: box.translateY tangents: Maya autoease/auto, ours auto_clamped/auto_clamped

### 1417_ge_default_in_automix: FAIL

Graph Editor > Tangents > Default In Tangent > Auto Mix, then keys set.

- query out_itt: Maya ('automix', 'automix', 'automix', 'automix'), ours ('auto', 'auto', 'auto', 'auto')

- note: box.translateY tangents: Maya automix/auto, ours auto_clamped/auto_clamped

### 1418_ge_default_in_autocustom: FAIL

Graph Editor > Tangents > Default In Tangent > Auto Custom, then keys set.

- query out_itt: Maya ('autocustom', 'autocustom', 'autocustom', 'autocustom'), ours ('auto', 'auto', 'auto', 'auto')

- note: box.translateY tangents: Maya autocustom/auto, ours auto_clamped/auto_clamped

### 1419_ge_default_in_spline: PASS

Graph Editor > Tangents > Default In Tangent > Spline, then keys set.


- note: box.translateY tangents: Maya spline/auto, ours auto/auto_clamped

### 1420_ge_default_in_flat: FAIL

Graph Editor > Tangents > Default In Tangent > Flat, then keys set.

- query out_itt: Maya ('flat', 'flat', 'flat', 'flat'), ours ('flat', 'fixed', 'flat', 'flat')
- query out_samples: Maya (1.9825, 8.0175, 10.2891, 10.4375, 10.499, 5.25), ours (1.906, 7.8262, 10.2891, 10.4375, 10.499, 5.25)
- box.translateY in-between values differ on 6 frames (worst frame 6: Maya 8.0175, ours 7.8262)

- note: box.translateY tangents: Maya flat/auto, ours free/auto_clamped

### 1421_ge_default_in_plateau: PASS

Graph Editor > Tangents > Default In Tangent > Plateau, then keys set.


- note: box.translateY tangents: Maya plateau/auto, ours auto_clamped/auto_clamped

### 1422_ge_default_out_autoease: FAIL

Graph Editor > Tangents > Default Out Tangent > Auto Ease, then keys set.

- query out_ott: Maya ('autoease', 'autoease', 'autoease', 'autoease'), ours ('auto', 'auto', 'auto', 'auto')

- note: box.translateY tangents: Maya auto/autoease, ours auto_clamped/auto_clamped

### 1423_ge_default_out_automix: FAIL

Graph Editor > Tangents > Default Out Tangent > Auto Mix, then keys set.

- query out_ott: Maya ('automix', 'automix', 'automix', 'automix'), ours ('auto', 'auto', 'auto', 'auto')

- note: box.translateY tangents: Maya auto/automix, ours auto_clamped/auto_clamped

### 1424_ge_default_out_autocustom: FAIL

Graph Editor > Tangents > Default Out Tangent > Auto Custom, then keys set.

- query out_ott: Maya ('autocustom', 'autocustom', 'autocustom', 'autocustom'), ours ('auto', 'auto', 'auto', 'auto')

- note: box.translateY tangents: Maya auto/autocustom, ours auto_clamped/auto_clamped

### 1425_ge_default_out_spline: PASS

Graph Editor > Tangents > Default Out Tangent > Spline, then keys set.


- note: box.translateY tangents: Maya auto/spline, ours auto_clamped/auto

### 1426_ge_default_out_linear: PASS

Graph Editor > Tangents > Default Out Tangent > Linear, then keys set.


- note: box.translateY tangents: Maya auto/linear, ours auto_clamped/vector

### 1427_ge_default_out_clamped: PASS

Graph Editor > Tangents > Default Out Tangent > Clamped, then keys set.


- note: box.translateY tangents: Maya auto/clamped, ours auto_clamped/auto_clamped

### 1428_ge_default_out_plateau: PASS

Graph Editor > Tangents > Default Out Tangent > Plateau, then keys set.


- note: box.translateY tangents: Maya auto/plateau, ours auto_clamped/auto_clamped

### 1429_ge_euler_filter: PASS

Graph Editor > Curves > Euler Filter (filterCurve -filter euler) on rotate curves with a 340-degree flip.


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1430_ge_key_sync: FAIL

Graph Editor > Curves > Key Sync Filter (filterCurve -filter keySync): translateX / Y keyed at different frames.

- query out_tx: Maya (1, 5, 10, 15), ours (1, 10)
- query out_ty: Maya (1, 5, 10, 15), ours (5, 15)
- box.translateX key times: Maya (1, 5, 10, 15), ours (1, 10)
- box.translateX key values: Maya (0, 2.085, 5, 5), ours (0, 5)
- box.translateX in-between values differ on 12 frames (worst frame 11: Maya 5, ours None)
- box.translateY key times: Maya (1, 5, 10, 15), ours (5, 15)
- box.translateY key values: Maya (1, 1, 2, 3), ours (1, 3)
- box.translateY in-between values differ on 12 frames (worst frame 1: Maya 1, ours None)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1431_ge_rot_interp_quaternion_cubic: FAIL

Graph Editor > Curves > Change Rotation Interp > Quaternion Cubic (rotationInterpolation -c quaternionSquad).

- query out_r18: Maya ((139.5053, 75.2923, 75.8658)), ours ((113.8818, 77.2066, 54.565))
- query out_r6: Maya ((38.8214, 13.6778, -10.7908)), ours ((37.3483, 19.931, -9.9374))
- box.rotateX in-between values differ on 21 frames (worst frame 20: Maya -174.6222, ours 171.0144)
- box.rotateY in-between values differ on 21 frames (worst frame 6: Maya 13.6778, ours 19.931)
- box.rotateZ in-between values differ on 21 frames (worst frame 19: Maya 107.0798, ours 84.9755)

- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1432_ge_buffer_snapshot_swap: FAIL

Graph Editor > Curves > Buffer Curve > Snapshot, a key edited, then Swap Buffer Curve (bufferCurve).

- error in ours: RuntimeError: allset.buffer_snapshot: {'CANCELLED'}
- query out_vals: Maya (0, 10, 10.5, 0), ours not reached

- note: selectKey is not in the kit's cmds shim: run through the harness stand-in Graph Editor key selection (Edit > Select Unsnapped: allset.select_unsnapped)
- note: bufferCurve is not in the kit's cmds shim: run through the harness stand-in allset.buffer_snapshot / allset.buffer_swap (Graph Editor > Curves > Buffer Curve)
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1433_ge_select_unsnapped: FAIL

Graph Editor > Edit > Select Unsnapped (selectKey -unsnappedKeys) with keys at 1, 4.5, 8, 10.25.

- error in ours: RuntimeError: Operator bpy.ops.allset.select_unsnapped.poll() failed, context is incorrect
- query out_sel: Maya (4.5, 10.25), ours not reached

- note: selectKey is not in the kit's cmds shim: run through the harness stand-in Graph Editor key selection (Edit > Select Unsnapped: allset.select_unsnapped)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1434_ge_default_weighted: FAIL

Graph Editor > Curves > Default Tangent Weight > Weighted Tangents (keyTangent -g -wt 1), then keys set.

- query out_wt: Maya (True), ours (False)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1435_ge_default_nonweighted: PASS

Graph Editor > Curves > Default Tangent Weight > Non-weighted Tangents (keyTangent -g -wt 0), then keys set.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1437_uve_unstack_shells: FAIL

UV Editor > Modify > Unstack Shells (UVUnstackShells) on two combined planes whose UV shells overlap.

- boxShape: UVs differ on 2 of 2 faces
-   face 0 UVs: Maya ((0, 0), (1, 0), (1, 1), (0, 1)), ours ((2.98e-08, 0.498), (-1.397e-08, -0.502), (1, -0.502), (1, 0.498))
-   face 1 UVs: Maya ((0, 0), (1, 0), (1, 1), (0, 1)), ours ((2.98e-08, 1.502), (-1.397e-08, 0.502), (1, 0.502), (1, 1.502))

- note: mel:UVUnstackShells is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Unstack Shells menu operator (runtime command UVUnstackShells)

### 1439_uve_orient_to_edges: PASS

UV Editor > Modify > Orient Shells to Edges (texOrientEdge) on one edge of a rotated plane.


- note: mel:texOrientEdge is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Orient Shells to Edges menu operator (runtime command texOrientEdge)

### 1440_uve_gather_shells: FAIL

UV Editor > Modify > Gather Shells (texGatherShells): one shell moved outside 0-1.

- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0, 0), (0.3333, 0), (0.3333, 0.3333), (0, 0.3333)), ours ((0.3335, 0.3335), (0.6665, 0.3335), (0.6665, 0.6665), (0.3335, 0.6665))
-   face 1 UVs: Maya ((0.3362, 0), (0.6696, 0), (0.6696, 0.3333), (0.3362, 0.3333)), ours ((0.6665, 0.3331), (0.3335, 0.3331), (0.3335, 0.0001998), (0.6665, 0.0001997))
-   face 2 UVs: Maya ((0.6193, 0.3333), (0.9526, 0.3333), (0.9526, 0.6667), (0.6193, 0.6667)), ours ((0.6669, 0.3331), (0.6669, 0.0001997), (0.9998, 0.0001997), (0.9998, 0.3331))
-   face 3 UVs: Maya ((0.2839, 0.3333), (0.6172, 0.3333), (0.6172, 0.6667), (0.2839, 0.6667)), ours ((0.3331, 0.6665), (0.0001997, 0.6665), (0.0001997, 0.3335), (0.3331, 0.3335))
-   face 4 UVs: Maya ((0.5, 0.1667), (0.8333, 0.1667), (0.8333, 0.5), (0.5, 0.5)), ours ((0.9998, 0.6665), (0.6669, 0.6665), (0.6669, 0.3335), (0.9998, 0.3335))
-   face 5 UVs: Maya ((0.3362, 0.6667), (0.6696, 0.6667), (0.6696, 1), (0.3362, 1)), ours ((0.0001997, 0.3331), (0.0001997, 0.0001999), (0.3331, 0.0001998), (0.3331, 0.3331))

- note: mel:texGatherShells is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Gather Shells menu operator (runtime command texGatherShells)

### 1441_uve_distribute_shells: FAIL

UV Editor > Modify > Distribute Shells (DistributeShells, default options) on two combined planes whose UV shells overlap.

- boxShape: UVs differ on 2 of 2 faces
-   face 0 UVs: Maya ((1, 0), (2, 0), (2, 1), (1, 1)), ours ((0, 0), (1, 0), (1, 1), (0, 1))
-   face 1 UVs: Maya ((0, 0), (1, 0), (1, 1), (0, 1)), ours ((1, 0), (2, 0), (2, 1), (1, 1))

- note: mel:DistributeShells is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Distribute Shells menu operator (runtime command DistributeShells)

### 1442_uve_stack_similar: FAIL

UV Editor > Modify > Stack Similar Shells (UVStackSimilarShells) on a cube's shells.

- query out_n: Maya 24, ours 20
- boxShape UV count: Maya 24, ours 20
- boxShape: UVs differ on 5 of 6 faces
-   face 1 UVs: Maya ((0.3362, 0), (0.6696, 0), (0.6696, 0.3333), (0.3362, 0.3333)), ours ((0, 0), (0.3333, 0), (0.3333, 0.3333), (0, 0.3333))
-   face 2 UVs: Maya ((0.6193, 0.3333), (0.9526, 0.3333), (0.9526, 0.6667), (0.6193, 0.6667)), ours ((0, 0), (0.3333, 0), (0.3333, 0.3333), (0, 0.3333))
-   face 3 UVs: Maya ((0.2839, 0.3333), (0.6172, 0.3333), (0.6172, 0.6667), (0.2839, 0.6667)), ours ((0, 0), (0.3333, 0), (0.3333, 0.3333), (0, 0.3333))
-   face 4 UVs: Maya ((0, 0.6667), (0.3333, 0.6667), (0.3333, 1), (0, 1)), ours ((0, 0), (0.3333, 0), (0.3333, 0.3333), (0, 0.3333))
-   face 5 UVs: Maya ((0.3362, 0.6667), (0.6696, 0.6667), (0.6696, 1), (0.3362, 1)), ours ((0, 0), (0.3333, 0), (0.3333, 0.3333), (0, 0.3333))

- note: mel:UVStackSimilarShells is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Stack Similar Shells menu operator (runtime command UVStackSimilarShells)

### 1444_uve_linear_align: FAIL

UV Editor > Modify > Linear Align (texLinearAlignUVs) on a jittered row of plane UVs.

- boxShape: UVs differ on 4 of 4 faces
-   face 0 UVs: Maya ((0, 0.005), (0.25, 0.005), (0.25, 1), (0, 1)), ours ((0, 0), (0.25, 0), (0.25, 1), (0, 1))
-   face 1 UVs: Maya ((0.25, 0.005), (0.5, 0.005), (0.5, 1), (0.25, 1)), ours ((0.25, 0), (0.5, 0), (0.5, 1), (0.25, 1))
-   face 2 UVs: Maya ((0.5, 0.005), (0.75, 0.005), (0.75, 1), (0.5, 1)), ours ((0.5, 0), (0.75, 0), (0.75, 1), (0.5, 1))
-   face 3 UVs: Maya ((0.75, 0.005), (1, 0.005), (1, 1), (0.75, 1)), ours ((0.75, 0), (1, 0), (1, 1), (0.75, 1))

- note: mel:texLinearAlignUVs is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Linear Align menu operator (runtime command texLinearAlignUVs)

### 1445_uve_align: FAIL

UV Editor > Modify > Align (AlignUV, default options: U min) on a plane's top row.

- boxShape: UVs differ on 4 of 4 faces
-   face 0 UVs: Maya ((0, 0), (0.25, 0), (0.25, 1.05), (0, 1)), ours ((0, 0), (0.25, 0), (0, 1.05), (0, 1))
-   face 1 UVs: Maya ((0.25, 0), (0.5, 0), (0.5, 1), (0.25, 1.05)), ours ((0.25, 0), (0.5, 0), (0, 1), (0, 1.05))
-   face 2 UVs: Maya ((0.5, 0), (0.75, 0), (0.71, 1), (0.5, 1)), ours ((0.5, 0), (0.75, 0), (0, 1), (0, 1))
-   face 3 UVs: Maya ((0.75, 0), (1, 0), (1, 1), (0.71, 1)), ours ((0.75, 0), (1, 0), (0, 1), (0, 1))

- note: mel:AlignUV is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Align menu operator (runtime command AlignUV)

### 1446_uve_match_uvs: PASS

UV Editor > Modify > Match UVs (MatchUVs, default tolerance) on two near UVs of a cut plane.


- note: mel:MatchUVs is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Match UVs menu operator (runtime command MatchUVs)

### 1447_uve_map_border: FAIL

UV Editor > Modify > Map Border (MapUVBorder, default options) on a cylinder's side shell.

- boxShape history: Maya polyTweakUV1, polyPlane1, ours polyPlane1

- note: mel:MapUVBorder is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Map Border menu operator (runtime command MapUVBorder)

### 1448_uve_straighten_shell: FAIL

UV Editor > Modify > Straighten Shell (texStraightenShell) on a sheared plane.

- error in ours: RuntimeError: allset.uv_straighten_shell: {'CANCELLED'}
- query out_n: Maya 16, ours not reached
- query out_shells: Maya 1, ours not reached
- boxShape history: Maya polyOptUvs1, polyTweakUV1, polyPlane1, ours polyTweakUV1, polyPlane1

- note: mel:texStraightenShell is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Straighten Shell menu operator (runtime command texStraightenShell)

### 1449_uve_straighten_uvs: PASS

UV Editor > Modify > Straighten UVs (UVStraighten, default options) on a jittered plane.


- note: mel:UVStraighten is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Straighten UVs menu operator (runtime command UVStraighten)

### 1450_uve_layout_along: FAIL

UV Editor > Modify > Layout Along (LayoutUVAlong, default options) on a cube's shells.

- query out_n: Maya 24, ours 22
- query out_shells: Maya 6, ours 5
- boxShape UV count: Maya 24, ours 22
- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0, 0), (0.3333, 0), (0.3333, 0.3333), (0, 0.3333)), ours ((0, 0), (0.1667, 0), (0.1667, 0.1667), (0, 0.1667))
-   face 1 UVs: Maya ((0.3362, 0), (0.6696, 0), (0.6696, 0.3333), (0.3362, 0.3333)), ours ((0.1667, 0.1667), (0.1667, 0), (0.3333, 0), (0.3333, 0.1667))
-   face 2 UVs: Maya ((0.6193, 0.3333), (0.9526, 0.3333), (0.9526, 0.6667), (0.6193, 0.6667)), ours ((0.3333, 0), (0.5, 0), (0.5, 0.1667), (0.3333, 0.1667))
-   face 3 UVs: Maya ((0.2839, 0.3333), (0.6172, 0.3333), (0.6172, 0.6667), (0.2839, 0.6667)), ours ((0.5, 0), (0.6667, 0), (0.6667, 0.1667), (0.5, 0.1667))
-   face 4 UVs: Maya ((0, 0.6667), (0.3333, 0.6667), (0.3333, 1), (0, 1)), ours ((0.6667, 0.1667), (0.6667, 0), (0.8333, 0), (0.8333, 0.1667))
-   face 5 UVs: Maya ((0.3362, 0.6667), (0.6696, 0.6667), (0.6696, 1), (0.3362, 1)), ours ((0.8333, 0.1667), (0.8333, 0), (1, 0), (1, 0.1667))

- note: mel:LayoutUVAlong is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Layout Along menu operator (runtime command LayoutUVAlong)

### 1451_uve_distribute_uvs: PASS

UV Editor > Modify > Distribute UVs (DistributeUVs, default options) on a plane row.


- note: mel:DistributeUVs is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Distribute UVs menu operator (runtime command DistributeUVs)

### 1452_uve_cycle: FAIL

UV Editor > Modify > Cycle (polyRotateUVsByVertex) on one cube face.

- boxShape history: Maya polyTweakUV1, polyMapCut1, polyCube1, ours polyCube1

- note: mel:polyRotateUVsByVertex is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Modify > Cycle menu operator (runtime command polyRotateUVsByVertex)

### 1453_uve_split: FAIL

UV Editor > Cut/Sew > Split (SplitUV) on the shared UV of a plane's middle.

- boxShape: UVs differ on 3 of 4 faces
-   face 1 UVs: Maya ((0.5, 0), (1, 0), (1, 0.5), (0.5, 0.5)), ours ((0.5001, 0.0001414), (1, 0), (1, 0.5), (0.5001, 0.4999))
-   face 2 UVs: Maya ((0, 0.5), (0.5, 0.5), (0.5, 1), (0, 1)), ours ((0.0001414, 0.5001), (0.4999, 0.5001), (0.5, 1), (0, 1))
-   face 3 UVs: Maya ((0.5, 0.5), (1, 0.5), (1, 1), (0.5, 1)), ours ((0.5001, 0.5001), (0.9999, 0.5001), (1, 1), (0.5001, 0.9999))

### 1454_uve_stitch_together: FAIL

UV Editor > Cut/Sew > Stitch Together (StitchTogether) on a cut plane edge.

- error in ours: RuntimeError: allset.uv_stitch_together: {'CANCELLED'}
- query out_n: Maya 6, ours not reached
- query out_shells: Maya 1, ours not reached

- note: mel:StitchTogether is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Cut > Sew > Stitch Together menu operator (runtime command StitchTogether)

### 1455_uve_grid_shell: FAIL

UV Editor > Cut/Sew > Create Shell (Grid) (GridUV, default options) on a cube's faces.

- error in ours: RuntimeError: allset.uv_grid_shell: {'CANCELLED'}
- query out_n: Maya 24, ours not reached
- query out_shells: Maya 6, ours not reached

- note: mel:GridUV is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Cut > Sew > Create Shell (Grid) menu operator (runtime command GridUV)

### 1456_uve_normal_based: FAIL

UV Editor > Create > Normal-based (UVNormalBasedProjection) on two adjacent cube faces.

- query out_n: Maya 14, ours 20
- query out_shells: Maya 1, ours 4
- transforms missing in ours: persp1
- boxShape UV count: Maya 14, ours 20
- boxShape: UVs differ on 2 of 6 faces
-   face 0 UVs: Maya ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25)), ours ((0.1464, 5.551e-17), (0.8536, 5.551e-17), (0.8536, 0.5), (0.1464, 0.5))
-   face 1 UVs: Maya ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5)), ours ((0.1464, 0.5), (0.8536, 0.5), (0.8536, 1), (0.1464, 1))
- boxShape history: Maya polyCube1, ours polyPlanarProj1, polyCube1

- note: mel:UVNormalBasedProjection is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Create > Normal-based menu operator (runtime command UVNormalBasedProjection)

### 1457_uve_delete_uvs: FAIL

UV Editor > Edit > Delete (DeleteUVs = polyMapDel) on two cube faces.

- query out_shells: Maya 3, ours 4
- boxShape history: Maya polyMapDel1, polyCube1, ours polyCube1
- selection: Maya [], ours ['box']

- note: mel:DeleteUVs is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Edit > Delete menu operator (runtime command DeleteUVs)

### 1458_uve_copy_paste: FAIL

UV Editor > Edit > Copy / Paste (CopyUVs / PasteUVs = polyClipboard -uv) from one face to another.

- query out_n: Maya 18, ours 14
- query out_shells: Maya 3, ours 1
- boxShape UV count: Maya 18, ours 14
- boxShape: UVs differ on 5 of 6 faces
-   face 0 UVs: Maya ((0.625, -0.045), (0.625, 0.2883), (0.375, 0.2883), (0.375, -0.045)), ours ((0.625, -0.045), (0.625, 0.2883), (0.625, -0.045), (0.625, 0.2883))
-   face 1 UVs: Maya ((0.625, -0.045), (0.625, 0.2883), (0.375, 0.2883), (0.375, -0.045)), ours ((0.625, 0.2883), (0.625, -0.045), (0.375, -0.045), (0.375, 0.2883))
-   face 2 UVs: Maya ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75)), ours ((0.375, 0.2883), (0.375, -0.045), (0.6633, 0.75), (0.33, 0.75))
-   face 4 UVs: Maya ((0.625, 0.2883), (1, 0), (1, 0.25), (0.375, 0.2883)), ours ((0.625, 0.2883), (1, 0), (1, 0.25), (0.625, -0.045))
-   face 5 UVs: Maya ((0, 0), (0.625, -0.045), (0.375, -0.045), (0, 0.25)), ours ((0, 0), (0.625, -0.045), (0.625, 0.2883), (0, 0.25))
- boxShape history: Maya polyTweakUV2, polyTweakUV1, polyCube1, ours polyTweakUV1, polyCube1

- note: mel:CopyUVs is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Edit > Copy menu operator (runtime command CopyUVs)
- note: mel:PasteUVs is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Edit > Paste menu operator (runtime command PasteUVs)

### 1461_uve_select_unmapped: FAIL

UV Editor > Select > Unmapped Faces (SelectUnmappedFaces) after deleting two faces' UVs.

- query out_sel: Maya (), ours ('box.f[2]', 'box.f[3]')
- selection: Maya [], ours ['box']

- note: mel:SelectUnmappedFaces is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Select > Unmapped Faces menu operator (runtime command SelectUnmappedFaces)

### 1462_uve_select_texture_borders: FAIL

UV Editor > Select > Texture Borders (SelectUVBorderComponents) on a cube with one face selected.

- query out_sel: Maya ('box.f[1]'), ours ('box.f[0]', 'box.f[1]', 'box.f[2]', 'box.f[3]', 'box.f[4]', 'box.f[5]')

- note: mel:SelectUVBorderComponents is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Select > Texture Borders menu operator (runtime command SelectUVBorderComponents)
- note: ls -sl: Maya ['box.f[1]'], ours ['box.f[0:5]']

### 1463_uve_contained_faces: PASS

UV Editor > Select > Filter Selection > Contained Faces (ConvertSelectionToContainedFaces) from a vertex set.


- note: mel:ConvertSelectionToContainedFaces is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Contained Faces menu operator (runtime command ConvertSelectionToContainedFaces)

### 1464_uve_uvset_copy_map1: FAIL

UV Editor > UV Sets > Copy UVs to UV Set > map1 (polyCopyUV into map1) from a planar second set.

- boxShape history: Maya polyCopyUV1, polyPlanarProj1, createUVSet1, polyCube1, ours polyPlanarProj1, createUVSet1, polyCube1

- note: polyCopyUV is not in the kit's cmds shim: run through the harness stand-in allset.uv_set_copy_to (UV Editor > UV Sets > Copy UVs to UV Set > map1)
- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 1465_uve_uvset_current_map1: PASS

UV Editor > UV Sets > map1 (polyUVSet -currentUVSet map1) after making uvSet1 current.


### 1466_sh_create_blend_shape: FAIL

Shape Editor > Create > Blend Shape Deformer (CreateBlendShape): target then base selected, weight 1.

- error in ours: ValueError: No object matches name: blendShape1
- query out_alias: Maya ('tgt', 'weight[0]'), ours not reached
- query out_bs: Maya ('blendShape1'), ours not reached
- baseShape: 2 of 8 vertices differ (max 0.559 cm)
-   vertex 3: Maya (1, 0.75, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 5: Maya (1, 0.75, -0.5), ours (0.5, 0.5, -0.5)
- baseShape blend shape weights: Maya (('tgt', 1)), ours ()
- tgtShape history: Maya (none), ours blendShape2

- note: mel:CreateBlendShape is not in the kit's cmds shim: run through the harness stand-in the kit's Shape Editor > Create > Blend Shape Deformer menu operator (runtime command CreateBlendShape)

### 1467_sh_add_selection_target: FAIL

Shape Editor > Create > Add Selection as Target (AddSelectionAsTargetShape) to an empty blendShape.

- error in ours: RuntimeError: blendShape: name the target shape(s), then the base
- query out_alias: Maya None, ours not reached
- baseShape history: Maya bs1, polyCube1, ours polyCube1
- selection: Maya ['tgt', 'base'], ours ['tgt']

### 1468_sh_add_target: FAIL

Shape Editor > Create > Add Target (AddTargetShape): a new empty target on the selected base.

- unsupported: aliasAttr
- query out_alias: Maya ('tgt', 'weight[0]'), ours not reached
- baseShape blend shape weights: Maya (('tgt', 0)), ours (('base1', 1), ('tgt', 0))

- note: mel:AddTargetShape is not in the kit's cmds shim: run through the harness stand-in the kit's Shape Editor > Create > Add Target menu operator (runtime command AddTargetShape)

### 1469_sh_add_inbetween: FAIL

Shape Editor > Create > Add Selection as In-Between Target (blendShape -ib) at weight 0.5.

- unsupported: aliasAttr
- query out_alias: Maya ('tgt', 'weight[0]'), ours not reached

### 1470_sh_flip_target: FAIL

Shape Editor > Shapes > Flip Target (blendShape -flipTarget, X, object space), weight 1.

- unsupported: blendShape: Invalid flag 'flipTarget'
- baseShape: 2 of 8 vertices differ (max 0.559 cm)
-   vertex 3: Maya (1, 0.75, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 5: Maya (1, 0.75, -0.5), ours (0.5, 0.5, -0.5)
- baseShape blend shape weights: Maya (('tgt', 1)), ours (('tgt', 0))

### 1471_sh_mirror_target: FAIL

Shape Editor > Shapes > Mirror Target (blendShape -mirrorTarget, +X to -X, object space), weight 1.

- unsupported: blendShape: Invalid flag 'mirrorTarget'
- baseShape: 2 of 8 vertices differ (max 0.559 cm)
-   vertex 3: Maya (1, 0.75, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 5: Maya (1, 0.75, -0.5), ours (0.5, 0.5, -0.5)
- baseShape blend shape weights: Maya (('tgt', 1)), ours (('tgt', 0))

### 1472_sh_rebuild_target: FAIL

Shape Editor > Shapes > Rebuild Target (sculptTarget -regenerate) after deleting the target mesh.

- unsupported: sculptTarget
- query out_exists: Maya True, ours not reached
- query out_new: Maya ('tgt'), ours not reached
- transforms missing in ours: tgt
- mesh polySurfaceShape1 missing in ours

### 1473_sh_key: FAIL

Shape Editor > Shapes > Key: the target weight keyed at frames 1 (0) and 10 (1).

- error in ours: AttributeError: 'Action' object has no attribute 'fcurves'
- query out_times: Maya (1, 10), ours not reached
- query out_w5: Maya 0.417, ours not reached

### 1474_ky_blend_shape_target_keys: FAIL

Key > Set Blend Shape Target Weight Keys (KeyBlendShapeTargetsWeight) with the base selected at frame 5.

- error in ours: ValueError: No object matches name: bs1
- query out_times: Maya None, ours not reached
- baseShape history: Maya bs1, polyCube1, ours bs1, polyCube1, bs1_tgt

- note: mel:KeyBlendShapeTargetsWeight is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Set Blend Shape Target Weight Keys menu operator (runtime command KeyBlendShapeTargetsWeight)

### 1475_hs_math_comparison: FAIL

Hypershade > Create > Math Utilities > Comparison: equal, greaterThan, lessThan, max, min (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'equal': ['equal1', 'equal'], 'greaterThan': ['greaterThan1', 'greaterThan'], 'lessThan': ['lessThan1', 'lessThan'], 'max': ['max1', 'max'], 'min': ['min1', 'min']}, ours {'equal': 'error', 'greaterThan': 'error', 'lessThan': 'error', 'max': 'error', 'min': 'error'}
- selection: Maya ['min1'], ours []

### 1476_hs_math_operation: FAIL

Hypershade > Create > Math Utilities > Operation: average, inverseLerp, log, modulo, power, subtract (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'average': ['average1', 'average'], 'inverseLerp': ['inverseLerp1', 'inverseLerp'], 'log': ['log1', 'log'], 'modulo': ['modulo1', 'modulo'], 'power': ['power1', 'power'], 'subtract': ['subtract1', 'subtract']}, ours {'average': 'error', 'inverseLerp': 'error', 'log': 'error', 'modulo': 'error', 'power': 'error', 'subtract': 'error'}
- selection: Maya ['subtract1'], ours []

### 1477_hs_math_rounding: FAIL

Hypershade > Create > Math Utilities > Rounding: ceil, clampRange, floor, round, smoothStep, truncate (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'ceil': ['ceil1', 'ceil'], 'clampRange': ['clampRange1', 'clampRange'], 'floor': ['floor1', 'floor'], 'round': ['round1', 'round'], 'smoothStep': ['smoothStep1', 'smoothStep'], 'truncate': ['truncate1', 'truncate']}, ours {'ceil': 'error', 'clampRange': 'error', 'floor': 'error', 'round': 'error', 'smoothStep': 'error', 'truncate': 'error'}
- selection: Maya ['truncate1'], ours []

### 1478_hs_math_transformation: FAIL

Hypershade > Create > Math Utilities > Transformation: crossProduct, distanceBetween, dotProduct, length, normalize, rotateVector, vectorProduct (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'crossProduct': ['crossProduct1', 'crossProduct'], 'distanceBetween': ['distanceBetween1', 'distanceBetween'], 'dotProduct': ['dotProduct1', 'dotProduct'], 'length': ['length1', 'length'], 'normalize': ['normalize1', 'normalize'], 'rotateVector': ['rotateVector1', 'rotateVector'], 'vectorProduct': ['vectorProduct1', 'vectorProduct']}, ours {'crossProduct': 'error', 'distanceBetween': 'error', 'dotProduct': 'error', 'length': 'error', 'normalize': 'error', 'rotateVector': 'error', 'vectorProduct': 'error'}
- selection: Maya ['vectorProduct1'], ours []

### 1479_hs_math_trig: FAIL

Hypershade > Create > Math Utilities > Trigonometry: acos, asin, atan, atan2, cos, pi, sin, tan (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'acos': ['acos1', 'acos'], 'asin': ['asin1', 'asin'], 'atan': ['atan1', 'atan'], 'atan2': ['atan21', 'atan2'], 'cos': ['cos1', 'cos'], 'pi': ['pi1', 'pi'], 'sin': ['sin1', 'sin'], 'tan': ['tan1', 'tan']}, ours {'acos': 'error', 'asin': 'error', 'atan': 'error', 'atan2': 'error', 'cos': 'error', 'pi': 'error', 'sin': 'error', 'tan': 'error'}
- selection: Maya ['tan1'], ours []

### 1480_hs_mathdl_comparison: FAIL

Hypershade > Create > Math Linear Utilities > Comparison: equalDL, greaterThanDL, lessThanDL, maxDL, minDL (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'equalDL': ['equalDL1', 'equalDL'], 'greaterThanDL': ['greaterThanDL1', 'greaterThanDL'], 'lessThanDL': ['lessThanDL1', 'lessThanDL'], 'maxDL': ['maxDL1', 'maxDL'], 'minDL': ['minDL1', 'minDL']}, ours {'equalDL': 'error', 'greaterThanDL': 'error', 'lessThanDL': 'error', 'maxDL': 'error', 'minDL': 'error'}
- selection: Maya ['minDL1'], ours []

### 1481_hs_mathdl_operation: FAIL

Hypershade > Create > Math Linear Utilities > Operation: absoluteDL, addDL, averageDL, divideDL, inverseLerpDL, lerpDL, logDL, moduloDL, multDL, multiplyDL, powerDL, subtractDL, sumDL (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'absoluteDL': ['absoluteDL1', 'absoluteDL'], 'addDL': ['addDL1', 'addDL'], 'averageDL': ['averageDL1', 'averageDL'], 'divideDL': ['divideDL1', 'divideDL'], 'inverseLerpDL': ['inverseLerpDL1', 'inverseLerpDL'], 'lerpDL': ['lerpDL1', 'lerpDL'], 'logDL': ['logDL1', 'logDL'], 'moduloDL': ['moduloDL1', 'moduloDL'], 'multDL': ['multDL1', 'multDL'], 'multiplyDL': ['multiplyDL1', 'multiplyDL'], 'powerDL': ['powerDL1', 'powerDL'], 'subtractDL': ['subtractDL1', 'subtractDL'], 'sumDL': ['sumDL1', 'sumDL']}, ours {'absoluteDL': 'error', 'addDL': 'error', 'averageDL': 'error', 'divideDL': 'error', 'inverseLerpDL': 'error', 'lerpDL': 'error', 'logDL': 'error', 'moduloDL': 'error', 'multDL': 'error', 'multiplyDL': 'error', 'powerDL': 'error', 'subtractDL': 'error', 'sumDL': 'error'}
- selection: Maya ['sumDL1'], ours []

### 1482_hs_mathdl_rounding: FAIL

Hypershade > Create > Math Linear Utilities > Rounding: ceilDL, clampRangeDL, floorDL, roundDL, smoothStepDL, truncateDL (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'ceilDL': ['ceilDL1', 'ceilDL'], 'clampRangeDL': ['clampRangeDL1', 'clampRangeDL'], 'floorDL': ['floorDL1', 'floorDL'], 'roundDL': ['roundDL1', 'roundDL'], 'smoothStepDL': ['smoothStepDL1', 'smoothStepDL'], 'truncateDL': ['truncateDL1', 'truncateDL']}, ours {'ceilDL': 'error', 'clampRangeDL': 'error', 'floorDL': 'error', 'roundDL': 'error', 'smoothStepDL': 'error', 'truncateDL': 'error'}
- selection: Maya ['truncateDL1'], ours []

### 1483_hs_mathdl_transformation: FAIL

Hypershade > Create > Math Linear Utilities > Transformation: crossProductDL, dotProductDL, lengthDL, normalizeDL, rotateVectorDL (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'crossProductDL': ['crossProductDL1', 'crossProductDL'], 'dotProductDL': ['dotProductDL1', 'dotProductDL'], 'lengthDL': ['lengthDL1', 'lengthDL'], 'normalizeDL': ['normalizeDL1', 'normalizeDL'], 'rotateVectorDL': ['rotateVectorDL1', 'rotateVectorDL']}, ours {'crossProductDL': 'error', 'dotProductDL': 'error', 'lengthDL': 'error', 'normalizeDL': 'error', 'rotateVectorDL': 'error'}
- selection: Maya ['rotateVectorDL1'], ours []

### 1484_hs_mathdl_trig: FAIL

Hypershade > Create > Math Linear Utilities > Trigonometry: acosDL, asinDL, atan2DL, atanDL, cosDL, sinDL, tanDL (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'acosDL': ['acosDL1', 'acosDL'], 'asinDL': ['asinDL1', 'asinDL'], 'atan2DL': ['atan2DL1', 'atan2DL'], 'atanDL': ['atanDL1', 'atanDL'], 'cosDL': ['cosDL1', 'cosDL'], 'sinDL': ['sinDL1', 'sinDL'], 'tanDL': ['tanDL1', 'tanDL']}, ours {'acosDL': 'error', 'asinDL': 'error', 'atan2DL': 'error', 'atanDL': 'error', 'cosDL': 'error', 'sinDL': 'error', 'tanDL': 'error'}
- selection: Maya ['tanDL1'], ours []

### 1485_hs_scalar_utilities: FAIL

Hypershade > Create > Scalar Utilities: floatComposite, floatConstant, floatCorrect, floatMath, unitConversion (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'floatComposite': ['floatComposite1', 'floatComposite'], 'floatConstant': ['floatConstant1', 'floatConstant'], 'floatCorrect': ['floatCorrect1', 'floatCorrect'], 'floatMath': ['floatMath1', 'floatMath'], 'unitConversion': ['unitConversion1', 'unitConversion']}, ours {'floatComposite': 'error', 'floatConstant': 'error', 'floatCorrect': 'error', 'floatMath': 'error', 'unitConversion': 'error'}
- selection: Maya ['unitConversion1'], ours []

### 1486_hs_color_utilities: FAIL

Hypershade > Create > Color Utilities: channels, colorComposite, colorConstant, colorCorrect, colorMath (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'channels': ['channels1', 'channels'], 'colorComposite': ['colorComposite1', 'colorComposite'], 'colorConstant': ['colorConstant1', 'colorConstant'], 'colorCorrect': ['colorCorrect1', 'colorCorrect'], 'colorMath': ['colorMath1', 'colorMath']}, ours {'channels': 'error', 'colorComposite': 'error', 'colorConstant': 'error', 'colorCorrect': 'error', 'colorMath': 'error'}
- selection: Maya ['colorMath1'], ours []

### 1487_hs_env_textures: FAIL

Hypershade > Create > Environment Textures: envCube, envSphere (shadingNode -asTexture), node names and types.

- query out_nodes: Maya {'envCube': ['envCube1', 'envCube'], 'envSphere': ['envSphere1', 'envSphere']}, ours {'envCube': 'error', 'envSphere': 'error'}
- selection: Maya ['envSphere1'], ours []

### 1488_hs_simplex_noise: FAIL

Hypershade > Create > 2D Textures: simplexNoise (shadingNode -asTexture), node names and types.

- query out_nodes: Maya {'simplexNoise': ['simplexNoise1', 'simplexNoise']}, ours {'simplexNoise': 'error'}
- selection: Maya ['simplexNoise1'], ours []

### 1489_hs_uv_chooser: FAIL

Hypershade > Create > General Utilities: uvChooser (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'uvChooser': ['uvChooser1', 'uvChooser']}, ours {'uvChooser': 'error'}
- selection: Maya ['uvChooser1'], ours []

### 1490_hs_env_fog: FAIL

Hypershade > Create > Volumetric Materials: envFog (shadingNode -asShader), node names and types.

- query out_nodes: Maya {'envFog': ['envFog1', 'envFog']}, ours {'envFog': 'error'}
- selection: Maya ['envFog1'], ours []

### 1491_hs_particle_sampler: FAIL

Hypershade > Create > Particle Utilities: particleSamplerInfo (shadingNode -asUtility), node names and types.

- query out_nodes: Maya {'particleSamplerInfo': ['particleSamplerInfo1', 'particleSamplerInfo']}, ours {'particleSamplerInfo': 'error'}
- selection: Maya ['particleSamplerInfo1'], ours []

### 1492_hs_select_materials_from_objects: FAIL

Hypershade > Edit > Select Materials from Objects (hyperShade -smn) with two cubes of different blinns selected.

- unsupported: hyperShade: Invalid flag 'smn'
- query out_sel: Maya ('blue', 'red'), ours not reached
- selection: Maya ['red', 'blue'], ours ['box0', 'box1']

### 1493_hs_create_camera: PASS

Hypershade > Create > Camera (Create > Cameras > Camera): a default camera.


### 1494_tx_create_character: PASS

Trax Editor > Create > Character Set (character) on a cube's translateX.


### 1495_tx_create_clip: FAIL

Trax Editor > Create > Animation Clip (clip -sc 0, frames 1-24) from a keyed character.

- unsupported: clip
- query out_all: Maya ('clip1', 'clip1Source'), ours not reached
- query out_clip: Maya ('clip1'), ours not reached
- query out_x12: Maya 4.6741, ours not reached

### 1497_ed_delete_all_clips: FAIL

Edit > Delete All by Type > Clips (DeleteAllClips) after making a clip.

- unsupported: clip
- query out_all: Maya None, ours not reached

### 1501_cr_sweep_mesh: FAIL

Create > Sweep Mesh (CreateSweepMesh, default options) on a NURBS circle.

- sweepShape1 vertices: Maya 88, ours 320
- sweepShape1 edges: Maya 168, ours 640
- sweepShape1 faces: Maya 80, ours 320
- sweepShape1 bounding box: Maya (-3.9206, -1, -4, 3.9206, 1, 4), ours (-4, -1, -4, 4, 1, 4)
- sweepShape1 history: Maya sweepMeshCreator1, makeNurbCircle1, ours sweepMeshCreator1
- selection: Maya ['sweepMeshCreator1'], ours ['sweep1']

- note: mel:CreateSweepMesh is not in the kit's cmds shim: run through the harness stand-in the kit's Create > Sweep Mesh menu operator (runtime command CreateSweepMesh)

### 1502_se_all_image_planes: FAIL

Select > All by Type > Image Planes (SelectAllImagePlanes) with a free image plane.

- query out_sel: Maya ('imagePlaneShape1'), ours ('imagePlane1')
- imagePlane1 shape: Maya 'imagePlaneShape1', ours None
- imagePlane1 shape_type: Maya 'imagePlane', ours None

- note: imagePlane is not in the kit's cmds shim: run through the harness stand-in allset.create IMAGE_PLANE (Create > Free Image Plane)
- note: mel:SelectAllImagePlanes is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Image Planes menu operator (runtime command SelectAllImagePlanes)
- note: ls -sl: Maya ['imagePlaneShape1'], ours ['imagePlane1']

### 1503_se_to_shell_border: FAIL

Select > Convert Selection > To Shell Border (ConvertSelectionToShellBorder) from one face of a plane.

- selection: Maya [], ours ['box']

- note: mel:ConvertSelectionToShellBorder is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Shell Border menu operator (runtime command ConvertSelectionToShellBorder)

### 1504_mo_evaluate_ik_solvers: FAIL

Modify > Evaluate Nodes > IK Solvers off (DisableIKSolvers): the handle moved leaves the chain; restored after.

- query out_rot: Maya (34.0081, -0, -18.4349), ours (0, -0, 0)

- note: mel:DisableIKSolvers is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > IK Solvers menu operator (runtime command DisableIKSolvers)
- note: mel:EnableIKSolvers is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > IK Solvers menu operator (runtime command EnableIKSolvers)

### 1505_mo_evaluate_constraints: FAIL

Modify > Evaluate Nodes > Constraints off (DisableConstraints): a point-constrained cube stays; restored after.

- query out_t: Maya (3, 2, 1), ours (0, 0, -0)

- note: mel:DisableConstraints is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > Constraints menu operator (runtime command DisableConstraints)
- note: mel:EnableConstraints is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > Constraints menu operator (runtime command EnableConstraints)

### 1506_mo_evaluate_ignore_all: PASS

Modify > Evaluate Nodes > Ignore All then Evaluate All (DisableAll / EnableAll) with a constrained cube.


- note: mel:DisableAll is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > Ignore All menu operator (runtime command DisableAll)
- note: mel:EnableAll is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > Evaluate All menu operator (runtime command EnableAll)

### 1507_me_clear_clipboard: FAIL

Mesh > Clipboard Actions > Clear Clipboard (PolygonClearClipboard) between Copy and Paste Attributes.

- error in ours: RuntimeError: allset.mesh_clipboard: {'CANCELLED'}
- query out_paste: Maya 'ok', ours not reached
- selection: Maya ['dst'], ours ['src']

- note: mel:PolygonCopy is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Clipboard Actions > Copy Attributes menu operator (runtime command PolygonCopy)

### 1508_em_smart_bevel: FAIL

Edit Mesh > Smart Bevel (PolySmartBevel, default options) on one cube edge.

- boxShape: 10 of 10 vertices differ (max 1.428 cm)
-   vertex 7: Maya (0.5, -0.5, -0.5), ours (-0.5, -0.3, 0.5)
-   vertex 0: Maya (-0.5, -0.5, 0.31), ours (-0.5, 0.5, 0.5)
-   vertex 1: Maya (0.5, -0.5, 0.31), ours (0.5, 0.5, 0.5)
-   vertex 9: Maya (-0.5, -0.31, 0.5), ours (0.5, -0.3, 0.5)
-   vertex 2: Maya (-0.5, 0.5, 0.5), ours (-0.5, 0.5, -0.5)
-   vertex 3: Maya (0.5, 0.5, 0.5), ours (0.5, 0.5, -0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 5: Maya (0.5, 0.5, -0.5), ours (0.5, -0.5, -0.5)
-   ... 2 more
- selection: Maya ['polySmartBevel1'], ours ['box']

- note: mel:PolySmartBevel is not in the kit's cmds shim: run through the harness stand-in the kit's Edit Mesh > Smart Bevel menu operator (runtime command PolySmartBevel)

### 1509_em_smart_extrude: FAIL

Edit Mesh > Smart Extrude (SmartExtrude) on the top face.

- query out_counts: Maya {'vertex': 12, 'face': 10}, ours {'vertex': 8, 'face': 6}
- boxShape vertices: Maya 12, ours 8
- boxShape edges: Maya 20, ours 12
- boxShape faces: Maya 10, ours 6
- boxShape history: Maya polySmartExtrude1, polyCube1, ours polyCube1
- selection: Maya ['box', 'polySmartExtrude1'], ours ['box']

- note: mel:SmartExtrude is not in the kit's cmds shim: run through the harness stand-in the kit's Edit Mesh > Smart Extrude menu operator (runtime command SmartExtrude)

### 1510_mt_offset_edge_loop: FAIL

Mesh Tools > Offset Edge Loop (OffsetEdgeLoopTool = polyDuplicateEdge, defaults) on a cylinder ring.

- unsupported: mel OffsetEdgeLoopTool
- query out_counts: Maya {'vertex': 24, 'edge': 40, 'face': 18}, ours not reached

### 1511_md_key_vertex_color: FAIL

Mesh Display > Set Keyframe for Vertex Color (SetKeyframeForVertexColor) on a coloured vertex.

- query out_curves: Maya ('polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceAlpha', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceColorB', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceColorG', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceColorR', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceAlpha', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceColorB', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceColorG', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceColorR', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceAlpha', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceColorB', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceColorG', 'polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceColorR'), ours ()
- boxShape history: Maya polyColorPerVertex1, polyCube1, polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceColorR, polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceColorG, polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceColorB, polyColorPerVertex1_vertexColor_0__vertexFaceColor_0__vertexFaceAlpha, polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceColorR, polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceColorG, polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceColorB, polyColorPerVertex1_vertexColor_0__vertexFaceColor_3__vertexFaceAlpha, polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceColorR, polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceColorG, polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceColorB, polyColorPerVertex1_vertexColor_0__vertexFaceColor_5__vertexFaceAlpha, ours polyColorPerVertex1, polyCube1

- note: mel:SetKeyframeForVertexColor is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh Display > Set Keyframe for Vertex Color menu operator (runtime command SetKeyframeForVertexColor)

### 1512_df_solidify: FAIL

Deform > Solidify (Solidify, default options) on a plane.

- selection: Maya ['sheet', 'solidify1'], ours ['sheet']

- note: mel:Solidify is not in the kit's cmds shim: run through the harness stand-in the kit's Deform > Solidify menu operator (runtime command Solidify)

### 1513_df_texture: FAIL

Deform > Texture (CreateTextureDeformer, default options) on a plane: a texture deformer with no texture.

- transforms missing in ours: textureDeformerHandle1
- selection: Maya ['textureDeformer1'], ours ['sheet']

- note: mel:CreateTextureDeformer is not in the kit's cmds shim: run through the harness stand-in the kit's Deform > Texture menu operator (runtime command CreateTextureDeformer)

### 1514_df_prune_cluster: FAIL

Deform > Prune Membership > Cluster (cluster -e -pr): zero-weight points dropped, handle then moved.

- unsupported: cluster: Invalid flag 'e'
- query out_n: Maya 8, ours not reached
- cluster1Handle translateY: Maya 1, ours 0
- cluster1Handle rotate_pivot_wsY: Maya 1, ours 0
- cluster1Handle world position: Maya (0, 1, 0), ours (0, 0, 0)
- boxShape: 4 of 8 vertices differ (max 1 cm)
-   vertex 6: Maya (-0.5, 0.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (0.5, 0.5, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 4: Maya (-0.5, 1.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (0.5, 1.5, -0.5), ours (0.5, 0.5, -0.5)

### 1515_df_prune_lattice: FAIL

Deform > Prune Membership > Lattice (lattice -e -pr) on a cube's lattice, then a lattice point moved.

- unsupported: lattice: Invalid flag 'e'
- query out_n: Maya 8, ours not reached
- boxShape: 1 of 8 vertices differ (max 0.5 cm)
-   vertex 3: Maya (0.5, 1, 0.5), ours (0.5, 0.5, 0.5)

### 1516_sn_copy_paste_vertex_weights: FAIL

Skin > Copy / Paste Vertex Weights (CopyVertexWeights / PasteVertexWeights) from a top vertex to a bottom one.

- query out_w: Maya (0.5, 0.5), ours (0.9966, 0.0034)

- note: mel:CopyVertexWeights is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Copy Vertex Weights menu operator (runtime command CopyVertexWeights)
- note: mel:PasteVertexWeights is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Paste Vertex Weights menu operator (runtime command PasteVertexWeights)

### 1517_sn_hammer_weights: FAIL

Skin > Hammer Skin Weights (WeightHammer) on one middle vertex with odd weights.

- query out_w: Maya (0.6154, 0.3846), ours (0.95, 0.05)

- note: mel:WeightHammer is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Hammer Skin Weights menu operator (runtime command WeightHammer)

### 1518_sn_substitute_geometry: FAIL

Skin > Substitute Geometry (SubstituteGeometry, default options): a taller cylinder replaces the skinned one.

- transforms missing in ours: tube2
- mesh tube2Shape missing in ours
- tubeShape history: Maya skinCluster1, polyCylinder1, ours skinCluster1, polyCylinder2
- selection: Maya ['tube2'], ours ['tube']

- note: mel:SubstituteGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Substitute Geometry menu operator (runtime command SubstituteGeometry)

### 1519_ky_next_driven_key: FAIL

Key > Set Driven Key > Go to Next (GoToNextDrivenKey) from driver value 2.

- error in ours: RuntimeError: allset.sdk_go: {'CANCELLED'}
- query out_x: Maya 5, ours not reached
- query out_y: Maya 2, ours not reached
- drv translateX: Maya 5, ours 2
- drv rotate_pivot_wsX: Maya 5, ours 2
- drv world position: Maya (5, 0, 0), ours (2, 0, 0)
- dvn translateY: Maya 2, ours 0.416
- dvn rotate_pivot_wsY: Maya 2, ours 0.416
- dvn world position: Maya (0, 2, 0), ours (0, 0.416, 3.141e-08)
- drvShape: 8 of 8 vertices differ (max 3 cm)
-   vertex 1: Maya (5.5, -0.5, 0.5), ours (2.5, -0.5, 0.5)
-   vertex 3: Maya (5.5, 0.5, 0.5), ours (2.5, 0.5, 0.5)
-   vertex 5: Maya (5.5, 0.5, -0.5), ours (2.5, 0.5, -0.5)
-   vertex 7: Maya (5.5, -0.5, -0.5), ours (2.5, -0.5, -0.5)
-   vertex 0: Maya (4.5, -0.5, 0.5), ours (1.5, -0.5, 0.5)
-   vertex 2: Maya (4.5, 0.5, 0.5), ours (1.5, 0.5, 0.5)
-   vertex 4: Maya (4.5, 0.5, -0.5), ours (1.5, 0.5, -0.5)
-   vertex 6: Maya (4.5, -0.5, -0.5), ours (1.5, -0.5, -0.5)
- dvnShape: 8 of 8 vertices differ (max 1.584 cm)
-   vertex 2: Maya (-0.5, 2.5, 0.5), ours (-0.5, 0.916, 0.5)
-   vertex 3: Maya (0.5, 2.5, 0.5), ours (0.5, 0.916, 0.5)
-   vertex 0: Maya (-0.5, 1.5, 0.5), ours (-0.5, -0.084, 0.5)
-   vertex 1: Maya (0.5, 1.5, 0.5), ours (0.5, -0.084, 0.5)
-   vertex 6: Maya (-0.5, 1.5, -0.5), ours (-0.5, -0.084, -0.5)
-   vertex 7: Maya (0.5, 1.5, -0.5), ours (0.5, -0.084, -0.5)
-   vertex 4: Maya (-0.5, 2.5, -0.5), ours (-0.5, 0.916, -0.5)
-   vertex 5: Maya (0.5, 2.5, -0.5), ours (0.5, 0.916, -0.5)

- note: mel:GoToNextDrivenKey is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Set Driven Key > Go to Next menu operator (runtime command GoToNextDrivenKey)

### 1520_ky_previous_driven_key: FAIL

Key > Set Driven Key > Go to Previous (GoToPreviousDrivenKey) from driver value 7.

- error in ours: RuntimeError: allset.sdk_go: {'CANCELLED'}
- query out_x: Maya 5, ours not reached
- query out_y: Maya 2, ours not reached
- drv translateX: Maya 5, ours 7
- drv rotate_pivot_wsX: Maya 5, ours 7
- drv world position: Maya (5, 0, 0), ours (7, 0, 0)
- dvn translateY: Maya 2, ours 3.84
- dvn rotate_pivot_wsY: Maya 2, ours 3.84
- dvn world position: Maya (0, 2, 0), ours (0, 3.84, 2.899e-07)
- drvShape: 8 of 8 vertices differ (max 2 cm)
-   vertex 0: Maya (4.5, -0.5, 0.5), ours (6.5, -0.5, 0.5)
-   vertex 2: Maya (4.5, 0.5, 0.5), ours (6.5, 0.5, 0.5)
-   vertex 4: Maya (4.5, 0.5, -0.5), ours (6.5, 0.5, -0.5)
-   vertex 6: Maya (4.5, -0.5, -0.5), ours (6.5, -0.5, -0.5)
-   vertex 1: Maya (5.5, -0.5, 0.5), ours (7.5, -0.5, 0.5)
-   vertex 3: Maya (5.5, 0.5, 0.5), ours (7.5, 0.5, 0.5)
-   vertex 5: Maya (5.5, 0.5, -0.5), ours (7.5, 0.5, -0.5)
-   vertex 7: Maya (5.5, -0.5, -0.5), ours (7.5, -0.5, -0.5)
- dvnShape: 8 of 8 vertices differ (max 1.84 cm)
-   vertex 6: Maya (-0.5, 1.5, -0.5), ours (-0.5, 3.34, -0.5)
-   vertex 7: Maya (0.5, 1.5, -0.5), ours (0.5, 3.34, -0.5)
-   vertex 0: Maya (-0.5, 1.5, 0.5), ours (-0.5, 3.34, 0.5)
-   vertex 1: Maya (0.5, 1.5, 0.5), ours (0.5, 3.34, 0.5)
-   vertex 4: Maya (-0.5, 2.5, -0.5), ours (-0.5, 4.34, -0.5)
-   vertex 5: Maya (0.5, 2.5, -0.5), ours (0.5, 4.34, -0.5)
-   vertex 2: Maya (-0.5, 2.5, 0.5), ours (-0.5, 4.34, 0.5)
-   vertex 3: Maya (0.5, 2.5, 0.5), ours (0.5, 4.34, 0.5)

- note: mel:GoToPreviousDrivenKey is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Set Driven Key > Go to Previous menu operator (runtime command GoToPreviousDrivenKey)

### 1521_ky_move_ik_to_fk: FAIL

Key > IK/FK Keys > Move IK to FK (MoveIKtoFK): the handle snapped to the FK chain end.

- error in ours: RuntimeError: setAttr: 'j1.rotateZ' of a joint can't be set by script in Maya Workflow Kit
- query out_h: Maya (-2.7362, 7.5175, 0), ours not reached
- effector1 rotate_pivot_wsX: Maya -2.7362, ours -2.819e-16; rotate_pivot_wsY: Maya 7.5175, ours 8
- effector1 world matrix axes: Maya (0.9397, 0.342, 0, 0, -0.342, 0.9397, 0, 0, 0, 0, 1), ours (1, 1.061e-16, 8.617e-16, 0, 3.852e-16, 1, 7.105e-15, 0, -3.553e-15, 5.96e-08, 1)
- effector1 world position: Maya (-2.7362, 7.5175, 0), ours (-2.819e-16, 8, 7.232e-07)
- ik1 translateX: Maya -2.7362, ours 0; translateY: Maya 7.5175, ours 8
- ik1 rotate_pivot_wsX: Maya -2.7362, ours 0; rotate_pivot_wsY: Maya 7.5175, ours 8
- ik1 world position: Maya (-2.7362, 7.5175, 0), ours (0, 8, 6.636e-07)
- j1 rotateZ: Maya 20, ours 0
- j1 world matrix axes: Maya (0.9397, 0.342, 0, 0, -0.342, 0.9397, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- j2 rotate_pivot_wsX: Maya -1.3681, ours 0; rotate_pivot_wsY: Maya 3.7588, ours 4
- j2 world matrix axes: Maya (0.9397, 0.342, 0, 0, -0.342, 0.9397, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 5.96e-08, 1)
- j2 world position: Maya (-1.3681, 3.7588, 1), ours (0, 4, 1)
- j2 joint world position: Maya (-1.3681, 3.7588, 1), ours (0, 4, 1)
- j3 rotate_pivot_wsX: Maya -2.7362, ours 0; rotate_pivot_wsY: Maya 7.5175, ours 8
- j3 world matrix axes: Maya (0.9397, 0.342, 0, 0, -0.342, 0.9397, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, -2.98e-08, 0, 0, 5.96e-08, 1)
- j3 world position: Maya (-2.7362, 7.5175, 0), ours (0, 8, 6.636e-07)
- j3 joint world position: Maya (-2.7362, 7.5175, 0), ours (0, 8, 6.636e-07)

### 1522_ky_connect_ikfk: FAIL

Key > IK/FK Keys > Connect to IK/FK (ConnectNodeToIKFK): a locator connected to the handle's IK/FK switch.

- query out_conn: Maya ('ctl.ikBlend'), ours None

- note: mel:ConnectNodeToIKFK is not in the kit's cmds shim: run through the harness stand-in the kit's Key > IK > FK Keys > Connect to IK > FK menu operator (runtime command ConnectNodeToIKFK)

### 1523_ky_merge_character_sets: FAIL

Key > Merge Character Sets (MergeCharacterSet): two character sets selected.

- error in ours: ValueError: No object matches name: charA
- query out_chars: Maya ('charB'), ours not reached
- query out_members: Maya ('box.translateX', 'box.translateY'), ours not reached
- selection: Maya ['charB'], ours ['box']

### 1524_ov_bevel_absolute_offset: PASS

Edit Mesh > Bevel, Width Type Distance (polyBevel3 -offsetAsFraction 0 -offset 0.25, 2 segments) on one cube edge.


### 1525_ov_bevel_depth_inward: PASS

Edit Mesh > Bevel, Depth -1 (polyBevel3 -depth -1 -segments 2 -fraction 0.4) on one cube edge.


### 1526_ov_bevel_whole_object: PASS

Edit Mesh > Bevel on the whole object (polyBevel3 -fraction 0.2 -segments 2) on a cube.


### 1527_ov_extrude_thickness: PASS

Edit Mesh > Extrude, Thickness 0.4 (polyExtrudeFacet -thickness 0.4) on the top face.


### 1528_ov_extrude_offset: PASS

Edit Mesh > Extrude, Offset 0.15 (polyExtrudeFacet -offset 0.15) on the top face (inset).


### 1529_ov_extrude_local_scale: PASS

Edit Mesh > Extrude, Local Scale 0.5 and Translate Z 0.5 (polyExtrudeFacet) on two top faces kept together.


### 1530_ov_bridge_div0: PASS

Edit Mesh > Bridge, Divisions 0 (polyBridgeEdge -divisions 0) across an 8-sided cylinder's gap.


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1531_ov_bridge_div2_twist: FAIL

Edit Mesh > Bridge, Divisions 2 and Twist 45 (polyBridgeEdge) across an 8-sided cylinder's gap.

- cylShape: 16 of 48 vertices differ (max 0.9428 cm)
-   vertex 43: Maya (0.2357, 0.3333, 0.7071), ours (-0.7071, 0.3333, 0.7071)
-   vertex 44: Maya (0.6667, 0.3333, 0.3333), ours (4.441e-16, 0.3333, 1)
-   vertex 40: Maya (-0.6667, 0.3333, -0.3333), ours (4.441e-16, 0.3333, -1)
-   vertex 46: Maya (0.3333, 0.3333, -0.6667), ours (1, 0.3333, 2.517e-08)
-   vertex 42: Maya (-0.3333, 0.3333, 0.6667), ours (-1, 0.3333, 2.517e-08)
-   vertex 41: Maya (-0.7071, 0.3333, 0.2357), ours (-0.7071, 0.3333, -0.7071)
-   vertex 47: Maya (-0.2357, 0.3333, -0.7071), ours (0.7071, 0.3333, -0.7071)
-   vertex 45: Maya (0.7071, 0.3333, -0.2357), ours (0.7071, 0.3333, 0.7071)
-   ... 8 more

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1532_ov_bridge_offset1: FAIL

Edit Mesh > Bridge, Bridge Offset 1 (polyBridgeEdge -bridgeOffset 1 -divisions 1) across an 8-sided cylinder's gap.

- cylShape: 8 of 40 vertices differ (max 0.9239 cm)
-   vertex 38: Maya (0.8536, 0, 0.3536), ours (0.5, 3.775e-08, -0.5)
-   vertex 39: Maya (0.8536, 0, -0.3536), ours (0, 5.339e-08, -0.7071)
-   vertex 37: Maya (0.3536, 0, 0.8536), ours (0.7071, 0, 0)
-   vertex 32: Maya (0.3536, 0, -0.8536), ours (-0.5, 3.775e-08, -0.5)
-   vertex 34: Maya (-0.8536, 0, -0.3536), ours (-0.5, -3.775e-08, 0.5)
-   vertex 36: Maya (-0.3536, 0, 0.8536), ours (0.5, -3.775e-08, 0.5)
-   vertex 35: Maya (-0.8536, 0, 0.3536), ours (0, -5.339e-08, 0.7071)
-   vertex 33: Maya (-0.3536, 0, -0.8536), ours (-0.7071, 0, 0)

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1533_ov_smooth_dv3: PASS

Mesh > Smooth, Divisions 3 (polySmooth -dv 3) on a cube.


### 1534_ov_smooth_keep_hard: FAIL

Mesh > Smooth, Keep Hard Edges (polySmooth -keepHardEdge 1) on a cube with one hard edge.

- boxShape: 3 of 26 vertices differ (max 0.3849 cm)
-   vertex 0: Maya (-0.5, -0.5, 0.5), ours (-0.2778, -0.2778, 0.2778)
-   vertex 1: Maya (0.5, -0.5, 0.5), ours (0.2778, -0.2778, 0.2778)
-   vertex 8: Maya (0, -0.5, 0.5), ours (0, -0.375, 0.375)

- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 1535_ov_smooth_no_uvs: PASS

Mesh > Smooth, Smooth UVs off (polySmooth -smoothUVs 0) on a cube.


- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 1536_ov_dupspecial_input_graph: FAIL

Edit > Duplicate Special, Duplicate Input Graph (duplicate -rr -un) on a cube with history.

- error in ours: ValueError: No object matches name: polyCube1
- query out_d: Maya ('box1'), ours not reached
- query out_hist: Maya ('polyCube1', 'polyCube2'), ours not reached
- transforms missing in ours: box1
- mesh box1Shape missing in ours
- boxShape: 8 of 8 vertices differ (max 0.5 cm)
-   vertex 0: Maya (-1, -0.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 1: Maya (1, -0.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 2: Maya (-1, 0.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (1, 0.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 4: Maya (-1, 0.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (1, 0.5, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 6: Maya (-1, -0.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (1, -0.5, -0.5), ours (0.5, -0.5, -0.5)
- selection: Maya ['box1'], ours ['box']

### 1537_ov_dupspecial_input_conn: FAIL

Edit > Duplicate Special, Duplicate Input Connections (duplicate -rr -ic) on a keyed cube.

- query out_conn: Maya ('box_translateX'), ours ('box1_translateX')
- box1Shape history: Maya polyCube1, ours (none)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1538_ov_dupspecial_parent_only: PASS

Edit > Duplicate Special, Parent Only (duplicate -po) on a group with two cubes.


### 1539_ov_freeze_scale_only: PASS

Modify > Freeze Transformations, Scale only (makeIdentity -apply 1 -s 1) on a moved, rotated, scaled cube.


### 1540_ov_freeze_child_of_moved: PASS

Modify > Freeze Transformations, all (makeIdentity -apply 1 -t 1 -r 1 -s 1) on a child of a moved group.


### 1541_ov_freeze_joint_rotate: FAIL

Modify > Freeze Transformations, Rotate (makeIdentity -apply 1 -r 1) on a rotated joint (into joint orient).

- error in ours: RuntimeError: setAttr: 'j1.rotateZ' of a joint can't be set by script in Maya Workflow Kit
- query out_jo: Maya (0, -0, 30), ours not reached
- query out_r: Maya (0, 0, 0), ours not reached
- j1 world matrix axes: Maya (0.866, 0.5, 0, 0, -0.5, 0.866, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- j1 jointOrient: Maya (0, -0, 30), ours (0, 0, 0)
- j2 rotate_pivot_wsX: Maya -1.5, ours 0; rotate_pivot_wsY: Maya 2.5981, ours 3
- j2 world matrix axes: Maya (0.866, 0.5, 0, 0, -0.5, 0.866, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- j2 world position: Maya (-1.5, 2.5981, 0), ours (0, 3, 2.265e-07)
- j2 joint world position: Maya (-1.5, 2.5981, 0), ours (0, 3, 2.265e-07)

### 1542_ov_group_world: PASS

Edit > Group, Group Under World (group -world) on a child of a moved group.


### 1543_ov_group_under_parent: PASS

Edit > Group, Group Under Parent (group -p) under a rotated null.


### 1544_ov_parent_multi: PASS

Edit > Parent of three cubes under a scaled one (parent a b c p).


### 1545_ov_parent_world_relative: PASS

Edit > Unparent, Preserve Position off (parent -world -relative) of a child of a moved group.


### 1546_ov_combine_uvsets_none: FAIL

Mesh > Combine, Merge UV Sets: Do not merge (polyUnite -mergeUVSets 0) of two cubes.

- query out_sets: Maya ('map1', 'map11'), ours ('map1')
- combShape UV sets: Maya ['map1', 'map11'], ours ['map1']
- combShape UV count: Maya 14, ours 28
- combShape: UVs differ on 6 of 12 faces
-   face 6: Maya no UVs, ours has
-   face 7: Maya no UVs, ours has
-   face 8: Maya no UVs, ours has
-   face 9: Maya no UVs, ours has
-   face 10: Maya no UVs, ours has
-   face 11: Maya no UVs, ours has

### 1547_ov_combine_center_pivot: PASS

Mesh > Combine, Pivot Location Center (polyUnite -centerPivot) of two moved cubes.


### 1548_ov_combine_object_pivot: FAIL

Mesh > Combine, Pivot Location Last Object (polyUnite -objectPivot) of two moved cubes.

- query out_rp: Maya (4, 0, 0), ours (1, 1, -0)
- comb rotate_pivot_wsX: Maya 4, ours 1; rotate_pivot_wsY: Maya 0, ours 1

### 1549_ov_separate_no_history: FAIL

Mesh > Separate without history (polySeparate -ch 0) of three combined cubes.

- polySurfaceShape1 history: Maya (none), ours polyCube1

### 1550_ov_separate_three: PASS

Mesh > Separate (polySeparate) of three combined spheres with history: part names and hierarchy.


### 1551_ov_mirror_negative_x: FAIL

Mesh > Mirror, Direction negative (polyMirrorFace -axis 0 -axisDirection 0) on a moved cube.

- query out_counts: Maya {'vertex': 16, 'face': 12}, ours {'vertex': 12, 'face': 10}
- boxShape vertices: Maya 16, ours 12
- boxShape edges: Maya 24, ours 20
- boxShape faces: Maya 12, ours 10

### 1552_ov_mirror_bridge: FAIL

Mesh > Mirror, Border Bridge (polyMirrorFace -mergeMode 2) on a moved half cube.

- error in ours: RuntimeError: polyMirrorFace: -mergeMode 2 is not supported (0, 1)
- query out_counts: Maya {'vertex': 16, 'face': 12}, ours not reached
- boxShape vertices: Maya 16, ours 8
- boxShape edges: Maya 24, ours 12
- boxShape faces: Maya 12, ours 6
- boxShape history: Maya polyMirror1, polyCube1, ours polyCube1

### 1553_ov_mirror_world_offset: FAIL

Mesh > Mirror, World axis at X = 2 (polyMirrorFace -mirrorAxis 2 -mirrorPosition 2) of a cube.

- query out_counts: Maya {'vertex': 16, 'face': 12}, ours {'vertex': 0, 'face': 0}
- boxShape vertices: Maya 16, ours 0
- boxShape edges: Maya 24, ours 0
- boxShape faces: Maya 12, ours 0
- boxShape bounding box: Maya (-0.5, -0.5, -0.5, 4.5, 0.5, 0.5), ours ()
