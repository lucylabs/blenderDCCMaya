# Maya parity report

Generated 2026-11-24T21:24:25. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T21:21:28).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 1000_pb_play_range_end | PASS | 0 | adapter |  |
| 1001_pb_loop_once | FAIL | 2 | unsupported |  |
| 1002_pb_loop_oscillate | FAIL | 2 | unsupported |  |
| 1003_pb_loop_continuous | FAIL | 2 | unsupported |  |
| 1004_pb_speed_free | PASS | 0 |  |  |
| 1005_pb_speed_max_realtime | PASS | 0 |  |  |
| 1006_pb_speed_realtime | PASS | 0 |  |  |
| 1007_pb_range_min_max | FAIL | 1 | adapter |  |
| 1008_cv_bend | PASS | 0 | adapter |  |
| 1009_cv_curl | PASS | 0 | adapter |  |
| 1010_cv_scale_curvature | PASS | 0 | adapter |  |
| 1011_cv_straighten | PASS | 0 | adapter |  |
| 1012_cv_lock_length | FAIL | 6 | adapter |  |
| 1013_cv_unlock_length | PASS | 0 | adapter |  |
| 1014_cv_duplicate_surface_curves | FAIL | 5 | unsupported |  |
| 1015_cv_cv_hardness | FAIL | 4 | unsupported |  |
| 1016_cv_fit_bspline | FAIL | 3 | adapter |  |
| 1017_cv_intersect | FAIL | 2 | unsupported |  |
| 1018_cv_bezier_preset_corner | FAIL | 3 |  |  |
| 1019_cv_bezier_preset_bezier | FAIL | 3 |  |  |
| 1020_cv_bezier_smooth_tangents | FAIL | 3 |  |  |
| 1021_cv_bezier_even_tangents | FAIL | 3 |  |  |
| 1022_sf_duplicate_nurbs_patch | FAIL | 5 | unsupported |  |
| 1023_sf_attach | FAIL | 13 | unsupported |  |
| 1024_sf_detach | FAIL | 7 | unsupported |  |
| 1025_sf_open_close | FAIL | 4 | unsupported |  |
| 1026_sf_bevel_plus | FAIL | 5 | unsupported |  |
| 1027_dp_hide_unselected | FAIL | 5 | adapter |  |
| 1028_dp_hide_all | FAIL | 6 | adapter |  |
| 1029_dp_toggle_show_hide | FAIL | 3 | adapter |  |
| 1030_dp_untemplate | FAIL | 3 | adapter |  |
| 1031_dp_bounding_box | PASS | 0 |  |  |
| 1032_dp_local_rotation_axes | FAIL | 2 |  |  |
| 1033_dp_wireframe_color | FAIL | 3 | unsupported |  |
| 1034_dp_wireframe_color_index | FAIL | 2 | unsupported |  |
| 1035_dp_poly_face_normals | PASS | 0 |  |  |
| 1036_dp_poly_vertex_normals | PASS | 0 |  |  |
| 1037_dp_poly_soft_hard_edges | FAIL | 1 |  |  |
| 1038_dp_poly_standard_edges | PASS | 0 |  |  |
| 1039_dp_poly_hard_edges_color | FAIL | 1 |  |  |
| 1040_dp_poly_texture_border_edges | PASS | 0 |  |  |
| 1041_dp_poly_face_centers | PASS | 0 |  |  |
| 1042_dp_joint_size | FAIL | 2 | unsupported |  |
| 1043_br_taper_ct1_t025 | FAIL | 11 |  | #337 |
| 1044_br_taper_ct1_t05 | FAIL | 11 |  | #337 |
| 1045_br_taper_ct1_t10 | PASS | 0 |  | #337 |
| 1046_br_taper_ct1_t15 | FAIL | 11 |  | #337 |
| 1047_br_taper_ct1_t20 | FAIL | 11 |  | #337 |
| 1048_br_taper_ct2_t025 | FAIL | 11 |  | #337 |
| 1049_br_taper_ct2_t05 | FAIL | 11 |  | #337 |
| 1050_br_taper_ct2_t10 | PASS | 0 |  | #337 |
| 1051_br_taper_ct2_t15 | FAIL | 11 |  | #337 |
| 1052_br_taper_ct2_t20 | FAIL | 11 |  | #337 |
| 830_me_bool_diff_ba | FAIL | 1 |  |  |
| 831_me_unsmooth | FAIL | 10 | adapter |  |
| 832_me_transfer_shading_sets | FAIL | 4 | adapter |  |
| 833_me_smooth_proxy | FAIL | 10 | adapter |  |
| 834_em_detach_vertex | FAIL | 9 | adapter |  |
| 835_em_detach_edge | FAIL | 4 | adapter |  |
| 836_em_merge_to_center | FAIL | 6 | unsupported |  |
| 837_em_average_vertices | FAIL | 1 | adapter |  |
| 838_em_average_vertices_some | FAIL | 1 | adapter |  |
| 839_em_chamfer_vertex | FAIL | 7 | adapter |  |
| 840_em_spin_edge_backward | PASS | 0 |  |  |
| 841_em_duplicate_face | PASS | 0 |  |  |
| 842_em_extract | PASS | 0 |  |  |
| 843_mt_create_polygon | FAIL | 5 | unsupported |  |
| 844_mt_create_polygon_pentagon | FAIL | 5 | unsupported |  |
| 845_mt_target_weld | FAIL | 2 |  |  |
| 846_mt_make_hole | FAIL | 5 | unsupported |  |
| 847_md_average_normals | FAIL | 1 | adapter |  |
| 848_md_conform_normals | PASS | 0 |  |  |
| 849_md_set_to_face | FAIL | 1 | adapter |  |
| 850_md_lock_normals | FAIL | 10 |  |  |
| 851_md_unlock_normals | PASS | 0 |  |  |
| 852_md_soften_harden_30 | PASS | 0 |  |  |
| 853_md_apply_color | FAIL | 4 | unsupported |  |
| 854_md_color_set_create | FAIL | 4 | unsupported |  |
| 855_md_color_set_delete | FAIL | 3 | unsupported |  |
| 856_md_color_set_rename | FAIL | 3 | unsupported |  |
| 857_md_display_colors | FAIL | 3 | unsupported |  |
| 858_uv_auto_seams | FAIL | 2 | adapter |  |
| 859_uv_delete_uvs | FAIL | 7 | adapter |  |
| 860_uv_delete_uvs_all | FAIL | 15 | adapter |  |
| 861_uv_merge_uvs | FAIL | 4 | adapter |  |
| 862_uv_sew_uv_edges | FAIL | 4 | adapter |  |
| 863_uv_cut_uv_edges | PASS | 0 |  |  |
| 864_uv_split_uvs | FAIL | 4 |  |  |
| 865_uv_contour_stretch | FAIL | 14 | adapter |  |
| 866_uv_camera_based | FAIL | 13 | unsupported |  |
| 867_mo_match_translation | PASS | 0 |  |  |
| 868_mo_match_rotation | PASS | 0 |  |  |
| 869_mo_match_scaling | PASS | 0 |  |  |
| 870_mo_match_pivots | PASS | 0 |  |  |
| 871_mo_zero_pivot | FAIL | 4 | unsupported |  |
| 872_mo_reorder_rotation | FAIL | 5 | unsupported |  |
| 873_mo_add_attribute | PASS | 0 |  |  |
| 874_mo_edit_attribute | PASS | 0 |  |  |
| 875_mo_delete_attribute | FAIL | 2 | unsupported |  |
| 876_mo_poly_edges_to_curve | FAIL | 5 | unsupported |  |
| 877_mo_nurbs_to_bezier | FAIL | 4 | unsupported |  |
| 878_mo_geometry_to_bbox | FAIL | 6 | adapter |  |
| 879_ed_delete_history | FAIL | 3 |  |  |
| 880_ed_delete_all_history | FAIL | 1 |  |  |
| 881_ed_delete_nondeformer_history | FAIL | 5 |  |  |
| 882_ed_delete_channels | PASS | 0 |  |  |
| 883_ed_delete_static_channels | PASS | 0 |  |  |
| 884_ed_delete_constraints | FAIL | 1 |  |  |
| 885_ed_delete_motion_paths | FAIL | 15 | unsupported |  |
| 886_ed_delete_all_channels | FAIL | 1 |  |  |
| 887_ed_delete_all_static_channels | FAIL | 1 |  |  |
| 888_ed_delete_all_constraints | FAIL | 2 |  |  |
| 889_ed_delete_all_motion_paths | FAIL | 15 | unsupported |  |
| 890_ed_delete_all_joints | PASS | 0 | adapter |  |
| 891_ed_delete_all_ik_handles | FAIL | 2 | adapter |  |
| 892_ed_delete_all_clusters | PASS | 0 | adapter |  |
| 893_ed_delete_all_lattices | FAIL | 3 | adapter |  |
| 894_ed_delete_all_nonlinears | FAIL | 3 | adapter |  |
| 895_ed_delete_all_wires | PASS | 0 | adapter |  |
| 896_ed_delete_all_cameras | PASS | 0 | adapter |  |
| 897_ed_delete_all_lights | PASS | 0 | adapter |  |
| 898_ed_duplicate_with_transform | FAIL | 28 |  |  |
| 899_ed_unparent | FAIL | 14 |  |  |
| 900_ed_undo_redo | FAIL | 6 | unsupported |  |
| 901_cr_poly_disc | FAIL | 11 | adapter |  |
| 902_cr_poly_disc_quads | FAIL | 5 | adapter |  |
| 903_cr_poly_gear | FAIL | 2 | adapter |  |
| 904_cr_soccer_ball | FAIL | 2 | adapter |  |
| 905_cr_super_ellipse | FAIL | 11 | adapter |  |
| 906_cr_spherical_harmonics | FAIL | 2 | adapter |  |
| 907_cr_ultra_shape | FAIL | 2 | adapter |  |
| 908_cr_area_light | PASS | 0 | adapter |  |
| 909_cr_empty_group | PASS | 0 |  |  |
| 910_cr_set | PASS | 0 |  |  |
| 911_cr_quick_select_set | FAIL | 1 |  |  |
| 912_cr_ep_curve | PASS | 0 |  |  |
| 913_cr_cv_curve | PASS | 0 |  |  |
| 914_cr_bezier_curve | FAIL | 4 |  |  |
| 915_cr_distance_tool | FAIL | 5 | unsupported |  |
| 916_cr_annotation | FAIL | 5 | unsupported |  |
| 917_se_all_by_type_joints | FAIL | 2 | adapter |  |
| 918_se_all_by_type_transforms | FAIL | 2 | adapter |  |
| 919_se_all_by_type_geometry | FAIL | 2 | adapter |  |
| 920_se_all_by_type_nurbs_curves | PASS | 0 | adapter |  |
| 921_se_all_by_type_nurbs_surfaces | PASS | 0 | adapter |  |
| 922_se_all_by_type_polygon_geometry | FAIL | 1 | adapter |  |
| 923_se_all_by_type_cameras | FAIL | 2 | adapter |  |
| 924_se_all_by_type_lights | PASS | 0 | adapter |  |
| 925_se_all_by_type_ik_handles | PASS | 0 | adapter |  |
| 926_se_all_by_type_clusters | FAIL | 1 | adapter |  |
| 927_se_all_by_type_lattices | FAIL | 2 | adapter |  |
| 928_se_all_by_type_wires | FAIL | 3 | adapter |  |
| 929_se_all | PASS | 0 | adapter |  |
| 930_se_deselect_all | PASS | 0 |  |  |
| 931_se_hierarchy | PASS | 0 |  |  |
| 932_se_similar | FAIL | 2 | adapter |  |
| 933_se_grow_along_loop | PASS | 0 | adapter |  |
| 934_se_shrink_along_loop | PASS | 0 | adapter |  |
| 935_se_contiguous_edges | PASS | 0 | adapter |  |
| 936_se_convert_vertices | PASS | 0 | adapter |  |
| 937_se_convert_edges | PASS | 0 | adapter |  |
| 938_se_convert_faces | PASS | 0 | adapter |  |
| 939_se_convert_uvs | FAIL | 1 | adapter |  |
| 940_se_convert_vertex_perimeter | PASS | 0 | adapter |  |
| 941_se_convert_edge_perimeter | PASS | 0 | adapter |  |
| 942_se_convert_face_perimeter | PASS | 0 | adapter |  |
| 943_se_convert_contained_edges | PASS | 0 | adapter |  |
| 944_se_convert_contained_faces | PASS | 0 | adapter |  |
| 945_se_convert_shell | PASS | 0 | adapter |  |
| 946_se_convert_uv_shell | FAIL | 2 |  |  |
| 947_se_convert_uv_shell_border | FAIL | 2 |  |  |
| 948_se_convert_uv_perimeter | FAIL | 1 | adapter |  |
| 949_se_convert_uv_edge_loop | PASS | 0 | adapter |  |
| 950_se_convert_edge_loop | PASS | 0 | adapter |  |
| 951_se_convert_edge_ring | PASS | 0 | adapter |  |
| 952_se_curve_all_cvs | FAIL | 2 | unsupported |  |
| 953_se_curve_first_cv | FAIL | 2 | unsupported |  |
| 954_se_curve_last_cv | FAIL | 2 | unsupported |  |
| 955_se_cv_selection_boundary | FAIL | 2 |  |  |
| 956_se_surface_border | FAIL | 2 | unsupported |  |
| 957_de_nonlinear_flare | FAIL | 15 | unsupported |  |
| 958_de_nonlinear_sine | PASS | 0 |  |  |
| 959_de_nonlinear_squash | PASS | 0 |  |  |
| 960_de_nonlinear_wave | PASS | 0 |  |  |
| 961_de_point_on_curve | FAIL | 8 | unsupported |  |
| 962_sk_insert_joint | FAIL | 6 | unsupported |  |
| 963_sk_remove_joint | PASS | 0 | adapter |  |
| 964_sk_connect_joint | FAIL | 11 | adapter |  |
| 965_sk_connect_joint_parent | FAIL | 5 | adapter |  |
| 966_sk_disconnect_joint | FAIL | 5 | unsupported |  |
| 967_sk_reroot | FAIL | 6 | adapter |  |
| 968_sk_label_sides | FAIL | 2 |  |  |
| 969_sk_label_types | FAIL | 4 |  |  |
| 970_sk_ik_spline | FAIL | 22 |  |  |
| 971_sk_set_preferred_angle | FAIL | 2 | unsupported |  |
| 972_sk_assume_preferred_angle | FAIL | 8 |  |  |
| 973_sk_disable_ik_handle | FAIL | 3 | unsupported |  |
| 974_sk_enable_ik_handle | FAIL | 19 | unsupported |  |
| 975_sn_unbind | PASS | 0 | adapter |  |
| 976_sn_go_to_bind_pose | FAIL | 18 | unsupported |  |
| 977_sn_smooth_weights | FAIL | 11 | adapter |  |
| 978_sn_add_influence | FAIL | 15 | unsupported |  |
| 979_sn_remove_influence | FAIL | 14 | unsupported |  |
| 980_sn_remove_unused_influences | FAIL | 3 | unsupported |  |
| 981_sn_reset_default_weights | FAIL | 12 |  |  |
| 982_sn_normalize_mode_0 | PASS | 0 |  |  |
| 983_sn_normalize_mode_2 | PASS | 0 |  |  |
| 984_sn_normalize_mode_1 | PASS | 0 |  |  |
| 985_sn_normalize_weights | FAIL | 1 |  |  |
| 986_cn_point_on_poly | FAIL | 7 | unsupported |  |
| 987_cn_attach_motion_path | FAIL | 12 |  |  |
| 988_ky_set_key_translate | PASS | 0 |  |  |
| 989_ky_set_key_rotate | PASS | 0 |  |  |
| 990_ky_set_key_scale | PASS | 0 |  |  |
| 991_ky_set_key_animated | PASS | 0 |  |  |
| 992_ky_insert_key_translate | PASS | 0 |  |  |
| 993_ky_insert_key_rotate | PASS | 0 |  |  |
| 994_ky_insert_key_scale | PASS | 0 |  |  |
| 995_pb_next_key | PASS | 0 |  |  |
| 996_pb_prev_key | PASS | 0 |  |  |
| 997_pb_next_frame | PASS | 0 | adapter |  |
| 998_pb_prev_frame | PASS | 0 | adapter |  |
| 999_pb_play_range_start | PASS | 0 | adapter |  |

## Details

### 1000_pb_play_range_end: PASS

Playback > Play Range End (GoToMaxFrame) from frame 7.


- note: mel:GoToMaxFrame is not in the kit's cmds shim: run through the harness stand-in the kit's Playback > Play Range End menu operator (runtime command GoToMaxFrame)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1001_pb_loop_once: FAIL

Playback > Playback Looping > Once (playbackOptions -loop once).

