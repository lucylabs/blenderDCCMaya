# Maya parity report

Generated 2026-11-25T05:27:25. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-25T05:14:27).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 2000_fi_new_scene | PASS | 0 |  |  |
| 2001_fi_save_scene_as | PASS | 0 |  |  |
| 2002_fi_save_scene | PASS | 0 |  |  |
| 2003_fi_open_scene | PASS | 0 |  |  |
| 2004_fi_set_project | PASS | 0 |  |  |
| 2005_fi_project_window | PASS | 0 |  |  |
| 2006_ed_delete_all_sounds | PASS | 0 |  |  |
| 2007_ed_transfer_attribute_values | PASS | 0 |  |  |
| 2008_mo_evaluate_particles | PASS | 0 |  |  |
| 2009_mo_evaluate_rigidbodies | PASS | 0 |  |  |
| 2010_mo_evaluate_snapshots | PASS | 0 |  |  |
| 2011_mo_evaluate_fluids | PASS | 0 |  |  |
| 2013_mo_position_along_curve | PASS | 0 |  |  |
| 2014_df_hide_intermediate | FAIL | 1 |  |  |
| 2015_df_prune_sculpt | FAIL | 16 | unsupported |  |
| 2016_df_prune_wire | FAIL | 11 | unsupported |  |
| 2017_df_mirror_deformer_weights | PASS | 0 |  |  |
| 2018_df_export_import_weights | PASS | 0 |  |  |
| 2019_df_reset_target_delta | PASS | 0 |  |  |
| 2020_se_mask_vertex | UNVERIFIED | 4 | unsupported |  |
| 2021_se_mask_edge | UNVERIFIED | 4 | unsupported |  |
| 2022_se_mask_face | UNVERIFIED | 4 | unsupported |  |
| 2023_se_mask_uv | UNVERIFIED | 4 | unsupported |  |
| 2024_se_mask_uv_shell | UNVERIFIED | 4 | unsupported |  |
| 2025_se_mask_multi_component | UNVERIFIED | 4 | unsupported |  |
| 2026_se_object_component | UNVERIFIED | 3 | unsupported |  |
| 2028_se_quick_select_set | PASS | 0 |  |  |
| 2029_uv_select_all | PASS | 0 |  |  |
| 2030_uv_select_clear | PASS | 0 |  |  |
| 2031_uv_select_inverse | PASS | 0 |  |  |
| 2032_ge_change_curve_color | PASS | 0 |  |  |
| 2033_ge_remove_curve_color | PASS | 0 |  |  |
| 2034_ge_select_curve_nodes | FAIL | 4 |  |  |
| 2035_vi_bm_next_bookmark | PASS | 0 |  |  |
| 2036_vi_bm_previous_bookmark | PASS | 0 |  |  |
| 2037_vi_bm_frame_bookmark | UNVERIFIED | 1 |  |  |
| 2038_vi_bm_frame_next_bookmark | PASS | 0 |  |  |
| 2039_vi_bm_frame_previous_bookmark | PASS | 0 |  |  |
| 2040_vi_bm_quick_create | UNVERIFIED | 2 |  |  |
| 2043_tx_duplicate | FAIL | 3 | unsupported |  |
| 2044_rn_render_using_mayasoftware | PASS | 0 |  |  |
| 2045_rn_render_using_mayahardware2 | PASS | 0 |  |  |
| 2046_dp_grid_toggle | PASS | 0 |  |  |
| 2047_dp_poly_sizevertex | PASS | 0 |  |  |
| 2048_dp_poly_sizenormal | PASS | 0 |  |  |
| 2049_dp_poly_sizeborder | PASS | 0 |  |  |
| 2050_dp_hud_camera_names | UNVERIFIED | 3 | unsupported |  |
| 2051_dp_hud_current_frame | UNVERIFIED | 3 | unsupported |  |
| 2052_dp_hud_focal_length | UNVERIFIED | 3 | unsupported |  |
| 2053_dp_hud_frame_rate | UNVERIFIED | 3 | unsupported |  |
| 2054_dp_hud_object_details | UNVERIFIED | 3 | unsupported |  |
| 2055_dp_hud_poly_count | UNVERIFIED | 3 | unsupported |  |
| 2056_dp_hud_scene_timecode | UNVERIFIED | 3 | unsupported |  |
| 2057_dp_hud_select_details | UNVERIFIED | 3 | unsupported |  |
| 2058_dp_hud_view_axis | UNVERIFIED | 3 | unsupported |  |
| 2059_dp_hud_viewcube | UNVERIFIED | 3 | unsupported |  |
| 2060_dp_hud_in_view_messages | UNVERIFIED | 3 | unsupported |  |
| 2061_dp_hud_in_view_editors | UNVERIFIED | 3 | unsupported |  |
| 2062_ca_abc_export_all | FAIL | 2 |  |  |
| 2063_ca_abc_export_selection | FAIL | 3 |  |  |
| 2064_ca_abc_import | PASS | 0 |  |  |
| 2065_ca_abc_open | PASS | 0 |  |  |
| 2066_ky_select_character_node | PASS | 0 |  |  |
| 2067_ky_select_character_members | FAIL | 1 |  |  |
| 2068_sh_duplicate_target | FAIL | 4 | unsupported |  |
| 2069_ov13_bevel_segments3 | PASS | 0 |  |  |
| 2070_ov13_bevel_chamfer_off | PASS | 0 |  |  |
| 2071_ov13_bevel_depth_half | FAIL | 1 |  |  |
| 2072_ov13_extrude_divisions3 | PASS | 0 |  |  |
| 2073_ov13_extrude_faces_apart | PASS | 0 |  |  |
| 2074_ov13_extrude_twist_taper | PASS | 0 |  |  |
| 2075_ov13_extrude_edge | PASS | 0 |  |  |
| 2076_ov13_extrude_edge_offset | PASS | 0 |  |  |
| 2077_ov13_extrude_vertex | FAIL | 3 |  |  |
| 2078_ov13_insert_loop_weight | FAIL | 3 |  |  |
| 2079_ov13_insert_loop_multi | FAIL | 2 |  |  |
| 2080_ov13_insert_loop_abs | FAIL | 2 |  |  |
| 2081_ov13_poke_offset | FAIL | 6 |  |  |
| 2082_ov13_wedge_90_4 | FAIL | 1 |  |  |
| 2083_ov13_merge_threshold | FAIL | 5 |  |  |
| 2084_ov13_extract_no_separate | FAIL | 5 |  |  |
| 2085_ov13_duplicate_face_offset | FAIL | 6 |  |  |
| 2086_ov13_quadrangulate_angle | PASS | 0 |  |  |
| 2087_ov13_add_divisions_tri | FAIL | 5 |  |  |
| 2088_ov13_add_divisions_uv | PASS | 0 |  |  |
| 2089_ov13_soften_30 | FAIL | 10 |  |  |
| 2090_ov13_average_vertices_5 | PASS | 0 |  |  |
| 2091_ov13_fill_hole_cyl | PASS | 0 |  |  |
| 2092_ov13_smooth_linear | PASS | 0 |  |  |
| 2093_ov13_smooth_dv2_noborder | PASS | 0 |  |  |
| 2094_ov13_bridge_taper | FAIL | 7 |  |  |
| 2095_ov13_crease_2 | PASS | 0 |  |  |
| 2096_ov13_crease_vertex | PASS | 0 |  |  |
| 2097_ov13_circularize_offset | PASS | 0 |  |  |
| 2098_ov13_triangulate_faces | PASS | 0 |  |  |
| 2099_ov13_reverse_normals_faces | PASS | 0 |  |  |
| 2100_ov13_conform_normals | PASS | 0 |  |  |
| 2101_ov13_collapse_edges | FAIL | 2 |  |  |
| 2102_ov13_delete_edge_vertices | PASS | 0 |  |  |
| 2103_ov13_flip_edge | PASS | 0 |  |  |
| 2104_ov13_spin_edge_back | PASS | 0 |  |  |
| 2105_ov13_separate_extract_offset | FAIL | 13 |  |  |
| 2106_ov13_planar_x | PASS | 0 |  |  |
| 2107_ov13_auto_planes4 | PASS | 0 |  |  |
| 2108_ov13_normalize_uv_noaspect | PASS | 0 |  |  |
| 2109_ov13_flip_uv_v | PASS | 0 |  |  |
| 2110_ov13_cylindrical_cyl | PASS | 0 |  |  |
| 2111_ov13_orient_yzx_zup | PASS | 0 |  |  |
| 2112_ov13_orient_none | PASS | 0 |  |  |
| 2113_ov13_ik_sc_solver | FAIL | 2 |  |  |
| 2114_ov13_mirror_joint_xy_search | FAIL | 4 | adapter |  |
| 2115_ov13_insert_joint_tool | PASS | 0 |  |  |
| 2116_ov13_bind_max2 | PASS | 0 |  |  |
| 2117_ov13_bind_hierarchy | PASS | 0 |  |  |
| 2118_ov13_bind_post_normalize | PASS | 0 |  |  |
| 2119_ov13_mirror_skin_inverse | PASS | 0 |  |  |
| 2120_ov13_copy_skin_closest_comp | PASS | 0 |  |  |
| 2121_ov13_cluster_relative | FAIL | 19 |  |  |
| 2122_ov13_lattice_345 | FAIL | 2 |  |  |
| 2123_ov13_nonlinear_sine | PASS | 0 |  |  |
| 2124_ov13_nonlinear_twist | PASS | 0 |  |  |
| 2125_ov13_nonlinear_squash | PASS | 0 |  |  |
| 2126_ov13_nonlinear_flare | PASS | 0 |  |  |
| 2127_ov13_nonlinear_wave | PASS | 0 |  |  |
| 2128_ov13_nonlinear_bend | PASS | 0 |  |  |
| 2129_ov13_softmod_radius2 | PASS | 0 |  |  |
| 2130_ov13_wire_dropoff3 | PASS | 0 |  |  |
| 2131_ov13_delta_mush_20 | PASS | 0 |  |  |
| 2132_ov13_sculpt_stretch | FAIL | 10 |  |  |
| 2133_ov13_blendshape_world | PASS | 0 |  |  |
| 2134_ov13_tension_default | PASS | 0 |  |  |
| 2135_ov13_parent_mo_skip | FAIL | 16 |  |  |
| 2136_ov13_point_two_offset | FAIL | 13 |  |  |
| 2137_ov13_orient_offset | PASS | 0 |  |  |
| 2138_ov13_aim_objrot_up | FAIL | 12 |  |  |
| 2139_ov13_aim_vector_up | PASS | 0 |  |  |
| 2140_ov13_scale_mo_skipz | PASS | 0 |  |  |
| 2141_ov13_normal_aim_z | PASS | 0 |  |  |
| 2142_ov13_tangent_aim_y | FAIL | 16 |  |  |
| 2143_ov13_pole_vector_weight | PASS | 0 |  |  |
| 2144_ov13_bake_sample2 | PASS | 0 |  |  |
| 2145_ov13_set_breakdown | PASS | 0 |  |  |
| 2146_ov13_snap_keys_mult2 | PASS | 0 |  |  |
| 2147_ov13_scale_keys_value | PASS | 0 |  |  |
| 2148_ov13_insert_key_tangents | PASS | 0 |  |  |

## Details

### 2000_fi_new_scene: PASS

File > New Scene (file -new -force) after making two cubes: an empty scene.


### 2001_fi_save_scene_as: PASS

File > Save Scene As (file -rename, file -save -type mayaAscii): the scene's new short name.


### 2002_fi_save_scene: PASS

File > Save Scene (file -save) of a named scene after a change: no unsaved changes left.


### 2003_fi_open_scene: PASS

File > Open Scene (file -open -force) of a saved scene after File > New: its objects are back.


### 2004_fi_set_project: PASS

File > Set Project (workspace -openWorkspace) on a new project folder: the workspace root.


### 2005_fi_project_window: PASS

File > Project Window (workspace -fileRule) setting the images and scenes folders of the project.


### 2006_ed_delete_all_sounds: PASS

Edit > Delete All by Type > Sounds (DeleteAllSounds) with two audio nodes.


### 2007_ed_transfer_attribute_values: PASS

Edit > Transfer Attribute Values (TransferAttributeValues): from the first selected cube to the second.


### 2008_mo_evaluate_particles: PASS

Modify > Evaluate Nodes > Particles off (DisableParticles), then on again (EnableParticles): node state.


### 2009_mo_evaluate_rigidbodies: PASS

Modify > Evaluate Nodes > Rigid Bodies off (DisableRigidBodies), then on again (EnableRigidBodies): node state.


### 2010_mo_evaluate_snapshots: PASS

Modify > Evaluate Nodes > Snapshots off (DisableSnapshots), then on again (EnableSnapshots): node state.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2011_mo_evaluate_fluids: PASS

Modify > Evaluate Nodes > Fluids off (DisableFluids), then on again (EnableFluids): node state.


### 2013_mo_position_along_curve: PASS

Modify > Snap Align Objects > Position Along Curve (PositionAlongCurve, defaults) of three cubes on a curve.


### 2014_df_hide_intermediate: FAIL

Deform > Hide Intermediate Objects (HideIntermediateObjects) after Display Intermediate Objects.

- query out_io: Maya {'boxShape': False, 'boxShapeOrig': False}, ours {'boxShape': False}

### 2015_df_prune_sculpt: FAIL

Deform > Prune Membership > Sculpt (sculpt -e -prune) on a sphere's sculpt deformer.

- unsupported: sculpt: Invalid flag 'e'
- transforms missing in ours: sc1StretchOrigin
- transforms only in ours: sculpt1StretchOrigin
- sculptor1 translateX: Maya 1.5, ours 3
- sculptor1 rotate_pivot_wsX: Maya 1.5, ours 3
- sculptor1 world position: Maya (1.5, 0, 0), ours (3, 0, 0)
- ballShape: 42 of 42 vertices differ (max 4.5 cm)
-   vertex 19: Maya (3.5, 0, 0), ours (-1, 9.246e-24, -1.225e-16)
-   vertex 11: Maya (2.7, -1.6, 0), ours (-0.866, -0.5, -3.775e-08)
-   vertex 27: Maya (2.7, 1.6, 0), ours (-0.866, 0.5, 3.775e-08)
-   vertex 18: Maya (2.0933, 0, -1.91), ours (-0.7071, 5.339e-08, -0.7071)
-   vertex 20: Maya (2.0933, 0, 1.91), ours (-0.7071, -5.339e-08, 0.7071)
-   vertex 12: Maya (1.8897, -1.2407, 1.5195), ours (-0.6124, -0.5, 0.6124)
-   vertex 26: Maya (1.8897, 1.2407, -1.5195), ours (-0.6124, 0.5, -0.6124)
-   vertex 10: Maya (1.8897, -1.2407, -1.5195), ours (-0.6124, -0.5, -0.6124)
-   ... 34 more

### 2016_df_prune_wire: FAIL

Deform > Prune Membership > Wire (wire -e -prune) on a plane deformed by a wire.