- unsupported: playbackOptions: Invalid flag 'loop'
- query out_loop: Maya 'once', ours not reached

### 1002_pb_loop_oscillate: FAIL

Playback > Playback Looping > Oscillate (playbackOptions -loop oscillate).

- unsupported: playbackOptions: Invalid flag 'loop'
- query out_loop: Maya 'oscillate', ours not reached

### 1003_pb_loop_continuous: FAIL

Playback > Playback Looping > Continuous (playbackOptions -loop continuous).

- unsupported: playbackOptions: Invalid flag 'loop'
- query out_loop: Maya 'continuous', ours not reached

### 1004_pb_speed_free: PASS

Playback > Playback Speed > Play Every Frame, Free (playbackOptions -playbackSpeed 0 -maxPlaybackSpeed 0).


### 1005_pb_speed_max_realtime: PASS

Playback > Playback Speed > Play Every Frame, Max Real-time (playbackOptions -playbackSpeed 0 -maxPlaybackSpeed 1).


### 1006_pb_speed_realtime: PASS

Playback > Playback Speed > Real-time (playbackOptions -playbackSpeed 1 -maxPlaybackSpeed 1).


### 1007_pb_range_min_max: FAIL

Playback > Set Range to > Min/Max (PlaybackRangeMinMax): playback range = animation range.

- query out_range: Maya (1, 20), ours (3, 15)

- note: mel:PlaybackRangeMinMax is not in the kit's cmds shim: run through the harness stand-in the kit's Playback > Set Range to > Min > Max menu operator (runtime command PlaybackRangeMinMax)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1008_cv_bend: PASS

Curves > Bend (BendCurves, default options) on a 5-CV curve: CV positions.


- note: mel:BendCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Bend menu operator (runtime command BendCurves)

### 1009_cv_curl: PASS

Curves > Curl (CurlCurves, default options) on a 5-CV curve: CV positions.


- note: mel:CurlCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Curl menu operator (runtime command CurlCurves)

### 1010_cv_scale_curvature: PASS

Curves > Scale Curvature (ScaleCurvature, default options) on a 5-CV curve: CV positions.


- note: mel:ScaleCurvature is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Scale Curvature menu operator (runtime command ScaleCurvature)

### 1011_cv_straighten: PASS

Curves > Straighten (StraightenCurves, default options) on a 5-CV curve: CV positions.


- note: mel:StraightenCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Straighten menu operator (runtime command StraightenCurves)

### 1012_cv_lock_length: FAIL

Curves > Lock Length (LockCurveLength) then a CV moved: arc length kept.

- query out_len: Maya (8.8022, 9.1637), ours (8.8022, 9.3287)
- curveShape1: 4 of 5 CVs differ (max 0.5924 cm)
-   cv 3: Maya (6, 2, 0), ours (5.4702, 1.7351, 1.31e-07)
-   cv 2: Maya (4, -1, 0), ours (3.7631, -1.4407, -1.088e-07)
-   cv 1: Maya (2, 2, 0), ours (2.1188, 1.7681, 1.335e-07)
-   cv 0: Maya (0, 0, 0), ours (-0.0528, -0.0441, -3.328e-09)

- note: mel:LockCurveLength is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Lock Length menu operator (runtime command LockCurveLength)

### 1013_cv_unlock_length: PASS

Curves > Unlock Length (UnlockCurveLength) after Lock Length, then a CV moved.


- note: mel:LockCurveLength is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Lock Length menu operator (runtime command LockCurveLength)
- note: mel:UnlockCurveLength is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Unlock Length menu operator (runtime command UnlockCurveLength)

### 1014_cv_duplicate_surface_curves: FAIL

Curves > Duplicate Surface Curves (duplicateCurve) of a NURBS plane's isoparm u=0.5.

- unsupported: duplicateCurve
- query out_res: Maya ('duplicatedCurve1', 'curveFromSurfaceIso1'), ours not reached
- transforms missing in ours: duplicatedCurve1
- NURBS duplicatedCurveShape1 (duplicatedCurve1) missing in ours
- selection: Maya ['duplicatedCurve1'], ours ['srf']

### 1015_cv_cv_hardness: FAIL

Curves > CV Hardness (hardenPointCurve, full multiplicity) on CV 2 of a 5-CV curve.

- unsupported: hardenPointCurve
- query out_res: Maya ('crv'), ours not reached
- query out_spans: Maya 2, ours not reached
- selection: Maya [], ours ['crv']

### 1016_cv_fit_bspline: FAIL

Curves > Fit B-spline (fitBspline, tolerance 0.01) on a linear curve.

- query out_res: Maya ('fitBsplineCurve1', 'fitBspline1'), ours None
- fitBsplineCurveShape1 spans: Maya (4), ours (10)
- fitBsplineCurveShape1 cv_counts: Maya (7), ours (13)

- note: fitBspline is not in the kit's cmds shim: run through the harness stand-in allset.curve_fit_bspline (Curves > Fit B-spline)

### 1017_cv_intersect: FAIL

Curves > Intersect (curveIntersect) of two crossing curves: parameters.

- unsupported: curveIntersect
- query out_res: Maya '0.25 0.5 ', ours not reached

### 1018_cv_bezier_preset_corner: FAIL

Curves > Bezier Curves > Anchor Presets > Corner (bezierAnchorPreset -preset 2) on a Bezier anchor.

- error in ours: RuntimeError: select: components of type ['cv'] are not supported
- query out_cvs: Maya ((0, 0, 0), (1, 2, 0), (3, 0, 0), (3, 0, 0), (3, 0, 0), (5, -2, 0), (6, 0, 0)), ours not reached
- bz shape_type: Maya 'bezierCurve', ours 'nurbsCurve'

- note: ls -sl: Maya ['bz.cv[3]'], ours ['bz']

### 1019_cv_bezier_preset_bezier: FAIL

Curves > Bezier Curves > Anchor Presets > Bezier (bezierAnchorPreset -preset 0) on a corner anchor.

- error in ours: RuntimeError: select: components of type ['cv'] are not supported
- query out_cvs: Maya ((0, 0, 0), (1, 2, 0), (3, 0, 0), (3, 0, 0), (3, 0, 0), (5, -2, 0), (6, 0, 0)), ours not reached
- bz shape_type: Maya 'bezierCurve', ours 'nurbsCurve'

- note: ls -sl: Maya ['bz.cv[3]'], ours ['bz']

### 1020_cv_bezier_smooth_tangents: FAIL

Curves > Bezier Curves > Tangent Options > Smooth Anchor Tangents (bezierAnchorState -smooth).

- error in ours: RuntimeError: select: components of type ['cv'] are not supported
- query out_cvs: Maya ((0, 0, 0), (1, 2, 0), (0.7639, 2.2361, 0), (3, 0, 0), (4, -1, 0), (5, -2, 0), (6, 0, 0)), ours not reached
- bz shape_type: Maya 'bezierCurve', ours 'nurbsCurve'

- note: ls -sl: Maya ['bz.cv[3]'], ours ['bz']

### 1021_cv_bezier_even_tangents: FAIL

Curves > Bezier Curves > Tangent Options > Even Anchor Tangents (bezierAnchorState -even).

- error in ours: RuntimeError: select: components of type ['cv'] are not supported
- query out_cvs: Maya ((0, 0, 0), (1, 2, 0), (1.5, 1.5, 0), (3, 0, 0), (4.5, -1.5, 0), (5, -2, 0), (6, 0, 0)), ours not reached
- bz shape_type: Maya 'bezierCurve', ours 'nurbsCurve'

- note: ls -sl: Maya ['bz.cv[3]'], ours ['bz']

### 1022_sf_duplicate_nurbs_patch: FAIL

Surfaces > Duplicate NURBS Patch (duplicateSurface) of one patch of a 2x2 NURBS plane.

- unsupported: duplicateSurface
- query out_res: Maya ('duplicatedSurface1', 'subSurface1'), ours not reached
- transforms missing in ours: duplicatedSurface1
- NURBS duplicatedSurfaceShape1 (duplicatedSurface1) missing in ours
- selection: Maya ['duplicatedSurface1'], ours ['srf']

### 1023_sf_attach: FAIL

Surfaces > Attach (attachSurface, default blend) of two adjacent NURBS planes.

- unsupported: attachSurface
- query out_res: Maya ('a', 'b', 'attachSurface1'), ours not reached
- aShape: U and V swapped (Maya U = our V; compared transposed)
- aShape: 40 of 45 CVs differ (max 4.472 cm)
-   cv 40: Maya (3, -6.123e-17, 1), ours (-1, 7.55e-08, -1)
-   cv 35: Maya (2.6667, -6.123e-17, 1), ours (-1, 7.55e-08, -1)
-   cv 41: Maya (3, -4.082e-17, 0.6667), ours (-0.6667, 7.55e-08, -1)
-   cv 36: Maya (2.6667, -4.082e-17, 0.6667), ours (-0.6667, 7.55e-08, -1)
-   cv 30: Maya (2, -6.123e-17, 1), ours (-1, 7.55e-08, -1)
-   cv 42: Maya (3, -3.399e-33, 5.551e-17), ours (0, 7.55e-08, -1)
-   cv 31: Maya (2, -4.082e-17, 0.6667), ours (-0.6667, 7.55e-08, -1)
-   cv 25: Maya (1.3333, -6.123e-17, 1), ours (-1, 7.55e-08, -1)
-   ... 32 more

### 1024_sf_detach: FAIL

Surfaces > Detach (detachSurface, keep both) at u=0.5 of a NURBS plane.

- unsupported: detachSurface
- query out_res: Maya ('detachedSurface1', 'srf', 'detachSurface1'), ours not reached
- transforms missing in ours: detachedSurface1
- NURBS detachedSurfaceShape1 (detachedSurface1) missing in ours
- srfShape spans: Maya (2, 2), ours (4, 2)
- srfShape cv_counts: Maya (5, 5), ours (7, 5)
- selection: Maya ['detachedSurface1'], ours ['srf']

### 1025_sf_open_close: FAIL

Surfaces > Open/Close (closeSurface, direction U, blend) on an open NURBS cylinder.

- unsupported: closeSurface
- query out_res: Maya ('srf', 'closeSurface1'), ours not reached
- srfShape spans: Maya (7, 2), ours (4, 2)
- srfShape form: Maya ('periodic', 'open'), ours ('open', 'open')

### 1026_sf_bevel_plus: FAIL

Surfaces > Bevel Plus (bevelPlus, default options) on a circle.

- unsupported: bevelPlus
- query out_res: Maya ('bevelPolygon1', 'bevelPlus1'), ours not reached
- transforms missing in ours: bevelPolygon1
- mesh bevelPolygonShape1 missing in ours
- selection: Maya ['bevelPolygon1'], ours ['ring']

### 1027_dp_hide_unselected: FAIL

Display > Hide > Hide Unselected Objects with the cube and the curve selected.

- query out_vis: Maya {'ball': False, 'box': True, 'camera1': False, 'cluHandle': False, 'crv': True, 'ja': False, 'jb': True, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'srf': False}, ours {'ball': False, 'box': True, 'camera1': False, 'cluHandle': False, 'crv': True, 'ja': True, 'jb': True, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'srf': False}
- ja visibility: Maya False, ours True
- latLattice shape: Maya 'latLatticeShape', ours 'ffd1LatticeShape'
- ballShape history: Maya lat, polySphere1, ours ffd1, latBase, polySphere1
- boxShape history: Maya cluHandleCluster, polyCube1, ours clu, polyCube1

- note: mel:HideUnselectedObjects is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Unselected Objects menu operator (runtime command HideUnselectedObjects)

### 1028_dp_hide_all: FAIL

Display > Hide > All (HideAll) in a mixed scene.

- query out_vis: Maya {'ball': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'ja': False, 'jb': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'srf': False}, ours {'ball': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'ja': True, 'jb': True, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'srf': False}
- ja visibility: Maya False, ours True
- jb visibility: Maya False, ours True
- latLattice shape: Maya 'latLatticeShape', ours 'ffd1LatticeShape'
- ballShape history: Maya lat, polySphere1, ours ffd1, latBase, polySphere1
- boxShape history: Maya cluHandleCluster, polyCube1, ours clu, polyCube1

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)

### 1029_dp_toggle_show_hide: FAIL

Display > Toggle Show/Hide (ToggleVisibilityAndKeepSelection) on a hidden and a shown cube.

- query out_vis: Maya (False, True), ours (False, False)
- boxB visibility: Maya True, ours False
- selection: Maya ['boxA', 'boxB'], ours []

- note: mel:ToggleVisibilityAndKeepSelection is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Toggle Show > Hide menu operator (runtime command ToggleVisibilityAndKeepSelection)

### 1030_dp_untemplate: FAIL

Display > Object Display > Untemplate (toggle -state off -template) via UntemplateObject.

- error in ours: IndexError: list index out of range
- query out_off: Maya False, ours not reached
- selection: Maya ['boxA'], ours []

- note: mel:TemplateObject is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Object Display > Template menu operator (runtime command TemplateObject)
- note: mel:UntemplateObject is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Object Display > Untemplate menu operator (runtime command UntemplateObject)

### 1031_dp_bounding_box: PASS

Display > Object Display > Bounding Box / No Bounding Box (toggle -boundingBox -state).


### 1032_dp_local_rotation_axes: FAIL

Display > Transform Display > Local Rotation Axes (toggle -localAxis) on a cube and a joint.

- error in ours: ValueError: No object matches name: j
- query out_la: Maya (True, True), ours not reached

### 1033_dp_wireframe_color: FAIL

Display > Wireframe Color (color -rgbColor 1 0 0) on a cube: drawing override colour.

- unsupported: color
- query out_on: Maya 2, ours not reached
- query out_rgb: Maya (1, 0, 0), ours not reached

### 1034_dp_wireframe_color_index: FAIL

Display > Wireframe Color (color -userDefined 3) on a cube: user colour index.

- unsupported: color
- query out_ud: Maya (1, 2), ours not reached

### 1035_dp_poly_face_normals: PASS

Display > Polygons > Face Normals (polyOptions displayNormal=True, facet=True): shape attribute displayNormal.


### 1036_dp_poly_vertex_normals: PASS

Display > Polygons > Vertex Normals (polyOptions displayNormal=True, point=True): shape attribute normalType.


### 1037_dp_poly_soft_hard_edges: FAIL

Display > Polygons > Soft/Hard Edges (polyOptions softEdge=True): shape attribute displayEdges.

- query out_attr: Maya 1, ours 0

### 1038_dp_poly_standard_edges: PASS

Display > Polygons > Standard Edges (polyOptions allEdges=True): shape attribute displayEdges.


### 1039_dp_poly_hard_edges_color: FAIL

Display > Polygons > Hard Edges (color) (polyOptions hardEdge=True): shape attribute displayEdges.

- query out_attr: Maya 3, ours 0

### 1040_dp_poly_texture_border_edges: PASS

Display > Polygons > Texture Border Edges (polyOptions displayMapBorder=True): shape attribute displayMapBorders.


### 1041_dp_poly_face_centers: PASS

Display > Polygons > Face Centers (polyOptions displayCenter=True): shape attribute displayCenter.


### 1042_dp_joint_size: FAIL

Display > Animation > Joint Size (jointDisplayScale 2).

- unsupported: jointDisplayScale
- query out_scale: Maya 2, ours not reached