- unsupported: wire: Invalid flag 'prune'
- pShape: 15 of 25 vertices differ (max 0.75 cm)
-   vertex 12: Maya (0, 0.75, 0), ours (0, 0, 0)
-   vertex 7: Maya (0, 0.6667, 1), ours (0, -7.55e-08, 1)
-   vertex 17: Maya (0, 0.6667, -1), ours (0, 7.55e-08, -1)
-   vertex 11: Maya (-1, 0.566, 0), ours (-1, 0, 0)
-   vertex 13: Maya (1, 0.566, 0), ours (1, 0, 0)
-   vertex 6: Maya (-1, 0.5031, 1), ours (-1, -7.55e-08, 1)
-   vertex 8: Maya (1, 0.5031, 1), ours (1, -7.55e-08, 1)
-   vertex 16: Maya (-1, 0.5031, -1), ours (-1, 7.55e-08, -1)
-   ... 7 more

### 2017_df_mirror_deformer_weights: PASS

Deform > Mirror Deformer Weights (copyDeformerWeights -mirrorMode YZ) of a cluster painted on -X.


### 2018_df_export_import_weights: PASS

Deform > Export Weights / Import Weights (deformerWeights -export / -im) of a cluster, weights flooded in between.


### 2019_df_reset_target_delta: PASS

Shape Editor > Shapes > Reset (blendShape -resetTargetDelta) of a blend shape target at weight 1.


### 2020_se_mask_vertex: UNVERIFIED

Select > Components > Vertex (SelectVertexMask) on a selected cube: hilite and component mask.

- unsupported: mel SelectVertexMask
- query out_hl: Maya (), ours not reached
- query out_mode: Maya False, ours not reached
- query out_pv: Maya (None), ours not reached

- note: unverified: the runtime command acts on UI state (component selection mode, no hilite in headless mayapy): record in GUI Maya (gui_record.py)

### 2021_se_mask_edge: UNVERIFIED

Select > Components > Edge (SelectEdgeMask) on a selected cube: hilite and component mask.

- unsupported: mel SelectEdgeMask
- query out_hl: Maya (), ours not reached
- query out_mode: Maya False, ours not reached
- query out_pv: Maya (None), ours not reached

- note: unverified: the runtime command acts on UI state (component selection mode, no hilite in headless mayapy): record in GUI Maya (gui_record.py)

### 2022_se_mask_face: UNVERIFIED

Select > Components > Face (SelectFacetMask) on a selected cube: hilite and component mask.

- unsupported: mel SelectFacetMask
- query out_hl: Maya (), ours not reached
- query out_mode: Maya False, ours not reached
- query out_pv: Maya (None), ours not reached

- note: unverified: the runtime command acts on UI state (component selection mode, no hilite in headless mayapy): record in GUI Maya (gui_record.py)

### 2023_se_mask_uv: UNVERIFIED

Select > Components > UV (SelectUVMask) on a selected cube: hilite and component mask.

- unsupported: mel SelectUVMask
- query out_hl: Maya (), ours not reached
- query out_mode: Maya False, ours not reached
- query out_pv: Maya (None), ours not reached

- note: unverified: the runtime command acts on UI state (component selection mode, no hilite in headless mayapy): record in GUI Maya (gui_record.py)

### 2024_se_mask_uv_shell: UNVERIFIED

Select > Components > UV Shell (SelectMeshUVShell) on a selected cube: hilite and component mask.

- unsupported: mel SelectMeshUVShell
- query out_hl: Maya (), ours not reached
- query out_mode: Maya False, ours not reached
- query out_pv: Maya (None), ours not reached

- note: unverified: the runtime command acts on UI state (component selection mode, no hilite in headless mayapy): record in GUI Maya (gui_record.py)

### 2025_se_mask_multi_component: UNVERIFIED

Select > Components > Multi-Component (SelectMultiComponentMask) on a selected cube: hilite and component mask.

- unsupported: mel SelectMultiComponentMask
- query out_hl: Maya (), ours not reached
- query out_mode: Maya False, ours not reached
- query out_pv: Maya (None), ours not reached

- note: unverified: the runtime command acts on UI state (component selection mode, no hilite in headless mayapy): record in GUI Maya (gui_record.py)

### 2026_se_object_component: UNVERIFIED

Select > Object/Component (SelectToggleMode) on a selected cube, twice.

- unsupported: mel SelectToggleMode
- query out_c: Maya False, ours not reached
- query out_o: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (selection mode, unchanged in headless mayapy): record in GUI Maya (gui_record.py)

### 2028_se_quick_select_set: PASS

Select > Quick Select Sets / Trax Editor > Create > Quick Select Set (sets -text gCharacterSet), then selecting it.


### 2029_uv_select_all: PASS

UV Editor > Select > All (select -r <mesh>.map[*]) after picking three UVs.


### 2030_uv_select_clear: PASS

UV Editor > Select > Clear (select -cl) after picking three UVs.


### 2031_uv_select_inverse: PASS

UV Editor > Select > Inverse (select -tgl <mesh>.map[*]) of three picked UVs.


### 2032_ge_change_curve_color: PASS

Graph Editor > Edit > Change Curve Color (animCurve useCurveColor / curveColor) of a keyed channel.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2033_ge_remove_curve_color: PASS

Graph Editor > Edit > Remove Curve Color (animCurve useCurveColor 0) after Change Curve Color.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2034_ge_select_curve_nodes: FAIL

Graph Editor > Edit > Select Curve Nodes (select the animCurves of the keyed object).

- error in ours: ValueError: No object matches name: box_translateX
- query out_sel: Maya ('box_rotateY', 'box_translateX'), ours not reached
- query out_types: Maya ('animCurveTA', 'animCurveTL'), ours not reached
- selection: Maya ['box_translateX', 'box_rotateY'], ours ['box']

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2035_vi_bm_next_bookmark: PASS

Visualize > Time Slider Bookmarks > Next Bookmark (NextTimeSliderBookmark) from frame 25 with bookmarks 10-20 and 40-60.


### 2036_vi_bm_previous_bookmark: PASS

Visualize > Time Slider Bookmarks > Previous Bookmark (PreviousTimeSliderBookmark) from frame 50 with bookmarks 10-20 and 40-60.


### 2037_vi_bm_frame_bookmark: UNVERIFIED

Visualize > Time Slider Bookmarks > Frame Bookmark (FrameTimeSliderBookmark) from frame 45 with bookmarks 10-20 and 40-60.

- query out_range: Maya (1, 100), ours (40, 60)

- note: unverified: the runtime command acts on UI state (the bookmark under the current time; the range is unchanged in headless mayapy): record in GUI Maya (gui_record.py)

### 2038_vi_bm_frame_next_bookmark: PASS

Visualize > Time Slider Bookmarks > Frame Next Bookmark (FrameNextTimeSliderBookmark) from frame 15 with bookmarks 10-20 and 40-60.


### 2039_vi_bm_frame_previous_bookmark: PASS

Visualize > Time Slider Bookmarks > Frame Previous Bookmark (FramePreviousTimeSliderBookmark) from frame 50 with bookmarks 10-20 and 40-60.


### 2040_vi_bm_quick_create: UNVERIFIED

Visualize > Time Slider Bookmarks > Create (QuickCreateTimeSliderBookmark) over the playback range 5-15.

- query out_r: Maya ((0, 0)), ours ((1, 200))
- selection: Maya ['timeSliderBookmark1'], ours []

- note: unverified: the runtime command acts on UI state (the time slider range; headless mayapy makes a 0-0 bookmark): record in GUI Maya (gui_record.py)

### 2043_tx_duplicate: FAIL

Trax Editor > Edit > Duplicate (clip -copy, clip -paste at frame 30) of the only clip.

- unsupported: clip: Invalid flag 'copy'
- query out_clips: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_x: Maya (1.2123, 4.6741, 9.1978), ours not reached