### 1043_br_taper_ct1_t025: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 0.25 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601)
- cylShape: 32 of 64 vertices differ (max 0.108 cm)
-   vertex 41: Maya (-0.1344, -0.1587, -0.1344), ours (-0.2107, -0.1587, -0.2107)
-   vertex 49: Maya (-0.1344, 0.1587, -0.1344), ours (-0.2107, 0.1587, -0.2107)
-   vertex 42: Maya (-0.19, -0.1587, 2.414e-08), ours (-0.298, -0.1587, -1.198e-08)
-   vertex 51: Maya (-0.1344, 0.1587, 0.1344), ours (-0.2107, 0.1587, 0.2107)
-   vertex 48: Maya (4.828e-08, 0.1587, -0.19), ours (-5.23e-09, 0.1587, -0.298)
-   vertex 50: Maya (-0.19, 0.1587, 2.414e-08), ours (-0.298, 0.1587, 1.198e-08)
-   vertex 43: Maya (-0.1344, -0.1587, 0.1344), ours (-0.2107, -0.1587, 0.2107)
-   vertex 40: Maya (4.828e-08, -0.1587, -0.19), ours (-5.23e-09, -0.1587, -0.298)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1044_br_taper_ct1_t05: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 0.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716)
- cylShape: 32 of 64 vertices differ (max 0.09467 cm)
-   vertex 42: Maya (-0.4333, -0.1587, 1.689e-08), ours (-0.528, -0.1587, -1.198e-08)
-   vertex 50: Maya (-0.4333, 0.1587, 1.689e-08), ours (-0.528, 0.1587, 1.198e-08)
-   vertex 48: Maya (3.378e-08, 0.1587, -0.4333), ours (-3.517e-09, 0.1587, -0.528)
-   vertex 40: Maya (3.378e-08, -0.1587, -0.4333), ours (-3.517e-09, -0.1587, -0.528)
-   vertex 44: Maya (3.378e-08, -0.1587, 0.4333), ours (-3.517e-09, -0.1587, 0.528)
-   vertex 52: Maya (3.378e-08, 0.1587, 0.4333), ours (-3.517e-09, 0.1587, 0.528)
-   vertex 49: Maya (-0.3064, 0.1587, -0.3064), ours (-0.3734, 0.1587, -0.3734)
-   vertex 51: Maya (-0.3064, 0.1587, 0.3064), ours (-0.3734, 0.1587, 0.3734)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1045_br_taper_ct1_t10: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 1.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1046_br_taper_ct1_t15: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 1.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356)
- cylShape: 32 of 64 vertices differ (max 0.132 cm)
-   vertex 45: Maya (1.1455, -0.1587, 1.1455), ours (1.0522, -0.1587, 1.0522)
-   vertex 53: Maya (1.1455, 0.1587, 1.1455), ours (1.0522, 0.1587, 1.0522)
-   vertex 54: Maya (1.62, 0.1587, -1.848e-08), ours (1.488, 0.1587, 1.198e-08)
-   vertex 46: Maya (1.62, -0.1587, -1.848e-08), ours (1.488, -0.1587, -1.198e-08)
-   vertex 43: Maya (-1.1455, -0.1587, 1.1455), ours (-1.0522, -0.1587, 1.0522)
-   vertex 49: Maya (-1.1455, 0.1587, -1.1455), ours (-1.0522, 0.1587, -1.0522)
-   vertex 55: Maya (1.1455, 0.1587, -1.1455), ours (1.0522, 0.1587, -1.0522)
-   vertex 41: Maya (-1.1455, -0.1587, -1.1455), ours (-1.0522, -0.1587, -1.0522)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1047_br_taper_ct1_t20: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 2.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2, 2, 2, 2, 2, 2, 2, 2), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784)
- cylShape: 32 of 64 vertices differ (max 0.2747 cm)
-   vertex 54: Maya (2.2667, 0.1587, -3.775e-08), ours (1.992, 0.1587, 1.198e-08)
-   vertex 46: Maya (2.2667, -0.1587, -3.775e-08), ours (1.992, -0.1587, -1.198e-08)
-   vertex 43: Maya (-1.6028, -0.1587, 1.6028), ours (-1.4086, -0.1587, 1.4086)
-   vertex 45: Maya (1.6028, -0.1587, 1.6028), ours (1.4086, -0.1587, 1.4086)
-   vertex 49: Maya (-1.6028, 0.1587, -1.6028), ours (-1.4086, 0.1587, -1.4086)
-   vertex 55: Maya (1.6028, 0.1587, -1.6028), ours (1.4086, 0.1587, -1.4086)
-   vertex 41: Maya (-1.6028, -0.1587, -1.6028), ours (-1.4086, -0.1587, -1.4086)
-   vertex 47: Maya (1.6028, -0.1587, -1.6028), ours (1.4086, -0.1587, -1.4086)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1048_br_taper_ct2_t025: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 0.25 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125, 0.5125), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.298, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601, 0.601)
- cylShape: 32 of 64 vertices differ (max 0.108 cm)
-   vertex 41: Maya (-0.1344, -0.1587, -0.1344), ours (-0.2107, -0.1587, -0.2107)
-   vertex 49: Maya (-0.1344, 0.1587, -0.1344), ours (-0.2107, 0.1587, -0.2107)
-   vertex 42: Maya (-0.19, -0.1587, 2.414e-08), ours (-0.298, -0.1587, -1.198e-08)
-   vertex 51: Maya (-0.1344, 0.1587, 0.1344), ours (-0.2107, 0.1587, 0.2107)
-   vertex 48: Maya (4.828e-08, 0.1587, -0.19), ours (-5.23e-09, 0.1587, -0.298)
-   vertex 50: Maya (-0.19, 0.1587, 2.414e-08), ours (-0.298, 0.1587, 1.198e-08)
-   vertex 43: Maya (-0.1344, -0.1587, 0.1344), ours (-0.2107, -0.1587, 0.2107)
-   vertex 40: Maya (4.828e-08, -0.1587, -0.19), ours (-5.23e-09, -0.1587, -0.298)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 1049_br_taper_ct2_t05: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 0.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.4333, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.528, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716, 0.716)
- cylShape: 32 of 64 vertices differ (max 0.09467 cm)
-   vertex 42: Maya (-0.4333, -0.1587, 1.689e-08), ours (-0.528, -0.1587, -1.198e-08)
-   vertex 50: Maya (-0.4333, 0.1587, 1.689e-08), ours (-0.528, 0.1587, 1.198e-08)
-   vertex 40: Maya (3.378e-08, -0.1587, -0.4333), ours (-3.517e-09, -0.1587, -0.528)
-   vertex 48: Maya (3.378e-08, 0.1587, -0.4333), ours (-3.517e-09, 0.1587, -0.528)
-   vertex 52: Maya (3.378e-08, 0.1587, 0.4333), ours (-3.517e-09, 0.1587, 0.528)
-   vertex 44: Maya (3.378e-08, -0.1587, 0.4333), ours (-3.517e-09, -0.1587, 0.528)
-   vertex 51: Maya (-0.3064, 0.1587, 0.3064), ours (-0.3734, 0.1587, 0.3734)
-   vertex 49: Maya (-0.3064, 0.1587, -0.3064), ours (-0.3734, 0.1587, -0.3734)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 1050_br_taper_ct2_t10: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 1.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 1051_br_taper_ct2_t15: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 1.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.62, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45, 1.45), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.488, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356, 1.356)
- cylShape: 32 of 64 vertices differ (max 0.132 cm)
-   vertex 53: Maya (1.1455, 0.1587, 1.1455), ours (1.0522, 0.1587, 1.0522)
-   vertex 45: Maya (1.1455, -0.1587, 1.1455), ours (1.0522, -0.1587, 1.0522)
-   vertex 54: Maya (1.62, 0.1587, -1.848e-08), ours (1.488, 0.1587, 1.198e-08)
-   vertex 46: Maya (1.62, -0.1587, -1.848e-08), ours (1.488, -0.1587, -1.198e-08)
-   vertex 41: Maya (-1.1455, -0.1587, -1.1455), ours (-1.0522, -0.1587, -1.0522)
-   vertex 47: Maya (1.1455, -0.1587, -1.1455), ours (1.0522, -0.1587, -1.0522)
-   vertex 51: Maya (-1.1455, 0.1587, 1.1455), ours (-1.0522, 0.1587, 1.0522)
-   vertex 43: Maya (-1.1455, -0.1587, 1.1455), ours (-1.0522, -0.1587, 1.0522)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 1052_br_taper_ct2_t20: FAIL

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 2.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337

- query out_radii: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2.2667, 2, 2, 2, 2, 2, 2, 2, 2), ours (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.992, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784, 1.784)
- cylShape: 32 of 64 vertices differ (max 0.2747 cm)
-   vertex 54: Maya (2.2667, 0.1587, -3.775e-08), ours (1.992, 0.1587, 1.198e-08)
-   vertex 46: Maya (2.2667, -0.1587, -3.775e-08), ours (1.992, -0.1587, -1.198e-08)
-   vertex 41: Maya (-1.6028, -0.1587, -1.6028), ours (-1.4086, -0.1587, -1.4086)
-   vertex 47: Maya (1.6028, -0.1587, -1.6028), ours (1.4086, -0.1587, -1.4086)
-   vertex 51: Maya (-1.6028, 0.1587, 1.6028), ours (-1.4086, 0.1587, 1.4086)
-   vertex 53: Maya (1.6028, 0.1587, 1.6028), ours (1.4086, 0.1587, 1.4086)
-   vertex 43: Maya (-1.6028, -0.1587, 1.6028), ours (-1.4086, -0.1587, 1.4086)
-   vertex 45: Maya (1.6028, -0.1587, 1.6028), ours (1.4086, -0.1587, 1.4086)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 830_me_bool_diff_ba: FAIL

Mesh > Booleans > Difference (B - A): polyCBoolOp difference with the second-selected mesh first.

- boolBAShape: same faces, different face ids (6 of 6 faces; Maya->ours 0->3, 1->2, 2->5, 3->4, 4->0, 5->1)

### 831_me_unsmooth: FAIL

Mesh > Unsmooth (polyUnsmooth -divisionLevels 1) on a cube smoothed once: back to 8 vertices.