### 2044_rn_render_using_mayasoftware: PASS

Render > Render Using > Maya Software (defaultRenderGlobals.currentRenderer mayaSoftware).


### 2045_rn_render_using_mayahardware2: PASS

Render > Render Using > Maya Hardware 2.0 (defaultRenderGlobals.currentRenderer mayaHardware2).


### 2046_dp_grid_toggle: PASS

Display > Grid (grid -toggle 0, then 1): the grid visibility.


### 2047_dp_poly_sizevertex: PASS

Display > Polygons > Vertex Size... (polyOptions -sizeVertex 6) on a selected cube.


### 2048_dp_poly_sizenormal: PASS

Display > Polygons > Normals Size... (polyOptions -sizeNormal 0.8) on a selected cube.


### 2049_dp_poly_sizeborder: PASS

Display > Polygons > Edge Width... (polyOptions -sizeBorder 4) on a selected cube.


### 2050_dp_hud_camera_names: UNVERIFIED

Display > Heads Up Display > Camera Names (ToggleCameraNames), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2051_dp_hud_current_frame: UNVERIFIED

Display > Heads Up Display > Current Frame (ToggleCurrentFrame), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2052_dp_hud_focal_length: UNVERIFIED

Display > Heads Up Display > Focal Length (ToggleFocalLength), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2053_dp_hud_frame_rate: UNVERIFIED

Display > Heads Up Display > Frame Rate (ToggleFrameRate), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2054_dp_hud_object_details: UNVERIFIED

Display > Heads Up Display > Object Details (ToggleObjectDetails), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2055_dp_hud_poly_count: UNVERIFIED

Display > Heads Up Display > Poly Count (TogglePolyCount), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2056_dp_hud_scene_timecode: UNVERIFIED

Display > Heads Up Display > Scene Timecode (ToggleSceneTimecode), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2057_dp_hud_select_details: UNVERIFIED

Display > Heads Up Display > Select Details (ToggleSelectDetails), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2058_dp_hud_view_axis: UNVERIFIED

Display > Heads Up Display > View Axis (ToggleViewAxis), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2059_dp_hud_viewcube: UNVERIFIED

Display > Heads Up Display > ViewCube (ToggleViewCube), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2060_dp_hud_in_view_messages: UNVERIFIED

Display > Heads Up Display > In-view Messages (ToggleInViewMessage), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya ('inViewMessageEnable'), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2061_dp_hud_in_view_editors: UNVERIFIED

Display > Heads Up Display > In-View Editors (ToggleInViewEditor), twice: the HUD option variables that change.

- unsupported: optionVar
- query out_back: Maya (), ours not reached
- query out_on: Maya ('inViewEditorVisible'), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2062_ca_abc_export_all: FAIL

Cache > Alembic Cache > Export All to Alembic (AbcExport -frameRange 1 10, all roots), then imported into a new scene.

- query out_roots: Maya ('ball', 'box', 'front1', 'persp1', 'side1', 'top1'), ours ('ball', 'box')
- transforms missing in ours: front1, persp1, side1, top1

### 2063_ca_abc_export_selection: FAIL

Cache > Alembic Cache > Export Selection to Alembic (AbcExport -sl) of the sphere, then imported into a new scene.

- ball shape: Maya None, ours 'ballShape'
- ball shape_type: Maya None, ours 'mesh'
- mesh ballShape only in ours

### 2064_ca_abc_import: PASS

Cache > Alembic Cache > Import Alembic (AbcImport -mode import) into a scene that has a cone.


### 2065_ca_abc_open: PASS

Cache > Alembic Cache > Open Alembic (AbcImport -mode open): a new scene with the file's objects only.


### 2066_ky_select_character_node: PASS

Key / Control > Select Character Set Node (select the character set) after clearing the selection.


### 2067_ky_select_character_members: FAIL