- boxShape: same faces, different face ids (5 of 6 faces; Maya->ours 0->2, 1->3, 2->5, 3->0, 5->1)
- boxShape: same edges, different edge ids (12 of 12 edges)
- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.33, 0), (0.33, 0.25), (0, 0.25), (0, 0)), ours ((0.33, 0), (0.33, 0.25), (0.33, 0.5), (0.33, 0.75))
-   face 1 UVs: Maya ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75)), ours ((0.33, 0.5), (1, 0.25), (0.6633, 0.75), (0, 0))
-   face 2 UVs: Maya ((0.6633, 0.75), (0.6633, 1), (0.33, 1), (0.33, 0.75)), ours ((1, 0), (0.6633, 0), (0.33, 0), (0.33, 0.75))
-   face 3 UVs: Maya ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25)), ours ((0.33, 1), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 4 UVs: Maya ((0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5), (0.33, 0.25)), ours ((0.6633, 0.25), (0.6633, 0.5), (0, 0.25), (0.33, 0.25))
-   face 5 UVs: Maya ((0.6633, 0.25), (0.6633, 0), (1, 0), (1, 0.25)), ours ((0.6633, 0.25), (0.6633, 1), (0.6633, 0.75), (0.6633, 0.5))
- boxShape history: Maya polyUnsmooth1, polySmoothFace1, polyCube1, ours polySmoothFace1, polyCube1

- note: polyUnsmooth is not in the kit's cmds shim: run through the harness stand-in mesh.unsubdivide in edit mode, all selected (Mesh > Unsmooth)

### 832_me_transfer_shading_sets: FAIL

Mesh > Transfer Shading Sets (default options) from a red-shaded cube to a sphere.

- error in ours: RuntimeError: sets: No object set matches name: redSG
- query out_members: Maya ('dst.f[0:399]', 'srcShape'), ours not reached
- dstShape material differs on 400 of 400 faces (face 0: Maya red, ours openPBR_shader1)
- srcShape material differs on 6 of 6 faces (face 0: Maya red, ours openPBR_shader1)

- note: mel:TransferShadingSets is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Transfer Shading Sets menu operator (runtime command TransferShadingSets)

### 833_me_smooth_proxy: FAIL

Mesh > Smooth Proxy > Subdiv Proxy (default options) on a cube: proxy group and smoothed mesh.

- query out_sel: Maya ('boxShape'), ours ('box')
- transforms missing in ours: box1, boxSmoothProxyGroup
- box parent: Maya 'boxSmoothProxyGroup', ours None
- mesh box1Shape missing in ours
- boxShape vertices: Maya 8, ours 26
- boxShape edges: Maya 12, ours 48
- boxShape faces: Maya 6, ours 24
- boxShape bounding box: Maya (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5), ours (-0.4198, -0.4198, -0.4198, 0.4198, 0.4198, 0.4198)
- boxShape history: Maya polyCube1, ours polySmoothFace1, polyCube1
- selection: Maya ['box', 'box1'], ours ['box']

- note: mel:SmoothProxy is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Smooth Proxy > Subdiv Proxy menu operator (runtime command SmoothProxy)

### 834_em_detach_vertex: FAIL

Edit Mesh > Detach on one vertex of a 2x2x2 cube (polySplitVert): 4 new vertices.

- error in ours: IndexError: bpy_prop_collection[index]: index 0 out of range, size 0
- query out_v: Maya 29, ours not reached
- boxShape: 4 faces differ in their vertices
-   face 0: Maya [0, 1, 27, 3], ours [0, 1, 26, 3]
-   face 1: Maya [1, 2, 5, 28], ours [1, 2, 5, 27]
-   face 2: Maya [3, 4, 7, 6], ours [3, 28, 7, 6]
-   face 3: Maya [26, 5, 8, 7], ours [4, 5, 8, 7]
- boxShape: edges differ (different topology)
- boxShape history: Maya polySplitVert1, polyCube1, ours (none)

- note: mel:DetachComponent is not in the kit's cmds shim: run through the harness stand-in the kit's Edit Mesh > Detach menu operator (runtime command DetachComponent)
- note: ls -sl: Maya ['box.vtx[4]', 'box.vtx[26:28]'], ours ['box.vtx[4]']

### 835_em_detach_edge: FAIL

Edit Mesh > Detach on one edge of a 2x2x2 cube (polySplitEdge).

- error in ours: IndexError: bpy_prop_collection[index]: index 0 out of range, size 0
- query out_v: Maya {'vertex': 26, 'edge': 48}, ours not reached
- boxShape UV count: Maya 40, ours 39
- boxShape history: Maya polySplitEdge1, polyCube1, ours polyCube1

- note: mel:DetachComponent is not in the kit's cmds shim: run through the harness stand-in the kit's Edit Mesh > Detach menu operator (runtime command DetachComponent)

### 836_em_merge_to_center: FAIL

Edit Mesh > Merge to Center on three vertices of a 2x2x2 cube.

- unsupported: mel MergeToCenter
- query out_v: Maya 24, ours not reached
- boxShape vertices: Maya 24, ours 26
- boxShape edges: Maya 46, ours 48
- boxShape UV count: Maya 35, ours 39
- boxShape history: Maya polyMergeVert1, polyTweak1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box.vtx[0]'], ours ['box.vtx[0:2]']

### 837_em_average_vertices: FAIL

Edit Mesh > Average Vertices (polyAverageVertex -iterations 10) on all vertices of a 2x2x2 cube.

- query out_node: Maya ('polyAverageVertex1'), ours None

- note: polyAverageVertex is not in the kit's cmds shim: run through the harness stand-in allset.average_vertices (Edit Mesh > Average Vertices)
- note: ls -sl: Maya ['box', 'box.vtx[0:25]'], ours ['box.vtx[0:25]']

### 838_em_average_vertices_some: FAIL

Edit Mesh > Average Vertices (10 iterations) on one raised vertex of a 4x4 plane.

- query out_node: Maya ('polyAverageVertex1'), ours None

- note: polyAverageVertex is not in the kit's cmds shim: run through the harness stand-in allset.average_vertices (Edit Mesh > Average Vertices)
- note: ls -sl: Maya ['grid', 'grid.vtx[12]'], ours ['grid.vtx[12]']

### 839_em_chamfer_vertex: FAIL

Edit Mesh > Chamfer Vertices (width 0.25, delete face off) on a cube corner.

- error in ours: IndexError: bpy_prop_collection[index]: index 0 out of range, size 0
- query out_counts: Maya {'vertex': 10, 'face': 7}, ours not reached
- boxShape vertices: Maya 10, ours 8
- boxShape edges: Maya 15, ours 12
- boxShape faces: Maya 7, ours 6
- boxShape history: Maya deleteComponent1, polyChamfer1, polyCube1, ours polyCube1
- selection: Maya ['polyChamfer1'], ours ['box']

- note: mel:ChamferVertex is not in the kit's cmds shim: run through the harness stand-in the kit's Edit Mesh > Chamfer Vertices menu operator (runtime command ChamferVertex)

### 840_em_spin_edge_backward: PASS

Edit Mesh > Spin Edge Backward (polySpinEdge -offset -1) on an inner edge of a 2x2 plane.


- note: ls -sl: Maya ['p', 'p.e[7]'], ours ['p']

### 841_em_duplicate_face: PASS

Edit Mesh > Duplicate (polyChipOff -duplicate 1 then polySeparate, the menu's default chain) on a cube's top face.


### 842_em_extract: PASS

Edit Mesh > Extract (polyChipOff -duplicate 0 then polySeparate, the menu's default chain) on a cube's top face.


### 843_mt_create_polygon: FAIL

Mesh Tools > Create Polygon (polyCreateFacet) with four points: one quad.

- unsupported: polyCreateFacet
- query out_f: Maya ('quad', 'polyCreateFace1'), ours not reached
- transforms missing in ours: quad
- mesh quadShape missing in ours
- selection: Maya ['quad'], ours []

### 844_mt_create_polygon_pentagon: FAIL

Mesh Tools > Create Polygon (polyCreateFacet) with five points in the XY plane.

- unsupported: polyCreateFacet
- query out_f: Maya ('penta', 'polyCreateFace1'), ours not reached
- transforms missing in ours: penta
- mesh pentaShape missing in ours
- selection: Maya ['penta'], ours []

### 845_mt_target_weld: FAIL

Mesh Tools > Target Weld (polyMergeVertex -mergeToComponents) vertex 0 onto vertex 1 of a plane.

- gridShape: 1 of 24 vertices differ (max 0.5 cm)
-   vertex 0: Maya (-1, -4.441e-16, 2), ours (-1.5, -1.51e-07, 2)

- note: ls -sl: Maya ['grid', 'grid.vtx[0]'], ours ['grid']

### 846_mt_make_hole: FAIL

Mesh Tools > Make Hole (polyMergeFacet, default merge mode) of a small face into a big face of one mesh.

- unsupported: polyMergeFacet
- query out_counts: Maya {'vertex': 8, 'face': 1}, ours not reached
- query out_node: Maya ('polyMergeFace1'), ours not reached
- mShape faces: Maya 1, ours 2
- mShape history: Maya polyMergeFace1, ours (none)

### 847_md_average_normals: FAIL

Mesh Display > Average (polyAverageNormal, distance 0.1, prenormalize) on a cube: averaged vertex normals.

- boxShape history: Maya polyNormalPerVertex1, polyCube1, ours polyCube1

- note: polyAverageNormal is not in the kit's cmds shim: run through the harness stand-in allset.average_normals (Mesh Display > Average)

### 848_md_conform_normals: PASS

Mesh Display > Conform (polyNormal -normalMode 2) after one face of a cube was reversed.


- note: ls -sl: Maya ['box', 'box.f[2]'], ours ['box']

### 849_md_set_to_face: FAIL

Mesh Display > Set to Face (polySetToFaceNormal) on a sphere: face normals on every corner.

- ballShape history: Maya polySoftEdge1, polySphere1, ours polySphere1

- note: polySetToFaceNormal is not in the kit's cmds shim: run through the harness stand-in allset.set_to_face_normal (Mesh Display > Set to Face)

### 850_md_lock_normals: FAIL

Mesh Display > Lock Normals (polyNormalPerVertex -freezeNormal) then a vertex moved: normals stay.

- ballShape: vertex normals differ on 48 of 48 faces
-   face 0 normals: Maya ((0.2811, -0.6786, -0.6786), (0.2811, -0.6786, -0.6786), (0.2811, -0.6786, -0.6786), (0.2811, -0.6786, -0.6786)), ours ((0.3855, -0.8383, -0.3855), (-3.21e-05, -0.8383, -0.5452), (9.704e-07, -0.4744, -0.8803), (0.6225, -0.4744, -0.6225))
-   face 1 normals: Maya ((-0.2811, -0.6786, -0.6786), (-0.2811, -0.6786, -0.6786), (-0.2811, -0.6786, -0.6786), (-0.2811, -0.6786, -0.6786)), ours ((-3.21e-05, -0.8383, -0.5452), (-0.3855, -0.8383, -0.3855), (-0.6225, -0.4744, -0.6225), (9.704e-07, -0.4744, -0.8803))
-   face 2 normals: Maya ((-0.6786, -0.6786, -0.2811), (-0.6786, -0.6786, -0.2811), (-0.6786, -0.6786, -0.2811), (-0.6786, -0.6786, -0.2811)), ours ((-0.3855, -0.8383, -0.3855), (-0.5452, -0.8383, -3.209e-05), (-0.8803, -0.4744, -4.836e-06), (-0.6225, -0.4744, -0.6225))
-   face 3 normals: Maya ((-0.6786, -0.6786, 0.2811), (-0.6786, -0.6786, 0.2811), (-0.6786, -0.6786, 0.2811), (-0.6786, -0.6786, 0.2811)), ours ((-0.5452, -0.8383, -3.209e-05), (-0.3855, -0.8383, 0.3855), (-0.6225, -0.4744, 0.6225), (-0.8803, -0.4744, -4.836e-06))
-   face 4 normals: Maya ((-0.2811, -0.6786, 0.6786), (-0.2811, -0.6786, 0.6786), (-0.2811, -0.6786, 0.6786), (-0.2811, -0.6786, 0.6786)), ours ((-0.3855, -0.8383, 0.3855), (0, -0.8383, 0.5452), (0, -0.4744, 0.8803), (-0.6225, -0.4744, 0.6225))
-   face 5 normals: Maya ((0.2811, -0.6786, 0.6786), (0.2811, -0.6786, 0.6786), (0.2811, -0.6786, 0.6786), (0.2811, -0.6786, 0.6786)), ours ((0, -0.8383, 0.5452), (0.3855, -0.8383, 0.3855), (0.6225, -0.4744, 0.6225), (0, -0.4744, 0.8803))
-   face 6 normals: Maya ((0.6786, -0.6786, 0.2811), (0.6786, -0.6786, 0.2811), (0.6786, -0.6786, 0.2811), (0.6786, -0.6786, 0.2811)), ours ((0.3855, -0.8383, 0.3855), (0.5452, -0.8383, -6.329e-08), (0.8803, -0.4744, -3.582e-08), (0.6225, -0.4744, 0.6225))
-   face 7 normals: Maya ((0.6786, -0.6786, -0.2811), (0.6786, -0.6786, -0.2811), (0.6786, -0.6786, -0.2811), (0.6786, -0.6786, -0.2811)), ours ((0.5452, -0.8383, -6.329e-08), (0.3855, -0.8383, -0.3855), (0.6225, -0.4744, -0.6225), (0.8803, -0.4744, -3.582e-08))
-   ... 40 more

### 851_md_unlock_normals: PASS

Mesh Display > Unlock Normals (polyNormalPerVertex -unFreezeNormal) after a set normal.


### 852_md_soften_harden_30: PASS

Mesh Display > Soften/Harden Edges (polySoftEdge -angle 30) on a 20-sided cylinder.


- note: ls -sl: Maya ['cyl', 'cyl.e[*]'], ours ['cyl']

### 853_md_apply_color: FAIL

Mesh Display > Apply Color (polyColorPerVertex 0.5 grey, alpha 1) on a cube.

- unsupported: polyColorPerVertex
- query out_rgb: Maya (0.5, 0.5, 0.5), ours not reached
- query out_sets: Maya ('colorSet1'), ours not reached
- boxShape history: Maya polyColorPerVertex1, polyCube1, ours polyCube1

### 854_md_color_set_create: FAIL

Mesh Display > Create Empty Set (polyColorSet -create) on a cube.

- unsupported: polyColorSet
- query out_cur: Maya ('colorSet1'), ours not reached
- query out_sets: Maya ('colorSet1'), ours not reached
- boxShape history: Maya createColorSet1, polyCube1, ours polyCube1

### 855_md_color_set_delete: FAIL

Mesh Display > Delete Current Set (polyColorSet -delete) with two colour sets.

- unsupported: polyColorSet
- query out_sets: Maya ('colorA'), ours not reached
- boxShape history: Maya deleteColorSet1, createColorSet2, createColorSet1, polyCube1, ours polyCube1

### 856_md_color_set_rename: FAIL

Mesh Display > Rename Current Set (polyColorSet -rename) colorSet1 -> paint.

- unsupported: polyColorSet
- query out_sets: Maya ('paint'), ours not reached
- boxShape history: Maya createColorSet1, polyCube1, ours polyCube1

### 857_md_display_colors: FAIL

Mesh Display > Toggle Display Colors Attribute: the shape's displayColors on.

- unsupported: polyColorPerVertex
- query out_dc: Maya True, ours not reached
- boxShape history: Maya polyColorPerVertex1, polyCube1, ours polyCube1

### 858_uv_auto_seams: FAIL

UV > Auto Seams (u3dAutoSeam -splitShells 0 -projectionMethod 1) on a sphere: UV count.

- error in ours: RuntimeError: Operator bpy.ops.allset.uv_auto_seams.poll() failed, context is incorrect
- query out_uv: Maya 115, ours not reached

- note: u3dAutoSeam is not in the kit's cmds shim: run through the harness stand-in allset.uv_auto_seams (UV > Auto Seams)

### 859_uv_delete_uvs: FAIL

UV > Delete UVs (polyMapDel) on one face of a cube.

- error in ours: IndexError: bpy_prop_collection[index]: index 0 out of range, size 0
- query out_node: Maya ('polyMapDel1'), ours None
- query out_uv: Maya 14, ours not reached
- boxShape UV count: Maya 14, ours 18
- boxShape: UVs differ on 1 of 6 faces
-   face 0: Maya no UVs, ours has
- boxShape history: Maya polyMapDel1, polyCube1, ours polyCube1

- note: polyMapDel is not in the kit's cmds shim: run through the harness stand-in allset.uv_delete (UV > Delete UVs)
- note: ls -sl: Maya ['box', 'box.f[0]'], ours ['box.f[0]']

### 860_uv_delete_uvs_all: FAIL

UV > Delete UVs (polyMapDel) on the whole plane.

- error in ours: IndexError: bpy_prop_collection[index]: index 0 out of range, size 0
- query out_node: Maya ('polyMapDel1'), ours None
- query out_uv: Maya 0, ours not reached
- gridShape UV count: Maya 0, ours 25
- gridShape: UVs differ on 16 of 16 faces
-   face 0: Maya no UVs, ours has
-   face 1: Maya no UVs, ours has
-   face 2: Maya no UVs, ours has
-   face 3: Maya no UVs, ours has
-   face 4: Maya no UVs, ours has
-   face 5: Maya no UVs, ours has
-   face 6: Maya no UVs, ours has
-   face 7: Maya no UVs, ours has
-   ... 8 more
- gridShape history: Maya polyMapDel1, polyPlane1, ours polyPlane1

- note: polyMapDel is not in the kit's cmds shim: run through the harness stand-in allset.uv_delete (UV > Delete UVs)
- note: ls -sl: Maya ['grid', 'grid.f[0:15]'], ours ['grid.f[0:15]']

### 861_uv_merge_uvs: FAIL

UV > Merge UVs (polyMergeUV -distance 0.01) after cutting a plane's inner edge.

- error in ours: RuntimeError: select: components of type ['map'] are not supported
- query out_node: Maya ('polyMergeUV1'), ours not reached
- query out_uv: Maya (25, 25), ours not reached
- gridShape history: Maya polyMergeUV1, polyMapCut1, polyPlane1, ours polyMapCut1, polyPlane1

- note: polyMergeUV is not in the kit's cmds shim: run through the harness stand-in allset.uv_merge (UV > Merge UVs)
- note: ls -sl: Maya ['grid', 'grid.map[0:24]'], ours ['grid']

### 862_uv_sew_uv_edges: FAIL

UV > Sew UV Edges (polyMapSew) on a cut inner edge of a plane.

- error in ours: IndexError: bpy_prop_collection[index]: index 0 out of range, size 0
- query out_node: Maya ('polyMapSew1'), ours None
- query out_uv: Maya (25, 25), ours not reached
- gridShape history: Maya polyMapSew1, polyMapCut1, polyPlane1, ours polyMapCut1, polyPlane1

- note: polyMapSew is not in the kit's cmds shim: run through the harness stand-in allset.uv_sew (UV > Sew UV Edges)
- note: ls -sl: Maya ['grid', 'grid.e[12]'], ours ['grid.e[12]']

### 863_uv_cut_uv_edges: PASS

UV > Cut UV Edges (polyMapCut) on two inner edges of a plane: UV count.


- note: ls -sl: Maya ['grid', 'grid.e[12:13]'], ours ['grid']

### 864_uv_split_uvs: FAIL

UV > Split UVs on one inner UV of a plane (cut around the UV).

- error in ours: RuntimeError: select: components of type ['map'] are not supported
- query out_uv: Maya 28, ours not reached
- gridShape UV count: Maya 28, ours 25
- gridShape history: Maya polyMapCut1, polyPlane1, ours polyPlane1

- note: ls -sl: Maya ['grid.map[12]'], ours ['grid']

### 865_uv_contour_stretch: FAIL

UV > Contour Stretch (polyContourProjection, defaults) on a 4x4 plane.

- error in ours: IndexError: bpy_prop_collection[index]: index 0 out of range, size 0
- query out_node: Maya ('polyContourProj1'), ours None
- query out_uv: Maya 25, ours not reached
- gridShape: UVs differ on 16 of 16 faces
-   face 0 UVs: Maya ((0, 1), (0, 0.75), (0.25, 0.75), (0.25, 1)), ours ((0, 0), (0.25, 0), (0.25, 0.25), (0, 0.25))
-   face 1 UVs: Maya ((0, 0.75), (0, 0.5), (0.25, 0.5), (0.25, 0.75)), ours ((0.25, 0), (0.5, 0), (0.5, 0.25), (0.25, 0.25))
-   face 2 UVs: Maya ((0, 0.5), (0, 0.25), (0.25, 0.25), (0.25, 0.5)), ours ((0.5, 0), (0.75, 0), (0.75, 0.25), (0.5, 0.25))
-   face 3 UVs: Maya ((0, 0.25), (0, 0), (0.25, 0), (0.25, 0.25)), ours ((0.75, 0), (1, 0), (1, 0.25), (0.75, 0.25))
-   face 4 UVs: Maya ((0.25, 1), (0.25, 0.75), (0.5, 0.75), (0.5, 1)), ours ((0, 0.25), (0.25, 0.25), (0.25, 0.5), (0, 0.5))
-   face 5 UVs: Maya ((0.25, 0.75), (0.25, 0.5), (0.5, 0.5), (0.5, 0.75)), ours ((0.25, 0.25), (0.5, 0.25), (0.5, 0.5), (0.25, 0.5))
-   face 6 UVs: Maya ((0.25, 0.5), (0.25, 0.25), (0.5, 0.25), (0.5, 0.5)), ours ((0.5, 0.25), (0.75, 0.25), (0.75, 0.5), (0.5, 0.5))
-   face 7 UVs: Maya ((0.25, 0.25), (0.25, 0), (0.5, 0), (0.5, 0.25)), ours ((0.75, 0.25), (1, 0.25), (1, 0.5), (0.75, 0.5))
-   ... 8 more
- gridShape history: Maya polyContourProj1, polyPlane1, ours polyPlane1

- note: polyContourProjection is not in the kit's cmds shim: run through the harness stand-in allset.uv_contour (UV > Contour Stretch)
- note: ls -sl: Maya ['grid', 'grid.f[0:15]'], ours ['grid.f[0:15]']

### 866_uv_camera_based: FAIL

UV > Camera-based (polyProjection -type Planar -md p from the front camera) on a cube.

- unsupported: polyProjection
- query out_node: Maya ('polyPlanarProj1'), ours not reached
- query out_uv: Maya 8, ours not reached
- boxShape UV count: Maya 8, ours 14
- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0, 0), (1, 0), (1, 1), (0, 1)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0, 1), (1, 1), (1, 1), (0, 1)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0, 1), (1, 1), (1, 0), (0, 0)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 3 UVs: Maya ((0, 0), (1, 0), (1, 0), (0, 0)), ours ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1))
-   face 4 UVs: Maya ((1, 0), (1, 0), (1, 1), (1, 1)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((0, 0), (0, 0), (0, 1), (0, 1)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- boxShape history: Maya polyPlanarProj1, polyCube1, ours polyCube1
- selection: Maya ['box', 'polyPlanarProj1'], ours ['box']

### 867_mo_match_translation: PASS

Modify > Match Transformations > Match Translation (matchTransform -pos) of a cube to a moved, rotated, scaled locator.


### 868_mo_match_rotation: PASS

Modify > Match Transformations > Match Rotation (matchTransform -rot) of a cube to a moved, rotated, scaled locator.


### 869_mo_match_scaling: PASS

Modify > Match Transformations > Match Scaling (matchTransform -scl) of a cube to a moved, rotated, scaled locator.


### 870_mo_match_pivots: PASS

Modify > Match Transformations > Match Pivots (matchTransform -piv) of a cube to a sphere with a moved pivot.


### 871_mo_zero_pivot: FAIL

Modify > Zero Pivot (xform -zeroTransformPivots) on a cube with a moved pivot.

- unsupported: xform: Invalid flag 'zeroTransformPivots'
- query out_rp: Maya (2, 0, 0), ours not reached
- query out_t: Maya (2, 0, 0), ours not reached
- box rotate_pivot_wsX: Maya 2, ours 3; rotate_pivot_wsY: Maya 0, ours 1

### 872_mo_reorder_rotation: FAIL

Modify > Reorder Rotation (xform -rotateOrder zxy -preserve) keeps the orientation.

- unsupported: xform: Invalid flag 'rotateOrder'
- query out_r: Maya (-16.2799, 50.3607, 39.6393), ours not reached
- query out_ro: Maya 2, ours not reached
- box rotateOrder: Maya 'zxy', ours 'xyz'
- box rotateX: Maya -16.2799, ours 30; rotateY: Maya 50.3607, ours 45; rotateZ: Maya 39.6393, ours 60

### 873_mo_add_attribute: PASS

Modify > Add Attribute (addAttr float, min 0, max 10, default 1, keyable).


### 874_mo_edit_attribute: PASS

Modify > Edit Attribute (addAttr -edit -max 20 -defaultValue 5) on a user attribute.


### 875_mo_delete_attribute: FAIL

Modify > Delete Attribute (deleteAttr) of one of two user attributes.

- unsupported: deleteAttr
- query out_ud: Maya ('gain'), ours not reached

### 876_mo_poly_edges_to_curve: FAIL

Modify > Convert > Polygon Edges to Curve (polyToCurve -form 2 -degree 3) on a cylinder's cap ring.

- unsupported: polyToCurve
- query out_crv: Maya ('polyToCurve1', 'polyEdgeToCurve1'), ours not reached
- transforms missing in ours: polyToCurve1
- NURBS polyToCurveShape1 (polyToCurve1) missing in ours
- selection: Maya ['polyToCurve1'], ours ['cyl']

### 877_mo_nurbs_to_bezier: FAIL

Modify > Convert > NURBS Curve to Bezier (nurbsCurveToBezier) on a 4-CV curve.

- unsupported: nurbsCurveToBezier
- query out_cvs: Maya 4, ours not reached
- query out_type: Maya 'bezierCurve', ours not reached
- crv shape_type: Maya 'bezierCurve', ours 'nurbsCurve'

### 878_mo_geometry_to_bbox: FAIL

Modify > Convert > Geometry to Bounding Box (geomToBBox -single, suffix _BBox) on a sphere.

- ball_BBox shape: Maya 'ball_BBoxShape_BBox', ours 'ball_BBoxShape'
- ball_BBox rotateOrder: Maya 'xyz', ours 'xzy'
- Maya names the shape ball_BBoxShape_BBox, ours ball_BBoxShape
- ball_BBoxShape_BBox: same shape, different vertex order (8 of 8 vertices; Maya->ours 0->3, 1->2, 2->1, 3->0, 4->7, 5->4, 6->5, 7->6)
- ball_BBoxShape_BBox: same faces, different face ids (2 of 6 faces; Maya->ours 3->5, 5->3)
- ball_BBoxShape_BBox: same edges, different edge ids (10 of 12 edges)

- note: geomToBBox is not in the kit's cmds shim: run through the harness stand-in allset.geometry_to_bbox (Modify > Convert > Geometry to Bounding Box)

### 879_ed_delete_history: FAIL

Edit > Delete by Type > History (delete -ch) on a bevelled cube: inputs gone, shape kept.

- boxShape UV count: Maya 38, ours 16
- boxShape: UVs differ on 1 of 7 faces
-   face 6 UVs: Maya ((0.33, 0.05), (0.264, 0), (0.7307, 0), (0.6633, 0.05)), ours ((0.33, 0.05), (0.33, 0.95), (0.6633, 0.95), (0.6633, 0.05))

### 880_ed_delete_all_history: FAIL

Edit > Delete All by Type > History (delete -all -ch) with two meshes with history.

- boxAShape history: Maya (none), ours polySmoothFace1, polyCube1

- note: ls -sl: Maya ['ballB', 'ballB.f[0:759]'], ours ['ballB']

### 881_ed_delete_nondeformer_history: FAIL

Edit > Delete by Type > Non-Deformer History (bakePartialHistory -prePostDeformers) on a bevelled, clustered cube.

- query out_cluster: Maya ('cluHandleCluster'), ours ('clu')
- boxShape UV count: Maya 38, ours 16
- boxShape: UVs differ on 1 of 7 faces
-   face 6 UVs: Maya ((0.33, 0.05), (0.264, 0), (0.7307, 0), (0.6633, 0.05)), ours ((0.33, 0.05), (0.33, 0.95), (0.6633, 0.95), (0.6633, 0.05))
- boxShape history: Maya cluHandleCluster, ours clu

### 882_ed_delete_channels: PASS

Edit > Delete by Type > Channels (delete -channels) on a keyed cube.


### 883_ed_delete_static_channels: PASS

Edit > Delete by Type > Static Channels (delete -staticChannels): flat curves removed, animated kept.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 884_ed_delete_constraints: FAIL

Edit > Delete by Type > Constraints (delete -constraints) on a parent-constrained cube: pose kept.

- query out_con: Maya (), ours ('box_parentConstraint1')

### 885_ed_delete_motion_paths: FAIL

Edit > Delete by Type > Motion Paths (delete -motionPaths) on a cube on a path.

- unsupported: delete: Invalid flag 'motionPaths'
- query out_mp: Maya (), ours not reached
- transforms only in ours: positionMarker1, positionMarker2
- box translateX: Maya 0, ours 4.2067; translateY: Maya 0, ours 0.6981
- box rotate_pivot_wsX: Maya 0, ours 4.2067; rotate_pivot_wsY: Maya 0, ours 0.6981
- box world position: Maya (0, 0, 0), ours (4.2067, 0.6981, 5.271e-08)
- boxShape: 8 of 8 vertices differ (max 4.264 cm)
-   vertex 6: Maya (-0.5, -0.5, -0.5), ours (3.7067, 0.1981, -0.5)
-   vertex 0: Maya (-0.5, -0.5, 0.5), ours (3.7067, 0.1981, 0.5)
-   vertex 2: Maya (-0.5, 0.5, 0.5), ours (3.7067, 1.1981, 0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.5), ours (3.7067, 1.1981, -0.5)
-   vertex 7: Maya (0.5, -0.5, -0.5), ours (4.7067, 0.1981, -0.5)
-   vertex 1: Maya (0.5, -0.5, 0.5), ours (4.7067, 0.1981, 0.5)
-   vertex 3: Maya (0.5, 0.5, 0.5), ours (4.7067, 1.1981, 0.5)
-   vertex 5: Maya (0.5, 0.5, -0.5), ours (4.7067, 1.1981, -0.5)

### 886_ed_delete_all_channels: FAIL

Edit > Delete All by Type > Channels (delete -all -channels) with two keyed objects.

- animation boxA.translateX only in ours

### 887_ed_delete_all_static_channels: FAIL

Edit > Delete All by Type > Static Channels (delete -all -staticChannels).

- query out_curves: Maya ('boxA_translateX'), ours ()

- note: boxA.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 888_ed_delete_all_constraints: FAIL

Edit > Delete All by Type > Constraints (delete -all -constraints) with point and orient constraints.

- query out_con: Maya (), ours ('boxA_pointConstraint1', 'boxB_orientConstraint1')
- constraints (owner, type): Maya [], ours [('boxA', 'pointConstraint')]

- note: constraint names: Maya [], ours ['boxA_pointConstraint1']

### 889_ed_delete_all_motion_paths: FAIL

Edit > Delete All by Type > Motion Paths (delete -all -motionPaths).

- unsupported: delete: Invalid flag 'motionPaths'
- query out_mp: Maya (), ours not reached
- transforms only in ours: positionMarker1, positionMarker2
- box translateX: Maya 0, ours 4.2067; translateY: Maya 0, ours 0.6981
- box rotate_pivot_wsX: Maya 0, ours 4.2067; rotate_pivot_wsY: Maya 0, ours 0.6981
- box world position: Maya (0, 0, 0), ours (4.2067, 0.6981, 5.271e-08)
- boxShape: 8 of 8 vertices differ (max 4.264 cm)
-   vertex 6: Maya (-0.5, -0.5, -0.5), ours (3.7067, 0.1981, -0.5)
-   vertex 0: Maya (-0.5, -0.5, 0.5), ours (3.7067, 0.1981, 0.5)
-   vertex 2: Maya (-0.5, 0.5, 0.5), ours (3.7067, 1.1981, 0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.5), ours (3.7067, 1.1981, -0.5)
-   vertex 7: Maya (0.5, -0.5, -0.5), ours (4.7067, 0.1981, -0.5)
-   vertex 1: Maya (0.5, -0.5, 0.5), ours (4.7067, 0.1981, 0.5)
-   vertex 3: Maya (0.5, 0.5, 0.5), ours (4.7067, 1.1981, 0.5)
-   vertex 5: Maya (0.5, 0.5, -0.5), ours (4.7067, 1.1981, -0.5)

### 890_ed_delete_all_joints: PASS

Edit > Delete All by Type > Joints (DeleteAllJoints).


- note: mel:DeleteAllJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Joints menu operator (runtime command DeleteAllJoints)

### 891_ed_delete_all_ik_handles: FAIL

Edit > Delete All by Type > IK Handles (DeleteAllIKHandles).

- query out_left: Maya ('front', 'joint1', 'joint2', 'joint3', 'persp', 'side', 'top'), ours ('effector1', 'front', 'joint1', 'joint2', 'joint3', 'persp', 'side', 'top')
- transforms only in ours: effector1

- note: mel:DeleteAllIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > IK Handles menu operator (runtime command DeleteAllIKHandles)

### 892_ed_delete_all_clusters: PASS

Edit > Delete All by Type > Clusters (DeleteAllClusters).


- note: mel:DeleteAllClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Clusters menu operator (runtime command DeleteAllClusters)

### 893_ed_delete_all_lattices: FAIL

Edit > Delete All by Type > Lattices (DeleteAllLattices).

- query out_left: Maya ('box', 'front', 'persp', 'side', 'top'), ours ('box', 'ffd1Base', 'front', 'persp', 'side', 'top')
- transforms only in ours: ffd1Base
- boxShape history: Maya polyCube1, ours ffd1, polyCube1

- note: mel:DeleteAllLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Lattices menu operator (runtime command DeleteAllLattices)

### 894_ed_delete_all_nonlinears: FAIL

Edit > Delete All by Type > Nonlinears (DeleteAllNonLinearDeformers).

- query out_left: Maya ('cyl', 'front', 'persp', 'side', 'top'), ours ('bend1Handle', 'cyl', 'front', 'persp', 'side', 'top')
- transforms only in ours: bend1Handle
- selection: Maya [], ours ['bend1Handle']

- note: mel:DeleteAllNonLinearDeformers is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Nonlinears menu operator (runtime command DeleteAllNonLinearDeformers)

### 895_ed_delete_all_wires: PASS

Edit > Delete All by Type > Wires (DeleteAllWires).


- note: mel:DeleteAllWires is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Wires menu operator (runtime command DeleteAllWires)

### 896_ed_delete_all_cameras: PASS

Edit > Delete All by Type > Cameras (DeleteAllCameras).


- note: mel:DeleteAllCameras is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Cameras menu operator (runtime command DeleteAllCameras)

### 897_ed_delete_all_lights: PASS

Edit > Delete All by Type > Lights (DeleteAllLights).


- note: mel:DeleteAllLights is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Lights menu operator (runtime command DeleteAllLights)

### 898_ed_duplicate_with_transform: FAIL

Edit > Duplicate with Transform (duplicate -smartTransform) repeated: copies step by the same offset.

- box2 translateX: Maya 2, ours 3.9319; translateZ: Maya 0, ours -0.5176
- box2 rotateY: Maya 15, ours 30
- box2 rotate_pivot_wsX: Maya 2, ours 3.9319; rotate_pivot_wsZ: Maya 0, ours -0.5176
- box2 world matrix axes: Maya (0.9659, 0, -0.2588, 0, 0, 1, 0, 0, 0.2588, 0, 0.9659), ours (0.866, 3.775e-08, -0.5, 0, -3.775e-08, 1, 1.011e-08, 0, 0.5, 1.011e-08, 0.866)
- box2 world position: Maya (2, 0, 0), ours (3.9319, 3.908e-08, -0.5176)
- box3 translateX: Maya 2, ours 5.6639; translateZ: Maya 0, ours -1.5176
- box3 rotateY: Maya 15, ours 45
- box3 rotate_pivot_wsX: Maya 2, ours 5.6639; rotate_pivot_wsZ: Maya 0, ours -1.5176
- box3 world matrix axes: Maya (0.9659, 0, -0.2588, 0, 0, 1, 0, 0, 0.2588, 0, 0.9659), ours (0.7071, 5.339e-08, -0.7071, 0, -5.339e-08, 1, 2.211e-08, 0, 0.7071, 2.211e-08, 0.7071)
- box3 world position: Maya (2, 0, 0), ours (5.6639, 1.146e-07, -1.5176)
- box2Shape: 8 of 8 vertices differ (max 2.149 cm)
-   vertex 0: Maya (1.6464, -0.5, 0.6124), ours (3.7488, -0.5, 0.1654)
-   vertex 2: Maya (1.6464, 0.5, 0.6124), ours (3.7488, 0.5, 0.1654)
-   vertex 1: Maya (2.6124, -0.5, 0.3536), ours (4.6149, -0.5, -0.3346)
-   vertex 3: Maya (2.6124, 0.5, 0.3536), ours (4.6149, 0.5, -0.3346)
-   vertex 6: Maya (1.3876, -0.5, -0.3536), ours (3.2488, -0.5, -0.7007)
-   vertex 4: Maya (1.3876, 0.5, -0.3536), ours (3.2488, 0.5, -0.7007)
-   vertex 5: Maya (2.3536, 0.5, -0.6124), ours (4.1149, 0.5, -1.2007)
-   vertex 7: Maya (2.3536, -0.5, -0.6124), ours (4.1149, -0.5, -1.2007)
- box3Shape: 8 of 8 vertices differ (max 4.262 cm)
-   vertex 0: Maya (1.6464, -0.5, 0.6124), ours (5.6639, -0.5, -0.8105)
-   vertex 2: Maya (1.6464, 0.5, 0.6124), ours (5.6639, 0.5, -0.8105)
-   vertex 1: Maya (2.6124, -0.5, 0.3536), ours (6.371, -0.5, -1.5176)
-   vertex 3: Maya (2.6124, 0.5, 0.3536), ours (6.371, 0.5, -1.5176)
-   vertex 6: Maya (1.3876, -0.5, -0.3536), ours (4.9568, -0.5, -1.5176)
-   vertex 4: Maya (1.3876, 0.5, -0.3536), ours (4.9568, 0.5, -1.5176)
-   vertex 7: Maya (2.3536, -0.5, -0.6124), ours (5.6639, -0.5, -2.2247)
-   vertex 5: Maya (2.3536, 0.5, -0.6124), ours (5.6639, 0.5, -2.2247)

### 899_ed_unparent: FAIL

Edit > Unparent (parent -world) of a child under a moved, rotated group: world pose kept.

- box translateX: Maya 2, ours 0; translateY: Maya 1, ours 0
- box rotateY: Maya 45, ours 0
- box rotate_pivot_wsX: Maya 2, ours 0; rotate_pivot_wsY: Maya 1, ours 0
- box world matrix axes: Maya (0.7071, 0, -0.7071, 0, 0, 1, 0, 0, 0.7071, 0, 0.7071), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- box world position: Maya (2, 1, 0), ours (0, 0, 0)
- boxShape: 8 of 8 vertices differ (max 2.701 cm)
-   vertex 0: Maya (2, 0.5, 0.7071), ours (-0.5, -0.5, 0.5)
-   vertex 2: Maya (2, 1.5, 0.7071), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (2.7071, 1.5, -5.551e-17), ours (0.5, 0.5, 0.5)
-   vertex 1: Maya (2.7071, 0.5, -5.551e-17), ours (0.5, -0.5, 0.5)
-   vertex 6: Maya (1.2929, 0.5, 5.551e-17), ours (-0.5, -0.5, -0.5)
-   vertex 4: Maya (1.2929, 1.5, 5.551e-17), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (2, 1.5, -0.7071), ours (0.5, 0.5, -0.5)
-   vertex 7: Maya (2, 0.5, -0.7071), ours (0.5, -0.5, -0.5)

### 900_ed_undo_redo: FAIL

Edit > Undo / Redo (undo, redo) of a move.

- unsupported: undoInfo
- query out_after_redo: Maya (3, 2, 0), ours not reached
- query out_after_undo: Maya (3, 0, 0), ours not reached
- transforms missing in ours: box
- mesh boxShape missing in ours
- selection: Maya ['box'], ours []

### 901_cr_poly_disc: FAIL

Create > Polygon Primitives > Polygon Disc (polyDisc -sides 3 -subdivisionMode 4 -subdivisions 3).

- query out_res: Maya ('pDisc1', 'polyDisc1'), ours ('pDisc1', '')
- pDiscShape1: 61 of 61 vertices differ (max 1.983 cm)
-   vertex 1: Maya (0.866, 0, 0.5), ours (-0.9659, 1.954e-08, -0.2588)
-   vertex 4: Maya (0.866, 0, -0.5), ours (-1, -4.191e-23, 5.551e-16)
-   vertex 13: Maya (1, 0, -1.549e-07), ours (-0.5332, -4.465e-08, 0.5914)
-   vertex 3: Maya (5.96e-08, 0, 1), ours (-0.6495, 2.831e-08, -0.375)
-   vertex 14: Maya (0.433, 0, -0.25), ours (-0.5, -6.538e-08, 0.866)
-   vertex 19: Maya (-0.6495, 0, -0.375), ours (-0.2588, -7.293e-08, 0.9659)
-   vertex 17: Maya (-0.5, 0, -0.866), ours (-0.2712, -3.174e-08, 0.4205)
-   vertex 27: Maya (-0.6998, 0, 0.404), ours (0.5, -6.538e-08, 0.866)
-   ... 53 more

- note: polyDisc is not in the kit's cmds shim: run through the harness stand-in allset.create DISC (Create > Polygon Primitives > Polygon Disc, default options)

### 902_cr_poly_disc_quads: FAIL

Create > Polygon Primitives > Polygon Disc (polyDisc -sides 6 -subdivisionMode 0, radius 2).

- unsupported: Invalid flag 'radius'
- query out_res: Maya ('pDisc1', 'polyDisc1'), ours not reached
- transforms missing in ours: pDisc1
- mesh pDiscShape1 missing in ours
- selection: Maya ['pDisc1'], ours []

- note: polyDisc is not in the kit's cmds shim: run through the harness stand-in allset.create DISC (Create > Polygon Primitives > Polygon Disc, default options)

### 903_cr_poly_gear: FAIL

Create > Polygon Primitives > Gear (polyGear, menu defaults).

- query out_res: Maya ('pGear1', 'polyGear1'), ours ('pGear1', '')
- pGearShape1: same edges, different edge ids (174 of 2816 edges)

- note: polyGear is not in the kit's cmds shim: run through the harness stand-in allset.create GEAR (Create > Polygon Primitives > Gear, default options)

### 904_cr_soccer_ball: FAIL

Create > Polygon Primitives > Soccer Ball (polyPrimitive -polyType 0, radius 1).

- query out_res: Maya ('pSolid1', 'polyPrimitiveMisc1'), ours ('pSolid1', '')
- pSolidShape1: same edges, different edge ids (11 of 90 edges)

- note: polyPrimitive is not in the kit's cmds shim: run through the harness stand-in allset.create SOCCER_BALL (Create > Polygon Primitives > Soccer Ball, default options)

### 905_cr_super_ellipse: FAIL

Create > Polygon Primitives > Super Ellipse (polySuperShape -shape SuperEllipse, 16 x 16).

- query out_res: Maya ('pSuperShape1', 'polySuperShape1'), ours ('pSuperShape1', '')
- pSuperShapeShape1: 4033 of 4034 vertices differ (max 1.38 cm)
-   vertex 1072: Maya (-1, 1, -1), ours (-2.145e-09, 0.9988, -0.0491)
-   vertex 2018: Maya (-1, -1, 1), ours (-0.0491, -0.9988, -7.112e-08)
-   vertex 3026: Maya (1, -1, 1), ours (5.851e-10, -0.9988, 0.0491)
-   vertex 3088: Maya (1, 1, 1), ours (5.851e-10, 0.9988, 0.0491)
-   vertex 2080: Maya (-1, 1, 1), ours (-0.0491, 0.9988, 7.97e-08)
-   vertex 3058: Maya (1, 1, 1), ours (1.191e-08, 0.0491, 0.9988)
-   vertex 1040: Maya (-1, -1, -1), ours (-4.366e-08, -0.0491, -0.9988)
-   vertex 1010: Maya (-1, -1, -1), ours (-2.145e-09, -0.9988, -0.0491)
-   ... 4025 more

- note: polySuperShape is not in the kit's cmds shim: run through the harness stand-in allset.create SUPER_ELLIPSE / SPHERICAL_HARMONICS / ULTRA_SHAPE (Create > Polygon Primitives, default options)

### 906_cr_spherical_harmonics: FAIL

Create > Polygon Primitives > Spherical Harmonics (polySuperShape -shape SphericalHarmonics, 16 x 16).

- query out_res: Maya ('pSuperShape1', 'polySuperShape1'), ours ('pSuperShape1', '')
- pSuperShapeShape1: same edges, different edge ids (191 of 8128 edges)

- note: polySuperShape is not in the kit's cmds shim: run through the harness stand-in allset.create SUPER_ELLIPSE / SPHERICAL_HARMONICS / ULTRA_SHAPE (Create > Polygon Primitives, default options)

### 907_cr_ultra_shape: FAIL

Create > Polygon Primitives > Ultra Shape (polySuperShape -shape UltraShape, 16 x 16).

- query out_res: Maya ('pSuperShape1', 'polySuperShape1'), ours ('pSuperShape1', '')
- pSuperShapeShape1: same edges, different edge ids (191 of 8128 edges)

- note: polySuperShape is not in the kit's cmds shim: run through the harness stand-in allset.create SUPER_ELLIPSE / SPHERICAL_HARMONICS / ULTRA_SHAPE (Create > Polygon Primitives, default options)

### 908_cr_area_light: PASS

Create > Lights > Area Light (default intensity and colour).


- note: mel:CreateAreaLight is not in the kit's cmds shim: run through the harness stand-in the kit's Create > Lights > Area Light menu operator (runtime command CreateAreaLight)

### 909_cr_empty_group: PASS

Create > Empty Group (group -empty) twice: null1, null2 at the origin.


### 910_cr_set: PASS

Create > Sets > Set (sets on the selection) of two cubes.


### 911_cr_quick_select_set: FAIL

Create > Sets > Quick Select Set (sets -text gCharacterSet) of a cube and a sphere.

- query out_text: Maya 'gCharacterSet', ours ('ballB', 'boxA')

### 912_cr_ep_curve: PASS

Create > Curve Tools > EP Curve Tool result (curve -editPoint, degree 3) through four points.


### 913_cr_cv_curve: PASS

Create > Curve Tools > CV Curve Tool result (curve -point, degree 3) with five CVs.


### 914_cr_bezier_curve: FAIL

Create > Curve Tools > Bezier Curve Tool result (curve -bezier) with two segments.

- query out_crv: Maya 'bezier1', ours 'curve1'
- transforms missing in ours: bezier1
- transforms only in ours: curve1
- selection: Maya ['bezier1'], ours ['curve1']

### 915_cr_distance_tool: FAIL

Create > Measure Tools > Distance Tool (distanceDimension) between (0,0,0) and (3,4,0).

- unsupported: distanceDimension
- query out_dd: Maya 'distanceDimensionShape1', ours not reached
- query out_dist: Maya 5, ours not reached
- transforms missing in ours: distanceDimension1, locator1, locator2
- selection: Maya ['locator2', 'distanceDimension1'], ours []

### 916_cr_annotation: FAIL

Create > Annotation (annotate) on a cube with text 'hello'.

- unsupported: annotate
- query out_ann: Maya 'annotationShape1 ', ours not reached
- query out_text: Maya 'hello', ours not reached
- transforms missing in ours: annotation1
- selection: Maya ['annotation1'], ours ['box']

### 917_se_all_by_type_joints: FAIL

Select > All by Type > Joints (SelectAllJoints) in a mixed scene.

- query out_sel: Maya ('ja', 'jb'), ours ('skeleton1')
- selection: Maya ['ja', 'jb'], ours ['skeleton1']

- note: mel:SelectAllJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Joints menu operator (runtime command SelectAllJoints)

### 918_se_all_by_type_transforms: FAIL

Select > All by Type > Transforms (SelectAllTransforms) in a mixed scene.

- query out_sel: Maya ('ball', 'box', 'camera1', 'crv', 'front', 'ja', 'jb', 'loc', 'persp', 'side', 'srf', 'top'), ours ('loc')
- selection: Maya ['ball', 'box', 'camera1', 'crv', 'front', 'ja', 'jb', 'loc', 'persp', 'side', 'srf', 'top'], ours ['loc']

- note: mel:SelectAllTransforms is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Transforms menu operator (runtime command SelectAllTransforms)

### 919_se_all_by_type_geometry: FAIL

Select > All by Type > Geometry (SelectAllGeometry) in a mixed scene.

- query out_sel: Maya ('ball', 'box', 'crv', 'loc', 'srf'), ours ('ball', 'box')
- selection: Maya ['ball', 'box', 'crv', 'loc', 'srf'], ours ['box', 'ball']

- note: mel:SelectAllGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Geometry menu operator (runtime command SelectAllGeometry)

### 920_se_all_by_type_nurbs_curves: PASS

Select > All by Type > NURBS Curves (SelectAllNURBSCurves) in a mixed scene.


- note: mel:SelectAllNURBSCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > NURBS Curves menu operator (runtime command SelectAllNURBSCurves)

### 921_se_all_by_type_nurbs_surfaces: PASS

Select > All by Type > NURBS Surfaces (SelectAllNURBSSurfaces) in a mixed scene.


- note: mel:SelectAllNURBSSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > NURBS Surfaces menu operator (runtime command SelectAllNURBSSurfaces)

### 922_se_all_by_type_polygon_geometry: FAIL

Select > All by Type > Polygon Geometry (SelectAllPolygonGeometry) in a mixed scene.

- selection: Maya ['ball', 'box'], ours ['box', 'ball']

- note: mel:SelectAllPolygonGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Polygon Geometry menu operator (runtime command SelectAllPolygonGeometry)

### 923_se_all_by_type_cameras: FAIL

Select > All by Type > Cameras (SelectAllCameras) in a mixed scene.

- query out_sel: Maya ('camera1', 'front', 'persp', 'side', 'top'), ours ('camera1')
- selection: Maya ['camera1', 'front', 'persp', 'side', 'top'], ours ['camera1']

- note: mel:SelectAllCameras is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Cameras menu operator (runtime command SelectAllCameras)

### 924_se_all_by_type_lights: PASS

Select > All by Type > Lights (SelectAllLights) in a mixed scene.


- note: mel:SelectAllLights is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Lights menu operator (runtime command SelectAllLights)

### 925_se_all_by_type_ik_handles: PASS

Select > All by Type > IK Handles (SelectAllIKHandles).


- note: mel:SelectAllIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > IK Handles menu operator (runtime command SelectAllIKHandles)

### 926_se_all_by_type_clusters: FAIL

Select > All by Type > Clusters (SelectAllClusters).

- boxShape history: Maya cluHandleCluster, polyCube1, ours clu, polyCube1

- note: mel:SelectAllClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Clusters menu operator (runtime command SelectAllClusters)

### 927_se_all_by_type_lattices: FAIL

Select > All by Type > Lattices (SelectAllLattices).

- latLattice shape: Maya 'latLatticeShape', ours 'ffd1LatticeShape'
- boxShape history: Maya lat, polyCube1, ours ffd1, latBase, polyCube1

- note: mel:SelectAllLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Lattices menu operator (runtime command SelectAllLattices)

### 928_se_all_by_type_wires: FAIL

Select > All by Type > Wires (SelectAllWires).

- query out_sel: Maya ('wr'), ours ('wcrv')
- pShape history node types: Maya wire, polyPlane, ours geometryNodes, polyPlane
- selection: Maya ['wr'], ours ['wcrv']

- note: mel:SelectAllWires is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Wires menu operator (runtime command SelectAllWires)

### 929_se_all: PASS

Select > All (SelectAll) with a cube, a sphere and a locator.


- note: mel:SelectAll is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All menu operator (runtime command SelectAll)

### 930_se_deselect_all: PASS

Select > Deselect All (select -clear) after selecting two cubes.


### 931_se_hierarchy: PASS

Select > Hierarchy (select -hierarchy) on a group of two cubes, one nested.


### 932_se_similar: FAIL

Select > Similar (SelectSimilar) with a cube selected among cubes, a sphere and a locator.

- error in ours: RuntimeError: Operator bpy.ops.object.select_grouped.poll() failed, context is incorrect
- query out_sel: Maya ('boxA'), ours not reached

- note: mel:SelectSimilar is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Similar menu operator (runtime command SelectSimilar)

### 933_se_grow_along_loop: PASS

Select > Grow Along Loop on one edge of a 4x4 plane.


- note: mel:GrowLoopPolygonSelectionRegion is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Grow Along Loop menu operator (runtime command GrowLoopPolygonSelectionRegion)

### 934_se_shrink_along_loop: PASS

Select > Shrink Along Loop on three edges of a loop of a 4x4 plane.


- note: mel:ShrinkLoopPolygonSelectionRegion is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Shrink Along Loop menu operator (runtime command ShrinkLoopPolygonSelectionRegion)

### 935_se_contiguous_edges: PASS

Select > Contiguous Edges on one edge of a 4x4 plane.


- note: mel:SelectContiguousEdges is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Contiguous Edges menu operator (runtime command SelectContiguousEdges)

### 936_se_convert_vertices: PASS

Select > Convert Selection > To Vertices (ConvertSelectionToVertices) from grid.f[5].


- note: mel:ConvertSelectionToVertices is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Vertices menu operator (runtime command ConvertSelectionToVertices)

### 937_se_convert_edges: PASS

Select > Convert Selection > To Edges (ConvertSelectionToEdges) from grid.f[5].


- note: mel:ConvertSelectionToEdges is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edges menu operator (runtime command ConvertSelectionToEdges)

### 938_se_convert_faces: PASS

Select > Convert Selection > To Faces (ConvertSelectionToFaces) from grid.vtx[6].


- note: mel:ConvertSelectionToFaces is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Faces menu operator (runtime command ConvertSelectionToFaces)

### 939_se_convert_uvs: FAIL

Select > Convert Selection > To UVs (ConvertSelectionToUVs) from grid.f[5].

- query out_sel: Maya ('grid.map[6]', 'grid.map[7]', 'grid.map[11]', 'grid.map[12]'), ours ('grid.vtx[0]', 'grid.vtx[1]', 'grid.vtx[2]', 'grid.vtx[3]', 'grid.vtx[4]', 'grid.vtx[5]', 'grid.vtx[6]', 'grid.vtx[7]', 'grid.vtx[8]', 'grid.vtx[9]', 'grid.vtx[10]', 'grid.vtx[11]', 'grid.vtx[12]', 'grid.vtx[13]', 'grid.vtx[14]', 'grid.vtx[15]', 'grid.vtx[16]', 'grid.vtx[17]', 'grid.vtx[18]', 'grid.vtx[19]', 'grid.vtx[20]', 'grid.vtx[21]', 'grid.vtx[22]', 'grid.vtx[23]', 'grid.vtx[24]')

- note: mel:ConvertSelectionToUVs is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UVs menu operator (runtime command ConvertSelectionToUVs)
- note: ls -sl: Maya ['grid.map[6:7]', 'grid.map[11:12]'], ours ['grid.vtx[0:24]']

### 940_se_convert_vertex_perimeter: PASS

Select > Convert Selection > To Vertex Perimeter (ConvertSelectionToVertexPerimeter) from grid.f[5:6].


- note: mel:ConvertSelectionToVertexPerimeter is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Vertex Perimeter menu operator (runtime command ConvertSelectionToVertexPerimeter)

### 941_se_convert_edge_perimeter: PASS

Select > Convert Selection > To Edge Perimeter (ConvertSelectionToEdgePerimeter) from grid.f[5:6].


- note: mel:ConvertSelectionToEdgePerimeter is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Perimeter menu operator (runtime command ConvertSelectionToEdgePerimeter)

### 942_se_convert_face_perimeter: PASS

Select > Convert Selection > To Face Perimeter (ConvertSelectionToFacePerimeter) from grid.f[5:6].


- note: mel:ConvertSelectionToFacePerimeter is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Face Perimeter menu operator (runtime command ConvertSelectionToFacePerimeter)

### 943_se_convert_contained_edges: PASS

Select > Convert Selection > To Contained Edges (ConvertSelectionToContainedEdges) from grid.vtx[6:7].


- note: mel:ConvertSelectionToContainedEdges is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Contained Edges menu operator (runtime command ConvertSelectionToContainedEdges)

### 944_se_convert_contained_faces: PASS

Select > Convert Selection > To Contained Faces (ConvertSelectionToContainedFaces) from grid.vtx[5:6]", g + ".vtx[10:11].


- note: mel:ConvertSelectionToContainedFaces is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Contained Faces menu operator (runtime command ConvertSelectionToContainedFaces)

### 945_se_convert_shell: PASS

Select > Convert Selection > To Shell (ConvertSelectionToShell) from grid.f[5].


- note: mel:ConvertSelectionToShell is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Shell menu operator (runtime command ConvertSelectionToShell)

### 946_se_convert_uv_shell: FAIL

Select > Convert Selection > To UV Shell (ConvertSelectionToUVShell) from grid.map[6].

- error in ours: RuntimeError: select: components of type ['map'] are not supported
- query out_sel: Maya ('grid.map[0]', 'grid.map[1]', 'grid.map[2]', 'grid.map[3]', 'grid.map[4]', 'grid.map[5]', 'grid.map[6]', 'grid.map[7]', 'grid.map[8]', 'grid.map[9]', 'grid.map[10]', 'grid.map[11]', 'grid.map[12]', 'grid.map[13]', 'grid.map[14]', 'grid.map[15]', 'grid.map[16]', 'grid.map[17]', 'grid.map[18]', 'grid.map[19]', 'grid.map[20]', 'grid.map[21]', 'grid.map[22]', 'grid.map[23]', 'grid.map[24]'), ours not reached

- note: ls -sl: Maya ['grid.map[0:24]'], ours ['grid']

### 947_se_convert_uv_shell_border: FAIL

Select > Convert Selection > To UV Shell Border (ConvertSelectionToUVShellBorder) from grid.map[6].

- error in ours: RuntimeError: select: components of type ['map'] are not supported
- query out_sel: Maya ('grid.map[0]', 'grid.map[1]', 'grid.map[2]', 'grid.map[3]', 'grid.map[4]', 'grid.map[5]', 'grid.map[9]', 'grid.map[10]', 'grid.map[14]', 'grid.map[15]', 'grid.map[19]', 'grid.map[20]', 'grid.map[21]', 'grid.map[22]', 'grid.map[23]', 'grid.map[24]'), ours not reached

- note: ls -sl: Maya ['grid.map[0:5]', 'grid.map[9:10]', 'grid.map[14:15]', 'grid.map[19:24]'], ours ['grid']

### 948_se_convert_uv_perimeter: FAIL

Select > Convert Selection > To UV Perimeter (ConvertSelectionToUVPerimeter) from grid.f[5:6].

- query out_sel: Maya ('grid.map[6]', 'grid.map[7]', 'grid.map[8]', 'grid.map[11]', 'grid.map[12]', 'grid.map[13]'), ours ('grid.vtx[0]', 'grid.vtx[1]', 'grid.vtx[2]', 'grid.vtx[3]', 'grid.vtx[4]', 'grid.vtx[5]', 'grid.vtx[6]', 'grid.vtx[7]', 'grid.vtx[8]', 'grid.vtx[9]', 'grid.vtx[10]', 'grid.vtx[11]', 'grid.vtx[12]', 'grid.vtx[13]', 'grid.vtx[14]', 'grid.vtx[15]', 'grid.vtx[16]', 'grid.vtx[17]', 'grid.vtx[18]', 'grid.vtx[19]', 'grid.vtx[20]', 'grid.vtx[21]', 'grid.vtx[22]', 'grid.vtx[23]', 'grid.vtx[24]')

- note: mel:ConvertSelectionToUVPerimeter is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UV Perimeter menu operator (runtime command ConvertSelectionToUVPerimeter)
- note: ls -sl: Maya ['grid.map[6:8]', 'grid.map[11:13]'], ours ['grid.vtx[0:24]']

### 949_se_convert_uv_edge_loop: PASS

Select > Convert Selection > To UV Edge Loop (ConvertSelectionToUVEdgeLoop) from grid.e[16].


- note: mel:ConvertSelectionToUVEdgeLoop is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UV Edge Loop menu operator (runtime command ConvertSelectionToUVEdgeLoop)

### 950_se_convert_edge_loop: PASS

Select > Convert Selection > To Edge Loop (SelectEdgeLoopSp) from grid.e[16].


- note: mel:SelectEdgeLoopSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Loop menu operator (runtime command SelectEdgeLoopSp)

### 951_se_convert_edge_ring: PASS

Select > Convert Selection > To Edge Ring (SelectEdgeRingSp) from grid.e[16].


- note: mel:SelectEdgeRingSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Ring menu operator (runtime command SelectEdgeRingSp)

### 952_se_curve_all_cvs: FAIL

Select > All CVs (SelectCurveCVsAll) on a 5-CV curve.

- unsupported: mel SelectCurveCVsAll
- query out_sel: Maya ('crv.cv[0]', 'crv.cv[1]', 'crv.cv[2]', 'crv.cv[3]', 'crv.cv[4]'), ours not reached

- note: ls -sl: Maya ['crv.cv[0:4]'], ours ['crv']

### 953_se_curve_first_cv: FAIL

Select > First CV (SelectCurveCVsFirst) on a 5-CV curve.

- unsupported: mel SelectCurveCVsFirst
- query out_sel: Maya ('crv.cv[0]'), ours not reached

- note: ls -sl: Maya ['crv.cv[0]'], ours ['crv']

### 954_se_curve_last_cv: FAIL

Select > Last CV (SelectCurveCVsLast) on a 5-CV curve.

- unsupported: mel SelectCurveCVsLast
- query out_sel: Maya ('crv.cv[4]'), ours not reached

- note: ls -sl: Maya ['crv.cv[4]'], ours ['crv']

### 955_se_cv_selection_boundary: FAIL

Select > CV Selection Boundary (nurbsSelect -borderSelection) on a NURBS plane's CV block.

- error in ours: RuntimeError: Components are not supported: srf.cv[1:5][1:5]
- query out_sel: Maya ('srf.cv[1][1]', 'srf.cv[1][2]', 'srf.cv[1][3]', 'srf.cv[1][4]', 'srf.cv[1][5]', 'srf.cv[2][1]', 'srf.cv[2][5]', 'srf.cv[3][1]', 'srf.cv[3][5]', 'srf.cv[4][1]', 'srf.cv[4][5]', 'srf.cv[5][1]', 'srf.cv[5][2]', 'srf.cv[5][3]', 'srf.cv[5][4]', 'srf.cv[5][5]'), ours not reached

- note: ls -sl: Maya ['srf.cv[1][1:5]', 'srf.cv[2][1]', 'srf.cv[2][5]', 'srf.cv[3][1]', 'srf.cv[3][5]', 'srf.cv[4][1]', 'srf.cv[4][5]', 'srf.cv[5][1:5]'], ours ['srf']

### 956_se_surface_border: FAIL

Select > Surface Border on a NURBS plane.

- unsupported: mel SelectSurfaceBorder
- query out_sel: Maya ('srf.cv[0][0]', 'srf.cv[0][1]', 'srf.cv[0][2]', 'srf.cv[0][3]', 'srf.cv[0][4]', 'srf.cv[1][0]', 'srf.cv[1][4]', 'srf.cv[2][0]', 'srf.cv[2][4]', 'srf.cv[3][0]', 'srf.cv[3][4]', 'srf.cv[4][0]', 'srf.cv[4][1]', 'srf.cv[4][2]', 'srf.cv[4][3]', 'srf.cv[4][4]'), ours not reached

- note: ls -sl: Maya ['srf.cv[0][0:4]', 'srf.cv[1][0]', 'srf.cv[1][4]', 'srf.cv[2][0]', 'srf.cv[2][4]', 'srf.cv[3][0]', 'srf.cv[3][4]', 'srf.cv[4][0:4]'], ours ['srf']

### 957_de_nonlinear_flare: FAIL

Deform > Nonlinear > Flare (nonLinear -type flare, curve=0.5) on a 4-unit cylinder: deformed points.

- unsupported: nonLinear: Invalid flag 'curve'
- query out_def: Maya ('flare1', 'flare1Handle'), ours not reached
- transforms missing in ours: flare1Handle
- cylShape: 42 of 54 vertices differ (max 0.25 cm)
-   vertex 27: Maya (-0.375, 0, 0.6495), ours (-0.25, -3.269e-08, 0.433)
-   vertex 25: Maya (-0.375, 0, -0.6495), ours (-0.25, 3.269e-08, -0.433)
-   vertex 26: Maya (-0.75, 0, -1.043e-07), ours (-0.5, 4.623e-24, -6.123e-17)
-   vertex 29: Maya (0.75, 0, 7.451e-09), ours (0.5, -9.246e-24, 1.225e-16)
-   vertex 24: Maya (0.375, 0, -0.6495), ours (0.25, 3.269e-08, -0.433)
-   vertex 28: Maya (0.375, 0, 0.6495), ours (0.25, -3.269e-08, 0.433)
-   vertex 21: Maya (-0.3655, -0.5, 0.633), ours (-0.25, -0.5, 0.433)
-   vertex 31: Maya (-0.3655, 0.5, -0.633), ours (-0.25, 0.5, -0.433)
-   ... 34 more
- cylShape history: Maya flare1, polyCylinder1, ours polyCylinder1
- selection: Maya ['flare1Handle'], ours ['cyl']

### 958_de_nonlinear_sine: PASS

Deform > Nonlinear > Sine (nonLinear -type sine, amplitude=0.3, wavelength=1) on a 4-unit cylinder: deformed points.


### 959_de_nonlinear_squash: PASS

Deform > Nonlinear > Squash (nonLinear -type squash, factor=-0.5) on a 4-unit cylinder: deformed points.


### 960_de_nonlinear_wave: PASS

Deform > Nonlinear > Wave (nonLinear -type wave, amplitude=0.2, wavelength=1) on a 4-unit cylinder: deformed points.


### 961_de_point_on_curve: FAIL

Deform > Point On Curve (pointCurveConstraint, history on) on edit point 1 of a curve, locator moved.

- unsupported: pointCurveConstraint
- query out_res: Maya ('locator1', 'leastSquaresModifier1'), ours not reached
- transforms missing in ours: locator1
- curveShape1: 3 of 6 CVs differ (max 2.709 cm)
-   cv 2: Maya (2, 2.709, 0), ours (2, 0, 0)
-   cv 1: Maya (0.6667, 1.161, 0), ours (0.6667, 0, 0)
-   cv 3: Maya (4, 0.774, 0), ours (4, 0, 0)
- selection: Maya ['locator1'], ours ['crv']

### 962_sk_insert_joint: FAIL

Skeleton > Insert Joints (insertJoint) under j1: a joint halfway to j2.

- unsupported: insertJoint
- query out_kids: Maya ('joint1'), ours not reached
- query out_new: Maya 'joint1', ours not reached
- transforms missing in ours: joint1
- j2 parent: Maya 'joint1', ours 'j1'
- selection: Maya ['joint1'], ours []

### 963_sk_remove_joint: PASS

Skeleton > Remove Joints (removeJoint j2): j3 reparented to j1, world position kept.


- note: removeJoint is not in the kit's cmds shim: run through the harness stand-in allset.remove_joint (Skeleton > Remove Joints)

### 964_sk_connect_joint: FAIL

Skeleton > Connect Joint (connectJoint -connectMode) of a second chain's root to j3.

- error in ours: RuntimeError: allset.connect_joint: {'CANCELLED'}
- query out_kids: Maya None, ours not reached
- k1 parent: Maya 'j2', ours None
- k1 translateX: Maya 0, ours 2; translateY: Maya 2, ours 5; translateZ: Maya -1, ours 3.775e-07
- k1 rotate_pivot_wsX: Maya 0, ours 2; rotate_pivot_wsY: Maya 4, ours 5
- k1 world position: Maya (0, 4, 0), ours (2, 5, 3.775e-07)
- k1 joint world position: Maya (0, 4, 0), ours (2, 5, 3.775e-07)
- k2 rotate_pivot_wsX: Maya 2, ours 4; rotate_pivot_wsY: Maya 4, ours 5
- k2 world position: Maya (2, 4, 0), ours (4, 5, 3.775e-07)
- k2 joint world position: Maya (2, 4, 0), ours (4, 5, 3.775e-07)
- selection: Maya [], ours ['j3']

- note: connectJoint is not in the kit's cmds shim: run through the harness stand-in allset.connect_joint (Skeleton > Connect Joint)

### 965_sk_connect_joint_parent: FAIL

Skeleton > Connect Joint (connectJoint -parentMode) of a second chain's root under j3.

- error in ours: RuntimeError: allset.connect_joint: {'CANCELLED'}
- query out_kids: Maya ('k1'), ours not reached
- k1 parent: Maya 'j3', ours None
- k1 translateY: Maya 1, ours 5
- selection: Maya [], ours ['j3']

- note: connectJoint is not in the kit's cmds shim: run through the harness stand-in allset.connect_joint (Skeleton > Connect Joint)

### 966_sk_disconnect_joint: FAIL

Skeleton > Disconnect Joint (disconnectJoint j2): j2 becomes a new root.

- unsupported: disconnectJoint
- query out_res: Maya '|j1|joint1', ours not reached
- query out_roots: Maya ('j1', 'j2', 'j3', 'joint1'), ours not reached
- transforms missing in ours: joint1
- j2 parent: Maya None, ours 'j1'

### 967_sk_reroot: FAIL

Skeleton > Reroot Skeleton (reroot j2): j2 becomes the root.

- query out_parent_j1: Maya ('j2'), ours None
- j1 parent: Maya 'j2', ours None
- j1 translateY: Maya -2, ours 2; translateZ: Maya -1, ours 1
- j1 rotate_pivot_wsY: Maya 0, ours 2; rotate_pivot_wsZ: Maya 0, ours 1
- j1 world position: Maya (0, 0, 0), ours (0, 2, 1)
- j1 joint world position: Maya (0, 0, 0), ours (0, 2, 1)

- note: reroot is not in the kit's cmds shim: run through the harness stand-in allset.reroot_skeleton (Skeleton > Reroot Skeleton)

### 968_sk_label_sides: FAIL

Skeleton > Joint Labelling > Label Left / Right / Center / None (joint side attribute).

- error in ours: RuntimeError: setAttr: 'j1.side' of a joint can't be set by script in Maya Workflow Kit
- query out_sides: Maya (0, 1, 2, 3), ours not reached

### 969_sk_label_types: FAIL

Skeleton > Joint Labelling > Label Root ... Foot Thumb (joint type attribute, one joint each).

- error in ours: RuntimeError: setAttr: 'lab0.type' of a joint can't be set by script in Maya Workflow Kit
- query out_types: Maya (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29), ours ()
- transforms missing in ours: lab1, lab2, lab3, lab4, lab5, lab6, lab7, lab8, lab9, lab10, lab11, lab12, lab13, lab14, lab15, lab16, lab17, lab18, lab19, lab20, lab21, lab22, lab23, lab24
- selection: Maya [], ours ['lab0']

### 970_sk_ik_spline: FAIL

Skeleton > Create IK Spline Handle (ikHandle -solver ikSplineSolver, auto curve) on a 4-joint chain.

- error in ours: RuntimeError: ikHandle: solver ikSplineSolver is not supported (ikRPsolver, ikSCsolver)
- query out_ik: Maya ('spik', 'effector1', 'curve1'), ours not reached
- query out_tip: Maya (1.6445, 5.6211, 0), ours not reached
- transforms missing in ours: curve1, effector1, spik
- s0 rotateZ: Maya -2.1182, ours 0
- s0 world matrix axes: Maya (0.9993, -0.037, 0, 0, 0.037, 0.9993, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- s1 rotateZ: Maya -12.101, ours 0
- s1 rotate_pivot_wsX: Maya 0.0739, ours 0; rotate_pivot_wsY: Maya 1.9986, ours 2
- s1 world matrix axes: Maya (0.9694, -0.2456, 0, 0, 0.2456, 0.9694, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- s1 world position: Maya (0.0739, 1.9986, 0), ours (0, 2, 1.51e-07)
- s1 joint world position: Maya (0.0739, 1.9986, 0), ours (0, 2, 1.51e-07)
- s2 rotateZ: Maya -18.4422, ours 0
- s2 rotate_pivot_wsX: Maya 0.5652, ours 0; rotate_pivot_wsY: Maya 3.9374, ours 4
- s2 world matrix axes: Maya (0.8419, -0.5397, 0, 0, 0.5397, 0.8419, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- s2 world position: Maya (0.5652, 3.9374, 0), ours (0, 4, 3.02e-07)
- s2 joint world position: Maya (0.5652, 3.9374, 0), ours (0, 4, 3.02e-07)
- s3 rotate_pivot_wsX: Maya 1.6445, ours 0; rotate_pivot_wsY: Maya 5.6211, ours 6
- s3 world matrix axes: Maya (0.8419, -0.5397, 0, 0, 0.5397, 0.8419, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- s3 world position: Maya (1.6445, 5.6211, 0), ours (0, 6, 4.53e-07)
- s3 joint world position: Maya (1.6445, 5.6211, 0), ours (0, 6, 4.53e-07)
- NURBS curveShape1 (curve1) missing in ours
- selection: Maya ['spik'], ours []

### 971_sk_set_preferred_angle: FAIL

Skeleton > Set Preferred Angle (joint -edit -setPreferredAngles -children) after bending j2.

- unsupported: joint: Invalid flag 'setPreferredAngles'
- query out_pa: Maya (0, 0, 30), ours not reached

### 972_sk_assume_preferred_angle: FAIL

Skeleton > Assume Preferred Angle (joint -edit -assumePreferredAngles -children).

- error in ours: RuntimeError: setAttr: 'j2.preferredAngle' of a joint can't be set by script in Maya Workflow Kit
- query out_r: Maya (0, 0, 40), ours not reached
- j2 rotateZ: Maya 40, ours 0
- j2 world matrix axes: Maya (0.766, 0.6428, 0, 0, -0.6428, 0.766, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 2.98e-08, 0, 0, -5.96e-08, 1)
- j3 rotate_pivot_wsX: Maya -1.2856, ours 0; rotate_pivot_wsY: Maya 3.5321, ours 4
- j3 world matrix axes: Maya (0.766, 0.6428, 0, 0, -0.6428, 0.766, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 7.105e-15, 0, 0, 2.98e-08, 1)
- j3 world position: Maya (-1.2856, 3.5321, 0), ours (0, 4, 1.828e-07)
- j3 joint world position: Maya (-1.2856, 3.5321, 0), ours (0, 4, 1.828e-07)

### 973_sk_disable_ik_handle: FAIL

Skeleton > Disable Selected IK Handles (ikHandle -edit -disableHandles) then the handle moved.

- unsupported: ikHandle: Invalid flag 'edit'
- query out_tip: Maya (0, 4, 0), ours not reached
- ikh translateX: Maya 1, ours 0; translateY: Maya 3, ours 4

### 974_sk_enable_ik_handle: FAIL

Skeleton > Enable Selected IK Handles (ikHandle -edit -enableHandles) after disabling.

- unsupported: ikHandle: Invalid flag 'edit'
- query out_tip: Maya (1, 3, 0), ours not reached
- effector1 rotate_pivot_wsX: Maya 1, ours 3.553e-15; rotate_pivot_wsY: Maya 3, ours 4
- effector1 world matrix axes: Maya (0.9487, -0.3162, 1.388e-17, 0, 0.3, 0.9, -0.3162, 0, 0.1, 0.3, 0.9487), ours (1, -6.132e-16, -4.887e-08, 0, 1.639e-15, 1, 8.941e-08, 0, 4.887e-08, -2.384e-07, 1)
- effector1 world position: Maya (1, 3, 0), ours (2.273e-15, 4, 7.192e-07)
- ikh translateX: Maya 1, ours 0; translateY: Maya 3, ours 4
- ikh rotate_pivot_wsX: Maya 1, ours 0; rotate_pivot_wsY: Maya 3, ours 4
- ikh world position: Maya (1, 3, 0), ours (0, 4, 1.828e-07)
- j1 rotateX: Maya 18.4349, ours -1.451e-05; rotateZ: Maya -18.4349, ours -1.433e-13
- j1 world matrix axes: Maya (0.9487, -0.3162, 1.388e-17, 0, 0.3, 0.9, 0.3162, 0, -0.1, -0.3, 0.9487), ours (1, -1.639e-15, -4.887e-08, 0, -9.019e-15, 1, -8.941e-08, 0, 4.887e-08, 4.172e-07, 1)
- j2 rotateX: Maya -36.8699, ours 2.305e-05
- j2 rotate_pivot_wsX: Maya 0.5, ours 4.887e-08; rotate_pivot_wsY: Maya 1.5, ours 2; rotate_pivot_wsZ: Maya 1.5811, ours 1
- j2 world matrix axes: Maya (0.9487, -0.3162, 1.388e-17, 0, 0.3, 0.9, -0.3162, 0, 0.1, 0.3, 0.9487), ours (1, -1.639e-15, -4.887e-08, 0, -1.369e-16, 1, 8.941e-08, 0, 4.887e-08, -2.086e-07, 1)
- j2 world position: Maya (0.5, 1.5, 1.5811), ours (4.887e-08, 2, 1)
- j2 joint world position: Maya (0.5, 1.5, 1.5811), ours (4.887e-08, 2, 1)
- j3 rotate_pivot_wsX: Maya 1, ours 0; rotate_pivot_wsY: Maya 3, ours 4
- j3 world matrix axes: Maya (0.9487, -0.3162, 1.388e-17, 0, 0.3, 0.9, -0.3162, 0, 0.1, 0.3, 0.9487), ours (1, -3.731e-15, -4.887e-08, 0, -5.466e-15, 1, 2.132e-14, 0, 4.887e-08, -5.96e-08, 1)
- j3 world position: Maya (1, 3, 0), ours (0, 4, 5.404e-07)
- j3 joint world position: Maya (1, 3, 0), ours (0, 4, 5.404e-07)

### 975_sn_unbind: PASS

Skin > Unbind Skin (default options) on a bound cylinder after bending j2.


- note: mel:DetachSkin is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Unbind Skin menu operator (runtime command DetachSkin)

### 976_sn_go_to_bind_pose: FAIL

Skin > Go to Bind Pose (dagPose -restore -global -bindPose) after bending j2.

- unsupported: dagPose
- query out_r: Maya (0, 0, 0), ours not reached
- j2 rotateZ: Maya 0, ours 30
- j2 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (0.866, 0.5, -2.478e-08, 0, -0.5, 0.866, -1.076e-07, 0, -3.232e-08, 1.055e-07, 1)
- j3 rotate_pivot_wsX: Maya 0, ours -1; rotate_pivot_wsY: Maya 4, ours 3.7321
- j3 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (0.866, 0.5, -2.478e-08, 0, -0.5, 0.866, -1.076e-07, 0, -3.232e-08, 1.055e-07, 1)
- j3 world position: Maya (0, 4, 0), ours (-1, 3.7321, 8.689e-08)
- j3 joint world position: Maya (0, 4, 0), ours (-1, 3.7321, 8.689e-08)
- limbShape: 30 of 30 vertices differ (max 0.5336 cm)
-   vertex 26: Maya (-0.5, 4, -7.451e-08), ours (-0.9665, 3.741, 2.006e-07)
-   vertex 29: Maya (0.5, 4, 0), ours (-0.0335, 3.991, 1.882e-07)
-   vertex 24: Maya (0.25, 4, -0.433), ours (-0.2667, 3.9285, -0.433)
-   vertex 25: Maya (-0.25, 4, -0.433), ours (-0.7333, 3.8035, -0.433)
-   vertex 28: Maya (0.25, 4, 0.433), ours (-0.2667, 3.9285, 0.433)
-   vertex 27: Maya (-0.25, 4, 0.433), ours (-0.7333, 3.8035, 0.433)
-   vertex 2: Maya (-0.5, 0, -7.451e-08), ours (-0.4317, 0.0011, 1.456e-08)
-   vertex 5: Maya (0.5, 0, 0), ours (0.5597, 0.0332, 1.298e-08)
-   ... 22 more

### 977_sn_smooth_weights: FAIL

Skin > Smooth Skin Weights (default options) on all vertices of a bound cylinder.

- query out_w: Maya (0.4981, 0.5, 0.0019), ours (0.9966, 0.0034, 0)
- limbShape: skin weights differ on 30 of 30 vertices
-   vertex 0: Maya (('j1', 0.9945), ('j2', 0.0055)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 1: Maya (('j1', 0.9945), ('j2', 0.0055)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 2: Maya (('j1', 0.9945), ('j2', 0.0055)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 3: Maya (('j1', 0.9945), ('j2', 0.0055)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 4: Maya (('j1', 0.9945), ('j2', 0.0055)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 5: Maya (('j1', 0.9945), ('j2', 0.0055)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 6: Maya (('j1', 0.9402), ('j2', 0.0598)), ours (('j1', 0.9821), ('j2', 0.0179))
-   vertex 7: Maya (('j1', 0.9402), ('j2', 0.0598)), ours (('j1', 0.9821), ('j2', 0.0179))
-   ... 22 more

- note: mel:SmoothSkinWeights is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Smooth Skin Weights menu operator (runtime command SmoothSkinWeights)

### 978_sn_add_influence: FAIL

Skin > Edit Influences > Add Influence (skinCluster -addInfluence, weight 0) of a new joint.

- unsupported: skinCluster: Invalid flag 'addInfluence'
- query out_inf: Maya ('j1', 'j2', 'j3', 'j4'), ours not reached
- query out_w: Maya (0.5, 0.5, 0, 0), ours not reached
- limbShape skin influences: Maya ['j1', 'j2', 'j3', 'j4'], ours ['j1', 'j2', 'j3']
- limbShape: skin weights differ on 30 of 30 vertices
-   vertex 0: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 1: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 2: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 3: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 4: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 5: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 6: Maya (('j1', 0.9615), ('j2', 0.0385)), ours (('j1', 0.9821), ('j2', 0.0179))
-   vertex 7: Maya (('j1', 0.9615), ('j2', 0.0385)), ours (('j1', 0.9821), ('j2', 0.0179))
-   ... 22 more
- selection: Maya ['j4'], ours []

### 979_sn_remove_influence: FAIL

Skin > Edit Influences > Remove Influence (skinCluster -removeInfluence j3).

- unsupported: skinCluster: Invalid flag 'removeInfluence'
- query out_inf: Maya ('j1', 'j2'), ours not reached
- query out_w: Maya (0, 1), ours not reached
- limbShape skin influences: Maya ['j1', 'j2'], ours ['j1', 'j2', 'j3']
- limbShape: skin weights differ on 30 of 30 vertices
-   vertex 0: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 1: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 2: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 3: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 4: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 5: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j1', 0.936), ('j2', 0.064))
-   vertex 6: Maya (('j1', 0.9615), ('j2', 0.0385)), ours (('j1', 0.9821), ('j2', 0.0179))
-   vertex 7: Maya (('j1', 0.9615), ('j2', 0.0385)), ours (('j1', 0.9821), ('j2', 0.0179))
-   ... 22 more

### 980_sn_remove_unused_influences: FAIL

Skin > Edit Influences > Remove Unused Influences with one far joint that has no weight.

- unsupported: skinCluster: Invalid flag 'addInfluence'
- query out_inf: Maya ('j1', 'j2', 'j3'), ours not reached
- selection: Maya ['limb'], ours []

### 981_sn_reset_default_weights: FAIL

Skin > Reset Default Weights (skinPercent -resetToDefault) after setting weights by hand.

- error in ours: RuntimeError: skinPercent: -resetToDefault is not supported in Maya Workflow Kit
- query out_w: Maya (0.9966, 0.0034, 0), ours not reached
- limbShape: skin weights differ on 30 of 30 vertices
-   vertex 0: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j3', 1))
-   vertex 1: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j3', 1))
-   vertex 2: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j3', 1))
-   vertex 3: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j3', 1))
-   vertex 4: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j3', 1))
-   vertex 5: Maya (('j1', 0.9966), ('j2', 0.0034)), ours (('j3', 1))
-   vertex 6: Maya (('j1', 0.9615), ('j2', 0.0385)), ours (('j1', 0.9821), ('j2', 0.0179))
-   vertex 7: Maya (('j1', 0.9615), ('j2', 0.0385)), ours (('j1', 0.9821), ('j2', 0.0179))
-   ... 22 more

### 982_sn_normalize_mode_0: PASS

Skin > Normalize Weights > Disable Weight Normalization (skinCluster.normalizeWeights = 0).


### 983_sn_normalize_mode_2: PASS

Skin > Normalize Weights > Enable Weight Post Normalization (skinCluster.normalizeWeights = 2).


### 984_sn_normalize_mode_1: PASS

Skin > Normalize Weights > Enable Weight Normalization (skinCluster.normalizeWeights = 1).


### 985_sn_normalize_weights: FAIL

Skin > Normalize Weights > Normalize Weights (skinCluster -forceNormalizeWeights) after post-mode edits.

- query out_w: Maya (0.9983, 0.0017, 0), ours (0.9398, 0.0602, 0)

### 986_cn_point_on_poly: FAIL

Constrain > Point On Poly (pointOnPolyConstraint) of a locator to vertex 2 of a moved plane.

- unsupported: pointOnPolyConstraint
- query out_con: Maya ('loc_pointOnPolyConstraint1'), ours not reached
- query out_p: Maya (-1, 2, 2), ours not reached
- loc translateX: Maya -1, ours 0; translateY: Maya 2, ours 0; translateZ: Maya 2, ours -0
- loc rotate_pivot_wsX: Maya -1, ours 0; rotate_pivot_wsY: Maya 2, ours 0; rotate_pivot_wsZ: Maya 2, ours -0
- loc world position: Maya (-1, 2, 2), ours (0, 0, 0)
- constraints (owner, type): Maya [('loc', 'pointOnPolyConstraint')], ours []

- note: constraint names: Maya ['loc_pointOnPolyConstraint1'], ours []

### 987_cn_attach_motion_path: FAIL

Constrain > Motion Paths > Attach to Motion Path (pathAnimation, follow, start 1 end 24): position at 12.

- box rotateX: Maya -79.4485, ours 6.493e-06; rotateY: Maya -90, ours -3.971e-06; rotateZ: Maya 0, ours 10.5517
- box world matrix axes: Maya (2.22e-16, 5.551e-17, 1, 0, 0.9831, 0.1831, -2.22e-16, 0, -0.1831, 0.9831, 0), ours (0.9831, 0.1831, 6.93e-08, 0, -0.1831, 0.9831, 1.133e-07, 0, -4.738e-08, -1.241e-07, 1)
- boxShape: same shape, different vertex order (6 of 8 vertices; Maya->ours 0->4, 1->2, 2->5, 4->7, 5->1, 7->0)
- boxShape: same faces, different face ids (6 of 6 faces; Maya->ours 0->1, 1->4, 2->3, 3->5, 4->0, 5->2)
- boxShape: same edges, different edge ids (12 of 12 edges)
- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25)), ours ((0.33, 0.5), (0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5))
-   face 1 UVs: Maya ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5)), ours ((1, 0.25), (0.6633, 0.25), (0.6633, 0), (1, 0))
-   face 2 UVs: Maya ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75)), ours ((0.6633, 0.75), (0.6633, 1), (0.33, 1), (0.33, 0.75))
-   face 3 UVs: Maya ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
-   face 4 UVs: Maya ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25)), ours ((0.33, 0.25), (0.33, 0), (0.6633, 0), (0.6633, 0.25))
-   face 5 UVs: Maya ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25)), ours ((0.33, 0.75), (0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75))

### 988_ky_set_key_translate: PASS

Key > Set Key on Translate (setKeyframe -attribute translate) on a moved cube.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 989_ky_set_key_rotate: PASS

Key > Set Key on Rotate (setKeyframe -attribute rotate) on a moved cube.


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 990_ky_set_key_scale: PASS

Key > Set Key on Scale (setKeyframe -attribute scale) on a moved cube.


- note: box.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 991_ky_set_key_animated: PASS

Key > Set Key on Animated (setKeyframe -animated) keys only the channels that have curves.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 992_ky_insert_key_translate: PASS

Key > Insert Key on Translate (setKeyframe -insert -attribute translate) at 5 between keys at 1 and 10.


- note: box.translateX tangents: Maya fixed/fixed, ours free/free
- note: box.translateY tangents: Maya fixed/fixed, ours free/free
- note: box.translateZ tangents: Maya fixed/fixed, ours free/free

### 993_ky_insert_key_rotate: PASS

Key > Insert Key on Rotate (setKeyframe -insert -attribute rotate) at 5 between keys at 1 and 10.


- note: box.rotateX tangents: Maya fixed/fixed, ours free/free
- note: box.rotateY tangents: Maya fixed/fixed, ours free/free
- note: box.rotateZ tangents: Maya fixed/fixed, ours free/free

### 994_ky_insert_key_scale: PASS

Key > Insert Key on Scale (setKeyframe -insert -attribute scale) at 5 between keys at 1 and 10.


- note: box.scaleX tangents: Maya fixed/fixed, ours free/free
- note: box.scaleY tangents: Maya fixed/fixed, ours free/free
- note: box.scaleZ tangents: Maya fixed/fixed, ours free/free

### 995_pb_next_key: PASS

Playback > Next Key (currentTime -edit `findKeyframe -which next`) from frame 5.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 996_pb_prev_key: PASS

Playback > Prev Key (currentTime -edit `findKeyframe -which previous`) from frame 10.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 997_pb_next_frame: PASS

Playback > Next Frame (NextFrame) from frame 5.


- note: mel:NextFrame is not in the kit's cmds shim: run through the harness stand-in the kit's Playback > Next Frame menu operator (runtime command NextFrame)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 998_pb_prev_frame: PASS

Playback > Prev Frame (PreviousFrame) from frame 5.


- note: mel:PreviousFrame is not in the kit's cmds shim: run through the harness stand-in the kit's Playback > Prev Frame menu operator (runtime command PreviousFrame)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 999_pb_play_range_start: PASS

Playback > Play Range Start (GoToMinFrame) from frame 7.


- note: mel:GoToMinFrame is not in the kit's cmds shim: run through the harness stand-in the kit's Playback > Play Range Start menu operator (runtime command GoToMinFrame)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