Key / Control > Select Character Set Members (select the set's member objects).

- selection: Maya ['box', 'ball'], ours ['ball', 'box']

### 2068_sh_duplicate_target: FAIL

Shape Editor > Shapes > Duplicate Target (blendShape -duplicateTarget) of target 0.

- unsupported: mel blendShapeDuplicateTarget
- query out_alias: Maya ('tgt', 'weight[0]', 'base1', 'weight[1]'), ours not reached
- query out_idx: Maya (0, 1), ours not reached
- baseShape blend shape weights: Maya (('base1', 1), ('tgt', 0)), ours (('tgt', 0))

### 2069_ov13_bevel_segments3: PASS

Edit Mesh > Bevel (polyBevel3 -segments 3 -fraction 0.3) on one cube edge.


### 2070_ov13_bevel_chamfer_off: PASS

Edit Mesh > Bevel (polyBevel3 -chamfer 0 -segments 2) on one cube edge.


### 2071_ov13_bevel_depth_half: FAIL

Edit Mesh > Bevel (polyBevel3 -segments 3 -depth 0.5) on two cube edges.

- boxShape: same edges, different edge ids (3 of 30 edges)

### 2072_ov13_extrude_divisions3: PASS

Edit Mesh > Extrude (polyExtrudeFacet -divisions 3 -localTranslateZ 1) on the top face.


### 2073_ov13_extrude_faces_apart: PASS

Edit Mesh > Extrude (polyExtrudeFacet -keepFacesTogether 0 -ltz 0.5) on two faces.


### 2074_ov13_extrude_twist_taper: PASS

Edit Mesh > Extrude (polyExtrudeFacet -twist 45 -taper 0.5 -divisions 2 -ltz 1) on the top face.


### 2075_ov13_extrude_edge: PASS

Edit Mesh > Extrude (polyExtrudeEdge -localTranslateZ 1) on a plane border edge.


- note: ls -sl: Maya ['pl', 'pl.e[42]'], ours ['pl']

### 2076_ov13_extrude_edge_offset: PASS

Edit Mesh > Extrude (polyExtrudeEdge -offset 0.1 -divisions 2 -ltz 0.5) on two border edges.


- note: ls -sl: Maya ['pl', 'pl.e[45]', 'pl.e[49]'], ours ['pl']

### 2077_ov13_extrude_vertex: FAIL

Edit Mesh > Extrude (polyExtrudeVertex -width 0.5 -length 1 -divisions 2) on a plane vertex.

- plShape: same shape, different vertex order (4 of 33 vertices; Maya->ours 29->30, 30->29, 31->32, 32->31)
- plShape: same faces, different face ids (18 of 24 faces; Maya->ours 5->17, 6->23, 7->5, 8->6, 9->21, 10->19, 11->7, 12->8, 13->9, 14->10, 15->11, 17->12, 18->22, 19->15, 20->18, 21->13, 22)
- plShape: same edges, different edge ids (17 of 56 edges)

- note: ls -sl: Maya ['pl', 'pl.vtx[12]', 'pl.vtx[25:32]'], ours ['pl']

### 2078_ov13_insert_loop_weight: FAIL

Mesh Tools > Insert Edge Loop (polySplitRing -weight 0.25) on a cube edge ring.

- boxShape vertices: Maya 8, ours 12
- boxShape edges: Maya 12, ours 20
- boxShape faces: Maya 6, ours 10

- note: ls -sl: Maya ['box', 'box.e[0]'], ours ['box']

### 2079_ov13_insert_loop_multi: FAIL

Mesh Tools > Insert Edge Loop (Multiple edge loops: polySplitRing -splitType 2 -divisions 3).

- error in ours: RuntimeError: polySplitRing: -splitType 2 is not supported (the kit uses 1)
- boxShape history: Maya polySplitRing1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.e[0]'], ours ['box']

### 2080_ov13_insert_loop_abs: FAIL

Mesh Tools > Insert Edge Loop (absolute distance: polySplitRing -splitType 0 -weight 0.2 -direction 1).

- error in ours: RuntimeError: polySplitRing: -splitType 0 is not supported (the kit uses 1)
- boxShape history: Maya polySplitRing1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.e[0]'], ours ['box']

### 2081_ov13_poke_offset: FAIL

Edit Mesh > Poke (polyPoke -localTranslateZ 0.5) on the top face.

- error in ours: RuntimeError: polyPoke: -localTranslateZ 0.5 is not supported (the kit uses 0.0)
- boxShape vertices: Maya 9, ours 8
- boxShape edges: Maya 16, ours 12
- boxShape faces: Maya 9, ours 6
- boxShape bounding box: Maya (-0.5, -0.5, -0.5, 0.5, 1, 0.5), ours (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5)
- boxShape history: Maya polyPoke1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.f[1]', 'box.f[6:8]'], ours ['box']

### 2082_ov13_wedge_90_4: FAIL

Edit Mesh > Wedge (polyWedgeFace -wedgeAngle 90 -divisions 4) of the top face around one of its edges.

- boxShape: same edges, different edge ids (12 of 32 edges)

- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 2083_ov13_merge_threshold: FAIL

Edit Mesh > Merge (polyMergeVertex -distance 0.6) on a plane's vertices (1.0 apart: none, then all within the threshold).

- query out_v: Maya 25, ours 8
- plShape vertices: Maya 25, ours 8
- plShape edges: Maya 40, ours 14
- plShape faces: Maya 16, ours 7
- plShape bounding box: Maya (-1, -2.22e-16, -1, 1, 2.22e-16, 1), ours (-0.875, -6.606e-08, -0.8333, 1, 6.291e-08, 0.875)

- note: ls -sl: Maya ['pl', 'pl.vtx[0:24]'], ours ['pl']

### 2084_ov13_extract_no_separate: FAIL

Mesh > Extract (polyChipOff -duplicate 0 -keepFacesTogether 1 -ltz 0.3) without separating.

- error in ours: RuntimeError: polyChipOff: -localTranslateZ 0.3 is not supported (the kit uses 0.0)
- boxShape vertices: Maya 14, ours 8
- boxShape edges: Maya 18, ours 12
- boxShape bounding box: Maya (-0.5, -0.5, -0.8, 0.5, 0.8, 0.5), ours (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5)
- boxShape history: Maya polyChipOff1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.f[1:2]'], ours ['box']

### 2085_ov13_duplicate_face_offset: FAIL

Edit Mesh > Duplicate (polyChipOff -duplicate 1 -ltz 0.5) of the top face.

- error in ours: RuntimeError: polyChipOff: -localTranslateZ 0.5 is not supported (the kit uses 0.0)
- boxShape vertices: Maya 12, ours 8
- boxShape edges: Maya 16, ours 12
- boxShape faces: Maya 7, ours 6
- boxShape bounding box: Maya (-0.5, -0.5, -0.5, 0.5, 1, 0.5), ours (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5)
- boxShape history: Maya polyChipOff1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.f[6]'], ours ['box']

### 2086_ov13_quadrangulate_angle: PASS

Mesh > Quadrangulate (polyQuad -angle 10) of a triangulated cube.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 2087_ov13_add_divisions_tri: FAIL

Edit Mesh > Add Divisions (polySubdivideFacet -divisions 2 -mode 1: triangles) on a cube face.

- error in ours: RuntimeError: polySubdivideFacet: -mode 1 is not supported (the kit uses 0)
- boxShape vertices: Maya 13, ours 8
- boxShape edges: Maya 28, ours 12
- boxShape faces: Maya 17, ours 6
- boxShape history: Maya polySubdFace1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.f[1:12]'], ours ['box']

### 2088_ov13_add_divisions_uv: PASS

Edit Mesh > Add Divisions (polySubdivideFacet -divisionsU 2 -divisionsV 3, linear) on a cube face.


- note: ls -sl: Maya ['box', 'box.f[1]', 'box.f[6:10]'], ours ['box']

### 2089_ov13_soften_30: FAIL

Mesh Display > Soften/Harden Edges (polySoftEdge -angle 30) on a 8x6 sphere: face-corner normals.

- ballShape: vertex normals differ on 32 of 48 faces
-   face 0 normals: Maya ((0.2811, -0.6786, -0.6786), (0.2811, -0.6786, -0.6786), (0.3495, -0.4075, -0.8437), (0.3495, -0.4075, -0.8437)), ours ((0.2811, -0.6786, -0.6786), (0.2811, -0.6786, -0.6786), (0.3426, -0.4457, -0.827), (0.3426, -0.4457, -0.827))
-   face 1 normals: Maya ((-0.2811, -0.6786, -0.6786), (-0.2811, -0.6786, -0.6786), (-0.3495, -0.4075, -0.8437), (-0.3495, -0.4075, -0.8437)), ours ((-0.2811, -0.6786, -0.6786), (-0.2811, -0.6786, -0.6786), (-0.3426, -0.4457, -0.827), (-0.3426, -0.4457, -0.827))
-   face 2 normals: Maya ((-0.6786, -0.6786, -0.2811), (-0.6786, -0.6786, -0.2811), (-0.8437, -0.4075, -0.3495), (-0.8437, -0.4075, -0.3495)), ours ((-0.6786, -0.6786, -0.2811), (-0.6786, -0.6786, -0.2811), (-0.827, -0.4457, -0.3426), (-0.827, -0.4457, -0.3426))
-   face 3 normals: Maya ((-0.6786, -0.6786, 0.2811), (-0.6786, -0.6786, 0.2811), (-0.8437, -0.4075, 0.3495), (-0.8437, -0.4075, 0.3495)), ours ((-0.6786, -0.6786, 0.2811), (-0.6786, -0.6786, 0.2811), (-0.827, -0.4457, 0.3426), (-0.827, -0.4457, 0.3426))
-   face 4 normals: Maya ((-0.2811, -0.6786, 0.6786), (-0.2811, -0.6786, 0.6786), (-0.3495, -0.4075, 0.8437), (-0.3495, -0.4075, 0.8437)), ours ((-0.2811, -0.6786, 0.6786), (-0.2811, -0.6786, 0.6786), (-0.3426, -0.4457, 0.827), (-0.3426, -0.4457, 0.827))
-   face 5 normals: Maya ((0.2811, -0.6786, 0.6786), (0.2811, -0.6786, 0.6786), (0.3495, -0.4075, 0.8437), (0.3495, -0.4075, 0.8437)), ours ((0.2811, -0.6786, 0.6786), (0.2811, -0.6786, 0.6786), (0.3426, -0.4457, 0.827), (0.3426, -0.4457, 0.827))
-   face 6 normals: Maya ((0.6786, -0.6786, 0.2811), (0.6786, -0.6786, 0.2811), (0.8437, -0.4075, 0.3495), (0.8437, -0.4075, 0.3495)), ours ((0.6786, -0.6786, 0.2811), (0.6786, -0.6786, 0.2811), (0.827, -0.4457, 0.3426), (0.827, -0.4457, 0.3426))
-   face 7 normals: Maya ((0.6786, -0.6786, -0.2811), (0.6786, -0.6786, -0.2811), (0.8437, -0.4075, -0.3495), (0.8437, -0.4075, -0.3495)), ours ((0.6786, -0.6786, -0.2811), (0.6786, -0.6786, -0.2811), (0.827, -0.4457, -0.3426), (0.827, -0.4457, -0.3426))
-   ... 24 more

- note: ls -sl: Maya ['ball', 'ball.e[*]'], ours ['ball']

### 2090_ov13_average_vertices_5: PASS

Mesh > Smooth > Average Vertices (polyAverageVertex -iterations 5) on a deformed plane.


- note: ls -sl: Maya ['pl', 'pl.vtx[6:18]'], ours ['pl.vtx[6:18]']

### 2091_ov13_fill_hole_cyl: PASS

Mesh > Fill Hole (polyCloseBorder) of a cylinder without its caps.


- note: ls -sl: Maya ['cyl', 'cyl.e[0:15]'], ours ['cyl']

### 2092_ov13_smooth_linear: PASS

Mesh > Smooth (polySmooth -method 1: linear, -divisions 1) on a cube.


- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 2093_ov13_smooth_dv2_noborder: PASS

Mesh > Smooth (polySmooth -dv 2 -keepBorder 0) on a plane.


### 2094_ov13_bridge_taper: FAIL

Edit Mesh > Bridge (polyBridgeEdge -divisions 3 -taper 0.5) between two cube-face border loops.

- mShape: 6 of 20 vertices differ (max 1.061 cm)
-   vertex 17: Maya (0.25, 2.25, -0.25), ours (-0.5, 2.25, 0.5)
-   vertex 19: Maya (-0.25, 2.25, 0.25), ours (0.5, 2.25, -0.5)
-   vertex 13: Maya (1.49e-08, 1.5, -1.49e-08), ours (-0.5, 1.5, 0.5)
-   vertex 15: Maya (-1.49e-08, 1.5, 1.49e-08), ours (0.5, 1.5, -0.5)
-   vertex 9: Maya (-0.25, 0.75, 0.25), ours (-0.5, 0.75, 0.5)
-   vertex 11: Maya (0.25, 0.75, -0.25), ours (0.5, 0.75, -0.5)

- note: ls -sl: Maya ['m', 'm.e[0:7]'], ours ['m']

### 2095_ov13_crease_2: PASS

Mesh > Smooth Proxy > Crease Tool (polyCrease -value 2) on the cube's top edges.


- note: ls -sl: Maya ['box', 'box.e[1]', 'box.e[4:5]'], ours ['box']

### 2096_ov13_crease_vertex: PASS

Mesh > Smooth Proxy > Crease Tool (polyCrease -vertexValue 3) on two cube vertices.


- note: ls -sl: Maya ['box', 'box.vtx[0:1]'], ours ['box']

### 2097_ov13_circularize_offset: PASS

Edit Mesh > Circularize (polyCircularize -radialOffset 0.2) of a 3x3 plane's middle faces.


- note: ls -sl: Maya ['pl', 'pl.vtx[5:6]', 'pl.vtx[9:10]'], ours ['pl']

### 2098_ov13_triangulate_faces: PASS

Mesh > Triangulate (polyTriangulate) of two cube faces only.


- note: ls -sl: Maya ['box', 'box.f[0:1]', 'box.f[4:5]'], ours ['box']

### 2099_ov13_reverse_normals_faces: PASS

Mesh Display > Reverse (polyNormal -normalMode 0) of two cube faces.


- note: ls -sl: Maya ['box', 'box.f[0:1]'], ours ['box']

### 2100_ov13_conform_normals: PASS

Mesh Display > Conform (polyNormal -normalMode 2) after reversing two faces.


- note: ls -sl: Maya ['box', 'box.f[0:1]'], ours ['box']

### 2101_ov13_collapse_edges: FAIL

Edit Mesh > Collapse (polyCollapseEdge) of two cube edges.

- plShape: 1 of 23 vertices differ (max 0.25 cm)
-   vertex 2: Maya (0, -1.665e-16, 0.75), ours (0, -7.55e-08, 1)

### 2102_ov13_delete_edge_vertices: PASS

Edit Mesh > Delete Edge/Vertex (polyDelEdge -cleanVertices 1) on a plane's inner edge loop.


- note: ls -sl: Maya ['pl', 'pl.e[1]', 'pl.e[10]', 'pl.e[19]', 'pl.e[28]'], ours ['pl']

### 2103_ov13_flip_edge: PASS

Edit Mesh > Flip (polyFlipEdge) of a triangulated plane's diagonal.


### 2104_ov13_spin_edge_back: PASS

Edit Mesh > Spin Edge Backward (polySpinEdge -offset -1) of a plane's inner edge.


- note: ls -sl: Maya ['pl', 'pl.e[5]'], ours ['pl']

### 2105_ov13_separate_extract_offset: FAIL

Mesh > Extract (polyChipOff -keepFacesTogether 0, separate) of two faces of a cube.

- polySurfaceShape1 vertices: Maya 4, ours 8
- polySurfaceShape1 edges: Maya 4, ours 11
- polySurfaceShape1 faces: Maya 1, ours 4
- polySurfaceShape1 bounding box: Maya (-0.5, -0.5, 0.5, 0.5, 0.5, 0.5), ours (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5)
- polySurfaceShape2: 4 of 4 vertices differ (max 1 cm)
-   vertex 0: Maya (-0.5, 0.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 1: Maya (0.5, 0.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 2: Maya (0.5, 0.5, -0.5), ours (0.5, 0.5, 0.5)
-   vertex 3: Maya (-0.5, 0.5, -0.5), ours (-0.5, 0.5, 0.5)
- polySurfaceShape3 vertices: Maya 8, ours 4
- polySurfaceShape3 edges: Maya 11, ours 4
- polySurfaceShape3 faces: Maya 4, ours 1
- polySurfaceShape3 bounding box: Maya (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5), ours (-0.5, 0.5, -0.5, 0.5, 0.5, 0.5)

### 2106_ov13_planar_x: PASS

UV > Planar (polyPlanarProjection -mapDirection x) on a cube.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 2107_ov13_auto_planes4: PASS

UV > Automatic (polyAutoProjection -planes 4) on a cube.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 2108_ov13_normalize_uv_noaspect: PASS

UV Editor > Modify > Normalize (polyNormalizeUV -normalizeType 1 -preserveAspectRatio 0) of a planar-mapped cube.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 2109_ov13_flip_uv_v: PASS

UV Editor > Modify > Flip (polyFlipUV -flipType 1: vertical) of a plane's UVs.


- note: ls -sl: Maya ['pl', 'pl.f[0:3]'], ours ['pl']

### 2110_ov13_cylindrical_cyl: PASS

UV > Cylindrical (polyCylindricalProjection) on a cylinder.


- note: ls -sl: Maya ['cyl', 'cyl.f[0:7]'], ours ['cyl']

### 2111_ov13_orient_yzx_zup: PASS

Skeleton > Orient Joint (joint -e -oj yzx -sao zup -ch) of a three-joint chain.


### 2112_ov13_orient_none: PASS

Skeleton > Orient Joint (Orient to World: joint -e -oj none -ch) of a three-joint chain.


### 2113_ov13_ik_sc_solver: FAIL

Skeleton > Create IK Handle (ikHandle -solver ikSCsolver) on a three-joint chain, handle moved.

- ik1 rotateX: Maya 0, ours 90; rotateY: Maya -0, ours 18.4349; rotateZ: Maya 0, ours 90
- ik1 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (7.162e-08, 0.9487, -0.3162, 0, -1.271e-07, 0.3162, 0.9487, 0, 1, -2.775e-08, 1.432e-07)

### 2114_ov13_mirror_joint_xy_search: FAIL

Skeleton > Mirror Skeleton (mirrorJoint -mirrorXY -mirrorBehavior -searchReplace L_ R_).

- R_a world matrix axes: Maya (-1, 1.225e-16, 0, 0, -1.225e-16, -1, 0, 0, 0, 0, 1), ours (-0.5774, -0.5774, 0.5774, 0, 0.7887, -0.2113, 0.5774, 0, -0.2113, 0.7887, 0.5774)
- R_a jointOrient: Maya (7.017e-15, -7.017e-15, 180), ours (45, -35.2644, -135)
- R_b translateX: Maya -1, ours -1.7321; translateY: Maya -1, ours -1.937e-07; translateZ: Maya -1, ours -2.98e-08
- R_b world matrix axes: Maya (-1, 1.225e-16, 0, 0, -1.225e-16, -1, 0, 0, 0, 0, 1), ours (-0.5774, -0.5774, 0.5774, 0, 0.7887, -0.2113, 0.5774, 0, -0.2113, 0.7887, 0.5774)

- note: mirrorJoint is not in the kit's cmds shim: run through the harness stand-in allset.mirror_joints (Skeleton > Mirror Joints)

### 2115_ov13_insert_joint_tool: PASS

Skeleton > Insert Joint (insertJoint) between two joints, then moved.


### 2116_ov13_bind_max2: PASS

Skin > Bind Skin (skinCluster -toSelectedBones -maximumInfluences 2 -obeyMaxInfluences -dropoffRate 6).


### 2117_ov13_bind_hierarchy: PASS

Skin > Bind Skin (skinCluster -bindMethod 1: closest in hierarchy).


### 2118_ov13_bind_post_normalize: PASS

Skin > Bind Skin (skinCluster -normalizeWeights 2: post) then one weight set by hand.


### 2119_ov13_mirror_skin_inverse: PASS

Skin > Mirror Skin Weights (copySkinWeights -mirrorMode YZ -mirrorInverse) on a mirrored two-joint rig.


### 2120_ov13_copy_skin_closest_comp: PASS

Skin > Copy Skin Weights (copySkinWeights -noMirror -surfaceAssociation closestComponent) between two bound cylinders.


### 2121_ov13_cluster_relative: FAIL

Deform > Cluster (cluster -relative) on a parented cube, parent then moved.

- error in ours: RuntimeError: cluster: -relative is not supported in Maya Workflow Kit
- transforms missing in ours: cluster1Handle
- box rotate_pivot_wsX: Maya 2, ours 0
- box world position: Maya (2, 0, 0), ours (0, 0, 0)
- grp translateX: Maya 2, ours 0
- grp rotate_pivot_wsX: Maya 2, ours 0
- grp world position: Maya (2, 0, 0), ours (0, 0, 0)
- boxShape: 42 of 42 vertices differ (max 2.236 cm)
-   vertex 5: Maya (3, 0, 1), ours (1, -1, 1)
-   vertex 4: Maya (2, 0, 1), ours (0, -1, 1)
-   vertex 3: Maya (1, 0, 1), ours (-1, -1, 1)
-   vertex 2: Maya (3, -1, 1), ours (1, -2, 1)
-   vertex 1: Maya (2, -1, 1), ours (0, -2, 1)
-   vertex 0: Maya (1, -1, 1), ours (-1, -2, 1)
-   vertex 20: Maya (3, 2, -1), ours (1, 2, -1)
-   vertex 14: Maya (3, 2, 1), ours (1, 2, 1)
-   ... 34 more
- boxShape history: Maya cluster1, polyCube1, ours polyCube1
- selection: Maya ['cluster1Handle'], ours ['grp']

### 2122_ov13_lattice_345: FAIL

Deform > Lattice (lattice -divisions 3 4 5 -ldv 3 3 3 -objectCentered) of a cube, one point moved.

- boxShape: 1 of 42 vertices differ (max 0.0625 cm)
-   vertex 16: Maya (0.25, 2, 0), ours (0.1875, 2, 1.51e-07)

### 2123_ov13_nonlinear_sine: PASS

Deform > Nonlinear > Sine (nonLinear -type sine, amplitude 0.5, wavelength 2) on a subdivided cube.


### 2124_ov13_nonlinear_twist: PASS

Deform > Nonlinear > Twist (nonLinear -type twist, startAngle 0, endAngle 90) on a subdivided cube.


### 2125_ov13_nonlinear_squash: PASS

Deform > Nonlinear > Squash (nonLinear -type squash, factor -0.5) on a subdivided cube.


### 2126_ov13_nonlinear_flare: PASS

Deform > Nonlinear > Flare (nonLinear -type flare, startFlareX 2) on a subdivided cube.


### 2127_ov13_nonlinear_wave: PASS

Deform > Nonlinear > Wave (nonLinear -type wave, amplitude 0.3, wavelength 1) on a subdivided cube.


### 2128_ov13_nonlinear_bend: PASS

Deform > Nonlinear > Bend (nonLinear -type bend, curvature 90, lowBound -0.5, highBound 1) on a subdivided cube.


### 2129_ov13_softmod_radius2: PASS

Deform > Soft Modification (softMod -falloffRadius 2 -falloffCenter 0 2 0) handle moved.


### 2130_ov13_wire_dropoff3: PASS

Deform > Wire (wire -dropoffDistance 0 3) on a plane, curve CV moved.


### 2131_ov13_delta_mush_20: PASS

Deform > Delta Mush (deltaMush -smoothingIterations 20 -smoothingStep 0.8) on a bent cylinder.


### 2132_ov13_sculpt_stretch: FAIL

Deform > Sculpt (sculpt -mode stretch -maxDisplacement 0.5) on a sphere, sculptor moved.

- ballShape: 85 of 86 vertices differ (max 3.25 cm)
-   vertex 41: Maya (2, 0, 0), ours (-1.25, 1.156e-23, -1.531e-16)
-   vertex 29: Maya (1.061, -1.3911, 0), ours (-1.1667, -0.4833, -3.648e-08)
-   vertex 53: Maya (1.061, 1.3911, 0), ours (-1.1667, 0.4833, 3.648e-08)
-   vertex 40: Maya (0.8638, 0, -1.4552), ours (-1.1022, 4.804e-08, -0.6363)
-   vertex 42: Maya (0.8638, 0, 1.4552), ours (-1.1022, -4.804e-08, 0.6363)
-   vertex 30: Maya (0.7467, -0.9439, 1.1394), ours (-1.0274, -0.4914, 0.5932)
-   vertex 52: Maya (0.7467, 0.9439, -1.1394), ours (-1.0274, 0.4914, -0.5932)
-   vertex 28: Maya (0.7467, -0.9439, -1.1394), ours (-1.0274, -0.4914, -0.5932)
-   ... 77 more

### 2133_ov13_blendshape_world: PASS

Deform > Blend Shape (blendShape -origin world) with a moved target at weight 1.


### 2134_ov13_tension_default: PASS

Deform > Tension (tension -smoothingIterations 5) on a skinned bent cylinder.


### 2135_ov13_parent_mo_skip: FAIL

Constrain > Parent (parentConstraint -mo -skipRotate x y) then the target moved and rotated.

- query out_r: Maya (0, 0, 38.1651), ours (-0, 0, 61.0129)
- query out_t: Maya (3.7039, -0.1283, 0.1526), ours (5.3453, 0.7563, 0.0982)
- a translateX: Maya 3.7039, ours 5.3453; translateY: Maya -0.1283, ours 0.7563; translateZ: Maya 0.1526, ours 0.0982
- a rotateZ: Maya 38.1651, ours 61.0129
- a rotate_pivot_wsX: Maya 3.7039, ours 5.3453; rotate_pivot_wsY: Maya -0.1283, ours 0.7563; rotate_pivot_wsZ: Maya 0.1526, ours 0.0982
- a world matrix axes: Maya (0.7862, 0.6179, 0, 0, -0.6179, 0.7862, 0, 0, 0, 0, 1), ours (0.4846, 0.8747, 6.604e-08, 0, -0.8747, 0.4846, -3.891e-08, 0, -6.604e-08, -3.891e-08, 1)
- a world position: Maya (3.7039, -0.1283, 0.1526), ours (5.3453, 0.7563, 0.0982)
- aShape: 8 of 8 vertices differ (max 2.125 cm)
-   vertex 6: Maya (3.6197, -0.8304, -0.3474), ours (5.5404, 0.0767, -0.4018)
-   vertex 0: Maya (3.6197, -0.8304, 0.6526), ours (5.5404, 0.0767, 0.5982)
-   vertex 7: Maya (4.406, -0.2125, -0.3474), ours (6.025, 0.9514, -0.4018)
-   vertex 1: Maya (4.406, -0.2125, 0.6526), ours (6.025, 0.9514, 0.5982)
-   vertex 4: Maya (3.0018, -0.0442, -0.3474), ours (4.6657, 0.5613, -0.4018)
-   vertex 2: Maya (3.0018, -0.0442, 0.6526), ours (4.6657, 0.5613, 0.5982)
-   vertex 3: Maya (3.788, 0.5738, 0.6526), ours (5.1503, 1.436, 0.5982)
-   vertex 5: Maya (3.788, 0.5738, -0.3474), ours (5.1503, 1.436, -0.4018)

### 2136_ov13_point_two_offset: FAIL

Constrain > Point (pointConstraint -offset 1 0 0, two targets, weight 0.25 on the second).

- query out_t: Maya (2.4, 2.4, 1.6), ours (2.2, 2.4, 1.6)
- a translateX: Maya 2.4, ours 2.2
- a rotate_pivot_wsX: Maya 2.4, ours 2.2
- a world position: Maya (2.4, 2.4, 1.6), ours (2.2, 2.4, 1.6)
- aShape: 8 of 8 vertices differ (max 0.2 cm)
-   vertex 5: Maya (2.9, 2.9, 1.1), ours (2.7, 2.9, 1.1)
-   vertex 3: Maya (2.9, 2.9, 2.1), ours (2.7, 2.9, 2.1)
-   vertex 7: Maya (2.9, 1.9, 1.1), ours (2.7, 1.9, 1.1)
-   vertex 1: Maya (2.9, 1.9, 2.1), ours (2.7, 1.9, 2.1)
-   vertex 4: Maya (1.9, 2.9, 1.1), ours (1.7, 2.9, 1.1)
-   vertex 2: Maya (1.9, 2.9, 2.1), ours (1.7, 2.9, 2.1)
-   vertex 6: Maya (1.9, 1.9, 1.1), ours (1.7, 1.9, 1.1)
-   vertex 0: Maya (1.9, 1.9, 2.1), ours (1.7, 1.9, 2.1)

### 2137_ov13_orient_offset: PASS

Constrain > Orient (orientConstraint -offset 0 45 0) to a rotated locator.


### 2138_ov13_aim_objrot_up: FAIL

Constrain > Aim (aimConstraint -aimVector 0 1 0 -upVector 1 0 0 -worldUpType objectrotation -wuo t2).

- query out_r: Maya (164.3704, 7.2525, 144.2872), ours (-53.7288, -109.3596, 18.4349)
- a rotateX: Maya 164.3704, ours 126.2712; rotateY: Maya 7.2525, ours -70.6404; rotateZ: Maya 144.2872, ours -161.565
- a world matrix axes: Maya (-0.8055, 0.5791, -0.1262, 0, 0.5345, 0.8018, 0.2673, 0, 0.256, 0.1478, -0.9553), ours (-0.3145, -0.1048, 0.9435, 0, 0.5345, 0.8018, 0.2673, 0, -0.7845, 0.5883, -0.1961)
- aShape: 8 of 8 vertices differ (max 0.9625 cm)
-   vertex 3: Maya (-0.0075, 0.7643, -0.4071), ours (-0.2822, 0.6427, 0.5073)
-   vertex 6: Maya (0.0075, -0.7643, 0.4071), ours (0.2822, -0.6427, -0.5073)
-   vertex 1: Maya (-0.542, -0.0375, -0.6744), ours (-0.8167, -0.1591, 0.24)
-   vertex 4: Maya (0.542, 0.0375, 0.6744), ours (0.8167, 0.1591, -0.24)
-   vertex 0: Maya (0.2635, -0.6165, -0.5482), ours (-0.5023, -0.0543, -0.7034)
-   vertex 5: Maya (-0.2635, 0.6165, 0.5482), ours (0.5023, 0.0543, 0.7034)
-   vertex 2: Maya (0.798, 0.1853, -0.2809), ours (0.0323, 0.7475, -0.4362)
-   vertex 7: Maya (-0.798, -0.1853, 0.2809), ours (-0.0323, -0.7475, 0.4362)

### 2139_ov13_aim_vector_up: PASS

Constrain > Aim (aimConstraint -worldUpType vector -worldUpVector 1 0 0).


### 2140_ov13_scale_mo_skipz: PASS

Constrain > Scale (scaleConstraint -mo -skip z) to a scaled locator.


### 2141_ov13_normal_aim_z: PASS

Constrain > Normal (normalConstraint -aimVector 0 0 1 -upVector 0 1 0) to a sphere.


### 2142_ov13_tangent_aim_y: FAIL

Constrain > Tangent (tangentConstraint -aimVector 0 1 0) to a curve, with a geometry constraint.

- query out_r: Maya (173.7104, 0, 90), ours (0, 0, 0)
- query out_t: Maya (2.004, 0, 0.9634), ours (0, 0, -0)
- a translateX: Maya 2.004, ours 0; translateZ: Maya 0.9634, ours 0
- a rotateX: Maya 173.7104, ours -0; rotateZ: Maya 90, ours 0
- a rotate_pivot_wsX: Maya 2.004, ours 0; rotate_pivot_wsZ: Maya 0.9634, ours -0
- a world matrix axes: Maya (0, 1, 0, 0, 0.994, -2.22e-16, 0.1096, 0, 0.1096, -1.388e-17, -0.994), ours (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
- a world position: Maya (2.004, 0, 0.9634), ours (0, 0, 0)
- aShape: 8 of 8 vertices differ (max 2.354 cm)
-   vertex 4: Maya (2.0925, -0.1, 1.0738), ours (0, 0, 0)
-   vertex 5: Maya (2.0925, 0.1, 1.0738), ours (0, 0, 0)
-   vertex 2: Maya (2.1144, -0.1, 0.875), ours (0, 0, 0)
-   vertex 3: Maya (2.1144, 0.1, 0.875), ours (0, 0, 0)
-   vertex 6: Maya (1.8937, -0.1, 1.0519), ours (0, 0, 0)
-   vertex 7: Maya (1.8937, 0.1, 1.0519), ours (0, 0, 0)
-   vertex 0: Maya (1.9156, -0.1, 0.8531), ours (0, 0, 0)
-   vertex 1: Maya (1.9156, 0.1, 0.8531), ours (0, 0, 0)

### 2143_ov13_pole_vector_weight: PASS

Constrain > Pole Vector (poleVectorConstraint) on an RP IK chain, locator moved.


### 2144_ov13_bake_sample2: PASS

Key > Bake Simulation (bakeResults -sampleBy 2 -time 1:10) of a constrained cube.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: drv.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2145_ov13_set_breakdown: PASS

Key > Set Breakdown (setKeyframe -breakdown) at frame 5 between two keys.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2146_ov13_snap_keys_mult2: PASS

Graph Editor > Keys > Snap (snapKey -timeMultiple 2) of keys at odd frames.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2147_ov13_scale_keys_value: PASS

Graph Editor > Keys > Scale Keys (scaleKey -valueScale 2 -valuePivot 1).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2148_ov13_insert_key_tangents: PASS

Key > Set Key with Insert (setKeyframe -insert) at frame 7: the curve shape is kept.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
