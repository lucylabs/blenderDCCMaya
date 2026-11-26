# Maya parity report

Generated 2026-11-26T21:25:48. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T15:26:00).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 01_poly_cube | PASS | 0 |  |  |
| 02_poly_sphere | PASS | 0 |  |  |
| 03_poly_cylinder | PASS | 0 |  |  |
| 04_poly_plane | PASS | 0 |  |  |
| 05_poly_cone | PASS | 0 |  |  |
| 06_poly_torus | PASS | 0 |  |  |
| 07_transforms | PASS | 0 |  |  |
| 08_parenting | PASS | 0 |  |  |
| 09_duplicate | PASS | 0 |  |  |
| 1000_pb_play_range_end | PASS | 0 | adapter |  |
| 1001_pb_loop_once | PASS | 0 |  |  |
| 1002_pb_loop_oscillate | PASS | 0 |  |  |
| 1003_pb_loop_continuous | PASS | 0 |  |  |
| 1004_pb_speed_free | PASS | 0 |  |  |
| 1005_pb_speed_max_realtime | PASS | 0 |  |  |
| 1006_pb_speed_realtime | PASS | 0 |  |  |
| 1007_pb_range_min_max | PASS | 0 | adapter |  |
| 1008_cv_bend | PASS | 0 | adapter |  |
| 1009_cv_curl | PASS | 0 | adapter |  |
| 100_uv_layout_u3d | LIMIT | 7 |  | #486, #150 |
| 1010_cv_scale_curvature | PASS | 0 | adapter |  |
| 1011_cv_straighten | PASS | 0 | adapter |  |
| 1012_cv_lock_length | PASS | 0 |  |  |
| 1013_cv_unlock_length | PASS | 0 |  |  |
| 1014_cv_duplicate_surface_curves | PASS | 0 |  |  |
| 1015_cv_cv_hardness | PASS | 0 |  |  |
| 1016_cv_fit_bspline | PASS | 0 |  |  |
| 1017_cv_intersect | PASS | 0 |  |  |
| 1018_cv_bezier_preset_corner | PASS | 0 |  |  |
| 1019_cv_bezier_preset_bezier | PASS | 0 |  |  |
| 101_uv_normalize | PASS | 0 |  |  |
| 1020_cv_bezier_smooth_tangents | PASS | 0 |  |  |
| 1021_cv_bezier_even_tangents | PASS | 0 |  |  |
| 1022_sf_duplicate_nurbs_patch | PASS | 0 |  |  |
| 1023_sf_attach | PASS | 0 |  |  |
| 1024_sf_detach | PASS | 0 |  |  |
| 1025_sf_open_close | PASS | 0 |  |  |
| 1026_sf_bevel_plus | PASS | 0 |  |  |
| 1027_dp_hide_unselected | PASS | 0 | adapter |  |
| 1028_dp_hide_all | PASS | 0 | adapter |  |
| 1029_dp_toggle_show_hide | PASS | 0 | adapter |  |
| 102_uv_unfold | LIMIT | 5 |  | #485, #504 |
| 1030_dp_untemplate | PASS | 0 | adapter |  |
| 1031_dp_bounding_box | PASS | 0 |  |  |
| 1032_dp_local_rotation_axes | PASS | 0 |  |  |
| 1033_dp_wireframe_color | PASS | 0 |  |  |
| 1034_dp_wireframe_color_index | PASS | 0 |  |  |
| 1035_dp_poly_face_normals | PASS | 0 |  |  |
| 1036_dp_poly_vertex_normals | PASS | 0 |  |  |
| 1037_dp_poly_soft_hard_edges | PASS | 0 |  |  |
| 1038_dp_poly_standard_edges | PASS | 0 |  |  |
| 1039_dp_poly_hard_edges_color | PASS | 0 |  |  |
| 103_uv_optimize | LIMIT | 5 |  | #498, #510, #521 |
| 1040_dp_poly_texture_border_edges | PASS | 0 |  |  |
| 1041_dp_poly_face_centers | PASS | 0 |  |  |
| 1042_dp_joint_size | PASS | 0 |  |  |
| 1043_br_taper_ct1_t025 | PASS | 0 |  | #337 |
| 1044_br_taper_ct1_t05 | PASS | 0 |  | #337 |
| 1045_br_taper_ct1_t10 | PASS | 0 |  | #337 |
| 1046_br_taper_ct1_t15 | PASS | 0 |  | #337 |
| 1047_br_taper_ct1_t20 | PASS | 0 |  | #337 |
| 1048_br_taper_ct2_t025 | PASS | 0 |  | #337 |
| 1049_br_taper_ct2_t05 | PASS | 0 |  | #337 |
| 104_tangent_linear | PASS | 0 |  | #471 |
| 1050_br_taper_ct2_t10 | PASS | 0 |  | #337 |
| 1051_br_taper_ct2_t15 | PASS | 0 |  | #337 |
| 1052_br_taper_ct2_t20 | PASS | 0 |  | #337 |
| 105_tangent_flat_step | PASS | 0 |  | #210 |
| 106_tangent_spline_clamped | PASS | 0 |  | #210, #151 |
| 107_tangent_default_auto | PASS | 0 |  | #151 |
| 108_copy_paste_keys | PASS | 0 |  | #467 |
| 109_paste_time_offset | PASS | 0 |  | #467 |
| 10_freeze_reset_pivot | PASS | 0 |  |  |
| 110_keyframe_relative | PASS | 0 |  |  |
| 111_parent_constraint_mo | PASS | 0 |  | #280, #329 |
| 1126_dp_show_lights | PASS | 0 | adapter |  |
| 1127_dp_show_cameras | PASS | 0 | adapter |  |
| 1129_ed_delete_all_nondeformer_history | PASS | 0 | adapter |  |
| 112_parent_constraint_nomo | PASS | 0 |  | #280 |
| 1130_ed_delete_all_sg_materials | PASS | 0 | adapter |  |
| 1131_cr_free_image_plane | PASS | 0 |  |  |
| 1132_ed_delete_all_image_planes | PASS | 0 |  |  |
| 1133_mo_bake_pivot | PASS | 0 | adapter |  |
| 1134_mo_replace_objects | PASS | 0 | adapter |  |
| 1136_mo_make_live | PASS | 0 |  |  |
| 1137_me_bool_slice | LIMIT | 2 |  |  |
| 1138_me_bool_hole_punch | LIMIT | 3 |  |  |
| 1139_me_bool_cut_out | LIMIT | 3 |  |  |
| 113_point_constraint | PASS | 0 |  | #280 |
| 1140_me_bool_split_edges | PASS | 0 |  |  |
| 1141_me_conform | PASS | 0 |  |  |
| 1142_me_clipboard_uvs | LIMIT | 1 |  |  |
| 1143_em_symmetrize | PASS | 0 |  |  |
| 1144_em_flip | PASS | 0 |  |  |
| 1145_em_transform_face | PASS | 0 |  |  |
| 1146_em_transform_vertex | PASS | 0 |  |  |
| 1147_cv_align | PASS | 0 |  |  |
| 1148_cv_cut | PASS | 0 |  |  |
| 114_orient_constraint | PASS | 0 |  | #280, #168 |
| 1150_cn_set_rest_position | PASS | 0 |  |  |
| 1151_ct_tag_controller | PASS | 0 |  |  |
| 1152_ct_parent_controller | PASS | 0 |  |  |
| 1153_ct_subcharacter | PASS | 0 |  |  |
| 1154_ky_hold_current_keys | PASS | 0 |  |  |
| 1155_ky_set_ikfk_key | PASS | 0 | adapter |  |
| 1156_sk_label_from_names | PASS | 0 |  |  |
| 1157_sk_rename_from_labels | PASS | 0 |  |  |
| 1158_sk_show_all_labels | PASS | 0 |  |  |
| 1159_sk_hide_all_labels | PASS | 0 |  |  |
| 115_skin_bind | PASS | 0 |  | #94, #97 |
| 1160_sk_toggle_selected_labels | PASS | 0 |  |  |
| 1161_vi_animation_snapshot | PASS | 0 |  |  |
| 1164_ls_assign_new_material | PASS | 0 |  |  |
| 1165_ls_assign_existing_material | PASS | 0 |  |  |
| 1166_rs_resolution | PASS | 0 |  |  |
| 1167_rs_frame_range | PASS | 0 |  |  |
| 1168_rs_defaults | PASS | 0 |  |  |
| 1169_rs_file_prefix | PASS | 0 |  |  |
| 116_skin_percent_set | PASS | 0 |  | #20, #134 |
| 1170_rs_renderable_camera | PASS | 0 |  |  |
| 1171_ge_tangent_autoease | PASS | 0 |  |  |
| 1172_ge_tangent_automix | PASS | 0 |  |  |
| 1173_ge_tangent_autocustom | PASS | 0 |  |  |
| 1174_ge_tangent_auto | PASS | 0 |  |  |
| 1175_ge_tangent_stepnext | PASS | 0 |  |  |
| 1176_ge_tangent_fixed | PASS | 0 |  |  |
| 1177_ge_tangent_plateau | PASS | 0 |  |  |
| 1178_ge_tangent_step | PASS | 0 |  |  |
| 1179_ge_tangent_flat | PASS | 0 |  |  |
| 117_blendshape | PASS | 0 |  | #137 |
| 1180_ge_tangent_linear | PASS | 0 |  |  |
| 1181_ge_tangent_clamped | PASS | 0 |  |  |
| 1182_ge_tangent_spline | PASS | 0 |  |  |
| 1183_ge_in_tangent_linear | PASS | 0 |  |  |
| 1184_ge_in_tangent_flat | PASS | 0 |  |  |
| 1185_ge_in_tangent_plateau | PASS | 0 |  |  |
| 1186_ge_in_tangent_spline | PASS | 0 |  |  |
| 1187_ge_out_tangent_linear | PASS | 0 |  |  |
| 1188_ge_out_tangent_flat | PASS | 0 |  |  |
| 1189_ge_out_tangent_step | PASS | 0 |  |  |
| 118_blendshape_key | PASS | 0 |  | #137 |
| 1190_ge_out_tangent_clamped | PASS | 0 |  |  |
| 1191_ge_default_in_linear | PASS | 0 |  |  |
| 1192_ge_default_out_flat | PASS | 0 |  |  |
| 1193_ge_default_out_step | PASS | 0 |  |  |
| 1194_ge_default_in_clamped | PASS | 0 |  |  |
| 1195_ge_break_tangents | PASS | 0 |  |  |
| 1196_ge_unify_tangents | PASS | 0 |  |  |
| 1197_ge_weighted_tangents | LIMIT | 2 |  |  |
| 1198_ge_nonweighted_tangents | PASS | 0 |  |  |
| 1199_ge_free_tangent_length | PASS | 0 |  |  |
| 119_node_attrs_planar_proj | PASS | 0 |  | #454 |
| 11_bevel_default | PASS | 0 |  | #16 |
| 1200_ge_lock_tangent_length | PASS | 0 |  |  |
| 1201_ge_pre_infinity_cycle_offset | PASS | 0 |  |  |
| 1202_ge_post_infinity_constant | PASS | 0 |  |  |
| 1203_ge_post_infinity_cycle | PASS | 0 |  |  |
| 1204_ge_pre_infinity_linear | PASS | 0 |  |  |
| 1205_ge_filter_simplify | PASS | 0 |  |  |
| 1206_ge_filter_resample | PASS | 0 |  |  |
| 1207_ge_filter_keyreducer | PASS | 0 |  |  |
| 1208_ge_filter_butterworth | LIMIT | 3 |  |  |
| 1209_ge_filter_gaussian | PASS | 0 |  |  |
| 120_node_attrs_auto_proj | PASS | 0 |  | #454 |
| 1210_ge_filter_peakremover | PASS | 0 |  |  |
| 1211_ge_mute_channel | PASS | 0 |  |  |
| 1212_ge_unmute_channel | PASS | 0 |  |  |
| 1213_ge_lock_channel | PASS | 0 |  |  |
| 1214_ge_unlock_channel | PASS | 0 |  |  |
| 1215_ge_bake_channel | PASS | 0 |  |  |
| 1216_ge_rot_interp_quaternionslerp | PASS | 0 |  |  |
| 1217_ge_rot_interp_none | PASS | 0 |  |  |
| 1218_ge_cut_range | PASS | 0 |  |  |
| 1219_ge_delete_range | PASS | 0 |  |  |
| 121_node_attrs_bevel | PASS | 0 |  | #454 |
| 1220_ge_copy_paste_merge | PASS | 0 |  |  |
| 1221_ge_paste_insert | PASS | 0 |  |  |
| 1222_ge_scale_keys | PASS | 0 |  |  |
| 1223_ds_scale_keys_range | PASS | 0 |  |  |
| 1224_ds_snap_keys | PASS | 0 |  |  |
| 1225_ge_convert_breakdown | PASS | 0 |  |  |
| 1226_ge_convert_key | PASS | 0 |  |  |
| 1227_ds_insert_keys | PASS | 0 |  |  |
| 1228_ds_move_keys | PASS | 0 |  |  |
| 1229_uve_planar_sphere | PASS | 0 |  |  |
| 1230_uve_cylindrical_cylinder | PASS | 0 |  |  |
| 1231_uve_spherical_sphere | PASS | 0 |  |  |
| 1232_uve_automatic_torus | PASS | 0 |  |  |
| 1233_uve_contour_stretch_plane | PASS | 0 |  |  |
| 1234_uve_flip_u | PASS | 0 |  |  |
| 1235_uve_flip_v_local | PASS | 0 |  |  |
| 1236_uve_rotate_90 | PASS | 0 |  |  |
| 1237_uve_normalize | PASS | 0 |  |  |
| 1238_uve_unitize | PASS | 0 |  |  |
| 1239_uve_layout_sphere | PASS | 0 |  |  |
| 1240_uve_unfold_cylinder | LIMIT | 10 |  |  |
| 1241_uve_optimize_plane | LIMIT | 10 |  |  |
| 1242_uve_straighten_border | PASS | 0 |  |  |
| 1243_uve_pin_selection | PASS | 0 |  |  |
| 1244_uve_unpin_all | PASS | 0 |  |  |
| 1245_uve_unpin_selection | PASS | 0 |  |  |
| 1246_uve_invert_pinning | PASS | 0 |  |  |
| 1247_uve_cut_sphere | PASS | 0 |  |  |
| 1248_uve_sew_cylinder | PASS | 0 |  |  |
| 1249_uve_move_and_sew | PASS | 0 |  |  |
| 1250_uve_merge_uvs | PASS | 0 |  |  |
| 1251_uve_auto_seams_torus | LIMIT | 1 |  |  |
| 1252_uve_create_uv_shell | PASS | 0 |  |  |
| 1253_uve_uvset_create | PASS | 0 |  |  |
| 1254_uve_uvset_copy | PASS | 0 |  |  |
| 1255_uve_uvset_rename | PASS | 0 |  |  |
| 1256_uve_uvset_delete | PASS | 0 |  |  |
| 1257_hs_checker | PASS | 0 |  |  |
| 1258_hs_file | PASS | 0 |  |  |
| 1259_hs_fractal | PASS | 0 |  |  |
| 1260_hs_grid | PASS | 0 |  |  |
| 1261_hs_mountain | PASS | 0 |  |  |
| 1262_hs_noise | PASS | 0 |  |  |
| 1263_hs_ramp | PASS | 0 |  |  |
| 1264_hs_water | PASS | 0 |  |  |
| 1265_hs_movie | PASS | 0 |  |  |
| 1266_hs_psdfiletex | PASS | 0 |  |  |
| 1267_hs_brownian | PASS | 0 |  |  |
| 1268_hs_cloud | PASS | 0 |  |  |
| 1269_hs_granite | PASS | 0 |  |  |
| 1270_hs_leather | PASS | 0 |  |  |
| 1271_hs_marble | PASS | 0 |  |  |
| 1272_hs_rock | PASS | 0 |  |  |
| 1273_hs_solidfractal | PASS | 0 |  |  |
| 1274_hs_stucco | PASS | 0 |  |  |
| 1275_hs_volumenoise | PASS | 0 |  |  |
| 1276_hs_wood | PASS | 0 |  |  |
| 1277_hs_envsky | PASS | 0 |  |  |
| 1278_hs_envball | PASS | 0 |  |  |
| 1279_hs_layeredtexture | PASS | 0 |  |  |
| 1280_hs_bump2d | PASS | 0 |  |  |
| 1281_hs_bump3d | PASS | 0 |  |  |
| 1282_hs_condition | PASS | 0 |  |  |
| 1283_hs_place2dtexture | PASS | 0 |  |  |
| 1284_hs_reverse | PASS | 0 |  |  |
| 1285_hs_samplerinfo | PASS | 0 |  |  |
| 1286_hs_setrange | PASS | 0 |  |  |
| 1287_hs_multiplydivide | PASS | 0 |  |  |
| 1288_hs_plusminusaverage | PASS | 0 |  |  |
| 1289_hs_blendcolors | PASS | 0 |  |  |
| 1290_hs_clamp | PASS | 0 |  |  |
| 1291_hs_contrast | PASS | 0 |  |  |
| 1292_hs_gammacorrect | PASS | 0 |  |  |
| 1293_hs_hsvtorgb | PASS | 0 |  |  |
| 1294_hs_rgbtohsv | PASS | 0 |  |  |
| 1295_hs_luminance | PASS | 0 |  |  |
| 1296_hs_remapvalue | PASS | 0 |  |  |
| 1297_hs_remapcolor | PASS | 0 |  |  |
| 1298_hs_remaphsv | PASS | 0 |  |  |
| 1299_hs_blendtwoattr | PASS | 0 |  |  |
| 12_bevel_scaled | PASS | 0 |  | #532 |
| 1300_hs_absolute | PASS | 0 |  |  |
| 1301_hs_sum | PASS | 0 |  |  |
| 1302_hs_multiply | PASS | 0 |  |  |
| 1303_hs_divide | PASS | 0 |  |  |
| 1304_hs_lerp | PASS | 0 |  |  |
| 1305_hs_lightfog | PASS | 0 |  |  |
| 1306_hs_volumefog | PASS | 0 |  |  |
| 1307_hs_volumeshader | PASS | 0 |  |  |
| 1308_hs_shadingmap | PASS | 0 |  |  |
| 1309_hs_usebackground | PASS | 0 |  |  |
| 130_select_all | PASS | 0 |  |  |
| 1310_hs_hairtubeshader | PASS | 0 |  |  |
| 1311_hs_light_pointlight | PASS | 0 |  |  |
| 1312_hs_light_spotlight | PASS | 0 |  |  |
| 1313_hs_light_directionallight | PASS | 0 |  |  |
| 1314_hs_light_arealight | PASS | 0 |  |  |
| 1315_hs_place3d | PASS | 0 |  |  |
| 1316_hs_duplicate_network | PASS | 0 |  |  |
| 1317_hs_duplicate_without_network | PASS | 0 |  |  |
| 1318_hs_select_objects_with_materials | PASS | 0 |  |  |
| 1319_hs_delete_unused | PASS | 0 | adapter |  |
| 131_select_hierarchy | PASS | 0 |  |  |
| 132_select_invert | PASS | 0 | adapter |  |
| 133_grow_faces | PASS | 0 | adapter | #455, #322 |
| 134_shrink_faces | PASS | 0 | adapter | #455 |
| 135_grow_edges | PASS | 0 | adapter | #455 |
| 136_grow_vertices | PASS | 0 | adapter | #455 |
| 137_edge_loop_plane | PASS | 0 |  | #22, #84 |
| 138_edge_ring_cylinder | PASS | 0 |  | #22 |
| 139_edge_loop_cylinder | PASS | 0 |  | #22 |
| 13_bevel_corner | PASS | 0 |  | #213 |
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
| 140_edge_border | PASS | 0 |  | #456 |
| 1410_ge_out_tangent_automix | PASS | 0 |  |  |
| 1411_ge_out_tangent_autocustom | PASS | 0 |  |  |
| 1412_ge_out_tangent_spline | PASS | 0 |  |  |
| 1413_ge_out_tangent_stepnext | PASS | 0 |  |  |
| 1414_ge_out_tangent_fixed | PASS | 0 |  |  |
| 1415_ge_out_tangent_plateau | PASS | 0 |  |  |
| 1416_ge_default_in_autoease | PASS | 0 |  |  |
| 1417_ge_default_in_automix | PASS | 0 |  |  |
| 1418_ge_default_in_autocustom | PASS | 0 |  |  |
| 1419_ge_default_in_spline | PASS | 0 |  |  |
| 141_edge_loop_border | PASS | 0 |  | #456 |
| 1420_ge_default_in_flat | PASS | 0 |  |  |
| 1421_ge_default_in_plateau | PASS | 0 |  |  |
| 1422_ge_default_out_autoease | PASS | 0 |  |  |
| 1423_ge_default_out_automix | PASS | 0 |  |  |
| 1424_ge_default_out_autocustom | PASS | 0 |  |  |
| 1425_ge_default_out_spline | PASS | 0 |  |  |
| 1426_ge_default_out_linear | PASS | 0 |  |  |
| 1427_ge_default_out_clamped | PASS | 0 |  |  |
| 1428_ge_default_out_plateau | PASS | 0 |  |  |
| 1429_ge_euler_filter | PASS | 0 |  |  |
| 142_convert_faces_to_vertices | PASS | 0 |  | #507 |
| 1430_ge_key_sync | PASS | 0 |  |  |
| 1431_ge_rot_interp_quaternion_cubic | PASS | 0 |  |  |
| 1432_ge_buffer_snapshot_swap | PASS | 0 |  |  |
| 1433_ge_select_unsnapped | PASS | 0 |  |  |
| 1434_ge_default_weighted | PASS | 0 |  |  |
| 1435_ge_default_nonweighted | PASS | 0 |  |  |
| 1437_uve_unstack_shells | UNVERIFIED | 0 |  |  |
| 1439_uve_orient_to_edges | PASS | 0 |  |  |
| 143_convert_vertices_to_edges | PASS | 0 |  | #507 |
| 1440_uve_gather_shells | PASS | 0 |  |  |
| 1441_uve_distribute_shells | PASS | 0 |  |  |
| 1442_uve_stack_similar | PASS | 0 |  |  |
| 1444_uve_linear_align | PASS | 0 |  |  |
| 1445_uve_align | UNVERIFIED | 0 |  |  |
| 1446_uve_match_uvs | PASS | 0 |  |  |
| 1447_uve_map_border | PASS | 0 |  |  |
| 1448_uve_straighten_shell | PASS | 0 |  |  |
| 1449_uve_straighten_uvs | PASS | 0 |  |  |
| 144_convert_vertices_to_faces | PASS | 0 |  | #507 |
| 1450_uve_layout_along | PASS | 0 |  |  |
| 1451_uve_distribute_uvs | PASS | 0 |  |  |
| 1452_uve_cycle | PASS | 0 |  |  |
| 1453_uve_split | PASS | 0 |  |  |
| 1454_uve_stitch_together | PASS | 0 |  |  |
| 1455_uve_grid_shell | PASS | 0 |  |  |
| 1456_uve_normal_based | PASS | 0 |  |  |
| 1457_uve_delete_uvs | PASS | 0 |  |  |
| 1458_uve_copy_paste | PASS | 0 |  |  |
| 145_convert_border | PASS | 0 |  | #507, #456 |
| 1461_uve_select_unmapped | PASS | 0 |  |  |
| 1462_uve_select_texture_borders | PASS | 0 |  |  |
| 1463_uve_contained_faces | PASS | 0 | adapter |  |
| 1464_uve_uvset_copy_map1 | PASS | 0 |  |  |
| 1465_uve_uvset_current_map1 | PASS | 0 |  |  |
| 1466_sh_create_blend_shape | PASS | 0 |  |  |
| 1467_sh_add_selection_target | PASS | 0 |  |  |
| 1468_sh_add_target | PASS | 0 |  |  |
| 1469_sh_add_inbetween | PASS | 0 |  |  |
| 146_convert_to_uvs | PASS | 0 |  | #507 |
| 1470_sh_flip_target | PASS | 0 |  |  |
| 1471_sh_mirror_target | PASS | 0 |  |  |
| 1472_sh_rebuild_target | PASS | 0 |  |  |
| 1473_sh_key | PASS | 0 |  |  |
| 1474_ky_blend_shape_target_keys | PASS | 0 |  |  |
| 1475_hs_math_comparison | PASS | 0 |  |  |
| 1476_hs_math_operation | PASS | 0 |  |  |
| 1477_hs_math_rounding | PASS | 0 |  |  |
| 1478_hs_math_transformation | PASS | 0 |  |  |
| 1479_hs_math_trig | PASS | 0 |  |  |
| 147_ls_type | PASS | 0 |  |  |
| 1480_hs_mathdl_comparison | PASS | 0 |  |  |
| 1481_hs_mathdl_operation | PASS | 0 |  |  |
| 1482_hs_mathdl_rounding | PASS | 0 |  |  |
| 1483_hs_mathdl_transformation | PASS | 0 |  |  |
| 1484_hs_mathdl_trig | PASS | 0 |  |  |
| 1485_hs_scalar_utilities | PASS | 0 |  |  |
| 1486_hs_color_utilities | PASS | 0 |  |  |
| 1487_hs_env_textures | PASS | 0 |  |  |
| 1488_hs_simplex_noise | PASS | 0 |  |  |
| 1489_hs_uv_chooser | PASS | 0 |  |  |
| 148_select_add_toggle | PASS | 0 |  |  |
| 1490_hs_env_fog | PASS | 0 |  |  |
| 1491_hs_particle_sampler | PASS | 0 |  |  |
| 1492_hs_select_materials_from_objects | PASS | 0 |  |  |
| 1493_hs_create_camera | PASS | 0 |  |  |
| 1494_tx_create_character | PASS | 0 |  |  |
| 1495_tx_create_clip | PASS | 0 |  |  |
| 1497_ed_delete_all_clips | PASS | 0 | adapter |  |
| 14_extrude_face | PASS | 0 |  |  |
| 1501_cr_sweep_mesh | PASS | 0 | adapter |  |
| 1502_se_all_image_planes | PASS | 0 |  |  |
| 1503_se_to_shell_border | PASS | 0 |  |  |
| 1504_mo_evaluate_ik_solvers | PASS | 0 | adapter |  |
| 1505_mo_evaluate_constraints | PASS | 0 |  |  |
| 1506_mo_evaluate_ignore_all | PASS | 0 | adapter |  |
| 1507_me_clear_clipboard | PASS | 0 | adapter |  |
| 1508_em_smart_bevel | PASS | 0 | adapter |  |
| 1509_em_smart_extrude | PASS | 0 |  |  |
| 150_delete_object | PASS | 0 |  |  |
| 1510_mt_offset_edge_loop | PASS | 0 |  |  |
| 1511_md_key_vertex_color | PASS | 0 |  |  |
| 1512_df_solidify | PASS | 0 |  |  |
| 1513_df_texture | PASS | 0 |  |  |
| 1514_df_prune_cluster | PASS | 0 |  |  |
| 1515_df_prune_lattice | PASS | 0 |  |  |
| 1516_sn_copy_paste_vertex_weights | PASS | 0 | adapter |  |
| 1517_sn_hammer_weights | PASS | 0 | adapter |  |
| 1518_sn_substitute_geometry | PASS | 0 | adapter |  |
| 1519_ky_next_driven_key | PASS | 0 | adapter |  |
| 151_delete_history | PASS | 0 |  | #18, #369 |
| 1520_ky_previous_driven_key | PASS | 0 | adapter |  |
| 1521_ky_move_ik_to_fk | PASS | 0 | adapter |  |
| 1522_ky_connect_ikfk | PASS | 0 |  |  |
| 1523_ky_merge_character_sets | PASS | 0 | adapter |  |
| 1524_ov_bevel_absolute_offset | PASS | 0 |  |  |
| 1525_ov_bevel_depth_inward | PASS | 0 |  |  |
| 1526_ov_bevel_whole_object | PASS | 0 |  |  |
| 1527_ov_extrude_thickness | PASS | 0 |  |  |
| 1528_ov_extrude_offset | PASS | 0 |  |  |
| 1529_ov_extrude_local_scale | PASS | 0 |  |  |
| 152_delete_nondeformer_history | PASS | 0 |  | #18, #129 |
| 1530_ov_bridge_div0 | PASS | 0 |  |  |
| 1531_ov_bridge_div2_twist | PASS | 0 |  |  |
| 1532_ov_bridge_offset1 | PASS | 0 |  |  |
| 1533_ov_smooth_dv3 | PASS | 0 |  |  |
| 1534_ov_smooth_keep_hard | PASS | 0 |  |  |
| 1535_ov_smooth_no_uvs | PASS | 0 |  |  |
| 1536_ov_dupspecial_input_graph | PASS | 0 |  |  |
| 1537_ov_dupspecial_input_conn | PASS | 0 |  |  |
| 1538_ov_dupspecial_parent_only | PASS | 0 |  |  |
| 1539_ov_freeze_scale_only | PASS | 0 |  |  |
| 153_delete_channels | PASS | 0 |  | #369 |
| 1540_ov_freeze_child_of_moved | PASS | 0 |  |  |
| 1541_ov_freeze_joint_rotate | PASS | 0 |  |  |
| 1542_ov_group_world | PASS | 0 |  |  |
| 1543_ov_group_under_parent | PASS | 0 |  |  |
| 1544_ov_parent_multi | PASS | 0 |  |  |
| 1545_ov_parent_world_relative | PASS | 0 |  |  |
| 1546_ov_combine_uvsets_none | PASS | 0 |  |  |
| 1547_ov_combine_center_pivot | PASS | 0 |  |  |
| 1548_ov_combine_object_pivot | PASS | 0 |  |  |
| 1549_ov_separate_no_history | PASS | 0 |  |  |
| 154_delete_static_channels | PASS | 0 |  |  |
| 1550_ov_separate_three | PASS | 0 |  |  |
| 1551_ov_mirror_negative_x | PASS | 0 |  |  |
| 1552_ov_mirror_bridge | PASS | 0 |  |  |
| 1553_ov_mirror_world_offset | PASS | 0 |  |  |
| 155_delete_constraints | PASS | 0 |  | #280 |
| 156_creation_numbering | PASS | 0 |  |  |
| 157_duplicate_numbering | PASS | 0 |  |  |
| 158_duplicate_instance_leaf | LIMIT | 17 |  |  |
| 159_duplicate_smart_transform | PASS | 0 |  | #175 |
| 15_smooth | PASS | 0 |  |  |
| 1600_dp_hide_geometry | PASS | 0 | adapter |  |
| 1601_dp_hide_nurbssurfaces | PASS | 0 | adapter |  |
| 1602_dp_hide_nurbscurves | PASS | 0 | adapter |  |
| 1603_dp_hide_polygonsurfaces | PASS | 0 | adapter |  |
| 1604_dp_hide_deforminggeometry | PASS | 0 | adapter |  |
| 1605_dp_hide_kinematics | PASS | 0 | adapter |  |
| 1606_dp_hide_joints | PASS | 0 | adapter |  |
| 1607_dp_hide_ikhandles | PASS | 0 | adapter |  |
| 1608_dp_hide_deformers | PASS | 0 | adapter |  |
| 1609_dp_hide_lattices | PASS | 0 | adapter |  |
| 160_parent_unparent | PASS | 0 |  |  |
| 1610_dp_hide_clusters | PASS | 0 | adapter |  |
| 1611_dp_hide_nonlinears | PASS | 0 | adapter |  |
| 1612_dp_hide_lights | PASS | 0 | adapter |  |
| 1613_dp_hide_cameras | PASS | 0 | adapter |  |
| 1614_dp_show_geometry | PASS | 0 | adapter |  |
| 1615_dp_show_nurbssurfaces | PASS | 0 | adapter |  |
| 1616_dp_show_nurbscurves | PASS | 0 | adapter |  |
| 1617_dp_show_polygonsurfaces | PASS | 0 | adapter |  |
| 1618_dp_show_deforminggeometry | PASS | 0 | adapter |  |
| 1619_dp_show_kinematics | PASS | 0 | adapter |  |
| 161_group_options | PASS | 0 |  | #359 |
| 1620_dp_show_joints | PASS | 0 | adapter |  |
| 1621_dp_show_ikhandles | PASS | 0 | adapter |  |
| 1622_dp_show_deformers | PASS | 0 | adapter |  |
| 1623_dp_show_lattices | PASS | 0 | adapter |  |
| 1624_dp_show_clusters | PASS | 0 | adapter |  |
| 1625_dp_show_nonlinears | PASS | 0 | adapter |  |
| 1626_dp_show_last_hidden | PASS | 0 | adapter |  |
| 1627_dp_joint_labels | PASS | 0 |  |  |
| 1629_df_blend_shape_add | PASS | 0 |  |  |
| 162_group_center_pivot | PASS | 0 |  | #263, #356 |
| 1630_df_blend_shape_remove | PASS | 0 |  |  |
| 1631_df_reset_lattice | PASS | 0 |  |  |
| 1632_df_remove_lattice_tweaks | PASS | 0 |  |  |
| 1633_df_wire_add | PASS | 0 |  |  |
| 1634_df_wire_remove | PASS | 0 |  |  |
| 1635_df_wire_reset | PASS | 0 |  |  |
| 1636_df_wire_dropoff_locator | PASS | 0 |  |  |
| 1637_df_wrap_add_influence | PASS | 0 | adapter |  |
| 1638_df_wrap_remove_influence | PASS | 0 | adapter |  |
| 163_ungroup_world | PASS | 0 |  | #464, #478 |
| 1640_df_pose_interpolator | PASS | 0 |  |  |
| 1641_ed_create_lod_group | PASS | 0 |  |  |
| 1642_ed_ungroup_lod_group | PASS | 0 |  |  |
| 1643_mo_evaluate_expressions | PASS | 0 |  |  |
| 1644_ct_merge_character_sets | PASS | 0 | adapter |  |
| 1645_cv_bezier_preset_bezier_corner | PASS | 0 |  |  |
| 1646_cv_bezier_break_tangents | PASS | 0 |  |  |
| 1647_cv_bezier_uneven_tangents | PASS | 0 |  |  |
| 1648_cr_three_point_arc | PASS | 0 |  |  |
| 1649_cr_two_point_arc | PASS | 0 |  |  |
| 164_ungroup_relative | PASS | 0 |  | #464 |
| 1650_sf_extend | PASS | 0 |  |  |
| 1651_sf_offset | LIMIT | 10 |  |  |
| 1652_sf_bevel | LIMIT | 2 |  |  |
| 1653_sf_intersect | LIMIT | 18 |  |  |
| 1654_sf_project_curve | PASS | 0 |  |  |
| 1655_sf_untrim | PASS | 0 |  |  |
| 1656_sf_circular_fillet | PASS | 0 |  |  |
| 1657_sf_freeform_fillet | LIMIT | 10 |  |  |
| 1658_sf_align | PASS | 0 |  |  |
| 1659_sf_global_stitch | PASS | 0 |  |  |
| 165_rename_hash_and_clash | PASS | 0 |  | #477, #534 |
| 1660_sf_stitch_surface_points | PASS | 0 |  |  |
| 1661_cv_offset_on_surface | LIMIT | 2 |  |  |
| 1662_cv_extend_on_surface | PASS | 0 |  |  |
| 1663_cv_project_tangent | PASS | 0 |  |  |
| 1664_em_project_curve_on_mesh | PASS | 0 |  |  |
| 1665_em_split_with_projected_curve | PASS | 0 |  |  |
| 1666_sk_set_max_influences | PASS | 0 |  |  |
| 1667_sk_move_skinned_joints | PASS | 0 |  |  |
| 1668_cn_flow_path_object | LIMIT | 22 |  |  |
| 1669_cn_uv_pin | PASS | 0 |  |  |
| 166_namespaces | PASS | 0 |  |  |
| 1670_sh_set_combination_target | PASS | 0 |  |  |
| 1672_tx_enable_disable | PASS | 0 |  |  |
| 1673_tx_create_blend | PASS | 0 |  |  |
| 1674_tx_remove_empty_tracks | PASS | 0 |  |  |
| 1675_ge_rot_interp_sync_euler | PASS | 0 |  |  |
| 1676_ge_rot_interp_quat_tangent | PASS | 0 |  |  |
| 1677_li_select_illuminated | PASS | 0 |  |  |
| 1678_li_make_shadow_links | PASS | 0 |  |  |
| 1679_li_select_shadowed | PASS | 0 |  |  |
| 167_delete_group | PASS | 0 |  |  |
| 1682_fi_optimize_scene | PASS | 0 |  |  |
| 1683_tx_create_texture_reference | PASS | 0 |  |  |
| 1685_mo_displacement_to_polygons | LIMIT | 4 |  |  |
| 1686_fd_air | PASS | 0 |  |  |
| 1687_fd_drag | PASS | 0 |  |  |
| 1688_fd_gravity | PASS | 0 |  |  |
| 1689_fd_newton | PASS | 0 |  |  |
| 1690_fd_radial | PASS | 0 |  |  |
| 1691_fd_turbulence | PASS | 0 |  |  |
| 1692_fd_uniform | PASS | 0 |  |  |
| 1693_fd_vortex | PASS | 0 |  |  |
| 1694_fd_air_on_object | PASS | 0 |  |  |
| 1695_fd_active_rigid_body | PASS | 0 |  |  |
| 1696_fd_passive_rigid_body | PASS | 0 |  |  |
| 1697_fd_pin_constraint | PASS | 0 |  |  |
| 1698_fd_hinge_constraint | PASS | 0 |  |  |
| 1699_fd_spring_constraint | PASS | 0 |  |  |
| 16_unite | PASS | 0 |  |  |
| 1700_fd_set_active_key | PASS | 0 |  |  |
| 1701_fd_set_passive_key | PASS | 0 |  |  |
| 1702_fd_break_rigid_connections | PASS | 0 |  |  |
| 1703_pb_range_start_end | PASS | 0 |  |  |
| 1704_df_curve_warp | LIMIT | 11 |  |  |
| 1705_df_morph | PASS | 0 |  |  |
| 1708_dp_polygon_reset_display | PASS | 0 |  |  |
| 1709_ky_add_time_warp | PASS | 0 |  |  |
| 170_center_pivot_vertex | PASS | 0 |  | #263, #356 |
| 1710_ky_delete_time_warp | PASS | 0 |  |  |
| 1711_se_all_particles | PASS | 0 |  |  |
| 1712_se_all_nparticles | PASS | 0 |  |  |
| 1713_se_all_ncloths | PASS | 0 | adapter |  |
| 1714_se_all_nrigids | PASS | 0 | adapter |  |
| 1715_se_all_rigid_bodies | PASS | 0 |  |  |
| 1716_ed_delete_all_particles | PASS | 0 |  |  |
| 1717_ed_delete_all_nparticles | PASS | 0 |  |  |
| 1718_ed_delete_all_ncloths | PASS | 0 | adapter |  |
| 1719_ed_delete_all_nrigids | PASS | 0 | adapter |  |
| 171_freeze_negative_scale | PASS | 0 |  |  |
| 1720_ed_delete_all_rigid_bodies | PASS | 0 |  |  |
| 1721_ed_delete_rigid_bodies | PASS | 0 |  |  |
| 1722_fd_rigid_interpenetration | PASS | 0 |  |  |
| 1723_fd_create_rigid_solver | PASS | 0 |  |  |
| 1724_np_make_collide | PASS | 0 |  |  |
| 1725_np_soft_body | PASS | 0 |  |  |
| 1726_np_emit_from_object | PASS | 0 |  |  |
| 1727_np_instancer | PASS | 0 |  |  |
| 1728_np_fill_object | LIMIT | 1 |  |  |
| 1729_fx_fire | PASS | 0 |  |  |
| 172_freeze_group | PASS | 0 |  |  |
| 173_reset_moved_pivot | PASS | 0 |  |  |
| 174_align_y_mid | PASS | 0 |  |  |
| 175_align_z_max_lead | PASS | 0 |  |  |
| 176_align_x_dist | PASS | 0 |  |  |
| 177_match_rotation | PASS | 0 |  | #338 |
| 178_match_scale_pivots | PASS | 0 |  | #338 |
| 179_search_replace_names | PASS | 0 | adapter |  |
| 17a_auto_projection_6 | PASS | 0 |  | #488 |
| 17b_auto_projection_3 | PASS | 0 |  | #488 |
| 1800_hs_and | PASS | 0 |  |  |
| 1801_hs_not | PASS | 0 |  |  |
| 1802_hs_or | PASS | 0 |  |  |
| 1803_hs_axisangletoquat | PASS | 0 |  |  |
| 1804_hs_eulertoquat | PASS | 0 |  |  |
| 1805_hs_quattoaxisangle | PASS | 0 |  |  |
| 1806_hs_quattoeuler | PASS | 0 |  |  |
| 1807_hs_timetounitconversion | PASS | 0 |  |  |
| 1808_hs_unittotimeconversion | PASS | 0 |  |  |
| 1809_hs_anglebetween | PASS | 0 |  |  |
| 180_add_attr_float | PASS | 0 |  |  |
| 1810_hs_blendweighted | PASS | 0 |  |  |
| 1811_hs_negate | PASS | 0 |  |  |
| 1812_hs_quatadd | PASS | 0 |  |  |
| 1813_hs_quatconjugate | PASS | 0 |  |  |
| 1814_hs_quatinvert | PASS | 0 |  |  |
| 1815_hs_quatnegate | PASS | 0 |  |  |
| 1816_hs_quatnormalize | PASS | 0 |  |  |
| 1817_hs_quatprod | PASS | 0 |  |  |
| 1818_hs_quatslerp | PASS | 0 |  |  |
| 1819_hs_quatsub | PASS | 0 |  |  |
| 181_add_attr_int_bool | PASS | 0 |  |  |
| 1820_hs_addmatrix | PASS | 0 |  |  |
| 1821_hs_axisfrommatrix | PASS | 0 |  |  |
| 1822_hs_columnfrommatrix | PASS | 0 |  |  |
| 1823_hs_determinant | PASS | 0 |  |  |
| 1824_hs_fourbyfourmatrix | PASS | 0 |  |  |
| 1825_hs_holdmatrix | PASS | 0 |  |  |
| 1826_hs_inversematrix | PASS | 0 |  |  |
| 1827_hs_multmatrix | PASS | 0 |  |  |
| 1828_hs_multiplypointbymatrix | PASS | 0 |  |  |
| 1829_hs_multiplyvectorbymatrix | PASS | 0 |  |  |
| 182_add_attr_enum | PASS | 0 |  |  |
| 1830_hs_rotationfrommatrix | PASS | 0 |  |  |
| 1831_hs_rowfrommatrix | PASS | 0 |  |  |
| 1832_hs_scalefrommatrix | PASS | 0 |  |  |
| 1833_hs_translationfrommatrix | PASS | 0 |  |  |
| 1834_hs_transposematrix | PASS | 0 |  |  |
| 1835_hs_wtaddmatrix | PASS | 0 |  |  |
| 1836_hs_choice | PASS | 0 |  |  |
| 1837_hs_chooser | PASS | 0 |  |  |
| 1838_hs_colorlogic | PASS | 0 |  |  |
| 1839_hs_curveinfo | PASS | 0 |  |  |
| 183_add_attr_vector | PASS | 0 |  |  |
| 1840_hs_floatcondition | PASS | 0 |  |  |
| 1841_hs_floatmask | PASS | 0 |  |  |
| 1842_hs_framecache | PASS | 0 |  |  |
| 1843_hs_surfaceinfo | PASS | 0 |  |  |
| 1844_hs_colorcondition | PASS | 0 |  |  |
| 1845_hs_colormask | PASS | 0 |  |  |
| 1846_hs_floatlogic | PASS | 0 |  |  |
| 1847_hs_premultiply | PASS | 0 |  |  |
| 1848_hs_unpremultiply | PASS | 0 |  |  |
| 1849_hs_surfaceluminance | PASS | 0 |  |  |
| 184_add_attr_string | PASS | 0 |  |  |
| 1850_hs_bulge | PASS | 0 |  |  |
| 1851_hs_cloth | PASS | 0 |  |  |
| 1852_hs_mandelbrot | PASS | 0 |  |  |
| 1853_hs_ocean | PASS | 0 |  |  |
| 1854_hs_crater | PASS | 0 |  |  |
| 1855_hs_snow | PASS | 0 |  |  |
| 1856_hs_mandelbrot3d | PASS | 0 |  |  |
| 1857_hs_envchrome | PASS | 0 |  |  |
| 1858_hs_stencil | PASS | 0 |  |  |
| 1859_hs_projection | PASS | 0 |  |  |
| 185_nurbs_to_poly | PASS | 0 |  | #114 |
| 1860_hs_arraymapper | PASS | 0 |  |  |
| 1861_hs_blenddevice | PASS | 0 |  |  |
| 1862_hs_lightinfo | PASS | 0 |  |  |
| 1863_hs_anglebetweendl | PASS | 0 |  |  |
| 1864_hs_negatedl | PASS | 0 |  |  |
| 1865_hs_axisfrommatrixdl | PASS | 0 |  |  |
| 1866_hs_columnfrommatrixdl | PASS | 0 |  |  |
| 1867_hs_determinantdl | PASS | 0 |  |  |
| 1868_hs_distancebetweendl | PASS | 0 |  |  |
| 1869_hs_multiplypointbymatrixdl | PASS | 0 |  |  |
| 1870_hs_multiplyvectorbymatrixdl | PASS | 0 |  |  |
| 1871_hs_pointmatrixmultdl | PASS | 0 |  |  |
| 1872_hs_rowfrommatrixdl | PASS | 0 |  |  |
| 1873_hs_scalefrommatrixdl | PASS | 0 |  |  |
| 1874_hs_translationfrommatrixdl | PASS | 0 |  |  |
| 1875_hs_oceanshader | PASS | 0 |  |  |
| 1876_hs_particlecloud | PASS | 0 |  |  |
| 1877_dp_nurbs_cvs | PASS | 0 |  |  |
| 1878_dp_nurbs_edit_points | PASS | 0 |  |  |
| 1879_dp_nurbs_hulls | PASS | 0 |  |  |
| 1880_dp_nurbs_surface_origins | PASS | 0 |  |  |
| 1881_dp_nurbs_smoothness_hull | PASS | 0 |  |  |
| 1882_dp_nurbs_smoothness_rough | PASS | 0 |  |  |
| 1883_dp_nurbs_smoothness_medium | PASS | 0 |  |  |
| 1884_dp_nurbs_smoothness_fine | PASS | 0 |  |  |
| 1885_dp_transform_rotate_pivots | PASS | 0 |  |  |
| 1886_dp_transform_scale_pivots | PASS | 0 |  |  |
| 1887_dp_transform_selection_handles | PASS | 0 |  |  |
| 1888_dp_lattice_points | PASS | 0 |  |  |
| 1889_dp_lattice_shape | PASS | 0 |  |  |
| 1890_dp_poly_vertices | PASS | 0 |  |  |
| 1891_dp_poly_border_edges | PASS | 0 |  |  |
| 1892_dp_poly_crease_edges | PASS | 0 |  |  |
| 1893_dp_poly_crease_vertices | PASS | 0 |  |  |
| 1894_dp_poly_uvs | PASS | 0 |  |  |
| 1895_dp_poly_unshared_uvs | PASS | 0 |  |  |
| 1896_dp_poly_component_ids_vertices | PASS | 0 |  |  |
| 1897_dp_poly_component_ids_edges | PASS | 0 |  |  |
| 1898_dp_poly_component_ids_faces | PASS | 0 |  |  |
| 1899_dp_poly_tangents | PASS | 0 |  |  |
| 18_planar_projection_y | PASS | 0 |  | #439, #440 |
| 1900_dp_poly_backface_culling | PASS | 0 |  |  |
| 1901_dp_poly_culling_options_keep_wire | PASS | 0 |  |  |
| 1902_dp_poly_culling_options_keep_hard_edges | PASS | 0 |  |  |
| 1903_dp_poly_culling_options_keep_vertices | PASS | 0 |  |  |
| 1904_dp_poly_invisible_faces | PASS | 0 |  |  |
| 1905_dp_poly_custom_display | PASS | 0 |  |  |
| 1906_md_color_channel_none | PASS | 0 |  |  |
| 1907_md_color_channel_ambient | PASS | 0 |  |  |
| 1908_md_color_channel_ambientdiffuse | PASS | 0 |  |  |
| 1909_md_color_channel_diffuse | PASS | 0 |  |  |
| 190_nurbs_sphere | PASS | 0 |  | #11, #114 |
| 1910_md_color_channel_specular | PASS | 0 |  |  |
| 1911_md_color_channel_emission | PASS | 0 |  |  |
| 1912_md_material_blend_overwrite | PASS | 0 |  |  |
| 1913_md_material_blend_add | PASS | 0 |  |  |
| 1914_md_material_blend_subtract | PASS | 0 |  |  |
| 1915_md_material_blend_multiply | PASS | 0 |  |  |
| 1916_md_material_blend_divide | PASS | 0 |  |  |
| 1917_md_material_blend_average | PASS | 0 |  |  |
| 1918_md_material_blend_modulate2x | PASS | 0 |  |  |
| 1919_dp_pcv_exclusive | PASS | 0 |  |  |
| 191_nurbs_cube | PASS | 0 |  | #11, #114 |
| 1920_dp_pcv_hidden | PASS | 0 |  |  |
| 1921_dp_pcv_remove_exclusive | PASS | 0 |  |  |
| 1922_dp_pcv_remove_hidden | PASS | 0 |  |  |
| 1923_dp_pcv_remove_all_for_camera | PASS | 0 |  |  |
| 1924_dp_pcv_remove_all | PASS | 0 |  |  |
| 1925_ed_delete_all_expressions | PASS | 0 |  |  |
| 1926_ed_delete_expressions | PASS | 0 |  |  |
| 1927_ed_delete_all_controllers | PASS | 0 |  |  |
| 1928_ed_delete_all_rigid_constraints | PASS | 0 |  |  |
| 1929_se_all_rigid_constraints | PASS | 0 |  |  |
| 192_nurbs_cylinder | PASS | 0 |  | #11, #114 |
| 1930_ed_delete_all_sculpt_objects | PASS | 0 |  |  |
| 1931_se_all_sculpt_objects | PASS | 0 |  |  |
| 1932_ed_delete_all_fluids | PASS | 0 |  |  |
| 1933_se_all_fluids | PASS | 0 |  |  |
| 1934_se_all_assets | PASS | 0 |  |  |
| 1935_se_all_follicles | PASS | 0 |  |  |
| 1936_se_all_brushes | PASS | 0 |  |  |
| 1937_cr_partition | PASS | 0 |  |  |
| 1938_cr_construction_plane | PASS | 0 |  |  |
| 1939_cr_volume_sphere | PASS | 0 |  |  |
| 193_nurbs_cone | PASS | 0 |  | #11, #114 |
| 1940_cr_volume_cube | PASS | 0 |  |  |
| 1941_cr_volume_cone | PASS | 0 |  |  |
| 1942_cr_volume_light | PASS | 0 |  |  |
| 1943_hs_ambient_light | PASS | 0 |  |  |
| 1944_df_display_intermediate | PASS | 0 |  |  |
| 1945_df_add_tweak | PASS | 0 |  |  |
| 1946_df_wire_parent_base | PASS | 0 |  |  |
| 1947_df_wire_show_base | PASS | 0 |  |  |
| 1948_df_bake_topology_to_targets | PASS | 0 |  |  |
| 1949_me_assign_invisible_faces | PASS | 0 |  |  |
| 194_nurbs_plane | PASS | 0 |  | #11, #114 |
| 1950_me_toggle_proxy_display | PASS | 0 |  |  |
| 1951_me_both_proxy_subdiv | PASS | 0 |  |  |
| 1952_ky_select_time_warp | PASS | 0 |  |  |
| 1953_ky_enable_time_warp | PASS | 0 |  |  |
| 1954_ge_add_delete_time_warp | PASS | 0 |  |  |
| 1955_sk_ik_handle_snap | PASS | 0 |  |  |
| 1956_vi_animated_sweep | PASS | 0 |  |  |
| 1957_cn_modify_constrained_axis | PASS | 0 |  |  |
| 1958_li_favorite_blinn | PASS | 0 |  |  |
| 1959_li_favorite_lambert | PASS | 0 |  |  |
| 195_nurbs_torus | PASS | 0 |  | #11, #114 |
| 1960_li_favorite_phong | PASS | 0 |  |  |
| 1961_li_favorite_phonge | PASS | 0 |  |  |
| 1962_li_favorite_rampshader | PASS | 0 |  |  |
| 1963_li_favorite_surfaceshader | PASS | 0 |  |  |
| 1964_li_favorite_usebackground | PASS | 0 |  |  |
| 1965_li_favorite_standardsurface | PASS | 0 |  |  |
| 1966_li_favorite_layeredshader | PASS | 0 |  |  |
| 1967_li_favorite_openpbrsurface | PASS | 0 |  |  |
| 1968_li_existing_lambert1 | PASS | 0 |  |  |
| 1969_li_existing_standard_surface1 | PASS | 0 |  |  |
| 196_nurbs_circle | PASS | 0 |  | #11, #114 |
| 1970_hs_delete_all_sg_materials | PASS | 0 | adapter |  |
| 1971_li_select_lights_illuminating | PASS | 0 |  |  |
| 1972_li_select_lights_shadowing | PASS | 0 |  |  |
| 1973_se_convert_vertex_faces | PASS | 0 |  |  |
| 1974_uv_convert_contained_edges | PASS | 0 | adapter |  |
| 1975_uv_convert_contained_faces | PASS | 0 | adapter |  |
| 1976_uv_back_facing | PASS | 0 |  |  |
| 1977_uv_front_facing | PASS | 0 |  |  |
| 1978_uv_overlapping | PASS | 0 |  |  |
| 1979_uv_non_overlapping | PASS | 0 |  |  |
| 197_nurbs_square | PASS | 0 |  | #11, #114 |
| 1980_uv_orient_shells | PASS | 0 |  |  |
| 1981_uv_randomize_shells | LIMIT | 1 |  |  |
| 1982_mo_snap_snappointtopoint | PASS | 0 |  |  |
| 1983_mo_snap_snap2pointsto2points | PASS | 0 |  |  |
| 1984_mo_snap_snap3pointsto3points | PASS | 0 |  |  |
| 198_curve_cv | PASS | 0 |  | #114, #208 |
| 199_curve_ep | PASS | 0 |  | #114, #208 |
| 19_keyframes | PASS | 0 |  |  |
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
| 200_curve_linear | PASS | 0 |  | #114 |
| 2010_mo_evaluate_snapshots | PASS | 0 |  |  |
| 2011_mo_evaluate_fluids | PASS | 0 |  |  |
| 2013_mo_position_along_curve | PASS | 0 |  |  |
| 2014_df_hide_intermediate | PASS | 0 |  |  |
| 2015_df_prune_sculpt | LIMIT | 10 |  |  |
| 2016_df_prune_wire | PASS | 0 |  |  |
| 2017_df_mirror_deformer_weights | PASS | 0 |  |  |
| 2018_df_export_import_weights | PASS | 0 |  |  |
| 2019_df_reset_target_delta | PASS | 0 |  |  |
| 201_circle_options | PASS | 0 |  | #11, #114 |
| 2020_se_mask_vertex | PASS | 0 |  |  |
| 2021_se_mask_edge | PASS | 0 |  |  |
| 2022_se_mask_face | PASS | 0 |  |  |
| 2023_se_mask_uv | PASS | 0 |  |  |
| 2024_se_mask_uv_shell | PASS | 0 |  |  |
| 2025_se_mask_multi_component | PASS | 0 |  |  |
| 2026_se_object_component | PASS | 0 |  |  |
| 2028_se_quick_select_set | PASS | 0 |  |  |
| 2029_uv_select_all | PASS | 0 |  |  |
| 202_text_curves | PASS | 0 |  | #258 |
| 2030_uv_select_clear | PASS | 0 |  |  |
| 2031_uv_select_inverse | PASS | 0 |  |  |
| 2032_ge_change_curve_color | PASS | 0 |  |  |
| 2033_ge_remove_curve_color | PASS | 0 |  |  |
| 2034_ge_select_curve_nodes | PASS | 0 |  |  |
| 2035_vi_bm_next_bookmark | PASS | 0 |  |  |
| 2036_vi_bm_previous_bookmark | PASS | 0 |  |  |
| 2037_vi_bm_frame_bookmark | PASS | 0 |  |  |
| 2038_vi_bm_frame_next_bookmark | PASS | 0 |  |  |
| 2039_vi_bm_frame_previous_bookmark | PASS | 0 |  |  |
| 203_lights_default | PASS | 0 |  | #433, #479, #481 |
| 2040_vi_bm_quick_create | PASS | 0 |  |  |
| 2043_tx_duplicate | PASS | 0 |  |  |
| 2044_rn_render_using_mayasoftware | PASS | 0 |  |  |
| 2045_rn_render_using_mayahardware2 | PASS | 0 |  |  |
| 2046_dp_grid_toggle | PASS | 0 |  |  |
| 2047_dp_poly_sizevertex | PASS | 0 |  |  |
| 2048_dp_poly_sizenormal | PASS | 0 |  |  |
| 2049_dp_poly_sizeborder | PASS | 0 |  |  |
| 204_lights_options | PASS | 0 |  | #433, #481 |
| 2050_dp_hud_camera_names | PASS | 0 |  |  |
| 2051_dp_hud_current_frame | PASS | 0 |  |  |
| 2052_dp_hud_focal_length | PASS | 0 |  |  |
| 2053_dp_hud_frame_rate | PASS | 0 |  |  |
| 2054_dp_hud_object_details | PASS | 0 |  |  |
| 2055_dp_hud_poly_count | PASS | 0 |  |  |
| 2056_dp_hud_scene_timecode | PASS | 0 |  |  |
| 2057_dp_hud_select_details | PASS | 0 |  |  |
| 2058_dp_hud_view_axis | PASS | 0 |  |  |
| 2059_dp_hud_viewcube | PASS | 0 |  |  |
| 205_camera_aim | PASS | 0 | adapter | #299, #468 |
| 2060_dp_hud_in_view_messages | PASS | 0 |  |  |
| 2061_dp_hud_in_view_editors | PASS | 0 |  |  |
| 2062_ca_abc_export_all | PASS | 0 |  |  |
| 2063_ca_abc_export_selection | PASS | 0 |  |  |
| 2064_ca_abc_import | PASS | 0 |  |  |
| 2065_ca_abc_open | PASS | 0 |  |  |
| 2066_ky_select_character_node | PASS | 0 |  |  |
| 2067_ky_select_character_members | PASS | 0 |  |  |
| 2068_sh_duplicate_target | PASS | 0 |  |  |
| 2069_ov13_bevel_segments3 | PASS | 0 |  |  |
| 206_camera_aim_up | PASS | 0 | adapter | #299, #468 |
| 2070_ov13_bevel_chamfer_off | PASS | 0 |  |  |
| 2071_ov13_bevel_depth_half | LIMIT | 1 |  |  |
| 2072_ov13_extrude_divisions3 | PASS | 0 |  |  |
| 2073_ov13_extrude_faces_apart | PASS | 0 |  |  |
| 2074_ov13_extrude_twist_taper | PASS | 0 |  |  |
| 2075_ov13_extrude_edge | PASS | 0 |  |  |
| 2076_ov13_extrude_edge_offset | PASS | 0 |  |  |
| 2077_ov13_extrude_vertex | LIMIT | 3 |  |  |
| 2078_ov13_insert_loop_weight | PASS | 0 |  |  |
| 2079_ov13_insert_loop_multi | PASS | 0 |  |  |
| 207_empty_group | PASS | 0 |  |  |
| 2080_ov13_insert_loop_abs | PASS | 0 |  |  |
| 2081_ov13_poke_offset | PASS | 0 |  |  |
| 2082_ov13_wedge_90_4 | LIMIT | 1 |  |  |
| 2083_ov13_merge_threshold | PASS | 0 |  |  |
| 2084_ov13_extract_no_separate | PASS | 0 |  |  |
| 2085_ov13_duplicate_face_offset | PASS | 0 |  |  |
| 2086_ov13_quadrangulate_angle | PASS | 0 |  |  |
| 2087_ov13_add_divisions_tri | PASS | 0 |  |  |
| 2088_ov13_add_divisions_uv | PASS | 0 |  |  |
| 2089_ov13_soften_30 | PASS | 0 |  |  |
| 208_camera_options | PASS | 0 |  | #468 |
| 2090_ov13_average_vertices_5 | PASS | 0 |  |  |
| 2091_ov13_fill_hole_cyl | PASS | 0 |  |  |
| 2092_ov13_smooth_linear | PASS | 0 |  |  |
| 2093_ov13_smooth_dv2_noborder | PASS | 0 |  |  |
| 2094_ov13_bridge_taper | LIMIT | 7 |  |  |
| 2095_ov13_crease_2 | PASS | 0 |  |  |
| 2096_ov13_crease_vertex | PASS | 0 |  |  |
| 2097_ov13_circularize_offset | PASS | 0 |  |  |
| 2098_ov13_triangulate_faces | PASS | 0 |  |  |
| 2099_ov13_reverse_normals_faces | PASS | 0 |  |  |
| 20a_joint_chain | PASS | 0 |  |  |
| 20b_joint_orient | PASS | 0 |  |  |
| 2100_ov13_conform_normals | PASS | 0 |  |  |
| 2101_ov13_collapse_edges | PASS | 0 |  |  |
| 2102_ov13_delete_edge_vertices | PASS | 0 |  |  |
| 2103_ov13_flip_edge | PASS | 0 |  |  |
| 2104_ov13_spin_edge_back | PASS | 0 |  |  |
| 2105_ov13_separate_extract_offset | PASS | 0 |  |  |
| 2106_ov13_planar_x | PASS | 0 |  |  |
| 2107_ov13_auto_planes4 | PASS | 0 |  |  |
| 2108_ov13_normalize_uv_noaspect | PASS | 0 |  |  |
| 2109_ov13_flip_uv_v | PASS | 0 |  |  |
| 210_setkey_multi_attrs | PASS | 0 |  | #37 |
| 2110_ov13_cylindrical_cyl | PASS | 0 |  |  |
| 2111_ov13_orient_yzx_zup | PASS | 0 |  |  |
| 2112_ov13_orient_none | PASS | 0 |  |  |
| 2113_ov13_ik_sc_solver | PASS | 0 |  |  |
| 2114_ov13_mirror_joint_xy_search | PASS | 0 | adapter |  |
| 2115_ov13_insert_joint_tool | PASS | 0 |  |  |
| 2116_ov13_bind_max2 | PASS | 0 |  |  |
| 2117_ov13_bind_hierarchy | PASS | 0 |  |  |
| 2118_ov13_bind_post_normalize | PASS | 0 |  |  |
| 2119_ov13_mirror_skin_inverse | PASS | 0 |  |  |
| 211_keyframe_query | PASS | 0 |  |  |
| 2120_ov13_copy_skin_closest_comp | PASS | 0 |  |  |
| 2121_ov13_cluster_relative | PASS | 0 |  |  |
| 2122_ov13_lattice_345 | LIMIT | 2 |  |  |
| 2123_ov13_nonlinear_sine | PASS | 0 |  |  |
| 2124_ov13_nonlinear_twist | PASS | 0 |  |  |
| 2125_ov13_nonlinear_squash | PASS | 0 |  |  |
| 2126_ov13_nonlinear_flare | PASS | 0 |  |  |
| 2127_ov13_nonlinear_wave | PASS | 0 |  |  |
| 2128_ov13_nonlinear_bend | PASS | 0 |  |  |
| 2129_ov13_softmod_radius2 | PASS | 0 |  |  |
| 212_cutkey_range | PASS | 0 |  | #467 |
| 2130_ov13_wire_dropoff3 | PASS | 0 |  |  |
| 2131_ov13_delta_mush_20 | PASS | 0 |  |  |
| 2132_ov13_sculpt_stretch | LIMIT | 10 |  |  |
| 2133_ov13_blendshape_world | PASS | 0 |  |  |
| 2134_ov13_tension_default | PASS | 0 |  |  |
| 2135_ov13_parent_mo_skip | PASS | 0 |  |  |
| 2136_ov13_point_two_offset | PASS | 0 |  |  |
| 2137_ov13_orient_offset | PASS | 0 |  |  |
| 2138_ov13_aim_objrot_up | PASS | 0 |  |  |
| 2139_ov13_aim_vector_up | PASS | 0 |  |  |
| 213_scalekey | PASS | 0 |  |  |
| 2140_ov13_scale_mo_skipz | PASS | 0 |  |  |
| 2141_ov13_normal_aim_z | PASS | 0 |  |  |
| 2142_ov13_tangent_aim_y | PASS | 0 |  |  |
| 2143_ov13_pole_vector_weight | PASS | 0 |  |  |
| 2144_ov13_bake_sample2 | PASS | 0 |  |  |
| 2145_ov13_set_breakdown | PASS | 0 |  |  |
| 2146_ov13_snap_keys_mult2 | PASS | 0 |  |  |
| 2147_ov13_scale_keys_value | PASS | 0 |  |  |
| 2148_ov13_insert_key_tangents | PASS | 0 |  |  |
| 214_breakdown_key | PASS | 0 |  | #496 |
| 215_infinity_cycle | PASS | 0 |  | #472 |
| 216_infinity_linear | PASS | 0 |  | #472 |
| 217_infinity_linear_spline | PASS | 0 |  | #472 |
| 218_infinity_oscillate | PASS | 0 |  |  |
| 219_infinity_cycle_offset | PASS | 0 |  |  |
| 21a_locator | PASS | 0 |  |  |
| 21b_camera | PASS | 0 |  |  |
| 2200_fi_create_reference | LIMIT | 2 |  |  |
| 2201_ref_unload | PASS | 0 |  |  |
| 2202_ref_reload | LIMIT | 2 |  |  |
| 2203_ref_remove | PASS | 0 |  |  |
| 2204_ref_import_objects | PASS | 0 |  |  |
| 2205_ref_duplicate | LIMIT | 4 |  |  |
| 2206_ref_replace | LIMIT | 3 |  |  |
| 2207_ref_lock | LIMIT | 2 |  |  |
| 2208_ref_unlock | LIMIT | 2 |  |  |
| 2209_ref_select_file_contents | LIMIT | 2 |  |  |
| 220_playback_defaults | PASS | 0 |  |  |
| 2210_ref_clean_up | LIMIT | 2 |  |  |
| 2211_ref_list_edits | LIMIT | 2 |  |  |
| 2212_ref_unload_related | PASS | 0 |  |  |
| 2213_ref_load_related | LIMIT | 2 |  |  |
| 2214_fi_export_all_import | PASS | 0 |  |  |
| 2215_fi_export_selection | PASS | 0 |  |  |
| 2216_fi_import_namespace | PASS | 0 |  |  |
| 2218_cr_create_asset | PASS | 0 |  |  |
| 2219_cr_create_asset_transform | PASS | 0 |  |  |
| 221_playback_set | PASS | 0 |  |  |
| 2220_mo_add_to_asset | PASS | 0 |  |  |
| 2221_mo_remove_from_asset | PASS | 0 |  |  |
| 2222_mo_publish_attributes | PASS | 0 |  |  |
| 2223_mo_unpublish_attributes | PASS | 0 |  |  |
| 2224_mo_select_asset_contents | PASS | 0 |  |  |
| 2225_ed_delete_all_assets | PASS | 0 |  |  |
| 2226_ed_delete_selected_assets | PASS | 0 |  |  |
| 2227_mo_set_current_asset_none | PASS | 0 |  |  |
| 2228_dp_poly_hard_edges | PASS | 0 |  |  |
| 2229_dp_poly_face_triangles | PASS | 0 |  |  |
| 222_bake_results | PASS | 0 |  | #469, #128 |
| 2230_dp_poly_non_planar_faces | PASS | 0 |  |  |
| 2231_dp_poly_uv_size | PASS | 0 |  |  |
| 2232_dp_poly_uv_ids | PASS | 0 |  |  |
| 2233_dp_nurbs_custom_smoothness | PASS | 0 |  |  |
| 2234_dp_nurbs_custom | PASS | 0 |  |  |
| 2235_dp_nurbs_normals | PASS | 0 |  |  |
| 2236_dp_nurbs_patch_centers | PASS | 0 |  |  |
| 2237_dp_joint_size | PASS | 0 |  |  |
| 2239_dp_highlight_affected | PASS | 0 |  |  |
| 223_expression_frame | PASS | 0 |  |  |
| 2240_dp_objdisplay_no_geometry | PASS | 0 |  |  |
| 2241_dp_objdisplay_geometry | PASS | 0 |  |  |
| 2242_dp_objdisplay_ignorehardwareshader | PASS | 0 |  |  |
| 2243_dp_objdisplay_usehardwareshader | PASS | 0 |  |  |
| 2245_dp_hide_sculptobjects | PASS | 0 |  |  |
| 2246_dp_show_sculptobjects | PASS | 0 |  |  |
| 2247_dp_hide_wrapinfluences | PASS | 0 | adapter |  |
| 2248_dp_show_wrapinfluences | PASS | 0 | adapter |  |
| 2249_dp_hide_smoothskininfluences | PASS | 0 |  |  |
| 224_expression_time_sin | PASS | 0 |  |  |
| 2250_dp_show_smoothskininfluences | PASS | 0 |  |  |
| 2251_dp_hide_textureplacements | PASS | 0 |  |  |
| 2252_dp_show_textureplacements | PASS | 0 |  |  |
| 2253_dp_hide_planes | PASS | 0 |  |  |
| 2254_dp_show_planes | PASS | 0 |  |  |
| 2255_dp_hide_controllers | PASS | 0 |  |  |
| 2256_dp_show_controllers | PASS | 0 |  |  |
| 2257_ge_remove_key_before | PASS | 0 |  |  |
| 2258_ge_remove_key_after | PASS | 0 |  |  |
| 2259_ge_remove_key_outside | PASS | 0 |  |  |
| 225_set_driven_key | PASS | 0 |  |  |
| 2260_ge_remove_key_unsnapped | PASS | 0 |  |  |
| 2261_ge_mute_key | PASS | 0 |  |  |
| 2262_ge_unmute_key | PASS | 0 |  |  |
| 2263_pb_select_next_key | PASS | 0 |  |  |
| 2264_pb_select_previous_key | PASS | 0 |  |  |
| 2265_pb_stepped_preview | PASS | 0 |  |  |
| 2268_hs_singleshadingswitch | PASS | 0 |  |  |
| 2269_hs_doubleshadingswitch | PASS | 0 |  |  |
| 226_set_driven_key_attr | PASS | 0 |  |  |
| 2270_hs_tripleshadingswitch | PASS | 0 |  |  |
| 2271_hs_quadshadingswitch | PASS | 0 |  |  |
| 2272_hs_opticalfx | PASS | 0 |  |  |
| 2273_hs_renderpass | PASS | 0 |  |  |
| 2274_hs_rendertarget | PASS | 0 |  |  |
| 2275_hs_timefunction | PASS | 0 |  |  |
| 2276_hs_colorprofile | PASS | 0 |  |  |
| 2277_hs_delete_all_textures | PASS | 0 |  |  |
| 2278_hs_delete_all_lights | PASS | 0 |  |  |
| 2279_hs_delete_all_cameras | PASS | 0 |  |  |
| 227_motion_path | PASS | 0 |  | #138, #453 |
| 2280_hs_select_all_textures | PASS | 0 |  |  |
| 2281_hs_select_all_lights | PASS | 0 |  |  |
| 2282_hs_select_all_cameras | PASS | 0 |  |  |
| 2283_hs_select_all_materials | PASS | 0 |  |  |
| 2284_sh_add_inbetween | PASS | 0 |  |  |
| 2285_sh_export_import_shapes | PASS | 0 |  |  |
| 2286_tx_select_texture_reference | PASS | 0 |  |  |
| 2287_tx_delete_texture_reference | PASS | 0 |  |  |
| 2289_ov14_dup_rename_children | PASS | 0 |  |  |
| 228_motion_path_follow | PASS | 0 |  | #138, #453 |
| 2290_ov14_dup_instance | PASS | 0 |  |  |
| 2291_ov14_dup_upstream_keys | PASS | 0 |  |  |
| 2292_ov14_dup_child_rr | PASS | 0 |  |  |
| 2293_ov14_dup_three_copies | PASS | 0 |  |  |
| 2294_ov14_group_relative | PASS | 0 |  |  |
| 2295_ov14_group_parent_named | PASS | 0 |  |  |
| 2296_ov14_group_two_world_center | PASS | 0 |  |  |
| 2297_ov14_parent_absolute_rotated | PASS | 0 |  |  |
| 2298_ov14_parent_relative_rotated | PASS | 0 |  |  |
| 2299_ov14_unparent_relative | PASS | 0 |  |  |
| 229_setkey_insert | PASS | 0 |  |  |
| 2300_ov14_freeze_rotate_parent | PASS | 0 |  |  |
| 2301_ov14_freeze_translate_scale | PASS | 0 |  |  |
| 2302_ov14_freeze_preserve_normals | PASS | 0 |  |  |
| 2303_ov14_reset_translate_only | PASS | 0 |  |  |
| 2304_ov14_reset_child_group | PASS | 0 |  |  |
| 2305_ov14_center_pivot_multi | PASS | 0 |  |  |
| 2306_ov14_center_pivot_curve | PASS | 0 |  |  |
| 2307_ov14_center_pivot_rotated | PASS | 0 |  |  |
| 2308_ov14_match_all_child | PASS | 0 |  |  |
| 2309_ov14_match_two_targets | PASS | 0 |  |  |
| 230_orient_joint_xyz_zup | PASS | 0 |  | #141 |
| 2310_ov14_add_attr_nonkeyable_cb | PASS | 0 |  |  |
| 2311_ov14_add_attr_nice_soft | PASS | 0 |  |  |
| 2312_ov14_add_attr_color | PASS | 0 |  |  |
| 2313_ov14_add_attr_shape | PASS | 0 |  |  |
| 2314_ov14_search_replace_selected | PASS | 0 | adapter |  |
| 2315_ov14_search_replace_hierarchy | PASS | 0 | adapter |  |
| 2316_le_create_empty_layer | PASS | 0 |  |  |
| 2317_le_add_selected | PASS | 0 |  |  |
| 2318_le_remove_selected | PASS | 0 |  |  |
| 2319_le_select_objects | PASS | 0 |  |  |
| 231_orient_joint_yzx_xdown | PASS | 0 |  | #141 |
| 2320_le_delete_layer | PASS | 0 |  |  |
| 2321_le_layer_color | PASS | 0 |  |  |
| 2322_le_layer_reference | PASS | 0 |  |  |
| 2323_al_lock | PASS | 0 |  |  |
| 2324_al_solo | PASS | 0 |  |  |
| 2325_al_add_selected | PASS | 0 |  |  |
| 2326_al_remove_selected | PASS | 0 |  |  |
| 2327_al_create_empty | PASS | 0 |  |  |
| 2328_cb_lock_selected | PASS | 0 |  |  |
| 2329_cb_hide_selected | PASS | 0 |  |  |
| 232_orient_joint_none | PASS | 0 |  | #141 |
| 2330_cb_make_nonkeyable | PASS | 0 |  |  |
| 2331_cb_break_connections | PASS | 0 |  |  |
| 2332_cb_mute_selected | PASS | 0 |  |  |
| 2333_rs_resolution_hd720 | PASS | 0 |  |  |
| 2334_rs_frame_range | PASS | 0 |  |  |
| 2335_rs_image_format_png | PASS | 0 |  |  |
| 2336_rl_create_from_selected | PASS | 0 |  |  |
| 2337_rl_remove_members | PASS | 0 |  |  |
| 2338_dp_hud_animation_details | PASS | 0 |  |  |
| 2339_dp_hud_caps_lock | PASS | 0 |  |  |
| 233_mirror_joint_behavior | PASS | 0 | adapter | #140, #141 |
| 2340_dp_hud_evaluation | PASS | 0 |  |  |
| 2341_dp_hud_hik_details | PASS | 0 |  |  |
| 2342_dp_hud_material_loading_details | PASS | 0 |  |  |
| 2343_dp_hud_particle_count | PASS | 0 |  |  |
| 2344_dp_hud_symmetry | PASS | 0 |  |  |
| 2345_dp_hud_viewport_renderer | PASS | 0 |  |  |
| 2346_dp_hud_origin_axis | PASS | 0 |  |  |
| 2347_dp_hide_fluids | PASS | 0 |  |  |
| 2348_dp_show_fluids | PASS | 0 |  |  |
| 2349_dp_hide_follicles | PASS | 0 |  |  |
| 234_mirror_joint_orientation | PASS | 0 | adapter | #140, #141 |
| 2350_dp_show_follicles | PASS | 0 |  |  |
| 2353_ky_enable_ik_solver | PASS | 0 |  |  |
| 2354_hs_sampler | PASS | 0 |  |  |
| 2355_hs_projection | PASS | 0 |  |  |
| 2356_hs_stencil | PASS | 0 |  |  |
| 2357_ge_add_inbetween | PASS | 0 |  |  |
| 2358_ge_remove_inbetween | PASS | 0 |  |  |
| 2359_uv_convert_to_edge_loop | PASS | 0 | adapter |  |
| 235_mirror_joint_xy | PASS | 0 | adapter | #140 |
| 2360_uv_convert_to_edge_ring | PASS | 0 | adapter |  |
| 2361_uv_convert_connected_faces | PASS | 0 |  |  |
| 2362_tx_create_pose | PASS | 0 |  |  |
| 236_ik_sc | PASS | 0 |  | #384, #385 |
| 237_ik_rp | PASS | 0 |  | #181, #384 |
| 238_ik_rp_twist | PASS | 0 |  | #181 |
| 239_pole_vector | PASS | 0 |  | #168, #181 |
| 2400_ncl_create | PASS | 0 |  |  |
| 2401_ncl_passive_collider | PASS | 0 |  |  |
| 2402_ncl_remove | PASS | 0 |  |  |
| 2403_ncl_delete_history | PASS | 0 |  |  |
| 2404_ncl_display_input | PASS | 0 |  |  |
| 2405_ncl_display_current | PASS | 0 |  |  |
| 2406_ncl_rest_to_start | PASS | 0 |  |  |
| 2407_ncl_rest_to_input | PASS | 0 |  |  |
| 2408_ncl_rest_to_mesh | PASS | 0 |  |  |
| 2409_ncl_local_to_world | PASS | 0 |  |  |
| 240_aim_constraint_vector_up | PASS | 0 |  | #168, #453 |
| 2410_ncl_world_to_local | PASS | 0 |  |  |
| 2411_ncn_component | PASS | 0 |  |  |
| 2412_ncn_transform_constraint | PASS | 0 |  |  |
| 2413_ncn_component_to_component | PASS | 0 |  |  |
| 2414_ncn_force_field | PASS | 0 |  |  |
| 2415_ncn_point_to_surface | PASS | 0 |  |  |
| 2416_ncn_slide_on_surface | PASS | 0 |  |  |
| 2417_ncn_tearable_surface | LIMIT | 2 |  |  |
| 2418_ncn_disable_collision | PASS | 0 |  |  |
| 2419_ncn_attract_to_matching_mesh | PASS | 0 |  |  |
| 241_aim_constraint_object_up | PASS | 0 |  | #168, #453 |
| 2420_ncn_weld_adjacent_borders | PASS | 0 |  |  |
| 2421_ncn_exclude_collide_pairs | PASS | 0 |  |  |
| 2422_ncn_add_members | PASS | 0 |  |  |
| 2423_ncn_remove_members | PASS | 0 |  |  |
| 2424_ncn_select_members | PASS | 0 |  |  |
| 2425_ncn_remove_dynamic_constraint | PASS | 0 |  |  |
| 2426_ed_delete_all_dynamic_constraints | PASS | 0 |  |  |
| 2427_se_all_dynamic_constraints | PASS | 0 |  |  |
| 2428_mo_evaluate_dynamic_constraints | PASS | 0 |  |  |
| 2429_mo_evaluate_ncloths | PASS | 0 |  |  |
| 242_orient_constraint_weights | PASS | 0 |  | #280, #168 |
| 2430_mo_evaluate_nparticles | PASS | 0 |  |  |
| 2431_mo_evaluate_nrigids | PASS | 0 |  |  |
| 2432_dp_hide_ncloths | PASS | 0 |  |  |
| 2433_dp_show_ncloths | PASS | 0 |  |  |
| 2434_dp_hide_nparticles | PASS | 0 |  |  |
| 2435_dp_show_nparticles | PASS | 0 |  |  |
| 2436_dp_hide_nrigids | PASS | 0 |  |  |
| 2437_dp_show_nrigids | PASS | 0 |  |  |
| 2438_dp_hide_dynamicconstraints | PASS | 0 |  |  |
| 2439_dp_show_dynamicconstraints | PASS | 0 |  |  |
| 243_scale_constraint_weights | PASS | 0 |  | #280 |
| 2440_nh_create_hair | PASS | 0 |  |  |
| 2441_nh_unlock_length | PASS | 0 |  |  |
| 2442_nh_straighten | PASS | 0 | adapter |  |
| 2443_nh_smooth | PASS | 0 |  |  |
| 2444_nh_curl | PASS | 0 | adapter |  |
| 2445_nh_bend | PASS | 0 | adapter |  |
| 2446_nh_scale_curvature | PASS | 0 | adapter |  |
| 2447_fl_3d_container | PASS | 0 |  |  |
| 2448_fl_2d_container | PASS | 0 |  |  |
| 2449_fl_emitter | PASS | 0 |  |  |
| 244_point_constraint_weight_edit | PASS | 0 |  | #280 |
| 2450_fl_emit_from_object | PASS | 0 |  |  |
| 2451_fl_ocean | PASS | 0 |  |  |
| 2452_fl_pond | PASS | 0 |  |  |
| 2455_fl_make_collide | PASS | 0 |  |  |
| 2456_tn_fill_solid | PASS | 0 |  |  |
| 2457_tn_fill_lightangle | PASS | 0 |  |  |
| 2458_tn_fill_shadedbrightness | PASS | 0 |  |  |
| 2459_tn_fill_threetonebrightness | PASS | 0 |  |  |
| 245_cluster | PASS | 0 |  | #129 |
| 2460_tn_fill_darkprofile | PASS | 0 |  |  |
| 2461_tn_fill_rimlight | PASS | 0 |  |  |
| 2462_tn_fill_circlehighlight | PASS | 0 |  |  |
| 2463_tn_reverse_surfaces | PASS | 0 |  |  |
| 2464_tn_bg_color_persp | PASS | 0 |  |  |
| 2465_tn_bg_color_front | PASS | 0 |  |  |
| 2466_tn_bg_color_side | PASS | 0 |  |  |
| 2467_tn_bg_color_top | PASS | 0 |  |  |
| 2468_df_shrinkwrap_set_target | PASS | 0 |  |  |
| 2469_df_shrinkwrap_remove_target | PASS | 0 |  |  |
| 246_cluster_weight | PASS | 0 |  | #129 |
| 2470_df_shrinkwrap_set_inner | LIMIT | 3 |  |  |
| 2471_df_shrinkwrap_remove_inner | LIMIT | 3 |  |  |
| 2472_df_shrinkwrap_add_surfaces | PASS | 0 |  |  |
| 2473_df_shrinkwrap_remove_surfaces | PASS | 0 |  |  |
| 2475_df_blend_shape_swap | LIMIT | 4 |  |  |
| 2476_hs_delete | PASS | 0 |  |  |
| 2477_hs_delete_all_utilities | PASS | 0 |  |  |
| 2478_hs_select_utilities | PASS | 0 |  |  |
| 2479_hs_delete_all_bake_sets | PASS | 0 |  |  |
| 247_lattice | PASS | 0 |  | #95, #227, #274 |
| 2480_hs_select_bake_sets | PASS | 0 |  |  |
| 2481_hs_delete_duplicate_networks | PASS | 0 |  |  |
| 2482_hs_duplicate_with_connections | PASS | 0 |  |  |
| 2483_hs_hairphysicalshader | PASS | 0 |  |  |
| 2484_hs_fluidtexture2d | PASS | 0 |  |  |
| 2485_hs_fluidtexture3d | PASS | 0 |  |  |
| 2486_hs_heightfield | PASS | 0 |  |  |
| 2487_hs_fluidshape | PASS | 0 |  |  |
| 2488_hs_imageplane | PASS | 0 |  |  |
| 2489_uv_camera_based | PASS | 0 |  |  |
| 248_skin_max_influences | PASS | 0 |  | #164, #94 |
| 2490_se_to_face_path | PASS | 0 |  |  |
| 2491_uv_to_face_path | PASS | 0 |  |  |
| 2492_se_cluster_curve | PASS | 0 |  |  |
| 2493_se_all_strokes | PASS | 0 |  |  |
| 2494_ed_delete_all_strokes | PASS | 0 |  |  |
| 2495_se_mask_vertex_face | PASS | 0 |  |  |
| 2496_se_mask_control_vertex | PASS | 0 |  |  |
| 2497_se_mask_curve_point | PASS | 0 |  |  |
| 2499_se_mask_hull | PASS | 0 |  |  |
| 249_copy_skin_weights | PASS | 0 |  | #460, #462 |
| 2501_se_mask_surface_point | PASS | 0 |  |  |
| 2502_fs_volume_curve | PASS | 0 |  |  |
| 2504_fs_connect_to_time | PASS | 0 |  |  |
| 2505_fs_initial_state_all | PASS | 0 |  |  |
| 2506_fs_barrier_constraint | PASS | 0 |  |  |
| 2507_fs_nail_constraint | PASS | 0 |  |  |
| 2508_fs_rigid_body_collision | PASS | 0 |  |  |
| 2509_np_goal | PASS | 0 |  |  |
| 250_blendshape_inbetween | PASS | 0 |  | #137 |
| 2510_np_create_springs | PASS | 0 |  |  |
| 2511_np_create_emitter | PASS | 0 |  |  |
| 2513_np_use_selected_emitter | PASS | 0 |  |  |
| 2515_ef_lightning | LIMIT | 6 | unsupported |  |
| 2517_ef_surfaceflow | LIMIT | 10 | unsupported |  |
| 2518_md_assign_new_set | PASS | 0 |  |  |
| 251_blendshape_two_targets | PASS | 0 |  | #137 |
| 2521_sh_add_selection_combination | PASS | 0 |  |  |
| 2525_vi_update_snapshot | PASS | 0 |  |  |
| 2526_vi_bm_delete | PASS | 0 |  |  |
| 2527_vi_bm_delete_all | PASS | 0 |  |  |
| 2528_ge_set_curve_colors | PASS | 0 |  |  |
| 2529_pb_play | PASS | 0 |  |  |
| 252_nonlinear_bend | PASS | 0 |  | #379, #457 |
| 2530_pb_backward | PASS | 0 |  |  |
| 2531_pb_stop | PASS | 0 |  |  |
| 2532_fi_archive_scene | LIMIT | 2 |  |  |
| 2533_cr_stereo_camera | PASS | 0 |  |  |
| 2534_nh_delete_entire_hair_system | PASS | 0 |  |  |
| 2535_nh_delete_hair | PASS | 0 |  |  |
| 253_nonlinear_twist | PASS | 0 |  | #457 |
| 2542_nh_set_start_position_from_current | PASS | 0 |  |  |
| 2543_nh_set_start_position_from_rest | PASS | 0 |  |  |
| 2544_nh_set_rest_position_from_start | PASS | 0 |  |  |
| 2545_nh_set_rest_position_from_current | PASS | 0 |  |  |
| 2546_nh_convert_follicles | PASS | 0 |  |  |
| 2547_nh_convert_start_curves | PASS | 0 |  |  |
| 2548_nh_convert_rest_curves | PASS | 0 |  |  |
| 2549_nh_convert_hair_systems | PASS | 0 |  |  |
| 254_nonlinear_bend_bounds | PASS | 0 |  | #379, #457 |
| 2550_nh_randomize_follicles | LIMIT | 321 |  |  |
| 2551_fl_addoceansurfacelocator | LIMIT | 3 |  |  |
| 2552_fl_addoceandynamiclocator | PASS | 0 |  |  |
| 2553_fl_addboatlocator | PASS | 0 |  |  |
| 2554_fl_addoceanpreviewplane | PASS | 0 |  |  |
| 2555_fl_floatselectedobjects | PASS | 0 |  |  |
| 2556_fl_makeboats | PASS | 0 |  |  |
| 2557_fl_makemotorboats | PASS | 0 |  |  |
| 2558_fl_createoceanwake | PASS | 0 |  |  |
| 255_skin_closest_distance | PASS | 0 |  | #164 |
| 2560_mo_convert_fluid_to_polygons | LIMIT | 7 |  |  |
| 2561_mo_convert_nparticle_to_polygons | PASS | 0 |  |  |
| 2562_mo_publish_selection_transform | PASS | 0 |  |  |
| 2563_mo_publish_parent_anchor | PASS | 0 |  |  |
| 2564_mo_publish_child_anchor | PASS | 0 |  |  |
| 2565_mo_unpublish_parent_anchor | PASS | 0 |  |  |
| 2566_mo_unpublish_child_anchor | PASS | 0 |  |  |
| 2568_mo_publish_connections | PASS | 0 |  |  |
| 2600_fi_increment_and_save | LIMIT | 2 |  |  |
| 2601_ed_lod_generate_meshes | LIMIT | 6 | adapter |  |
| 2602_cr_polygon_type | LIMIT | 6 | unsupported |  |
| 2603_se_mask16_edit_point | PASS | 0 |  |  |
| 2604_se_mask16_isoparm | PASS | 0 |  |  |
| 2605_mo_evaluate_global_stitch | PASS | 0 |  |  |
| 2606_mo_evaluate_nucleuses | PASS | 0 |  |  |
| 2607_mo_nurbs_to_subdiv | LIMIT | 6 | unsupported |  |
| 2608_mo_polygons_to_subdiv | LIMIT | 7 | unsupported |  |
| 2609_mo_subdiv_to_polygons | LIMIT | 6 | unsupported |  |
| 260_material_new_scene | PASS | 0 |  |  |
| 2610_mo_subdiv_to_nurbs | LIMIT | 6 | unsupported |  |
| 2611_mo_type_to_curves | LIMIT | 6 | unsupported |  |
| 2612_mo_texture_to_geometry | PASS | 0 |  |  |
| 2613_mo_displacement_with_history | LIMIT | 11 | unsupported |  |
| 2614_mo_lock_unpublished | PASS | 0 |  |  |
| 2615_mo_unlock_unpublished | PASS | 0 |  |  |
| 2616_mo_unpublish_node | PASS | 0 |  |  |
| 2617_mo_unpublish_selection_transform | PASS | 0 |  |  |
| 2618_dp16_hide_strokes | PASS | 0 |  |  |
| 2619_dp16_show_strokes | PASS | 0 |  |  |
| 261_material_cube_sg | PASS | 0 |  |  |
| 2620_dp16_hide_strokepathcurves | PASS | 0 |  |  |
| 2621_dp16_show_strokepathcurves | PASS | 0 |  |  |
| 2622_dp16_hide_strokecontrolcurves | PASS | 0 |  |  |
| 2623_dp16_show_strokecontrolcurves | PASS | 0 |  |  |
| 2624_dp16_hide_hairsystems | PASS | 0 |  |  |
| 2625_dp16_show_hairsystems | PASS | 0 |  |  |
| 2626_dp16_hide_markers | PASS | 0 |  |  |
| 2627_dp16_show_markers | PASS | 0 |  |  |
| 2628_dp_hide_unselected_cvs | PASS | 0 |  |  |
| 2629_dp_show_all_surface_cvs | PASS | 0 |  |  |
| 262_material_standard_surface | PASS | 0 |  |  |
| 2630_dp_show_all_components | PASS | 0 |  |  |
| 2631_me_transfer_vertex_order | PASS | 0 |  |  |
| 2632_me_remove_proxy_mirror | PASS | 0 |  |  |
| 2633_em_reorder_vertices | PASS | 0 |  |  |
| 2634_md_share_instances | PASS | 0 |  |  |
| 2635_md16_select_shared_instances | PASS | 0 |  |  |
| 2636_md16_prelight | PASS | 0 |  |  |
| 2637_cu_move_seam | PASS | 0 |  |  |
| 2638_su_move_seam | PASS | 0 |  |  |
| 2639_su16_attach_without_moving | PASS | 0 |  |  |
| 263_material_openpbr | PASS | 0 |  |  |
| 2640_su16_breaktangent | PASS | 0 |  |  |
| 2641_su16_smoothtangent | PASS | 0 |  |  |
| 2642_df16_curve_warp | LIMIT | 10 |  |  |
| 2643_df_jiggle_disk_cache | PASS | 0 |  |  |
| 2644_df16_wire_add_holder | PASS | 0 |  |  |
| 2645_uv_assign_checker_shader | PASS | 0 |  |  |
| 2646_uve_assign_checker_shader | PASS | 0 |  |  |
| 2647_ge_attach_brush_to_curves | PASS | 0 |  |  |
| 2648_ge_make_collide | PASS | 0 |  |  |
| 2649_ge_flip_tube_direction | PASS | 0 |  |  |
| 264_material_lambert | PASS | 0 |  | #475 |
| 2650_ge_apply_settings_selected | PASS | 0 |  |  |
| 2651_ge_apply_settings_last | PASS | 0 |  |  |
| 2652_ge_remove_brush_sharing | PASS | 0 |  |  |
| 2653_ge_create_modifier | PASS | 0 |  |  |
| 2654_ge_set_modifier_fill_object | PASS | 0 |  |  |
| 2655_ge_loopbrushanimation | PASS | 0 |  |  |
| 2656_ge_makebrushspring | PASS | 0 |  |  |
| 2657_ge_bakespringanimation | PASS | 0 |  |  |
| 2658_ge_simplify_stroke_path_curves | PASS | 0 |  |  |
| 2659_ge_set_stroke_control_curves | PASS | 0 |  |  |
| 265_material_blinn | PASS | 0 |  | #475 |
| 2660_ge_transfer_strokes | PASS | 0 |  |  |
| 2661_ge_make_pressure_curve | PASS | 0 |  |  |
| 2662_tn_create_modifier | PASS | 0 |  |  |
| 2663_tn_add_new_toon_outline | PASS | 0 |  |  |
| 2664_tn_remove_toon_outlines | PASS | 0 |  |  |
| 2665_tn_convert_toon_to_polygons | LIMIT | 5 |  |  |
| 2666_sk_interactive_bind_skin | LIMIT | 1 |  |  |
| 2667_sk_move_weights_to_influences | PASS | 0 |  |  |
| 2668_sk_delete_skin_layers | PASS | 0 |  |  |
| 2669_cn_set_motion_path_key | PASS | 0 |  |  |
| 266_material_phong | PASS | 0 |  | #475 |
| 2670_pb_range_enabled_clips | PASS | 0 |  |  |
| 2671_pb_range_selected | PASS | 0 |  |  |
| 2672_pb_range_sound_length | PASS | 0 |  |  |
| 2673_vi_ghost_selected | PASS | 0 |  |  |
| 2674_vi_unghost_selected | PASS | 0 |  |  |
| 2675_vi_unghost_all | PASS | 0 |  |  |
| 2676_np16_per_point_emission | PASS | 0 |  |  |
| 2677_fl_gradients | PASS | 0 |  |  |
| 2678_fl_with_curve | PASS | 0 |  |  |
| 2679_fl16_extend_fluid | PASS | 0 |  |  |
| 267_material_phongE | PASS | 0 |  | #475 |
| 2680_fl16_edit_resolution | PASS | 0 |  |  |
| 2681_fl_make_motion_field | PASS | 0 |  |  |
| 2682_fl_dynamic_surface | PASS | 0 |  |  |
| 2683_nh_conv_current_positions | PASS | 0 |  |  |
| 2684_nh_conv_hair_constraints | PASS | 0 |  |  |
| 2685_nh_conv_start_curve_end_cvs | PASS | 0 |  |  |
| 2686_nh_conv_rest_curve_end_cvs | PASS | 0 |  |  |
| 2687_nh_conv_start_and_rest_end_cvs | PASS | 0 |  |  |
| 2688_nh16_display_all_curves | PASS | 0 |  |  |
| 2689_nh16_display_current_position | PASS | 0 |  |  |
| 268_material_anisotropic | PASS | 0 |  | #475 |
| 2690_nh16_display_start_position | PASS | 0 |  |  |
| 2691_nh16_display_rest_position | PASS | 0 |  |  |
| 2692_nh16_display_current_and_start | PASS | 0 |  |  |
| 2693_nh16_display_current_and_rest | PASS | 0 |  |  |
| 2694_nh_make_curves_dynamic | PASS | 0 |  |  |
| 2695_nh_add_output_curves | PASS | 0 |  |  |
| 2696_nh_new_hair_system | PASS | 0 |  |  |
| 2697_nh_transplant_hair | PASS | 0 |  |  |
| 2698_ncn_replace_members | PASS | 0 |  |  |
| 2699_fs_volume_axis | PASS | 0 |  |  |
| 269_material_surfaceShader | PASS | 0 |  | #475 |
| 2700_fs16_use_selected_as_source | PASS | 0 |  |  |
| 2701_fs_assign_to_selected | PASS | 0 |  |  |
| 2702_fs_initial_state_selected | PASS | 0 |  |  |
| 2703_fs_initial_state_clear | PASS | 0 |  |  |
| 2704_fs_initial_state_from_mesh | PASS | 0 |  |  |
| 2705_fs_relax_initial_state | LIMIT | 12 | unsupported |  |
| 2706_fs_resolve_interpenetration | PASS | 0 |  |  |
| 2707_fs_set_initial_state | PASS | 0 |  |  |
| 2708_fs_new_solver | PASS | 0 |  |  |
| 2709_ef_fireworks | LIMIT | 4 |  |  |
| 270_material_layeredShader | PASS | 0 |  | #475 |
| 2710_ef_shatter | PASS | 0 |  |  |
| 2711_ef16_create_curve_flow | LIMIT | 18 |  |  |
| 2712_ef_delete_selected_flow | PASS | 0 |  |  |
| 2713_ef16_smoke | PASS | 0 |  |  |
| 2714_ca_geometry_cache_create | PASS | 0 |  |  |
| 2715_ca_gc_geometryexportcache | PASS | 0 |  |  |
| 2716_ca_gc_disableallgeometrycache | PASS | 0 |  |  |
| 2717_ca_gc_enableallgeometrycache | PASS | 0 |  |  |
| 2718_ca_gc_geometryreplacecache | PASS | 0 |  |  |
| 2719_ca_gc_geometrymergecache | PASS | 0 |  |  |
| 271_material_ramp_shader | PASS | 0 |  | #475 |
| 2720_ca_gc_deletegeometrycache | PASS | 0 |  |  |
| 2721_ca_gc_geometryappendcache | PASS | 0 |  |  |
| 2722_ca_gc_geometryreplacecacheframes | PASS | 0 |  |  |
| 2723_ca_gc_geometrydeletecacheframes | PASS | 0 |  |  |
| 2724_ca_gc_deletehistoryaheadofgeomcache | PASS | 0 |  |  |
| 2725_nc_create_ncloth_cache | LIMIT | 11 |  |  |
| 2726_nc_nclothmergecache | LIMIT | 10 |  |  |
| 2727_nc_nclothreplacecache | LIMIT | 10 |  |  |
| 2728_nc_enableallcaches | LIMIT | 10 |  |  |
| 2729_nc_disableallcaches | LIMIT | 10 |  |  |
| 2730_nc_cacheappend | LIMIT | 10 |  |  |
| 2731_nc_fluiddeletecache | LIMIT | 10 |  |  |
| 2732_nc_replacecacheframes | LIMIT | 10 |  |  |
| 2733_nc_fluiddeletecacheframes | LIMIT | 10 |  |  |
| 2734_nc_movecachetoinput | LIMIT | 10 |  |  |
| 2735_nc_create_fluid_cache | PASS | 0 |  |  |
| 2736_nc_fluidmergecache | PASS | 0 |  |  |
| 2737_nc_fluidreplacecache | PASS | 0 |  |  |
| 2738_nc_particle_disk_cache | PASS | 0 |  |  |
| 2739_nc_memory_enable | PASS | 0 |  |  |
| 2740_nc_memory_disable | PASS | 0 |  |  |
| 2741_nc_memory_delete | PASS | 0 |  |  |
| 2742_rn_set_nurbs_tessellation | PASS | 0 |  |  |
| 2743_st_make_links | PASS | 0 |  |  |
| 2744_st_break_links | PASS | 0 |  |  |
| 2745_ge16_select_all | PASS | 0 |  |  |
| 2746_ge16_select_curve | PASS | 0 |  |  |
| 2747_ge16_select_key | PASS | 0 |  |  |
| 2748_ge16_select_in_tangent | PASS | 0 |  |  |
| 2749_ge16_select_out_tangent | PASS | 0 |  |  |
| 2750_uve16_texsnapstackshells | PASS | 0 |  |  |
| 2751_uve16_texstackshells | PASS | 0 |  |  |
| 2752_uve16_snap_together | PASS | 0 |  |  |
| 2753_uve_share_uv_instances | PASS | 0 |  |  |
| 2754_uve_select_shared_uv_instances | PASS | 0 |  |  |
| 2755_uve_make_instance_current | PASS | 0 |  |  |
| 2756_hs_convert_to_file_texture | PASS | 0 |  |  |
| 2757_ref_save_reference_edits | LIMIT | 5 | unsupported |  |
| 2758_tx_constraint_clip | PASS | 0 |  |  |
| 2759_tx_expression_clip | PASS | 0 |  |  |
| 2761_hs_export_selected_network | PASS | 0 |  |  |
| 2800_ncl_tex2vtx_bend | PASS | 0 |  |  |
| 2801_ncl_tex2vtx_bendAngleDropoff | PASS | 0 |  |  |
| 2802_ncl_tex2vtx_bounce | PASS | 0 |  |  |
| 2803_ncl_tex2vtx_collideStrength | PASS | 0 |  |  |
| 2804_ncl_tex2vtx_compression | PASS | 0 |  |  |
| 2805_ncl_tex2vtx_damp | PASS | 0 |  |  |
| 2806_ncl_tex2vtx_deform | PASS | 0 |  |  |
| 2807_ncl_tex2vtx_drag | PASS | 0 |  |  |
| 2808_ncl_tex2vtx_fieldMagnitude | PASS | 0 |  |  |
| 2809_ncl_tex2vtx_friction | PASS | 0 |  |  |
| 2810_ncl_tex2vtx_inputAttract | PASS | 0 |  |  |
| 2811_ncl_tex2vtx_lift | PASS | 0 |  |  |
| 2812_ncl_tex2vtx_mass | PASS | 0 |  |  |
| 2813_ncl_tex2vtx_restLengthScale | PASS | 0 |  |  |
| 2814_ncl_tex2vtx_restitutionAngle | PASS | 0 |  |  |
| 2815_ncl_tex2vtx_rigidity | PASS | 0 |  |  |
| 2816_ncl_tex2vtx_stickiness | PASS | 0 |  |  |
| 2817_ncl_tex2vtx_stretch | PASS | 0 |  |  |
| 2818_ncl_tex2vtx_tangentialDrag | PASS | 0 |  |  |
| 2819_ncl_tex2vtx_thickness | PASS | 0 |  |  |
| 2820_ncl_tex2vtx_wrinkle | PASS | 0 |  |  |
| 2821_ncn_tex2vtx_glueStrength | PASS | 0 |  |  |
| 2822_ncn_tex2vtx_strength | PASS | 0 |  |  |
| 2823_ncn_tex2vtx_weight | PASS | 0 |  |  |
| 2824_ncl_vtx2tex_bend | PASS | 0 |  |  |
| 2825_ncl_vtx2tex_bendAngleDropoff | PASS | 0 |  |  |
| 2826_ncl_vtx2tex_bounce | PASS | 0 |  |  |
| 2827_ncl_vtx2tex_collideStrength | PASS | 0 |  |  |
| 2828_ncl_vtx2tex_compression | PASS | 0 |  |  |
| 2829_ncl_vtx2tex_damp | PASS | 0 |  |  |
| 2830_ncl_vtx2tex_deform | PASS | 0 |  |  |
| 2831_ncl_vtx2tex_drag | PASS | 0 |  |  |
| 2832_ncl_vtx2tex_fieldMagnitude | PASS | 0 |  |  |
| 2833_ncl_vtx2tex_friction | PASS | 0 |  |  |
| 2834_ncl_vtx2tex_inputAttract | PASS | 0 |  |  |
| 2835_ncl_vtx2tex_lift | PASS | 0 |  |  |
| 2836_ncl_vtx2tex_mass | PASS | 0 |  |  |
| 2837_ncl_vtx2tex_restLengthScale | PASS | 0 |  |  |
| 2838_ncl_vtx2tex_restitutionAngle | PASS | 0 |  |  |
| 2839_ncl_vtx2tex_rigidity | PASS | 0 |  |  |
| 2840_ncl_vtx2tex_stickiness | PASS | 0 |  |  |
| 2841_ncl_vtx2tex_stretch | PASS | 0 |  |  |
| 2842_ncl_vtx2tex_tangentialDrag | PASS | 0 |  |  |
| 2843_ncl_vtx2tex_thickness | PASS | 0 |  |  |
| 2844_ncl_vtx2tex_wrinkle | PASS | 0 |  |  |
| 2845_ncn_vtx2tex_glueStrength | PASS | 0 |  |  |
| 2846_ncn_vtx2tex_strength | PASS | 0 |  |  |
| 2847_ncn_vtx2tex_weight | PASS | 0 |  |  |
| 2848_ncn_tearable_surface | LIMIT | 2 |  |  |
| 2849_tx_update_psd_networks | PASS | 0 |  |  |
| 2850_hs_update_psd_networks | PASS | 0 |  |  |
| 2851_hs_convert_psd_to_file | PASS | 0 |  |  |
| 2852_ref_add_proxy | LIMIT | 1 |  |  |
| 2853_ref_reload_proxy_as | LIMIT | 1 |  |  |
| 2854_ref_remove_proxy | LIMIT | 3 |  |  |
| 2855_se17_new_group | PASS | 0 |  |  |
| 2900_ge_ripple_delete | LIMIT | 6 |  |  |
| 2901_ge_redundant_keys | PASS | 0 |  |  |
| 2902_ds_ripple_delete | LIMIT | 4 |  |  |
| 2903_ds_redundant_keys | PASS | 0 |  |  |
| 2904_ds_offset_keys | PASS | 0 |  |  |
| 2905_ge_offset_curves | PASS | 0 |  |  |
| 2906_ge_clamp_curves | PASS | 0 |  |  |
| 2907_ge_buffer_curve_reference | PASS | 0 |  |  |
| 2908_trax_split | PASS | 0 |  |  |
| 2909_trax_merge | PASS | 0 |  |  |
| 2910_trax_trim_before | PASS | 0 |  |  |
| 2911_trax_trim_after | PASS | 0 |  |  |
| 2912_trax_copy_channel_offsets | PASS | 0 |  |  |
| 2913_trax_group | PASS | 0 |  |  |
| 2914_trax_ungroup | PASS | 0 |  |  |
| 2915_trax_set_clip_ghost_root | PASS | 0 |  |  |
| 2916_trax_activate_keys | PASS | 0 |  |  |
| 2917_trax_match_clips | PASS | 0 |  |  |
| 2918_trax_time_warp | PASS | 0 |  |  |
| 2919_trax_cut | PASS | 0 |  |  |
| 2920_trax_copy_paste | PASS | 0 |  |  |
| 2921_trax_geometry_cache | PASS | 0 |  |  |
| 2922_trax_merge_cache_clips | PASS | 0 |  |  |
| 2923_trax_eval_sequence | PASS | 0 |  |  |
| 2924_trax_eval_overlap | PASS | 0 |  |  |
| 2925_trax_eval_weights | PASS | 0 |  |  |
| 2926_trax_eval_hold_cycles | PASS | 0 |  |  |
| 2927_trax_eval_offsets | PASS | 0 |  |  |
| 2928_trax_eval_disabled_blend | PASS | 0 |  |  |
| 2929_me_smooth_proxy_shapes | PASS | 0 |  |  |
| 2930_me_smooth_proxy_follow | PASS | 0 |  |  |
| 3000_uve_stack_and_orient_shells | PASS | 0 |  |  |
| 3001_uve19_update_psd_networks | PASS | 0 |  |  |
| 3002_sh19_merge_targets_into_source | PASS | 0 |  |  |
| 3003_sh19_merge_targets_into_other | PASS | 0 |  |  |
| 3004_sh19_merge_targets_weighted | PASS | 0 |  |  |
| 3005_sh19_add_combination_target | PASS | 0 |  |  |
| 3006_sh19_deselect_all | PASS | 0 |  |  |
| 300_io_cube_transform | PASS | 0 |  |  |
| 300_io_cube_transform@fbx | PASS | 0 |  |  |
| 300_io_cube_transform@obj | PASS | 0 |  |  |
| 300_io_cube_transform@abc | PASS | 0 |  |  |
| 300_io_cube_transform@re-fbx | PASS | 0 |  |  |
| 300_io_cube_transform@re-obj | PASS | 0 |  |  |
| 300_io_cube_transform@re-abc | PASS | 0 |  |  |
| 301_io_hierarchy | PASS | 0 |  |  |
| 301_io_hierarchy@fbx | PASS | 0 |  |  |
| 301_io_hierarchy@obj | PASS | 0 |  |  |
| 301_io_hierarchy@abc | PASS | 0 |  |  |
| 301_io_hierarchy@re-fbx | PASS | 0 |  |  |
| 301_io_hierarchy@re-abc | PASS | 0 |  |  |
| 302_io_primitives | PASS | 0 |  |  |
| 302_io_primitives@fbx | PASS | 0 |  |  |
| 302_io_primitives@obj | PASS | 0 |  |  |
| 302_io_primitives@abc | PASS | 0 |  |  |
| 302_io_primitives@re-fbx | PASS | 0 |  |  |
| 302_io_primitives@re-obj | PASS | 0 |  |  |
| 303_io_bevel_uv | LIMIT | 11 |  |  |
| 303_io_bevel_uv@fbx | PASS | 0 |  |  |
| 303_io_bevel_uv@obj | PASS | 0 |  |  |
| 303_io_bevel_uv@abc | PASS | 0 |  |  |
| 303_io_bevel_uv@re-fbx | LIMIT | 11 |  |  |
| 303_io_bevel_uv@re-obj | LIMIT | 11 |  |  |
| 304_io_hard_soft_normals | PASS | 0 |  |  |
| 304_io_hard_soft_normals@fbx | PASS | 0 |  |  |
| 304_io_hard_soft_normals@obj | PASS | 0 |  |  |
| 304_io_hard_soft_normals@abc | PASS | 0 |  |  |
| 304_io_hard_soft_normals@re-fbx | PASS | 0 |  |  |
| 304_io_hard_soft_normals@re-obj | PASS | 0 |  |  |
| 305_io_extrude_uvs | PASS | 0 |  |  |
| 305_io_extrude_uvs@fbx | PASS | 0 |  |  |
| 305_io_extrude_uvs@obj | PASS | 0 |  |  |
| 305_io_extrude_uvs@abc | PASS | 0 |  |  |
| 305_io_extrude_uvs@re-fbx | PASS | 0 |  |  |
| 305_io_extrude_uvs@re-obj | PASS | 0 |  |  |
| 306_io_rotate_orders | PASS | 0 |  |  |
| 306_io_rotate_orders@fbx | PASS | 0 |  |  |
| 306_io_rotate_orders@abc | PASS | 0 |  |  |
| 306_io_rotate_orders@re-fbx | PASS | 0 |  |  |
| 306_io_rotate_orders@re-abc | PASS | 0 |  |  |
| 307_io_pivots | PASS | 0 |  |  |
| 307_io_pivots@fbx | PASS | 0 |  |  |
| 307_io_pivots@abc | PASS | 0 |  |  |
| 307_io_pivots@re-fbx | PASS | 0 |  |  |
| 308_io_anim_linear | PASS | 0 |  |  |
| 308_io_anim_linear@fbx | PASS | 0 |  |  |
| 308_io_anim_linear@abc | PASS | 0 |  |  |
| 308_io_anim_linear@re-fbx | PASS | 0 |  |  |
| 309_io_anim_tangents | PASS | 0 |  |  |
| 309_io_anim_tangents@fbx | PASS | 0 |  |  |
| 309_io_anim_tangents@re-fbx | PASS | 0 |  |  |
| 30_extrude_edge | PASS | 0 |  | #321 |
| 3100_mo_publish_node | PASS | 0 |  |  |
| 310_io_anim_tangent_angles | PASS | 0 |  |  |
| 310_io_anim_tangent_angles@fbx | PASS | 0 |  |  |
| 310_io_anim_tangent_angles@re-fbx | PASS | 0 |  |  |
| 311_io_skin_chain | PASS | 0 |  |  |
| 311_io_skin_chain@fbx | PASS | 0 |  |  |
| 311_io_skin_chain@re-fbx | PASS | 0 |  |  |
| 312_io_joint_orient | PASS | 0 |  |  |
| 312_io_joint_orient@fbx | PASS | 0 |  |  |
| 312_io_joint_orient@re-fbx | PASS | 0 |  |  |
| 313_io_camera | PASS | 0 |  |  |
| 313_io_camera@fbx | PASS | 0 |  |  |
| 313_io_camera@abc | PASS | 0 |  |  |
| 313_io_camera@re-fbx | PASS | 0 |  |  |
| 314_io_lights | PASS | 0 |  |  |
| 314_io_lights@fbx | PASS | 0 |  |  |
| 314_io_lights@re-fbx | PASS | 0 |  |  |
| 315_io_materials | PASS | 0 |  |  |
| 315_io_materials@fbx | PASS | 0 |  |  |
| 315_io_materials@obj | PASS | 0 |  |  |
| 315_io_materials@re-fbx | PASS | 0 |  |  |
| 315_io_materials@re-obj | PASS | 0 |  |  |
| 316_io_negative_scale | PASS | 0 |  |  |
| 316_io_negative_scale@fbx | PASS | 0 |  |  |
| 316_io_negative_scale@obj | PASS | 0 |  |  |
| 316_io_negative_scale@abc | PASS | 0 |  |  |
| 316_io_negative_scale@re-fbx | PASS | 0 |  |  |
| 317_io_uv_sets | PASS | 0 |  |  |
| 317_io_uv_sets@fbx | PASS | 0 |  |  |
| 317_io_uv_sets@obj | PASS | 0 |  |  |
| 317_io_uv_sets@re-fbx | PASS | 0 |  |  |
| 318_io_blendshape | PASS | 0 |  |  |
| 318_io_blendshape@fbx | PASS | 0 |  |  |
| 318_io_blendshape@re-fbx | PASS | 0 |  |  |
| 319_io_locator_group | PASS | 0 |  |  |
| 319_io_locator_group@fbx | PASS | 0 |  |  |
| 319_io_locator_group@abc | PASS | 0 |  |  |
| 319_io_locator_group@re-fbx | PASS | 0 |  |  |
| 31_extrude_edge_local | PASS | 0 |  | #321 |
| 320_io_animated_camera | PASS | 0 |  |  |
| 320_io_animated_camera@fbx | PASS | 0 |  |  |
| 320_io_animated_camera@abc | PASS | 0 |  |  |
| 320_io_animated_camera@re-fbx | PASS | 0 |  |  |
| 32_extrude_face_options | PASS | 0 |  | #378, #418 |
| 3300_piv_ws_scaled_rotate | PASS | 0 |  |  |
| 3301_piv_ra_shear_freeze | PASS | 0 |  |  |
| 3302_piv_scale_p_partial_freeze | PASS | 0 |  |  |
| 3303_piv_keyed_rotate_pivot | PASS | 0 |  |  |
| 3304_piv_locator_local_position | PASS | 0 |  |  |
| 330_uv_edit_move_shell | PASS | 0 |  |  |
| 331_uv_edit_rotate_shell | PASS | 0 |  |  |
| 332_uv_edit_scale_shell | PASS | 0 |  |  |
| 333_uv_edit_absolute | PASS | 0 |  |  |
| 334_uv_flip_u_local | PASS | 0 |  |  |
| 335_uv_flip_v_global | PASS | 0 |  |  |
| 336_uv_rotate_shell_center | PASS | 0 |  |  |
| 337_uv_layout_spacing | PASS | 0 |  |  |
| 338_uv_layout_stretch | PASS | 0 |  |  |
| 339_uv_texel_density_get | PASS | 0 | adapter |  |
| 33_extrude_vertex | PASS | 0 |  |  |
| 3400_mel_language_values | PASS | 0 |  |  |
| 3401_mel_primitives_flags | PASS | 0 |  |  |
| 3402_mel_loop_grid | PASS | 0 |  |  |
| 3403_mel_proc_ring_group | PASS | 0 |  |  |
| 3404_mel_string_rename | PASS | 0 |  |  |
| 3405_mel_attrs_connect | PASS | 0 |  |  |
| 3406_mel_keyframes | PASS | 0 |  |  |
| 3407_mel_hierarchy | PASS | 0 |  |  |
| 3408_mel_select_ls | PASS | 0 |  |  |
| 3409_mel_extrude_bevel | FAIL | 1 |  |  |
| 340_uv_straighten_border | PASS | 0 |  |  |
| 3410_mel_switch_while | PASS | 0 |  |  |
| 3411_mel_catch_eval | PASS | 0 |  |  |
| 3412_mel_joints_chain | PASS | 0 |  |  |
| 3413_mel_camera_lights | PASS | 0 |  |  |
| 3414_mel_materials | PASS | 0 |  |  |
| 3415_mel_layers_sets | PASS | 0 |  |  |
| 3416_mel_vectors_locators | PASS | 0 |  |  |
| 3417_mel_xform_freeze | PASS | 0 |  |  |
| 3418_mel_arrays_procs | PASS | 0 |  |  |
| 3419_mel_curves | PASS | 0 |  |  |
| 341_uv_unfold3d_pinned | LIMIT | 10 |  |  |
| 3420_mel_constraints | PASS | 0 |  |  |
| 3421_mel_duplicate_offsets | PASS | 0 |  |  |
| 3422_mel_query_results | PASS | 0 |  |  |
| 3423_mel_for_in_selection | PASS | 0 |  |  |
| 3424_mel_smooth_delete_history | PASS | 0 |  |  |
| 3425_mel_global_vars | PASS | 0 |  |  |
| 3426_mel_source_file | PASS | 0 |  |  |
| 3427_mel_python_command | PASS | 0 |  |  |
| 3428_mel_string_builtins | PASS | 0 |  |  |
| 3429_mel_function_syntax_cmds | PASS | 0 |  |  |
| 342_uv_unfold_legacy_pinned | PASS | 0 |  |  |
| 343_uv_move_uv_node | PASS | 0 |  |  |
| 34_bridge_edge | PASS | 0 |  | #337 |
| 3500_ma_io_cube_transform | PASS | 0 |  |  |
| 3500_ma_io_cube_transform@ma | PASS | 0 |  |  |
| 3500_ma_io_cube_transform@re-ma | PASS | 0 |  |  |
| 3501_ma_io_hierarchy | PASS | 0 |  |  |
| 3501_ma_io_hierarchy@ma | PASS | 0 |  |  |
| 3501_ma_io_hierarchy@re-ma | PASS | 0 |  |  |
| 3502_ma_io_primitives | PASS | 0 |  |  |
| 3502_ma_io_primitives@ma | PASS | 0 |  |  |
| 3502_ma_io_primitives@re-ma | PASS | 0 |  |  |
| 3503_ma_io_bevel_uv | LIMIT | 11 |  |  |
| 3503_ma_io_bevel_uv@ma | LIMIT | 11 |  |  |
| 3503_ma_io_bevel_uv@re-ma | LIMIT | 10 |  |  |
| 3504_ma_io_hard_soft_normals | PASS | 0 |  |  |
| 3504_ma_io_hard_soft_normals@ma | PASS | 0 |  |  |
| 3504_ma_io_hard_soft_normals@re-ma | PASS | 0 |  |  |
| 3505_ma_io_extrude_uvs | PASS | 0 |  |  |
| 3505_ma_io_extrude_uvs@ma | PASS | 0 |  |  |
| 3505_ma_io_extrude_uvs@re-ma | PASS | 0 |  |  |
| 3506_ma_io_rotate_orders | PASS | 0 |  |  |
| 3506_ma_io_rotate_orders@ma | PASS | 0 |  |  |
| 3506_ma_io_rotate_orders@re-ma | PASS | 0 |  |  |
| 3507_ma_io_pivots | PASS | 0 |  |  |
| 3507_ma_io_pivots@ma | PASS | 0 |  |  |
| 3507_ma_io_pivots@re-ma | PASS | 0 |  |  |
| 3508_ma_io_anim_linear | PASS | 0 |  |  |
| 3508_ma_io_anim_linear@ma | PASS | 0 |  |  |
| 3508_ma_io_anim_linear@re-ma | PASS | 0 |  |  |
| 3509_ma_io_anim_tangents | PASS | 0 |  |  |
| 3509_ma_io_anim_tangents@ma | PASS | 0 |  |  |
| 3509_ma_io_anim_tangents@re-ma | PASS | 0 |  |  |
| 350_layer_create_selection | PASS | 0 |  |  |
| 3510_ma_io_anim_tangent_angles | PASS | 0 |  |  |
| 3510_ma_io_anim_tangent_angles@ma | PASS | 0 |  |  |
| 3510_ma_io_anim_tangent_angles@re-ma | PASS | 0 |  |  |
| 3511_ma_io_skin_chain | PASS | 0 |  |  |
| 3511_ma_io_skin_chain@ma | PASS | 0 |  |  |
| 3511_ma_io_skin_chain@re-ma | PASS | 0 |  |  |
| 3512_ma_io_joint_orient | PASS | 0 |  |  |
| 3512_ma_io_joint_orient@ma | PASS | 0 |  |  |
| 3512_ma_io_joint_orient@re-ma | PASS | 0 |  |  |
| 3513_ma_io_camera | PASS | 0 |  |  |
| 3513_ma_io_camera@ma | PASS | 0 |  |  |
| 3513_ma_io_camera@re-ma | PASS | 0 |  |  |
| 3514_ma_io_lights | PASS | 0 |  |  |
| 3514_ma_io_lights@ma | PASS | 0 |  |  |
| 3514_ma_io_lights@re-ma | PASS | 0 |  |  |
| 3515_ma_io_materials | PASS | 0 |  |  |
| 3515_ma_io_materials@ma | PASS | 0 |  |  |
| 3515_ma_io_materials@re-ma | PASS | 0 |  |  |
| 3516_ma_io_negative_scale | PASS | 0 |  |  |
| 3516_ma_io_negative_scale@ma | PASS | 0 |  |  |
| 3516_ma_io_negative_scale@re-ma | PASS | 0 |  |  |
| 3517_ma_io_uv_sets | PASS | 0 |  |  |
| 3517_ma_io_uv_sets@ma | PASS | 0 |  |  |
| 3517_ma_io_uv_sets@re-ma | PASS | 0 |  |  |
| 3518_ma_io_blendshape | PASS | 0 |  |  |
| 3518_ma_io_blendshape@ma | PASS | 0 |  |  |
| 3518_ma_io_blendshape@re-ma | PASS | 0 |  |  |
| 3519_ma_io_locator_group | PASS | 0 |  |  |
| 3519_ma_io_locator_group@ma | PASS | 0 |  |  |
| 3519_ma_io_locator_group@re-ma | PASS | 0 |  |  |
| 351_layer_members_edit | PASS | 0 |  |  |
| 3520_ma_io_animated_camera | PASS | 0 |  |  |
| 3520_ma_io_animated_camera@ma | PASS | 0 |  |  |
| 3520_ma_io_animated_camera@re-ma | PASS | 0 |  |  |
| 3521_ma_layer_create_selection | PASS | 0 |  |  |
| 3521_ma_layer_create_selection@ma | PASS | 0 |  |  |
| 3521_ma_layer_create_selection@re-ma | PASS | 0 |  |  |
| 3522_ma_layer_members_edit | PASS | 0 |  |  |
| 3522_ma_layer_members_edit@ma | PASS | 0 |  |  |
| 3522_ma_layer_members_edit@re-ma | PASS | 0 |  |  |
| 3523_ma_layer_visibility | PASS | 0 |  |  |
| 3523_ma_layer_visibility@ma | PASS | 0 |  |  |
| 3523_ma_layer_visibility@re-ma | PASS | 0 |  |  |
| 3524_ma_layer_display_type | PASS | 0 |  |  |
| 3524_ma_layer_display_type@ma | PASS | 0 |  |  |
| 3524_ma_layer_display_type@re-ma | PASS | 0 |  |  |
| 3525_ma_layer_hierarchy | PASS | 0 |  |  |
| 3525_ma_layer_hierarchy@ma | PASS | 0 |  |  |
| 3525_ma_layer_hierarchy@re-ma | PASS | 0 |  |  |
| 3526_ma_sets_create | PASS | 0 |  |  |
| 3526_ma_sets_create@ma | PASS | 0 |  |  |
| 3526_ma_sets_create@re-ma | PASS | 0 |  |  |
| 3527_ma_sets_add_remove | PASS | 0 |  |  |
| 3527_ma_sets_add_remove@ma | PASS | 0 |  |  |
| 3527_ma_sets_add_remove@re-ma | PASS | 0 |  |  |
| 3528_ma_sets_components | PASS | 0 |  |  |
| 3528_ma_sets_components@ma | PASS | 0 |  |  |
| 3528_ma_sets_components@re-ma | PASS | 0 |  |  |
| 352_layer_visibility | PASS | 0 |  |  |
| 353_layer_display_type | PASS | 0 |  |  |
| 354_layer_playback_delete | PASS | 0 |  |  |
| 3550_ma_history_chain | FAIL | 10 |  |  |
| 3550_ma_history_chain@ma | FAIL | 10 |  |  |
| 3550_ma_history_chain@re-ma | FAIL | 10 |  |  |
| 3551_ma_primitives_history | PASS | 0 |  |  |
| 3551_ma_primitives_history@ma | PASS | 0 |  |  |
| 3551_ma_primitives_history@re-ma | PASS | 0 |  |  |
| 3552_ma_curves_locators | PASS | 0 |  |  |
| 3552_ma_curves_locators@ma | PASS | 0 |  |  |
| 3552_ma_curves_locators@re-ma | PASS | 0 |  |  |
| 3553_ma_custom_attrs_connections | PASS | 0 |  |  |
| 3553_ma_custom_attrs_connections@ma | PASS | 0 |  |  |
| 3553_ma_custom_attrs_connections@re-ma | PASS | 0 |  |  |
| 355_layer_hierarchy | PASS | 0 |  |  |
| 356_sets_create | PASS | 0 |  |  |
| 357_sets_add_remove | PASS | 0 |  |  |
| 358_sets_components | PASS | 0 |  |  |
| 359_partition | PASS | 0 |  |  |
| 35_bridge_divisions | PASS | 0 |  | #337 |
| 3600_al_smart_direct_auto | PASS | 0 |  |  |
| 3601_al_smart_direct_types | PASS | 0 |  |  |
| 3602_al_smart_direct_cut | PASS | 0 |  |  |
| 3603_al_sparse_direct | PASS | 0 |  |  |
| 3604_al_smart_constraint | PASS | 0 |  |  |
| 3605_al_smart_fidelity_constraint | FAIL | 4 |  |  |
| 3606_al_sparse_constraint | PASS | 0 |  |  |
| 3607_al_oversampling | PASS | 0 |  |  |
| 3608_al_bake_layered_plain | PASS | 0 |  |  |
| 3609_al_bake_layered_new_layer | PASS | 0 |  |  |
| 360_sets_union_intersection | PASS | 0 |  |  |
| 3610_al_bake_layered_remove_attrs | PASS | 0 |  |  |
| 3611_al_bake_layered_clear_anim | PASS | 0 |  |  |
| 3612_al_bake_layered_smart | FAIL | 2 |  |  |
| 3613_al_bake_layered_sparse | PASS | 0 |  |  |
| 3614_al_bake_layered_resolve | PASS | 0 |  |  |
| 3615_al_bake_layered_two_new_layer_smart | FAIL | 2 |  |  |
| 3620_al_merge_base_layer | PASS | 0 |  |  |
| 3621_al_merge_two_layers | PASS | 0 |  |  |
| 3622_al_merge_none_selected | PASS | 0 |  |  |
| 3623_al_merge_keep_layers | PASS | 0 |  |  |
| 3624_al_merge_sample_by2 | PASS | 0 |  |  |
| 3625_al_merge_result_override | PASS | 0 |  |  |
| 3626_al_merge_smart_base | FAIL | 3 |  |  |
| 3627_al_merge_smart_two_layers | FAIL | 1 |  |  |
| 3628_al_merge_override_layer_base | FAIL | 4 |  |  |
| 3629_al_merge_base_only_selected | PASS | 0 |  |  |
| 3630_al_merge_smart_fidelity | FAIL | 5 |  |  |
| 3631_al_merge_oversampling2 | PASS | 0 |  |  |
| 36_append_polygon | PASS | 0 |  |  |
| 3700_uifix_bridge_cmd_default | PASS | 0 |  |  |
| 3701_uifix_nurbs_plane_degrees | PASS | 0 |  |  |
| 37_split_polysplit | PASS | 0 |  | #27 |
| 38_connect | PASS | 0 |  | #322, #421 |
| 39_insert_edge_loop | PASS | 0 |  | #321 |
| 400_wf_table | LIMIT | 10 |  |  |
| 401_wf_mug | LIMIT | 9 |  |  |
| 402_wf_uv_box | LIMIT | 7 |  |  |
| 403_wf_arm_rig | PASS | 0 |  |  |
| 404_wf_bouncing_ball | PASS | 0 |  |  |
| 405_wf_camera_move | PASS | 0 |  |  |
| 406_wf_housekeeping | PASS | 0 |  |  |
| 407_wf_duplicate_array | PASS | 0 |  |  |
| 408_wf_mirror_geometry | PASS | 0 |  |  |
| 409_wf_combine_separate | PASS | 0 |  |  |
| 40_merge_vertex | PASS | 0 |  | #530 |
| 410_wf_blendshape_face | PASS | 0 |  |  |
| 411_wf_constraint_chain | PASS | 0 |  |  |
| 412_wf_stairs | PASS | 0 |  |  |
| 413_wf_pillar | PASS | 0 |  |  |
| 414_wf_blade | PASS | 0 |  |  |
| 415_wf_rock | PASS | 0 |  |  |
| 416_wf_uv_cylinder | LIMIT | 10 |  |  |
| 417_wf_leg_ik_sc | PASS | 0 |  |  |
| 418_wf_retime | PASS | 0 |  |  |
| 419_wf_squash_driven | PASS | 0 |  |  |
| 41_merge_to_center | PASS | 0 |  | #530 |
| 420_wf_turntable | PASS | 0 |  |  |
| 421_wf_cleanup_names | PASS | 0 | adapter |  |
| 422_wf_mirror_rig | PASS | 0 | adapter |  |
| 423_wf_lattice_bake | PASS | 0 |  |  |
| 424_wf_bend_bake | PASS | 0 |  |  |
| 425_wf_cluster_anim | PASS | 0 |  |  |
| 426_wf_handle_extrude_curve | PASS | 0 |  |  |
| 427_wf_door_boolean | PASS | 0 |  |  |
| 428_wf_uv_combined_layout | LIMIT | 10 |  |  |
| 429_wf_parent_hierarchy_anim | PASS | 0 |  |  |
| 42_collapse_edge | PASS | 0 |  |  |
| 43_collapse_facet | PASS | 0 |  |  |
| 440_mn_cleanup_winged | PASS | 0 |  |  |
| 441_mn_fill_hole_two | PASS | 0 |  |  |
| 442_mn_mirror_y_nomerge | PASS | 0 |  |  |
| 443_mn_mirror_bbox_z | PASS | 0 |  |  |
| 444_mn_remesh_counts | LIMIT | 2 |  |  |
| 445_mn_retopo_counts | LIMIT | 4 |  |  |
| 446_mn_harden_sphere | PASS | 0 |  |  |
| 447_mn_soften_angle30 | PASS | 0 |  |  |
| 448_mn_conform | PASS | 0 |  |  |
| 449_mn_reverse_faces | PASS | 0 |  |  |
| 44_delete_edge | PASS | 0 |  |  |
| 450_mn_edge_flow | PASS | 0 |  |  |
| 451_mn_merge_two_center | PASS | 0 |  |  |
| 452_mn_target_weld_snap | PASS | 0 |  |  |
| 453_mn_merge_d0_coincident | LIMIT | 2 |  |  |
| 454_mn_bevel_segments3 | PASS | 0 |  |  |
| 455_mn_bevel_chamfer_off | LIMIT | 2 |  |  |
| 456_mn_bevel_fraction03 | PASS | 0 |  |  |
| 457_mn_bevel_mitering | PASS | 0 |  |  |
| 458_mn_extrude_local_translate | PASS | 0 |  |  |
| 459_mn_extrude_divisions3 | PASS | 0 |  |  |
| 45_delete_vertex | PASS | 0 |  |  |
| 460_mn_extrude_separate_faces | PASS | 0 |  |  |
| 461_mn_bridge_offset_curve | PASS | 0 |  |  |
| 462_mn_bridge_twist_taper | PASS | 0 |  |  |
| 463_mn_smooth_div2 | PASS | 0 |  |  |
| 464_mn_smooth_linear | PASS | 0 |  |  |
| 465_mn_smooth_keep_border_off | PASS | 0 |  |  |
| 466_mn_instance_to_object | PASS | 0 | adapter |  |
| 467_mn_smooth_preview_to_poly | PASS | 0 | adapter |  |
| 468_mn_mirror_skin_weights | PASS | 0 |  |  |
| 469_mn_normalize_weights | PASS | 0 |  |  |
| 46_add_divisions | PASS | 0 |  |  |
| 470_mn_prune_weights | PASS | 0 |  |  |
| 471_mn_wrap | PASS | 0 | adapter |  |
| 472_mn_wire | PASS | 0 |  |  |
| 473_mn_sculpt | LIMIT | 11 |  |  |
| 474_mn_bake_sample_by2 | PASS | 0 |  |  |
| 475_mn_bake_preserve_outside | PASS | 0 |  |  |
| 476_mn_bake_sparse | PASS | 0 |  |  |
| 477_mn_bake_ik_joints | PASS | 0 |  |  |
| 478_mn_mirror_skin_xy | PASS | 0 |  |  |
| 479_mn_fill_hole_triangulate | PASS | 0 |  |  |
| 47_add_divisions_linear | PASS | 0 |  |  |
| 48_poke | PASS | 0 |  |  |
| 49_wedge | PASS | 0 |  |  |
| 500_ht_file_texture | PASS | 0 |  | #25, #122 |
| 501_ht_place2d_defaults | PASS | 0 |  | #25, #122 |
| 502_ht_place2d_connect_file | PASS | 0 |  | #25, #122 |
| 503_ht_checker | PASS | 0 |  | #25, #122 |
| 504_ht_ramp | PASS | 0 |  | #25, #122 |
| 505_ht_noise | PASS | 0 |  | #25, #122 |
| 506_ht_bump2d | PASS | 0 |  | #25, #122 |
| 507_ht_multiply_divide | PASS | 0 |  | #122 |
| 508_ht_multiply_divide_ops | PASS | 0 |  | #122 |
| 509_ht_plus_minus_average | PASS | 0 |  | #122 |
| 50_chip_off | PASS | 0 |  |  |
| 510_ht_reverse | PASS | 0 |  | #122 |
| 511_ht_condition | PASS | 0 |  | #122 |
| 512_ht_blend_colors | PASS | 0 |  | #122 |
| 513_ht_clamp | PASS | 0 |  | #122 |
| 514_ht_remap_value | PASS | 0 |  | #122 |
| 515_ht_md_drives_transform | PASS | 0 |  | #122 |
| 516_ht_node_names_ls | PASS | 0 |  | #25, #122 |
| 517_ht_file_to_lambert | PASS | 0 |  | #25, #122 |
| 518_ht_set_range | PASS | 0 |  | #122 |
| 519_ht_condition_drives_vis | PASS | 0 |  | #122 |
| 51_duplicate_face | PASS | 0 |  |  |
| 520_rs_render_globals | PASS | 0 |  | #101, #123 |
| 521_rs_resolution | PASS | 0 |  | #101, #345 |
| 522_rs_current_renderer | PASS | 0 |  | #101, #123 |
| 523_rs_set_resolution | PASS | 0 |  | #101, #345, #533 |
| 524_rs_frame_range | PASS | 0 |  | #101 |
| 525_rs_image_format | PASS | 0 |  | #101 |
| 52_extract | PASS | 0 |  |  |
| 530_dp_hide_show | PASS | 0 |  | #322, #223 |
| 531_dp_show_hidden_all | PASS | 0 |  | #322, #223 |
| 532_dp_hide_group | PASS | 0 |  | #223 |
| 533_dp_isolate_by_visibility | PASS | 0 |  |  |
| 534_dp_template | PASS | 0 |  |  |
| 535_dp_override_reference | PASS | 0 |  |  |
| 536_dp_override_color | PASS | 0 |  |  |
| 537_dp_override_shape | PASS | 0 |  |  |
| 538_dp_display_smoothness | PASS | 0 |  |  |
| 539_dp_smooth_level | PASS | 0 |  |  |
| 53_mirror_half | PASS | 0 |  |  |
| 540_dp_poly_options_normals | PASS | 0 |  |  |
| 541_dp_poly_options_query | PASS | 0 |  |  |
| 545_ol_reorder_front | PASS | 0 |  |  |
| 546_ol_reorder_back | PASS | 0 |  |  |
| 547_ol_reorder_relative | PASS | 0 |  |  |
| 548_ol_ls_dag_after_reorder | PASS | 0 |  |  |
| 549_ol_parent_add_instance | PASS | 0 |  |  |
| 54_circularize | PASS | 0 |  | #465, #321 |
| 550_ol_parent_shape | PASS | 0 |  |  |
| 551_ol_all_descendents_order | PASS | 0 |  |  |
| 552_ol_all_descendents_shapes | PASS | 0 |  |  |
| 553_ol_parent_world_order | PASS | 0 |  |  |
| 554_ol_reorder_multi | PASS | 0 |  |  |
| 55_triangulate | PASS | 0 |  |  |
| 560_ge_euler_filter | PASS | 0 |  | #192, #110 |
| 561_ge_euler_filter_xyz | PASS | 0 |  | #192, #110 |
| 562_ge_simplify | PASS | 0 |  | #192 |
| 563_ge_keyframe_move_over | PASS | 0 |  | #192 |
| 564_ge_keyframe_move_option | PASS | 0 |  | #192 |
| 565_ge_set_key_insert | PASS | 0 |  | #192 |
| 566_ge_snap_key_time | PASS | 0 |  | #192 |
| 567_ge_snap_key_value | PASS | 0 |  | #192 |
| 568_ge_value_relative_multi | PASS | 0 |  | #192 |
| 569_ge_value_absolute_multi | PASS | 0 |  | #192 |
| 56_quadrangulate | PASS | 0 |  |  |
| 570_ge_infinity_linear | PASS | 0 |  | #192 |
| 571_ge_infinity_cycle_offset | PASS | 0 |  | #192 |
| 572_ge_infinity_constant_flat | PASS | 0 |  | #192 |
| 573_ge_cut_key_range | PASS | 0 |  | #192 |
| 575_df_delta_mush | PASS | 0 |  | #112 |
| 576_df_delta_mush_iter | PASS | 0 |  | #112 |
| 577_df_tension | PASS | 0 |  | #112 |
| 578_df_shrink_wrap | PASS | 0 |  | #112 |
| 579_df_proximity_wrap | LIMIT | 10 |  | #112 |
| 57_reduce | LIMIT | 3 |  |  |
| 580_df_soft_mod | PASS | 0 |  | #112 |
| 581_df_soft_mod_offcenter | PASS | 0 |  | #112 |
| 582_df_wrap_move_driver | PASS | 0 | adapter | #112 |
| 583_df_jiggle | PASS | 0 |  | #112 |
| 584_df_deformer_counts | PASS | 0 |  | #112, #129 |
| 585_df_tension_bulge | PASS | 0 |  | #112 |
| 58_boolean_union | PASS | 0 |  |  |
| 590_al_create | PASS | 0 |  | #111, #143 |
| 591_al_add_object | PASS | 0 |  | #111, #143 |
| 592_al_key_on_layer | PASS | 0 |  | #111, #143 |
| 593_al_weight | PASS | 0 |  | #111, #143 |
| 594_al_mute | PASS | 0 |  | #111, #143 |
| 595_al_override | PASS | 0 |  | #111, #143 |
| 596_cs_character_create | PASS | 0 |  | #103, #104 |
| 597_cs_character_key | PASS | 0 |  | #103, #104 |
| 598_cs_character_add_remove | PASS | 0 |  | #103, #104 |
| 59_boolean_difference | PASS | 0 |  |  |
| 600_cn_geometry | PASS | 0 |  | #106 |
| 601_cn_geometry_plane | PASS | 0 |  | #106 |
| 602_cn_normal | PASS | 0 |  | #106 |
| 603_cn_tangent | PASS | 0 |  | #106 |
| 604_cn_pole_vector_rp | PASS | 0 |  | #106 |
| 605_cn_parent_multi_weights | PASS | 0 |  | #106 |
| 606_cn_parent_weight_edit | PASS | 0 |  | #106 |
| 607_cn_weight_keying | PASS | 0 |  | #106 |
| 608_cn_point_three_targets | PASS | 0 |  | #106 |
| 609_cn_orient_two_targets | PASS | 0 |  | #106 |
| 60_boolean_intersection | PASS | 0 |  |  |
| 610_cn_parent_offset_multi | PASS | 0 |  | #106 |
| 611_cn_aim_up_object | PASS | 0 |  | #106 |
| 61_separate | PASS | 0 |  |  |
| 620_nc_rebuild_default | PASS | 0 |  | #114 |
| 621_nc_rebuild_linear8 | PASS | 0 |  | #114 |
| 622_nc_rebuild_kr2 | PASS | 0 |  | #114 |
| 623_nc_rebuild_keep_cps | PASS | 0 |  | #114 |
| 624_nc_reverse | PASS | 0 |  | #114 |
| 625_nc_offset_circle | LIMIT | 3 |  | #114 |
| 626_nc_offset_open | LIMIT | 10 |  | #114 |
| 627_nc_fillet | PASS | 0 |  | #114 |
| 628_nc_attach | PASS | 0 |  | #114 |
| 629_nc_attach_blend | PASS | 0 |  | #114 |
| 62_flip_edge | PASS | 0 |  |  |
| 630_nc_detach | PASS | 0 |  | #114 |
| 631_nc_detach_two | PASS | 0 |  | #114 |
| 632_nc_extend | PASS | 0 |  | #114 |
| 633_nc_extend_circular_start | PASS | 0 |  | #114 |
| 634_nc_insert_knot | PASS | 0 |  | #114 |
| 635_nc_insert_knot_between | PASS | 0 |  | #114 |
| 636_nc_smooth | PASS | 0 |  | #114 |
| 637_nc_close | PASS | 0 |  | #114 |
| 638_nc_close_blend | PASS | 0 |  | #114 |
| 639_nc_open_circle | PASS | 0 |  | #114 |
| 63_soften_edge | PASS | 0 |  | #342 |
| 640_nc_curve_on_surface | PASS | 0 |  | #114 |
| 641_nc_bezier | PASS | 0 |  | #114 |
| 642_nc_bezier_two_segments | PASS | 0 |  | #114 |
| 643_nc_arclen | PASS | 0 |  | #114 |
| 644_nc_point_on_curve | PASS | 0 |  | #114 |
| 645_nc_point_on_curve_percent | PASS | 0 |  | #114 |
| 646_nc_point_on_curve_node | PASS | 0 |  | #114 |
| 64_harden_edge | PASS | 0 |  | #342 |
| 650_ns_loft_two | PASS | 0 |  | #114, #138 |
| 651_ns_loft_three | PASS | 0 |  | #114, #138 |
| 652_ns_loft_ss2_linear | PASS | 0 |  | #114, #138 |
| 653_ns_loft_nonuniform | PASS | 0 |  | #114, #138 |
| 654_ns_revolve_default | PASS | 0 |  | #114, #138 |
| 655_ns_revolve_half | PASS | 0 |  | #114, #138 |
| 656_ns_revolve_x_axis | PASS | 0 |  | #114, #138 |
| 657_ns_revolve_linear | PASS | 0 |  | #114, #138 |
| 658_ns_extrude_tube | PASS | 0 |  | #114, #138 |
| 659_ns_extrude_distance | PASS | 0 |  | #114, #138 |
| 65_default_normals | PASS | 0 |  |  |
| 660_ns_planar | PASS | 0 |  | #114, #138 |
| 661_ns_birail1 | PASS | 0 |  | #114, #138 |
| 662_ns_birail2 | PASS | 0 |  | #114, #138 |
| 663_ns_boundary | PASS | 0 |  | #114, #138 |
| 664_ns_square | PASS | 0 |  | #114, #138 |
| 665_ns_rebuild_surface | LIMIT | 10 |  | #114, #138 |
| 666_ns_rebuild_surface_linear | PASS | 0 |  | #114, #138 |
| 667_ns_reverse_u | PASS | 0 |  | #114, #138 |
| 668_ns_reverse_swap | PASS | 0 |  | #114, #138 |
| 669_ns_insert_isoparm | PASS | 0 |  | #114, #138 |
| 66_reverse_normals | PASS | 0 |  |  |
| 670_ns_point_on_surface | PASS | 0 |  | #114, #138 |
| 671_ns_point_on_surface_param | PASS | 0 |  | #114, #138 |
| 672_nt_n2p_general | LIMIT | 4 |  | #114 |
| 673_nt_n2p_count_tris | LIMIT | 10 |  | #114 |
| 674_nt_n2p_standard_chord | LIMIT | 5 |  | #114 |
| 675_nt_n2p_general_uniform | PASS | 0 |  | #114 |
| 67_fill_hole | PASS | 0 |  |  |
| 680_xm_spin_edge | PASS | 0 |  | #321 |
| 681_xm_spin_edge_back | PASS | 0 |  | #321 |
| 682_xm_move_vertex_t | PASS | 0 |  | #321 |
| 683_xm_move_vertex_local | PASS | 0 |  | #321 |
| 684_xm_move_edge_local | PASS | 0 |  | #321 |
| 685_xm_move_facet_local | PASS | 0 |  | #321 |
| 686_xm_move_facet_scale | PASS | 0 |  | #321 |
| 687_xm_move_facet_world_scale | PASS | 0 |  | #321 |
| 688_xm_slide_edge | PASS | 0 |  | #262, #391 |
| 689_xm_slide_edge_abs | PASS | 0 |  | #262, #391 |
| 68_crease | PASS | 0 |  |  |
| 690_xm_extrude_kft_off_div | PASS | 0 |  | #184, #418 |
| 691_xm_extrude_kft_on_div | PASS | 0 |  | #184, #418 |
| 692_xm_bevel_mitering_uniform | PASS | 0 |  | #149, #213 |
| 693_xm_bevel_mitering_patch | PASS | 0 |  | #149, #213 |
| 694_xm_bevel_chamfer_off | PASS | 0 |  | #368 |
| 695_xm_bevel_chamfer_off_3seg | LIMIT | 2 |  | #368 |
| 696_xm_cut | PASS | 0 |  |  |
| 697_xm_cut_delete | PASS | 0 |  |  |
| 698_xm_project_curve | PASS | 0 |  |  |
| 699_xm_duplicate_edge | PASS | 0 |  | #321 |
| 69_crease_smooth | PASS | 0 |  |  |
| 700_xm_duplicate_edge_quarter | PASS | 0 |  | #321 |
| 701_xm_merge_edge | PASS | 0 |  |  |
| 702_xm_merge_edge_first | PASS | 0 |  |  |
| 703_xm_bridge_blend_taper | PASS | 0 |  | #337 |
| 704_xm_bridge_linear_div | PASS | 0 |  | #337 |
| 705_xm_bridge_smooth_path | PASS | 0 |  | #337 |
| 706_xm_fill_hole_both_caps | PASS | 0 |  | #337, #463 |
| 707_xm_fill_hole_one_edge | PASS | 0 |  | #337, #463 |
| 708_xm_fill_hole_plane_object | PASS | 0 |  | #337, #463 |
| 709_xm_fill_hole_inner_edges | PASS | 0 |  | #337, #463 |
| 70_poly_cube_options | PASS | 0 |  |  |
| 710_xs_constraint_angle_edges | PASS | 0 |  | #435 |
| 711_xs_constraint_orient | PASS | 0 |  | #435 |
| 712_xs_constraint_border_edges | PASS | 0 |  |  |
| 713_xs_constraint_border_verts | PASS | 0 |  |  |
| 714_xs_constraint_area | PASS | 0 |  |  |
| 715_xs_constraint_order | PASS | 0 |  |  |
| 716_xs_constraint_sides | PASS | 0 |  |  |
| 717_xs_hard_edges | PASS | 0 |  |  |
| 718_xs_mesh_border_mel | PASS | 0 |  | #463 |
| 719_xs_constraint_length | PASS | 0 |  |  |
| 71_poly_sphere_options | PASS | 0 |  |  |
| 720_xs_uvset_create | PASS | 0 |  |  |
| 721_xs_uvset_rename | PASS | 0 |  |  |
| 722_xs_uvset_copy | PASS | 0 |  |  |
| 723_xs_uvset_delete | PASS | 0 |  |  |
| 724_xs_uvset_current | PASS | 0 |  |  |
| 72_poly_cylinder_options | PASS | 0 |  | #12, #259 |
| 730_xo_freeze_normals | PASS | 0 |  |  |
| 731_xo_freeze_normals_n2 | PASS | 0 |  |  |
| 732_xo_lock_normals | PASS | 0 |  | #342 |
| 733_xo_unlock_normals | PASS | 0 |  | #342 |
| 734_xo_set_normal_xyz | PASS | 0 |  | #342 |
| 735_xo_transfer_positions_component | PASS | 0 |  |  |
| 736_xo_transfer_positions_world | PASS | 0 |  |  |
| 737_xo_transfer_uvs | PASS | 0 |  |  |
| 738_xo_poly_transfer_vertices | PASS | 0 |  |  |
| 739_xo_poly_transfer_uvs | PASS | 0 |  |  |
| 73_poly_prism | PASS | 0 |  |  |
| 740_xo_smooth_exponential_c05 | PASS | 0 |  |  |
| 741_xo_smooth_linear | PASS | 0 |  |  |
| 742_xo_smooth_linear_dv2 | PASS | 0 |  |  |
| 743_xo_smooth_exp_keep_border_off | PASS | 0 |  |  |
| 744_xo_smooth_exp_keep_border_on | PASS | 0 |  |  |
| 745_xo_reduce_30 | LIMIT | 3 |  |  |
| 746_xo_reduce_30_triangulate_off | LIMIT | 4 |  |  |
| 74_poly_pyramid | PASS | 0 |  |  |
| 750_ut_linear_mm | PASS | 0 |  | #229 |
| 751_ut_linear_m | PASS | 0 |  | #229 |
| 752_ut_linear_in | PASS | 0 |  | #229 |
| 753_ut_linear_ft | PASS | 0 |  | #229 |
| 754_ut_linear_mm_create | PASS | 0 |  | #229 |
| 755_ut_linear_in_setattr | PASS | 0 |  | #229 |
| 756_ut_angle_rad_query | PASS | 0 |  | #229 |
| 757_ut_angle_rad_set | PASS | 0 |  | #229 |
| 758_ut_time_ntsc_keys | PASS | 0 |  | #308 |
| 759_ut_time_pal_keys | PASS | 0 |  | #308 |
| 75_poly_pipe | PASS | 0 |  |  |
| 760_ut_time_game_keys | PASS | 0 |  | #308 |
| 761_ut_time_ntsc_no_update | PASS | 0 |  | #308 |
| 762_ut_time_48fps | PASS | 0 |  | #308 |
| 763_ut_time_ntsc_values | PASS | 0 |  | #308 |
| 764_ut_playback_by | PASS | 0 |  |  |
| 765_ut_playback_speed | PASS | 0 |  | #308 |
| 766_ca_abc_roundtrip_anim | PASS | 0 |  | #123 |
| 767_ca_abc_uvwrite | PASS | 0 |  | #123 |
| 768_ca_abc_no_uvwrite | PASS | 0 |  | #123 |
| 769_ca_abc_worldspace | PASS | 0 |  | #123 |
| 76_poly_helix | PASS | 0 |  |  |
| 770_ca_abc_no_worldspace | PASS | 0 |  | #123 |
| 771_ca_abc_strip_namespaces | PASS | 0 |  | #123 |
| 772_ca_abc_keep_namespaces | PASS | 0 |  | #123 |
| 773_ca_abc_partial_range | PASS | 0 |  | #123 |
| 774_ca_abc_hierarchy_anim | PASS | 0 |  | #123 |
| 776_au_sound_file | PASS | 0 |  |  |
| 777_au_sound_offset | PASS | 0 |  |  |
| 778_au_sound_name_edit | PASS | 0 |  |  |
| 779_au_sound_setattr | PASS | 0 |  |  |
| 77_poly_platonic | PASS | 0 |  |  |
| 780_au_sound_ntsc | PASS | 0 |  |  |
| 781_au_sound_two_delete | PASS | 0 |  |  |
| 782_rl_lightlink_default | PASS | 0 |  | #101, #123 |
| 783_rl_lightlink_break | PASS | 0 |  | #101, #123 |
| 784_rl_lightlink_make | PASS | 0 |  | #101, #123 |
| 785_rl_lightlink_two_lights | PASS | 0 |  | #101, #123 |
| 786_rl_shadowlink_break | PASS | 0 |  | #101, #123 |
| 787_rl_renderlayer_create | PASS | 0 |  | #101, #123 |
| 788_rl_renderlayer_members | PASS | 0 |  | #101, #123 |
| 789_rl_renderlayer_current | PASS | 0 |  | #101, #123 |
| 78_freeze_translate_only | PASS | 0 |  |  |
| 790_rl_rendersetup_override | PASS | 0 |  | #101, #123 |
| 791_sl_initialize | PASS | 0 | adapter | #106, #164 |
| 792_sl_add_layer | PASS | 0 | adapter | #106, #164 |
| 793_sl_layer_opacity_enabled | PASS | 0 | adapter | #106, #164 |
| 795_ek_cut_option_curve | PASS | 0 |  | #467 |
| 796_ek_cut_option_keys_paste | PASS | 0 |  | #467 |
| 797_ek_paste_replace | PASS | 0 |  | #467 |
| 798_ek_paste_replace_completely | PASS | 0 |  | #467 |
| 799_ek_paste_merge_offsets | PASS | 0 |  | #467 |
| 79_freeze_rotate_only | PASS | 0 |  |  |
| 800_ek_paste_insert_copies | PASS | 0 |  | #467 |
| 801_ek_delete_keys_range | PASS | 0 |  | #467 |
| 802_ek_delete_keys_object | PASS | 0 |  | #467 |
| 803_ek_breakdown_follows_key | PASS | 0 |  | #496 |
| 804_ek_breakdown_convert | PASS | 0 |  | #496 |
| 805_ek_hold_current_keys | PASS | 0 |  | #467 |
| 806_ek_mute_channel | PASS | 0 |  | #111 |
| 807_ek_unmute | PASS | 0 |  | #111 |
| 808_ek_mute_two_channels | PASS | 0 |  | #111 |
| 809_ek_bake_driven_channel | PASS | 0 |  | #128, #469 |
| 80_xform_pivot | PASS | 0 |  |  |
| 810_ek_bake_channel_sample2 | PASS | 0 |  | #128, #469 |
| 811_ek_step_key_next_prev | PASS | 0 |  | #467 |
| 812_ek_step_key_wrap | PASS | 0 |  | #467 |
| 813_rc_character_options | PASS | 0 |  | #103, #104 |
| 814_rc_character_all_keyable | PASS | 0 |  | #103, #104 |
| 815_rc_character_channels | PASS | 0 |  | #103, #104 |
| 816_rc_character_add_remove | PASS | 0 |  | #103, #104 |
| 817_rc_character_select_members | PASS | 0 |  | #103, #104 |
| 818_rc_character_key | PASS | 0 |  | #103, #104 |
| 819_rc_rivet_vertex | PASS | 0 | adapter | #112, #280 |
| 81_move_relative_os_ws | PASS | 0 |  |  |
| 820_rc_rivet_face | PASS | 0 | adapter | #112, #280 |
| 821_rc_rivet_follows | PASS | 0 | adapter | #112, #280 |
| 822_rc_proximity_pin | PASS | 0 | adapter | #112, #280 |
| 823_rc_closest_point | PASS | 0 | adapter | #112, #280 |
| 824_rc_remove_target_cmd | PASS | 0 |  | #112, #280 |
| 825_rc_remove_target_menu | PASS | 0 | adapter | #112, #280 |
| 826_rc_remove_last_target | PASS | 0 | adapter | #112, #280 |
| 82_rotate_relative_pivot | PASS | 0 |  |  |
| 830_me_bool_diff_ba | PASS | 0 |  |  |
| 831_me_unsmooth | LIMIT | 2 |  |  |
| 832_me_transfer_shading_sets | PASS | 0 |  |  |
| 833_me_smooth_proxy | LIMIT | 1 |  |  |
| 834_em_detach_vertex | PASS | 0 |  |  |
| 835_em_detach_edge | LIMIT | 1 |  |  |
| 836_em_merge_to_center | PASS | 0 |  |  |
| 837_em_average_vertices | PASS | 0 |  |  |
| 838_em_average_vertices_some | PASS | 0 |  |  |
| 839_em_chamfer_vertex | PASS | 0 |  |  |
| 83_scale_pivot | PASS | 0 |  |  |
| 840_em_spin_edge_backward | PASS | 0 |  |  |
| 841_em_duplicate_face | PASS | 0 |  |  |
| 842_em_extract | PASS | 0 |  |  |
| 843_mt_create_polygon | PASS | 0 |  |  |
| 844_mt_create_polygon_pentagon | PASS | 0 |  |  |
| 845_mt_target_weld | PASS | 0 |  |  |
| 846_mt_make_hole | LIMIT | 3 |  |  |
| 847_md_average_normals | PASS | 0 |  |  |
| 848_md_conform_normals | PASS | 0 |  |  |
| 849_md_set_to_face | PASS | 0 |  |  |
| 84_align_objects | PASS | 0 |  |  |
| 850_md_lock_normals | PASS | 0 |  |  |
| 851_md_unlock_normals | PASS | 0 |  |  |
| 852_md_soften_harden_30 | PASS | 0 |  |  |
| 853_md_apply_color | PASS | 0 |  |  |
| 854_md_color_set_create | PASS | 0 |  |  |
| 855_md_color_set_delete | PASS | 0 |  |  |
| 856_md_color_set_rename | PASS | 0 |  |  |
| 857_md_display_colors | PASS | 0 |  |  |
| 858_uv_auto_seams | PASS | 0 |  |  |
| 859_uv_delete_uvs | PASS | 0 |  |  |
| 85_match_transform | PASS | 0 |  | #338 |
| 860_uv_delete_uvs_all | PASS | 0 |  |  |
| 861_uv_merge_uvs | PASS | 0 |  |  |
| 862_uv_sew_uv_edges | PASS | 0 |  |  |
| 863_uv_cut_uv_edges | PASS | 0 |  |  |
| 864_uv_split_uvs | PASS | 0 |  |  |
| 865_uv_contour_stretch | PASS | 0 |  |  |
| 866_uv_camera_based | PASS | 0 |  |  |
| 867_mo_match_translation | PASS | 0 |  |  |
| 868_mo_match_rotation | PASS | 0 |  |  |
| 869_mo_match_scaling | PASS | 0 |  |  |
| 86_match_translate_pivot | PASS | 0 |  |  |
| 870_mo_match_pivots | PASS | 0 |  |  |
| 871_mo_zero_pivot | PASS | 0 |  |  |
| 872_mo_reorder_rotation | PASS | 0 |  |  |
| 873_mo_add_attribute | PASS | 0 |  |  |
| 874_mo_edit_attribute | PASS | 0 |  |  |
| 875_mo_delete_attribute | PASS | 0 |  |  |
| 876_mo_poly_edges_to_curve | PASS | 0 |  |  |
| 877_mo_nurbs_to_bezier | PASS | 0 |  |  |
| 878_mo_geometry_to_bbox | PASS | 0 |  |  |
| 879_ed_delete_history | LIMIT | 1 |  |  |
| 87_parent_relative | PASS | 0 |  |  |
| 880_ed_delete_all_history | PASS | 0 |  |  |
| 881_ed_delete_nondeformer_history | PASS | 0 |  |  |
| 882_ed_delete_channels | PASS | 0 |  |  |
| 883_ed_delete_static_channels | PASS | 0 |  |  |
| 884_ed_delete_constraints | PASS | 0 |  |  |
| 885_ed_delete_motion_paths | PASS | 0 |  |  |
| 886_ed_delete_all_channels | PASS | 0 |  |  |
| 887_ed_delete_all_static_channels | PASS | 0 |  |  |
| 888_ed_delete_all_constraints | PASS | 0 |  |  |
| 889_ed_delete_all_motion_paths | PASS | 0 |  |  |
| 88_parent_scaled | PASS | 0 |  |  |
| 890_ed_delete_all_joints | PASS | 0 | adapter |  |
| 891_ed_delete_all_ik_handles | PASS | 0 | adapter |  |
| 892_ed_delete_all_clusters | PASS | 0 | adapter |  |
| 893_ed_delete_all_lattices | PASS | 0 | adapter |  |
| 894_ed_delete_all_nonlinears | PASS | 0 | adapter |  |
| 895_ed_delete_all_wires | PASS | 0 | adapter |  |
| 896_ed_delete_all_cameras | PASS | 0 | adapter |  |
| 897_ed_delete_all_lights | PASS | 0 | adapter |  |
| 898_ed_duplicate_with_transform | PASS | 0 |  |  |
| 899_ed_unparent | PASS | 0 |  |  |
| 89_ungroup | PASS | 0 |  |  |
| 900_ed_undo_redo | PASS | 0 |  |  |
| 901_cr_poly_disc | PASS | 0 |  |  |
| 902_cr_poly_disc_quads | PASS | 0 |  |  |
| 903_cr_poly_gear | PASS | 0 |  |  |
| 904_cr_soccer_ball | PASS | 0 |  |  |
| 905_cr_super_ellipse | PASS | 0 |  |  |
| 906_cr_spherical_harmonics | PASS | 0 |  |  |
| 907_cr_ultra_shape | PASS | 0 |  |  |
| 908_cr_area_light | PASS | 0 | adapter |  |
| 909_cr_empty_group | PASS | 0 |  |  |
| 90_ungroup_nested | PASS | 0 |  |  |
| 910_cr_set | PASS | 0 |  |  |
| 911_cr_quick_select_set | PASS | 0 |  |  |
| 912_cr_ep_curve | PASS | 0 |  |  |
| 913_cr_cv_curve | PASS | 0 |  |  |
| 914_cr_bezier_curve | PASS | 0 |  |  |
| 915_cr_distance_tool | PASS | 0 |  |  |
| 916_cr_annotation | PASS | 0 |  |  |
| 917_se_all_by_type_joints | PASS | 0 | adapter |  |
| 918_se_all_by_type_transforms | PASS | 0 |  |  |
| 919_se_all_by_type_geometry | PASS | 0 | adapter |  |
| 91_instance | PASS | 0 |  |  |
| 920_se_all_by_type_nurbs_curves | PASS | 0 | adapter |  |
| 921_se_all_by_type_nurbs_surfaces | PASS | 0 | adapter |  |
| 922_se_all_by_type_polygon_geometry | PASS | 0 | adapter |  |
| 923_se_all_by_type_cameras | PASS | 0 |  |  |
| 924_se_all_by_type_lights | PASS | 0 | adapter |  |
| 925_se_all_by_type_ik_handles | PASS | 0 | adapter |  |
| 926_se_all_by_type_clusters | PASS | 0 | adapter |  |
| 927_se_all_by_type_lattices | PASS | 0 | adapter |  |
| 928_se_all_by_type_wires | PASS | 0 |  |  |
| 929_se_all | PASS | 0 | adapter |  |
| 92_duplicate_rr | LIMIT | 5 |  |  |
| 930_se_deselect_all | PASS | 0 |  |  |
| 931_se_hierarchy | PASS | 0 |  |  |
| 932_se_similar | PASS | 0 |  |  |
| 933_se_grow_along_loop | PASS | 0 | adapter |  |
| 934_se_shrink_along_loop | PASS | 0 | adapter |  |
| 935_se_contiguous_edges | PASS | 0 | adapter |  |
| 936_se_convert_vertices | PASS | 0 | adapter |  |
| 937_se_convert_edges | PASS | 0 | adapter |  |
| 938_se_convert_faces | PASS | 0 | adapter |  |
| 939_se_convert_uvs | PASS | 0 | adapter |  |
| 93_mirror_scale_freeze | PASS | 0 |  |  |
| 940_se_convert_vertex_perimeter | PASS | 0 | adapter |  |
| 941_se_convert_edge_perimeter | PASS | 0 | adapter |  |
| 942_se_convert_face_perimeter | PASS | 0 | adapter |  |
| 943_se_convert_contained_edges | PASS | 0 | adapter |  |
| 944_se_convert_contained_faces | PASS | 0 | adapter |  |
| 945_se_convert_shell | PASS | 0 | adapter |  |
| 946_se_convert_uv_shell | PASS | 0 | adapter |  |
| 947_se_convert_uv_shell_border | PASS | 0 | adapter |  |
| 948_se_convert_uv_perimeter | PASS | 0 | adapter |  |
| 949_se_convert_uv_edge_loop | PASS | 0 | adapter |  |
| 94_uv_cylindrical | PASS | 0 |  | #442 |
| 950_se_convert_edge_loop | PASS | 0 | adapter |  |
| 951_se_convert_edge_ring | PASS | 0 | adapter |  |
| 952_se_curve_all_cvs | PASS | 0 | adapter |  |
| 953_se_curve_first_cv | PASS | 0 | adapter |  |
| 954_se_curve_last_cv | PASS | 0 | adapter |  |
| 955_se_cv_selection_boundary | PASS | 0 | adapter |  |
| 956_se_surface_border | PASS | 0 | adapter |  |
| 957_de_nonlinear_flare | PASS | 0 |  |  |
| 958_de_nonlinear_sine | PASS | 0 |  |  |
| 959_de_nonlinear_squash | PASS | 0 |  |  |
| 95_uv_spherical | PASS | 0 |  | #442 |
| 960_de_nonlinear_wave | PASS | 0 |  |  |
| 961_de_point_on_curve | PASS | 0 |  |  |
| 962_sk_insert_joint | PASS | 0 |  |  |
| 963_sk_remove_joint | PASS | 0 | adapter |  |
| 964_sk_connect_joint | PASS | 0 |  |  |
| 965_sk_connect_joint_parent | PASS | 0 |  |  |
| 966_sk_disconnect_joint | PASS | 0 |  |  |
| 967_sk_reroot | PASS | 0 |  |  |
| 968_sk_label_sides | PASS | 0 |  |  |
| 969_sk_label_types | PASS | 0 |  |  |
| 96_uv_cut | PASS | 0 |  |  |
| 970_sk_ik_spline | PASS | 0 |  |  |
| 971_sk_set_preferred_angle | PASS | 0 |  |  |
| 972_sk_assume_preferred_angle | PASS | 0 |  |  |
| 973_sk_disable_ik_handle | PASS | 0 |  |  |
| 974_sk_enable_ik_handle | PASS | 0 |  |  |
| 975_sn_unbind | PASS | 0 | adapter |  |
| 976_sn_go_to_bind_pose | PASS | 0 |  |  |
| 977_sn_smooth_weights | PASS | 0 | adapter |  |
| 978_sn_add_influence | PASS | 0 |  |  |
| 979_sn_remove_influence | PASS | 0 |  |  |
| 97_uv_sew | PASS | 0 |  | #483, #484 |
| 980_sn_remove_unused_influences | PASS | 0 | adapter |  |
| 981_sn_reset_default_weights | PASS | 0 |  |  |
| 982_sn_normalize_mode_0 | PASS | 0 |  |  |
| 983_sn_normalize_mode_2 | PASS | 0 |  |  |
| 984_sn_normalize_mode_1 | PASS | 0 |  |  |
| 985_sn_normalize_weights | PASS | 0 |  |  |
| 986_cn_point_on_poly | PASS | 0 |  |  |
| 987_cn_attach_motion_path | PASS | 0 |  |  |
| 988_ky_set_key_translate | PASS | 0 |  |  |
| 989_ky_set_key_rotate | PASS | 0 |  |  |
| 98_uv_cut_sew_planar | PASS | 0 |  | #483, #484, #485 |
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
| 99_uv_layout_legacy | PASS | 0 |  | #486 |

## Details

### 01_poly_cube: PASS

Default polyCube: node names, counts, vertex positions, UVs, selection.


### 02_poly_sphere: PASS

Default polySphere: node names, counts, vertex positions, UVs, selection.


### 03_poly_cylinder: PASS

Default polyCylinder: node names, counts, vertex positions, UVs, selection.


### 04_poly_plane: PASS

Default polyPlane: node names, counts, vertex positions, UVs, selection.


### 05_poly_cone: PASS

Default polyCone: node names, counts, vertex positions, UVs, selection.


### 06_poly_torus: PASS

Default polyTorus: node names, counts, vertex positions, UVs, selection.


### 07_transforms: PASS

move / rotate / scale a cube, change rotateOrder, query xform in world and object space.


### 08_parenting: PASS

group, parent (keeps world position), parent -w; xform world vs object space.


### 09_duplicate: PASS

duplicate, then move / rotate the copy relative (what Duplicate Special's offset does), twice.


### 1000_pb_play_range_end: PASS

Playback > Play Range End (GoToMaxFrame) from frame 7.


- note: mel:GoToMaxFrame is not in the kit's cmds shim: run through the harness stand-in the kit's Playback > Play Range End menu operator (runtime command GoToMaxFrame)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1001_pb_loop_once: PASS

Playback > Playback Looping > Once (playbackOptions -loop once).


### 1002_pb_loop_oscillate: PASS

Playback > Playback Looping > Oscillate (playbackOptions -loop oscillate).


### 1003_pb_loop_continuous: PASS

Playback > Playback Looping > Continuous (playbackOptions -loop continuous).


### 1004_pb_speed_free: PASS

Playback > Playback Speed > Play Every Frame, Free (playbackOptions -playbackSpeed 0 -maxPlaybackSpeed 0).


### 1005_pb_speed_max_realtime: PASS

Playback > Playback Speed > Play Every Frame, Max Real-time (playbackOptions -playbackSpeed 0 -maxPlaybackSpeed 1).


### 1006_pb_speed_realtime: PASS

Playback > Playback Speed > Real-time (playbackOptions -playbackSpeed 1 -maxPlaybackSpeed 1).


### 1007_pb_range_min_max: PASS

Playback > Set Range to > Min/Max (PlaybackRangeMinMax): playback range = animation range.


- note: mel:PlaybackRangeMinMax is not in the kit's cmds shim: run through the harness stand-in the kit's Playback > Set Range to > Min > Max menu operator (runtime command PlaybackRangeMinMax)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1008_cv_bend: PASS

Curves > Bend (BendCurves, default options) on a 5-CV curve: CV positions.


- note: mel:BendCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Bend menu operator (runtime command BendCurves)

### 1009_cv_curl: PASS

Curves > Curl (CurlCurves, default options) on a 5-CV curve: CV positions.


- note: mel:CurlCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Curl menu operator (runtime command CurlCurves)

### 100_uv_layout_u3d: LIMIT

UV > Layout (u3dLayout, menu defaults) on a cube after an automatic projection.

Issues: #486, #150

- pCubeShape1: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.3393, 0.0078), (0.6616, 0.0078), (0.6616, 0.3301), (0.3393, 0.3301)), ours ((0.3438, 0.3438), (0.6563, 0.3438), (0.6563, 0.6562), (0.3438, 0.6562))
-   face 1 UVs: Maya ((0.0078, 0.6699), (0.3301, 0.6699), (0.3301, 0.9922), (0.0078, 0.9922)), ours ((0.0156, 0.0156), (0.3281, 0.0156), (0.3281, 0.3281), (0.0156, 0.3281))
-   face 2 UVs: Maya ((0.0078, 0.0078), (0.3301, 0.0078), (0.3301, 0.3301), (0.0078, 0.3301)), ours ((0.0156, 0.3438), (0.3281, 0.3438), (0.3281, 0.6563), (0.0156, 0.6563))
-   face 3 UVs: Maya ((0.3393, 0.6699), (0.6616, 0.6699), (0.6616, 0.9922), (0.3393, 0.9922)), ours ((0.3438, 0.6719), (0.6562, 0.6719), (0.6562, 0.9844), (0.3438, 0.9844))
-   face 4 UVs: Maya ((0.0078, 0.3388), (0.3301, 0.3388), (0.3301, 0.6612), (0.0078, 0.6612)), ours ((0.3438, 0.0156), (0.6563, 0.0156), (0.6563, 0.3281), (0.3438, 0.3281))
-   face 5 UVs: Maya ((0.3393, 0.3388), (0.6616, 0.3388), (0.6616, 0.6612), (0.3393, 0.6612)), ours ((0.0156, 0.6719), (0.3281, 0.6719), (0.3281, 0.9844), (0.0156, 0.9844))

- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']
- note: known limit: Maya Unfold3D algorithm

### 1010_cv_scale_curvature: PASS

Curves > Scale Curvature (ScaleCurvature, default options) on a 5-CV curve: CV positions.


- note: mel:ScaleCurvature is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Scale Curvature menu operator (runtime command ScaleCurvature)

### 1011_cv_straighten: PASS

Curves > Straighten (StraightenCurves, default options) on a 5-CV curve: CV positions.


- note: mel:StraightenCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Straighten menu operator (runtime command StraightenCurves)

### 1012_cv_lock_length: PASS

Curves > Lock Length (LockCurveLength) then a CV moved: arc length kept.


### 1013_cv_unlock_length: PASS

Curves > Unlock Length (UnlockCurveLength) after Lock Length, then a CV moved.


### 1014_cv_duplicate_surface_curves: PASS

Curves > Duplicate Surface Curves (duplicateCurve) of a NURBS plane's isoparm u=0.5.


### 1015_cv_cv_hardness: PASS

Curves > CV Hardness (hardenPointCurve, full multiplicity) on CV 2 of a 5-CV curve.


### 1016_cv_fit_bspline: PASS

Curves > Fit B-spline (fitBspline, tolerance 0.01) on a linear curve.


### 1017_cv_intersect: PASS

Curves > Intersect (curveIntersect) of two crossing curves: parameters.


### 1018_cv_bezier_preset_corner: PASS

Curves > Bezier Curves > Anchor Presets > Corner (bezierAnchorPreset -preset 2) on a Bezier anchor.


### 1019_cv_bezier_preset_bezier: PASS

Curves > Bezier Curves > Anchor Presets > Bezier (bezierAnchorPreset -preset 0) on a corner anchor.


### 101_uv_normalize: PASS

UV > Normalize (polyNormalizeUV, each face separately off, keep aspect) on a planar-mapped 2x1 plane.


- note: ls -sl: Maya ['pPlane1', 'pPlane1.f[*]'], ours ['pPlane1']

### 1020_cv_bezier_smooth_tangents: PASS

Curves > Bezier Curves > Tangent Options > Smooth Anchor Tangents (bezierAnchorState -smooth).


### 1021_cv_bezier_even_tangents: PASS

Curves > Bezier Curves > Tangent Options > Even Anchor Tangents (bezierAnchorState -even).


### 1022_sf_duplicate_nurbs_patch: PASS

Surfaces > Duplicate NURBS Patch (duplicateSurface) of one patch of a 2x2 NURBS plane.


### 1023_sf_attach: PASS

Surfaces > Attach (attachSurface, default blend) of two adjacent NURBS planes.


### 1024_sf_detach: PASS

Surfaces > Detach (detachSurface, keep both) at u=0.5 of a NURBS plane.


### 1025_sf_open_close: PASS

Surfaces > Open/Close (closeSurface, direction U, blend) on an open NURBS cylinder.


### 1026_sf_bevel_plus: PASS

Surfaces > Bevel Plus (bevelPlus, default options) on a circle.


- note: bevelPolygonShape1: same counts and bounding box, other vertex positions (points not compared)

### 1027_dp_hide_unselected: PASS

Display > Hide > Hide Unselected Objects with the cube and the curve selected.


- note: mel:HideUnselectedObjects is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Unselected Objects menu operator (runtime command HideUnselectedObjects)

### 1028_dp_hide_all: PASS

Display > Hide > All (HideAll) in a mixed scene.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)

### 1029_dp_toggle_show_hide: PASS

Display > Toggle Show/Hide (ToggleVisibilityAndKeepSelection) on a hidden and a shown cube.


- note: mel:ToggleVisibilityAndKeepSelection is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Toggle Show > Hide menu operator (runtime command ToggleVisibilityAndKeepSelection)

### 102_uv_unfold: LIMIT

UV > Unfold (u3dUnfold, menu defaults) on a 2x2 plane whose center UV was pulled off (polyEditUV).

Issues: #485, #504

- pPlaneShape1: UVs differ on 4 of 4 faces
-   face 0 UVs: Maya ((0.0522, -0.0172), (0.5514, 0.012), (0.5222, 0.5111), (0.0231, 0.482)), ours ((0.0222, 0.0111), (0.5222, 0.0111), (0.5222, 0.5111), (0.0222, 0.5111))
-   face 1 UVs: Maya ((0.5514, 0.012), (1.0505, 0.0411), (1.0214, 0.5402), (0.5222, 0.5111)), ours ((0.5222, 0.0111), (1.0222, 0.0111), (1.0222, 0.5111), (0.5222, 0.5111))
-   face 2 UVs: Maya ((0.0231, 0.482), (0.5222, 0.5111), (0.4931, 1.0103), (-0.0061, 0.9811)), ours ((0.0222, 0.5111), (0.5222, 0.5111), (0.5222, 1.0111), (0.0222, 1.0111))
-   face 3 UVs: Maya ((0.5222, 0.5111), (1.0214, 0.5402), (0.9922, 1.0394), (0.4931, 1.0103)), ours ((0.5222, 0.5111), (1.0222, 0.5111), (1.0222, 1.0111), (0.5222, 1.0111))

- note: known limit: Maya Unfold3D algorithm

### 1030_dp_untemplate: PASS

Display > Object Display > Untemplate (toggle -state off -template) via UntemplateObject.


- note: mel:TemplateObject is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Object Display > Template menu operator (runtime command TemplateObject)
- note: mel:UntemplateObject is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Object Display > Untemplate menu operator (runtime command UntemplateObject)

### 1031_dp_bounding_box: PASS

Display > Object Display > Bounding Box / No Bounding Box (toggle -boundingBox -state).


### 1032_dp_local_rotation_axes: PASS

Display > Transform Display > Local Rotation Axes (toggle -localAxis) on a cube and a joint.


### 1033_dp_wireframe_color: PASS

Display > Wireframe Color (color -rgbColor 1 0 0) on a cube: drawing override colour.


### 1034_dp_wireframe_color_index: PASS

Display > Wireframe Color (color -userDefined 3) on a cube: user colour index.


### 1035_dp_poly_face_normals: PASS

Display > Polygons > Face Normals (polyOptions displayNormal=True, facet=True): shape attribute displayNormal.


### 1036_dp_poly_vertex_normals: PASS

Display > Polygons > Vertex Normals (polyOptions displayNormal=True, point=True): shape attribute normalType.


### 1037_dp_poly_soft_hard_edges: PASS

Display > Polygons > Soft/Hard Edges (polyOptions softEdge=True): shape attribute displayEdges.


### 1038_dp_poly_standard_edges: PASS

Display > Polygons > Standard Edges (polyOptions allEdges=True): shape attribute displayEdges.


### 1039_dp_poly_hard_edges_color: PASS

Display > Polygons > Hard Edges (color) (polyOptions hardEdge=True): shape attribute displayEdges.


### 103_uv_optimize: LIMIT

UV > Optimize (u3dOptimize, menu defaults) on a 2x2 plane whose center UV was pulled off.

Issues: #498, #510, #521

- pPlaneShape1: UVs differ on 4 of 4 faces
-   face 0 UVs: Maya ((0.0743, -0.0313), (0.5542, 0.0015), (0.5925, 0.4916), (0.0786, 0.4574)), ours ((0, 0), (0.4518, -0.0301), (0.5419, 0.5006), (0.0069, 0.4457))
-   face 1 UVs: Maya ((0.5542, 0.0015), (1.0443, -0.0353), (1.0802, 0.5008), (0.5925, 0.4916)), ours ((0.4518, -0.0301), (0.9796, -0.0517), (0.9998, 0.4345), (0.5419, 0.5006))
-   face 2 UVs: Maya ((0.0786, 0.4574), (0.5925, 0.4916), (0.5, 1), (0.0157, 0.9148)), ours ((0.0069, 0.4457), (0.5419, 0.5006), (0.4606, 0.9603), (-0.0201, 0.9569))
-   face 3 UVs: Maya ((0.5925, 0.4916), (1.0802, 0.5008), (1.0322, 1.0112), (0.5, 1)), ours ((0.5419, 0.5006), (0.9998, 0.4345), (1.0086, 1.0046), (0.4606, 0.9603))

- note: known limit: Maya Unfold3D algorithm

### 1040_dp_poly_texture_border_edges: PASS

Display > Polygons > Texture Border Edges (polyOptions displayMapBorder=True): shape attribute displayMapBorders.


### 1041_dp_poly_face_centers: PASS

Display > Polygons > Face Centers (polyOptions displayCenter=True): shape attribute displayCenter.


### 1042_dp_joint_size: PASS

Display > Animation > Joint Size (jointDisplayScale 2).


### 1043_br_taper_ct1_t025: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 0.25 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1044_br_taper_ct1_t05: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 0.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1045_br_taper_ct1_t10: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 1.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1046_br_taper_ct1_t15: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 1.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1047_br_taper_ct1_t20: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 2.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1048_br_taper_ct2_t025: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 0.25 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 1049_br_taper_ct2_t05: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 0.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 104_tangent_linear: PASS

setKeyframe rotateY with linear in/out tangents at 1, 10, 20: in-between values.

Issues: #471


- note: pCube1.rotateY tangents: Maya linear/linear, ours vector/vector

### 1050_br_taper_ct2_t10: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 1.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 1051_br_taper_ct2_t15: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 1.5 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 1052_br_taper_ct2_t20: PASS

Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 2 -divisions 4 -taper 2.0 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 105_tangent_flat_step: PASS

setKeyframe translateY: flat tangents at 1/10/20, then a stepped out tangent on frame 10.

Issues: #210


- note: pCube1.translateY tangents: Maya flat/flat, ours free/free

### 106_tangent_spline_clamped: PASS

translateX keyed with spline tangents, translateZ with clamped, same keys 1/8/16/24 (an overshoot case).

Issues: #210, #151


- note: pCube1.translateX tangents: Maya spline/spline, ours auto/auto
- note: pCube1.translateZ tangents: Maya clamped/clamped, ours auto_clamped/auto_clamped

### 107_tangent_default_auto: PASS

Default tangents (Maya 2027 default: auto) on translateY keys 1/8/16/24 with an overshoot case.

Issues: #151


- note: pCube1.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 108_copy_paste_keys: PASS

copyKey translateY of one cube, pasteKey onto another (default merge), then cutKey a key.

Issues: #467


- note: pCube1.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube2.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 109_paste_time_offset: PASS

copyKey a rotateY curve and pasteKey it at time 30 with -option insert on another cube.

Issues: #467


- note: pCube1.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube2.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 10_freeze_reset_pivot: PASS

makeIdentity -apply (Freeze Transformations), makeIdentity without -apply (Reset), xform -cp (Center Pivot).


### 110_keyframe_relative: PASS

keyframe -e -r -tc 5 (shift keys in time) and -vc 2 (shift values) on translateX.


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 111_parent_constraint_mo: PASS

parentConstraint -mo of a cube to a moved, rotated locator, then the locator moves and rotates again.

Issues: #280, #329


### 1126_dp_show_lights: PASS

Display > Show > Lights (ShowLights) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowLights is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Lights menu operator (runtime command ShowLights)

### 1127_dp_show_cameras: PASS

Display > Show > Cameras (ShowCameras) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowCameras is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Cameras menu operator (runtime command ShowCameras)

### 1129_ed_delete_all_nondeformer_history: PASS

Edit > Delete All by Type > Non-Deformer History (BakeAllNonDefHistory): a bevelled cube with a cluster, and a smoothed sphere.


- note: mel:BakeAllNonDefHistory is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Non-Deformer History menu operator (runtime command BakeAllNonDefHistory)

### 112_parent_constraint_nomo: PASS

parentConstraint without offset of a cube to a moved, rotated locator: the cube snaps to it.

Issues: #280


### 1130_ed_delete_all_sg_materials: PASS

Edit > Delete All by Type > Shading Groups and Materials: two assigned materials and one unassigned.


- note: mel:DeleteAllShadingGroupsAndMaterials is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Shading Groups and Materials menu operator (runtime command DeleteAllShadingGroupsAndMaterials)

### 1131_cr_free_image_plane: PASS

Create > Free Image Plane (imagePlane, default options).


### 1132_ed_delete_all_image_planes: PASS

Edit > Delete All by Type > Image Planes (DeleteAllImagePlanes) with two free image planes and a cube.


### 1133_mo_bake_pivot: PASS

Modify > Bake Pivot (BakeCustomPivot) on a rotated cube whose pivot was moved.


- note: mel:BakeCustomPivot is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Bake Pivot menu operator (runtime command BakeCustomPivot)

### 1134_mo_replace_objects: PASS

Modify > Replace Objects (ReplaceObjects, defaults): a cube replaced by a sphere (sphere picked first, target last).


- note: mel:ReplaceObjects is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Replace Objects menu operator (runtime command ReplaceObjects)

### 1136_mo_make_live: PASS

Modify > Make Live on a NURBS plane, then Make Live with nothing selected (clears it).


### 1137_me_bool_slice: LIMIT

Mesh > Booleans > Slice (polyCBoolOp -op 4) cube with a cylinder.

- polySurfaceShape1: same faces, different face ids (26 of 44 faces; Maya->ours 1->2, 2->1, 9->10, 10->9, 11->12, 12->11, 15->16, 16->15, 17->18, 18->17, 23->24, 24->23, 25->26, 26->25, 27->28, 28->27)
- polySurfaceShape1: same edges, different edge ids (78 of 120 edges)

- note: known limit: boolean face-order ties decided by Maya's float32 vertex noise (face order rule otherwise matched)

### 1138_me_bool_hole_punch: LIMIT

Mesh > Booleans > Hole Punch (polyCBoolOp -op 5) cube with a cylinder.

- polySurfaceShape1 vertices: Maya 88, ours 90
- polySurfaceShape1 edges: Maya 135, ours 138
- polySurfaceShape1 faces: Maya 49, ours 51

- note: known limit: Maya keeps a face touching itself at a vertex; Blender splits it in two

### 1139_me_bool_cut_out: LIMIT

Mesh > Booleans > Cut Out (polyCBoolOp -op 6) cube with a cylinder.

- polySurfaceShape1 vertices: Maya 48, ours 50
- polySurfaceShape1 edges: Maya 55, ours 59
- polySurfaceShape1 faces: Maya 7, ours 9

- note: known limit: Maya keeps a face touching itself at a vertex; Blender splits it in two

### 113_point_constraint: PASS

pointConstraint -mo and without, two targets (weights 1 and 1: the average).

Issues: #280


### 1140_me_bool_split_edges: PASS

Mesh > Booleans > Split Edges (polyCBoolOp -op 7) cube with a cylinder.


### 1141_me_conform: PASS

Mesh > Conform (ConformPolygon, defaults): a subdivided plane above a sphere conformed onto it.


### 1142_me_clipboard_uvs: LIMIT

Mesh > Clipboard Actions > Copy Attributes / Paste Attributes (polyClipboard -uv): the top face of a planar-mapped cube copied, pasted onto a second cube.

- boxBShape UV count: Maya 24, ours 20

- note: known limit: Maya gives coincident UVs separate ids; Blender's per-corner UVs can't (only the UV count differs)

### 1143_em_symmetrize: PASS

Edit Mesh > Symmetrize (Symmetrize, object X symmetry): a cube with its +X vertices moved.


### 1144_em_flip: PASS

Edit Mesh > Flip (FlipMesh, object X symmetry) on an asymmetric cube.


### 1145_em_transform_face: PASS

Edit Mesh > Transform (polyMoveFacet) on the top face: local translate Z 0.5 and scale 0.5.


- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 1146_em_transform_vertex: PASS

Edit Mesh > Transform (polyMoveVertex) on two vertices: translate (0.5, 1, 0).


- note: ls -sl: Maya ['box', 'box.vtx[2:3]'], ours ['box']

### 1147_cv_align: PASS

Curves > Align (alignCurve, defaults: positional continuity, both modified) two open curves.


### 1148_cv_cut: PASS

Curves > Cut (CutCurve, defaults: find intersections in 3D, cut all) two crossing curves.


### 114_orient_constraint: PASS

orientConstraint -mo of a rotated cube to a rotated locator, then the locator rotates further.

Issues: #280, #168


### 1150_cn_set_rest_position: PASS

Constrain > Set Rest Position (SetRestPosition) on a parent-constrained cube moved away from its target.


### 1151_ct_tag_controller: PASS

Control > Tag As Controller (controller) on a curve control.


### 1152_ct_parent_controller: PASS

Control > Parent Controller (controller -p): child control tagged under its parent.


### 1153_ct_subcharacter: PASS

Key > Create Subcharacter Set: character(-name sub) added to a parent character set.


### 1154_ky_hold_current_keys: PASS

Key > Hold Current Keys (HoldCurrentKeys): keys inserted at frame 5 on every keyed channel of the selection.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1155_ky_set_ikfk_key: PASS

Key > IK/FK Keys > Set IK/FK Key (SetIKFKKeyframe) on an IK handle at frame 1.


- note: mel:SetIKFKKeyframe is not in the kit's cmds shim: run through the harness stand-in the kit's Key > IK > FK Keys > Set IK > FK Key menu operator (runtime command SetIKFKKeyframe)
- note: ikh.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.ikBlend tangents: Maya auto/clamped, ours auto_clamped/auto_clamped
- note: ikh.offset tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.roll tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.twist tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.visibility tangents: Maya spline/step, ours auto_clamped/auto_clamped
- note: ikh.poleVectorX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.poleVectorY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ikh.poleVectorZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1156_sk_label_from_names: PASS

Skeleton > Joint Labelling > Label Based on Joint Names (LabelBasedOnJointNames) on root / L_arm / R_arm.


### 1157_sk_rename_from_labels: PASS

Skeleton > Joint Labelling > Rename Joints From Labels: left 'Other' joint labelled 'hand'.


### 1158_sk_show_all_labels: PASS

Skeleton > Joint Labelling > Show All Labels (drawLabel on every joint).


### 1159_sk_hide_all_labels: PASS

Skeleton > Joint Labelling > Hide All Labels after Show All Labels.


### 115_skin_bind: PASS

Bind Skin (skinCluster -tsb, defaults) of a 4-span cylinder to a 2-joint chain, rotate joint2 45 Z: weights and deformed points.

Issues: #94, #97


### 1160_sk_toggle_selected_labels: PASS

Skeleton > Joint Labelling > Toggle Selected Labels on L_arm.


### 1161_vi_animation_snapshot: PASS

Visualize > Create Animation Snapshot (snapshot, menu defaults 1-10 by 1) of a cube keyed along X.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1164_ls_assign_new_material: PASS

Lighting/Shading > Assign New Material > Phong on a selected sphere (shadingNode, shading group, sets -forceElement).


### 1165_ls_assign_existing_material: PASS

Lighting/Shading > Assign Existing Material > lambert1 on a cube that had a blinn.


### 1166_rs_resolution: PASS

Render Settings: image size 1280 x 720 (defaultResolution width / height / aspect).


### 1167_rs_frame_range: PASS

Render Settings: animation on, frames 5-50 by 2 (defaultRenderGlobals).


### 1168_rs_defaults: PASS

Render Settings defaults in a new scene: size, frame range, image format.


### 1169_rs_file_prefix: PASS

Render Settings: file name prefix 'shot010/beauty'.


### 116_skin_percent_set: PASS

skinPercent -tv sets a vertex to 100% joint2 on a bound 1x1 plane; query and deformed points.

Issues: #20, #134


### 1170_rs_renderable_camera: PASS

Render Settings: renderable camera switched from persp to a new camera.


### 1171_ge_tangent_autoease: PASS

Graph Editor > Tangents > Auto > Auto Ease on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya autoease/autoease, ours auto_clamped/auto_clamped

### 1172_ge_tangent_automix: PASS

Graph Editor > Tangents > Auto > Auto Mix on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya automix/automix, ours auto_clamped/auto_clamped

### 1173_ge_tangent_autocustom: PASS

Graph Editor > Tangents > Auto > Auto Custom on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya autocustom/autocustom, ours auto_clamped/auto_clamped

### 1174_ge_tangent_auto: PASS

Graph Editor > Tangents > Auto > Auto Span on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1175_ge_tangent_stepnext: PASS

Graph Editor > Tangents > Stepped Next on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya linear/stepnext, ours vector/auto_clamped

### 1176_ge_tangent_fixed: PASS

Graph Editor > Tangents > Fixed on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya fixed/fixed, ours free/free

### 1177_ge_tangent_plateau: PASS

Graph Editor > Tangents > Plateau on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya plateau/plateau, ours auto_clamped/auto_clamped

### 1178_ge_tangent_step: PASS

Graph Editor > Tangents > Stepped on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya linear/step, ours vector/auto_clamped

### 1179_ge_tangent_flat: PASS

Graph Editor > Tangents > Flat on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya flat/flat, ours free/free

### 117_blendshape: PASS

blendShape: a target cube with a moved vertex, weight 0.5: weights and the blended points.

Issues: #137


### 1180_ge_tangent_linear: PASS

Graph Editor > Tangents > Linear on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya linear/linear, ours vector/vector

### 1181_ge_tangent_clamped: PASS

Graph Editor > Tangents > Clamped on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya clamped/clamped, ours auto_clamped/auto_clamped

### 1182_ge_tangent_spline: PASS

Graph Editor > Tangents > Spline on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya spline/spline, ours auto/auto

### 1183_ge_in_tangent_linear: PASS

Graph Editor > Tangents > In Tangent > Linear on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1184_ge_in_tangent_flat: PASS

Graph Editor > Tangents > In Tangent > Flat on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1185_ge_in_tangent_plateau: PASS

Graph Editor > Tangents > In Tangent > Plateau on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1186_ge_in_tangent_spline: PASS

Graph Editor > Tangents > In Tangent > Spline on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1187_ge_out_tangent_linear: PASS

Graph Editor > Tangents > Out Tangent > Linear on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1188_ge_out_tangent_flat: PASS

Graph Editor > Tangents > Out Tangent > Flat on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1189_ge_out_tangent_step: PASS

Graph Editor > Tangents > Out Tangent > Stepped on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 118_blendshape_key: PASS

blendShape weight keyed 0 at frame 1 and 1 at frame 10; time 5: weight and blended points.

Issues: #137


### 1190_ge_out_tangent_clamped: PASS

Graph Editor > Tangents > Out Tangent > Clamped on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1191_ge_default_in_linear: PASS

Graph Editor > Tangents > Default In Tangent > Linear, then keys set.


- note: box.translateY tangents: Maya linear/auto, ours vector/auto_clamped

### 1192_ge_default_out_flat: PASS

Graph Editor > Tangents > Default Out Tangent > Flat, then keys set.


- note: box.translateY tangents: Maya auto/flat, ours free/free

### 1193_ge_default_out_step: PASS

Graph Editor > Tangents > Default Out Tangent > Stepped, then keys set.


- note: box.translateY tangents: Maya auto/step, ours auto_clamped/auto_clamped

### 1194_ge_default_in_clamped: PASS

Graph Editor > Tangents > Default In Tangent > Clamped, then keys set.


- note: box.translateY tangents: Maya clamped/auto, ours auto_clamped/auto_clamped

### 1195_ge_break_tangents: PASS

Graph Editor > Tangents > Break Tangents on frame 8, then its in angle set to 40.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1196_ge_unify_tangents: PASS

Graph Editor > Tangents > Unify Tangents after breaking and moving the in tangent of frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1197_ge_weighted_tangents: LIMIT

Graph Editor > Curves > Weighted Tangents, then frame 8's weights set to 8.

- query out_samples: Maya (6.3169, 9.3821, 10.3615, 10.6749, 10.5701, 5.25), ours (5.3891, 9.3151, 10.3615, 10.6749, 10.5701, 5.25)
- box.translateY in-between values differ on 6 frames (worst frame 3: Maya 6.3169, ours 5.3891)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: known limit: Blender scales a Bezier handle that reaches past the neighbouring key down (BKE_fcurve_correct_bezpart); Maya keeps it

### 1198_ge_nonweighted_tangents: PASS

Graph Editor > Curves > Non-weighted Tangents after weighted ones.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1199_ge_free_tangent_length: PASS

Graph Editor > Tangents > Free Tangent Length on a weighted curve, frame 8 in weight 3.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 119_node_attrs_planar_proj: PASS

UV > Planar (md y) on a cube: polyPlanarProj1 keyable / Channel Box attributes in order with their values (for the kit's Channel Box INPUTS rows).

Issues: #454


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 11_bevel_default: PASS

Edit Mesh > Bevel (polyBevel3 as the menu echoes it, default options) on the 4 top edges of a default cube.

Issues: #16


### 1200_ge_lock_tangent_length: PASS

Graph Editor > Tangents > Lock Tangent Length after Free (weighted curve).


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1201_ge_pre_infinity_cycle_offset: PASS

Graph Editor > Curves > Pre Infinity > Cycle with Offset (cycleRelative).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1202_ge_post_infinity_constant: PASS

Graph Editor > Curves > Post Infinity > Constant after Post Infinity > Linear.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1203_ge_post_infinity_cycle: PASS

Graph Editor > Curves > Post Infinity > Cycle only (pre stays constant).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1204_ge_pre_infinity_linear: PASS

Graph Editor > Curves > Pre Infinity > Linear only.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1205_ge_filter_simplify: PASS

Graph Editor > Curves > Simplify Curve (filterCurve -filter simplify) on 20 noisy keys.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1206_ge_filter_resample: PASS

Graph Editor > Curves > Resample Curve (filterCurve -filter resample) on 20 noisy keys.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1207_ge_filter_keyreducer: PASS

Graph Editor > Curves > Key Reducer Filter (filterCurve -filter keyReducer) on 20 noisy keys.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1208_ge_filter_butterworth: LIMIT

Graph Editor > Curves > Smooth Filter (Butterworth) (filterCurve -filter butterworth) on 20 noisy keys.

- query out_vals: Maya (0, 0.4307, 0.9929, 1.5169, 1.9348, 2.2603, 2.8545, 3.6836, 4.2727, 4.4602, 4.8201, 5.529, 6.0895, 6.355, 6.8988, 7.6486, 8.0351, 8.263, 8.9293, 9.5), ours (0, 0.419, 0.9799, 1.5246, 1.9369, 2.258, 2.8542, 3.6842, 4.2726, 4.46, 4.8204, 5.5289, 6.0887, 6.3559, 6.9017, 7.6438, 8.0268, 8.2866, 8.9219, 9.5)
- box.translateX key values: Maya (0, 0.4307, 0.9929, 1.5169, 1.9348, 2.2603, 2.8545, 3.6836, 4.2727, 4.4602, 4.8201, 5.529, 6.0895, 6.355, 6.8988, 7.6486, 8.0351, 8.263, 8.9293, 9.5), ours (0, 0.419, 0.9799, 1.5246, 1.9369, 2.258, 2.8542, 3.6842, 4.2726, 4.46, 4.8204, 5.5289, 6.0887, 6.3559, 6.9017, 7.6438, 8.0268, 8.2866, 8.9219, 9.5)
- box.translateX in-between values differ on 10 frames (worst frame 18: Maya 8.263, ours 8.2866)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: known limit: Maya's Butterworth end handling / internal resampling is not identified: the kit's forward-backward 4th-order filter matches the dense-key cases (p17), but at samplingRate = fps none of odd / even reflection, linear or hold pads, 0.1-grid resampling, cutoff scans or a least-squares pad deconvolution reproduce Maya (probes a33-a43, a53-a55, a57, a60, a61: the deconvolved pads are unbounded noise, not a padding rule); differences up to 0.024 near the ends

### 1209_ge_filter_gaussian: PASS

Graph Editor > Curves > Smooth Filter (Gaussian) (filterCurve -filter gaussian) on 20 noisy keys.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 120_node_attrs_auto_proj: PASS

UV > Automatic on a cube: polyAutoProj1 keyable / Channel Box attributes in order with their values (for the kit's Channel Box INPUTS rows).

Issues: #454


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 1210_ge_filter_peakremover: PASS

Graph Editor > Curves > Peak Removal Filter (filterCurve -filter peakRemover) on 20 noisy keys.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1211_ge_mute_channel: PASS

Graph Editor > Curves > Mute Channel (mute) on a keyed translateX, sampled at frame 10.


### 1212_ge_unmute_channel: PASS

Graph Editor > Curves > Unmute Channel (mute -disable) after muting: animation plays again.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1213_ge_lock_channel: PASS

Graph Editor > Curves > Lock Channel (setAttr -lock) on a keyed rotateY.


- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1214_ge_unlock_channel: PASS

Graph Editor > Curves > Unlock Channel after Lock Channel.


- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1215_ge_bake_channel: PASS

Graph Editor > Curves > Bake Channel (bakeResults, sample 1) on a 3-key translateY, 1-12.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1216_ge_rot_interp_quaternionslerp: PASS

Graph Editor > Curves > Change Rotation Interp > Quaternion Slerp (rotationInterpolation -c quaternionSlerp) on keyed rotations.


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1217_ge_rot_interp_none: PASS

Graph Editor > Curves > Change Rotation Interp > Independent Euler (rotationInterpolation -c none) on keyed rotations.


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1218_ge_cut_range: PASS

Graph Editor > Edit > Cut on the keys at 5-10 (cutKey -time 5:10, default option).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1219_ge_delete_range: PASS

Graph Editor > Edit > Delete on the keys at 10-15 (cutKey -clear).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 121_node_attrs_bevel: PASS

Edit Mesh > Bevel (menu defaults) on a cube edge: polyBevel1 keyable / Channel Box attributes in order with their values (for the kit's Channel Box INPUTS rows).

Issues: #454


### 1220_ge_copy_paste_merge: PASS

Graph Editor > Edit > Copy keys 1-10, Paste at frame 30 (pasteKey -option merge).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1221_ge_paste_insert: PASS

Graph Editor > Edit > Paste with -option insert at frame 5 (keys after shift right).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1222_ge_scale_keys: PASS

Graph Editor > Edit > Scale (scaleKey) time x2 about frame 1, value x0.5.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1223_ds_scale_keys_range: PASS

Dope Sheet > Edit > Scale on keys 5-15 only, time x0.5 about frame 10.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1224_ds_snap_keys: PASS

Dope Sheet > Edit > Snap (snapKey) keys moved to fractional times.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1225_ge_convert_breakdown: PASS

Graph Editor > Keys > Convert to Breakdown on frame 10 (keyframe -breakdown true): its value follows its neighbours when they move.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1226_ge_convert_key: PASS

Graph Editor > Keys > Convert to Key on a breakdown at frame 10.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1227_ds_insert_keys: PASS

Dope Sheet > Edit > Transformation Tools > Insert Keys at frame 7 (setKeyframe -insert).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1228_ds_move_keys: PASS

Dope Sheet > Edit > Transformation Tools > Move Keys: keys 10-20 moved +3 frames (keyframe -relative -timeChange).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1229_uve_planar_sphere: PASS

UV Editor > Create > Planar (polyPlanarProjection, defaults) on a sphere.


- note: ls -sl: Maya ['ball', 'ball.f[0:95]'], ours ['ball']

### 1230_uve_cylindrical_cylinder: PASS

UV Editor > Create > Cylindrical (polyCylindricalProjection) on a cylinder.


- note: ls -sl: Maya ['tube', 'tube.f[0:13]'], ours ['tube']

### 1231_uve_spherical_sphere: PASS

UV Editor > Create > Spherical (polySphericalProjection) on a sphere.


- note: ls -sl: Maya ['ball', 'ball.f[0:95]'], ours ['ball']

### 1232_uve_automatic_torus: PASS

UV Editor > Create > Automatic (polyAutoProjection, defaults) on a torus.


- note: ls -sl: Maya ['ring', 'ring.f[0:95]'], ours ['ring']

### 1233_uve_contour_stretch_plane: PASS

UV Editor > Create > Contour Stretch (polyContourProjection) on a 4x4 plane.


- note: ls -sl: Maya ['sheet', 'sheet.f[0:15]'], ours ['sheet']

### 1234_uve_flip_u: PASS

UV Editor > Modify > Flip (polyFlipUV, horizontal) on all cube UVs.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 1235_uve_flip_v_local: PASS

UV Editor > Modify > Flip vertical, local (polyFlipUV -flipType 1 -local) on one face.


- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 1236_uve_rotate_90: PASS

UV Editor > Modify > Rotate 90 (polyEditUV -angle 90 about the UV centre) on one face.


### 1237_uve_normalize: PASS

UV Editor > Modify > Normalize (polyNormalizeUV, defaults) after a planar projection.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 1238_uve_unitize: PASS

UV Editor > Modify > Unitize (polyForceUV -unitize) on a sphere's faces.


### 1239_uve_layout_sphere: PASS

UV Editor > Modify > Layout (u3dLayout, defaults) after automatic projection of a sphere.


- note: ls -sl: Maya ['ball', 'ball.f[0:95]'], ours ['ball']

### 1240_uve_unfold_cylinder: LIMIT

UV Editor > Modify > Unfold (u3dUnfold, defaults) on a cylinder with planar UVs.

- tubeShape: UVs differ on 12 of 12 faces
-   face 0 UVs: Maya ((0.191, 1), (0, 1), (0, 0), (0.191, 0)), ours ((0.809, 0), (1, 2.98e-08), (1, 1), (0.809, 1))
-   face 1 UVs: Maya ((0, 1), (1.192e-07, 1), (1.192e-07, 0), (0, 0)), ours ((1, 2.98e-08), (1, 2.98e-08), (1, 1), (1, 1))
-   face 2 UVs: Maya ((1.192e-07, 1), (0.191, 1), (0.191, 0), (1.192e-07, 0)), ours ((1, 2.98e-08), (0.809, 0), (0.809, 1), (1, 1))
-   face 3 UVs: Maya ((0.191, 1), (0.5, 1), (0.5, 0), (0.191, 0)), ours ((0.809, 0), (0.5, 0), (0.5, 1), (0.809, 1))
-   face 4 UVs: Maya ((0.5, 1), (0.809, 1), (0.809, 0), (0.5, 0)), ours ((0.5, 0), (0.191, 2.98e-08), (0.191, 1), (0.5, 1))
-   face 5 UVs: Maya ((0.809, 1), (1, 1), (1, 0), (0.809, 0)), ours ((0.191, 2.98e-08), (2.98e-08, 0), (2.98e-08, 1), (0.191, 1))
-   face 6 UVs: Maya ((1, 1), (1, 1), (1, 0), (1, 0)), ours ((2.98e-08, 0), (2.98e-08, 0), (2.98e-08, 1), (2.98e-08, 1))
-   face 7 UVs: Maya ((1, 1), (0.809, 1), (0.809, 0), (1, 0)), ours ((2.98e-08, 0), (0.191, 2.98e-08), (0.191, 1), (2.98e-08, 1))
-   ... 4 more

- note: ls -sl: Maya ['tube', 'tube.f[0:11]'], ours ['tube']
- note: known limit: Maya Unfold3D algorithm

### 1241_uve_optimize_plane: LIMIT

UV Editor > Modify > Optimize (u3dOptimize, defaults) on a distorted plane.

- sheetShape: UVs differ on 16 of 16 faces
-   face 0 UVs: Maya ((-0.009, 0.0211), (0.2323, 0.0283), (0.2562, 0.2757), (0.0058, 0.2605)), ours ((0, 0), (0.2158, -0.0058), (0.2632, 0.2591), (-0.0081, 0.2137))
-   face 1 UVs: Maya ((0.2323, 0.0283), (0.4723, -0.0021), (0.5019, 0.2505), (0.2562, 0.2757)), ours ((0.2158, -0.0058), (0.4738, -0.0187), (0.4777, 0.2283), (0.2632, 0.2591))
-   face 2 UVs: Maya ((0.4723, -0.0021), (0.7278, -0.0024), (0.7343, 0.2512), (0.5019, 0.2505)), ours ((0.4738, -0.0187), (0.724, -0.0213), (0.7235, 0.2297), (0.4777, 0.2283))
-   face 3 UVs: Maya ((0.7278, -0.0024), (0.9796, -0.0071), (0.9848, 0.2442), (0.7343, 0.2512)), ours ((0.724, -0.0213), (0.9755, -0.0219), (0.9749, 0.2297), (0.7235, 0.2297))
-   face 4 UVs: Maya ((0.0058, 0.2605), (0.2562, 0.2757), (0.2306, 0.5115), (-0.0215, 0.4986)), ours ((-0.0081, 0.2137), (0.2632, 0.2591), (0.2035, 0.4742), (-0.0353, 0.4733))
-   face 5 UVs: Maya ((0.2562, 0.2757), (0.5019, 0.2505), (0.4658, 0.5252), (0.2306, 0.5115)), ours ((0.2632, 0.2591), (0.4777, 0.2283), (0.4576, 0.4946), (0.2035, 0.4742))
-   face 6 UVs: Maya ((0.5019, 0.2505), (0.7343, 0.2512), (0.7347, 0.4935), (0.4658, 0.5252)), ours ((0.4777, 0.2283), (0.7235, 0.2297), (0.7173, 0.4823), (0.4576, 0.4946))
-   face 7 UVs: Maya ((0.7343, 0.2512), (0.9848, 0.2442), (0.9881, 0.4912), (0.7347, 0.4935)), ours ((0.7235, 0.2297), (0.9749, 0.2297), (0.9727, 0.4811), (0.7173, 0.4823))
-   ... 8 more

- note: known limit: Maya Unfold3D algorithm

### 1242_uve_straighten_border: PASS

UV Editor > Modify > Straighten Border (polyStraightenUVBorder, defaults) on a sphere cap.


- note: ls -sl: Maya ['ball', 'ball.map[0:75]'], ours ['ball']

### 1243_uve_pin_selection: PASS

UV Editor > Edit > Pin Selection (polyPinUV -value 1) on four UVs.


### 1244_uve_unpin_all: PASS

UV Editor > Edit > Unpin All (polyPinUV -unpinned) after pinning four UVs.


### 1245_uve_unpin_selection: PASS

UV Editor > Edit > Unpin Selection (polyPinUV -operation 1) on two of four pinned UVs.


- note: ls -sl: Maya ['box', 'box.map[0:1]'], ours ['box']

### 1246_uve_invert_pinning: PASS

UV Editor > Edit > Invert Pinning (polyPinUV -operation 2) on UVs 0-5 with 0-3 pinned.


- note: ls -sl: Maya ['box', 'box.map[0:5]'], ours ['box']

### 1247_uve_cut_sphere: PASS

UV Editor > Cut/Sew > Cut (polyMapCut) on a sphere's equator edges.


- note: ls -sl: Maya ['ball', 'ball.e[24:31]'], ours ['ball']

### 1248_uve_sew_cylinder: PASS

UV Editor > Cut/Sew > Sew (polyMapSew) the seam edge of a cylinder.


- note: ls -sl: Maya ['tube', 'tube.e[16]'], ours ['tube']

### 1249_uve_move_and_sew: PASS

UV Editor > Cut/Sew > Move and Sew (polyMapSewMove) after cutting a cube face out.


### 1250_uve_merge_uvs: PASS

UV Editor > Cut/Sew > Merge (polyMergeUV -distance 0.01) on a cut cylinder seam.


- note: ls -sl: Maya ['tube', 'tube.map[0:15]'], ours ['tube']

### 1251_uve_auto_seams_torus: LIMIT

UV Editor > Cut/Sew > Auto Seams (u3dAutoSeam -s 0 -p 1) on a torus.

- ringShape history: Maya polyMapCut1, polyTorus1, ours polyTorus1

- note: ls -sl: Maya ['ring', 'ring.e[30:35]', 'ring.e[126]', 'ring.e[138]'], ours ['ring']
- note: known limit: Maya Unfold3D auto-seam optimiser: on a torus already one UV disk it still cuts relief seams (probes/p49: 12x8 half ring 2 + 2 section edges, 20x20 half ring 5 + 5, 8x6 the other half ring + 1, sewn 12x8 a full ring + half ring + 2); its cost function is not public

### 1252_uve_create_uv_shell: PASS

UV Editor > Cut/Sew > Create UV Shell (CreateUVShellAlongBorder) from four faces of a sphere.


### 1253_uve_uvset_create: PASS

UV Editor > UV Sets > Create Empty UV Set on a sphere.


### 1254_uve_uvset_copy: PASS

UV Editor > UV Sets > Copy UVs to UV Set > Copy into New UV Set on a sphere.


### 1255_uve_uvset_rename: PASS

UV Editor > UV Sets > Rename Current UV Set... on a sphere.


### 1256_uve_uvset_delete: PASS

UV Editor > UV Sets > Delete Current UV Set on a sphere.


### 1257_hs_checker: PASS

Hypershade > Create > 2D Textures > Checker (shadingNode -asTexture checker): node name, type and default values.


### 1258_hs_file: PASS

Hypershade > Create > 2D Textures > File (shadingNode -asTexture file): node name, type and default values.


### 1259_hs_fractal: PASS

Hypershade > Create > 2D Textures > Fractal (shadingNode -asTexture fractal): node name, type and default values.


### 1260_hs_grid: PASS

Hypershade > Create > 2D Textures > Grid (shadingNode -asTexture grid): node name, type and default values.


### 1261_hs_mountain: PASS

Hypershade > Create > 2D Textures > Mountain (shadingNode -asTexture mountain): node name, type and default values.


### 1262_hs_noise: PASS

Hypershade > Create > 2D Textures > Noise (shadingNode -asTexture noise): node name, type and default values.


### 1263_hs_ramp: PASS

Hypershade > Create > 2D Textures > Ramp (shadingNode -asTexture ramp): node name, type and default values.


### 1264_hs_water: PASS

Hypershade > Create > 2D Textures > Water (shadingNode -asTexture water): node name, type and default values.


### 1265_hs_movie: PASS

Hypershade > Create > 2D Textures > Movie (shadingNode -asTexture movie): node name, type and default values.


### 1266_hs_psdfiletex: PASS

Hypershade > Create > 2D Textures > PSD File (shadingNode -asTexture psdFileTex): node name, type and default values.


### 1267_hs_brownian: PASS

Hypershade > Create > 3D Textures > Brownian (shadingNode -asTexture brownian): node name, type and default values.


### 1268_hs_cloud: PASS

Hypershade > Create > 3D Textures > Cloud (shadingNode -asTexture cloud): node name, type and default values.


### 1269_hs_granite: PASS

Hypershade > Create > 3D Textures > Granite (shadingNode -asTexture granite): node name, type and default values.


### 1270_hs_leather: PASS

Hypershade > Create > 3D Textures > Leather (shadingNode -asTexture leather): node name, type and default values.


### 1271_hs_marble: PASS

Hypershade > Create > 3D Textures > Marble (shadingNode -asTexture marble): node name, type and default values.


### 1272_hs_rock: PASS

Hypershade > Create > 3D Textures > Rock (shadingNode -asTexture rock): node name, type and default values.


### 1273_hs_solidfractal: PASS

Hypershade > Create > 3D Textures > Solid Fractal (shadingNode -asTexture solidFractal): node name, type and default values.


### 1274_hs_stucco: PASS

Hypershade > Create > 3D Textures > Stucco (shadingNode -asTexture stucco): node name, type and default values.


### 1275_hs_volumenoise: PASS

Hypershade > Create > 3D Textures > Volume Noise (shadingNode -asTexture volumeNoise): node name, type and default values.


### 1276_hs_wood: PASS

Hypershade > Create > 3D Textures > Wood (shadingNode -asTexture wood): node name, type and default values.


### 1277_hs_envsky: PASS

Hypershade > Create > Environment Textures > Env Sky (shadingNode -asTexture envSky): node name, type and default values.


### 1278_hs_envball: PASS

Hypershade > Create > Environment Textures > Env Ball (shadingNode -asTexture envBall): node name, type and default values.


### 1279_hs_layeredtexture: PASS

Hypershade > Create > Layered Texture (shadingNode -asTexture layeredTexture): node name, type and default values.


### 1280_hs_bump2d: PASS

Hypershade > Create > General Utilities > Bump 2d (shadingNode -asUtility bump2d): node name, type and default values.


### 1281_hs_bump3d: PASS

Hypershade > Create > General Utilities > Bump 3d (shadingNode -asUtility bump3d): node name, type and default values.


### 1282_hs_condition: PASS

Hypershade > Create > General Utilities > Condition (shadingNode -asUtility condition): node name, type and default values.


### 1283_hs_place2dtexture: PASS

Hypershade > Create > General Utilities > 2d Placement (shadingNode -asUtility place2dTexture): node name, type and default values.


### 1284_hs_reverse: PASS

Hypershade > Create > General Utilities > Reverse (shadingNode -asUtility reverse): node name, type and default values.


### 1285_hs_samplerinfo: PASS

Hypershade > Create > General Utilities > Sampler Info (shadingNode -asUtility samplerInfo): node name, type and default values.


### 1286_hs_setrange: PASS

Hypershade > Create > General Utilities > Set Range (shadingNode -asUtility setRange): node name, type and default values.


### 1287_hs_multiplydivide: PASS

Hypershade > Create > Math Utilities > Operation > Multiply Divide (shadingNode -asUtility multiplyDivide): node name, type and default values.


### 1288_hs_plusminusaverage: PASS

Hypershade > Create > Math Utilities > Operation > Plus Minus Average (shadingNode -asUtility plusMinusAverage): node name, type and default values.


### 1289_hs_blendcolors: PASS

Hypershade > Create > Color Utilities > Blend Colors (shadingNode -asUtility blendColors): node name, type and default values.


### 1290_hs_clamp: PASS

Hypershade > Create > Color Utilities > Clamp (shadingNode -asUtility clamp): node name, type and default values.


### 1291_hs_contrast: PASS

Hypershade > Create > Color Utilities > Contrast (shadingNode -asUtility contrast): node name, type and default values.


### 1292_hs_gammacorrect: PASS

Hypershade > Create > Color Utilities > Gamma Correct (shadingNode -asUtility gammaCorrect): node name, type and default values.


### 1293_hs_hsvtorgb: PASS

Hypershade > Create > Color Utilities > Hsv To Rgb (shadingNode -asUtility hsvToRgb): node name, type and default values.


### 1294_hs_rgbtohsv: PASS

Hypershade > Create > Color Utilities > Rgb To Hsv (shadingNode -asUtility rgbToHsv): node name, type and default values.


### 1295_hs_luminance: PASS

Hypershade > Create > Color Utilities > Luminance (shadingNode -asUtility luminance): node name, type and default values.


### 1296_hs_remapvalue: PASS

Hypershade > Create > Color Utilities > Remap Value (shadingNode -asUtility remapValue): node name, type and default values.


### 1297_hs_remapcolor: PASS

Hypershade > Create > Color Utilities > Remap Color (shadingNode -asUtility remapColor): node name, type and default values.


### 1298_hs_remaphsv: PASS

Hypershade > Create > Color Utilities > Remap Hsv (shadingNode -asUtility remapHsv): node name, type and default values.


### 1299_hs_blendtwoattr: PASS

Hypershade > Create > Scalar Utilities > Blend Two Attr (shadingNode -asUtility blendTwoAttr): node name, type and default values.


### 12_bevel_scaled: PASS

Bevel (default options) on the 4 top edges of a cube scaled (4, 1, 1): Maya's fraction ignores object scale.

Issues: #532


### 1300_hs_absolute: PASS

Hypershade > Create > Math Utilities > Operation > Absolute (shadingNode -asUtility absolute): node name, type and default values.


### 1301_hs_sum: PASS

Hypershade > Create > Math Utilities > Operation > Sum (shadingNode -asUtility sum): node name, type and default values.


### 1302_hs_multiply: PASS

Hypershade > Create > Math Utilities > Operation > Multiply (shadingNode -asUtility multiply): node name, type and default values.


### 1303_hs_divide: PASS

Hypershade > Create > Math Utilities > Operation > Divide (shadingNode -asUtility divide): node name, type and default values.


### 1304_hs_lerp: PASS

Hypershade > Create > Math Utilities > Operation > Lerp (shadingNode -asUtility lerp): node name, type and default values.


### 1305_hs_lightfog: PASS

Hypershade > Create > Volumetric Materials > Light Fog (shadingNode -asShader lightFog): node name, type and default values.


### 1306_hs_volumefog: PASS

Hypershade > Create > Volumetric Materials > Volume Fog (shadingNode -asShader volumeFog): node name, type and default values.


### 1307_hs_volumeshader: PASS

Hypershade > Create > Volumetric Materials > Volume Shader (shadingNode -asShader volumeShader): node name, type and default values.


### 1308_hs_shadingmap: PASS

Hypershade > Create > Materials > Shading Map (shadingNode -asShader shadingMap): node name, type and default values.


### 1309_hs_usebackground: PASS

Hypershade > Create > Materials > Use Background (shadingNode -asShader useBackground): node name, type and default values.


### 130_select_all: PASS

Select > All (select -all) with two meshes and a locator: ls -sl and the selected transforms.


### 1310_hs_hairtubeshader: PASS

Hypershade > Create > Materials > Hair Tube Shader (shadingNode -asShader hairTubeShader): node name, type and default values.


### 1311_hs_light_pointlight: PASS

Hypershade > Create > Lights > Point Light (shadingNode -asLight pointLight).


- note: ls -sl: Maya ['pointLightShape1'], ours ['pointLight1']

### 1312_hs_light_spotlight: PASS

Hypershade > Create > Lights > Spot Light (shadingNode -asLight spotLight).


- note: ls -sl: Maya ['spotLightShape1'], ours ['spotLight1']

### 1313_hs_light_directionallight: PASS

Hypershade > Create > Lights > Directional Light (shadingNode -asLight directionalLight).


- note: ls -sl: Maya ['directionalLightShape1'], ours ['directionalLight1']

### 1314_hs_light_arealight: PASS

Hypershade > Create > Lights > Area Light (shadingNode -asLight areaLight).


- note: ls -sl: Maya ['areaLightShape1'], ours ['areaLight1']

### 1315_hs_place3d: PASS

Hypershade > Create > General Utilities > 3d Placement (shadingNode -asUtility place3dTexture): a transform node.


### 1316_hs_duplicate_network: PASS

Hypershade > Edit > Duplicate > Shading Network (duplicate -upstreamNodes) of a blinn with a checker.


### 1317_hs_duplicate_without_network: PASS

Hypershade > Edit > Duplicate > Without Network (duplicate) of a blinn with a checker.


### 1318_hs_select_objects_with_materials: PASS

Hypershade > Edit > Select Objects with Materials (hyperShade -objects) for a blinn on two of three cubes.


### 1319_hs_delete_unused: PASS

Hypershade > Edit > Delete Unused Nodes (MLdeleteUnused): an assigned blinn stays, an unassigned phong with a checker goes.


- note: mel:MLdeleteUnused is not in the kit's cmds shim: run through the harness stand-in the kit's Hypershade > Edit > Delete Unused Nodes menu operator (runtime command MLdeleteUnused)

### 131_select_hierarchy: PASS

Select > Hierarchy (select -hi) on a nested group: every node below it, shapes included, in order.


### 132_select_invert: PASS

Select > Inverse (InvertSelection) with one of three cubes selected.


- note: mel:InvertSelection is not in the kit's cmds shim: run through the harness stand-in object.select_all INVERT (Select > Inverse)

### 133_grow_faces: PASS

Select > Grow (GrowPolygonSelectionRegion) twice from one inner face of a 4x4 plane.

Issues: #455, #322


- note: mel:GrowPolygonSelectionRegion is not in the kit's cmds shim: run through the harness stand-in allset.grow_selection (Select > Grow)

### 134_shrink_faces: PASS

Select > Shrink (ShrinkPolygonSelectionRegion) with every face of a 4x4 plane selected: the open border counts as outside.

Issues: #455


- note: mel:ShrinkPolygonSelectionRegion is not in the kit's cmds shim: run through the harness stand-in allset.shrink_selection (Select > Shrink)

### 135_grow_edges: PASS

Select > Grow on one inner edge of a 4x4 plane (Maya grows edges by their vertices).

Issues: #455


- note: mel:GrowPolygonSelectionRegion is not in the kit's cmds shim: run through the harness stand-in allset.grow_selection (Select > Grow)

### 136_grow_vertices: PASS

Select > Grow on one inner vertex of a 4x4 plane, then Shrink back.

Issues: #455


- note: mel:GrowPolygonSelectionRegion is not in the kit's cmds shim: run through the harness stand-in allset.grow_selection (Select > Grow)
- note: mel:ShrinkPolygonSelectionRegion is not in the kit's cmds shim: run through the harness stand-in allset.shrink_selection (Select > Shrink)

### 137_edge_loop_plane: PASS

Select Edge Loop (polySelect -edgeLoop) on an inner edge of a 4x4 plane: ids and selection.

Issues: #22, #84


### 138_edge_ring_cylinder: PASS

Select Edge Ring (polySelect -edgeRing) on a side edge of an 8x2 cylinder.

Issues: #22


### 139_edge_loop_cylinder: PASS

Select Edge Loop (polySelect -edgeLoop) around an 8x2 cylinder (a closed loop).

Issues: #22


### 13_bevel_corner: PASS

Bevel (default options) on the 3 edges meeting at one cube corner (vertex 3: e[1], e[5], e[7]).

Issues: #213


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

### 140_edge_border: PASS

Select Border Edge (polySelect -edgeBorder) from one border edge of a 3x3 plane.

Issues: #456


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

### 1416_ge_default_in_autoease: PASS

Graph Editor > Tangents > Default In Tangent > Auto Ease, then keys set.


- note: box.translateY tangents: Maya autoease/auto, ours auto_clamped/auto_clamped

### 1417_ge_default_in_automix: PASS

Graph Editor > Tangents > Default In Tangent > Auto Mix, then keys set.


- note: box.translateY tangents: Maya automix/auto, ours auto_clamped/auto_clamped

### 1418_ge_default_in_autocustom: PASS

Graph Editor > Tangents > Default In Tangent > Auto Custom, then keys set.


- note: box.translateY tangents: Maya autocustom/auto, ours auto_clamped/auto_clamped

### 1419_ge_default_in_spline: PASS

Graph Editor > Tangents > Default In Tangent > Spline, then keys set.


- note: box.translateY tangents: Maya spline/auto, ours auto/auto_clamped

### 141_edge_loop_border: PASS

polySelect -edgeLoop and -edgeLoopOrBorder on a border edge of a 3x3 plane (loop stops at corners?).

Issues: #456


### 1420_ge_default_in_flat: PASS

Graph Editor > Tangents > Default In Tangent > Flat, then keys set.


- note: box.translateY tangents: Maya flat/auto, ours free/free

### 1421_ge_default_in_plateau: PASS

Graph Editor > Tangents > Default In Tangent > Plateau, then keys set.


- note: box.translateY tangents: Maya plateau/auto, ours auto_clamped/auto_clamped

### 1422_ge_default_out_autoease: PASS

Graph Editor > Tangents > Default Out Tangent > Auto Ease, then keys set.


- note: box.translateY tangents: Maya auto/autoease, ours auto_clamped/auto_clamped

### 1423_ge_default_out_automix: PASS

Graph Editor > Tangents > Default Out Tangent > Auto Mix, then keys set.


- note: box.translateY tangents: Maya auto/automix, ours auto_clamped/auto_clamped

### 1424_ge_default_out_autocustom: PASS

Graph Editor > Tangents > Default Out Tangent > Auto Custom, then keys set.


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

### 142_convert_faces_to_vertices: PASS

Convert Selection > To Vertices (polyListComponentConversion -ff -tv) of two cube faces, then select them.

Issues: #507


### 1430_ge_key_sync: PASS

Graph Editor > Curves > Key Sync Filter (filterCurve -filter keySync): translateX / Y keyed at different frames.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1431_ge_rot_interp_quaternion_cubic: PASS

Graph Editor > Curves > Change Rotation Interp > Quaternion Cubic (rotationInterpolation -c quaternionSquad).


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1432_ge_buffer_snapshot_swap: PASS

Graph Editor > Curves > Buffer Curve > Snapshot, a key edited, then Swap Buffer Curve (bufferCurve).


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1433_ge_select_unsnapped: PASS

Graph Editor > Edit > Select Unsnapped (selectKey -unsnappedKeys) with keys at 1, 4.5, 8, 10.25.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1434_ge_default_weighted: PASS

Graph Editor > Curves > Default Tangent Weight > Weighted Tangents (keyTangent -g -wt 1), then keys set.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1435_ge_default_nonweighted: PASS

Graph Editor > Curves > Default Tangent Weight > Non-weighted Tangents (keyTangent -g -wt 0), then keys set.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1437_uve_unstack_shells: UNVERIFIED

UV Editor > Modify > Unstack Shells (UVUnstackShells) on two combined planes whose UV shells overlap.


- note: not compared (scenario header): history, meshes, outputs
- note: unverified: no valid Maya recording: the runtime command changes nothing from a script (GUI and headless), and triggering the UV Editor's real Modify menu action (Qt QAction, parity/ui/gui_drive_record.py, 2026-11-26) changes nothing either; needs an artist's click with the UV Editor focused

### 1439_uve_orient_to_edges: PASS

UV Editor > Modify > Orient Shells to Edges (texOrientEdge) on one edge of a rotated plane.


### 143_convert_vertices_to_edges: PASS

polyListComponentConversion vertices -> edges, default and -internal, on a 3x3 plane.

Issues: #507


### 1440_uve_gather_shells: PASS

UV Editor > Modify > Gather Shells (texGatherShells): one shell moved outside 0-1.


### 1441_uve_distribute_shells: PASS

UV Editor > Modify > Distribute Shells (DistributeShells, default options) on two combined planes whose UV shells overlap.


### 1442_uve_stack_similar: PASS

UV Editor > Modify > Stack Similar Shells (UVStackSimilarShells) on a cube's shells.


### 1444_uve_linear_align: PASS

UV Editor > Modify > Linear Align (texLinearAlignUVs) on a jittered row of plane UVs.


### 1445_uve_align: UNVERIFIED

UV Editor > Modify > Align (AlignUV, default options: U min) on a plane's top row.


- note: not compared (scenario header): history, meshes, outputs
- note: unverified: no valid Maya recording: the runtime command changes nothing from a script (GUI and headless), and triggering the UV Editor's real Modify menu action (Qt QAction, parity/ui/gui_drive_record.py, 2026-11-26) changes nothing either; needs an artist's click with the UV Editor focused

### 1446_uve_match_uvs: PASS

UV Editor > Modify > Match UVs (MatchUVs, default tolerance) on two near UVs of a cut plane.


### 1447_uve_map_border: PASS

UV Editor > Modify > Map Border (MapUVBorder, default options) on a cylinder's side shell.


### 1448_uve_straighten_shell: PASS

UV Editor > Modify > Straighten Shell (texStraightenShell) on a sheared plane.


### 1449_uve_straighten_uvs: PASS

UV Editor > Modify > Straighten UVs (UVStraighten, default options) on a jittered plane.


### 144_convert_vertices_to_faces: PASS

polyListComponentConversion vertices -> faces, default (touching) and -internal (contained), on a 3x3 plane.

Issues: #507


### 1450_uve_layout_along: PASS

UV Editor > Modify > Layout Along (LayoutUVAlong, default options) on a cube's shells.


### 1451_uve_distribute_uvs: PASS

UV Editor > Modify > Distribute UVs (DistributeUVs, default options) on a plane row.


### 1452_uve_cycle: PASS

UV Editor > Modify > Cycle (polyRotateUVsByVertex) on one cube face.


### 1453_uve_split: PASS

UV Editor > Cut/Sew > Split (SplitUV) on the shared UV of a plane's middle.


### 1454_uve_stitch_together: PASS

UV Editor > Cut/Sew > Stitch Together (StitchTogether) on a cut plane edge.


### 1455_uve_grid_shell: PASS

UV Editor > Cut/Sew > Create Shell (Grid) (GridUV, default options) on a cube's faces.


### 1456_uve_normal_based: PASS

UV Editor > Create > Normal-based (UVNormalBasedProjection) on two adjacent cube faces.


### 1457_uve_delete_uvs: PASS

UV Editor > Edit > Delete (DeleteUVs = polyMapDel) on two cube faces.


### 1458_uve_copy_paste: PASS

UV Editor > Edit > Copy / Paste (CopyUVs / PasteUVs = polyClipboard -uv) from one face to another.


### 145_convert_border: PASS

polyListComponentConversion faces -> edges / vertices with -border (a 2x2 face block of a 4x4 plane).

Issues: #507, #456


### 1461_uve_select_unmapped: PASS

UV Editor > Select > Unmapped Faces (SelectUnmappedFaces) after deleting two faces' UVs.


### 1462_uve_select_texture_borders: PASS

UV Editor > Select > Texture Borders (SelectUVBorderComponents) on a cube with one face selected.


### 1463_uve_contained_faces: PASS

UV Editor > Select > Filter Selection > Contained Faces (ConvertSelectionToContainedFaces) from a vertex set.


- note: mel:ConvertSelectionToContainedFaces is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Contained Faces menu operator (runtime command ConvertSelectionToContainedFaces)

### 1464_uve_uvset_copy_map1: PASS

UV Editor > UV Sets > Copy UVs to UV Set > map1 (polyCopyUV into map1) from a planar second set.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 1465_uve_uvset_current_map1: PASS

UV Editor > UV Sets > map1 (polyUVSet -currentUVSet map1) after making uvSet1 current.


### 1466_sh_create_blend_shape: PASS

Shape Editor > Create > Blend Shape Deformer (CreateBlendShape): target then base selected, weight 1.


### 1467_sh_add_selection_target: PASS

Shape Editor > Create > Add Selection as Target (AddSelectionAsTargetShape) to an empty blendShape.


### 1468_sh_add_target: PASS

Shape Editor > Create > Add Target (AddTargetShape): a new empty target on the selected base.


### 1469_sh_add_inbetween: PASS

Shape Editor > Create > Add Selection as In-Between Target (blendShape -ib) at weight 0.5.


### 146_convert_to_uvs: PASS

Convert Selection > To UVs (polyListComponentConversion -tuv) of a cube face and of a plane edge.

Issues: #507


### 1470_sh_flip_target: PASS

Shape Editor > Shapes > Flip Target (blendShape -flipTarget, X, object space), weight 1.


### 1471_sh_mirror_target: PASS

Shape Editor > Shapes > Mirror Target (blendShape -mirrorTarget, +X to -X, object space), weight 1.


### 1472_sh_rebuild_target: PASS

Shape Editor > Shapes > Rebuild Target (sculptTarget -regenerate) after deleting the target mesh.


### 1473_sh_key: PASS

Shape Editor > Shapes > Key: the target weight keyed at frames 1 (0) and 10 (1).


### 1474_ky_blend_shape_target_keys: PASS

Key > Set Blend Shape Target Weight Keys (KeyBlendShapeTargetsWeight) with the base selected at frame 5.


### 1475_hs_math_comparison: PASS

Hypershade > Create > Math Utilities > Comparison: equal, greaterThan, lessThan, max, min (shadingNode -asUtility), node names and types.


### 1476_hs_math_operation: PASS

Hypershade > Create > Math Utilities > Operation: average, inverseLerp, log, modulo, power, subtract (shadingNode -asUtility), node names and types.


### 1477_hs_math_rounding: PASS

Hypershade > Create > Math Utilities > Rounding: ceil, clampRange, floor, round, smoothStep, truncate (shadingNode -asUtility), node names and types.


### 1478_hs_math_transformation: PASS

Hypershade > Create > Math Utilities > Transformation: crossProduct, distanceBetween, dotProduct, length, normalize, rotateVector, vectorProduct (shadingNode -asUtility), node names and types.


### 1479_hs_math_trig: PASS

Hypershade > Create > Math Utilities > Trigonometry: acos, asin, atan, atan2, cos, pi, sin, tan (shadingNode -asUtility), node names and types.


### 147_ls_type: PASS

Select All by Type style queries (ls -type mesh / nurbsCurve / joint / locator / transform, -geometry).


### 1480_hs_mathdl_comparison: PASS

Hypershade > Create > Math Linear Utilities > Comparison: equalDL, greaterThanDL, lessThanDL, maxDL, minDL (shadingNode -asUtility), node names and types.


### 1481_hs_mathdl_operation: PASS

Hypershade > Create > Math Linear Utilities > Operation: absoluteDL, addDL, averageDL, divideDL, inverseLerpDL, lerpDL, logDL, moduloDL, multDL, multiplyDL, powerDL, subtractDL, sumDL (shadingNode -asUtility), node names and types.


### 1482_hs_mathdl_rounding: PASS

Hypershade > Create > Math Linear Utilities > Rounding: ceilDL, clampRangeDL, floorDL, roundDL, smoothStepDL, truncateDL (shadingNode -asUtility), node names and types.


### 1483_hs_mathdl_transformation: PASS

Hypershade > Create > Math Linear Utilities > Transformation: crossProductDL, dotProductDL, lengthDL, normalizeDL, rotateVectorDL (shadingNode -asUtility), node names and types.


### 1484_hs_mathdl_trig: PASS

Hypershade > Create > Math Linear Utilities > Trigonometry: acosDL, asinDL, atan2DL, atanDL, cosDL, sinDL, tanDL (shadingNode -asUtility), node names and types.


### 1485_hs_scalar_utilities: PASS

Hypershade > Create > Scalar Utilities: floatComposite, floatConstant, floatCorrect, floatMath, unitConversion (shadingNode -asUtility), node names and types.


### 1486_hs_color_utilities: PASS

Hypershade > Create > Color Utilities: channels, colorComposite, colorConstant, colorCorrect, colorMath (shadingNode -asUtility), node names and types.


### 1487_hs_env_textures: PASS

Hypershade > Create > Environment Textures: envCube, envSphere (shadingNode -asTexture), node names and types.


### 1488_hs_simplex_noise: PASS

Hypershade > Create > 2D Textures: simplexNoise (shadingNode -asTexture), node names and types.


### 1489_hs_uv_chooser: PASS

Hypershade > Create > General Utilities: uvChooser (shadingNode -asUtility), node names and types.


### 148_select_add_toggle: PASS

select -add / -tgl / -d / -af on four cubes: ls -sl order after each step.


### 1490_hs_env_fog: PASS

Hypershade > Create > Volumetric Materials: envFog (shadingNode -asShader), node names and types.


### 1491_hs_particle_sampler: PASS

Hypershade > Create > Particle Utilities: particleSamplerInfo (shadingNode -asUtility), node names and types.


### 1492_hs_select_materials_from_objects: PASS

Hypershade > Edit > Select Materials from Objects (hyperShade -smn) with two cubes of different blinns selected.


### 1493_hs_create_camera: PASS

Hypershade > Create > Camera (Create > Cameras > Camera): a default camera.


### 1494_tx_create_character: PASS

Trax Editor > Create > Character Set (character) on a cube's translateX.


### 1495_tx_create_clip: PASS

Trax Editor > Create > Animation Clip (clip -sc 0, frames 1-24) from a keyed character.


### 1497_ed_delete_all_clips: PASS

Edit > Delete All by Type > Clips (DeleteAllClips) after making a clip.


- note: mel:DeleteAllClips is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Clips menu operator (runtime command DeleteAllClips)

### 14_extrude_face: PASS

polyExtrudeFacet on the top face (f[1]) with localTranslateZ 1.


### 1501_cr_sweep_mesh: PASS

Create > Sweep Mesh (CreateSweepMesh, default options) on a NURBS circle.


- note: mel:CreateSweepMesh is not in the kit's cmds shim: run through the harness stand-in the kit's Create > Sweep Mesh menu operator (runtime command CreateSweepMesh)

### 1502_se_all_image_planes: PASS

Select > All by Type > Image Planes (SelectAllImagePlanes) with a free image plane.


### 1503_se_to_shell_border: PASS

Select > Convert Selection > To Shell Border (ConvertSelectionToShellBorder) from one face of a plane.


### 1504_mo_evaluate_ik_solvers: PASS

Modify > Evaluate Nodes > IK Solvers off (DisableIKSolvers): the handle moved leaves the chain; restored after.


- note: mel:DisableIKSolvers is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > IK Solvers menu operator (runtime command DisableIKSolvers)
- note: mel:EnableIKSolvers is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > IK Solvers menu operator (runtime command EnableIKSolvers)

### 1505_mo_evaluate_constraints: PASS

Modify > Evaluate Nodes > Constraints off (DisableConstraints): a point-constrained cube stays; restored after.


### 1506_mo_evaluate_ignore_all: PASS

Modify > Evaluate Nodes > Ignore All then Evaluate All (DisableAll / EnableAll) with a constrained cube.


- note: mel:DisableAll is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > Ignore All menu operator (runtime command DisableAll)
- note: mel:EnableAll is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Evaluate Nodes > Evaluate All menu operator (runtime command EnableAll)

### 1507_me_clear_clipboard: PASS

Mesh > Clipboard Actions > Clear Clipboard (PolygonClearClipboard) between Copy and Paste Attributes.


- note: mel:PolygonCopy is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Clipboard Actions > Copy Attributes menu operator (runtime command PolygonCopy)
- note: mel:PolygonClearClipboard is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Clipboard Actions > Clear Clipboard menu operator (runtime command PolygonClearClipboard)
- note: mel:PolygonPaste is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Clipboard Actions > Paste Attributes menu operator (runtime command PolygonPaste)

### 1508_em_smart_bevel: PASS

Edit Mesh > Smart Bevel (PolySmartBevel, default options) on one cube edge.


- note: mel:PolySmartBevel is not in the kit's cmds shim: run through the harness stand-in the kit's Edit Mesh > Smart Bevel menu operator (runtime command PolySmartBevel)

### 1509_em_smart_extrude: PASS

Edit Mesh > Smart Extrude (SmartExtrude) on the top face.


### 150_delete_object: PASS

Edit > Delete one of three cubes, then create another: names left and the new name.


### 1510_mt_offset_edge_loop: PASS

Mesh Tools > Offset Edge Loop (OffsetEdgeLoopTool = polyDuplicateEdge, defaults) on a cylinder ring.


### 1511_md_key_vertex_color: PASS

Mesh Display > Set Keyframe for Vertex Color (SetKeyframeForVertexColor) on a coloured vertex.


### 1512_df_solidify: PASS

Deform > Solidify (Solidify, default options) on a plane.


### 1513_df_texture: PASS

Deform > Texture (CreateTextureDeformer, default options) on a plane: a texture deformer with no texture.


### 1514_df_prune_cluster: PASS

Deform > Prune Membership > Cluster (cluster -e -pr): zero-weight points dropped, handle then moved.


### 1515_df_prune_lattice: PASS

Deform > Prune Membership > Lattice (lattice -e -pr) on a cube's lattice, then a lattice point moved.


### 1516_sn_copy_paste_vertex_weights: PASS

Skin > Copy / Paste Vertex Weights (CopyVertexWeights / PasteVertexWeights) from a top vertex to a bottom one.


- note: mel:CopyVertexWeights is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Copy Vertex Weights menu operator (runtime command CopyVertexWeights)
- note: mel:PasteVertexWeights is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Paste Vertex Weights menu operator (runtime command PasteVertexWeights)

### 1517_sn_hammer_weights: PASS

Skin > Hammer Skin Weights (WeightHammer) on one middle vertex with odd weights.


- note: mel:WeightHammer is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Hammer Skin Weights menu operator (runtime command WeightHammer)

### 1518_sn_substitute_geometry: PASS

Skin > Substitute Geometry (SubstituteGeometry, default options): a taller cylinder replaces the skinned one.


- note: mel:SubstituteGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Substitute Geometry menu operator (runtime command SubstituteGeometry)

### 1519_ky_next_driven_key: PASS

Key > Set Driven Key > Go to Next (GoToNextDrivenKey) from driver value 2.


- note: mel:GoToNextDrivenKey is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Set Driven Key > Go to Next menu operator (runtime command GoToNextDrivenKey)

### 151_delete_history: PASS

Edit > Delete by Type > History (delete -ch) after polySmooth and polyExtrudeFacet: history gone, shape kept.

Issues: #18, #369


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:39]'], ours ['pCube1', 'pCube1.f[1]']

### 1520_ky_previous_driven_key: PASS

Key > Set Driven Key > Go to Previous (GoToPreviousDrivenKey) from driver value 7.


- note: mel:GoToPreviousDrivenKey is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Set Driven Key > Go to Previous menu operator (runtime command GoToPreviousDrivenKey)

### 1521_ky_move_ik_to_fk: PASS

Key > IK/FK Keys > Move IK to FK (MoveIKtoFK): the handle snapped to the FK chain end.


- note: mel:MoveIKtoFK is not in the kit's cmds shim: run through the harness stand-in the kit's Key > IK > FK Keys > Move IK to FK menu operator (runtime command MoveIKtoFK)

### 1522_ky_connect_ikfk: PASS

Key > IK/FK Keys > Connect to IK/FK (ConnectNodeToIKFK): a locator connected to the handle's IK/FK switch.


### 1523_ky_merge_character_sets: PASS

Key > Merge Character Sets (MergeCharacterSet): two character sets selected.


- note: mel:MergeCharacterSet is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Merge Character Sets menu operator (runtime command MergeCharacterSet)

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


### 152_delete_nondeformer_history: PASS

Edit > Delete by Type > Non-Deformer History (bakePartialHistory -prePostDeformers): polySmooth baked, cluster kept.

Issues: #18, #129


### 1530_ov_bridge_div0: PASS

Edit Mesh > Bridge, Divisions 0 (polyBridgeEdge -divisions 0) across an 8-sided cylinder's gap.


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1531_ov_bridge_div2_twist: PASS

Edit Mesh > Bridge, Divisions 2 and Twist 45 (polyBridgeEdge) across an 8-sided cylinder's gap.


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1532_ov_bridge_offset1: PASS

Edit Mesh > Bridge, Bridge Offset 1 (polyBridgeEdge -bridgeOffset 1 -divisions 1) across an 8-sided cylinder's gap.


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 1533_ov_smooth_dv3: PASS

Mesh > Smooth, Divisions 3 (polySmooth -dv 3) on a cube.


### 1534_ov_smooth_keep_hard: PASS

Mesh > Smooth, Keep Hard Edges (polySmooth -keepHardEdge 1) on a cube with one hard edge.


- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 1535_ov_smooth_no_uvs: PASS

Mesh > Smooth, Smooth UVs off (polySmooth -smoothUVs 0) on a cube.


- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 1536_ov_dupspecial_input_graph: PASS

Edit > Duplicate Special, Duplicate Input Graph (duplicate -rr -un) on a cube with history.


### 1537_ov_dupspecial_input_conn: PASS

Edit > Duplicate Special, Duplicate Input Connections (duplicate -rr -ic) on a keyed cube.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1538_ov_dupspecial_parent_only: PASS

Edit > Duplicate Special, Parent Only (duplicate -po) on a group with two cubes.


### 1539_ov_freeze_scale_only: PASS

Modify > Freeze Transformations, Scale only (makeIdentity -apply 1 -s 1) on a moved, rotated, scaled cube.


### 153_delete_channels: PASS

Edit > Delete by Type > Channels (delete -channels): keys of a cube removed, values stay at the current time.

Issues: #369


### 1540_ov_freeze_child_of_moved: PASS

Modify > Freeze Transformations, all (makeIdentity -apply 1 -t 1 -r 1 -s 1) on a child of a moved group.


### 1541_ov_freeze_joint_rotate: PASS

Modify > Freeze Transformations, Rotate (makeIdentity -apply 1 -r 1) on a rotated joint (into joint orient).


### 1542_ov_group_world: PASS

Edit > Group, Group Under World (group -world) on a child of a moved group.


### 1543_ov_group_under_parent: PASS

Edit > Group, Group Under Parent (group -p) under a rotated null.


### 1544_ov_parent_multi: PASS

Edit > Parent of three cubes under a scaled one (parent a b c p).


### 1545_ov_parent_world_relative: PASS

Edit > Unparent, Preserve Position off (parent -world -relative) of a child of a moved group.


### 1546_ov_combine_uvsets_none: PASS

Mesh > Combine, Merge UV Sets: Do not merge (polyUnite -mergeUVSets 0) of two cubes.


### 1547_ov_combine_center_pivot: PASS

Mesh > Combine, Pivot Location Center (polyUnite -centerPivot) of two moved cubes.


### 1548_ov_combine_object_pivot: PASS

Mesh > Combine, Pivot Location Last Object (polyUnite -objectPivot) of two moved cubes.


### 1549_ov_separate_no_history: PASS

Mesh > Separate without history (polySeparate -ch 0) of three combined cubes.


### 154_delete_static_channels: PASS

Edit > Delete by Type > Static Channels (delete -staticChannels): flat curves go, the moving one stays.


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1550_ov_separate_three: PASS

Mesh > Separate (polySeparate) of three combined spheres with history: part names and hierarchy.


### 1551_ov_mirror_negative_x: PASS

Mesh > Mirror, Direction negative (polyMirrorFace -axis 0 -axisDirection 0) on a moved cube.


### 1552_ov_mirror_bridge: PASS

Mesh > Mirror, Border Bridge (polyMirrorFace -mergeMode 2) on a moved half cube.


### 1553_ov_mirror_world_offset: PASS

Mesh > Mirror, World axis at X = 2 (polyMirrorFace -mirrorAxis 2 -mirrorPosition 2) of a cube.


### 155_delete_constraints: PASS

Edit > Delete by Type > Constraints (delete -constraints): the cube stays where the constraint put it.

Issues: #280


### 156_creation_numbering: PASS

Default names after deletes: pCube1..3, delete pCube2, new cube, delete pCube1, new cube.


### 157_duplicate_numbering: PASS

Edit > Duplicate names: box_01 -> box_02, arm -> arm1, leg5 -> leg6, pCube1 -> pCube2 (with pCube2 taken).


### 158_duplicate_instance_leaf: LIMIT

Edit > Duplicate Special, Instance leaf nodes (duplicate -ilf) of a moved group with a cube.

- query out_children: Maya ('pCube1'), ours ('pCube2')
- query out_dup: Maya ('grp1', 'pCube1'), ours ('grp1', 'pCube2')
- query out_parents_of_shape: Maya ('pCube1', 'pCube1'), ours ('pCube1', 'pCube2')
- transforms missing in ours: |grp|pCube1
- transforms only in ours: pCube2
- pCube1 parent: Maya 'grp1', ours 'grp'
- pCube1 rotate_pivot_wsX: Maya 3, ours 0; rotate_pivot_wsY: Maya 0, ours 2
- pCube1 world position: Maya (3, 0, 0), ours (0, 2, 1.51e-07)
- pCubeShape1: 8 of 8 vertices differ (max 3.606 cm)
-   vertex 0: Maya (-0.5, 1.5, 0.5), ours (2.5, -0.5, 0.5)
-   vertex 2: Maya (-0.5, 2.5, 0.5), ours (2.5, 0.5, 0.5)
-   vertex 1: Maya (0.5, 1.5, 0.5), ours (3.5, -0.5, 0.5)
-   vertex 3: Maya (0.5, 2.5, 0.5), ours (3.5, 0.5, 0.5)
-   vertex 6: Maya (-0.5, 1.5, -0.5), ours (2.5, -0.5, -0.5)
-   vertex 4: Maya (-0.5, 2.5, -0.5), ours (2.5, 0.5, -0.5)
-   vertex 7: Maya (0.5, 1.5, -0.5), ours (3.5, -0.5, -0.5)
-   vertex 5: Maya (0.5, 2.5, -0.5), ours (3.5, 0.5, -0.5)

- note: known limit: two Blender objects can't share a name

### 159_duplicate_smart_transform: PASS

Edit > Duplicate with Transform (duplicate -st): duplicate, move 2 in X, then two smart duplicates.

Issues: #175


### 15_smooth: PASS

polySmooth on a cube, divisions 1 (command defaults otherwise).


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:23]'], ours ['pCube1']

### 1600_dp_hide_geometry: PASS

Display > Hide > Hide Geometry > All (HideGeometry: hideShow) hides the geometry of a mixed scene.


- note: mel:HideGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > All menu operator (runtime command HideGeometry)

### 1601_dp_hide_nurbssurfaces: PASS

Display > Hide > Hide Geometry > NURBS Surfaces (HideNURBSSurfaces: hideShow) hides the NURBS surfaces of a mixed scene.


- note: mel:HideNURBSSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > NURBS Surfaces menu operator (runtime command HideNURBSSurfaces)

### 1602_dp_hide_nurbscurves: PASS

Display > Hide > Hide Geometry > NURBS Curves (HideNURBSCurves: hideShow) hides the NURBS curves of a mixed scene.


- note: mel:HideNURBSCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > NURBS Curves menu operator (runtime command HideNURBSCurves)

### 1603_dp_hide_polygonsurfaces: PASS

Display > Hide > Hide Geometry > Polygon Surfaces (HidePolygonSurfaces: hideShow) hides the polygon surfaces of a mixed scene.


- note: mel:HidePolygonSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > Polygon Surfaces menu operator (runtime command HidePolygonSurfaces)

### 1604_dp_hide_deforminggeometry: PASS

Display > Hide > Hide Geometry > Deforming Geometry (HideDeformingGeometry: hideShow) hides the deforming geometry of a mixed scene.


- note: mel:HideDeformingGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > Deforming Geometry menu operator (runtime command HideDeformingGeometry)

### 1605_dp_hide_kinematics: PASS

Display > Hide > Hide Kinematics > All (HideKinematics: hideShow) hides the kinematics of a mixed scene.


- note: mel:HideKinematics is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Kinematics > All menu operator (runtime command HideKinematics)

### 1606_dp_hide_joints: PASS

Display > Hide > Hide Kinematics > Joints (HideJoints: hideShow) hides the joints of a mixed scene.


- note: mel:HideJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Kinematics > Joints menu operator (runtime command HideJoints)

### 1607_dp_hide_ikhandles: PASS

Display > Hide > Hide Kinematics > IK Handles (HideIKHandles: hideShow) hides the IK handles of a mixed scene.


- note: mel:HideIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Kinematics > IK Handles menu operator (runtime command HideIKHandles)

### 1608_dp_hide_deformers: PASS

Display > Hide > Hide Deformers > All (HideDeformers: hideShow) hides the deformers of a mixed scene.


- note: mel:HideDeformers is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > All menu operator (runtime command HideDeformers)

### 1609_dp_hide_lattices: PASS

Display > Hide > Hide Deformers > Lattices (HideLattices: hideShow) hides the lattices of a mixed scene.


- note: mel:HideLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > Lattices menu operator (runtime command HideLattices)

### 160_parent_unparent: PASS

Edit > Parent a cube under a moved, rotated locator, then Unparent (parent -w): values kept in world space.


### 1610_dp_hide_clusters: PASS

Display > Hide > Hide Deformers > Clusters (HideClusters: hideShow) hides the clusters of a mixed scene.


- note: mel:HideClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > Clusters menu operator (runtime command HideClusters)

### 1611_dp_hide_nonlinears: PASS

Display > Hide > Hide Deformers > Nonlinears (HideNonlinears: hideShow) hides the nonlinears of a mixed scene.


- note: mel:HideNonlinears is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > Nonlinears menu operator (runtime command HideNonlinears)

### 1612_dp_hide_lights: PASS

Display > Hide > Lights (HideLights: hideShow) hides the lights of a mixed scene.


- note: mel:HideLights is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Lights menu operator (runtime command HideLights)

### 1613_dp_hide_cameras: PASS

Display > Hide > Cameras (HideCameras: hideShow) hides the cameras of a mixed scene.


- note: mel:HideCameras is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Cameras menu operator (runtime command HideCameras)

### 1614_dp_show_geometry: PASS

Display > Show > Show Geometry > All (ShowGeometry: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > All menu operator (runtime command ShowGeometry)

### 1615_dp_show_nurbssurfaces: PASS

Display > Show > Show Geometry > NURBS Surfaces (ShowNURBSSurfaces: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowNURBSSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > NURBS Surfaces menu operator (runtime command ShowNURBSSurfaces)

### 1616_dp_show_nurbscurves: PASS

Display > Show > Show Geometry > NURBS Curves (ShowNURBSCurves: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowNURBSCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > NURBS Curves menu operator (runtime command ShowNURBSCurves)

### 1617_dp_show_polygonsurfaces: PASS

Display > Show > Show Geometry > Polygon Surfaces (ShowPolygonSurfaces: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowPolygonSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > Polygon Surfaces menu operator (runtime command ShowPolygonSurfaces)

### 1618_dp_show_deforminggeometry: PASS

Display > Show > Show Geometry > Deforming Geometry (ShowDeformingGeometry: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowDeformingGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > Deforming Geometry menu operator (runtime command ShowDeformingGeometry)

### 1619_dp_show_kinematics: PASS

Display > Show > Show Kinematics > All (ShowKinematics: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowKinematics is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Kinematics > All menu operator (runtime command ShowKinematics)

### 161_group_options: PASS

Edit > Group: two world cubes (group1 at origin), a child under a moved parent (group stays under it), and group -w.

Issues: #359


### 1620_dp_show_joints: PASS

Display > Show > Show Kinematics > Joints (ShowJoints: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Kinematics > Joints menu operator (runtime command ShowJoints)

### 1621_dp_show_ikhandles: PASS

Display > Show > Show Kinematics > IK Handles (ShowIKHandles: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Kinematics > IK Handles menu operator (runtime command ShowIKHandles)

### 1622_dp_show_deformers: PASS

Display > Show > Show Deformers > All (ShowDeformers: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowDeformers is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > All menu operator (runtime command ShowDeformers)

### 1623_dp_show_lattices: PASS

Display > Show > Show Deformers > Lattices (ShowLattices: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > Lattices menu operator (runtime command ShowLattices)

### 1624_dp_show_clusters: PASS

Display > Show > Show Deformers > Clusters (ShowClusters: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > Clusters menu operator (runtime command ShowClusters)

### 1625_dp_show_nonlinears: PASS

Display > Show > Show Deformers > Nonlinears (ShowNonlinears: hideShow) after Display > Hide > All.


- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowNonlinears is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > Nonlinears menu operator (runtime command ShowNonlinears)

### 1626_dp_show_last_hidden: PASS

Display > Show > Show Last Hidden (showLastHidden) after hiding the box and then the ball.


- note: mel:HideSelectedObjects is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Selection menu operator (runtime command HideSelectedObjects)
- note: mel:ShowLastHidden is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Last Hidden menu operator (runtime command ShowLastHidden)

### 1627_dp_joint_labels: PASS

Display > Animation > Joint Labels (ToggleJointLabels: displayJointLabels 2) on two selected joints.


### 1629_df_blend_shape_add: PASS

Deform > Blend Shape > Add (blendShape -e -t, menu defaults) a second target, weight 1.


### 162_group_center_pivot: PASS

Group of two moved cubes, then Center Pivot (xform -cp) on the group: pivot at the bounding box centre.

Issues: #263, #356


### 1630_df_blend_shape_remove: PASS

Deform > Blend Shape > Remove (blendShape -e -rm) the second of two targets.


### 1631_df_reset_lattice: PASS

Deform > Lattice > Reset Lattice (lattice -e -latticeReset) after moving the top lattice points.


### 1632_df_remove_lattice_tweaks: PASS

Deform > Lattice > Remove Lattice Tweaks (lattice -e -removeTweaks) after moving the top lattice points.


### 1633_df_wire_add: PASS

Deform > Wire > Add (AddWire: performWireAdd) a second wire curve to a wire deformer, both moved up.


### 1634_df_wire_remove: PASS

Deform > Wire > Remove (RemoveWire: performWireRemove) the second of two wire curves.


### 1635_df_wire_reset: PASS

Deform > Wire > Reset (ResetWire: performWireReset) after moving the wire curve's CVs.


### 1636_df_wire_dropoff_locator: PASS

Deform > Wire > Wire Dropoff Locator (WireDropoffLocator) at the wire curve's middle point, envelope 0.


- note: ls -sl: Maya ['curveShape1->locatorShape1'], ours ['locator1']

### 1637_df_wrap_add_influence: PASS

Deform > Wrap > Add Influence (AddWrapInfluence) a second wrap driver, then both drivers moved.


- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 1638_df_wrap_remove_influence: PASS

Deform > Wrap > Remove Influence (RemoveWrapInfluence) of the second wrap driver.


- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 163_ungroup_world: PASS

Edit > Ungroup with Parent under world (ungroup -w) on an inner group: its children go to the world.

Issues: #464, #478


### 1640_df_pose_interpolator: PASS

Deform > Pose Space Deformation > Create Pose Interpolator (CreatePoseInterpolator) on a selected joint.


### 1641_ed_create_lod_group: PASS

Edit > LOD (Level of Detail) > Create LOD Group (LevelOfDetailGroup) of three selected cubes.


### 1642_ed_ungroup_lod_group: PASS

Edit > LOD (Level of Detail) > Ungroup LOD Group (LevelOfDetailUngroup) after Create LOD Group.


### 1643_mo_evaluate_expressions: PASS

Modify > Evaluate Nodes > Expressions off (DisableExpressions): time changes leave the expression's channel; restored after.


### 1644_ct_merge_character_sets: PASS

Control > Merge Character Sets (MergeCharacterSet) of three character sets on one cube.


- note: mel:MergeCharacterSet is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Merge Character Sets menu operator (runtime command MergeCharacterSet)

### 1645_cv_bezier_preset_bezier_corner: PASS

Curves > Bezier Curves > Anchor Presets > Bezier Corner (bezierAnchorPreset -preset 1) on a Bezier anchor.


### 1646_cv_bezier_break_tangents: PASS

Curves > Bezier Curves > Tangent Options > Break Anchor Tangents (bezierAnchorState -smooth 0), then one tangent moved.


### 1647_cv_bezier_uneven_tangents: PASS

Curves > Bezier Curves > Tangent Options > Uneven Anchor Tangents (bezierAnchorState -even 0), then one tangent moved.


### 1648_cr_three_point_arc: PASS

Create > Curve Tools > Three Point Circular Arc (the tool's makeThreePointCircularArc node) through three points.


- note: ls -sl: Maya ['arcShape'], ours ['arc']

### 1649_cr_two_point_arc: PASS

Create > Curve Tools > Two Point Circular Arc (the tool's makeTwoPointCircularArc node) between two points, radius 3.


- note: ls -sl: Maya ['arcShape'], ours ['arc']

### 164_ungroup_relative: PASS

Ungroup with Preserve Position off (ungroup -r) of a moved group: the children keep their local values.

Issues: #464


### 1650_sf_extend: PASS

Surfaces > Extend (extendSurface, distance 1, both sides of U) of a NURBS plane.


### 1651_sf_offset: LIMIT

Surfaces > Offset (offsetSurface -distance 1) of a NURBS sphere.

- offsetNurbsSurface1: 56 of 56 CVs differ (max 0.01025 cm)
-   cv 9: Maya (-3.0039, 3.21e-15, -0.8571), ours (-2.9984, 6.536e-08, -0.8657)
-   cv 41: Maya (3.0039, 2.662e-14, -0.8571), ours (2.9984, 6.536e-08, -0.8657)
-   cv 14: Maya (-3.0039, 0.6062, 0.6062), ours (-2.9984, 0.6122, 0.6122)
-   cv 46: Maya (3.0039, 0.6062, 0.6062), ours (2.9984, 0.6122, 0.6122)
-   cv 12: Maya (-3.0039, -0.6062, 0.6062), ours (-2.9984, -0.6122, 0.6122)
-   cv 44: Maya (3.0039, -0.6062, 0.6062), ours (2.9984, -0.6122, 0.6122)
-   cv 43: Maya (3.0039, -0.8573, 3.464e-05), ours (2.9984, -0.8657, -6.536e-08)
-   cv 11: Maya (-3.0039, -0.8573, 3.464e-05), ours (-2.9984, -0.8657, -6.536e-08)
-   ... 48 more

- note: known limit: offsetSurface = Maya's surface-fit refit of the offset: on the radius-2 sphere its CVs are not symmetric (row u2: z -1.84191 / +1.84171, poles at x -2.99907 with 0.0014 off the axis), so its sample / knot rule isn't the input's Greville points; ours interpolates the offset points at the input's Greville parameters (same degree, spans, form, CV counts; CVs within 0.0103 cm)

### 1652_sf_bevel: LIMIT

Surfaces > Bevel (bevel, defaults) of a NURBS circle.

- beveledSurfaceShape1 spans: Maya (7, 11), ours (7, 8)
- beveledSurfaceShape1 cv_counts: Maya (10, 14), ours (10, 11)

- note: known limit: bevel's rows are Maya's offsetCurve refits (as 625: adaptive, not recoverable): the circle's 8 spans become 11 (14 CVs, CVs off the symmetric places by up to 0.0014); ours offsets the opened circle exactly (8 spans). The profile (10 U CVs: front bevel, extrusion, back bevel, Bezier spans at 1/3 steps), names, degree and form match

### 1653_sf_intersect: LIMIT

Surfaces > Intersect (intersect) of a NURBS plane and sphere: curves on both surfaces.

- intersectionCurve1_Shape1: 8 of 13 CVs differ (max 0.00391 cm)
-   cv 2: Maya (0.8891, -3.207e-17, 0.5237), ours (0.8918, -3.933e-08, 0.5209)
-   cv 10: Maya (-0.8891, -3.207e-17, 0.5237), ours (-0.8918, -3.933e-08, 0.5209)
-   cv 11: Maya (-1, -1.586e-17, 0.259), ours (-1, -1.926e-08, 0.2551)
-   cv 1: Maya (1, -1.586e-17, 0.259), ours (1, -1.926e-08, 0.2551)
-   cv 5: Maya (0.2614, -6.123e-17, 1), ours (0.2612, -7.55e-08, 1)
-   cv 7: Maya (-0.2614, -6.123e-17, 1), ours (-0.2612, -7.55e-08, 1)
-   cv 8: Maya (-0.5226, -5.469e-17, 0.8932), ours (-0.5224, -6.744e-08, 0.8933)
-   cv 4: Maya (0.5226, -5.469e-17, 0.8932), ours (0.5224, -6.744e-08, 0.8933)
- intersectionCurve1_Shape2: 8 of 13 CVs differ (max 0.00391 cm)
-   cv 10: Maya (0.8891, 3.207e-17, -0.5237), ours (0.8918, 3.933e-08, -0.5209)
-   cv 2: Maya (-0.8891, 3.207e-17, -0.5237), ours (-0.8918, 3.933e-08, -0.5209)
-   cv 11: Maya (1, 1.586e-17, -0.259), ours (1, 1.926e-08, -0.2551)
-   cv 1: Maya (-1, 1.586e-17, -0.259), ours (-1, 1.926e-08, -0.2551)
-   cv 7: Maya (0.2614, 6.123e-17, -1), ours (0.2612, 7.55e-08, -1)
-   cv 5: Maya (-0.2614, 6.123e-17, -1), ours (-0.2612, 7.55e-08, -1)
-   cv 4: Maya (-0.5226, 5.469e-17, -0.8932), ours (-0.5224, 6.744e-08, -0.8933)
-   cv 8: Maya (0.5226, 5.469e-17, -0.8932), ours (0.5224, 6.744e-08, -0.8933)

- note: ls -sl: Maya ['srfAShape->intersectionCurve1'], ours ['intersectionCurve1']
- note: known limit: intersect = Maya's tolerance refit of the intersection: on this plane / sphere the result has the isoparm's Bezier joints (13 CVs, 10 spans, two halves, every 3rd CV on the circle) but its inner CVs are not the exact meridian's (CV1 (1, 0.25902) vs 0.25510; CV2 - CV3 = (0.1819, -0.1835), not along the circle's tangent), so they come from a fit; ours is the exact isoparm in Bezier form (CVs within 0.0039 cm), names, group, counts and directions match

### 1654_sf_project_curve: PASS

Surfaces > Project Curve on Surface (projectCurve, view direction off: surface normal) of a circle onto a plane.


- note: ls -sl: Maya ['srfAShape->projectionCurve1'], ours ['projectionCurve1']

### 1655_sf_untrim: PASS

Surfaces > Untrim (untrim) of a plane trimmed by a projected circle.


- note: ls -sl: Maya ['srfAShape->projectionCurve1'], ours ['projectionCurve1']

### 1656_sf_circular_fillet: PASS

Surfaces > Surface Fillet > Circular Fillet (circularFillet, radii 0.5) between two perpendicular planes.


### 1657_sf_freeform_fillet: LIMIT

Surfaces > Surface Fillet > Freeform Fillet (freeFormFillet) between isoparms of two planes.

- freeformFilletSurfaceShape1: 15 of 25 CVs differ (max 0.5831 cm)
-   cv 10: Maya (3.3, 1.5, 2), ours (3, 1, 2)
-   cv 11: Maya (3.3, 1.5, 1.3333), ours (3, 1, 1.3333)
-   cv 12: Maya (3.3, 1.5, 1.11e-16), ours (3, 1, 7.55e-08)
-   cv 14: Maya (3.3, 1.5, -2), ours (3, 1, -2)
-   cv 13: Maya (3.3, 1.5, -1.3333), ours (3, 1, -1.3333)
-   cv 15: Maya (3.6, 2, 2), ours (3.5286, 2, 2)
-   cv 19: Maya (3.6, 2, -2), ours (3.5286, 2, -2)
-   cv 16: Maya (3.6, 2, 1.3333), ours (3.5286, 2, 1.3333)
-   ... 7 more

- note: known limit: freeFormFillet's cross profile is not derivable from one recording: for a point-symmetric pair of edges (2, 0) -> (4, 2) Maya's middle CV is (3.3, 1.5) and the tangent CVs 0.4 from the edges, and no two-span cubic with symmetric shape has those CVs (probed: knot 0.3-0.7); ours is symmetric (middle CV halfway, tangents depth x gap / 3). Names, degrees, spans, edges and V CVs match

### 1658_sf_align: PASS

Surfaces > Align (alignSurface, position continuity) of two planes' facing edges.


### 1659_sf_global_stitch: PASS

Surfaces > Stitch > Global Stitch (globalStitch) of two planes with a small gap.


### 165_rename_hash_and_clash: PASS

rename with # (box#), a clashing name and a name with an invalid character.

Issues: #477, #534


### 1660_sf_stitch_surface_points: PASS

Surfaces > Stitch > Stitch Surface Points (stitchSurfacePoints -rpo 1) of two corner CVs of two planes.


### 1661_cv_offset_on_surface: LIMIT

Curves > Offset > Offset Curve On Surface (offsetCurveOnSurface -distance 0.3) of a curve on a plane.

- offsetNurbsCosShape1 spans: Maya (2), ours (1)
- offsetNurbsCosShape1 cv_counts: Maya (5), ours (4)

- note: known limit: offsetCurveOnSurface = Maya's tolerance refit (as offsetCurve 625): the one-span curve gives a two-span result (5 CVs); ours interpolates the offset points at the curve's Greville parameters (1 span, 4 CVs). Names, parent surface, side (n x tangent) and the outputs match

### 1662_cv_extend_on_surface: PASS

Curves > Extend > Extend Curve On Surface (extendCurve on a curve on surface, distance 0.5).


### 1663_cv_project_tangent: PASS

Curves > Project Tangent (projectTangent) of a curve's end to a NURBS plane's edge.


### 1664_em_project_curve_on_mesh: PASS

Edit Mesh > Project Curve on Mesh (polyProjectCurve, direction -Y) of a circle onto a plane.


### 1665_em_split_with_projected_curve: PASS

Edit Mesh > Split Mesh with Projected Curve (polySplitCtx2 / SplitMeshWithProjectedCurve) along a projected circle.


### 1666_sk_set_max_influences: PASS

Skin > Edit Influences > Set Max Influences (performMaxInfluences, option-box defaults) on a 4-joint cylinder.


### 1667_sk_move_skinned_joints: PASS

Skin > Move Skinned Joints (skinCluster -moveJointsMode): a joint moved while on leaves the mesh, then off.


### 1668_cn_flow_path_object: LIMIT

Constrain > Motion Paths > Flow Path Object (FlowPathObject, defaults: lattice around the object) on a cube on a motion path.

- query out_pt: Maya ((6.4865, 0.5, 1.4937), (6.4486, -0.5, 3.4933)), ours ((7.9694, -0.5, 2.0006), (5.9469, -0.5, 2.9782))
- box translateX: Maya 6.9675, ours 0; translateZ: Maya 2.4991, ours -0
- box rotateX: Maya 90, ours 0; rotateY: Maya -89.7112, ours 0; rotateZ: Maya 180, ours -0
- box rotate_pivot_wsX: Maya 6.9675, ours 0; rotate_pivot_wsZ: Maya 2.4991, ours -0
- box world matrix axes: Maya (-0.005, 5.551e-17, 1, 0, 1, -2.22e-16, 0.005, 0, 2.776e-16, 1, 0), ours (-1, -6.6e-15, 8.742e-08, 0, 6.6e-15, 1, 1.51e-07, 0, -8.742e-08, 1.51e-07, -1)
- box world position: Maya (6.9675, 0, 2.4991), ours (0, 0, 0)
- ffd1Base rotateOrder: Maya 'xyz', ours 'xzy'
- ffd1Base rotateX: Maya 90, ours 0; rotateY: Maya -45, ours 0; rotateZ: Maya 180, ours -0
- ffd1Base world matrix axes: Maya (-1.4142, 2.22e-16, 1.4142, 0, 0.7071, -2.22e-16, 0.7071, 0, 2.776e-16, 1, 2.22e-16), ours (2, 0, 0, 0, 0, 1, -7.105e-15, 0, 0, -7.105e-15, 1)
- ffd1Lattice rotateOrder: Maya 'xyz', ours 'xzy'
- ffd1Lattice rotateX: Maya 90, ours 0; rotateY: Maya -45, ours 0; rotateZ: Maya 180, ours -0
- ffd1Lattice world matrix axes: Maya (-1.4142, 2.22e-16, 1.4142, 0, 0.7071, -2.22e-16, 0.7071, 0, 2.776e-16, 1, 2.22e-16), ours (2, 0, 0, 0, 0, 1, -7.105e-15, 0, 0, -7.105e-15, 1)
- boxShape: 8 of 8 vertices differ (max 2.121 cm)
-   vertex 3: Maya (7.4676, 0.5, 3.5), ours (5.9886, 0.5, 1.9791)
-   vertex 6: Maya (6.4865, -0.5, 1.4937), ours (7.9655, -0.5, 3.0006)
-   vertex 5: Maya (7.4676, -0.5, 3.5), ours (5.9469, 0.5, 2.9782)
-   vertex 1: Maya (6.4486, 0.5, 3.4933), ours (5.9886, -0.5, 1.9791)
-   vertex 4: Maya (7.4677, -0.5, 1.5), ours (7.9655, 0.5, 3.0006)
-   vertex 0: Maya (6.4865, 0.5, 1.4937), ours (7.9694, -0.5, 2.0006)
-   vertex 7: Maya (6.4486, -0.5, 3.4933), ours (5.9469, -0.5, 2.9782)
-   vertex 2: Maya (7.4677, 0.5, 1.5), ours (7.9694, 0.5, 2.0006)
- boxShape history: Maya ffd1, polyCube1, flow1, motionPath1, motionPath1_uValue, ours ffd1, polyCube1

- note: known limit: Maya's ffd with Local off is a global Bernstein volume over the 5 x 2 x 2 lattice; Blender lattices interpolate Linear / Cardinal / Catmull-Rom / B-spline only, so the kit builds the flow with a Curve-modified lattice and the motion path muted (operators/flow_path_228.py): the points and the box / lattice channels differ

### 1669_cn_uv_pin: PASS

Constrain > UV Pin (UVPin) on a selected face of a plane: a uvPin node and a pinned locator.


### 166_namespaces: PASS

namespace -add chr, a cube named chr:body, namespace -set chr and a default cube, back to the root.


### 1670_sh_set_combination_target: PASS

Shape Editor > Shapes > Set as Combination Target (combinationShape): target 3 driven by targets 1 and 2.


### 1672_tx_enable_disable: PASS

Trax Editor > Modify > Enable/Disable (clipSchedule -clipIndex 0 -enable 0) of the only clip.


### 1673_tx_create_blend: PASS

Trax Editor > Create > Blend (clipSchedule -blend) of two overlapping instances of one clip.


### 1674_tx_remove_empty_tracks: PASS

Trax Editor > Modify > Remove Empty Tracks (clipSchedule -removeEmptyTracks) after a clip on track 3.


### 1675_ge_rot_interp_sync_euler: PASS

Graph Editor > Curves > Change Rotation Interp > Synchronized Euler (rotationInterpolation -c euler) after quaternion slerp.


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1676_ge_rot_interp_quat_tangent: PASS

Graph Editor > Curves > Change Rotation Interp > Quaternion Tangent Dependent (rotationInterpolation -c quaternion).


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1677_li_select_illuminated: PASS

Lighting/Shading > Select Objects Illuminated by Light (SelectObjectsIlluminatedByLight) with lamp1 selected, ballB unlinked.


### 1678_li_make_shadow_links: PASS

Lighting/Shading > Make Shadow Links (lightlink -make -shadow) of lamp1 and ballB after breaking them.


### 1679_li_select_shadowed: PASS

Lighting/Shading > Select Objects Shadowed by Light (SelectObjectsShadowedByLight) with lamp1 selected, ballB's shadow link broken.


### 167_delete_group: PASS

Edit > Delete a group: its children go too.


### 1682_fi_optimize_scene: PASS

File > Optimize Scene Size (OptimizeScene: cleanUpScene 1, defaults) with empty groups and an unused material.


### 1683_tx_create_texture_reference: PASS

Texturing > Create Texture Reference Object (CreateTextureReferenceObject) of a selected sphere.


### 1685_mo_displacement_to_polygons: LIMIT

Modify > Convert > Displacement to Polygons (DisplacementToPolygon) of a plane with a checker displacement.

- pShape_displacement1 vertices: Maya 673, ours 81
- pShape_displacement1 edges: Maya 1824, ours 144
- pShape_displacement1 faces: Maya 1152, ours 64
- pShape_displacement1 bounding box: Maya (-2, -3.815e-06, -2, 2, 1, 2), ours (-2, 1, -2, 2, 1, 2)

- note: known limit: Maya tessellates through its renderer's displacement approximation (64 quads -> 1152 triangles, 673 vertices here; not a public algorithm) and samples the texture per vertex; the kit's copy keeps the 64 quads and moves them by the one displacement value getAttr gives (no per-vertex texture lookup). Names, transform, shape, history and selection match

### 1686_fd_air: PASS

Fields/Solvers > Air (Air runtime command, defaults) with nothing selected: a airField at the origin.


### 1687_fd_drag: PASS

Fields/Solvers > Drag (Drag runtime command, defaults) with nothing selected: a dragField at the origin.


### 1688_fd_gravity: PASS

Fields/Solvers > Gravity (Gravity runtime command, defaults) with nothing selected: a gravityField at the origin.


### 1689_fd_newton: PASS

Fields/Solvers > Newton (Newton runtime command, defaults) with nothing selected: a newtonField at the origin.


### 1690_fd_radial: PASS

Fields/Solvers > Radial (Radial runtime command, defaults) with nothing selected: a radialField at the origin.


### 1691_fd_turbulence: PASS

Fields/Solvers > Turbulence (Turbulence runtime command, defaults) with nothing selected: a turbulenceField at the origin.


### 1692_fd_uniform: PASS

Fields/Solvers > Uniform (Uniform runtime command, defaults) with nothing selected: a uniformField at the origin.


### 1693_fd_vortex: PASS

Fields/Solvers > Vortex (Vortex runtime command, defaults) with nothing selected: a vortexField at the origin.


### 1694_fd_air_on_object: PASS

Fields/Solvers > Air (Air) with a cube selected: the field parented to the cube's position.


### 1695_fd_active_rigid_body: PASS

Fields/Solvers > Create Active Rigid Body (CreateActiveRigidBody) on a selected cube.


### 1696_fd_passive_rigid_body: PASS

Fields/Solvers > Create Passive Rigid Body (CreatePassiveRigidBody) on a selected cube.


### 1697_fd_pin_constraint: PASS

Fields/Solvers > Create Pin Constraint (CreatePinConstraint) between two active rigid bodies.


### 1698_fd_hinge_constraint: PASS

Fields/Solvers > Create Hinge Constraint (CreateHingeConstraint) between two active rigid bodies.


### 1699_fd_spring_constraint: PASS

Fields/Solvers > Create Spring Constraint (CreateSpringConstraint) between two active rigid bodies.


### 16_unite: PASS

polyUnite of two cubes (result name), then delete history on the result.


### 1700_fd_set_active_key: PASS

Fields/Solvers > Set Active Key (SetActiveKey) at frame 5 on a passive rigid body.


### 1701_fd_set_passive_key: PASS

Fields/Solvers > Set Passive Key (SetPassiveKey) at frame 5 on an active rigid body.


### 1702_fd_break_rigid_connections: PASS

Fields/Solvers > Break Rigid Body Connections (BreakRigidBodyConnection) on an active rigid body.


### 1703_pb_range_start_end: PASS

Playback > Set Range to > Start/End (PlaybackRangeStartEnd) after narrowing the playback range.


### 1704_df_curve_warp: LIMIT

Deform > Curve Warp (CurveWarp: createCurveWarp) of a cylinder along a selected curve.

- query out_pt: Maya ((-2.8618, 0.069, 0.4755), (-1.9152, 0.446, 0.4755), (-0.9445, 0.6775, 0.4755)), ours ((-2.9309, -0.1382, 0.4755), (-2.029, 0.2431, 0.4755), (-1.0861, 0.4946, 0.4755))
- tubeShape: 138 of 140 vertices differ (max 0.7203 cm)
-   vertex 24: Maya (-1.5884, 0.5581, 0), ours (-1.9159, -0.0834, 5.545e-08)
-   vertex 44: Maya (-0.6046, 0.7395, 0), ours (-1.023, 0.1549, 2.778e-08)
-   vertex 64: Maya (0.3961, 0.7575, 0), ours (-0.1105, 0.2485, -4.042e-08)
-   vertex 84: Maya (1.3858, 0.6101, 0), ours (0.804, 0.1907, -9.335e-08)
-   vertex 104: Maya (2.341, 0.3121, 0), ours (1.7031, -0.0136, -1.824e-07)
-   vertex 124: Maya (3.247, -0.1117, 0), ours (2.5722, -0.3493, -2.577e-07)
-   vertex 4: Maya (-2.5527, 0.2234, 0), ours (-2.7764, -0.4472, 7.864e-08)
-   vertex 14: Maya (-3.4473, -0.2234, -1.49e-08), ours (-3.2236, 0.4472, 1.836e-07)
-   ... 130 more

- note: ls -sl: Maya ['tubeShape'], ours ['tube']
- note: known limit: Maya's curveWarp mapping is its own: GUI Maya puts each ring's centre on the curve by arc length but lays the ring along the tangent (world z offset -> -tangent, y -> +z), and its arc length drifts 0.012-0.02 cm from the exact one (fit of all 140 golden points, r9); the kit's curveWarp is Blender's Curve modifier (rings in the normal plane, exact length): node, history, ls -type and selection match

### 1705_df_morph: PASS

Deform > Morph (Morph) of a selected base cube toward a selected target cube.


### 1708_dp_polygon_reset_display: PASS

Display > Polygons > Reset Display (PolyDisplayReset) after turning on borders, normals and face centres.


### 1709_ky_add_time_warp: PASS

Key > Scene Time Warp > Add Scene Time Warp (AddTimeWarp) on a keyed cube.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 170_center_pivot_vertex: PASS

Modify > Center Pivot (xform -cp) after the top face of a moved cube is raised by 2.

Issues: #263, #356


### 1710_ky_delete_time_warp: PASS

Key > Scene Time Warp > Delete Scene Time Warp (DeleteTimeWarp) after adding one.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1711_se_all_particles: PASS

Select > All by Type > Particles (SelectAllParticles).


### 1712_se_all_nparticles: PASS

Select > All by Type > nParticles (SelectAllNParticles).


### 1713_se_all_ncloths: PASS

Select > All by Type > nCloths (SelectAllNCloths).


- note: mel:createNCloth is not in the kit's cmds shim: run through the harness stand-in the shim's createNCloth with the MEL argument (nCloth > Create nCloth)

### 1714_se_all_nrigids: PASS

Select > All by Type > nRigids (SelectAllNRigids).


- note: mel:createNCloth is not in the kit's cmds shim: run through the harness stand-in the shim's createNCloth with the MEL argument (nCloth > Create nCloth)

### 1715_se_all_rigid_bodies: PASS

Select > All by Type > Rigid Bodies (SelectAllRigidBodies).


### 1716_ed_delete_all_particles: PASS

Edit > Delete All by Type > Particles (DeleteAllParticles).


### 1717_ed_delete_all_nparticles: PASS

Edit > Delete All by Type > nParticles (DeleteAllNParticles).


### 1718_ed_delete_all_ncloths: PASS

Edit > Delete All by Type > nCloths (DeleteAllNCloths).


- note: mel:createNCloth is not in the kit's cmds shim: run through the harness stand-in the shim's createNCloth with the MEL argument (nCloth > Create nCloth)

### 1719_ed_delete_all_nrigids: PASS

Edit > Delete All by Type > nRigids (DeleteAllNRigids).


- note: mel:createNCloth is not in the kit's cmds shim: run through the harness stand-in the shim's createNCloth with the MEL argument (nCloth > Create nCloth)

### 171_freeze_negative_scale: PASS

Modify > Freeze Transformations with Preserve Normals (makeIdentity -pn 1) on a cube scaled -1 in X: normals and winding.


### 1720_ed_delete_all_rigid_bodies: PASS

Edit > Delete All by Type > Rigid Bodies (DeleteAllRigidBodies).


### 1721_ed_delete_rigid_bodies: PASS

Edit > Delete by Type > Rigid Bodies (DeleteRigidBodies) on one of two rigid-body cubes.


### 1722_fd_rigid_interpenetration: PASS

Fields/Solvers > Set Rigid Body Interpenetration (SetRigidBodyInterpenetration) on two rigid bodies.


### 1723_fd_create_rigid_solver: PASS

Fields/Solvers > Create Rigid Body Solver (CreateRigidBodySolver: rigidSolver -create).


### 1724_np_make_collide: PASS

nParticles > Make Collide (nClothMakeCollide) on a selected cube: an nRigid and a nucleus.


### 1725_np_soft_body: PASS

nParticles > Soft Body (soft -convert, the menu's default: make soft) of a plane.


### 1726_np_emit_from_object: PASS

nParticles > Emit from Object (EmitFromObject, defaults) on a selected sphere.


### 1727_np_instancer: PASS

nParticles > Instancer (particleInstancer) of a cube on three nParticles.


### 1728_np_fill_object: LIMIT

nParticles > Fill Object (ParticleFill, defaults) of a cube.

- query out_n: Maya (1715), ours (1000)

- note: known limit: Maya's Fill Object grid / inside test (particleFill) is not documented: Maya 2027 puts 1715 nParticles in the unit cube at Resolution 10 (no regular grid: 11x12x13 = 1716, 12^3 = 1728); the kit fills a 10^3 cell-centre grid (1000 particles); nParticle1 / nucleus1 / selection match

### 1729_fx_fire: PASS

Effects > Fire (Fire, defaults) on a selected sphere: emitter, particles and fields.


### 172_freeze_group: PASS

Modify > Freeze Transformations on a moved, rotated, scaled group: the children's values and pivots.


### 173_reset_moved_pivot: PASS

Modify > Reset Transformations (makeIdentity without -apply) on a cube with a moved pivot.


### 174_align_y_mid: PASS

Align Objects y mid (align -y mid) of three cubes of different heights (combined bounding box).


### 175_align_z_max_lead: PASS

Align Objects z max to the last selected (align -z max -atl).


### 176_align_x_dist: PASS

Align Objects x dist (align -x dist): three cubes spread evenly between the outer two.


### 177_match_rotation: PASS

Match Transformations > Match Rotation (matchTransform -rot) onto a rotated locator under a rotated parent.

Issues: #338


### 178_match_scale_pivots: PASS

matchTransform -scl, then -piv (Match Pivots) onto a scaled cube with a moved pivot.

Issues: #338


### 179_search_replace_names: PASS

Modify > Search and Replace Names (searchReplaceNames pCube box all): transforms and shapes.


- note: mel:searchReplaceNames is not in the kit's cmds shim: run through the harness stand-in allset.search_replace_names (Modify > Search and Replace Names)

### 17a_auto_projection_6: PASS

UV > Automatic as the menu echoes it (polyAutoProjection, 6 planes) on all faces of a 3 x 2 x 1 box.

Issues: #488


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 17b_auto_projection_3: PASS

UV > Automatic (polyAutoProjection, 3 planes) on all faces of a 3 x 2 x 1 box.

Issues: #488


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 1800_hs_and: PASS

Hypershade > Create > Math Utilities > Comparison > And (shadingNode -asUtility and): node name, type and default values.


### 1801_hs_not: PASS

Hypershade > Create > Math Utilities > Comparison > Not (shadingNode -asUtility not): node name, type and default values.


### 1802_hs_or: PASS

Hypershade > Create > Math Utilities > Comparison > Or (shadingNode -asUtility or): node name, type and default values.


### 1803_hs_axisangletoquat: PASS

Hypershade > Create > Math Utilities > Conversion > Axis Angle To Quat (shadingNode -asUtility axisAngleToQuat): node name, type and default values.


### 1804_hs_eulertoquat: PASS

Hypershade > Create > Math Utilities > Conversion > Euler To Quat (shadingNode -asUtility eulerToQuat): node name, type and default values.


### 1805_hs_quattoaxisangle: PASS

Hypershade > Create > Math Utilities > Conversion > Quat To Axis Angle (shadingNode -asUtility quatToAxisAngle): node name, type and default values.


### 1806_hs_quattoeuler: PASS

Hypershade > Create > Math Utilities > Conversion > Quat To Euler (shadingNode -asUtility quatToEuler): node name, type and default values.


### 1807_hs_timetounitconversion: PASS

Hypershade > Create > Math Utilities > Conversion > Time To Unit Conversion (shadingNode -asUtility timeToUnitConversion): node name, type and default values.


### 1808_hs_unittotimeconversion: PASS

Hypershade > Create > Math Utilities > Conversion > Unit To Time Conversion (shadingNode -asUtility unitToTimeConversion): node name, type and default values.


### 1809_hs_anglebetween: PASS

Hypershade > Create > Math Utilities > Operation > Angle Between (shadingNode -asUtility angleBetween): node name, type and default values.


### 180_add_attr_float: PASS

Modify > Add Attribute: a keyable float with min 0, max 10, default 2.5; set, query range and default.


### 1810_hs_blendweighted: PASS

Hypershade > Create > Math Utilities > Operation > Blend Weighted (shadingNode -asUtility blendWeighted): node name, type and default values.


### 1811_hs_negate: PASS

Hypershade > Create > Math Utilities > Operation > Negate (shadingNode -asUtility negate): node name, type and default values.


### 1812_hs_quatadd: PASS

Hypershade > Create > Math Utilities > Operation > Quat Add (shadingNode -asUtility quatAdd): node name, type and default values.


### 1813_hs_quatconjugate: PASS

Hypershade > Create > Math Utilities > Operation > Quat Conjugate (shadingNode -asUtility quatConjugate): node name, type and default values.


### 1814_hs_quatinvert: PASS

Hypershade > Create > Math Utilities > Operation > Quat Invert (shadingNode -asUtility quatInvert): node name, type and default values.


### 1815_hs_quatnegate: PASS

Hypershade > Create > Math Utilities > Operation > Quat Negate (shadingNode -asUtility quatNegate): node name, type and default values.


### 1816_hs_quatnormalize: PASS

Hypershade > Create > Math Utilities > Operation > Quat Normalize (shadingNode -asUtility quatNormalize): node name, type and default values.


### 1817_hs_quatprod: PASS

Hypershade > Create > Math Utilities > Operation > Quat Prod (shadingNode -asUtility quatProd): node name, type and default values.


### 1818_hs_quatslerp: PASS

Hypershade > Create > Math Utilities > Operation > Quat Slerp (shadingNode -asUtility quatSlerp): node name, type and default values.


### 1819_hs_quatsub: PASS

Hypershade > Create > Math Utilities > Operation > Quat Sub (shadingNode -asUtility quatSub): node name, type and default values.


### 181_add_attr_int_bool: PASS

Add Attribute: integer (default 3, max 5) and boolean; set and get; the keyable list.


### 1820_hs_addmatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Add Matrix (shadingNode -asUtility addMatrix): node name, type and default values.


### 1821_hs_axisfrommatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Axis From Matrix (shadingNode -asUtility axisFromMatrix): node name, type and default values.


### 1822_hs_columnfrommatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Column From Matrix (shadingNode -asUtility columnFromMatrix): node name, type and default values.


### 1823_hs_determinant: PASS

Hypershade > Create > Math Utilities > Transformation > Determinant (shadingNode -asUtility determinant): node name, type and default values.


### 1824_hs_fourbyfourmatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Four By Four Matrix (shadingNode -asUtility fourByFourMatrix): node name, type and default values.


### 1825_hs_holdmatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Hold Matrix (shadingNode -asUtility holdMatrix): node name, type and default values.


### 1826_hs_inversematrix: PASS

Hypershade > Create > Math Utilities > Transformation > Inverse Matrix (shadingNode -asUtility inverseMatrix): node name, type and default values.


### 1827_hs_multmatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Mult Matrix (shadingNode -asUtility multMatrix): node name, type and default values.


### 1828_hs_multiplypointbymatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Multiply Point By Matrix (shadingNode -asUtility multiplyPointByMatrix): node name, type and default values.


### 1829_hs_multiplyvectorbymatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Multiply Vector By Matrix (shadingNode -asUtility multiplyVectorByMatrix): node name, type and default values.


### 182_add_attr_enum: PASS

Add Attribute: enum low:mid:high, set to 2, get as index and as string.


### 1830_hs_rotationfrommatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Rotation From Matrix (shadingNode -asUtility rotationFromMatrix): node name, type and default values.


### 1831_hs_rowfrommatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Row From Matrix (shadingNode -asUtility rowFromMatrix): node name, type and default values.


### 1832_hs_scalefrommatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Scale From Matrix (shadingNode -asUtility scaleFromMatrix): node name, type and default values.


### 1833_hs_translationfrommatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Translation From Matrix (shadingNode -asUtility translationFromMatrix): node name, type and default values.


### 1834_hs_transposematrix: PASS

Hypershade > Create > Math Utilities > Transformation > Transpose Matrix (shadingNode -asUtility transposeMatrix): node name, type and default values.


### 1835_hs_wtaddmatrix: PASS

Hypershade > Create > Math Utilities > Transformation > Weighted Add Matrix (shadingNode -asUtility wtAddMatrix): node name, type and default values.


### 1836_hs_choice: PASS

Hypershade > Create > Scalar Utilities > Choice (shadingNode -asUtility choice): node name, type and default values.


### 1837_hs_chooser: PASS

Hypershade > Create > Scalar Utilities > Chooser (shadingNode -asUtility chooser): node name, type and default values.


### 1838_hs_colorlogic: PASS

Hypershade > Create > Scalar Utilities > Color Logic (shadingNode -asUtility colorLogic): node name, type and default values.


### 1839_hs_curveinfo: PASS

Hypershade > Create > Scalar Utilities > Curve Info (shadingNode -asUtility curveInfo): node name, type and default values.


### 183_add_attr_vector: PASS

Add Attribute: a double3 vector (offset with offsetX/Y/Z children); set the parent, get a child.


### 1840_hs_floatcondition: PASS

Hypershade > Create > Scalar Utilities > Float Condition (shadingNode -asUtility floatCondition): node name, type and default values.


### 1841_hs_floatmask: PASS

Hypershade > Create > Scalar Utilities > Float Mask (shadingNode -asUtility floatMask): node name, type and default values.


### 1842_hs_framecache: PASS

Hypershade > Create > Scalar Utilities > Frame Cache (shadingNode -asUtility frameCache): node name, type and default values.


### 1843_hs_surfaceinfo: PASS

Hypershade > Create > Scalar Utilities > Surface Info (shadingNode -asUtility surfaceInfo): node name, type and default values.


### 1844_hs_colorcondition: PASS

Hypershade > Create > Color Utilities > Color Condition (shadingNode -asUtility colorCondition): node name, type and default values.


### 1845_hs_colormask: PASS

Hypershade > Create > Color Utilities > Color Mask (shadingNode -asUtility colorMask): node name, type and default values.


### 1846_hs_floatlogic: PASS

Hypershade > Create > Color Utilities > Float Logic (shadingNode -asUtility floatLogic): node name, type and default values.


### 1847_hs_premultiply: PASS

Hypershade > Create > Color Utilities > Premultiply (shadingNode -asUtility premultiply): node name, type and default values.


### 1848_hs_unpremultiply: PASS

Hypershade > Create > Color Utilities > Unpremultiply (shadingNode -asUtility unpremultiply): node name, type and default values.


### 1849_hs_surfaceluminance: PASS

Hypershade > Create > Color Utilities > Surf. Luminance (shadingNode -asUtility surfaceLuminance): node name, type and default values.


### 184_add_attr_string: PASS

Add Attribute: a string attribute (dt string), set and get.


### 1850_hs_bulge: PASS

Hypershade > Create > 2D Textures > Bulge (shadingNode -asTexture bulge): node name, type and default values.


### 1851_hs_cloth: PASS

Hypershade > Create > 2D Textures > Cloth (shadingNode -asTexture cloth): node name, type and default values.


### 1852_hs_mandelbrot: PASS

Hypershade > Create > 2D Textures > Mandelbrot (shadingNode -asTexture mandelbrot): node name, type and default values.


### 1853_hs_ocean: PASS

Hypershade > Create > 2D Textures > Ocean (shadingNode -asTexture ocean): node name, type and default values.


### 1854_hs_crater: PASS

Hypershade > Create > 3D Textures > Crater (shadingNode -asTexture crater): node name, type and default values.


### 1855_hs_snow: PASS

Hypershade > Create > 3D Textures > Snow (shadingNode -asTexture snow): node name, type and default values.


### 1856_hs_mandelbrot3d: PASS

Hypershade > Create > 3D Textures > Mandelbrot 3D (shadingNode -asTexture mandelbrot3D): node name, type and default values.


### 1857_hs_envchrome: PASS

Hypershade > Create > Environment Textures > Env Chrome (shadingNode -asTexture envChrome): node name, type and default values.


### 1858_hs_stencil: PASS

Hypershade > Create > General Utilities > Stencil (shadingNode -asUtility stencil): node name, type and default values.


### 1859_hs_projection: PASS

Hypershade > Create > General Utilities > Projection (shadingNode -asUtility projection): node name, type and default values.


### 185_nurbs_to_poly: PASS

Modify > Convert > NURBS to Polygons (nurbsToPoly -f 3 -pt 1: control points, quads) of a default NURBS sphere.

Issues: #114


### 1860_hs_arraymapper: PASS

Hypershade > Create > General Utilities > Array Mapper (shadingNode -asUtility arrayMapper): node name, type and default values.


### 1861_hs_blenddevice: PASS

Hypershade > Create > General Utilities > Blend Device (shadingNode -asUtility blendDevice): node name, type and default values.


### 1862_hs_lightinfo: PASS

Hypershade > Create > General Utilities > Light Info (shadingNode -asUtility lightInfo): node name, type and default values.


### 1863_hs_anglebetweendl: PASS

Hypershade > Create > Math Linear Utilities > Operation > Angle Between Double Linear (shadingNode -asUtility angleBetweenDL): node name, type and default values.


### 1864_hs_negatedl: PASS

Hypershade > Create > Math Linear Utilities > Operation > Negate Double Linear (shadingNode -asUtility negateDL): node name, type and default values.


### 1865_hs_axisfrommatrixdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Axis From Matrix Double Linear (shadingNode -asUtility axisFromMatrixDL): node name, type and default values.


### 1866_hs_columnfrommatrixdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Column From Matrix Double Linear (shadingNode -asUtility columnFromMatrixDL): node name, type and default values.


### 1867_hs_determinantdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Determinant Double Linear (shadingNode -asUtility determinantDL): node name, type and default values.


### 1868_hs_distancebetweendl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Distance Between Double Linear (shadingNode -asUtility distanceBetweenDL): node name, type and default values.


### 1869_hs_multiplypointbymatrixdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Multiply Point By Matrix Double Linear (shadingNode -asUtility multiplyPointByMatrixDL): node name, type and default values.


### 1870_hs_multiplyvectorbymatrixdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Multiply Vector By Matrix Double Linear (shadingNode -asUtility multiplyVectorByMatrixDL): node name, type and default values.


### 1871_hs_pointmatrixmultdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Point Matrix Multiply Double Linear (shadingNode -asUtility pointMatrixMultDL): node name, type and default values.


### 1872_hs_rowfrommatrixdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Row From Matrix Double Linear (shadingNode -asUtility rowFromMatrixDL): node name, type and default values.


### 1873_hs_scalefrommatrixdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Scale From Matrix Double Linear (shadingNode -asUtility scaleFromMatrixDL): node name, type and default values.


### 1874_hs_translationfrommatrixdl: PASS

Hypershade > Create > Math Linear Utilities > Transformation > Translation From Matrix Double Linear (shadingNode -asUtility translationFromMatrixDL): node name, type and default values.


### 1875_hs_oceanshader: PASS

Hypershade > Create > Materials > Ocean Shader (shadingNode -asShader oceanShader): node name, type and default values.


### 1876_hs_particlecloud: PASS

Hypershade > Create > Volumetric Materials > Particle Cloud (shadingNode -asShader particleCloud): node name, type and default values.


### 1877_dp_nurbs_cvs: PASS

Display > NURBS > CVs (ToggleCVs) on a selected NURBS sphere, twice.


### 1878_dp_nurbs_edit_points: PASS

Display > NURBS > Edit Points (ToggleEditPoints) on a selected NURBS sphere, twice.


### 1879_dp_nurbs_hulls: PASS

Display > NURBS > Hulls (ToggleHulls) on a selected NURBS sphere, twice.


### 1880_dp_nurbs_surface_origins: PASS

Display > NURBS > Surface Origins (ToggleSurfaceOrigin) on a selected NURBS sphere, twice.


### 1881_dp_nurbs_smoothness_hull: PASS

Display > NURBS > Hull (NURBSSmoothnessHull: displaySmoothness, menu defaults) on a NURBS sphere.


### 1882_dp_nurbs_smoothness_rough: PASS

Display > NURBS > Rough (NURBSSmoothnessRough: displaySmoothness, menu defaults) on a NURBS sphere.


### 1883_dp_nurbs_smoothness_medium: PASS

Display > NURBS > Medium (NURBSSmoothnessMedium: displaySmoothness, menu defaults) on a NURBS sphere.


### 1884_dp_nurbs_smoothness_fine: PASS

Display > NURBS > Fine (NURBSSmoothnessFine: displaySmoothness, menu defaults) on a NURBS sphere.


### 1885_dp_transform_rotate_pivots: PASS

Display > Transform Display > Rotate Pivots (ToggleRotationPivots: toggle) on a selected cube, twice.


### 1886_dp_transform_scale_pivots: PASS

Display > Transform Display > Scale Pivots (ToggleScalePivots: toggle) on a selected cube, twice.


### 1887_dp_transform_selection_handles: PASS

Display > Transform Display > Selection Handles (ToggleSelectionHandles: toggle) on a selected cube, twice.


### 1888_dp_lattice_points: PASS

Display > Animation > Lattice Points (ToggleLatticePoints: toggle) on a selected lattice.


### 1889_dp_lattice_shape: PASS

Display > Animation > Lattice Shape (ToggleLatticeShape: toggle) on a selected lattice.


### 1890_dp_poly_vertices: PASS

Display > Polygons > Vertices (ToggleVertices: setPolygonDisplaySettings) on a selected cube.


### 1891_dp_poly_border_edges: PASS

Display > Polygons > Border Edges (ToggleBorderEdges: setPolygonDisplaySettings) on a selected cube.


### 1892_dp_poly_crease_edges: PASS

Display > Polygons > Crease Edges (ToggleCreaseEdges: setPolygonDisplaySettings) on a selected cube.


### 1893_dp_poly_crease_vertices: PASS

Display > Polygons > Crease Vertices (ToggleCreaseVertices: setPolygonDisplaySettings) on a selected cube.


### 1894_dp_poly_uvs: PASS

Display > Polygons > UVs (ToggleUVs: setPolygonDisplaySettings) on a selected cube.


### 1895_dp_poly_unshared_uvs: PASS

Display > Polygons > Unshared UVs (ToggleUnsharedUVs: setPolygonDisplaySettings) on a selected cube.


### 1896_dp_poly_component_ids_vertices: PASS

Display > Polygons > Component IDs > Vertices (ToggleVertIDs: setPolygonDisplaySettings) on a selected cube.


### 1897_dp_poly_component_ids_edges: PASS

Display > Polygons > Component IDs > Edges (ToggleEdgeIDs: setPolygonDisplaySettings) on a selected cube.


### 1898_dp_poly_component_ids_faces: PASS

Display > Polygons > Component IDs > Faces (ToggleFaceIDs: setPolygonDisplaySettings) on a selected cube.


### 1899_dp_poly_tangents: PASS

Display > Polygons > Tangents (ToggleTangentDisplay: setPolygonDisplaySettings) on a selected cube.


### 18_planar_projection_y: PASS

UV > Planar along Y as the menu echoes it (polyPlanarProjection -md y, fit to bounding box) on a 3 x 2 x 1 box.

Issues: #439, #440


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 1900_dp_poly_backface_culling: PASS

Display > Polygons > Backface Culling (ToggleBackfaceGeometry: setPolygonDisplaySettings) on a selected cube.


### 1901_dp_poly_culling_options_keep_wire: PASS

Display > Polygons > Culling Options > Keep Wire (ToggleKeepWireCulling: setPolygonDisplaySettings) on a selected cube.


### 1902_dp_poly_culling_options_keep_hard_edges: PASS

Display > Polygons > Culling Options > Keep Hard Edges (ToggleKeepHardEdgeCulling: setPolygonDisplaySettings) on a selected cube.


### 1903_dp_poly_culling_options_keep_vertices: PASS

Display > Polygons > Culling Options > Keep Vertices (ToggleCullingVertices: setPolygonDisplaySettings) on a selected cube.


### 1904_dp_poly_invisible_faces: PASS

Display > Polygons > Invisible Faces (ToggleHoleFaces: setPolygonDisplaySettings) on a selected cube.


### 1905_dp_poly_custom_display: PASS

Display > Polygons > Custom Polygon Display (CustomPolygonDisplay: polysDisplaySetup 0, option-box defaults) on a selected cube.


### 1906_md_color_channel_none: PASS

Mesh Display > Color Material Channel > None (polyOptions -colorMaterialChannel none) on a selected cube.


### 1907_md_color_channel_ambient: PASS

Mesh Display > Color Material Channel > Ambient (polyOptions -colorMaterialChannel ambient) on a selected cube.


### 1908_md_color_channel_ambientdiffuse: PASS

Mesh Display > Color Material Channel > Ambient+Diffuse (polyOptions -colorMaterialChannel ambientDiffuse) on a selected cube.


### 1909_md_color_channel_diffuse: PASS

Mesh Display > Color Material Channel > Diffuse (polyOptions -colorMaterialChannel diffuse) on a selected cube.


### 190_nurbs_sphere: PASS

Create > NURBS Primitives > Sphere (sphere, menu defaults: the command's options with the menu's Y axis): CVs, degrees, spans, forms.

Issues: #11, #114


### 1910_md_color_channel_specular: PASS

Mesh Display > Color Material Channel > Specular (polyOptions -colorMaterialChannel specular) on a selected cube.


### 1911_md_color_channel_emission: PASS

Mesh Display > Color Material Channel > Emission (polyOptions -colorMaterialChannel emission) on a selected cube.


### 1912_md_material_blend_overwrite: PASS

Mesh Display > Material Blend Setting > Overwrite (polyOptions -materialBlend overwrite) on a selected cube.


### 1913_md_material_blend_add: PASS

Mesh Display > Material Blend Setting > Add (polyOptions -materialBlend add) on a selected cube.


### 1914_md_material_blend_subtract: PASS

Mesh Display > Material Blend Setting > Subtract (polyOptions -materialBlend subtract) on a selected cube.


### 1915_md_material_blend_multiply: PASS

Mesh Display > Material Blend Setting > Multiply (polyOptions -materialBlend multiply) on a selected cube.


### 1916_md_material_blend_divide: PASS

Mesh Display > Material Blend Setting > Divide (polyOptions -materialBlend divide) on a selected cube.


### 1917_md_material_blend_average: PASS

Mesh Display > Material Blend Setting > Average (polyOptions -materialBlend average) on a selected cube.


### 1918_md_material_blend_modulate2x: PASS

Mesh Display > Material Blend Setting > Modulate 2x (polyOptions -materialBlend modulate2x) on a selected cube.


### 1919_dp_pcv_exclusive: PASS

Display > Per Camera Visibility > Exclusive To Camera (perCameraVisibility -exclusive) of a cube to a camera.


### 191_nurbs_cube: PASS

Create > NURBS Primitives > Cube (nurbsCube, menu defaults: the command's options with the menu's Y axis): six patches under a group.

Issues: #11, #114


### 1920_dp_pcv_hidden: PASS

Display > Per Camera Visibility > Hidden From Camera (perCameraVisibility -hide) of a cube and a sphere.


### 1921_dp_pcv_remove_exclusive: PASS

Display > Per Camera Visibility > Remove From Exclusive (perCameraVisibility -exclusive -remove).


### 1922_dp_pcv_remove_hidden: PASS

Display > Per Camera Visibility > Remove From Hidden (perCameraVisibility -hide -remove).


### 1923_dp_pcv_remove_all_for_camera: PASS

Display > Per Camera Visibility > Remove All For Camera (perCameraVisibility -removeCamera).


### 1924_dp_pcv_remove_all: PASS

Display > Per Camera Visibility > Remove All (perCameraVisibility -removeAll).


### 1925_ed_delete_all_expressions: PASS

Edit > Delete All by Type > Non-particle Expressions (DeleteAllExpressions: delete -all -expressions).


### 1926_ed_delete_expressions: PASS

Edit > Delete by Type > Non-particle Expressions (DeleteExpressions) of the selected cube only.


### 1927_ed_delete_all_controllers: PASS

Edit > Delete All by Type > Controllers (DeleteAllControllers) after tagging two cubes as controllers.


### 1928_ed_delete_all_rigid_constraints: PASS

Edit > Delete All by Type > Rigid Constraints (DeleteAllRigidConstraints) after a pin constraint.


### 1929_se_all_rigid_constraints: PASS

Select > All by Type > Rigid Constraints (SelectAllRigidConstraints) after a pin constraint.


### 192_nurbs_cylinder: PASS

Create > NURBS Primitives > Cylinder (cylinder, menu defaults: the command's options with the menu's Y axis: no caps).

Issues: #11, #114


### 1930_ed_delete_all_sculpt_objects: PASS

Edit > Delete All by Type > Sculpt Objects (DeleteAllSculptObjects) after a sculpt deformer on a sphere.


### 1931_se_all_sculpt_objects: PASS

Select > All by Type > Sculpt Objects (SelectAllSculptObjects) after a sculpt deformer on a sphere.


### 1932_ed_delete_all_fluids: PASS

Edit > Delete All by Type > Fluids (DeleteAllFluids) after a 3D fluid container.


### 1933_se_all_fluids: PASS

Select > All by Type > Fluids (SelectAllFluids) after a 3D fluid container.


### 1934_se_all_assets: PASS

Select > All by Type > Assets (SelectAllAssets) after an asset container holding a sphere.


### 1935_se_all_follicles: PASS

Select > All by Type > Follicles (SelectAllFollicles) with two follicles.


### 1936_se_all_brushes: PASS

Select > All by Type > Brushes (SelectAllBrushes) with two Paint Effects brush nodes.


### 1937_cr_partition: PASS

Create > Sets > Partition (CreatePartition, defaults: an empty partition).


### 1938_cr_construction_plane: PASS

Create > Construction Plane (CreateConstructionPlane, defaults).


### 1939_cr_volume_sphere: PASS

Create > Volume Primitives > Sphere (CreateVolumeSphere: createImplicitVolume sphere).


### 193_nurbs_cone: PASS

Create > NURBS Primitives > Cone (cone, menu defaults: the command's options with the menu's Y axis).

Issues: #11, #114


### 1940_cr_volume_cube: PASS

Create > Volume Primitives > Cube (CreateVolumeCube: createImplicitVolume cube).


### 1941_cr_volume_cone: PASS

Create > Volume Primitives > Cone (CreateVolumeCone: createImplicitVolume cone).


### 1942_cr_volume_light: PASS

Create > Lights > Volume Light (CreateVolumeLight, defaults).


### 1943_hs_ambient_light: PASS

Hypershade > Create > Lights > Ambient Light (shadingNode -asLight ambientLight).


- note: ls -sl: Maya ['ambientLightShape1'], ours ['ambientLight1']

### 1944_df_display_intermediate: PASS

Deform > Display Intermediate Objects (DisplayIntermediateObjects) on a cube with a bend deformer.


### 1945_df_add_tweak: PASS

Deform > Add Tweak (AddTweak: deformableShape -createTweakNode) on a selected cube.


### 1946_df_wire_parent_base: PASS

Deform > Wire > Parent Base Wire (ParentBaseWire, defaults: group the wire and its base) of a selected wire curve.


### 1947_df_wire_show_base: PASS

Deform > Wire > Show Base Wire (ShowBaseWire) of a selected wire curve.


### 1948_df_bake_topology_to_targets: PASS

Deform > Blend Shape > Bake Topology To Targets (bakePartialHistory -prePostDeformers) after smoothing the base.


### 1949_me_assign_invisible_faces: PASS

Edit Mesh > Assign Invisible Faces (PolyAssignSubdivHole: polyHole -assignHole 1) on one face of a cube.


### 194_nurbs_plane: PASS

Create > NURBS Primitives > Plane (nurbsPlane, menu defaults: the command's options with the menu's Y axis).

Issues: #11, #114


### 1950_me_toggle_proxy_display: PASS

Mesh > Smooth Proxy > Toggle Proxy Display (ToggleProxyDisplay: smoothingDisplayToggle 1) on a smooth proxy.


- note: ls -sl: Maya ['box1', 'box1.f[0:23]'], ours ['box1']

### 1951_me_both_proxy_subdiv: PASS

Mesh > Smooth Proxy > Both Proxy and Subdiv Display (BothProxySubdivDisplay) after Toggle Proxy Display.


- note: ls -sl: Maya ['box1', 'box1.f[0:23]'], ours ['box1']

### 1952_ky_select_time_warp: PASS

Key > Scene Time Warp > Select Scene Time Warp (SelectTimeWarp) after adding one.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1953_ky_enable_time_warp: PASS

Key > Scene Time Warp > Enable Scene Time Warp (EnableTimeWarp) toggled off after adding one.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1954_ge_add_delete_time_warp: PASS

Graph Editor > Edit > Scene Time Warp > Add / Delete Scene Time Warp (AddTimeWarp, DeleteTimeWarp).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1955_sk_ik_handle_snap: PASS

Skeleton > Enable IK Handle Snap (ToggleIKHandleSnap: ikSystem -snap) toggled off, then on again.


### 1956_vi_animated_sweep: PASS

Visualize > Create Animated Sweep (AnimationSweep: performAnimSweep, defaults) of a keyed curve.


- note: crv.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1957_cn_modify_constrained_axis: PASS

Constrain > Modify Constrained Axis (ModifyConstraintAxis, defaults: skip none) on a point constraint that skipped X.


### 1958_li_favorite_blinn: PASS

Lighting/Shading > Assign Favorite Material > Blinn (createAndAssignShader blinn) on a selected cube.


### 1959_li_favorite_lambert: PASS

Lighting/Shading > Assign Favorite Material > Lambert (createAndAssignShader lambert) on a selected cube.


### 195_nurbs_torus: PASS

Create > NURBS Primitives > Torus (torus, menu defaults: the command's options with the menu's Y axis).

Issues: #11, #114


### 1960_li_favorite_phong: PASS

Lighting/Shading > Assign Favorite Material > Phong (createAndAssignShader phong) on a selected cube.


### 1961_li_favorite_phonge: PASS

Lighting/Shading > Assign Favorite Material > Phong E (createAndAssignShader phongE) on a selected cube.


### 1962_li_favorite_rampshader: PASS

Lighting/Shading > Assign Favorite Material > Ramp Shader (createAndAssignShader rampShader) on a selected cube.


### 1963_li_favorite_surfaceshader: PASS

Lighting/Shading > Assign Favorite Material > Surface Shader (createAndAssignShader surfaceShader) on a selected cube.


### 1964_li_favorite_usebackground: PASS

Lighting/Shading > Assign Favorite Material > Use Background (createAndAssignShader useBackground) on a selected cube.


### 1965_li_favorite_standardsurface: PASS

Lighting/Shading > Assign Favorite Material > Standard Surface (createAndAssignShader standardSurface) on a selected cube.


### 1966_li_favorite_layeredshader: PASS

Lighting/Shading > Assign Favorite Material > Layered Shader (createAndAssignShader layeredShader) on a selected cube.


### 1967_li_favorite_openpbrsurface: PASS

Lighting/Shading > Assign Favorite Material > OpenPBR Surface (createAndAssignShader openPBRSurface) on a selected cube.


### 1968_li_existing_lambert1: PASS

Lighting/Shading > Assign Existing Material > lambert1 (hyperShade -assign lambert1) on a cube that had a blinn.


### 1969_li_existing_standard_surface1: PASS

Lighting/Shading > Assign Existing Material > standardSurface1 (hyperShade -assign standardSurface1) on a cube.


### 196_nurbs_circle: PASS

Create > NURBS Primitives > Circle (circle, menu defaults: the command's options with the menu's Y axis): 8 periodic cubic spans.

Issues: #11, #114


### 1970_hs_delete_all_sg_materials: PASS

Hypershade > Edit > Delete All by Type > Shading Groups and Materials (DeleteAllShadingGroupsAndMaterials) with two blinns.


- note: mel:DeleteAllShadingGroupsAndMaterials is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Shading Groups and Materials menu operator (runtime command DeleteAllShadingGroupsAndMaterials)

### 1971_li_select_lights_illuminating: PASS

Lighting/Shading > Select Lights Illuminating Object (SelectLightsIlluminatingObject) with lamp1 unlinked from the cube.


### 1972_li_select_lights_shadowing: PASS

Lighting/Shading > Select Lights Shadowing Object (SelectLightsShadowingObject) with lamp2's shadow link broken.


### 1973_se_convert_vertex_faces: PASS

Select > Convert Selection > To Vertex Faces (ConvertSelectionToVertexFaces: PolySelectConvert 5) of a cube vertex.


### 1974_uv_convert_contained_edges: PASS

UV Editor > Select > Convert Selection > To Contained Edges (ConvertSelectionToContainedEdges: PolySelectConvert 20) of four cube vertices.


- note: mel:ConvertSelectionToContainedEdges is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Contained Edges menu operator (runtime command ConvertSelectionToContainedEdges)

### 1975_uv_convert_contained_faces: PASS

UV Editor > Select > Convert Selection > To Contained Faces (ConvertSelectionToContainedFaces: PolySelectConvert 10) of six cube vertices.


- note: mel:ConvertSelectionToContainedFaces is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Contained Faces menu operator (runtime command ConvertSelectionToContainedFaces)

### 1976_uv_back_facing: PASS

UV Editor > Select > Back-Facing (SelectUVBackFacingComponents) on all UVs of an auto-projected sphere.


### 1977_uv_front_facing: PASS

UV Editor > Select > Front-Facing (SelectUVFrontFacingComponents) on all UVs of an auto-projected sphere.


### 1978_uv_overlapping: PASS

UV Editor > Select > Overlapping (SelectUVOverlappingComponents) on all UVs of an auto-projected sphere.


### 1979_uv_non_overlapping: PASS

UV Editor > Select > Non-Overlapping (SelectUVNonOverlappingComponents) on all UVs of an auto-projected sphere.


### 197_nurbs_square: PASS

Create > NURBS Primitives > Square (nurbsSquare, menu defaults: the command's options with the menu's Y axis): four linear curves under a group.

Issues: #11, #114


### 1980_uv_orient_shells: PASS

UV Editor > Modify > Orient Shells (UVOrientShells) on all UVs of an auto-projected sphere.


### 1981_uv_randomize_shells: LIMIT

UV Editor > Modify > Randomize Shells (RandomizeShells) on all UVs of an auto-projected sphere.

- query out_uv: Maya ((0.2587, 0.1166), (0.841, -0.0174), (0.1074, 0.3355)), ours ((0.329, 0.1863), (0.7513, -0.0716), (0.1697, 0.3712))

- note: known limit: Maya's random numbers: Randomize Shells moves each shell by a random offset (history polyTweakUV1 and the untouched UV count match; the kit's generator is not Maya's)

### 1982_mo_snap_snappointtopoint: PASS

Modify > Snap Align Objects > Point to Point (SnapPointToPoint) with the points picked in order.


### 1983_mo_snap_snap2pointsto2points: PASS

Modify > Snap Align Objects > 2 Points to 2 Points (Snap2PointsTo2Points) with the points picked in order.


### 1984_mo_snap_snap3pointsto3points: PASS

Modify > Snap Align Objects > 3 Points to 3 Points (Snap3PointsTo3Points) with the points picked in order.


### 198_curve_cv: PASS

CV Curve (curve -d 3 -p ...) with five points: CVs, knots spans.

Issues: #114, #208


### 199_curve_ep: PASS

EP Curve (curve -ep ... -d 3) through four points: the CVs Maya solves for.

Issues: #114, #208


### 19_keyframes: PASS

setKeyframe translateY / translateZ / rotateY at frames 1 and 24, keyframe -q, then currentTime + getAttr.


- note: pCube1.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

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


### 200_curve_linear: PASS

Linear curve (curve -d 1 -n path) through four points: the CVs.

Issues: #114


### 2010_mo_evaluate_snapshots: PASS

Modify > Evaluate Nodes > Snapshots off (DisableSnapshots), then on again (EnableSnapshots): node state.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2011_mo_evaluate_fluids: PASS

Modify > Evaluate Nodes > Fluids off (DisableFluids), then on again (EnableFluids): node state.


### 2013_mo_position_along_curve: PASS

Modify > Snap Align Objects > Position Along Curve (PositionAlongCurve, defaults) of three cubes on a curve.


### 2014_df_hide_intermediate: PASS

Deform > Hide Intermediate Objects (HideIntermediateObjects) after Display Intermediate Objects.


### 2015_df_prune_sculpt: LIMIT

Deform > Prune Membership > Sculpt (sculpt -e -prune) on a sphere's sculpt deformer.

- ballShape: 41 of 42 vertices differ (max 5.125 cm)
-   vertex 19: Maya (3.5, 0, 0), ours (-1.625, 1.502e-23, -1.99e-16)
-   vertex 11: Maya (2.7, -1.6, 0), ours (-1.425, -0.8227, -6.211e-08)
-   vertex 27: Maya (2.7, 1.6, 0), ours (-1.425, 0.8227, 6.211e-08)
-   vertex 18: Maya (2.0933, 0, -1.91), ours (-1.1813, 8.918e-08, -1.1813)
-   vertex 20: Maya (2.0933, 0, 1.91), ours (-1.1813, -8.918e-08, 1.1813)
-   vertex 12: Maya (1.8897, -1.2407, 1.5195), ours (-1.0325, -0.8431, 1.0325)
-   vertex 26: Maya (1.8897, 1.2407, -1.5195), ours (-1.0325, 0.8431, -1.0325)
-   vertex 10: Maya (1.8897, -1.2407, -1.5195), ours (-1.0325, -0.8431, -1.0325)
-   ... 33 more

- note: known limit: Maya's Sculpt stretch mapping is not identified (473 LIMIT, probes/p54, p60, a62, a63): Maya puts every point at radius + maxDisplacement (3.5 cm) from the sculptor, vertex 19 (-1, 0, 0) -> (3.5, 0, 0). Prune keeps all 42 weight-1 points like Maya (every point moves in Maya's result); names, sculptor and stretch origin match

### 2016_df_prune_wire: PASS

Deform > Prune Membership > Wire (wire -e -prune) on a plane deformed by a wire.


### 2017_df_mirror_deformer_weights: PASS

Deform > Mirror Deformer Weights (copyDeformerWeights -mirrorMode YZ) of a cluster painted on -X.


### 2018_df_export_import_weights: PASS

Deform > Export Weights / Import Weights (deformerWeights -export / -im) of a cluster, weights flooded in between.


### 2019_df_reset_target_delta: PASS

Shape Editor > Shapes > Reset (blendShape -resetTargetDelta) of a blend shape target at weight 1.


### 201_circle_options: PASS

circle -nr 0 1 0 -r 2 -s 12 -c 1 0 0: a ground circle, 12 sections, centre offset.

Issues: #11, #114


### 2020_se_mask_vertex: PASS

Select > Components > Vertex (SelectVertexMask) on a selected cube: hilite and component mask.


### 2021_se_mask_edge: PASS

Select > Components > Edge (SelectEdgeMask) on a selected cube: hilite and component mask.


### 2022_se_mask_face: PASS

Select > Components > Face (SelectFacetMask) on a selected cube: hilite and component mask.


### 2023_se_mask_uv: PASS

Select > Components > UV (SelectUVMask) on a selected cube: hilite and component mask.


### 2024_se_mask_uv_shell: PASS

Select > Components > UV Shell (SelectMeshUVShell) on a selected cube: hilite and component mask.


### 2025_se_mask_multi_component: PASS

Select > Components > Multi-Component (SelectMultiComponentMask) on a selected cube: hilite and component mask.


### 2026_se_object_component: PASS

Select > Object/Component (SelectToggleMode) on a selected cube, twice.


### 2028_se_quick_select_set: PASS

Select > Quick Select Sets / Trax Editor > Create > Quick Select Set (sets -text gCharacterSet), then selecting it.


### 2029_uv_select_all: PASS

UV Editor > Select > All (select -r <mesh>.map[*]) after picking three UVs.


### 202_text_curves: PASS

Create > Type curves (textCurves -t Hi, default font): the number of curve shapes and the top node name.

Issues: #258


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

### 2034_ge_select_curve_nodes: PASS

Graph Editor > Edit > Select Curve Nodes (select the animCurves of the keyed object).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2035_vi_bm_next_bookmark: PASS

Visualize > Time Slider Bookmarks > Next Bookmark (NextTimeSliderBookmark) from frame 25 with bookmarks 10-20 and 40-60.


### 2036_vi_bm_previous_bookmark: PASS

Visualize > Time Slider Bookmarks > Previous Bookmark (PreviousTimeSliderBookmark) from frame 50 with bookmarks 10-20 and 40-60.


### 2037_vi_bm_frame_bookmark: PASS

Visualize > Time Slider Bookmarks > Frame Bookmark (FrameTimeSliderBookmark) from frame 45 with bookmarks 10-20 and 40-60.


### 2038_vi_bm_frame_next_bookmark: PASS

Visualize > Time Slider Bookmarks > Frame Next Bookmark (FrameNextTimeSliderBookmark) from frame 15 with bookmarks 10-20 and 40-60.


### 2039_vi_bm_frame_previous_bookmark: PASS

Visualize > Time Slider Bookmarks > Frame Previous Bookmark (FramePreviousTimeSliderBookmark) from frame 50 with bookmarks 10-20 and 40-60.


### 203_lights_default: PASS

Create > Lights (point, spot, directional, ambient, area) with defaults: names, intensity, colour.

Issues: #433, #479, #481


- note: ls -sl: Maya ['areaLightShape1'], ours ['areaLight1']

### 2040_vi_bm_quick_create: PASS

Visualize > Time Slider Bookmarks > Create (QuickCreateTimeSliderBookmark) over the playback range 5-15.


### 2043_tx_duplicate: PASS

Trax Editor > Edit > Duplicate (clip -copy, clip -paste at frame 30) of the only clip.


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


### 204_lights_options: PASS

pointLight -i 2 -rgb 1 0.5 0.25 -n key; spotLight -ca 60 -p 5 -dro 2: attributes.

Issues: #433, #481


### 2050_dp_hud_camera_names: PASS

Display > Heads Up Display > Camera Names (ToggleCameraNames), twice: the HUD option variables that change.


### 2051_dp_hud_current_frame: PASS

Display > Heads Up Display > Current Frame (ToggleCurrentFrame), twice: the HUD option variables that change.


### 2052_dp_hud_focal_length: PASS

Display > Heads Up Display > Focal Length (ToggleFocalLength), twice: the HUD option variables that change.


### 2053_dp_hud_frame_rate: PASS

Display > Heads Up Display > Frame Rate (ToggleFrameRate), twice: the HUD option variables that change.


### 2054_dp_hud_object_details: PASS

Display > Heads Up Display > Object Details (ToggleObjectDetails), twice: the HUD option variables that change.


### 2055_dp_hud_poly_count: PASS

Display > Heads Up Display > Poly Count (TogglePolyCount), twice: the HUD option variables that change.


### 2056_dp_hud_scene_timecode: PASS

Display > Heads Up Display > Scene Timecode (ToggleSceneTimecode), twice: the HUD option variables that change.


### 2057_dp_hud_select_details: PASS

Display > Heads Up Display > Select Details (ToggleSelectDetails), twice: the HUD option variables that change.


### 2058_dp_hud_view_axis: PASS

Display > Heads Up Display > View Axis (ToggleViewAxis), twice: the HUD option variables that change.


### 2059_dp_hud_viewcube: PASS

Display > Heads Up Display > ViewCube (ToggleViewCube), twice: the HUD option variables that change.


### 205_camera_aim: PASS

Create > Cameras > Camera and Aim (CreateCameraAim): the group, the aim locator and the camera's rotation after the aim moves.

Issues: #299, #468


- note: mel:CreateCameraAim is not in the kit's cmds shim: run through the harness stand-in allset.create CAMERA_AIM (Create > Cameras > Camera and Aim)

### 2060_dp_hud_in_view_messages: PASS

Display > Heads Up Display > In-view Messages (ToggleInViewMessage), twice: the HUD option variables that change.


### 2061_dp_hud_in_view_editors: PASS

Display > Heads Up Display > In-View Editors (ToggleInViewEditor), twice: the HUD option variables that change.


### 2062_ca_abc_export_all: PASS

Cache > Alembic Cache > Export All to Alembic (AbcExport -frameRange 1 10, all roots), then imported into a new scene.


### 2063_ca_abc_export_selection: PASS

Cache > Alembic Cache > Export Selection to Alembic (AbcExport -sl) of the sphere, then imported into a new scene.


### 2064_ca_abc_import: PASS

Cache > Alembic Cache > Import Alembic (AbcImport -mode import) into a scene that has a cone.


### 2065_ca_abc_open: PASS

Cache > Alembic Cache > Open Alembic (AbcImport -mode open): a new scene with the file's objects only.


### 2066_ky_select_character_node: PASS

Key / Control > Select Character Set Node (select the character set) after clearing the selection.


### 2067_ky_select_character_members: PASS

Key / Control > Select Character Set Members (select the set's member objects).


- note: not compared (scenario header): selection

### 2068_sh_duplicate_target: PASS

Shape Editor > Shapes > Duplicate Target (blendShape -duplicateTarget) of target 0.


### 2069_ov13_bevel_segments3: PASS

Edit Mesh > Bevel (polyBevel3 -segments 3 -fraction 0.3) on one cube edge.


### 206_camera_aim_up: PASS

Create > Cameras > Camera, Aim and Up (CreateCameraAimUp): nodes and the camera's rotation after moving the up locator.

Issues: #299, #468


- note: mel:CreateCameraAimUp is not in the kit's cmds shim: run through the harness stand-in allset.create CAMERA_AIM_UP (Create > Cameras > Camera, Aim and Up)

### 2070_ov13_bevel_chamfer_off: PASS

Edit Mesh > Bevel (polyBevel3 -chamfer 0 -segments 2) on one cube edge.


### 2071_ov13_bevel_depth_half: LIMIT

Edit Mesh > Bevel (polyBevel3 -segments 3 -depth 0.5) on two cube edges.

- boxShape: same edges, different edge ids (3 of 30 edges)

- note: known limit: Maya's bevel edge numbering: the same 30 edges, three of the new ones (8 4), (12 16), (19 13) at ids 11-13 come in another order in the kit's bevel_numbering (ours (16 12), (13 19), (4 8)); -depth only moves points (the kit's order is the same at depth 1, 0.5, -0.5), the order comes from Maya's internal edge creation walk for two parallel beveled edges, not identified from this one sample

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

### 2077_ov13_extrude_vertex: LIMIT

Edit Mesh > Extrude (polyExtrudeVertex -width 0.5 -length 1 -divisions 2) on a plane vertex.

- plShape: same shape, different vertex order (4 of 33 vertices; Maya->ours 29->30, 30->29, 31->32, 32->31)
- plShape: same faces, different face ids (18 of 24 faces; Maya->ours 5->17, 6->23, 7->5, 8->6, 9->21, 10->19, 11->7, 12->8, 13->9, 14->10, 15->11, 17->12, 18->22, 19->15, 20->18, 21->13, 22)
- plShape: same edges, different edge ids (17 of 56 edges)

- note: ls -sl: Maya ['pl', 'pl.vtx[12]', 'pl.vtx[25:32]'], ours ['pl']
- note: known limit: Maya's polyExtrudeVertex -divisions 2 ids on an inner vertex: same shape and faces, but Maya numbers the upper ring 29-32 (-x, +z, +x, -z) where the kit has (+z, -x, -z, +x), keeps the four cap triangles in the old face slots 5 6 9 10 and appends the side faces interleaved with the split neighbours; the kit's id rule (33_extrude_vertex, divisions 1 on a cube corner) is not Maya's walk for more divisions, which one sample doesn't pin down

### 2078_ov13_insert_loop_weight: PASS

Mesh Tools > Insert Edge Loop (polySplitRing -weight 0.25) on a cube edge ring.


- note: ls -sl: Maya ['box', 'box.e[0]'], ours ['box']

### 2079_ov13_insert_loop_multi: PASS

Mesh Tools > Insert Edge Loop (Multiple edge loops: polySplitRing -splitType 2 -divisions 3).


- note: ls -sl: Maya ['box', 'box.e[0]'], ours ['box']

### 207_empty_group: PASS

Create > Empty Group (group -em) twice, one named: names, pivots, no children.


### 2080_ov13_insert_loop_abs: PASS

Mesh Tools > Insert Edge Loop (absolute distance: polySplitRing -splitType 0 -weight 0.2 -direction 1).


- note: ls -sl: Maya ['box', 'box.e[0]'], ours ['box']

### 2081_ov13_poke_offset: PASS

Edit Mesh > Poke (polyPoke -localTranslateZ 0.5) on the top face.


- note: ls -sl: Maya ['box', 'box.f[1]', 'box.f[6:8]'], ours ['box']

### 2082_ov13_wedge_90_4: LIMIT

Edit Mesh > Wedge (polyWedgeFace -wedgeAngle 90 -divisions 4) of the top face around one of its edges.

- boxShape: same edges, different edge ids (12 of 32 edges)

- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']
- note: known limit: Maya's polyWedgeFace edge numbering depends on which edge of the face is the hinge: with -edge 2 (49_wedge, passes) Maya lists arc chain, arc chain, connectors, radials; with -edge 1 the first radial fan comes right after the first arc chain (ids 16-19: 3-8 .. 3-11). Same 32 edges and faces; two samples give no rule for the walk order

### 2083_ov13_merge_threshold: PASS

Edit Mesh > Merge (polyMergeVertex -distance 0.6) on a plane's vertices (1.0 apart: none, then all within the threshold).


- note: ls -sl: Maya ['pl', 'pl.vtx[0:24]'], ours ['pl']

### 2084_ov13_extract_no_separate: PASS

Mesh > Extract (polyChipOff -duplicate 0 -keepFacesTogether 1 -ltz 0.3) without separating.


- note: ls -sl: Maya ['box', 'box.f[1:2]'], ours ['box']

### 2085_ov13_duplicate_face_offset: PASS

Edit Mesh > Duplicate (polyChipOff -duplicate 1 -ltz 0.5) of the top face.


- note: ls -sl: Maya ['box', 'box.f[6]'], ours ['box']

### 2086_ov13_quadrangulate_angle: PASS

Mesh > Quadrangulate (polyQuad -angle 10) of a triangulated cube.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 2087_ov13_add_divisions_tri: PASS

Edit Mesh > Add Divisions (polySubdivideFacet -divisions 2 -mode 1: triangles) on a cube face.


- note: ls -sl: Maya ['box', 'box.f[1:12]'], ours ['box']

### 2088_ov13_add_divisions_uv: PASS

Edit Mesh > Add Divisions (polySubdivideFacet -divisionsU 2 -divisionsV 3, linear) on a cube face.


- note: ls -sl: Maya ['box', 'box.f[1]', 'box.f[6:10]'], ours ['box']

### 2089_ov13_soften_30: PASS

Mesh Display > Soften/Harden Edges (polySoftEdge -angle 30) on a 8x6 sphere: face-corner normals.


- note: ls -sl: Maya ['ball', 'ball.e[*]'], ours ['ball']

### 208_camera_options: PASS

camera -fl 50 -hfa 1.417 -vfa 0.945 -ncp 1 -fcp 1000 (35 mm full aperture style).

Issues: #468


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


### 2094_ov13_bridge_taper: LIMIT

Edit Mesh > Bridge (polyBridgeEdge -divisions 3 -taper 0.5) between two cube-face border loops.

- mShape: 6 of 20 vertices differ (max 1.061 cm)
-   vertex 17: Maya (0.25, 2.25, -0.25), ours (-0.5, 2.25, 0.5)
-   vertex 19: Maya (-0.25, 2.25, 0.25), ours (0.5, 2.25, -0.5)
-   vertex 13: Maya (1.49e-08, 1.5, -1.49e-08), ours (-0.5, 1.5, 0.5)
-   vertex 15: Maya (-1.49e-08, 1.5, 1.49e-08), ours (0.5, 1.5, -0.5)
-   vertex 9: Maya (-0.25, 0.75, 0.25), ours (-0.5, 0.75, 0.5)
-   vertex 11: Maya (0.25, 0.75, -0.25), ours (0.5, 0.75, -0.5)

- note: ls -sl: Maya ['m', 'm.e[0:7]'], ours ['m']
- note: known limit: Maya's taper on a linear bridge (curveType 0): on this 4-vertex loop only two opposite loop vertices move (ring 1 / 2 / 3: vertices 9 and 11 at 0.5 / 0 / 0.5 of their offset from the centre, 8 and 10 stay), i.e. a one-axis scale across the loop's first-vertex diagonal or a scale of alternate vertices; one sample can't tell them apart (the kit's taper model, fitted to the curveType 1 / 2 sweeps 1043-1052, is an isotropic ring scale and leaves linear bridges untapered)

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

### 20a_joint_chain: PASS

joint -p at three positions (a chain, nothing selected first): names, world positions, orientations.


### 20b_joint_orient: PASS

joint chain then joint -e -oj xyz -sao yup -ch -zso (Orient Joint): joint orients and world positions.


### 2100_ov13_conform_normals: PASS

Mesh Display > Conform (polyNormal -normalMode 2) after reversing two faces.


- note: ls -sl: Maya ['box', 'box.f[0:1]'], ours ['box']

### 2101_ov13_collapse_edges: PASS

Edit Mesh > Collapse (polyCollapseEdge) of two cube edges.


### 2102_ov13_delete_edge_vertices: PASS

Edit Mesh > Delete Edge/Vertex (polyDelEdge -cleanVertices 1) on a plane's inner edge loop.


- note: ls -sl: Maya ['pl', 'pl.e[1]', 'pl.e[10]', 'pl.e[19]', 'pl.e[28]'], ours ['pl']

### 2103_ov13_flip_edge: PASS

Edit Mesh > Flip (polyFlipEdge) of a triangulated plane's diagonal.


### 2104_ov13_spin_edge_back: PASS

Edit Mesh > Spin Edge Backward (polySpinEdge -offset -1) of a plane's inner edge.


- note: ls -sl: Maya ['pl', 'pl.e[5]'], ours ['pl']

### 2105_ov13_separate_extract_offset: PASS

Mesh > Extract (polyChipOff -keepFacesTogether 0, separate) of two faces of a cube.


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

### 210_setkey_multi_attrs: PASS

setKeyframe on several attributes at once (-at tx ry sz) at 1 and 10 after setAttr; evaluated at frame 5.

Issues: #37


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2110_ov13_cylindrical_cyl: PASS

UV > Cylindrical (polyCylindricalProjection) on a cylinder.


- note: ls -sl: Maya ['cyl', 'cyl.f[0:7]'], ours ['cyl']

### 2111_ov13_orient_yzx_zup: PASS

Skeleton > Orient Joint (joint -e -oj yzx -sao zup -ch) of a three-joint chain.


### 2112_ov13_orient_none: PASS

Skeleton > Orient Joint (Orient to World: joint -e -oj none -ch) of a three-joint chain.


### 2113_ov13_ik_sc_solver: PASS

Skeleton > Create IK Handle (ikHandle -solver ikSCsolver) on a three-joint chain, handle moved.


### 2114_ov13_mirror_joint_xy_search: PASS

Skeleton > Mirror Skeleton (mirrorJoint -mirrorXY -mirrorBehavior -searchReplace L_ R_).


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


### 211_keyframe_query: PASS

keyframe -q with -time ranges, -index, -keyframeCount, -eval at an in-between frame.


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2120_ov13_copy_skin_closest_comp: PASS

Skin > Copy Skin Weights (copySkinWeights -noMirror -surfaceAssociation closestComponent) between two bound cylinders.


### 2121_ov13_cluster_relative: PASS

Deform > Cluster (cluster -relative) on a parented cube, parent then moved.


### 2122_ov13_lattice_345: LIMIT

Deform > Lattice (lattice -divisions 3 4 5 -ldv 3 3 3 -objectCentered) of a cube, one point moved.

- boxShape: 1 of 42 vertices differ (max 0.0625 cm)
-   vertex 16: Maya (0.25, 2, 0), ours (0.1875, 2, 1.51e-07)

- note: known limit: Maya's lattice -ldivisions (local divisions 3 3 3 on a 3 x 4 x 5 lattice) is not modelled: the kit's ffd is the global Bernstein sum (right for the default ldv 2 2 2, every other lattice row passes); here the vertex at the moved point [1][3][2]'s rest place follows 0.25 of the move in Maya, 0.1875 = 0.5 x 1 x 0.375 (degree 4 in U) in the kit; one sample doesn't fix Maya's local basis (0.5 x 1 x 0.5 or 2/3 x 1 x 0.375 both fit)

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


### 212_cutkey_range: PASS

cutKey -time 5:15 on five translateX keys: the remaining keys and the curve between them.

Issues: #467


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2130_ov13_wire_dropoff3: PASS

Deform > Wire (wire -dropoffDistance 0 3) on a plane, curve CV moved.


### 2131_ov13_delta_mush_20: PASS

Deform > Delta Mush (deltaMush -smoothingIterations 20 -smoothingStep 0.8) on a bent cylinder.


### 2132_ov13_sculpt_stretch: LIMIT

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

- note: known limit: Maya's Sculpt stretch mapping is not identified (probes/p54, p60, a62, a63, see 473_mn_sculpt): here too every one of the 86 sphere points lands at exactly radius + maxDisplacement (1.5) from the moved sculptor's centre, even points on the far side (vertex 29 (-0.92, -0.38, 0) -> (1.06, -1.39, 0)); no ray / sphere-intersection model fits the x part

### 2133_ov13_blendshape_world: PASS

Deform > Blend Shape (blendShape -origin world) with a moved target at weight 1.


### 2134_ov13_tension_default: PASS

Deform > Tension (tension -smoothingIterations 5) on a skinned bent cylinder.


### 2135_ov13_parent_mo_skip: PASS

Constrain > Parent (parentConstraint -mo -skipRotate x y) then the target moved and rotated.


### 2136_ov13_point_two_offset: PASS

Constrain > Point (pointConstraint -offset 1 0 0, two targets, weight 0.25 on the second).


### 2137_ov13_orient_offset: PASS

Constrain > Orient (orientConstraint -offset 0 45 0) to a rotated locator.


### 2138_ov13_aim_objrot_up: PASS

Constrain > Aim (aimConstraint -aimVector 0 1 0 -upVector 1 0 0 -worldUpType objectrotation -wuo t2).


### 2139_ov13_aim_vector_up: PASS

Constrain > Aim (aimConstraint -worldUpType vector -worldUpVector 1 0 0).


### 213_scalekey: PASS

scaleKey -ts 2 -tp 1 -vs 0.5 -vp 0 on translateX keys 1/10/20.


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2140_ov13_scale_mo_skipz: PASS

Constrain > Scale (scaleConstraint -mo -skip z) to a scaled locator.


### 2141_ov13_normal_aim_z: PASS

Constrain > Normal (normalConstraint -aimVector 0 0 1 -upVector 0 1 0) to a sphere.


### 2142_ov13_tangent_aim_y: PASS

Constrain > Tangent (tangentConstraint -aimVector 0 1 0) to a curve, with a geometry constraint.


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

### 214_breakdown_key: PASS

setKeyframe -breakdown at 10 between keys at 1 and 20: keyframe -q -breakdown.

Issues: #496


- note: pCube1.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 215_infinity_cycle: PASS

setInfinity -pri cycle -poi cycle on translateX keys 1/10/20: values outside the key range.

Issues: #472


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 216_infinity_linear: PASS

setInfinity linear on default-tangent keys 1/10/20 (auto tangents: flat ends?).

Issues: #472


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 217_infinity_linear_spline: PASS

setInfinity linear on keys with spline tangents (sloped ends): the end slopes continue.

Issues: #472


- note: pCube1.translateX tangents: Maya spline/spline, ours auto/auto

### 218_infinity_oscillate: PASS

setInfinity oscillate (pre and post) on translateX keys 1/10/20.


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 219_infinity_cycle_offset: PASS

setInfinity -poi cycleRelative (Cycle with Offset), -pri constant.


- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 21a_locator: PASS

spaceLocator (default and named, moved): names, shape names, default shape attributes.


### 21b_camera: PASS

camera command with defaults: names and default camera attributes.


### 2200_fi_create_reference: LIMIT

File > Create Reference (file -reference -namespace prop) of a saved scene: namespaced nodes, reference node.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2201_ref_unload: PASS

Reference Editor > Reference > Unload Reference (file -unloadReference): the referenced nodes go.


### 2202_ref_reload: LIMIT

Reference Editor > Reference > Reload Reference (file -loadReference) after unloading, an edit made before kept.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2203_ref_remove: PASS

Reference Editor > Reference > Remove Reference (file -removeReference): nodes and namespace go.


### 2204_ref_import_objects: PASS

Reference Editor > File > Import Objects from Reference (file -importReference): the nodes become local.


### 2205_ref_duplicate: LIMIT

Reference Editor > Reference > Duplicate Reference (the same file referenced again): namespace prop1, propRN1.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1
- prop1:ballShape history: Maya prop1:polySphere1, ours polySphere1
- prop1:boxShape history: Maya prop1:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2206_ref_replace: LIMIT

Reference Editor > Reference > Replace Reference (file -loadReference rn <other file>): the edit applied again.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1
- prop:coneShape history: Maya prop:polyCone1, ours polyCone1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2207_ref_lock: LIMIT

Reference Editor > Reference > Lock Reference (unload, reference node .locked on, load): setAttr then fails.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2208_ref_unlock: LIMIT

Reference Editor > Reference > Unlock Reference (unload, .locked off, load) of a locked reference: setAttr works.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2209_ref_select_file_contents: LIMIT

Reference Editor > File > Select File Contents (select referenceQuery -nodes): the referenced transforms.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 220_playback_defaults: PASS

playbackOptions defaults (-min -max -ast -aet -by) and currentTime in a new scene.


### 2210_ref_clean_up: LIMIT

Reference Editor > File > Clean Up Reference (file -cleanReference on the unloaded reference): the edit goes.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2211_ref_list_edits: LIMIT

Reference Editor > File > List Reference Edits (referenceQuery -editNodes / -editAttrs, setAttr edits).

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2212_ref_unload_related: PASS

Reference Editor > Reference > Unload Related References (the reference of the selected object).


### 2213_ref_load_related: LIMIT

Reference Editor > Reference > Load Related References after unloading: the nodes are back.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2214_fi_export_all_import: PASS

File > Export All (file -exportAll mayaAscii), then File > Import (file -import) into a new scene with a cone.


### 2215_fi_export_selection: PASS

File > Export Selection (file -exportSelected mayaAscii) of the sphere, imported into a new scene.


### 2216_fi_import_namespace: PASS

File > Import (file -import -namespace imp) of an exported cube next to a cube of the same name.


### 2218_cr_create_asset: PASS

Create > Asset > Create Asset (container -addNode, the selected objects).


### 2219_cr_create_asset_transform: PASS

Create > Asset > Create Asset with Transform (container -type dagContainer -addNode).


### 221_playback_set: PASS

playbackOptions -min 10 -max 50 -ast 0 -aet 100, currentTime 20: the queries back.


### 2220_mo_add_to_asset: PASS

Modify > Asset > Add to Asset (container -edit -addNode) of the sphere.


### 2221_mo_remove_from_asset: PASS

Modify > Asset > Remove from Asset (container -edit -removeNode) of the cube.


### 2222_mo_publish_attributes: PASS

Modify > Asset > Publish Attributes (container -publishAndBind box.translateX boxTx).


### 2223_mo_unpublish_attributes: PASS

Modify > Asset > Unpublish Attributes (container -unbindAndUnpublish) of a published attribute.


### 2224_mo_select_asset_contents: PASS

Modify > Asset > Select Asset Contents (select the asset's members).


### 2225_ed_delete_all_assets: PASS

Edit > Delete All by Type > Assets (DeleteAllContainers): the assets go, their members stay.


### 2226_ed_delete_selected_assets: PASS

Edit > Delete by Type > Assets (DeleteSelectedContainers) of one selected asset.


### 2227_mo_set_current_asset_none: PASS

Modify > Asset > Advanced Assets > Set Current Asset > None (container -edit -current 0).


### 2228_dp_poly_hard_edges: PASS

Display > Polygons > Hard Edges (polyOptions -hardEdge) on a selected cube: the mesh display attributes.


### 2229_dp_poly_face_triangles: PASS

Display > Polygons > Face Triangles (polyOptions -displayTriangle) on a selected cube: the mesh display attributes.


### 222_bake_results: PASS

bakeResults -simulation of a cube point-constrained to a keyed locator (frames 1-10), constraint deleted.

Issues: #469, #128


- note: locator1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: locator1.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2230_dp_poly_non_planar_faces: PASS

Display > Polygons > Non-planar Faces (polyOptions -displayWarp) on a selected cube: the mesh display attributes.


### 2231_dp_poly_uv_size: PASS

Display > Polygons > UV Size (polyOptions -sizeUV 6) on a selected cube.


### 2232_dp_poly_uv_ids: PASS

Display > Polygons > Component IDs > UVs (polyOptions -displayItemNumbers 0 0 0 1) on a selected cube.


### 2233_dp_nurbs_custom_smoothness: PASS

Display > NURBS > Custom Smoothness (CustomNURBSSmoothness, defaults) on a selected NURBS sphere.


### 2234_dp_nurbs_custom: PASS

Display > NURBS > Custom (displaySmoothness -divisionsU 2 -divisionsV 2 -pointsWire 8 -pointsShaded 2).


### 2235_dp_nurbs_normals: PASS

Display > NURBS > Normals (Shaded Mode) (toggle -normal -state on) on a selected NURBS sphere.


### 2236_dp_nurbs_patch_centers: PASS

Display > NURBS > Patch Centers (toggle -surfaceFace -state on) on a selected NURBS sphere.


### 2237_dp_joint_size: PASS

Display > Animation > IK/FK Joint Size (jointDisplayScale 2.5).


### 2239_dp_highlight_affected: PASS

Display > Animation > Highlight Affected (displayPref -displayAffected off, then on).


### 223_expression_frame: PASS

expression -s (pCube1.translateY = frame * 0.5): translateY at frames 1, 7, 20.


### 2240_dp_objdisplay_no_geometry: PASS

Display > Object Display > No Geometry (toggle -state off -geometry) on a selected cube.


### 2241_dp_objdisplay_geometry: PASS

Display > Object Display > Geometry (toggle -state on -geometry) on a selected cube.


### 2242_dp_objdisplay_ignorehardwareshader: PASS

Display > Object Display > Ignore Hardware Shader (the shape's ignoreHwShader 1) on a cube.


### 2243_dp_objdisplay_usehardwareshader: PASS

Display > Object Display > Use Hardware Shader (the shape's ignoreHwShader 0) on a cube.


### 2245_dp_hide_sculptobjects: PASS

Display > Hide > Hide Deformers/Sculpt Objects (HideSculptObjects): the visibility of those objects.


### 2246_dp_show_sculptobjects: PASS

Display > Show > Show Deformers/Sculpt Objects (ShowSculptObjects): the visibility of those objects.


### 2247_dp_hide_wrapinfluences: PASS

Display > Hide > Hide Deformers/Wrap Influences (HideWrapInfluences): the visibility of those objects.


- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 2248_dp_show_wrapinfluences: PASS

Display > Show > Show Deformers/Wrap Influences (ShowWrapInfluences): the visibility of those objects.


- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 2249_dp_hide_smoothskininfluences: PASS

Display > Hide > Hide Deformers/Smooth Skin Influences (HideSmoothSkinInfluences): the visibility of those objects.


### 224_expression_time_sin: PASS

expression with time and sin (rotateY = sin(time) * 45; translateX = time * 2) at 24 fps.


### 2250_dp_show_smoothskininfluences: PASS

Display > Show > Show Deformers/Smooth Skin Influences (ShowSmoothSkinInfluences): the visibility of those objects.


### 2251_dp_hide_textureplacements: PASS

Display > Hide > Texture Placements (HideTexturePlacements): the visibility of those objects.


### 2252_dp_show_textureplacements: PASS

Display > Show > Texture Placements (ShowTexturePlacements): the visibility of those objects.


### 2253_dp_hide_planes: PASS

Display > Hide > Construction Planes (HidePlanes): the visibility of those objects.


### 2254_dp_show_planes: PASS

Display > Show > Construction Planes (ShowPlanes): the visibility of those objects.


### 2255_dp_hide_controllers: PASS

Display > Hide > Hide Controllers (HideControllers): the visibility of those objects.


### 2256_dp_show_controllers: PASS

Display > Show > Show Controllers (ShowControllers): the visibility of those objects.


### 2257_ge_remove_key_before: PASS

Graph Editor / Dope Sheet > Keys > Remove Key > Before Current Frame (cutKey -clear, keys before frame 10).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2258_ge_remove_key_after: PASS

Graph Editor / Dope Sheet > Keys > Remove Key > After Current Frame (cutKey -clear, keys after frame 10).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2259_ge_remove_key_outside: PASS

Graph Editor / Dope Sheet > Keys > Remove Key > Outside Selected Range (keys outside 5-15 removed).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 225_set_driven_key: PASS

setDrivenKeyframe: locator translateX 0 -> 10 drives cube translateY 0 -> 5; driven values at 2.5, 10, 20, -5.


### 2260_ge_remove_key_unsnapped: PASS

Graph Editor / Dope Sheet > Keys > Remove Key > Unsnapped (selectKey -unsnappedKeys, cutKey -clear).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2261_ge_mute_key: PASS

Graph Editor / Dope Sheet > Keys > Mute Key (mute box.translateX): the channel holds its value at frame 10.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2262_ge_unmute_key: PASS

Graph Editor / Dope Sheet > Keys > Unmute Key (mute -disable) after Mute Key: the curve plays again.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2263_pb_select_next_key: PASS

Playback > Select Next Key (SelectNextKey) from frame 7: time and selected keys.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2264_pb_select_previous_key: PASS

Playback > Select Previous Key (SelectPreviousKey) from frame 7.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2265_pb_stepped_preview: PASS

Playback > Enable Stepped Preview (PlaybackSteppedPreview), twice: playbackOptions -blockingAnim.


### 2268_hs_singleshadingswitch: PASS

Hypershade > Create > Switch Utilities > Single Switch (shadingNode singleShadingSwitch -asUtility).


### 2269_hs_doubleshadingswitch: PASS

Hypershade > Create > Switch Utilities > Double Switch (shadingNode doubleShadingSwitch -asUtility).


### 226_set_driven_key_attr: PASS

Set Driven Key from a custom float attribute (0, 1, 2) to rotateZ (0, 90, 45), linear tangents.


### 2270_hs_tripleshadingswitch: PASS

Hypershade > Create > Switch Utilities > Triple Switch (shadingNode tripleShadingSwitch -asUtility).


### 2271_hs_quadshadingswitch: PASS

Hypershade > Create > Switch Utilities > Quad Switch (shadingNode quadShadingSwitch -asUtility).


### 2272_hs_opticalfx: PASS

Hypershade > Create > Glow/Optical FX (shadingNode opticalFX -asUtility).


### 2273_hs_renderpass: PASS

Hypershade > Create > Rendering/Render Pass (shadingNode renderPass -asRendering).


### 2274_hs_rendertarget: PASS

Hypershade > Create > Rendering/Render Target (shadingNode renderTarget -asRendering).


### 2275_hs_timefunction: PASS

Hypershade > Create > Math Utilities/Conversion/Time Function (shadingNode timeFunction -asUtility).


### 2276_hs_colorprofile: PASS

Hypershade > Create > Color Utilities/Color Profile (shadingNode colorProfile -asUtility).


### 2277_hs_delete_all_textures: PASS

Hypershade > Edit > Delete All by Type > Textures (delete ls -textures).


### 2278_hs_delete_all_lights: PASS

Hypershade > Edit > Delete All by Type > Lights (delete the light transforms).


### 2279_hs_delete_all_cameras: PASS

Hypershade > Edit > Delete All by Type > Cameras and Image Planes (the non-startup cameras).


### 227_motion_path: PASS

Attach to Motion Path (pathAnimation -fractionMode, no follow, frames 1-24) on a cubic curve: positions at 1/6/12/24.

Issues: #138, #453


### 2280_hs_select_all_textures: PASS

Hypershade > Edit > Select All by Type > Textures.


### 2281_hs_select_all_lights: PASS

Hypershade > Edit > Select All by Type > Lights.


### 2282_hs_select_all_cameras: PASS

Hypershade > Edit > Select All by Type > Cameras and Image Planes.


### 2283_hs_select_all_materials: PASS

Hypershade > Edit > Select All by Type > Shading Groups and Materials.


### 2284_sh_add_inbetween: PASS

Shape Editor > Create > Add In-Between Target (blendShape -inBetween at 0.5) of target 0, weight 0.5.


### 2285_sh_export_import_shapes: PASS

Shape Editor > File > Export Shapes / Import Shapes (blendShape -export, -ip) after removing the target.


### 2286_tx_select_texture_reference: PASS

Texturing > Select Texture Reference Object (SelectTextureReferenceObject) of a selected cube.


### 2287_tx_delete_texture_reference: PASS

Texturing > Delete Texture Reference Object (DeleteTextureReferenceObject) of a selected cube.


### 2289_ov14_dup_rename_children: PASS

Edit > Duplicate Special (duplicate -renameChildren) of a group: the children get new names.


### 228_motion_path_follow: PASS

pathAnimation -follow -fa x -ua y (world up vector) on a cubic curve: rotations at 1/12/24.

Issues: #138, #453


### 2290_ov14_dup_instance: PASS

Edit > Duplicate Special (Geometry type Instance: instance) of a cube, moved: the shapes are shared.


### 2291_ov14_dup_upstream_keys: PASS

Edit > Duplicate Special (duplicate -upstreamNodes) of a keyed cube: its own animation curves.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2292_ov14_dup_child_rr: PASS

Edit > Duplicate (duplicate -returnRootsOnly) of a child cube: the copy stays under the parent.


### 2293_ov14_dup_three_copies: PASS

Edit > Duplicate Special (Number of copies 3, Translate 2 0 0: duplicate + move -r three times).


### 2294_ov14_group_relative: PASS

Edit > Group (group -relative) of a moved child: it keeps its local values.


### 2295_ov14_group_parent_named: PASS

Edit > Group (group -parent grp -name sub) of the sphere.


### 2296_ov14_group_two_world_center: PASS

Edit > Group (group -world) of two children, pivot then centred (xform -cp).


### 2297_ov14_parent_absolute_rotated: PASS

Edit > Parent (parent, keep world transform) of a cube under a rotated, scaled group.


### 2298_ov14_parent_relative_rotated: PASS

Edit > Parent (parent -relative) of a moved cube under a rotated group: local values kept.


### 2299_ov14_unparent_relative: PASS

Edit > Unparent (parent -world -relative) of a child of a moved group.


### 229_setkey_insert: PASS

setKeyframe -insert at frame 8 between keys 1/20: the curve keeps its shape.


- note: pCube1.translateY tangents: Maya fixed/fixed, ours free/free

### 2300_ov14_freeze_rotate_parent: PASS

Modify > Freeze Transformations (makeIdentity -apply -rotate) of a rotated group: the children compensated.


### 2301_ov14_freeze_translate_scale: PASS

Modify > Freeze Transformations (makeIdentity -apply -translate -scale, rotate kept).


### 2302_ov14_freeze_preserve_normals: PASS

Modify > Freeze Transformations (makeIdentity -apply -scale -preserveNormals) of a mirrored cube.


### 2303_ov14_reset_translate_only: PASS

Modify > Reset Transformations (makeIdentity -translate, no apply): rotation and scale stay.


### 2304_ov14_reset_child_group: PASS

Modify > Reset Transformations (makeIdentity, no apply) of a moved, rotated group with children.


### 2305_ov14_center_pivot_multi: PASS

Modify > Center Pivot (xform -centerPivots) of two selected objects with moved pivots: each its own centre.


### 2306_ov14_center_pivot_curve: PASS

Modify > Center Pivot (xform -cp) of a NURBS curve whose CVs sit off the origin.


### 2307_ov14_center_pivot_rotated: PASS

Modify > Center Pivot (xform -cp) of a rotated cube whose vertices were moved.


### 2308_ov14_match_all_child: PASS

Modify > Match Transformations > Match All Transforms (matchTransform) of a cube to a child locator of a rotated group.


### 2309_ov14_match_two_targets: PASS

Modify > Match Transformations > Match Translation (matchTransform -position) to two locators: their average.


### 230_orient_joint_xyz_zup: PASS

Orient Joint -oj xyz -sao zup -ch -zso on a bent 4-joint chain: joint orients.

Issues: #141


### 2310_ov14_add_attr_nonkeyable_cb: PASS

Modify > Add Attribute (addAttr float, Displayable: channelBox on, not keyable).


### 2311_ov14_add_attr_nice_soft: PASS

Modify > Add Attribute (addAttr -niceName -softMinValue -softMaxValue, keyable).


### 2312_ov14_add_attr_color: PASS

Modify > Add Attribute (addAttr float3 -usedAsColor with three children).


### 2313_ov14_add_attr_shape: PASS

Modify > Add Attribute (addAttr long on the shape node, keyable).


### 2314_ov14_search_replace_selected: PASS

Modify > Search and Replace Names (searchReplaceNames pCube box selected) of two selected cubes.


- note: mel:searchReplaceNames is not in the kit's cmds shim: run through the harness stand-in allset.search_replace_names (Modify > Search and Replace Names)

### 2315_ov14_search_replace_hierarchy: PASS

Modify > Search and Replace Names (searchReplaceNames _L _R hierarchy) of a selected group.


- note: mel:searchReplaceNames is not in the kit's cmds shim: run through the harness stand-in allset.search_replace_names (Modify > Search and Replace Names)

### 2316_le_create_empty_layer: PASS

Layer Editor > Layers > Create Empty Layer (createDisplayLayer -empty -name L1).


### 2317_le_add_selected: PASS

Layer Editor > Layers > Add Selected Objects (editDisplayLayerMembers L1 <selection>).


### 2318_le_remove_selected: PASS

Layer Editor > Layers > Remove Selected Objects (editDisplayLayerMembers defaultLayer <selection>).


### 2319_le_select_objects: PASS

Layer Editor > Layers > Select Objects in Layer (select the layer's members).


### 231_orient_joint_yzx_xdown: PASS

Orient Joint -oj yzx -sao xdown -ch -zso on a bent 4-joint chain.

Issues: #141


### 2320_le_delete_layer: PASS

Layer Editor > Layers > Delete Selected Layers (delete L1): members back on the default layer, visible.


### 2321_le_layer_color: PASS

Layer Editor > layer Color (setAttr L1.color 13): the members' drawing override colour index.


### 2322_le_layer_reference: PASS

Layer Editor > layer Reference (L1.displayType 2) and then visibility off.


### 2323_al_lock: PASS

Layer Editor > Animation layer Lock (animLayer -edit -lock on).


### 2324_al_solo: PASS

Layer Editor > Animation layer Solo (animLayer -edit -solo on).


### 2325_al_add_selected: PASS

Layer Editor > Animation Layers > Add Selected Objects (animLayer -edit -addSelectedObjects) of the sphere.


### 2326_al_remove_selected: PASS

Layer Editor > Animation Layers > Remove Selected Objects (animLayer -edit -removeAttribute of the cube's channels).


### 2327_al_create_empty: PASS

Layer Editor > Animation Layers > Create Empty Layer (animLayer) twice: names and parents.


### 2328_cb_lock_selected: PASS

Channel Box > Edit > Lock Selected (setAttr -lock on translateX / Y): setAttr then fails.


### 2329_cb_hide_selected: PASS

Channel Box > Edit > Hide Selected (setAttr -keyable off -channelBox off on rotateX).


### 232_orient_joint_none: PASS

Orient Joint -oj none -ch (world orientation, zero joint orients) after an xyz orient.

Issues: #141


### 2330_cb_make_nonkeyable: PASS

Channel Box > Edit > Make Selected Nonkeyable (setAttr -keyable off -channelBox on scaleZ).


### 2331_cb_break_connections: PASS

Channel Box > Edit > Break Connections (the keyed translateX's anim curve deleted).


### 2332_cb_mute_selected: PASS

Channel Box > Edit > Mute Selected (mute box.ty) of a keyed channel.


### 2333_rs_resolution_hd720: PASS

Render Settings > Image Size preset HD 720 (defaultResolution width 1280, height 720, aspect).


### 2334_rs_frame_range: PASS

Render Settings > Frame Range (defaultRenderGlobals animation on, start 5, end 50, by frame 2).


### 2335_rs_image_format_png: PASS

Render Settings > Image format PNG (defaultRenderGlobals.imageFormat 32) and frame padding 4.


### 2336_rl_create_from_selected: PASS

Render Setup (legacy) > Create Layer from Selected (createRenderLayer -makeCurrent) of two objects.


### 2337_rl_remove_members: PASS

Render Layer Editor > Remove Selected Objects (editRenderLayerMembers -remove) of the sphere.


### 2338_dp_hud_animation_details: PASS

Display > Heads Up Display > Animation Details (ToggleAnimationDetails), twice: the HUD option variables that change.


### 2339_dp_hud_caps_lock: PASS

Display > Heads Up Display > Caps Lock (ToggleCapsLockDisplay), twice: the HUD option variables that change.


### 233_mirror_joint_behavior: PASS

Skeleton > Mirror Joints across YZ, Behavior, L_ -> R_ (mirrorJoint -myz -mb -sr).

Issues: #140, #141


- note: mirrorJoint is not in the kit's cmds shim: run through the harness stand-in allset.mirror_joints (Skeleton > Mirror Joints)

### 2340_dp_hud_evaluation: PASS

Display > Heads Up Display > Evaluation (ToggleEvaluationManagerVisibility), twice: the HUD option variables that change.


### 2341_dp_hud_hik_details: PASS

Display > Heads Up Display > HIK Details (ToggleHikDetails), twice: the HUD option variables that change.


### 2342_dp_hud_material_loading_details: PASS

Display > Heads Up Display > Material Loading Details (ToggleMaterialLoadingDetailsVisibility), twice: the HUD option variables that change.


### 2343_dp_hud_particle_count: PASS

Display > Heads Up Display > Particle Count (ToggleParticleCount), twice: the HUD option variables that change.


### 2344_dp_hud_symmetry: PASS

Display > Heads Up Display > Symmetry (ToggleSymmetryDisplay), twice: the HUD option variables that change.


### 2345_dp_hud_viewport_renderer: PASS

Display > Heads Up Display > Viewport Renderer (ToggleViewportRenderer), twice: the HUD option variables that change.


### 2346_dp_hud_origin_axis: PASS

Display > Heads Up Display > Origin Axis (ToggleOriginAxis: toggleAxis -origin), twice.


### 2347_dp_hide_fluids: PASS

Display > Hide > Fluids (HideFluids): the visibility of those objects.


### 2348_dp_show_fluids: PASS

Display > Show > Fluids (ShowFluids): the visibility of those objects.


### 2349_dp_hide_follicles: PASS

Display > Hide > Follicles (HideFollicles): the visibility of those objects.


### 234_mirror_joint_orientation: PASS

Mirror Joints across YZ with Orientation (mirrorJoint -myz, no -mb).

Issues: #140, #141


- note: mirrorJoint is not in the kit's cmds shim: run through the harness stand-in allset.mirror_joints (Skeleton > Mirror Joints)

### 2350_dp_show_follicles: PASS

Display > Show > Follicles (ShowFollicles): the visibility of those objects.


### 2353_ky_enable_ik_solver: PASS

Key > IK/FK Keys > Enable IK Solver (ikSystem -solve off, then on) with an IK chain.


### 2354_hs_sampler: PASS

Hypershade > Create > Math Utilities/Rounding/Sampler (shadingNode sampler -asUtility).


### 2355_hs_projection: PASS

Hypershade > Create > 2D Textures/2D Projection (shadingNode projection -asTexture).


### 2356_hs_stencil: PASS

Hypershade > Create > 2D Textures/2D Stencil (shadingNode stencil -asTexture).


### 2357_ge_add_inbetween: PASS

Graph Editor / Dope Sheet > Keys > Add Inbetween at frame 7 (keyframe -relative -timeChange 1 of the keys after).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2358_ge_remove_inbetween: PASS

Graph Editor / Dope Sheet > Keys > Remove Inbetween at frame 7 (keyframe -relative -timeChange -1 of the keys after).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2359_uv_convert_to_edge_loop: PASS

UV Editor > Select > Convert Selection > To Edge Loop (SelectEdgeLoopSp) of one edge of a grid.


- note: mel:SelectEdgeLoopSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Loop menu operator (runtime command SelectEdgeLoopSp)

### 235_mirror_joint_xy: PASS

Mirror Joints across XY, Behavior (mirrorJoint -mxy -mb), default names.

Issues: #140


- note: mirrorJoint is not in the kit's cmds shim: run through the harness stand-in allset.mirror_joints (Skeleton > Mirror Joints)

### 2360_uv_convert_to_edge_ring: PASS

UV Editor > Select > Convert Selection > To Edge Ring (SelectEdgeRingSp) of one edge of a grid.


- note: mel:SelectEdgeRingSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Ring menu operator (runtime command SelectEdgeRingSp)

### 2361_uv_convert_connected_faces: PASS

UV Editor > Select > Convert Selection > To Connected Faces (polySelect -extendToShell) of one face.


### 2362_tx_create_pose: PASS

Trax Editor > Create > Pose (pose -name pose1) of a character, then the cube moved and the pose applied.


### 236_ik_sc: PASS

Skeleton > Create IK Handle, single chain (ikHandle -sol ikSCsolver), handle moved: joint world positions.

Issues: #384, #385


### 237_ik_rp: PASS

IK handle, rotate plane (ikRPsolver), handle moved up and forward: joint world positions.

Issues: #181, #384


### 238_ik_rp_twist: PASS

IK rotate plane handle with twist 60 (setAttr ikHandle1.twist): joint world positions.

Issues: #181


### 239_pole_vector: PASS

Constrain > Pole Vector (poleVectorConstraint) of an RP handle to a locator, locator moved sideways.

Issues: #168, #181


### 2400_ncl_create: PASS

nCloth > Create nCloth (nClothCreate) on a 4x4 plane: nCloth1, nucleus1, the output mesh.


### 2401_ncl_passive_collider: PASS

nCloth > Create Passive Collider (nClothMakeCollide) on a cube next to a cloth.


### 2402_ncl_remove: PASS

nCloth > Remove nCloth (nClothRemove) of the selected cloth: the nCloth node goes, the mesh stays.


### 2403_ncl_delete_history: PASS

nCloth > Delete History (nClothDeleteHistory) of the selected cloth.


### 2404_ncl_display_input: PASS

nCloth > Display Input Mesh (nClothDisplayInputMesh): the input shape shown, the output hidden.


### 2405_ncl_display_current: PASS

nCloth > Display Current Mesh (nClothDisplayCurrentMesh) after Display Input Mesh.


### 2406_ncl_rest_to_start: PASS

nCloth > Rest Shape > Set Rest To Start Shape (nClothRestToInputStart).


### 2407_ncl_rest_to_input: PASS

nCloth > Rest Shape > Connect Input Mesh to Rest Shape (nClothRestToInput).


### 2408_ncl_rest_to_mesh: PASS

nCloth > Rest Shape > Connect Selected Mesh to Rest Shape (nClothRestToMesh): a second plane, then the cloth.


### 2409_ncl_local_to_world: PASS

nCloth > Convert nCloth Output Space > Local Space -> World Space (nClothLocalToWorld).


### 240_aim_constraint_vector_up: PASS

aimConstraint -aim 1 0 0 -u 0 1 0 -wut vector of a cube to a locator above and in front.

Issues: #168, #453


### 2410_ncl_world_to_local: PASS

nCloth > Convert nCloth Output Space > World Space -> Local Space (nClothWorldToLocal).


### 2411_ncn_component: PASS

nConstraint > Component (nConstraintComponent) on a cloth plane.


### 2412_ncn_transform_constraint: PASS

nConstraint > Transform Constraint (nConstraintTransform) on a cloth plane.


### 2413_ncn_component_to_component: PASS

nConstraint > Component to Component (nConstraintComponentToComponent) on a cloth plane.


### 2414_ncn_force_field: PASS

nConstraint > Force Field (nConstraintForceField) on a cloth plane.


### 2415_ncn_point_to_surface: PASS

nConstraint > Point to Surface (nConstraintPointToSurface) on a cloth plane.


### 2416_ncn_slide_on_surface: PASS

nConstraint > Slide on Surface (nConstraintSlideOnSurface) on a cloth plane.


### 2417_ncn_tearable_surface: LIMIT

nConstraint > Tearable Surface (nConstraintTearableSurface) on a cloth plane.

- outputCloth1: same edges, different edge ids (37 of 40 edges)
- outputCloth1 history: Maya polySoftEdge1, polyMergeVert1, time1, polySplitVert1, polyPlane1, ours time1, polyPlane1

- note: known limit: Blender cloth has no tearing: Maya builds the tear set-up by splitting every vertex of the input (polySplitVert1) and welding the output back (polyMergeVert1, polySoftEdge1), which leaves the same 40 edges renumbered (37 move) by its merge order; the kit makes the dynamicConstraint (weld, connectionMethod 1) only, so those three history nodes and the edge order differ

### 2418_ncn_disable_collision: PASS

nConstraint > Disable Collision (nConstraintDisableCollision) on a cloth plane.


### 2419_ncn_attract_to_matching_mesh: PASS

nConstraint > Attract to Matching Mesh (nConstraintAttractToMatch) on a cloth plane.


### 241_aim_constraint_object_up: PASS

aimConstraint -aim 0 0 1 -u 0 1 0 -wut object -wuo up locator: the up object steers the roll.

Issues: #168, #453


### 2420_ncn_weld_adjacent_borders: PASS

nConstraint > Weld Adjacent Borders (nConstraintWeldBorders) of two side-by-side cloths.


### 2421_ncn_exclude_collide_pairs: PASS

nConstraint > Exclude Collide Pairs (nConstraintCollisionExclusion) of two cloths.


### 2422_ncn_add_members: PASS

nConstraint > Add Members (nConstraintAddMembers) of two more vertices.


### 2423_ncn_remove_members: PASS

nConstraint > Remove Members (nConstraintRemoveMembers) of one vertex.


### 2424_ncn_select_members: PASS

nConstraint > Select Members (nConstraintSelectMembers) of the constraint.


### 2425_ncn_remove_dynamic_constraint: PASS

nConstraint > Remove Dynamic Constraint (dynamicConstraintRemove) of the selected constraint.


### 2426_ed_delete_all_dynamic_constraints: PASS

Edit > Delete All by Type > Dynamic Constraints (DeleteAllDynamicConstraints).


### 2427_se_all_dynamic_constraints: PASS

Select > All by Type > Dynamic Constraints (SelectAllDynamicConstraints).


### 2428_mo_evaluate_dynamic_constraints: PASS

Modify > Evaluate Nodes > Dynamic Constraints off, then on (doEnableNodeItems dynamicConstraint).


### 2429_mo_evaluate_ncloths: PASS

Modify > Evaluate Nodes > nCloths off, then on (doEnableNodeItems false / true nCloth).


### 242_orient_constraint_weights: PASS

orientConstraint with two targets, weights 1 and 3 (added one by one): the blended rotation.

Issues: #280, #168


### 2430_mo_evaluate_nparticles: PASS

Modify > Evaluate Nodes > nParticles off, then on (doEnableNodeItems false / true nParticle).


### 2431_mo_evaluate_nrigids: PASS

Modify > Evaluate Nodes > nRigids off, then on (doEnableNodeItems false / true nRigid).


### 2432_dp_hide_ncloths: PASS

Display > Hide > nCloths (HideNCloths): the visibility of those objects.


### 2433_dp_show_ncloths: PASS

Display > Show > nCloths (ShowNCloths): the visibility of those objects.


### 2434_dp_hide_nparticles: PASS

Display > Hide > nParticles (HideNParticles): the visibility of those objects.


### 2435_dp_show_nparticles: PASS

Display > Show > nParticles (ShowNParticles): the visibility of those objects.


### 2436_dp_hide_nrigids: PASS

Display > Hide > nRigids (HideNRigids): the visibility of those objects.


### 2437_dp_show_nrigids: PASS

Display > Show > nRigids (ShowNRigids): the visibility of those objects.


### 2438_dp_hide_dynamicconstraints: PASS

Display > Hide > Dynamic Constraints (HideDynamicConstraints): the visibility of those objects.


### 2439_dp_show_dynamicconstraints: PASS

Display > Show > Dynamic Constraints (ShowDynamicConstraints): the visibility of those objects.


### 243_scale_constraint_weights: PASS

scaleConstraint with two targets (scale 2 and 4), then the first target's weight set to 0.

Issues: #280


### 2440_nh_create_hair: PASS

nHair > Create Hair (CreateHair, default options) on a 2x2 plane.


### 2441_nh_unlock_length: PASS

nHair > Modify Curves > Unlock Length (UnlockCurveLength) after Lock Length on a curve.


### 2442_nh_straighten: PASS

nHair > Modify Curves > Straighten (StraightenCurves, default options) of a selected NURBS curve.


- note: mel:StraightenCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Straighten menu operator (runtime command StraightenCurves)

### 2443_nh_smooth: PASS

nHair > Modify Curves > Smooth (SmoothHairCurves, default options) of a selected NURBS curve.


### 2444_nh_curl: PASS

nHair > Modify Curves > Curl (CurlCurves, default options) of a selected NURBS curve.


- note: mel:CurlCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Curl menu operator (runtime command CurlCurves)

### 2445_nh_bend: PASS

nHair > Modify Curves > Bend (BendCurves, default options) of a selected NURBS curve.


- note: mel:BendCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Bend menu operator (runtime command BendCurves)

### 2446_nh_scale_curvature: PASS

nHair > Modify Curves > Scale Curvature (ScaleCurvature, default options) of a selected NURBS curve.


- note: mel:ScaleCurvature is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Scale Curvature menu operator (runtime command ScaleCurvature)

### 2447_fl_3d_container: PASS

Fluids > 3D Container (Create3DContainer, default options).


### 2448_fl_2d_container: PASS

Fluids > 2D Container (Create2DContainer, default options).


### 2449_fl_emitter: PASS

Fluids > Add/Edit Contents > Emitter (FluidEmitter) in a selected 3D container.


### 244_point_constraint_weight_edit: PASS

pointConstraint of two targets, then pointConstraint -e -w 0 on the first: the cube goes to the second.

Issues: #280


### 2450_fl_emit_from_object: PASS

Fluids > Add/Edit Contents > Emit from Object (EmitFluidFromObject): a sphere, then the container.


### 2451_fl_ocean: PASS

Fluids > Ocean (CreateOcean, default options).


### 2452_fl_pond: PASS

Fluids > Pond (CreatePond, default options).


### 2455_fl_make_collide: PASS

Fluids > Make Collide (MakeFluidCollide): a container, then a cube.


### 2456_tn_fill_solid: PASS

Toon > Assign Fill Shader > Solid Color (AssignToonShaderSolid) on a selected sphere.


### 2457_tn_fill_lightangle: PASS

Toon > Assign Fill Shader > Light Angle Two Tone (AssignToonShaderLightAngle) on a selected sphere.


### 2458_tn_fill_shadedbrightness: PASS

Toon > Assign Fill Shader > Shaded Brightness Two Tone (AssignToonShaderShadedBrightness) on a selected sphere.


### 2459_tn_fill_threetonebrightness: PASS

Toon > Assign Fill Shader > Shaded Brightness Three Tone (AssignToonShaderThreeToneBrightness) on a selected sphere.


### 245_cluster: PASS

Deform > Cluster on three vertices of a 2x2 plane, handle moved up 1: deformed points.

Issues: #129


### 2460_tn_fill_darkprofile: PASS

Toon > Assign Fill Shader > Dark Profile (AssignToonShaderDarkProfile) on a selected sphere.


### 2461_tn_fill_rimlight: PASS

Toon > Assign Fill Shader > Rim Light (AssignToonShaderRimLight) on a selected sphere.


### 2462_tn_fill_circlehighlight: PASS

Toon > Assign Fill Shader > Circle Highlight (AssignToonShaderCircleHighlight) on a selected sphere.


### 2463_tn_reverse_surfaces: PASS

Toon > Reverse Surfaces (ReverseToonObjects) of a selected sphere: the normals reversed.


- note: ls -sl: Maya ['ball', 'ball.f[*]'], ours ['ball.f[0:23]']

### 2464_tn_bg_color_persp: PASS

Toon > Set Camera Background Color > persp (the camera's backgroundColor).


### 2465_tn_bg_color_front: PASS

Toon > Set Camera Background Color > front (the camera's backgroundColor).


### 2466_tn_bg_color_side: PASS

Toon > Set Camera Background Color > side (the camera's backgroundColor).


### 2467_tn_bg_color_top: PASS

Toon > Set Camera Background Color > top (the camera's backgroundColor).


### 2468_df_shrinkwrap_set_target: PASS

Deform > ShrinkWrap > Set Target (SetShrinkWrapTarget): the wrapped plane, then a cube.


### 2469_df_shrinkwrap_remove_target: PASS

Deform > ShrinkWrap > Remove Target (RemoveShrinkWrapTarget): the wrapped plane, then its target.


### 246_cluster_weight: PASS

Cluster with vertex 1's weight set to 0.5 (percent -v 0.5), handle moved up 2.

Issues: #129


### 2470_df_shrinkwrap_set_inner: LIMIT

Deform > ShrinkWrap > Set Inner Object (SetShrinkWrapInnerObject): the wrapped plane, then a cube.

- wrappedShape: 2 of 25 vertices differ (max 1.951 cm)
-   vertex 4: Maya (0.1766, 0.9486, 0.1766), ours (1.5, 1.5, 1.5)
-   vertex 5: Maya (-0.1554, 0.9397, -0.2585), ours (-1.5, 1.5, 0.75)

- note: known limit: Maya's inner-object raycast moves 2 of 25 points (vertices 4 and 5) onto the sphere although their rays point away from it (out from the box); the kit's rays leave them, the other 23 match

### 2471_df_shrinkwrap_remove_inner: LIMIT

Deform > ShrinkWrap > Remove Inner Object (RemoveShrinkWrapInnerObject) after Set Inner Object.

- wrappedShape: 2 of 25 vertices differ (max 1.951 cm)
-   vertex 4: Maya (0.1766, 0.9486, 0.1766), ours (1.5, 1.5, 1.5)
-   vertex 5: Maya (-0.1554, 0.9397, -0.2585), ours (-1.5, 1.5, 0.75)

- note: known limit: Maya's shrinkWrap inner-object projection (an internal algorithm, no public spec) moves 2 of 25 plane vertices (v4, v5) onto the target while their mirror images (v0, v20 ...) stay; the kit's projection leaves all 25 in place, every other vertex matches

### 2472_df_shrinkwrap_add_surfaces: PASS

Deform > ShrinkWrap > Add surfaces (AddShrinkWrapSurfaces): the wrapped plane, then a cube.


### 2473_df_shrinkwrap_remove_surfaces: PASS

Deform > ShrinkWrap > Remove surfaces (RemoveShrinkWrapSurfaces) after Add surfaces.


### 2475_df_blend_shape_swap: LIMIT

Deform > Blend Shape > Swap (SwapBlendShape) of two blend shape deformers on one mesh.

- error in ours: ValueError: No object matches name: bsA
- query out_h: Maya ('bsB', 'bsA'), ours not reached
- baseShape history: Maya bsB, bsA, polyCube1, polyCube2, polyCube3, ours bsB, polyCube1, polyCube2, polyCube3
- selection: Maya ['bsA', 'bsB'], ours ['t2']

- note: known limit: a Blender mesh has one shape-key stack: the kit can't hold two blendShape deformers on one mesh (bsA, bsB)

### 2476_hs_delete: PASS

Hypershade > Edit > Delete (delete the selected material).


### 2477_hs_delete_all_utilities: PASS

Hypershade > Edit > Delete All by Type > Utilities (HypershadeDeleteAllUtilities).


- note: ls -sl: Maya [], ours ['rev']

### 2478_hs_select_utilities: PASS

Hypershade > Edit > Select All by Type > Utilities (HypershadeSelectUtilities).


### 2479_hs_delete_all_bake_sets: PASS

Hypershade > Edit > Delete All by Type > Bake Sets (HypershadeDeleteAllBakeSets).


### 247_lattice: PASS

Deform > Lattice (lattice -dv 2 3 2 -oc) on a subdivided cube, one lattice point moved: names, divisions, points.

Issues: #95, #227, #274


### 2480_hs_select_bake_sets: PASS

Hypershade > Edit > Select All by Type > Bake Sets (HypershadeSelectBakeSets).


### 2481_hs_delete_duplicate_networks: PASS

Hypershade > Edit > Delete Duplicate Shading Networks (HypershadeDeleteDuplicateShadingNetworks) of two identical lamberts.


### 2482_hs_duplicate_with_connections: PASS

Hypershade > Edit > Duplicate > With Connections to Network (duplicate -inputConnections) of a textured lambert.


### 2483_hs_hairphysicalshader: PASS

Hypershade > Create > Materials/Hair Physical Shader (shadingNode hairPhysicalShader -asShader).


### 2484_hs_fluidtexture2d: PASS

Hypershade > Create > 2D Textures/Fluid Texture 2D (shadingNode fluidTexture2D -asTexture).


### 2485_hs_fluidtexture3d: PASS

Hypershade > Create > 3D Textures/Fluid Texture 3D (shadingNode fluidTexture3D -asTexture).


### 2486_hs_heightfield: PASS

Hypershade > Create > General Utilities/Height Field (shadingNode heightField -asUtility).


### 2487_hs_fluidshape: PASS

Hypershade > Create > Volumetric Materials/Fluid Shape (shadingNode fluidShape -asShader).


### 2488_hs_imageplane: PASS

Hypershade > Create > Image Plane (shadingNode imagePlane -asUtility).


### 2489_uv_camera_based: PASS

UV Editor > Create > Camera-based (UVCameraBasedProjection) of a selected cube from the persp camera.


### 248_skin_max_influences: PASS

Bind Skin with Max Influences 2 (skinCluster -mi 2 -omi) on a 6-span cylinder to a 4-joint chain.

Issues: #164, #94


### 2490_se_to_face_path: PASS

Select > Convert Selection > To Face Path (SelectFacePath) of one edge of a 4x4 grid.


### 2491_uv_to_face_path: PASS

UV Editor > Select > Convert Selection > To Face Path (SelectFacePath) of one edge of a 4x4 grid.


### 2492_se_cluster_curve: PASS

Select > Cluster Curve (ClusterCurve) of a selected 4-CV curve: one cluster per CV.


### 2493_se_all_strokes: PASS

Select > All by Type > Strokes (SelectAllStrokes) in a scene without strokes: nothing selected.


### 2494_ed_delete_all_strokes: PASS

Edit > Delete All by Type > Strokes (DeleteAllStrokes) in a scene without strokes: nothing goes.


### 2495_se_mask_vertex_face: PASS

Select > Components > Vertex Face (SelectVertexFaceMask): the component selection mask.


### 2496_se_mask_control_vertex: PASS

Select > Components > Control Vertex (SelectCVsMask): the component selection mask.


### 2497_se_mask_curve_point: PASS

Select > Components > Curve Point (SelectCurvePointsMask): the component selection mask.


### 2499_se_mask_hull: PASS

Select > Components > Hull (SelectHullsMask): the component selection mask.


### 249_copy_skin_weights: PASS

Skin > Copy Skin Weights (copySkinWeights -noMirror, closest point, one to one) between two bound planes.

Issues: #460, #462


### 2501_se_mask_surface_point: PASS

Select > Components > Surface Point (SelectSurfacePointsMask): the component selection mask.


### 2502_fs_volume_curve: PASS

Fields/Solvers > Volume Curve (CreateCurveField) along a selected curve.


### 2504_fs_connect_to_time: PASS

Fields/Solvers > Connect to Time (ConnectToTime) of a selected particle object.


### 2505_fs_initial_state_all: PASS

Fields/Solvers > Initial State > Set for All Dynamic (SaveInitialStateAll) after moving a particle at frame 5.


### 2506_fs_barrier_constraint: PASS

Fields/Solvers > Create Barrier Constraint (CreateBarrierConstraint) of a rigid cube.


### 2507_fs_nail_constraint: PASS

Fields/Solvers > Create Nail Constraint (CreateNailConstraint) of a rigid cube.


### 2508_fs_rigid_body_collision: PASS

Fields/Solvers > Set Rigid Body Collision (SetRigidBodyCollision) of two rigid cubes after Interpenetration.


### 2509_np_goal: PASS

nParticles > Goal (Goal, default weight 0.5): a particle object, then a sphere.


### 250_blendshape_inbetween: PASS

blendShape with an in-between at 0.5 (blendShape -e -ib): blended vertex at weights 0.25 / 0.5 / 0.75.

Issues: #137


### 2510_np_create_springs: PASS

nParticles > Create Springs (CreateSpring, default options) of a selected particle object.


- note: ls -sl: Maya ['springShape1'], ours ['spring1']

### 2511_np_create_emitter: PASS

nParticles > Create Emitter (NCreateEmitter, default options): an omni emitter, nParticle and nucleus.


### 2513_np_use_selected_emitter: PASS

nParticles > Use Selected Emitter (UseSelectedEmitter): a particle object, then an emitter.


### 2515_ef_lightning: LIMIT

Effects > Lightning (Lightning, default options).

- unsupported: mel Lightning
- query out_t: Maya ('Lightning1', 'LightningSurface1', 'ballA', 'ballB', 'controlGeometries1', 'fromControl1', 'fromDir1', 'fromDir1_pointConstraint1', 'fromDirHandle1', 'fromPoint1', 'fromPoint1_orientConstraint1', 'fromPoint1_pointConstraint1', 'joint1', 'joint1_pointConstraint1', 'joint2', 'joint2_pointConstraint1', 'joint3', 'joint3_pointConstraint1', 'joint4', 'joint4_pointConstraint1', 'lightningCurve1', 'lightningCurve1Particle', 'nurbsCircle1', 'pointLight1', 'toControl1', 'toDir1', 'toDir1_pointConstraint1', 'toDirHandle1', 'toPoint1', 'toPoint1_orientConstraint1', 'toPoint1_pointConstraint1'), ours not reached
- query out_types: Maya (), ours not reached
- transforms missing in ours: Lightning1, LightningSurface1, controlGeometries1, fromControl1, fromDir1, fromDirHandle1, fromPoint1, joint1, joint2, joint3, joint4, lightningCurve1, lightningCurve1Particle, nurbsCircle1, pointLight1, toControl1, toDir1, toDirHandle1, toPoint1
- constraints (owner, type): Maya [('fromDir1', 'pointConstraint'), ('fromPoint1', 'orientConstraint'), ('fromPoint1', 'pointConstraint'), ('joint1', 'pointConstraint'), ('joint2', 'pointConstraint'), ('joint3', 'pointConstraint'), ('joint4', 'pointConstraint'), ('toDir1', 'pointConstraint'), ('toPoint1', 'orientConstraint'), ('toPoint1', 'pointConstraint')], ours []
- selection: Maya ['Lightning1'], ours ['ballA', 'ballB']

- note: constraint names: Maya ['fromDir1_pointConstraint1', 'fromPoint1_orientConstraint1', 'fromPoint1_pointConstraint1', 'joint1_pointConstraint1', 'joint2_pointConstraint1', 'joint3_pointConstraint1', 'joint4_pointConstraint1', 'toDir1_pointConstraint1', 'toPoint1_orientConstraint1', 'toPoint1_pointConstraint1'], ours []
- note: known limit: Maya's Lightning is a Paint Effects rig (a lightning brush stroke on lightningCurve1, its particle, four joints with point constraints, control groups, a point light); Blender has no Paint Effects strokes or brushes to build it from

### 2517_ef_surfaceflow: LIMIT

Effects > Flow > Create Surface Flow (SurfaceFlow, default options).

- unsupported: mel SurfaceFlow
- query out_t: Maya ('ControlManipsGroup', 'EdgeLoft', 'LoftGroup', 'ManipsGroup', 'MaxLoft', 'MinLoft', 'NormalSurfaceUManip1', 'NormalSurfaceUManip2', 'NormalSurfaceUManip3', 'NormalSurfaceUManip4', 'NormalSurfaceUManip5', 'SubManipsGroup', 'SurfaceFlow1', 'emitter1', 'locator1', 'loftedSurface1', 'loftedSurface2', 'loftedSurface3', 'loftedSurface4', 'loftedSurface5', 'loftedSurfaceShape1->curve2', 'loftedSurfaceShape1->curve3', 'loftedSurfaceShape1->curve4', 'loftedSurfaceShape2->curve6', 'loftedSurfaceShape2->curve7', 'loftedSurfaceShape2->curve8', 'loftedSurfaceShape3->curve10', 'loftedSurfaceShape3->curve11', 'loftedSurfaceShape3->curve12', 'loftedSurfaceShape4->curve14', 'loftedSurfaceShape4->curve15', 'loftedSurfaceShape4->curve16', 'loftedSurfaceShape5->curve18', 'loftedSurfaceShape5->curve19', 'loftedSurfaceShape5->curve20', 'offsetNurbsCurve1', 'offsetNurbsCurve10', 'offsetNurbsCurve10_1', 'offsetNurbsCurve1_1', 'offsetNurbsCurve2', 'offsetNurbsCurve2_1', 'offsetNurbsCurve3', 'offsetNurbsCurve3_1', 'offsetNurbsCurve4', 'offsetNurbsCurve4_1', 'offsetNurbsCurve5', 'offsetNurbsCurve5_1', 'offsetNurbsCurve6', 'offsetNurbsCurve6_1', 'offsetNurbsCurve7', 'offsetNurbsCurve7_1', 'offsetNurbsCurve8', 'offsetNurbsCurve8_1', 'offsetNurbsCurve9', 'offsetNurbsCurve9_1', 'particle1', 'rampResolutionPlane1', 'rampResolutionPlane2', 'rampResolutionPlane3', 'rampResolutionPlane4', 'rampResolutionPlane5', 'sheet', 'superDuplicatedSurface', 'superDuplicatedSurfaceShape->curve1', 'superDuplicatedSurfaceShape->curve13', 'superDuplicatedSurfaceShape->curve17', 'superDuplicatedSurfaceShape->curve5', 'superDuplicatedSurfaceShape->curve9'), ours not reached
- query out_types: Maya (), ours not reached
- transforms missing in ours: ControlManipsGroup, EdgeLoft, LoftGroup, ManipsGroup, MaxLoft, MinLoft, NormalSurfaceUManip1, NormalSurfaceUManip2, NormalSurfaceUManip3, NormalSurfaceUManip4, NormalSurfaceUManip5, SubManipsGroup, SurfaceFlow1, curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, emitter1, locator1, loftedSurface1, loftedSurface2, loftedSurface3, loftedSurface4, loftedSurface5, offsetNurbsCurve1, offsetNurbsCurve1_1, offsetNurbsCurve2, offsetNurbsCurve2_1, offsetNurbsCurve3, offsetNurbsCurve3_1, offsetNurbsCurve4, offsetNurbsCurve4_1, offsetNurbsCurve5, offsetNurbsCurve5_1, offsetNurbsCurve6, offsetNurbsCurve6_1, offsetNurbsCurve7, offsetNurbsCurve7_1, offsetNurbsCurve8, offsetNurbsCurve8_1, offsetNurbsCurve9, offsetNurbsCurve9_1, offsetNurbsCurve10, offsetNurbsCurve10_1, particle1, rampResolutionPlane1, rampResolutionPlane2, rampResolutionPlane3, rampResolutionPlane4, rampResolutionPlane5, superDuplicatedSurface
- mesh rampResolutionPlaneShape1 missing in ours
- mesh rampResolutionPlaneShape2 missing in ours
- mesh rampResolutionPlaneShape3 missing in ours
- mesh rampResolutionPlaneShape4 missing in ours
- mesh rampResolutionPlaneShape5 missing in ours
- selection: Maya ['SurfaceFlow1'], ours ['sheet']

- note: known limit: Maya's Surface Flow is a MEL-built particle rig (an emitter, particle1 driven by per-particle expressions, lofted flow manipulator surfaces, ramp resolution planes, about 70 nodes); Blender particles have no per-particle expressions or flow manipulators

### 2518_md_assign_new_set: PASS

Mesh Display > Assign New Set (AssignNewSet: a vertex bake set) to a selected sphere.


### 251_blendshape_two_targets: PASS

blendShape with two targets raise and shift (weights 0.3 and 0.6, set with blendShape -e -w).

Issues: #137


### 2521_sh_add_selection_combination: PASS

Shape Editor > Create > Add Selection as Combination Target (a third target driven by targets 0 and 1).


### 2525_vi_update_snapshot: PASS

Visualize > Update Snapshot (UpdateSnapshot) of an animation snapshot after a key changes.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2526_vi_bm_delete: PASS

Visualize > Time Slider Bookmarks > Delete (DeleteCurrentBookmark) at frame 15.


### 2527_vi_bm_delete_all: PASS

Visualize > Time Slider Bookmarks > Delete All Bookmarks (DeleteAllBookmarks).


### 2528_ge_set_curve_colors: PASS

Graph Editor > Edit > Set Curve Colors (the curve's useCurveColor on, curveColor).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2529_pb_play: PASS

Playback > Play (PlaybackForward), then the play state.


### 252_nonlinear_bend: PASS

Deform > Nonlinear > Bend (nonLinear -type bend -curvature 90) on a 4-unit, 8-span cylinder: deformed points.

Issues: #379, #457


### 2530_pb_backward: PASS

Playback > Backward (PlaybackBackward), then the play state.


### 2531_pb_stop: PASS

Playback > Stop (PlaybackStop), then the play state.


### 2532_fi_archive_scene: LIMIT

File > Archive Scene (ArchiveScene) of a saved scene: the zip file next to it.

- query out_names: Maya ('arch.ma', 'workspace.mel'), ours ()
- query out_zip: Maya True, ours False

- note: known limit: the kit has no Maya ASCII writer: file -save of arch.ma writes arch.blend, so the archive is arch.blend.zip holding arch.blend and workspace.mel

### 2533_cr_stereo_camera: PASS

Create > Cameras > Stereo Camera (stereoCameraRig.createStereoCameraRig): the rig and its three cameras.


### 2534_nh_delete_entire_hair_system: PASS

nHair > Delete Entire Hair System (DeleteEntireHairSystem) of a selected hair system.


### 2535_nh_delete_hair: PASS

nHair > Delete Hair (DeleteHair) of two selected follicles.


### 253_nonlinear_twist: PASS

Deform > Nonlinear > Twist (nonLinear -type twist -endAngle 90) on a 4-unit, 8-span cylinder.

Issues: #457


### 2542_nh_set_start_position_from_current: PASS

nHair > Set Start Position > From Current (SetHairStartPositionFromCurrent) of a selected hair system: the follicle's curves.


### 2543_nh_set_start_position_from_rest: PASS

nHair > Set Start Position > From Rest (SetHairStartPositionFromRest) of a selected hair system: the follicle's curves.


### 2544_nh_set_rest_position_from_start: PASS

nHair > Set Rest Position > From Start (SetHairRestPositionFromStart) of a selected hair system: the follicle's curves.


### 2545_nh_set_rest_position_from_current: PASS

nHair > Set Rest Position > From Current (SetHairRestPositionFromCurrent) of a selected hair system: the follicle's curves.


### 2546_nh_convert_follicles: PASS

nHair > Convert Selection > To Follicles (ConvertHairSelectionToFollicles) of the selected hair system.


### 2547_nh_convert_start_curves: PASS

nHair > Convert Selection > To Start Curves (ConvertHairSelectionToStartCurves) of the selected hair system.


### 2548_nh_convert_rest_curves: PASS

nHair > Convert Selection > To Rest Curves (ConvertHairSelectionToRestCurves) of the selected hair system.


### 2549_nh_convert_hair_systems: PASS

nHair > Convert Selection > To Hair Systems (ConvertHairSelectionToHairSystems) of the selected hair system.


### 254_nonlinear_bend_bounds: PASS

Bend deformer with lowBound 0, highBound 1, curvature 45 (only the upper half bends).

Issues: #379, #457


### 2550_nh_randomize_follicles: LIMIT

nHair > Randomize Follicles (RandomizeFollicles, default options) of the selected follicles.

- query out_uv: Maya (0.1957, 0.0874), ours (0.1863, 0.069)
- curve1 rotate_pivot_wsX: Maya -0.881, ours -0.9139; rotate_pivot_wsZ: Maya 0.8385, ours 0.8331
- curve1 world position: Maya (-0.881, -1.862e-16, 0.8385), ours (-0.9139, -6.29e-08, 0.8331)
- curve2 rotate_pivot_wsX: Maya -0.9055, ours -0.9194; rotate_pivot_wsZ: Maya 0.6292, ours 0.6581
- curve2 world position: Maya (-0.9055, -1.397e-16, 0.6292), ours (-0.9194, -4.968e-08, 0.6581)
- curve3 rotate_pivot_wsX: Maya -0.8638, ours -0.8917; rotate_pivot_wsZ: Maya 0.3926, ours 0.3688
- curve3 world position: Maya (-0.8638, -8.717e-17, 0.3926), ours (-0.8917, -2.785e-08, 0.3688)
- curve4 rotate_pivot_wsX: Maya -0.8825, ours -0.8417; rotate_pivot_wsZ: Maya 0.1566, ours 0.0779
- curve4 world position: Maya (-0.8825, -3.476e-17, 0.1566), ours (-0.8417, -5.883e-09, 0.0779)
- curve5 rotate_pivot_wsX: Maya -0.8397, ours -0.8777; rotate_pivot_wsZ: Maya -0.1491, ours -0.1424
- curve5 world position: Maya (-0.8397, 3.311e-17, -0.1491), ours (-0.8777, 1.075e-08, -0.1424)
- curve6 rotate_pivot_wsX: Maya -0.9061, ours -0.8932; rotate_pivot_wsZ: Maya -0.3721, ours -0.3765
- curve6 world position: Maya (-0.9061, 8.261e-17, -0.3721), ours (-0.8932, 2.843e-08, -0.3765)
- curve7 rotate_pivot_wsX: Maya -0.8487, ours -0.9213; rotate_pivot_wsZ: Maya -0.6328, ours -0.6497
- curve7 world position: Maya (-0.8487, 1.405e-16, -0.6328), ours (-0.9213, 4.905e-08, -0.6497)
- curve8 rotate_pivot_wsX: Maya -0.8856, ours -0.8591; rotate_pivot_wsZ: Maya -0.8818, ours -0.8864
- curve8 world position: Maya (-0.8856, 1.958e-16, -0.8818), ours (-0.8591, 6.692e-08, -0.8864)
- curve9 rotate_pivot_wsX: Maya -0.6085, ours -0.6274; rotate_pivot_wsZ: Maya 0.8252, ours 0.862
- curve9 world position: Maya (-0.6085, -1.832e-16, 0.8252), ours (-0.6274, -6.508e-08, 0.862)
- curve10 rotate_pivot_wsX: Maya -0.606, ours -0.6346; rotate_pivot_wsZ: Maya 0.6527, ours 0.583
- curve10 world position: Maya (-0.606, -1.449e-16, 0.6527), ours (-0.6346, -4.402e-08, 0.583)
- curve11 rotate_pivot_wsX: Maya -0.6293, ours -0.6733; rotate_pivot_wsZ: Maya 0.3638, ours 0.3262
- curve11 world position: Maya (-0.6293, -8.079e-17, 0.3638), ours (-0.6733, -2.463e-08, 0.3262)
- curve12 rotate_pivot_wsX: Maya -0.6154, ours -0.6046; rotate_pivot_wsZ: Maya 0.0882, ours 0.0946
- curve12 world position: Maya (-0.6154, -1.959e-17, 0.0882), ours (-0.6046, -7.142e-09, 0.0946)
- curve13 rotate_pivot_wsX: Maya -0.6323, ours -0.5947; rotate_pivot_wsZ: Maya -0.0782, ours -0.0951
- curve13 world position: Maya (-0.6323, 1.736e-17, -0.0782), ours (-0.5947, 7.183e-09, -0.0951)
- curve14 rotate_pivot_wsX: Maya -0.609, ours -0.5931; rotate_pivot_wsZ: Maya -0.3452, ours -0.3903
- curve14 world position: Maya (-0.609, 7.666e-17, -0.3452), ours (-0.5931, 2.947e-08, -0.3903)
- curve15 rotate_pivot_wsX: Maya -0.6496, ours -0.6603; rotate_pivot_wsZ: Maya -0.6299, ours -0.6611
- curve15 world position: Maya (-0.6496, 1.399e-16, -0.6299), ours (-0.6603, 4.991e-08, -0.6611)
- curve16 rotate_pivot_wsX: Maya -0.5763, ours -0.631; rotate_pivot_wsZ: Maya -0.8825, ours -0.8971
- curve16 world position: Maya (-0.5763, 1.96e-16, -0.8825), ours (-0.631, 6.773e-08, -0.8971)
- curve17 rotate_pivot_wsX: Maya -0.4191, ours -0.4166; rotate_pivot_wsZ: Maya 0.8685, ours 0.8571
- curve17 world position: Maya (-0.4191, -1.928e-16, 0.8685), ours (-0.4166, -6.471e-08, 0.8571)
- curve18 rotate_pivot_wsX: Maya -0.3861, ours -0.4245; rotate_pivot_wsZ: Maya 0.6635, ours 0.6686
- curve18 world position: Maya (-0.3861, -1.473e-16, 0.6635), ours (-0.4245, -5.048e-08, 0.6686)
- curve19 rotate_pivot_wsX: Maya -0.405, ours -0.4145; rotate_pivot_wsZ: Maya 0.4012, ours 0.4204
- curve19 world position: Maya (-0.405, -8.908e-17, 0.4012), ours (-0.4145, -3.174e-08, 0.4204)
- curve20 rotate_pivot_wsX: Maya -0.3927, ours -0.3661; rotate_pivot_wsZ: Maya 0.1601, ours 0.1531
- curve20 world position: Maya (-0.3927, -3.555e-17, 0.1601), ours (-0.3661, -1.156e-08, 0.1531)
- curve21 rotate_pivot_wsX: Maya -0.3305, ours -0.4053; rotate_pivot_wsZ: Maya -0.1703, ours -0.1565
- curve21 world position: Maya (-0.3305, 3.782e-17, -0.1703), ours (-0.4053, 1.182e-08, -0.1565)
- curve22 rotate_pivot_wsX: Maya -0.3808, ours -0.348; rotate_pivot_wsZ: Maya -0.3325, ours -0.3647
- curve22 world position: Maya (-0.3808, 7.383e-17, -0.3325), ours (-0.348, 2.753e-08, -0.3647)
- curve23 rotate_pivot_wsX: Maya -0.3516, ours -0.4036; rotate_pivot_wsZ: Maya -0.6318, ours -0.6492
- curve23 world position: Maya (-0.3516, 1.403e-16, -0.6318), ours (-0.4036, 4.902e-08, -0.6492)
- curve24 rotate_pivot_wsX: Maya -0.3496, ours -0.37; rotate_pivot_wsZ: Maya -0.9042, ours -0.8609
- curve24 world position: Maya (-0.3496, 2.008e-16, -0.9042), ours (-0.37, 6.499e-08, -0.8609)
- curve25 rotate_pivot_wsX: Maya -0.1104, ours -0.1443; rotate_pivot_wsZ: Maya 0.8434, ours 0.8886
- curve25 world position: Maya (-0.1104, -1.873e-16, 0.8434), ours (-0.1443, -6.709e-08, 0.8886)
- curve26 rotate_pivot_wsX: Maya -0.1659, ours -0.1263; rotate_pivot_wsZ: Maya 0.5979, ours 0.6571
- curve26 world position: Maya (-0.1659, -1.328e-16, 0.5979), ours (-0.1263, -4.961e-08, 0.6571)
- curve27 rotate_pivot_wsX: Maya -0.1386, ours -0.1748; rotate_pivot_wsZ: Maya 0.3834, ours 0.3785
- curve27 world position: Maya (-0.1386, -8.513e-17, 0.3834), ours (-0.1748, -2.857e-08, 0.3785)
- curve28 rotate_pivot_wsX: Maya -0.099, ours -0.1537; rotate_pivot_wsZ: Maya 0.1683, ours 0.1694
- curve28 world position: Maya (-0.099, -3.736e-17, 0.1683), ours (-0.1537, -1.279e-08, 0.1694)
- curve29 rotate_pivot_wsX: Maya -0.1195, ours -0.1469; rotate_pivot_wsZ: Maya -0.1151, ours -0.1423
- curve29 world position: Maya (-0.1195, 2.555e-17, -0.1151), ours (-0.1469, 1.074e-08, -0.1423)
- curve30 rotate_pivot_wsX: Maya -0.1647, ours -0.0921; rotate_pivot_wsZ: Maya -0.4044, ours -0.328
- curve30 world position: Maya (-0.1647, 8.98e-17, -0.4044), ours (-0.0921, 2.476e-08, -0.328)
- curve31 rotate_pivot_wsX: Maya -0.1242, ours -0.0944; rotate_pivot_wsZ: Maya -0.6442, ours -0.6053
- curve31 world position: Maya (-0.1242, 1.43e-16, -0.6442), ours (-0.0944, 4.57e-08, -0.6053)
- curve32 rotate_pivot_wsX: Maya -0.0845, ours -0.0893; rotate_pivot_wsZ: Maya -0.8736, ours -0.9137
- curve32 world position: Maya (-0.0845, 1.94e-16, -0.8736), ours (-0.0893, 6.898e-08, -0.9137)
- curve33 rotate_pivot_wsX: Maya 0.1406, ours 0.1049; rotate_pivot_wsZ: Maya 0.8809, ours 0.8608
- curve33 world position: Maya (0.1406, -1.956e-16, 0.8809), ours (0.1049, -6.499e-08, 0.8608)
- curve34 rotate_pivot_wsX: Maya 0.0794, ours 0.1319; rotate_pivot_wsZ: Maya 0.6102, ours 0.6513
- curve34 world position: Maya (0.0794, -1.355e-16, 0.6102), ours (0.1319, -4.917e-08, 0.6513)
- curve35 rotate_pivot_wsX: Maya 0.1185, ours 0.1712; rotate_pivot_wsZ: Maya 0.3642, ours 0.3594
- curve35 world position: Maya (0.1185, -8.087e-17, 0.3642), ours (0.1712, -2.713e-08, 0.3594)
- curve36 rotate_pivot_wsX: Maya 0.101, ours 0.1699; rotate_pivot_wsZ: Maya 0.1366, ours 0.1601
- curve36 world position: Maya (0.101, -3.034e-17, 0.1366), ours (0.1699, -1.209e-08, 0.1601)
- curve37 rotate_pivot_wsX: Maya 0.1658, ours 0.1008; rotate_pivot_wsZ: Maya -0.1103, ours -0.1671
- curve37 world position: Maya (0.1658, 2.449e-17, -0.1103), ours (0.1008, 1.262e-08, -0.1671)
- curve38 rotate_pivot_wsX: Maya 0.1749, ours 0.1051; rotate_pivot_wsZ: Maya -0.3274, ours -0.3623
- curve38 world position: Maya (0.1749, 7.269e-17, -0.3274), ours (0.1051, 2.735e-08, -0.3623)
- curve39 rotate_pivot_wsX: Maya 0.1438, ours 0.1024; rotate_pivot_wsZ: Maya -0.6196, ours -0.6577
- curve39 world position: Maya (0.1438, 1.376e-16, -0.6196), ours (0.1024, 4.965e-08, -0.6577)
- curve40 rotate_pivot_wsX: Maya 0.1691, ours 0.1048; rotate_pivot_wsZ: Maya -0.8295, ours -0.8377
- curve40 world position: Maya (0.1691, 1.842e-16, -0.8295), ours (0.1048, 6.325e-08, -0.8377)
- curve41 rotate_pivot_wsX: Maya 0.3997, ours 0.3785; rotate_pivot_wsZ: Maya 0.9198, ours 0.8578
- curve41 world position: Maya (0.3997, -2.042e-16, 0.9198), ours (0.3785, -6.476e-08, 0.8578)
- curve42 rotate_pivot_wsX: Maya 0.3636, ours 0.4093; rotate_pivot_wsZ: Maya 0.6685, ours 0.5927
- curve42 world position: Maya (0.3636, -1.484e-16, 0.6685), ours (0.4093, -4.475e-08, 0.5927)
- curve43 rotate_pivot_wsX: Maya 0.345, ours 0.4231; rotate_pivot_wsZ: Maya 0.3376, ours 0.3521
- curve43 world position: Maya (0.345, -7.496e-17, 0.3376), ours (0.4231, -2.658e-08, 0.3521)
- curve44 rotate_pivot_wsX: Maya 0.3324, ours 0.3359; rotate_pivot_wsZ: Maya 0.158, ours 0.1422
- curve44 world position: Maya (0.3324, -3.509e-17, 0.158), ours (0.3359, -1.073e-08, 0.1422)
- curve45 rotate_pivot_wsX: Maya 0.3515, ours 0.3873; rotate_pivot_wsZ: Maya -0.1373, ours -0.0878
- curve45 world position: Maya (0.3515, 3.048e-17, -0.1373), ours (0.3873, 6.63e-09, -0.0878)
- curve46 rotate_pivot_wsX: Maya 0.3868, ours 0.3641; rotate_pivot_wsZ: Maya -0.3924, ours -0.3637
- curve46 world position: Maya (0.3868, 8.713e-17, -0.3924), ours (0.3641, 2.746e-08, -0.3637)
- curve47 rotate_pivot_wsX: Maya 0.3907, ours 0.3386; rotate_pivot_wsZ: Maya -0.5755, ours -0.6168
- curve47 world position: Maya (0.3907, 1.278e-16, -0.5755), ours (0.3386, 4.656e-08, -0.6168)
- curve48 rotate_pivot_wsX: Maya 0.3828, ours 0.3929; rotate_pivot_wsZ: Maya -0.8455, ours -0.918
- curve48 world position: Maya (0.3828, 1.877e-16, -0.8455), ours (0.3929, 6.931e-08, -0.918)
- curve49 rotate_pivot_wsX: Maya 0.6421, ours 0.5922; rotate_pivot_wsZ: Maya 0.8514, ours 0.8267
- curve49 world position: Maya (0.6421, -1.891e-16, 0.8514), ours (0.5922, -6.241e-08, 0.8267)
- curve50 rotate_pivot_wsX: Maya 0.598, ours 0.6517; rotate_pivot_wsZ: Maya 0.6486, ours 0.6058
- curve50 world position: Maya (0.598, -1.44e-16, 0.6486), ours (0.6517, -4.574e-08, 0.6058)
- curve51 rotate_pivot_wsX: Maya 0.617, ours 0.6226; rotate_pivot_wsZ: Maya 0.4233, ours 0.3686
- curve51 world position: Maya (0.617, -9.399e-17, 0.4233), ours (0.6226, -2.783e-08, 0.3686)
- curve52 rotate_pivot_wsX: Maya 0.6352, ours 0.5833; rotate_pivot_wsZ: Maya 0.0794, ours 0.1453
- curve52 world position: Maya (0.6352, -1.763e-17, 0.0794), ours (0.5833, -1.097e-08, 0.1453)
- curve53 rotate_pivot_wsX: Maya 0.6335, ours 0.5775; rotate_pivot_wsZ: Maya -0.0852, ours -0.1739
- curve53 world position: Maya (0.6335, 1.891e-17, -0.0852), ours (0.5775, 1.313e-08, -0.1739)
- curve54 rotate_pivot_wsX: Maya 0.6219, ours 0.6112; rotate_pivot_wsZ: Maya -0.3741, ours -0.39
- curve54 world position: Maya (0.6219, 8.307e-17, -0.3741), ours (0.6112, 2.945e-08, -0.39)
- curve55 rotate_pivot_wsX: Maya 0.6386, ours 0.6504; rotate_pivot_wsZ: Maya -0.6227, ours -0.622
- curve55 world position: Maya (0.6386, 1.383e-16, -0.6227), ours (0.6504, 4.696e-08, -0.622)
- curve56 rotate_pivot_wsX: Maya 0.5759, ours 0.6729; rotate_pivot_wsZ: Maya -0.9177, ours -0.9231
- curve56 world position: Maya (0.5759, 2.038e-16, -0.9177), ours (0.6729, 6.969e-08, -0.9231)
- curve57 rotate_pivot_wsX: Maya 0.8908, ours 0.8738; rotate_pivot_wsZ: Maya 0.9187, ours 0.9204
- curve57 world position: Maya (0.8908, -2.04e-16, 0.9187), ours (0.8738, -6.949e-08, 0.9204)
- curve58 rotate_pivot_wsX: Maya 0.8893, ours 0.9033; rotate_pivot_wsZ: Maya 0.6362, ours 0.6237
- curve58 world position: Maya (0.8893, -1.413e-16, 0.6362), ours (0.9033, -4.709e-08, 0.6237)
- curve59 rotate_pivot_wsX: Maya 0.914, ours 0.8272; rotate_pivot_wsZ: Maya 0.4091, ours 0.3524
- curve59 world position: Maya (0.914, -9.083e-17, 0.4091), ours (0.8272, -2.66e-08, 0.3524)
- curve60 rotate_pivot_wsX: Maya 0.8386, ours 0.8855; rotate_pivot_wsZ: Maya 0.0856, ours 0.0773
- curve60 world position: Maya (0.8386, -1.901e-17, 0.0856), ours (0.8855, -5.835e-09, 0.0773)
- curve61 rotate_pivot_wsX: Maya 0.8315, ours 0.8848; rotate_pivot_wsZ: Maya -0.1086, ours -0.1158
- curve61 world position: Maya (0.8315, 2.411e-17, -0.1086), ours (0.8848, 8.74e-09, -0.1158)
- curve62 rotate_pivot_wsX: Maya 0.8802, ours 0.8365; rotate_pivot_wsZ: Maya -0.3653, ours -0.3412
- curve62 world position: Maya (0.8802, 8.111e-17, -0.3653), ours (0.8365, 2.576e-08, -0.3412)
- curve63 rotate_pivot_wsX: Maya 0.9208, ours 0.8987; rotate_pivot_wsZ: Maya -0.6491, ours -0.6583
- curve63 world position: Maya (0.9208, 1.441e-16, -0.6491), ours (0.8987, 4.97e-08, -0.6583)
- curve64 rotate_pivot_wsX: Maya 0.8941, ours 0.86; rotate_pivot_wsZ: Maya -0.8445, ours -0.8814
- curve64 world position: Maya (0.8941, 1.875e-16, -0.8445), ours (0.86, 6.655e-08, -0.8814)
- scalpFollicle606 translateX: Maya -0.881, ours -0.9139; translateZ: Maya 0.8385, ours 0.8331
- scalpFollicle606 rotate_pivot_wsX: Maya -0.881, ours -0.9139; rotate_pivot_wsZ: Maya 0.8385, ours 0.8331
- scalpFollicle606 world position: Maya (-0.881, -1.862e-16, 0.8385), ours (-0.9139, -6.29e-08, 0.8331)
- scalpFollicle619 translateX: Maya -0.9055, ours -0.9194; translateZ: Maya 0.6292, ours 0.6581
- scalpFollicle619 rotate_pivot_wsX: Maya -0.9055, ours -0.9194; rotate_pivot_wsZ: Maya 0.6292, ours 0.6581
- scalpFollicle619 world position: Maya (-0.9055, -1.397e-16, 0.6292), ours (-0.9194, -4.968e-08, 0.6581)
- scalpFollicle631 translateX: Maya -0.8638, ours -0.8917; translateZ: Maya 0.3926, ours 0.3688
- scalpFollicle631 rotate_pivot_wsX: Maya -0.8638, ours -0.8917; rotate_pivot_wsZ: Maya 0.3926, ours 0.3688
- scalpFollicle631 world position: Maya (-0.8638, -8.717e-17, 0.3926), ours (-0.8917, -2.785e-08, 0.3688)
- scalpFollicle643 translateX: Maya -0.8825, ours -0.8417; translateZ: Maya 0.1566, ours 0.0779
- scalpFollicle643 rotate_pivot_wsX: Maya -0.8825, ours -0.8417; rotate_pivot_wsZ: Maya 0.1566, ours 0.0779
- scalpFollicle643 world position: Maya (-0.8825, -3.476e-17, 0.1566), ours (-0.8417, -5.883e-09, 0.0779)
- scalpFollicle656 translateX: Maya -0.8397, ours -0.8777; translateZ: Maya -0.1491, ours -0.1424
- scalpFollicle656 rotate_pivot_wsX: Maya -0.8397, ours -0.8777; rotate_pivot_wsZ: Maya -0.1491, ours -0.1424
- scalpFollicle656 world position: Maya (-0.8397, 3.311e-17, -0.1491), ours (-0.8777, 1.075e-08, -0.1424)
- scalpFollicle668 translateX: Maya -0.9061, ours -0.8932; translateZ: Maya -0.3721, ours -0.3765
- scalpFollicle668 rotate_pivot_wsX: Maya -0.9061, ours -0.8932; rotate_pivot_wsZ: Maya -0.3721, ours -0.3765
- scalpFollicle668 world position: Maya (-0.9061, 8.261e-17, -0.3721), ours (-0.8932, 2.843e-08, -0.3765)
- scalpFollicle680 translateX: Maya -0.8487, ours -0.9213; translateZ: Maya -0.6328, ours -0.6497
- scalpFollicle680 rotate_pivot_wsX: Maya -0.8487, ours -0.9213; rotate_pivot_wsZ: Maya -0.6328, ours -0.6497
- scalpFollicle680 world position: Maya (-0.8487, 1.405e-16, -0.6328), ours (-0.9213, 4.905e-08, -0.6497)
- scalpFollicle693 translateX: Maya -0.8856, ours -0.8591; translateZ: Maya -0.8818, ours -0.8864
- scalpFollicle693 rotate_pivot_wsX: Maya -0.8856, ours -0.8591; rotate_pivot_wsZ: Maya -0.8818, ours -0.8864
- scalpFollicle693 world position: Maya (-0.8856, 1.958e-16, -0.8818), ours (-0.8591, 6.692e-08, -0.8864)
- scalpFollicle1906 translateX: Maya -0.6085, ours -0.6274; translateZ: Maya 0.8252, ours 0.862
- scalpFollicle1906 rotate_pivot_wsX: Maya -0.6085, ours -0.6274; rotate_pivot_wsZ: Maya 0.8252, ours 0.862
- scalpFollicle1906 world position: Maya (-0.6085, -1.832e-16, 0.8252), ours (-0.6274, -6.508e-08, 0.862)
- scalpFollicle1919 translateX: Maya -0.606, ours -0.6346; translateZ: Maya 0.6527, ours 0.583
- scalpFollicle1919 rotate_pivot_wsX: Maya -0.606, ours -0.6346; rotate_pivot_wsZ: Maya 0.6527, ours 0.583
- scalpFollicle1919 world position: Maya (-0.606, -1.449e-16, 0.6527), ours (-0.6346, -4.402e-08, 0.583)
- scalpFollicle1931 translateX: Maya -0.6293, ours -0.6733; translateZ: Maya 0.3638, ours 0.3262
- scalpFollicle1931 rotate_pivot_wsX: Maya -0.6293, ours -0.6733; rotate_pivot_wsZ: Maya 0.3638, ours 0.3262
- scalpFollicle1931 world position: Maya (-0.6293, -8.079e-17, 0.3638), ours (-0.6733, -2.463e-08, 0.3262)
- scalpFollicle1943 translateX: Maya -0.6154, ours -0.6046; translateZ: Maya 0.0882, ours 0.0946
- scalpFollicle1943 rotate_pivot_wsX: Maya -0.6154, ours -0.6046; rotate_pivot_wsZ: Maya 0.0882, ours 0.0946
- scalpFollicle1943 world position: Maya (-0.6154, -1.959e-17, 0.0882), ours (-0.6046, -7.142e-09, 0.0946)
- scalpFollicle1956 translateX: Maya -0.6323, ours -0.5947; translateZ: Maya -0.0782, ours -0.0951
- scalpFollicle1956 rotate_pivot_wsX: Maya -0.6323, ours -0.5947; rotate_pivot_wsZ: Maya -0.0782, ours -0.0951
- scalpFollicle1956 world position: Maya (-0.6323, 1.736e-17, -0.0782), ours (-0.5947, 7.183e-09, -0.0951)
- scalpFollicle1968 translateX: Maya -0.609, ours -0.5931; translateZ: Maya -0.3452, ours -0.3903
- scalpFollicle1968 rotate_pivot_wsX: Maya -0.609, ours -0.5931; rotate_pivot_wsZ: Maya -0.3452, ours -0.3903
- scalpFollicle1968 world position: Maya (-0.609, 7.666e-17, -0.3452), ours (-0.5931, 2.947e-08, -0.3903)
- scalpFollicle1980 translateX: Maya -0.6496, ours -0.6603; translateZ: Maya -0.6299, ours -0.6611
- scalpFollicle1980 rotate_pivot_wsX: Maya -0.6496, ours -0.6603; rotate_pivot_wsZ: Maya -0.6299, ours -0.6611
- scalpFollicle1980 world position: Maya (-0.6496, 1.399e-16, -0.6299), ours (-0.6603, 4.991e-08, -0.6611)
- scalpFollicle1993 translateX: Maya -0.5763, ours -0.631; translateZ: Maya -0.8825, ours -0.8971
- scalpFollicle1993 rotate_pivot_wsX: Maya -0.5763, ours -0.631; rotate_pivot_wsZ: Maya -0.8825, ours -0.8971
- scalpFollicle1993 world position: Maya (-0.5763, 1.96e-16, -0.8825), ours (-0.631, 6.773e-08, -0.8971)
- scalpFollicle3106 translateX: Maya -0.4191, ours -0.4166; translateZ: Maya 0.8685, ours 0.8571
- scalpFollicle3106 rotate_pivot_wsX: Maya -0.4191, ours -0.4166; rotate_pivot_wsZ: Maya 0.8685, ours 0.8571
- scalpFollicle3106 world position: Maya (-0.4191, -1.928e-16, 0.8685), ours (-0.4166, -6.471e-08, 0.8571)
- scalpFollicle3119 translateX: Maya -0.3861, ours -0.4245; translateZ: Maya 0.6635, ours 0.6686
- scalpFollicle3119 rotate_pivot_wsX: Maya -0.3861, ours -0.4245; rotate_pivot_wsZ: Maya 0.6635, ours 0.6686
- scalpFollicle3119 world position: Maya (-0.3861, -1.473e-16, 0.6635), ours (-0.4245, -5.048e-08, 0.6686)
- scalpFollicle3131 translateX: Maya -0.405, ours -0.4145; translateZ: Maya 0.4012, ours 0.4204
- scalpFollicle3131 rotate_pivot_wsX: Maya -0.405, ours -0.4145; rotate_pivot_wsZ: Maya 0.4012, ours 0.4204
- scalpFollicle3131 world position: Maya (-0.405, -8.908e-17, 0.4012), ours (-0.4145, -3.174e-08, 0.4204)
- scalpFollicle3143 translateX: Maya -0.3927, ours -0.3661; translateZ: Maya 0.1601, ours 0.1531
- scalpFollicle3143 rotate_pivot_wsX: Maya -0.3927, ours -0.3661; rotate_pivot_wsZ: Maya 0.1601, ours 0.1531
- scalpFollicle3143 world position: Maya (-0.3927, -3.555e-17, 0.1601), ours (-0.3661, -1.156e-08, 0.1531)
- scalpFollicle3156 translateX: Maya -0.3305, ours -0.4053; translateZ: Maya -0.1703, ours -0.1565
- scalpFollicle3156 rotate_pivot_wsX: Maya -0.3305, ours -0.4053; rotate_pivot_wsZ: Maya -0.1703, ours -0.1565
- scalpFollicle3156 world position: Maya (-0.3305, 3.782e-17, -0.1703), ours (-0.4053, 1.182e-08, -0.1565)
- scalpFollicle3168 translateX: Maya -0.3808, ours -0.348; translateZ: Maya -0.3325, ours -0.3647
- scalpFollicle3168 rotate_pivot_wsX: Maya -0.3808, ours -0.348; rotate_pivot_wsZ: Maya -0.3325, ours -0.3647
- scalpFollicle3168 world position: Maya (-0.3808, 7.383e-17, -0.3325), ours (-0.348, 2.753e-08, -0.3647)
- scalpFollicle3180 translateX: Maya -0.3516, ours -0.4036; translateZ: Maya -0.6318, ours -0.6492
- scalpFollicle3180 rotate_pivot_wsX: Maya -0.3516, ours -0.4036; rotate_pivot_wsZ: Maya -0.6318, ours -0.6492
- scalpFollicle3180 world position: Maya (-0.3516, 1.403e-16, -0.6318), ours (-0.4036, 4.902e-08, -0.6492)
- scalpFollicle3193 translateX: Maya -0.3496, ours -0.37; translateZ: Maya -0.9042, ours -0.8609
- scalpFollicle3193 rotate_pivot_wsX: Maya -0.3496, ours -0.37; rotate_pivot_wsZ: Maya -0.9042, ours -0.8609
- scalpFollicle3193 world position: Maya (-0.3496, 2.008e-16, -0.9042), ours (-0.37, 6.499e-08, -0.8609)
- scalpFollicle4306 translateX: Maya -0.1104, ours -0.1443; translateZ: Maya 0.8434, ours 0.8886
- scalpFollicle4306 rotate_pivot_wsX: Maya -0.1104, ours -0.1443; rotate_pivot_wsZ: Maya 0.8434, ours 0.8886
- scalpFollicle4306 world position: Maya (-0.1104, -1.873e-16, 0.8434), ours (-0.1443, -6.709e-08, 0.8886)
- scalpFollicle4319 translateX: Maya -0.1659, ours -0.1263; translateZ: Maya 0.5979, ours 0.6571
- scalpFollicle4319 rotate_pivot_wsX: Maya -0.1659, ours -0.1263; rotate_pivot_wsZ: Maya 0.5979, ours 0.6571
- scalpFollicle4319 world position: Maya (-0.1659, -1.328e-16, 0.5979), ours (-0.1263, -4.961e-08, 0.6571)
- scalpFollicle4331 translateX: Maya -0.1386, ours -0.1748; translateZ: Maya 0.3834, ours 0.3785
- scalpFollicle4331 rotate_pivot_wsX: Maya -0.1386, ours -0.1748; rotate_pivot_wsZ: Maya 0.3834, ours 0.3785
- scalpFollicle4331 world position: Maya (-0.1386, -8.513e-17, 0.3834), ours (-0.1748, -2.857e-08, 0.3785)
- scalpFollicle4343 translateX: Maya -0.099, ours -0.1537; translateZ: Maya 0.1683, ours 0.1694
- scalpFollicle4343 rotate_pivot_wsX: Maya -0.099, ours -0.1537; rotate_pivot_wsZ: Maya 0.1683, ours 0.1694
- scalpFollicle4343 world position: Maya (-0.099, -3.736e-17, 0.1683), ours (-0.1537, -1.279e-08, 0.1694)
- scalpFollicle4356 translateX: Maya -0.1195, ours -0.1469; translateZ: Maya -0.1151, ours -0.1423
- scalpFollicle4356 rotate_pivot_wsX: Maya -0.1195, ours -0.1469; rotate_pivot_wsZ: Maya -0.1151, ours -0.1423
- scalpFollicle4356 world position: Maya (-0.1195, 2.555e-17, -0.1151), ours (-0.1469, 1.074e-08, -0.1423)
- scalpFollicle4368 translateX: Maya -0.1647, ours -0.0921; translateZ: Maya -0.4044, ours -0.328
- scalpFollicle4368 rotate_pivot_wsX: Maya -0.1647, ours -0.0921; rotate_pivot_wsZ: Maya -0.4044, ours -0.328
- scalpFollicle4368 world position: Maya (-0.1647, 8.98e-17, -0.4044), ours (-0.0921, 2.476e-08, -0.328)
- scalpFollicle4380 translateX: Maya -0.1242, ours -0.0944; translateZ: Maya -0.6442, ours -0.6053
- scalpFollicle4380 rotate_pivot_wsX: Maya -0.1242, ours -0.0944; rotate_pivot_wsZ: Maya -0.6442, ours -0.6053
- scalpFollicle4380 world position: Maya (-0.1242, 1.43e-16, -0.6442), ours (-0.0944, 4.57e-08, -0.6053)
- scalpFollicle4393 translateX: Maya -0.0845, ours -0.0893; translateZ: Maya -0.8736, ours -0.9137
- scalpFollicle4393 rotate_pivot_wsX: Maya -0.0845, ours -0.0893; rotate_pivot_wsZ: Maya -0.8736, ours -0.9137
- scalpFollicle4393 world position: Maya (-0.0845, 1.94e-16, -0.8736), ours (-0.0893, 6.898e-08, -0.9137)
- scalpFollicle5606 translateX: Maya 0.1406, ours 0.1049; translateZ: Maya 0.8809, ours 0.8608
- scalpFollicle5606 rotate_pivot_wsX: Maya 0.1406, ours 0.1049; rotate_pivot_wsZ: Maya 0.8809, ours 0.8608
- scalpFollicle5606 world position: Maya (0.1406, -1.956e-16, 0.8809), ours (0.1049, -6.499e-08, 0.8608)
- scalpFollicle5619 translateX: Maya 0.0794, ours 0.1319; translateZ: Maya 0.6102, ours 0.6513
- scalpFollicle5619 rotate_pivot_wsX: Maya 0.0794, ours 0.1319; rotate_pivot_wsZ: Maya 0.6102, ours 0.6513
- scalpFollicle5619 world position: Maya (0.0794, -1.355e-16, 0.6102), ours (0.1319, -4.917e-08, 0.6513)
- scalpFollicle5631 translateX: Maya 0.1185, ours 0.1712; translateZ: Maya 0.3642, ours 0.3594
- scalpFollicle5631 rotate_pivot_wsX: Maya 0.1185, ours 0.1712; rotate_pivot_wsZ: Maya 0.3642, ours 0.3594
- scalpFollicle5631 world position: Maya (0.1185, -8.087e-17, 0.3642), ours (0.1712, -2.713e-08, 0.3594)
- scalpFollicle5643 translateX: Maya 0.101, ours 0.1699; translateZ: Maya 0.1366, ours 0.1601
- scalpFollicle5643 rotate_pivot_wsX: Maya 0.101, ours 0.1699; rotate_pivot_wsZ: Maya 0.1366, ours 0.1601
- scalpFollicle5643 world position: Maya (0.101, -3.034e-17, 0.1366), ours (0.1699, -1.209e-08, 0.1601)
- scalpFollicle5656 translateX: Maya 0.1658, ours 0.1008; translateZ: Maya -0.1103, ours -0.1671
- scalpFollicle5656 rotate_pivot_wsX: Maya 0.1658, ours 0.1008; rotate_pivot_wsZ: Maya -0.1103, ours -0.1671
- scalpFollicle5656 world position: Maya (0.1658, 2.449e-17, -0.1103), ours (0.1008, 1.262e-08, -0.1671)
- scalpFollicle5668 translateX: Maya 0.1749, ours 0.1051; translateZ: Maya -0.3274, ours -0.3623
- scalpFollicle5668 rotate_pivot_wsX: Maya 0.1749, ours 0.1051; rotate_pivot_wsZ: Maya -0.3274, ours -0.3623
- scalpFollicle5668 world position: Maya (0.1749, 7.269e-17, -0.3274), ours (0.1051, 2.735e-08, -0.3623)
- scalpFollicle5680 translateX: Maya 0.1438, ours 0.1024; translateZ: Maya -0.6196, ours -0.6577
- scalpFollicle5680 rotate_pivot_wsX: Maya 0.1438, ours 0.1024; rotate_pivot_wsZ: Maya -0.6196, ours -0.6577
- scalpFollicle5680 world position: Maya (0.1438, 1.376e-16, -0.6196), ours (0.1024, 4.965e-08, -0.6577)
- scalpFollicle5693 translateX: Maya 0.1691, ours 0.1048; translateZ: Maya -0.8295, ours -0.8377
- scalpFollicle5693 rotate_pivot_wsX: Maya 0.1691, ours 0.1048; rotate_pivot_wsZ: Maya -0.8295, ours -0.8377
- scalpFollicle5693 world position: Maya (0.1691, 1.842e-16, -0.8295), ours (0.1048, 6.325e-08, -0.8377)
- scalpFollicle6806 translateX: Maya 0.3997, ours 0.3785; translateZ: Maya 0.9198, ours 0.8578
- scalpFollicle6806 rotate_pivot_wsX: Maya 0.3997, ours 0.3785; rotate_pivot_wsZ: Maya 0.9198, ours 0.8578
- scalpFollicle6806 world position: Maya (0.3997, -2.042e-16, 0.9198), ours (0.3785, -6.476e-08, 0.8578)
- scalpFollicle6819 translateX: Maya 0.3636, ours 0.4093; translateZ: Maya 0.6685, ours 0.5927
- scalpFollicle6819 rotate_pivot_wsX: Maya 0.3636, ours 0.4093; rotate_pivot_wsZ: Maya 0.6685, ours 0.5927
- scalpFollicle6819 world position: Maya (0.3636, -1.484e-16, 0.6685), ours (0.4093, -4.475e-08, 0.5927)
- scalpFollicle6831 translateX: Maya 0.345, ours 0.4231; translateZ: Maya 0.3376, ours 0.3521
- scalpFollicle6831 rotate_pivot_wsX: Maya 0.345, ours 0.4231; rotate_pivot_wsZ: Maya 0.3376, ours 0.3521
- scalpFollicle6831 world position: Maya (0.345, -7.496e-17, 0.3376), ours (0.4231, -2.658e-08, 0.3521)
- scalpFollicle6843 translateX: Maya 0.3324, ours 0.3359; translateZ: Maya 0.158, ours 0.1422
- scalpFollicle6843 rotate_pivot_wsX: Maya 0.3324, ours 0.3359; rotate_pivot_wsZ: Maya 0.158, ours 0.1422
- scalpFollicle6843 world position: Maya (0.3324, -3.509e-17, 0.158), ours (0.3359, -1.073e-08, 0.1422)
- scalpFollicle6856 translateX: Maya 0.3515, ours 0.3873; translateZ: Maya -0.1373, ours -0.0878
- scalpFollicle6856 rotate_pivot_wsX: Maya 0.3515, ours 0.3873; rotate_pivot_wsZ: Maya -0.1373, ours -0.0878
- scalpFollicle6856 world position: Maya (0.3515, 3.048e-17, -0.1373), ours (0.3873, 6.63e-09, -0.0878)
- scalpFollicle6868 translateX: Maya 0.3868, ours 0.3641; translateZ: Maya -0.3924, ours -0.3637
- scalpFollicle6868 rotate_pivot_wsX: Maya 0.3868, ours 0.3641; rotate_pivot_wsZ: Maya -0.3924, ours -0.3637
- scalpFollicle6868 world position: Maya (0.3868, 8.713e-17, -0.3924), ours (0.3641, 2.746e-08, -0.3637)
- scalpFollicle6880 translateX: Maya 0.3907, ours 0.3386; translateZ: Maya -0.5755, ours -0.6168
- scalpFollicle6880 rotate_pivot_wsX: Maya 0.3907, ours 0.3386; rotate_pivot_wsZ: Maya -0.5755, ours -0.6168
- scalpFollicle6880 world position: Maya (0.3907, 1.278e-16, -0.5755), ours (0.3386, 4.656e-08, -0.6168)
- scalpFollicle6893 translateX: Maya 0.3828, ours 0.3929; translateZ: Maya -0.8455, ours -0.918
- scalpFollicle6893 rotate_pivot_wsX: Maya 0.3828, ours 0.3929; rotate_pivot_wsZ: Maya -0.8455, ours -0.918
- scalpFollicle6893 world position: Maya (0.3828, 1.877e-16, -0.8455), ours (0.3929, 6.931e-08, -0.918)
- scalpFollicle8006 translateX: Maya 0.6421, ours 0.5922; translateZ: Maya 0.8514, ours 0.8267
- scalpFollicle8006 rotate_pivot_wsX: Maya 0.6421, ours 0.5922; rotate_pivot_wsZ: Maya 0.8514, ours 0.8267
- scalpFollicle8006 world position: Maya (0.6421, -1.891e-16, 0.8514), ours (0.5922, -6.241e-08, 0.8267)
- scalpFollicle8019 translateX: Maya 0.598, ours 0.6517; translateZ: Maya 0.6486, ours 0.6058
- scalpFollicle8019 rotate_pivot_wsX: Maya 0.598, ours 0.6517; rotate_pivot_wsZ: Maya 0.6486, ours 0.6058
- scalpFollicle8019 world position: Maya (0.598, -1.44e-16, 0.6486), ours (0.6517, -4.574e-08, 0.6058)
- scalpFollicle8031 translateX: Maya 0.617, ours 0.6226; translateZ: Maya 0.4233, ours 0.3686
- scalpFollicle8031 rotate_pivot_wsX: Maya 0.617, ours 0.6226; rotate_pivot_wsZ: Maya 0.4233, ours 0.3686
- scalpFollicle8031 world position: Maya (0.617, -9.399e-17, 0.4233), ours (0.6226, -2.783e-08, 0.3686)
- scalpFollicle8043 translateX: Maya 0.6352, ours 0.5833; translateZ: Maya 0.0794, ours 0.1453
- scalpFollicle8043 rotate_pivot_wsX: Maya 0.6352, ours 0.5833; rotate_pivot_wsZ: Maya 0.0794, ours 0.1453
- scalpFollicle8043 world position: Maya (0.6352, -1.763e-17, 0.0794), ours (0.5833, -1.097e-08, 0.1453)
- scalpFollicle8056 translateX: Maya 0.6335, ours 0.5775; translateZ: Maya -0.0852, ours -0.1739
- scalpFollicle8056 rotate_pivot_wsX: Maya 0.6335, ours 0.5775; rotate_pivot_wsZ: Maya -0.0852, ours -0.1739
- scalpFollicle8056 world position: Maya (0.6335, 1.891e-17, -0.0852), ours (0.5775, 1.313e-08, -0.1739)
- scalpFollicle8068 translateX: Maya 0.6219, ours 0.6112; translateZ: Maya -0.3741, ours -0.39
- scalpFollicle8068 rotate_pivot_wsX: Maya 0.6219, ours 0.6112; rotate_pivot_wsZ: Maya -0.3741, ours -0.39
- scalpFollicle8068 world position: Maya (0.6219, 8.307e-17, -0.3741), ours (0.6112, 2.945e-08, -0.39)
- scalpFollicle8080 translateX: Maya 0.6386, ours 0.6504; translateZ: Maya -0.6227, ours -0.622
- scalpFollicle8080 rotate_pivot_wsX: Maya 0.6386, ours 0.6504; rotate_pivot_wsZ: Maya -0.6227, ours -0.622
- scalpFollicle8080 world position: Maya (0.6386, 1.383e-16, -0.6227), ours (0.6504, 4.696e-08, -0.622)
- scalpFollicle8093 translateX: Maya 0.5759, ours 0.6729; translateZ: Maya -0.9177, ours -0.9231
- scalpFollicle8093 rotate_pivot_wsX: Maya 0.5759, ours 0.6729; rotate_pivot_wsZ: Maya -0.9177, ours -0.9231
- scalpFollicle8093 world position: Maya (0.5759, 2.038e-16, -0.9177), ours (0.6729, 6.969e-08, -0.9231)
- scalpFollicle9306 translateX: Maya 0.8908, ours 0.8738; translateZ: Maya 0.9187, ours 0.9204
- scalpFollicle9306 rotate_pivot_wsX: Maya 0.8908, ours 0.8738; rotate_pivot_wsZ: Maya 0.9187, ours 0.9204
- scalpFollicle9306 world position: Maya (0.8908, -2.04e-16, 0.9187), ours (0.8738, -6.949e-08, 0.9204)
- scalpFollicle9319 translateX: Maya 0.8893, ours 0.9033; translateZ: Maya 0.6362, ours 0.6237
- scalpFollicle9319 rotate_pivot_wsX: Maya 0.8893, ours 0.9033; rotate_pivot_wsZ: Maya 0.6362, ours 0.6237
- scalpFollicle9319 world position: Maya (0.8893, -1.413e-16, 0.6362), ours (0.9033, -4.709e-08, 0.6237)
- scalpFollicle9331 translateX: Maya 0.914, ours 0.8272; translateZ: Maya 0.4091, ours 0.3524
- scalpFollicle9331 rotate_pivot_wsX: Maya 0.914, ours 0.8272; rotate_pivot_wsZ: Maya 0.4091, ours 0.3524
- scalpFollicle9331 world position: Maya (0.914, -9.083e-17, 0.4091), ours (0.8272, -2.66e-08, 0.3524)
- scalpFollicle9343 translateX: Maya 0.8386, ours 0.8855; translateZ: Maya 0.0856, ours 0.0773
- scalpFollicle9343 rotate_pivot_wsX: Maya 0.8386, ours 0.8855; rotate_pivot_wsZ: Maya 0.0856, ours 0.0773
- scalpFollicle9343 world position: Maya (0.8386, -1.901e-17, 0.0856), ours (0.8855, -5.835e-09, 0.0773)
- scalpFollicle9356 translateX: Maya 0.8315, ours 0.8848; translateZ: Maya -0.1086, ours -0.1158
- scalpFollicle9356 rotate_pivot_wsX: Maya 0.8315, ours 0.8848; rotate_pivot_wsZ: Maya -0.1086, ours -0.1158
- scalpFollicle9356 world position: Maya (0.8315, 2.411e-17, -0.1086), ours (0.8848, 8.74e-09, -0.1158)
- scalpFollicle9368 translateX: Maya 0.8802, ours 0.8365; translateZ: Maya -0.3653, ours -0.3412
- scalpFollicle9368 rotate_pivot_wsX: Maya 0.8802, ours 0.8365; rotate_pivot_wsZ: Maya -0.3653, ours -0.3412
- scalpFollicle9368 world position: Maya (0.8802, 8.111e-17, -0.3653), ours (0.8365, 2.576e-08, -0.3412)
- scalpFollicle9380 translateX: Maya 0.9208, ours 0.8987; translateZ: Maya -0.6491, ours -0.6583
- scalpFollicle9380 rotate_pivot_wsX: Maya 0.9208, ours 0.8987; rotate_pivot_wsZ: Maya -0.6491, ours -0.6583
- scalpFollicle9380 world position: Maya (0.9208, 1.441e-16, -0.6491), ours (0.8987, 4.97e-08, -0.6583)
- scalpFollicle9393 translateX: Maya 0.8941, ours 0.86; translateZ: Maya -0.8445, ours -0.8814
- scalpFollicle9393 rotate_pivot_wsX: Maya 0.8941, ours 0.86; rotate_pivot_wsZ: Maya -0.8445, ours -0.8814
- scalpFollicle9393 world position: Maya (0.8941, 1.875e-16, -0.8445), ours (0.86, 6.655e-08, -0.8814)

- note: known limit: Maya's random number generator: the follicles' new U / V (golden fol[0] 0.1875 0.0625 -> 0.1957 0.0874) can't be reproduced; follicle names, count, curves and selection match

### 2551_fl_addoceansurfacelocator: LIMIT

Fluids > Add Dynamic Locator > Surface (AddOceanSurfaceLocator) on an ocean.

- locator1 translateY: Maya -0.187, ours 0
- locator1 rotate_pivot_wsY: Maya -0.187, ours 0
- locator1 world position: Maya (0, -0.187, 0), ours (0, 0, 0)

- note: known limit: the ocean shader's wave height (Maya's locator sits on the wave at -0.187 at frame 1, its expression samples the ocean's displacement): the kit has no ocean waves; names, types, other transforms and selection match

### 2552_fl_addoceandynamiclocator: PASS

Fluids > Add Dynamic Locator > Dynamic Simple (AddOceanDynamicLocator) on an ocean.


### 2553_fl_addboatlocator: PASS

Fluids > Add Dynamic Locator > Dynamic Boat (AddBoatLocator) on an ocean.


### 2554_fl_addoceanpreviewplane: PASS

Fluids > Add Preview Plane (AddOceanPreviewPlane) on an ocean.


### 2555_fl_floatselectedobjects: PASS

Fluids > Create Boat > Float Selected Object(s) (FloatSelectedObjects) on an ocean.


### 2556_fl_makeboats: PASS

Fluids > Create Boat > Make Boat (MakeBoats) on an ocean.


### 2557_fl_makemotorboats: PASS

Fluids > Create Boat > Make Motor Boat (MakeMotorBoats) on an ocean.


### 2558_fl_createoceanwake: PASS

Fluids > Create Wake (CreateOceanWake) on an ocean.


### 255_skin_closest_distance: PASS

Bind Skin by Closest Distance (skinCluster -bm 0, defaults) of a 4x1 plane to a bent 3-joint chain.

Issues: #164


### 2560_mo_convert_fluid_to_polygons: LIMIT

Modify > Convert > Fluid to Polygons (FluidsToPolygons) of a selected 3D container after emitting 5 frames.

- fluid1 shape: Maya None, ours 'fluidShape1'
- fluid1 shape_type: Maya None, ours 'fluidShape'
- polySurfaceShape1 vertices: Maya 28, ours 0
- polySurfaceShape1 edges: Maya 78, ours 0
- polySurfaceShape1 faces: Maya 52, ours 0
- polySurfaceShape1 bounding box: Maya (-0.6153, -0.5672, -0.7694, 0.7148, 0.8023, 0.5365), ours ()
- polySurfaceShape1 history: Maya time1, ours (none)

- note: known limit: Maya's mesh is the isosurface of the density its fluid solver emitted over 5 frames (28 points); the kit's fluid containers hold no density (Blender's fluid needs a domain mesh and a bake), so polySurface1 has no points

### 2561_mo_convert_nparticle_to_polygons: PASS

Modify > Convert > nParticle to Polygons (NParticleToPolygons) of a selected 3-point nParticle.


### 2562_mo_publish_selection_transform: PASS

Modify > Asset > Advanced Assets > Node Publishing > Publish as Selection Transform (PublishRootTransform) of the cube.


### 2563_mo_publish_parent_anchor: PASS

Modify > Asset > Advanced Assets > Node Publishing > Publish Parent Anchor (PublishParentAnchor) of the cube.


### 2564_mo_publish_child_anchor: PASS

Modify > Asset > Advanced Assets > Node Publishing > Publish Child Anchor (PublishChildAnchor) of the sphere.


### 2565_mo_unpublish_parent_anchor: PASS

Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Parent Anchor (UnpublishParentAnchor) after publishing it.


### 2566_mo_unpublish_child_anchor: PASS

Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Child Anchor (UnpublishChildAnchor) after publishing it.


### 2568_mo_publish_connections: PASS

Modify > Asset > Publish Connections (PublishConnections) of the selected cube.


### 2600_fi_increment_and_save: LIMIT

File > Increment and Save (IncrementAndSave) of a scene saved as inc_scene.ma.

- query out_files: Maya ('inc_scene.ma'), ours ('inc_scene.blend', 'inc_scene.blend1')
- query out_sn: Maya 'inc_scene.ma', ours 'inc_scene.blend'

- note: known limit: the kit has no Maya ASCII writer: file -save of inc_scene.ma writes inc_scene.blend, and Blender keeps its inc_scene.blend1 backup on the second save (as in 2532)

### 2601_ed_lod_generate_meshes: LIMIT

Edit > LOD (Level of Detail) > Generate LOD Meshes (LODGenerateMeshes, default options) of a 20x20 sphere.

- query out_m: Maya (('LOD_0|ball|ballShape', 382, 400), ('LOD_1|ball|ballShape', 242, 260)), ours (('ballShape', 382, 400), ('ballShape1', 255, 340))
- query out_t: Maya ('LOD_0', 'LOD_0|ball', 'LOD_1', 'LOD_1|ball', 'LOD_Group_1'), ours ('LOD_0', 'LOD_1', 'LOD_Group_1', 'ball', 'ball1')
- transforms missing in ours: |LOD_Group_1|LOD_0|ball
- transforms only in ours: ball1
- ball parent: Maya 'LOD_1', ours 'LOD_0'
- mesh ballShape1 only in ours

- note: mel:LODGenerateMeshes is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > LOD (Level of Detail) > Generate LOD Meshes menu operator (runtime command LODGenerateMeshes)
- note: known limit: Maya names both LOD copies ball (LOD_0|ball, LOD_1|ball); Blender object names are unique (ball1), so the transforms and shapes can't pair. The reduced level's counts also differ (Maya 242 vertices / 260 faces, the kit's polyReduce 255 / 340: Maya's reduction algorithm, as in the polyReduce rows)

### 2602_cr_polygon_type: LIMIT

Create > Polygon Type (CreatePolygonType, default options): a type node and its mesh.

- unsupported: mel CreatePolygonType
- query out_t: Maya ('typeMesh1'), ours not reached
- query out_text: Maya ('33 44 20 54 79 70 65'), ours not reached
- query out_type: Maya ('type1'), ours not reached
- transforms missing in ours: typeMesh1
- mesh typeMeshShape1 missing in ours

- note: known limit: Maya's Type node tessellates its own bundled font outline ('3D Type': 1315 vertices / 1062 faces with bevel caps); Blender's text engine has other fonts and curve tessellation, so the mesh can't match

### 2603_se_mask16_edit_point: PASS

Select > Components > Edit Point (SelectPointsMask: setSelectMode points Components): the component mask.


### 2604_se_mask16_isoparm: PASS

Select > Components > Isoparm (SelectLinesMask: setSelectMode lines Components): the component mask.


### 2605_mo_evaluate_global_stitch: PASS

Modify > Evaluate Nodes > Global Stitch off, then on (doEnableNodeItems false / true globalstitch).


### 2606_mo_evaluate_nucleuses: PASS

Modify > Evaluate Nodes > nucleuses off, then on (doEnableNodeItems false / true nucleus).


### 2607_mo_nurbs_to_subdiv: LIMIT

Modify > Convert > NURBS to Subdiv (CreateSubdivSurface, default options) of a NURBS sphere.

- unsupported: mel CreateSubdivSurface
- query out_sd: Maya ('nurbsToSubdShape1'), ours not reached
- query out_t: Maya ('nurbsToSubd1'), ours not reached
- transforms missing in ours: nurbsToSubd1
- transforms only in ours: ns
- selection: Maya ['nurbsToSubd1'], ours ['ns']

- note: known limit: Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node; the kit can't make or list subdiv nodes

### 2608_mo_polygons_to_subdiv: LIMIT

Modify > Convert > Polygons to Subdiv (CreateSubdivSurfacePoly, default options) of a cube.

- unsupported: mel CreateSubdivSurfacePoly
- query out_sd: Maya ('polyToSubdShape1'), ours not reached
- query out_t: Maya ('polyToSubd1'), ours not reached
- transforms missing in ours: polyToSubd1
- transforms only in ours: box
- mesh boxShape only in ours
- selection: Maya ['polyToSubd1'], ours ['box']

- note: known limit: Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node; the kit can't make or list subdiv nodes

### 2609_mo_subdiv_to_polygons: LIMIT

Modify > Convert > Subdiv to Polygons (TesselateSubdivSurface, default options) of a subdiv cube.

- unsupported: polyToSubdiv
- query out_m: Maya (('boxShape', 8, 6)), ours not reached
- query out_sd: Maya ('subShape'), ours not reached
- query out_t: Maya ('box', 'sub'), ours not reached
- transforms missing in ours: sub
- selection: Maya ['sub'], ours ['box']

- note: known limit: Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node (polyToSubdiv); the kit can't make subdiv nodes

### 260_material_new_scene: PASS

New scene materials: ls -materials, initialShadingGroup's surface shader, lambert1's shading engines.


### 2610_mo_subdiv_to_nurbs: LIMIT

Modify > Convert > Subdiv to NURBS (SubdivToNURBS, default options) of a subdiv cube.

- unsupported: polyToSubdiv
- query out_ns: Maya 6, ours not reached
- query out_sd: Maya (), ours not reached
- query out_t: Maya ('box', 'sub', 'subdToNurbsShape1', 'subdToNurbsShape1_1', 'subdToNurbsShape1_2', 'subdToNurbsShape1_3', 'subdToNurbsShape1_4', 'subdToNurbsShape1_5', 'subdToNurbsShape1_6'), ours not reached
- transforms missing in ours: sub, subdToNurbsShape1, subdToNurbsShape1_1, subdToNurbsShape1_2, subdToNurbsShape1_3, subdToNurbsShape1_4, subdToNurbsShape1_5, subdToNurbsShape1_6
- selection: Maya ['subdToNurbsShape1'], ours ['box']

- note: known limit: Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node (polyToSubdiv); the kit can't make subdiv nodes

### 2611_mo_type_to_curves: LIMIT

Modify > Convert > Type to Curves (ConvertTypeCapsToCurves) of a polygon type object.

- unsupported: mel CreatePolygonType
- query out_nc: Maya 0, ours not reached
- query out_t: Maya ('transform1', 'typeMesh1'), ours not reached
- transforms missing in ours: transform1, typeMesh1
- mesh typeMeshShape1 missing in ours
- selection: Maya ['typeExtrude1'], ours []

- note: known limit: needs Maya's Type node mesh (its bundled font tessellation, 1715 vertices with the remesh / shell history); Blender's text engine can't make that mesh

### 2612_mo_texture_to_geometry: PASS

Modify > Convert > Texture to Geometry (TextureToGeometry, default options) of a plane with an 8x8 checker file texture.


### 2613_mo_displacement_with_history: LIMIT

Modify > Convert > Displacement to Polygons with History (SetupAnimatedDisplacement) of a plane with a noise displacement.

- unsupported: mel SetupAnimatedDisplacement
- query out_m: Maya (('plShapeDisplacement1', 25, 32)), ours not reached
- query out_t: Maya ('pl', 'plDisplacement1', 'pl_displacement2'), ours not reached
- transforms missing in ours: plDisplacement1, pl_displacement2
- pl shape: Maya None, ours 'plShape'
- pl shape_type: Maya None, ours 'mesh'
- Maya's mesh plShapeDisplacement1 (plDisplacement1) is plShape (pl) in ours
- plShapeDisplacement1 edges: Maya 56, ours 40
- plShapeDisplacement1 faces: Maya 32, ours 16
- plShapeDisplacement1 bounding box: Maya (-1, 0.2006, -1, 1, 1, 1), ours (-1, -7.55e-08, -1, 1, 7.55e-08, 1)
- selection: Maya ['plDisplacement1'], ours ['pl']

- note: known limit: the displaced points come from Maya's noise texture (its own noise function, not public) baked through its displacement tessellation (25 vertices / 32 triangles); Blender's noise textures give other values

### 2614_mo_lock_unpublished: PASS

Modify > Asset > Lock Unpublished Attributes (LockContainer) of a selected asset.


### 2615_mo_unlock_unpublished: PASS

Modify > Asset > Unlock Unpublished Attributes (UnlockContainer) after Lock.


### 2616_mo_unpublish_node: PASS

Modify > Asset > Unpublish Node (UnpublishNode) of a node published as 'pub'.


### 2617_mo_unpublish_selection_transform: PASS

Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Selection Transform (UnpublishRootTransform).


### 2618_dp16_hide_strokes: PASS

Display > Hide > Strokes (HideStrokes): the visibility of those objects.


### 2619_dp16_show_strokes: PASS

Display > Show > Strokes (ShowStrokes): the visibility of those objects.


### 261_material_cube_sg: PASS

polyCube: the shape's shading engine connections (initialShadingGroup) and its material.


### 2620_dp16_hide_strokepathcurves: PASS

Display > Hide > Stroke Path Curves (HideStrokePathCurves): the visibility of those objects.


### 2621_dp16_show_strokepathcurves: PASS

Display > Show > Stroke Path Curves (ShowStrokePathCurves): the visibility of those objects.


### 2622_dp16_hide_strokecontrolcurves: PASS

Display > Hide > Stroke Control Curves (HideStrokeControlCurves): the visibility of those objects.


### 2623_dp16_show_strokecontrolcurves: PASS

Display > Show > Stroke Control Curves (ShowStrokeControlCurves): the visibility of those objects.


### 2624_dp16_hide_hairsystems: PASS

Display > Hide > Hair Systems (HideHairSystems): the visibility of those objects.


### 2625_dp16_show_hairsystems: PASS

Display > Show > Hair Systems (ShowHairSystems): the visibility of those objects.


### 2626_dp16_hide_markers: PASS

Display > Hide > Animation Markers (HideMarkers): the visibility of those objects.


### 2627_dp16_show_markers: PASS

Display > Show > Animation Markers (ShowMarkers): the visibility of those objects.


### 2628_dp_hide_unselected_cvs: PASS

Display > Hide > Hide Unselected CVs (HideUnselectedCVs) with two CVs of a NURBS sphere selected.


### 2629_dp_show_all_surface_cvs: PASS

Display > Show > All Surface CVs (ShowSurfaceCVs) after Hide Unselected CVs.


### 262_material_standard_surface: PASS

shadingNode standardSurface -asShader twice: names and the defaults of key attributes.


### 2630_dp_show_all_components: PASS

Display > Show > All Components (ShowAllPolyComponents) after hiding two faces of a cube.


### 2631_me_transfer_vertex_order: PASS

Mesh > Transfer Vertex Order (TransferVertexOrder): three vertices of a reordered copy, then the source.


### 2632_me_remove_proxy_mirror: PASS

Mesh > Smooth Proxy > Remove Subdiv Proxy Mirror (UnmirrorSmoothProxy) of a proxy made with mirror X.


- note: ls -sl: Maya ['boxShape'], ours ['box']

### 2633_em_reorder_vertices: PASS

Edit Mesh > Reorder Vertices (ReorderVertex) with three vertices of a plane selected.


### 2634_md_share_instances: PASS

Mesh Display > Per Instance Sharing > Share Instances (ShareColorInstances) of an instanced cube.


### 2635_md16_select_shared_instances: PASS

Mesh Display > Per Instance Sharing > Select Shared Instances (SelectSharedColorInstances).


### 2636_md16_prelight: PASS

Mesh Display > Prelight (Maya) (PreflightPolygon, default options) of a lit cube.


### 2637_cu_move_seam: PASS

Curves > Move Seam (MoveCurveSeam) of a circle to the curve point u[2].


### 2638_su_move_seam: PASS

Surfaces > Move Seam (MoveSurfaceSeam) of a NURBS sphere to the isoparm u[1].


### 2639_su16_attach_without_moving: PASS

Surfaces > Attach Without Moving (AttachSurfaceWithoutMoving) of two plane edge isoparms.


### 263_material_openpbr: PASS

shadingNode openPBRSurface -asShader: name, key attribute defaults ("missing" = no such attribute) and every keyable default.


### 2640_su16_breaktangent: PASS

Surfaces > Surface Editing > Break Tangent (BreakTangent) at the isoparm u[0.5] of a NURBS plane.


### 2641_su16_smoothtangent: PASS

Surfaces > Surface Editing > Smooth Tangent (SmoothTangent) at the isoparm u[0.5] of a NURBS plane.


### 2642_df16_curve_warp: LIMIT

Deform > Curve Warp (CurveWarp): a cylinder, then a curve.

- tubeShape: 180 of 180 vertices differ (max 2 cm)
-   vertex 144: Maya (1.4009, 1.6865, 0), ours (-0.4244, 0.8679, 6.552e-08)
-   vertex 143: Maya (1.3562, 1.6665, 0.309), ours (-0.3797, 0.8878, -0.309)
-   vertex 145: Maya (1.3562, 1.6665, -0.309), ours (-0.3797, 0.8878, 0.309)
-   vertex 124: Maya (1.6189, 1.0569, 0), ours (-0.318, 0.5571, 1.226e-08)
-   vertex 123: Maya (1.5715, 1.0448, 0.309), ours (-0.2706, 0.5691, -0.309)
-   vertex 125: Maya (1.5715, 1.0448, -0.309), ours (-0.2706, 0.5691, 0.309)
-   vertex 44: Maya (1.4704, -1.5202, 0), ours (-0.3948, -0.7973, -6.019e-08)
-   vertex 164: Maya (1.0599, 2.2878, 0), ours (-0.5726, 1.1317, 5.564e-08)
-   ... 172 more

- note: ls -sl: Maya ['tubeShape'], ours ['tube']
- note: known limit: as 1704: ring centres on the curve match Maya's (Alignment Auto = the mesh's long axis, low end at the start; r16a) to the 0.01-0.016 cm drift of Maya's own arc length, but Blender's Curve modifier frames the rings 180 deg rolled about the tangent from Maya's curveWarp (Blender's only roll control is the curve's own tilt, which the kit leaves alone; with tilt pi the max difference is 0.016 cm)

### 2643_df_jiggle_disk_cache: PASS

Deform > Jiggle > Jiggle Disk Cache (CreateDiskCache) of a jiggled, keyed cube.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2644_df16_wire_add_holder: PASS

Deform > Wire > Add Holder (AddHolder): the wire curve, then a holder curve.


### 2645_uv_assign_checker_shader: PASS

UV > Assign Checker Shader (TogglePolyUVsCreateShader) on a selected cube: a checker material assigned.


### 2646_uve_assign_checker_shader: PASS

UV Editor > Create > Assign Checker Shader (TogglePolyUVsCreateShader) on a selected cube: a checker material assigned.


### 2647_ge_attach_brush_to_curves: PASS

Generate > Curve Utilities > Attach Brush to Curves (AttachBrushToCurves) of a selected curve.


### 2648_ge_make_collide: PASS

Generate > Make Collide (PfxMakeCollide): a stroke, then a sphere.


### 2649_ge_flip_tube_direction: PASS

Generate > Flip Tube Direction (PfxFlipTubeDir) of a selected stroke.


### 264_material_lambert: PASS

shadingNode lambert -asShader: name and every keyable attribute's default (listAttr -k order).

Issues: #475


### 2650_ge_apply_settings_selected: PASS

Generate > Apply Settings to Selected Strokes (ApplySettingsToSelectedStroke) of a selected stroke.


### 2651_ge_apply_settings_last: PASS

Generate > Apply Settings to Last Stroke (ApplySettingsToLastStroke).


### 2652_ge_remove_brush_sharing: PASS

Generate > Remove Brush Sharing (RemoveBrushSharing) of two strokes made with one brush.


### 2653_ge_create_modifier: PASS

Generate > Create Modifier (CreateLineModifier): a line modifier for a selected stroke.


### 2654_ge_set_modifier_fill_object: PASS

Generate > Set Modifier Fill Object (PfxSetLineModifierObject): a line modifier, then a sphere.


### 2655_ge_loopbrushanimation: PASS

Generate > Brush Animation > Loop Brush Animation (LoopBrushAnimation, default options) of a selected stroke.


### 2656_ge_makebrushspring: PASS

Generate > Brush Animation > Make Brush Spring (MakeBrushSpring, default options) of a selected stroke.


### 2657_ge_bakespringanimation: PASS

Generate > Brush Animation > Bake Spring Animation (BakeSpringAnimation, default options) of a selected stroke.


### 2658_ge_simplify_stroke_path_curves: PASS

Generate > Curve Utilities > Simplify Stroke Path Curves (SimplifyStrokePathCurves) of a selected stroke.


### 2659_ge_set_stroke_control_curves: PASS

Generate > Curve Utilities > Set Stroke Control Curves (SetStrokeControlCurves): a stroke, then two curves.


### 265_material_blinn: PASS

shadingNode blinn -asShader: name and every keyable attribute's default (listAttr -k order).

Issues: #475


### 2660_ge_transfer_strokes: PASS

Generate > Curve Utilities > Transfer All Strokes to new Object (PfxBrushTransfer): a painted plane's stroke, then a sphere.


### 2661_ge_make_pressure_curve: PASS

Generate > Curve Utilities > Make Pressure Curve (MakePressureCurve, default options) of a selected stroke.


### 2662_tn_create_modifier: PASS

Toon > Create Modifier (CreateLineModifier) with nothing selected.


### 2663_tn_add_new_toon_outline: PASS

Toon > Assign Outline > Add New Toon Outline (AssignNewPfxToon) of a selected sphere.


### 2664_tn_remove_toon_outlines: PASS

Toon > Assign Outline > Remove Current Toon Outlines (RemoveNewPfxToon) of a selected sphere.


### 2665_tn_convert_toon_to_polygons: LIMIT

Toon > Convert Toon To Polygons (ConvertPaintEffectsToPoly) of a sphere's toon outline.

- MainShape vertices: Maya 245, ours 0
- MainShape edges: Maya 725, ours 0
- MainShape faces: Maya 480, ours 0
- MainShape bounding box: Maya (-0.8086, -0.9266, -0.8085, 0.8353, 0.9434, 0.8352), ours ()
- MainShape history: Maya polySphere1, ours (none)

- note: known limit: Maya's Paint Effects renderer grows the toon line tubes (MainShape: 245 points, 480 triangles, 5-sided tubes along the sphere's profile seen from persp; its listHistory reaches polySphere1 through pfxToon1); Blender has no Paint Effects renderer, so the kit's MainShape is empty with no history; names, hierarchy, selection and query results match

### 2666_sk_interactive_bind_skin: LIMIT

Skin > Interactive Bind Skin (InteractiveBindSkin, default options): the joints, then the mesh.

- query out_w: Maya ((0.0794, 0, 0), (0.0794, 0, 0), (0.0794, 0, 0)), ours ((0.9615, 0.0385, 0), (0.9615, 0.0385, 0), (0.8, 0.2, 0))

- note: known limit: weights only: Maya weighs by its interactive capsule volumes (skinBinding node; radii and falloff curve set by its own tool, not in the public docs: 0.0794 on j1 at 1 cm from the bone, unnormalized); the kit binds by closest distance. skinCluster, bindMethod 0, history and selection match

### 2667_sk_move_weights_to_influences: PASS

Skin > Move Weights to Influences (MoveInfluence): two vertices, j1 (source), then j3 (target).


### 2668_sk_delete_skin_layers: PASS

Skin > Delete Skin Layers (DeleteSkinLayers) after Initialize Skin Layers.


### 2669_cn_set_motion_path_key: PASS

Constrain > Motion Paths > Set Motion Path Key (SetKeyPath) at frames 1 and 10: a path curve and motion path.


### 266_material_phong: PASS

shadingNode phong -asShader: name and every keyable attribute's default (listAttr -k order).

Issues: #475


### 2670_pb_range_enabled_clips: PASS

Playback > Set Range to > Enabled Clips (PlaybackRangeEnabledClips) with one clip at 1-24.


### 2671_pb_range_selected: PASS

Playback > Set Range to > Selected (PlaybackRangeHighlight): the time slider highlight.


### 2672_pb_range_sound_length: PASS

Playback > Set Range to > Sound Length (PlaybackRangeSound) with a 2 s clip at frame 1.


### 2673_vi_ghost_selected: PASS

Visualize > Ghost Selected (ghosting -action ghost) of a selected keyed cube.


- note: ball.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2674_vi_unghost_selected: PASS

Visualize > Unghost Selected (ghosting -action unghost) after ghosting both objects.


- note: ball.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2675_vi_unghost_all: PASS

Visualize > Unghost All (ghosting -action unghostAll) after ghosting both objects.


- note: ball.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2676_np16_per_point_emission: PASS

nParticles > Per-Point Emission Rates (PerPointEmissionRates) of a selected point emitter.


### 2677_fl_gradients: PASS

Fluids > Add/Edit Contents > Gradients (FluidGradients, default options) of a selected 3D container.


### 2678_fl_with_curve: PASS

Fluids > Add/Edit Contents > With Curve (SetFluidAttrFromCurve, default options): a curve inside a container.


### 2679_fl16_extend_fluid: PASS

Fluids > Extend Fluid (ExtendFluid, default options) of a selected 3D container.


### 267_material_phongE: PASS

shadingNode phongE -asShader: name and every keyable attribute's default (listAttr -k order).

Issues: #475


### 2680_fl16_edit_resolution: PASS

Fluids > Edit Fluid Resolution (EditFluidResolution, default options) of a selected 3D container.


### 2681_fl_make_motion_field: PASS

Fluids > Make Motion Field (MakeMotionField): a sphere, then the container.


### 2682_fl_dynamic_surface: PASS

Fluids > Add Dynamic Locator > Dynamic Surface (AddDynamicBuoy) on a selected ocean.


### 2683_nh_conv_current_positions: PASS

nHair > Convert Selection > To Current Positions (ConvertHairSelectionToCurrentPositions) of two selected follicles.


### 2684_nh_conv_hair_constraints: PASS

nHair > Convert Selection > To Hair Constraints (ConvertHairSelectionToConstraints) of two selected follicles.


### 2685_nh_conv_start_curve_end_cvs: PASS

nHair > Convert Selection > To Start Curve End CVs (ConvertHairSelectionToStartCurveEndCVs) of two selected follicles.


### 2686_nh_conv_rest_curve_end_cvs: PASS

nHair > Convert Selection > To Rest Curve End CVs (ConvertHairSelectionToRestCurveEndCVs) of two selected follicles.


### 2687_nh_conv_start_and_rest_end_cvs: PASS

nHair > Convert Selection > To Start and Rest End CVs (ConvertHairSelectionToStartAndRestCurveEndCVs) of two selected follicles.


### 2688_nh16_display_all_curves: PASS

nHair > Display > All Curves (DisplayHairCurves) of a hair system.


### 2689_nh16_display_current_position: PASS

nHair > Display > Current Position (DisplayCurrentHairCurves) of a hair system.


### 268_material_anisotropic: PASS

shadingNode anisotropic -asShader: name and every keyable attribute's default (listAttr -k order).

Issues: #475


### 2690_nh16_display_start_position: PASS

nHair > Display > Start Position (DisplayHairCurvesStart) of a hair system.


### 2691_nh16_display_rest_position: PASS

nHair > Display > Rest Position (DisplayHairCurvesRestPosition) of a hair system.


### 2692_nh16_display_current_and_start: PASS

nHair > Display > Current and Start (DisplayHairCurvesCurrentAndStart) of a hair system.


### 2693_nh16_display_current_and_rest: PASS

nHair > Display > Current and Rest (DisplayHairCurvesCurrentAndRest) of a hair system.


### 2694_nh_make_curves_dynamic: PASS

nHair > Make Selected Curves Dynamic (MakeCurvesDynamic, default options) of a selected curve.


### 2695_nh_add_output_curves: PASS

nHair > Add Output Curves to Hair (AddCurvesToHairSystem) of a selected hair system.


### 2696_nh_new_hair_system: PASS

nHair > Assign Hair System > New Hair System (assignHairSystem "") of selected follicles.


### 2697_nh_transplant_hair: PASS

nHair > Transplant Hair (TransplantHair, default options): the hair system, then a new surface.


### 2698_ncn_replace_members: PASS

nConstraint > Replace Members (nConstraintReplaceMembers) with two other vertices.


### 2699_fs_volume_axis: PASS

Fields/Solvers > Volume Axis (VolumeAxis, default options) of a selected particle object.


### 269_material_surfaceShader: PASS

shadingNode surfaceShader -asShader: name and every keyable attribute's default (listAttr -k order).

Issues: #475


### 2700_fs16_use_selected_as_source: PASS

Fields/Solvers > Use Selected as Source of Field (AttachSelectedAsSourceField): a sphere, then a field.


### 2701_fs_assign_to_selected: PASS

Fields/Solvers > Assign to Selected (AffectSelectedObject): a particle object, then a field.


### 2702_fs_initial_state_selected: PASS

Fields/Solvers > Initial State > Set for Selected (setDynStartState) after moving a particle at frame 5.


### 2703_fs_initial_state_clear: PASS

Fields/Solvers > Initial State > Clear Initial State (clearDynStartState) after Set for Selected.


### 2704_fs_initial_state_from_mesh: PASS

Fields/Solvers > Initial State > Set From Mesh (SetNClothStartFromMesh): a moved copy, then the cloth.


### 2705_fs_relax_initial_state: LIMIT

Fields/Solvers > Initial State > Relax Initial State (RelaxInitialState, default options) of a cloth.

- unsupported: mel RelaxInitialState
- query out_pts: Maya ((-1, -0.3097, 1), (-0, -0.3097, 0), (1, -0.3097, -1)), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 2.31 cm)
-   vertex 20: Maya (-1, -0.3097, -1), ours (-1, 2, -1)
-   vertex 7: Maya (9.014e-09, -0.3097, 0.5), ours (0, 2, 0.5)
-   vertex 8: Maya (0.5, -0.3097, 0.5), ours (0.5, 2, 0.5)
-   vertex 11: Maya (-0.5, -0.3097, -7.863e-09), ours (-0.5, 2, 1.51e-07)
-   vertex 16: Maya (-0.5, -0.3097, -0.5), ours (-0.5, 2, -0.5)
-   vertex 12: Maya (-5.546e-09, -0.3097, 5.969e-09), ours (0, 2, 1.51e-07)
-   vertex 4: Maya (1, -0.3097, 1), ours (1, 2, 1)
-   vertex 21: Maya (-0.5, -0.3097, -1), ours (-0.5, 2, -1)
-   ... 17 more

- note: known limit: Relax Initial State runs Maya's Nucleus solver over the cloth (default options): every point of the 2 x 2 plane drops 2.3097 cm (y 2 -> -0.3097) under nucleus gravity with its substeps and damping; the kit has no Nucleus solver (Blender's cloth integrator gives other numbers), so the command isn't faked

### 2706_fs_resolve_interpenetration: PASS

Fields/Solvers > Initial State > Resolve Interpenetration (ResolveInterpenetration, default options) of a cloth.


### 2707_fs_set_initial_state: PASS

Fields/Solvers > Initial State > Set Initial State (SetInitialState) of a fluid container at frame 3.


### 2708_fs_new_solver: PASS

Fields/Solvers > Assign Solver > New Solver (assignNSolver "") of a selected cloth.


### 2709_ef_fireworks: LIMIT

Effects > Fireworks (Fireworks, default options).

- FireworksBurstPositionManip translateX: Maya 1.71, ours 0; translateY: Maya 27.8691, ours 0; translateZ: Maya -1.8315, ours -0
- FireworksBurstPositionManip rotate_pivot_wsX: Maya 1.71, ours 0; rotate_pivot_wsY: Maya 27.8691, ours 0; rotate_pivot_wsZ: Maya -1.8315, ours -0
- FireworksBurstPositionManip world position: Maya (1.71, 27.8691, -1.8315), ours (0, 0, 0)
- FireworksRocketsGroup rotate_pivot_wsY: Maya 0.7, ours 0

- note: known limit: the rig (64 nodes: names, hierarchy, types, visibility, constraints, cone scales, selection) matches; FireworksBurstPositionManip sits at the centre of Maya's random burst positions (Maya's own random draws, not reproducible; the kit leaves it at the origin) and FireworksRocketsGroup's pivot (0, 0.7, 0) comes from Maya's own grouping of its particle / field nodes (no documented rule)

### 270_material_layeredShader: PASS

shadingNode layeredShader -asShader: name and every keyable attribute's default (listAttr -k order).

Issues: #475


### 2710_ef_shatter: PASS

Effects > Shatter (Shatter, default options).


### 2711_ef16_create_curve_flow: LIMIT

Effects > Flow > Create Curve Flow (CurveFlow, default options) along a selected curve.

- query out_t: Maya ('Circles', 'ControlObjects', 'Flow', 'Flow_circle_0_0', 'Flow_circle_0_0_pointConstraint1', 'Flow_circle_0_0_tangentConstraint1', 'Flow_circle_0_1', 'Flow_circle_0_1_pointConstraint1', 'Flow_circle_0_1_tangentConstraint1', 'Flow_circle_0_2', 'Flow_circle_0_2_pointConstraint1', 'Flow_circle_0_2_tangentConstraint1', 'Flow_circle_0_3', 'Flow_circle_0_3_pointConstraint1', 'Flow_circle_0_3_tangentConstraint1', 'Flow_circle_0_4', 'Flow_circle_0_4_pointConstraint1', 'Flow_circle_0_4_tangentConstraint1', 'Flow_circle_1_1', 'Flow_circle_1_1_pointConstraint1', 'Flow_circle_1_1_tangentConstraint1', 'Flow_circle_1_2', 'Flow_circle_1_2_pointConstraint1', 'Flow_circle_1_2_tangentConstraint1', 'Flow_circle_1_3', 'Flow_circle_1_3_pointConstraint1', 'Flow_circle_1_3_tangentConstraint1', 'Flow_circle_1_4', 'Flow_circle_1_4_pointConstraint1', 'Flow_circle_1_4_tangentConstraint1', 'Flow_circle_2_1', 'Flow_circle_2_1_pointConstraint1', 'Flow_circle_2_1_tangentConstraint1', 'Flow_circle_2_2', 'Flow_circle_2_2_pointConstraint1', 'Flow_circle_2_2_tangentConstraint1', 'Flow_circle_2_3', 'Flow_circle_2_3_pointConstraint1', 'Flow_circle_2_3_tangentConstraint1', 'Flow_circle_2_4', 'Flow_circle_2_4_pointConstraint1', 'Flow_circle_2_4_tangentConstraint1', 'Flow_circle_3_1', 'Flow_circle_3_1_pointConstraint1', 'Flow_circle_3_1_tangentConstraint1', 'Flow_circle_3_2', 'Flow_circle_3_2_pointConstraint1', 'Flow_circle_3_2_tangentConstraint1', 'Flow_circle_3_3', 'Flow_circle_3_3_pointConstraint1', 'Flow_circle_3_3_tangentConstraint1', 'Flow_circle_3_4', 'Flow_circle_3_4_pointConstraint1', 'Flow_circle_3_4_tangentConstraint1', 'Flow_circle_4_1', 'Flow_circle_4_1_pointConstraint1', 'Flow_circle_4_1_tangentConstraint1', 'Flow_circle_4_2', 'Flow_circle_4_2_pointConstraint1', 'Flow_circle_4_2_tangentConstraint1', 'Flow_circle_4_3', 'Flow_circle_4_3_pointConstraint1', 'Flow_circle_4_3_tangentConstraint1', 'Flow_circle_4_4', 'Flow_circle_4_4_pointConstraint1', 'Flow_circle_4_4_tangentConstraint1', 'Flow_circles', 'Flow_controlCircles', 'Flow_controlLocators', 'Flow_distanceShell', 'Flow_emitter', 'Flow_goal', 'Flow_locator_0_0', 'Flow_locator_0_1', 'Flow_locator_0_2', 'Flow_locator_0_3', 'Flow_locator_0_4', 'Flow_locator_1_1', 'Flow_locator_1_2', 'Flow_locator_1_3', 'Flow_locator_1_4', 'Flow_locator_2_1', 'Flow_locator_2_2', 'Flow_locator_2_3', 'Flow_locator_2_4', 'Flow_locator_3_1', 'Flow_locator_3_2', 'Flow_locator_3_3', 'Flow_locator_3_4', 'Flow_locator_4_1', 'Flow_locator_4_2', 'Flow_locator_4_3', 'Flow_locator_4_4', 'Flow_locators', 'Flow_particle', 'Flow_scalableCircles', 'Flow_subCircles', 'Flow_subLocators', 'Locators', 'SelectionLocal', 'SelectionLocator', 'SelectionLocator_pointConstraint1', 'control_Circle_0', 'control_Circle_0_pointConstraint1', 'control_Circle_0_tangentConstraint1', 'control_Circle_1', 'control_Circle_1_pointConstraint1', 'control_Circle_1_tangentConstraint1', 'control_Circle_2', 'control_Circle_2_pointConstraint1', 'control_Circle_2_tangentConstraint1', 'control_Circle_3', 'control_Circle_3_pointConstraint1', 'control_Circle_3_tangentConstraint1', 'control_Circle_4', 'control_Circle_4_pointConstraint1', 'control_Circle_4_tangentConstraint1', 'control_Circle_5', 'control_Circle_5_pointConstraint1', 'control_Circle_5_tangentConstraint1', 'path', 'superDuplicatedCurve1', 'superDuplicatedCurveShape1->Flow_controlLocator_0', 'superDuplicatedCurveShape1->Flow_controlLocator_1', 'superDuplicatedCurveShape1->Flow_controlLocator_2', 'superDuplicatedCurveShape1->Flow_controlLocator_3', 'superDuplicatedCurveShape1->Flow_controlLocator_4', 'superDuplicatedCurveShape1->Flow_controlLocator_5'), ours ('Circles', 'ControlObjects', 'Flow', 'Flow_circle_0_0', 'Flow_circle_0_0_pointConstraint1', 'Flow_circle_0_0_tangentConstraint1', 'Flow_circle_0_1', 'Flow_circle_0_1_pointConstraint1', 'Flow_circle_0_1_tangentConstraint1', 'Flow_circle_0_2', 'Flow_circle_0_2_pointConstraint1', 'Flow_circle_0_2_tangentConstraint1', 'Flow_circle_0_3', 'Flow_circle_0_3_pointConstraint1', 'Flow_circle_0_3_tangentConstraint1', 'Flow_circle_0_4', 'Flow_circle_0_4_pointConstraint1', 'Flow_circle_0_4_tangentConstraint1', 'Flow_circle_1_1', 'Flow_circle_1_1_pointConstraint1', 'Flow_circle_1_1_tangentConstraint1', 'Flow_circle_1_2', 'Flow_circle_1_2_pointConstraint1', 'Flow_circle_1_2_tangentConstraint1', 'Flow_circle_1_3', 'Flow_circle_1_3_pointConstraint1', 'Flow_circle_1_3_tangentConstraint1', 'Flow_circle_1_4', 'Flow_circle_1_4_pointConstraint1', 'Flow_circle_1_4_tangentConstraint1', 'Flow_circle_2_1', 'Flow_circle_2_1_pointConstraint1', 'Flow_circle_2_1_tangentConstraint1', 'Flow_circle_2_2', 'Flow_circle_2_2_pointConstraint1', 'Flow_circle_2_2_tangentConstraint1', 'Flow_circle_2_3', 'Flow_circle_2_3_pointConstraint1', 'Flow_circle_2_3_tangentConstraint1', 'Flow_circle_2_4', 'Flow_circle_2_4_pointConstraint1', 'Flow_circle_2_4_tangentConstraint1', 'Flow_circle_3_1', 'Flow_circle_3_1_pointConstraint1', 'Flow_circle_3_1_tangentConstraint1', 'Flow_circle_3_2', 'Flow_circle_3_2_pointConstraint1', 'Flow_circle_3_2_tangentConstraint1', 'Flow_circle_3_3', 'Flow_circle_3_3_pointConstraint1', 'Flow_circle_3_3_tangentConstraint1', 'Flow_circle_3_4', 'Flow_circle_3_4_pointConstraint1', 'Flow_circle_3_4_tangentConstraint1', 'Flow_circle_4_1', 'Flow_circle_4_1_pointConstraint1', 'Flow_circle_4_1_tangentConstraint1', 'Flow_circle_4_2', 'Flow_circle_4_2_pointConstraint1', 'Flow_circle_4_2_tangentConstraint1', 'Flow_circle_4_3', 'Flow_circle_4_3_pointConstraint1', 'Flow_circle_4_3_tangentConstraint1', 'Flow_circle_4_4', 'Flow_circle_4_4_pointConstraint1', 'Flow_circle_4_4_tangentConstraint1', 'Flow_circles', 'Flow_controlCircles', 'Flow_controlLocator_0', 'Flow_controlLocator_1', 'Flow_controlLocator_2', 'Flow_controlLocator_3', 'Flow_controlLocator_4', 'Flow_controlLocator_5', 'Flow_controlLocators', 'Flow_distanceShell', 'Flow_emitter', 'Flow_goal', 'Flow_locator_0_0', 'Flow_locator_0_1', 'Flow_locator_0_2', 'Flow_locator_0_3', 'Flow_locator_0_4', 'Flow_locator_1_1', 'Flow_locator_1_2', 'Flow_locator_1_3', 'Flow_locator_1_4', 'Flow_locator_2_1', 'Flow_locator_2_2', 'Flow_locator_2_3', 'Flow_locator_2_4', 'Flow_locator_3_1', 'Flow_locator_3_2', 'Flow_locator_3_3', 'Flow_locator_3_4', 'Flow_locator_4_1', 'Flow_locator_4_2', 'Flow_locator_4_3', 'Flow_locator_4_4', 'Flow_locators', 'Flow_particle', 'Flow_scalableCircles', 'Flow_subCircles', 'Flow_subLocators', 'Locators', 'SelectionLocal', 'SelectionLocator', 'SelectionLocator_pointConstraint1', 'control_Circle_0', 'control_Circle_0_pointConstraint1', 'control_Circle_0_tangentConstraint1', 'control_Circle_1', 'control_Circle_1_pointConstraint1', 'control_Circle_1_tangentConstraint1', 'control_Circle_2', 'control_Circle_2_pointConstraint1', 'control_Circle_2_tangentConstraint1', 'control_Circle_3', 'control_Circle_3_pointConstraint1', 'control_Circle_3_tangentConstraint1', 'control_Circle_4', 'control_Circle_4_pointConstraint1', 'control_Circle_4_tangentConstraint1', 'control_Circle_5', 'control_Circle_5_pointConstraint1', 'control_Circle_5_tangentConstraint1', 'path', 'superDuplicatedCurve1')
- Flow_controlLocator_0 parent: Maya 'superDuplicatedCurveShape1', ours 'superDuplicatedCurve1'
- Flow_controlLocator_1 parent: Maya 'superDuplicatedCurveShape1', ours 'superDuplicatedCurve1'
- Flow_controlLocator_1 rotate_pivot_wsX: Maya 0, ours 0.2
- Flow_controlLocator_2 parent: Maya 'superDuplicatedCurveShape1', ours 'superDuplicatedCurve1'
- Flow_controlLocator_2 rotate_pivot_wsX: Maya 0, ours 0.4
- Flow_controlLocator_3 parent: Maya 'superDuplicatedCurveShape1', ours 'superDuplicatedCurve1'
- Flow_controlLocator_3 rotate_pivot_wsX: Maya 0, ours 0.6
- Flow_controlLocator_4 parent: Maya 'superDuplicatedCurveShape1', ours 'superDuplicatedCurve1'
- Flow_controlLocator_4 rotate_pivot_wsX: Maya 0, ours 0.8
- Flow_controlLocator_5 parent: Maya 'superDuplicatedCurveShape1', ours 'superDuplicatedCurve1'
- Flow_controlLocator_5 rotate_pivot_wsX: Maya 0, ours 1
- SelectionLocal translateX: Maya 0.1767, ours 0; translateY: Maya 0.7142, ours 0; translateZ: Maya -0.6101, ours -0
- SelectionLocal rotate_pivot_wsX: Maya 0.3534, ours 0; rotate_pivot_wsY: Maya 1.4285, ours 0; rotate_pivot_wsZ: Maya -1.2202, ours -0
- SelectionLocal world position: Maya (0.3534, 1.4285, -1.2202), ours (0, 0, 0)
- SelectionLocator translateX: Maya 0.3534, ours 0; translateY: Maya 1.4285, ours 0; translateZ: Maya -1.2202, ours 0
- SelectionLocator rotate_pivot_wsX: Maya 0.3534, ours 0; rotate_pivot_wsY: Maya 1.4285, ours 0; rotate_pivot_wsZ: Maya -1.2202, ours -0
- SelectionLocator world position: Maya (0.3534, 1.4285, -1.2202), ours (0, 0, 0)

- note: known limit: the rig (circles and locators on the curve with their point / tangent constraints, groups and pivots, copy, shell, goal, emitter, particle, selection) matches; Maya's six control locators are underworld nodes in the copied curve's parameter space (superDuplicatedCurveShape1->Flow_controlLocator_N), which Blender has no counterpart for (here children of the copy), and SelectionLocal's offset (0.18, 0.71, -0.61) has no documented source (the kit leaves it at 0)

### 2712_ef_delete_selected_flow: PASS

Effects > Flow > Delete Selected Flow (DeleteSurfaceFlow) of a selected surface flow.


### 2713_ef16_smoke: PASS

Effects > Smoke (Smoke, default options) of a selected sphere.


### 2714_ca_geometry_cache_create: PASS

Cache > Geometry Cache > Create New Cache (geometryCache, default options) of a bent, keyed cube.


- note: ls -sl: Maya ['boxShape'], ours ['box']

### 2715_ca_gc_geometryexportcache: PASS

Cache > Geometry Cache > Export Cache (geometryExportCache, default options) of a cached cube.


### 2716_ca_gc_disableallgeometrycache: PASS

Cache > Geometry Cache > Disable All Caches On Selected (DisableAllGeometryCache, default options) of a cached cube.


### 2717_ca_gc_enableallgeometrycache: PASS

Cache > Geometry Cache > Enable All Caches On Selected (EnableAllGeometryCache, default options) of a cached cube.


### 2718_ca_gc_geometryreplacecache: PASS

Cache > Geometry Cache > Replace Cache (geometryReplaceCache, default options) of a cached cube.


- note: ls -sl: Maya ['boxShape'], ours ['box']

### 2719_ca_gc_geometrymergecache: PASS

Cache > Geometry Cache > Merge Caches (geometryMergeCache, default options) of a cached cube.


### 271_material_ramp_shader: PASS

shadingNode rampShader -asShader: specularity, eccentricity, first colour / specular colour entries, colorInput.

Issues: #475


### 2720_ca_gc_deletegeometrycache: PASS

Cache > Geometry Cache > Delete Cache (deleteGeometryCache, default options) of a cached cube.


### 2721_ca_gc_geometryappendcache: PASS

Cache > Geometry Cache > Append to Cache (geometryAppendCache, default options) of a cached cube.


### 2722_ca_gc_geometryreplacecacheframes: PASS

Cache > Geometry Cache > Replace Cache Frame (geometryReplaceCacheFrames, default options) of a cached cube.


### 2723_ca_gc_geometrydeletecacheframes: PASS

Cache > Geometry Cache > Delete Cache Frame (geometryDeleteCacheFrames, default options) of a cached cube.


### 2724_ca_gc_deletehistoryaheadofgeomcache: PASS

Cache > Geometry Cache > Delete History Ahead of Cache (deleteHistoryAheadOfGeomCache, default options) of a cached cube.


### 2725_nc_create_ncloth_cache: LIMIT

nCache > Create New Cache > nObject (nClothCache, default options) of a cloth over frames 1-5.

- query out_pts: Maya ((-1, 1.8634, 1), (0, 1.8634, 0), (1, 1.8634, -1)), ours ((-1, 1.9215, 1), (-0, 1.9215, -0), (1, 1.9215, -1))
- outputCloth1: 25 of 25 vertices differ (max 0.0581 cm)
-   vertex 22: Maya (0, 1.8634, -1), ours (2.263e-07, 1.9215, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9215, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9215, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9215, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9215, -1)
-   vertex 11: Maya (-0.5, 1.8634, 0), ours (-0.5, 1.9215, 3.547e-07)
-   vertex 15: Maya (-1, 1.8634, -0.5), ours (-1, 1.9215, -0.5)
-   vertex 19: Maya (1, 1.8634, -0.5), ours (1, 1.9215, -0.5)
-   ... 17 more

- note: ls -sl: Maya ['nClothShape1'], ours ['nCloth1']
- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2726_nc_nclothmergecache: LIMIT

nCache > Merge Caches > nObject (nClothMergeCache, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.0581 cm)
-   vertex 22: Maya (0, 1.8634, -1), ours (2.263e-07, 1.9215, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9215, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9215, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9215, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9215, -1)
-   vertex 11: Maya (-0.5, 1.8634, 0), ours (-0.5, 1.9215, 3.547e-07)
-   vertex 15: Maya (-1, 1.8634, -0.5), ours (-1, 1.9215, -0.5)
-   vertex 19: Maya (1, 1.8634, -0.5), ours (1, 1.9215, -0.5)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2727_nc_nclothreplacecache: LIMIT

nCache > Replace Caches > nObject (nClothReplaceCache, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.0581 cm)
-   vertex 22: Maya (0, 1.8634, -1), ours (2.263e-07, 1.9215, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9215, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9215, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9215, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9215, -1)
-   vertex 11: Maya (-0.5, 1.8634, 0), ours (-0.5, 1.9215, 3.547e-07)
-   vertex 15: Maya (-1, 1.8634, -0.5), ours (-1, 1.9215, -0.5)
-   vertex 19: Maya (1, 1.8634, -0.5), ours (1, 1.9215, -0.5)
-   ... 17 more

- note: ls -sl: Maya ['nClothShape1'], ours ['nCloth1']
- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2728_nc_enableallcaches: LIMIT

nCache > Enable All Caches on Selected (EnableAllCaches, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.0581 cm)
-   vertex 22: Maya (0, 1.8634, -1), ours (2.263e-07, 1.9215, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9215, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9215, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9215, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9215, -1)
-   vertex 11: Maya (-0.5, 1.8634, 0), ours (-0.5, 1.9215, 3.547e-07)
-   vertex 15: Maya (-1, 1.8634, -0.5), ours (-1, 1.9215, -0.5)
-   vertex 19: Maya (1, 1.8634, -0.5), ours (1, 1.9215, -0.5)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2729_nc_disableallcaches: LIMIT

nCache > Disable All Caches on Selected (DisableAllCaches, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.0581 cm)
-   vertex 22: Maya (0, 1.8634, -1), ours (2.263e-07, 1.9215, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9215, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9215, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9215, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9215, -1)
-   vertex 11: Maya (-0.5, 1.8634, 0), ours (-0.5, 1.9215, 3.547e-07)
-   vertex 15: Maya (-1, 1.8634, -0.5), ours (-1, 1.9215, -0.5)
-   vertex 19: Maya (1, 1.8634, -0.5), ours (1, 1.9215, -0.5)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2730_nc_cacheappend: LIMIT

nCache > Append to Cache (cacheAppend, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.1577 cm)
-   vertex 24: Maya (1, 1.6142, -1), ours (1, 1.7719, -1)
-   vertex 20: Maya (-1, 1.6142, -1), ours (-1, 1.7719, -1)
-   vertex 23: Maya (0.5, 1.6142, -1), ours (0.5, 1.7719, -1)
-   vertex 22: Maya (0, 1.6142, -1), ours (1.018e-08, 1.7719, -1)
-   vertex 21: Maya (-0.5, 1.6142, -1), ours (-0.5, 1.7719, -1)
-   vertex 12: Maya (0, 1.6142, 0), ours (3.937e-07, 1.7719, 3.978e-08)
-   vertex 13: Maya (0.5, 1.6142, 0), ours (0.5, 1.7719, 3.556e-07)
-   vertex 14: Maya (1, 1.6142, 0), ours (1, 1.7719, 3.031e-07)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2731_nc_fluiddeletecache: LIMIT

nCache > Delete Cache (fluidDeleteCache, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.0581 cm)
-   vertex 22: Maya (0, 1.8634, -1), ours (2.263e-07, 1.9215, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9215, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9215, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9215, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9215, -1)
-   vertex 11: Maya (-0.5, 1.8634, 0), ours (-0.5, 1.9215, 3.547e-07)
-   vertex 15: Maya (-1, 1.8634, -0.5), ours (-1, 1.9215, -0.5)
-   vertex 19: Maya (1, 1.8634, -0.5), ours (1, 1.9215, -0.5)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2732_nc_replacecacheframes: LIMIT

nCache > Replace Cache Frame (replaceCacheFrames, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.01697 cm)
-   vertex 20: Maya (-1, 1.962, -1), ours (-1, 1.979, -1)
-   vertex 24: Maya (1, 1.962, -1), ours (1, 1.979, -1)
-   vertex 21: Maya (-0.5, 1.962, -1), ours (-0.5, 1.979, -1)
-   vertex 23: Maya (0.5, 1.962, -1), ours (0.5, 1.979, -1)
-   vertex 22: Maya (0, 1.962, -1), ours (3.986e-12, 1.979, -1)
-   vertex 15: Maya (-1, 1.962, -0.5), ours (-1, 1.979, -0.5)
-   vertex 19: Maya (1, 1.962, -0.5), ours (1, 1.979, -0.5)
-   vertex 10: Maya (-1, 1.962, 0), ours (-1, 1.979, 1.494e-07)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2733_nc_fluiddeletecacheframes: LIMIT

nCache > Delete Cache Frame (fluidDeleteCacheFrames, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.0581 cm)
-   vertex 22: Maya (0, 1.8634, -1), ours (2.263e-07, 1.9215, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9215, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9215, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9215, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9215, -1)
-   vertex 11: Maya (-0.5, 1.8634, 0), ours (-0.5, 1.9215, 3.547e-07)
-   vertex 15: Maya (-1, 1.8634, -0.5), ours (-1, 1.9215, -0.5)
-   vertex 19: Maya (1, 1.8634, -0.5), ours (1, 1.9215, -0.5)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2734_nc_movecachetoinput: LIMIT

nCache > Transfer Cache To Input Mesh (MoveCacheToInput, default options) of a cached cloth.

- outputCloth1: 25 of 25 vertices differ (max 0.09126 cm)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 1.9546, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 1.9546, -1)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 1.9546, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 1.9546, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (3.251e-10, 1.9546, -1)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 1.9546, 0.5)
-   vertex 8: Maya (0.5, 1.8634, 0.5), ours (0.5, 1.9546, 0.5)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 1.9546, 0.5)
-   ... 17 more

- note: known limit: the cloth's points are Blender's cloth solve, not Maya's Nucleus (free fall of the 2 x 2 plane by frame 5: Maya 0.1366, ours 0.0785; Nucleus air drag and substeps differ); the cache nodes (cacheFile / cacheBlend / historySwitch), enable states, history, selection and queries match

### 2735_nc_create_fluid_cache: PASS

nCache > Create New Cache > Maya Fluid (CreateFluidCache, default options) of a 3D container.


### 2736_nc_fluidmergecache: PASS

nCache > Merge Caches > Maya Fluid (fluidMergeCache, default options) of a cached 3D container.


### 2737_nc_fluidreplacecache: PASS

nCache > Replace Caches > Maya Fluid (fluidReplaceCache, default options) of a cached 3D container.


### 2738_nc_particle_disk_cache: PASS

nCache > Create Particle Disk Cache (CreateParticleDiskCache, default options) of a particle emitter.


### 2739_nc_memory_enable: PASS

nCache > Memory Caching > Enable (EnableMemoryCaching) of a selected particle object.


### 2740_nc_memory_disable: PASS

nCache > Memory Caching > Disable (DisableMemoryCaching) of a selected particle object.


### 2741_nc_memory_delete: PASS

nCache > Memory Caching > Delete (DeleteMemoryCaching) of a selected particle object.


### 2742_rn_set_nurbs_tessellation: PASS

Render > Set NURBS Tessellation (PerformTessellationSetup, default options) of a selected NURBS sphere.


### 2743_st_make_links: PASS

Stereo > Make Links (MakeStereoLinks): a stereo rig and a camera set selected.


### 2744_st_break_links: PASS

Stereo > Break Links (BreakStereoRigs) after Make Links.


### 2745_ge16_select_all: PASS

Graph Editor > Select > All (selectKey(b)).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2746_ge16_select_curve: PASS

Graph Editor > Select > Curve (selectKey(b + "_translateX")).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2747_ge16_select_key: PASS

Graph Editor > Select > Key (selectKey(b + "_translateX", time=(10, 10), keyframe=True)).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2748_ge16_select_in_tangent: PASS

Graph Editor > Select > In Tangent (selectKey(b + "_translateX", time=(10, 10), inTangent=True)).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2749_ge16_select_out_tangent: PASS

Graph Editor > Select > Out Tangent (selectKey(b + "_translateX", time=(10, 10), outTangent=True)).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2750_uve16_texsnapstackshells: PASS

UV Editor > Modify > Snap and Stack (texSnapStackShells) of the two shells of a cut plane.


### 2751_uve16_texstackshells: PASS

UV Editor > Modify > Stack Shells (texStackShells({})) of the two shells of a cut plane.


### 2752_uve16_snap_together: PASS

UV Editor > Modify > Snap Together (UVSnapTogether, default options): two UVs of one shell, then two of the other.


### 2753_uve_share_uv_instances: PASS

UV Editor > UV Sets > Per Instance Sharing > Share Instances (ShareUVInstances) of an instanced cube.


### 2754_uve_select_shared_uv_instances: PASS

UV Editor > UV Sets > Per Instance Sharing > Select Shared Instances (SelectSharedUVInstances).


### 2755_uve_make_instance_current: PASS

UV Editor > UV Sets > Per Instance Sharing > Make Selected Instance Current (MakeUVInstanceCurrent).


### 2756_hs_convert_to_file_texture: PASS

Hypershade > Edit > Convert to File Texture (Maya Software) (convertSolidTx, the menu's 256x256 default) of a ramp on a plane.


### 2757_ref_save_reference_edits: LIMIT

Reference Editor > File > Save Reference Edits (file -saveReference) after moving the referenced cube.

- unsupported: file: Invalid flag 'saveReference'
- query out_edits: Maya 0, ours not reached
- query out_pos: Maya (0, 3, 0), ours not reached
- transforms only in ours: prop:box
- mesh prop:boxShape only in ours

- note: known limit: Save Reference Edits rewrites the referenced scene file with the edits; a kit reference is a Blender library link + overrides, and Blender can't write into a linked library file from the file that links it (and the kit has no .ma writer: r16_edits.ma is r16_edits.blend)

### 2758_tx_constraint_clip: PASS

Trax Editor > Create > Constraint Clip (CreateConstraintClip, default options) of a point-constrained cube in a character.


### 2759_tx_expression_clip: PASS

Trax Editor > Create > Expression Clip (CreateExpressionClip, default options) of an expression-driven cube in a character.


### 2761_hs_export_selected_network: PASS

Hypershade > File > Export Selected Network (HypershadeExportSelectedNetwork) of a selected material.


### 2800_ncl_tex2vtx_bend: PASS

nCloth > Convert Texture to Vertex Map > Bend (nClothTextureMapToVtxMap bendMap ""): a black-grey-white V ramp on the nCloth.bendMap sampled at each vertex's UV into bendPerVertex.


### 2801_ncl_tex2vtx_bendAngleDropoff: PASS

nCloth > Convert Texture to Vertex Map > Bend Angle Dropoff (nClothTextureMapToVtxMap bendAngleDropoffMap ""): a black-grey-white V ramp on the nCloth.bendAngleDropoffMap sampled at each vertex's UV into bendAngleDropoffPerVertex.


### 2802_ncl_tex2vtx_bounce: PASS

nCloth > Convert Texture to Vertex Map > Bounce (nClothTextureMapToVtxMap bounceMap ""): a black-grey-white V ramp on the nCloth.bounceMap sampled at each vertex's UV into bouncePerVertex.


### 2803_ncl_tex2vtx_collideStrength: PASS

nCloth > Convert Texture to Vertex Map > Collide Strength (nClothTextureMapToVtxMap collideStrengthMap ""): a black-grey-white V ramp on the nCloth.collideStrengthMap sampled at each vertex's UV into collideStrengthPerVertex.


### 2804_ncl_tex2vtx_compression: PASS

nCloth > Convert Texture to Vertex Map > Compression (nClothTextureMapToVtxMap compressionMap ""): a black-grey-white V ramp on the nCloth.compressionMap sampled at each vertex's UV into compressionPerVertex.


### 2805_ncl_tex2vtx_damp: PASS

nCloth > Convert Texture to Vertex Map > Damp (nClothTextureMapToVtxMap dampMap ""): a black-grey-white V ramp on the nCloth.dampMap sampled at each vertex's UV into dampPerVertex.


### 2806_ncl_tex2vtx_deform: PASS

nCloth > Convert Texture to Vertex Map > Deformability (nClothTextureMapToVtxMap deformMap ""): a black-grey-white V ramp on the nCloth.deformMap sampled at each vertex's UV into deformPerVertex.


### 2807_ncl_tex2vtx_drag: PASS

nCloth > Convert Texture to Vertex Map > Drag (nClothTextureMapToVtxMap dragMap ""): a black-grey-white V ramp on the nCloth.dragMap sampled at each vertex's UV into dragPerVertex.


### 2808_ncl_tex2vtx_fieldMagnitude: PASS

nCloth > Convert Texture to Vertex Map > Field Magnitude (nClothTextureMapToVtxMap fieldMagnitudeMap ""): a black-grey-white V ramp on the nCloth.fieldMagnitudeMap sampled at each vertex's UV into fieldMagnitudePerVertex.


### 2809_ncl_tex2vtx_friction: PASS

nCloth > Convert Texture to Vertex Map > Friction (nClothTextureMapToVtxMap frictionMap ""): a black-grey-white V ramp on the nCloth.frictionMap sampled at each vertex's UV into frictionPerVertex.


### 2810_ncl_tex2vtx_inputAttract: PASS

nCloth > Convert Texture to Vertex Map > Input Attract (nClothTextureMapToVtxMap inputAttractMap ""): a black-grey-white V ramp on the nCloth.inputAttractMap sampled at each vertex's UV into inputAttractPerVertex.


### 2811_ncl_tex2vtx_lift: PASS

nCloth > Convert Texture to Vertex Map > Lift (nClothTextureMapToVtxMap liftMap ""): a black-grey-white V ramp on the nCloth.liftMap sampled at each vertex's UV into liftPerVertex.


### 2812_ncl_tex2vtx_mass: PASS

nCloth > Convert Texture to Vertex Map > Mass (nClothTextureMapToVtxMap massMap ""): a black-grey-white V ramp on the nCloth.massMap sampled at each vertex's UV into massPerVertex.


### 2813_ncl_tex2vtx_restLengthScale: PASS

nCloth > Convert Texture to Vertex Map > Rest Length Scale (nClothTextureMapToVtxMap restLengthScaleMap ""): a black-grey-white V ramp on the nCloth.restLengthScaleMap sampled at each vertex's UV into restLengthScalePerVertex.


### 2814_ncl_tex2vtx_restitutionAngle: PASS

nCloth > Convert Texture to Vertex Map > Restitution Angle (nClothTextureMapToVtxMap restitutionAngleMap ""): a black-grey-white V ramp on the nCloth.restitutionAngleMap sampled at each vertex's UV into restitutionAnglePerVertex.


### 2815_ncl_tex2vtx_rigidity: PASS

nCloth > Convert Texture to Vertex Map > Rigidity (nClothTextureMapToVtxMap rigidityMap ""): a black-grey-white V ramp on the nCloth.rigidityMap sampled at each vertex's UV into rigidityPerVertex.


### 2816_ncl_tex2vtx_stickiness: PASS

nCloth > Convert Texture to Vertex Map > Stickiness (nClothTextureMapToVtxMap stickinessMap ""): a black-grey-white V ramp on the nCloth.stickinessMap sampled at each vertex's UV into stickinessPerVertex.


### 2817_ncl_tex2vtx_stretch: PASS

nCloth > Convert Texture to Vertex Map > Stretch (nClothTextureMapToVtxMap stretchMap ""): a black-grey-white V ramp on the nCloth.stretchMap sampled at each vertex's UV into stretchPerVertex.


### 2818_ncl_tex2vtx_tangentialDrag: PASS

nCloth > Convert Texture to Vertex Map > Tangential Drag (nClothTextureMapToVtxMap tangentialDragMap ""): a black-grey-white V ramp on the nCloth.tangentialDragMap sampled at each vertex's UV into tangentialDragPerVertex.


### 2819_ncl_tex2vtx_thickness: PASS

nCloth > Convert Texture to Vertex Map > Thickness (nClothTextureMapToVtxMap thicknessMap ""): a black-grey-white V ramp on the nCloth.thicknessMap sampled at each vertex's UV into thicknessPerVertex.


### 2820_ncl_tex2vtx_wrinkle: PASS

nCloth > Convert Texture to Vertex Map > Wrinkle (nClothTextureMapToVtxMap wrinkleMap ""): a black-grey-white V ramp on the nCloth.wrinkleMap sampled at each vertex's UV into wrinklePerVertex.


### 2821_ncn_tex2vtx_glueStrength: PASS

nConstraint > Convert Texture to Vertex Map > Glue Strength (nComponentTextureMapToVtxMap glueStrengthMap): a black-grey-white V ramp on nComponent.glueStrengthMap sampled at each vertex's UV into glueStrengthPerVertex.


### 2822_ncn_tex2vtx_strength: PASS

nConstraint > Convert Texture to Vertex Map > Strength (nComponentTextureMapToVtxMap strengthMap): a black-grey-white V ramp on nComponent.strengthMap sampled at each vertex's UV into strengthPerVertex.


### 2823_ncn_tex2vtx_weight: PASS

nConstraint > Convert Texture to Vertex Map > Weight (nComponentTextureMapToVtxMap weightMap): a black-grey-white V ramp on nComponent.weightMap sampled at each vertex's UV into weightPerVertex.


### 2824_ncl_vtx2tex_bend: PASS

nCloth > Convert Vertex to Texture Map > Bend (nClothVtxMapToTextureMap 1 { "bendMap", "bend", "0", "" }) of per-vertex bend values (0, 0.05, ... 0.75).


### 2825_ncl_vtx2tex_bendAngleDropoff: PASS

nCloth > Convert Vertex to Texture Map > Bend Angle Dropoff (nClothVtxMapToTextureMap 1 { "bendAngleDropoffMap", "bendAngleDropoff", "0", "" }) of per-vertex bendAngleDropoff values (0, 0.05, ... 0.75).


### 2826_ncl_vtx2tex_bounce: PASS

nCloth > Convert Vertex to Texture Map > Bounce (nClothVtxMapToTextureMap 1 { "bounceMap", "bounce", "1", "" }) of per-vertex bounce values (0, 0.05, ... 0.75).


### 2827_ncl_vtx2tex_collideStrength: PASS

nCloth > Convert Vertex to Texture Map > Collide Strength (nClothVtxMapToTextureMap 1 { "collideStrengthMap", "collideStrength", "1", "" }) of per-vertex collideStrength values (0, 0.05, ... 0.75).


### 2828_ncl_vtx2tex_compression: PASS

nCloth > Convert Vertex to Texture Map > Compression (nClothVtxMapToTextureMap 1 { "compressionMap", "compression", "0", "" }) of per-vertex compression values (0, 0.05, ... 0.75).


### 2829_ncl_vtx2tex_damp: PASS

nCloth > Convert Vertex to Texture Map > Damp (nClothVtxMapToTextureMap 1 { "dampMap", "damp", "0", "" }) of per-vertex damp values (0, 0.05, ... 0.75).


### 2830_ncl_vtx2tex_deform: PASS

nCloth > Convert Vertex to Texture Map > Deformability (nClothVtxMapToTextureMap 1 { "deformMap", "deform", "0", "" }) of per-vertex deform values (0, 0.05, ... 0.75).


### 2831_ncl_vtx2tex_drag: PASS

nCloth > Convert Vertex to Texture Map > Drag (nClothVtxMapToTextureMap 1 { "dragMap", "drag", "0", "" }) of per-vertex drag values (0, 0.05, ... 0.75).


### 2832_ncl_vtx2tex_fieldMagnitude: PASS

nCloth > Convert Vertex to Texture Map > Field Magnitude (nClothVtxMapToTextureMap 1 { "fieldMagnitudeMap", "fieldMagnitude", "1", "" }) of per-vertex fieldMagnitude values (0, 0.05, ... 0.75).


### 2833_ncl_vtx2tex_friction: PASS

nCloth > Convert Vertex to Texture Map > Friction (nClothVtxMapToTextureMap 1 { "frictionMap", "friction", "1", "" }) of per-vertex friction values (0, 0.05, ... 0.75).


### 2834_ncl_vtx2tex_inputAttract: PASS

nCloth > Convert Vertex to Texture Map > Input Attract (nClothVtxMapToTextureMap 1 { "inputAttractMap", "inputAttract", "0", "" }) of per-vertex inputAttract values (0, 0.05, ... 0.75).


### 2835_ncl_vtx2tex_lift: PASS

nCloth > Convert Vertex to Texture Map > Lift (nClothVtxMapToTextureMap 1 { "liftMap", "lift", "0", "" }) of per-vertex lift values (0, 0.05, ... 0.75).


### 2836_ncl_vtx2tex_mass: PASS

nCloth > Convert Vertex to Texture Map > Mass (nClothVtxMapToTextureMap 1 { "massMap", "mass", "0", "" }) of per-vertex mass values (0, 0.05, ... 0.75).


### 2837_ncl_vtx2tex_restLengthScale: PASS

nCloth > Convert Vertex to Texture Map > Rest Length Scale (nClothVtxMapToTextureMap 1 { "restLengthScaleMap", "restLengthScale", "0", "" }) of per-vertex restLengthScale values (0, 0.05, ... 0.75).


### 2838_ncl_vtx2tex_restitutionAngle: PASS

nCloth > Convert Vertex to Texture Map > Restitution Angle (nClothVtxMapToTextureMap 1 { "restitutionAngleMap", "restitutionAngle", "0", "" }) of per-vertex restitutionAngle values (0, 0.05, ... 0.75).


### 2839_ncl_vtx2tex_rigidity: PASS

nCloth > Convert Vertex to Texture Map > Rigidity (nClothVtxMapToTextureMap 1 { "rigidityMap", "rigidity", "0", "" }) of per-vertex rigidity values (0, 0.05, ... 0.75).


### 2840_ncl_vtx2tex_stickiness: PASS

nCloth > Convert Vertex to Texture Map > Stickiness (nClothVtxMapToTextureMap 1 { "stickinessMap", "stickiness", "1", "" }) of per-vertex stickiness values (0, 0.05, ... 0.75).


### 2841_ncl_vtx2tex_stretch: PASS

nCloth > Convert Vertex to Texture Map > Stretch (nClothVtxMapToTextureMap 1 { "stretchMap", "stretch", "0", "" }) of per-vertex stretch values (0, 0.05, ... 0.75).


### 2842_ncl_vtx2tex_tangentialDrag: PASS

nCloth > Convert Vertex to Texture Map > Tangential Drag (nClothVtxMapToTextureMap 1 { "tangentialDragMap", "tangentialDrag", "0", "" }) of per-vertex tangentialDrag values (0, 0.05, ... 0.75).


### 2843_ncl_vtx2tex_thickness: PASS

nCloth > Convert Vertex to Texture Map > Thickness (nClothVtxMapToTextureMap 1 { "thicknessMap", "thickness", "1", "" }) of per-vertex thickness values (0, 0.05, ... 0.75).


### 2844_ncl_vtx2tex_wrinkle: PASS

nCloth > Convert Vertex to Texture Map > Wrinkle (nClothVtxMapToTextureMap 1 { "wrinkleMap", "wrinkle", "0", "" }) of per-vertex wrinkle values (0, 0.05, ... 0.75).


### 2845_ncn_vtx2tex_glueStrength: PASS

nConstraint > Convert Vertex to Texture Map > Glue Strength (nClothVtxMapToTextureMap 1 { "glueStrengthMap", "glueStrength", "2", "" }) of per-vertex glueStrength values (0, 0.05, ... 0.75).


### 2846_ncn_vtx2tex_strength: PASS

nConstraint > Convert Vertex to Texture Map > Strength (nClothVtxMapToTextureMap 1 { "strengthMap", "strength", "2", "" }) of per-vertex strength values (0, 0.05, ... 0.75).


### 2847_ncn_vtx2tex_weight: PASS

nConstraint > Convert Vertex to Texture Map > Weight (nClothVtxMapToTextureMap 1 { "weightMap", "weight", "2", "" }) of per-vertex weight values (0, 0.05, ... 0.75).


### 2848_ncn_tearable_surface: LIMIT

nConstraint > Tearable Surface (nConstraintTearableSurface) of a selected nCloth plane.

- outputCloth1: same edges, different edge ids (9 of 12 edges)
- outputCloth1 history: Maya polySoftEdge1, polyMergeVert1, time1, polySplitVert1, polyPlane1, ours time1, polyPlane1

- note: known limit: Blender's cloth can't tear: Maya splits every vertex for the tear (polySplitVert before the nCloth, polyMergeVert / polySoftEdge after it, renumbering the output's edges); the kit keeps the mesh whole

### 2849_tx_update_psd_networks: PASS

Texturing > Update PSD Networks (UpdatePSDTextureItem) of a selected psdFileTex on a lambert.


### 2850_hs_update_psd_networks: PASS

Hypershade > Edit > Update PSD Networks (HypershadeUpdatePSDNetworks) of a selected psdFileTex on a lambert.


### 2851_hs_convert_psd_to_file: PASS

Hypershade > Edit > Convert PSD to File Texture (HypershadeConvertPSDToFileTexture) of a selected psdFileTex: a file texture of the Composite layer set in the images rule (Maya writes IFF, the kit PNG: the image name is compared).


### 2852_ref_add_proxy: LIMIT

Reference Editor > Proxy > Add Proxy (proxyAdd <ref node> <file> lo) of a referenced cube: a sphere proxy tagged lo.

- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2853_ref_reload_proxy_as: LIMIT

Reference Editor > Proxy > Reload Proxy as > lo (proxySwitch <proxy ref node>): the sphere proxy loaded instead of the cube.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polySphere1), Maya's is prop:polySphere1

### 2854_ref_remove_proxy: LIMIT

Reference Editor > Proxy > Remove Proxy (proxyRemove <proxy ref node>) of the inactive lo proxy.

- query out_pm: Maya (), ours ('propPM')
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1
- selection: Maya [], ours ['propPM']

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2855_se17_new_group: PASS

Shape Editor > Edit > Group (ShapeEditorNewGroup: blendShapeCreateGroupForSelected) with a blend shape selected.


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

### 2904_ds_offset_keys: PASS

Dope Sheet > Channels > Offset Keys (pythonRunTimeCommandWithArgs animcurve_tools.cmd.offsetcurves 0 "commandMode=animcurve_utilities.eCommandMode.kDopeSheet") of tx keys 5-15 and the ty key at 20.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2905_ge_offset_curves: PASS

Graph Editor > Curves > Offset Curves (pythonRunTimeCommandWithArgs animcurve_tools.cmd.offsetcurves 0 "commandMode=animcurve_utilities.eCommandMode.kGraphEditor") of tx keys 5-15 and the ty key at 20.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2906_ge_clamp_curves: PASS

Graph Editor > Curves > Clamp Curves (pythonRunTimeCommand animcurve_tools.cmd.clampcurves 0) of tx keys 5-20.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2907_ge_buffer_curve_reference: PASS

Graph Editor > Curves > Buffer Curve > Reference (makeReferenceBufferCurve graphEditor1GraphEd) after a Snapshot and a key edit, then Swap Buffer Curve.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2908_trax_split: PASS

Trax Editor > Edit > Split (performSplitClip 0 clipEditorPanel1ClipEditor): clip1 picked, split at the current time 12.


### 2909_trax_merge: PASS

Trax Editor > Edit > Merge (performBakeClip 0 clipEditorPanel1ClipEditor): two instances of clip1 (frames 1 and 30) picked, merged into one clip.


### 2910_trax_trim_before: PASS

Trax Editor > Edit > Trim Before (traxTrim 0 {}): clip1 picked, trimmed at the current time 12.


### 2911_trax_trim_after: PASS

Trax Editor > Edit > Trim After (traxTrim 1 {}): clip1 picked, trimmed at the current time 12.


### 2912_trax_copy_channel_offsets: PASS

Trax Editor > Edit > Copy Channel Offsets (copyClipChannelOffsets): clip1 then clip2 picked.


### 2913_trax_group: PASS

Trax Editor > Edit > Group (createCharacterSummary {}): two clips picked.


### 2914_trax_ungroup: PASS

Trax Editor > Edit > Ungroup (removeFromCharacterSummary {}): two clips grouped (Edit > Group), then Ungroup.


### 2915_trax_set_clip_ghost_root: PASS

Trax Editor > Edit > Set Clip Ghost Root (performSetOffsetObject; performSetHierarchyRoot;): char1 the current character, the box picked.


### 2916_trax_activate_keys: PASS

Trax Editor > Modify > Activate > Deactivate Keys (doActivateClipArgList 1 { "clipEditorPanel1ClipEditor","2"}): clip1 picked: its source clip's keys drive the character.


### 2917_trax_match_clips: PASS

Trax Editor > Modify > Match Clips (performMatchClip 0): the box set as clip ghost root, clip1 and clip2 picked.


### 2918_trax_time_warp: PASS

Trax Editor > Create > Time Warp (performCreateClipTimeWarp 0 clipEditorPanel1ClipEditor): clip1 picked: a clip1_timeWarp curve (identity, ease in / out).


### 2919_trax_cut: PASS

Trax Editor > Edit > Cut (doCutClipArgList 1 { "clipEditorPanel1ClipEditor" }): clip1 of two picked.


### 2920_trax_copy_paste: PASS

Trax Editor > Edit > Paste (performPasteClip 0): Edit > Copy of clip1, then Paste with char1 picked (current time 50).


### 2921_trax_geometry_cache: PASS

Trax Editor > Create > Geometry Cache (geometryCache, default options) of a bent, keyed cube.


- note: ls -sl: Maya ['boxShape'], ours ['box']

### 2922_trax_merge_cache_clips: PASS

Trax Editor > Edit > Merge Cache Clips (performMergeCacheClip 0 clipEditorPanel1ClipEditor) of two geometry caches (Create > Geometry Cache twice) picked.


### 2923_trax_eval_sequence: PASS

Trax clip evaluation: clipA (1-24) then clipB placed at 30 on track 1: relative translate / scale / custom channels continue from clipA's end, rotation is absolute.


### 2924_trax_eval_overlap: PASS

Trax clip evaluation: clipB placed at 10 over clipA: relative channels add clipB's change, absolute rotations add both clips while both play.


### 2925_trax_eval_weights: PASS

Trax clip evaluation: clip weights (clipA 0.5, clipB at 30 0.25) scale each clip's change from its start.


### 2926_trax_eval_hold_cycles: PASS

Trax clip evaluation: clipA held 20 frames, clipB at 30 with 1 pre-cycle and 2 post-cycles, scale 0.5.


### 2927_trax_eval_offsets: PASS

Trax clip evaluation: clipA all absolute, clipB at 10 all relative (scale 3), then a second clipA instance at 60 with default offsets.


### 2928_trax_eval_disabled_blend: PASS

Trax clip evaluation: clipB at 10 blended with clipA (Create Blend), a clipB instance at 50 disabled.


### 2929_me_smooth_proxy_shapes: PASS

Mesh > Smooth Proxy > Subdiv Proxy (SmoothProxy, default options) on a moved 2x2 plane and a rotated three-sided prism: the groups, smooth meshes (Maya's vertex numbering) and history.


- note: ls -sl: Maya ['sheetShape', 'sheet1.f[0:15]'], ours ['sheet', 'sheet1']

### 2930_me_smooth_proxy_follow: PASS

Mesh > Smooth Proxy > Subdiv Proxy on a cube, then a cage vertex moved and the cage scaled: the smooth mesh follows its cage.


- note: ls -sl: Maya ['boxShape', 'box1.f[0:23]'], ours ['box', 'box1']

### 3000_uve_stack_and_orient_shells: PASS

UV Editor > Modify > Stack and Orient Shells (Orient Shells: UVOrientShells, then Stack Shells: texStackShells({})) of a cut plane's two shells, one turned 30 degrees and scaled.


### 3001_uve19_update_psd_networks: PASS

UV Editor > Image > Update PSD Networks (UpdatePSDTextureItem, the Texturing menu's item) of a selected psdFileTex on a lambert.


### 3002_sh19_merge_targets_into_source: PASS

Shape Editor > Shapes > Merge Targets (blendShape -e -mergeSource 0 -mergeSource 1 -mergeTarget 0): targets t0 and t1 merged into t0 (target meshes deleted; t0 at 1, t1 at 0.25).


### 3003_sh19_merge_targets_into_other: PASS

Shape Editor > Shapes > Merge Targets (blendShape -e -mergeSource 0 -mergeSource 2 -mergeTarget 1): targets t0 and t2 merged into t1 (target meshes deleted; t0 at 1, t1 at 0.25).


### 3004_sh19_merge_targets_weighted: PASS

Shape Editor > Shapes > Merge Targets (blendShape -e -mergeSource 1 -mergeSource 2 -mergeTarget 1): targets t1 and t2 merged into t1, t2 at weight 0.75 (target meshes deleted; t0 at 0.5, t1 at 0.25).


### 3005_sh19_add_combination_target: PASS

Shape Editor > Create > Add Combination Target (AddCombinationTarget: performCombinationTargetAdd 0) with targets t0 and t1 picked (bs.t0, bs.t1).


### 3006_sh19_deselect_all: PASS

Shape Editor > Edit > Deselect All (ShapeEditorSelectNone: SelectNone; shapeEditor -e -cs shapePanel1) with the base mesh and the blend shape selected.


### 300_io_cube_transform: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


### 300_io_cube_transform@fbx: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


- note: file interop row: not compared: history, outputs, selection

### 300_io_cube_transform@obj: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 300_io_cube_transform@abc: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


- note: file interop row: not compared: anim, history, outputs, selection

### 300_io_cube_transform@re-fbx: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 300_io_cube_transform@re-obj: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pCubeShape1, ours pCube1Shape

### 300_io_cube_transform@re-abc: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


- note: Maya File > Import of the kit's abc export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, history, outputs, selection

### 301_io_hierarchy: PASS

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.


### 301_io_hierarchy@fbx: PASS

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.


- note: file interop row: not compared: history, outputs, selection

### 301_io_hierarchy@obj: PASS

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.


- note: mesh transforms named differently in ours: pCylinder1, pSphere1 (ours: outerGrppCylinder1innerGrp, pSphere1outerGrp)
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 4 difference(s) also in Maya's own OBJ round trip (format limits, not counted): mesh pCylinderShape1 missing in ours | mesh pSphereShape1 missing in ours | mesh outerGrppCylinder1innerGrpShape only in ours | mesh pSphere1outerGrpShape only in ours

### 301_io_hierarchy@abc: PASS

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.


- note: file interop row: not compared: anim, history, outputs, selection

### 301_io_hierarchy@re-fbx: PASS

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 4 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | pSphere1 shape: Maya 'pSphereShape1', ours 'pSphere1Shape' | Maya names the shape pCylinderShape1, ours pCylinder1Shape | Maya names the shape pSphereShape1, ours pSphere1Shape

### 301_io_hierarchy@re-abc: PASS

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.


- note: Maya File > Import of the kit's abc export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, history, outputs, selection

### 302_io_primitives: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


### 302_io_primitives@fbx: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


- note: file interop row: not compared: history, outputs, selection

### 302_io_primitives@obj: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 302_io_primitives@abc: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


- note: file interop row: not compared: anim, history, outputs, selection

### 302_io_primitives@re-fbx: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 10 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCone1 shape: Maya 'pConeShape1', ours 'pCone1Shape' | pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | pPlane1 shape: Maya 'pPlaneShape1', ours 'pPlane1Shape' | pSphere1 shape: Maya 'pSphereShape1', ours 'pSphere1Shape' | pTorus1 shape: Maya 'pTorusShape1', ours 'pTorus1Shape' | Maya names the shape pConeShape1, ours pCone1Shape | Maya names the shape pCylinderShape1, ours pCylinder1Shape | Maya names the shape pPlaneShape1, ours pPlane1Shape | Maya names the shape pSphereShape1, ours pSphere1Shape | Maya names the shape pTorusShape1, ours pTorus1Shape

### 302_io_primitives@re-obj: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 5 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pConeShape1, ours pCone1Shape | Maya names the shape pCylinderShape1, ours pCylinder1Shape | Maya names the shape pPlaneShape1, ours pPlane1Shape | Maya names the shape pSphereShape1, ours pSphere1Shape | Maya names the shape pTorusShape1, ours pTorus1Shape

### 303_io_bevel_uv: LIMIT

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1 UV count: Maya 132, ours 60
- pCubeShape1: UVs differ on 32 of 38 faces
-   face 0 UVs: Maya ((0.3633, 0.975), (0.3607, 0.9549), (0.3327, 0.7451), (0.3633, 0.775)), ours ((0.3633, 0.975), (0.33, 0.975), (0.33, 0.775), (0.3633, 0.775))
-   face 1 UVs: Maya ((0.3368, 0.002), (0.297, 0.025), (0.033, 0.025), (0.0595, 0.023)), ours ((0.297, 0), (0.297, 0.025), (0.033, 0.025), (0.033, 0))
-   face 2 UVs: Maya ((0.3633, 0.025), (0.3847, -0), (0.6086, -0), (0.63, 0.025)), ours ((0.3633, 0.025), (0.3633, 0), (0.63, 0), (0.63, 0.025))
-   face 3 UVs: Maya ((0.3847, 0.975), (0.3633, 0.975), (0.63, 0.975), (0.6086, 0.975)), ours ((0.3633, 1), (0.3633, 0.975), (0.63, 0.975), (0.63, 1))
-   face 4 UVs: Maya ((0.297, 0.025), (0.3302, 0.0265), (0.3312, 0.2247), (0.297, 0.225)), ours ((0.297, 0.025), (0.33, 0.025), (0.33, 0.225), (0.297, 0.225))
-   face 5 UVs: Maya ((0.3302, 0.0265), (0.3633, 0.025), (0.3633, 0.225), (0.3312, 0.2247)), ours ((0.33, 0.025), (0.3633, 0.025), (0.3633, 0.225), (0.33, 0.225))
-   face 6 UVs: Maya ((0.697, 0.025), (0.657, 0.002), (0.9393, 0.023), (0.9663, 0.025)), ours ((0.697, 0.025), (0.697, 0), (0.9663, 0), (0.9663, 0.025))
-   face 7 UVs: Maya ((0.6327, 0.9549), (0.63, 0.975), (0.63, 0.775), (0.6607, 0.7451)), ours ((0.6633, 0.975), (0.63, 0.975), (0.63, 0.775), (0.6633, 0.775))
-   ... 24 more

- note: known limit: Maya's 2-segment polyBevel3 UVs: it gives almost every bevel face its own UVs (132 UVs for 144 face corners, the kit 60) placed by an interpolation across the old face that shifts the corners off the strip lines (face 0: (0.3607, 0.9549), (0.3327, 0.7451)); the 1-segment strip-end UVs match (round 7), the multi-segment rule is not identified. Points and normals match (the @fbx / @obj / @abc rows pass)

### 303_io_bevel_uv@fbx: PASS

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.


- note: pCubeShape1 UV count: Maya 132 (with UVs no face uses), 66 used by faces like ours
- note: file interop row: not compared: history, outputs, selection

### 303_io_bevel_uv@obj: PASS

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.


- note: pCubeShape1 UV count: Maya 132 (with UVs no face uses), 66 used by faces like ours
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 303_io_bevel_uv@abc: PASS

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.


- note: pCubeShape1 UV count: Maya 132 (with UVs no face uses), 66 used by faces like ours
- note: file interop row: not compared: anim, history, outputs, selection

### 303_io_bevel_uv@re-fbx: LIMIT

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1 UV count: Maya 132, ours 76
- pCubeShape1: UVs differ on 32 of 38 faces
-   face 0 UVs: Maya ((0.3633, 0.975), (0.3607, 0.9549), (0.3327, 0.7451), (0.3633, 0.775)), ours ((0.3633, 0.975), (0.33, 0.975), (0.33, 0.775), (0.3633, 0.775))
-   face 1 UVs: Maya ((0.3368, 0.002), (0.297, 0.025), (0.033, 0.025), (0.0595, 0.023)), ours ((0.297, 0), (0.297, 0.025), (0.033, 0.025), (0.033, 0))
-   face 2 UVs: Maya ((0.3633, 0.025), (0.3847, -0), (0.6086, -0), (0.63, 0.025)), ours ((0.3633, 0.025), (0.3633, 0), (0.63, 0), (0.63, 0.025))
-   face 3 UVs: Maya ((0.3847, 0.975), (0.3633, 0.975), (0.63, 0.975), (0.6086, 0.975)), ours ((0.3633, 1), (0.3633, 0.975), (0.63, 0.975), (0.63, 1))
-   face 4 UVs: Maya ((0.297, 0.025), (0.3302, 0.0265), (0.3312, 0.2247), (0.297, 0.225)), ours ((0.297, 0.025), (0.33, 0.025), (0.33, 0.225), (0.297, 0.225))
-   face 5 UVs: Maya ((0.3302, 0.0265), (0.3633, 0.025), (0.3633, 0.225), (0.3312, 0.2247)), ours ((0.33, 0.025), (0.3633, 0.025), (0.3633, 0.225), (0.33, 0.225))
-   face 6 UVs: Maya ((0.697, 0.025), (0.657, 0.002), (0.9393, 0.023), (0.9663, 0.025)), ours ((0.697, 0.025), (0.697, 0), (0.9663, 0), (0.9663, 0.025))
-   face 7 UVs: Maya ((0.6327, 0.9549), (0.63, 0.975), (0.63, 0.775), (0.6607, 0.7451)), ours ((0.6633, 0.975), (0.63, 0.975), (0.63, 0.775), (0.6633, 0.775))
-   ... 24 more

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape
- note: known limit: Maya's 2-segment polyBevel3 UVs: it gives almost every bevel face its own UVs (132 UVs for 144 face corners, the kit 60) placed by an interpolation across the old face that shifts the corners off the strip lines (face 0: (0.3607, 0.9549), (0.3327, 0.7451)); the 1-segment strip-end UVs match (round 7), the multi-segment rule is not identified. Points and normals match (the @fbx / @obj / @abc rows pass)

### 303_io_bevel_uv@re-obj: LIMIT

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1 UV count: Maya 132, ours 76
- pCubeShape1: UVs differ on 32 of 38 faces
-   face 0 UVs: Maya ((0.3633, 0.975), (0.3607, 0.9549), (0.3327, 0.7451), (0.3633, 0.775)), ours ((0.3633, 0.975), (0.33, 0.975), (0.33, 0.775), (0.3633, 0.775))
-   face 1 UVs: Maya ((0.3368, 0.002), (0.297, 0.025), (0.033, 0.025), (0.0595, 0.023)), ours ((0.297, 0), (0.297, 0.025), (0.033, 0.025), (0.033, 0))
-   face 2 UVs: Maya ((0.3633, 0.025), (0.3847, -0), (0.6086, -0), (0.63, 0.025)), ours ((0.3633, 0.025), (0.3633, 0), (0.63, 0), (0.63, 0.025))
-   face 3 UVs: Maya ((0.3847, 0.975), (0.3633, 0.975), (0.63, 0.975), (0.6086, 0.975)), ours ((0.3633, 1), (0.3633, 0.975), (0.63, 0.975), (0.63, 1))
-   face 4 UVs: Maya ((0.297, 0.025), (0.3302, 0.0265), (0.3312, 0.2247), (0.297, 0.225)), ours ((0.297, 0.025), (0.33, 0.025), (0.33, 0.225), (0.297, 0.225))
-   face 5 UVs: Maya ((0.3302, 0.0265), (0.3633, 0.025), (0.3633, 0.225), (0.3312, 0.2247)), ours ((0.33, 0.025), (0.3633, 0.025), (0.3633, 0.225), (0.33, 0.225))
-   face 6 UVs: Maya ((0.697, 0.025), (0.657, 0.002), (0.9393, 0.023), (0.9663, 0.025)), ours ((0.697, 0.025), (0.697, 0), (0.9663, 0), (0.9663, 0.025))
-   face 7 UVs: Maya ((0.6327, 0.9549), (0.63, 0.975), (0.63, 0.775), (0.6607, 0.7451)), ours ((0.6633, 0.975), (0.63, 0.975), (0.63, 0.775), (0.6633, 0.775))
-   ... 24 more

- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pCubeShape1, ours pCube1Shape
- note: known limit: Maya's 2-segment polyBevel3 UVs: it gives almost every bevel face its own UVs (132 UVs for 144 face corners, the kit 60) placed by an interpolation across the old face that shifts the corners off the strip lines (face 0: (0.3607, 0.9549), (0.3327, 0.7451)); the 1-segment strip-end UVs match (round 7), the multi-segment rule is not identified. Points and normals match (the @fbx / @obj / @abc rows pass)

### 304_io_hard_soft_normals: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


### 304_io_hard_soft_normals@fbx: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


- note: file interop row: not compared: history, outputs, selection

### 304_io_hard_soft_normals@obj: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 304_io_hard_soft_normals@abc: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


- note: file interop row: not compared: anim, history, outputs, selection

### 304_io_hard_soft_normals@re-fbx: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | Maya names the shape pCylinderShape1, ours pCylinder1Shape

### 304_io_hard_soft_normals@re-obj: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pCylinderShape1, ours pCylinder1Shape

### 305_io_extrude_uvs: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


### 305_io_extrude_uvs@fbx: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: file interop row: not compared: history, outputs, selection

### 305_io_extrude_uvs@obj: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 305_io_extrude_uvs@abc: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: file interop row: not compared: anim, history, outputs, selection

### 305_io_extrude_uvs@re-fbx: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pPlane1 shape: Maya 'pPlaneShape1', ours 'pPlane1Shape' | Maya names the shape pPlaneShape1, ours pPlane1Shape

### 305_io_extrude_uvs@re-obj: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pPlaneShape1, ours pPlane1Shape

### 306_io_rotate_orders: PASS

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).


### 306_io_rotate_orders@fbx: PASS

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).


- note: file interop row: not compared: history, outputs, selection

### 306_io_rotate_orders@abc: PASS

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).


- note: file interop row: not compared: anim, history, outputs, selection

### 306_io_rotate_orders@re-fbx: PASS

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 306_io_rotate_orders@re-abc: PASS

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).


- note: Maya File > Import of the kit's abc export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, history, outputs, selection

### 307_io_pivots: PASS

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.


### 307_io_pivots@fbx: PASS

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.


- note: file interop row: not compared: history, outputs, selection

### 307_io_pivots@abc: PASS

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.


- note: file interop row: not compared: anim, history, outputs, selection

### 307_io_pivots@re-fbx: PASS

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 308_io_anim_linear: PASS

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).


- note: pCube1.translateX tangents: Maya linear/linear, ours vector/vector
- note: pCube1.rotateY tangents: Maya linear/linear, ours vector/vector

### 308_io_anim_linear@fbx: PASS

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).


- note: pCube1.translateX tangents: Maya linear/linear, ours auto_clamped/free
- note: pCube1.rotateY tangents: Maya linear/linear, ours auto_clamped/free
- note: file interop row: not compared: history, outputs, selection

### 308_io_anim_linear@abc: PASS

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).


- note: file interop row: not compared: anim, history, outputs, selection

### 308_io_anim_linear@re-fbx: PASS

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: pCube1.translateX tangents: Maya linear/linear, ours fixed/fixed
- note: pCube1.rotateY tangents: Maya linear/linear, ours fixed/fixed
- note: animation only in ours (file keys every channel): pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 309_io_anim_tangents: PASS

File interop: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30).


- note: pCube1.translateY tangents: Maya spline/spline, ours auto/auto

### 309_io_anim_tangents@fbx: PASS

File interop: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30).


- note: pCube1.translateY tangents: Maya spline/spline, ours auto_clamped/free
- note: file interop row: not compared: history, outputs, selection

### 309_io_anim_tangents@re-fbx: PASS

File interop: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: pCube1.translateY tangents: Maya spline/spline, ours fixed/fixed
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 30_extrude_edge: PASS

Edit Mesh > Extrude on one border edge of a 1x1 plane (polyExtrudeEdge, translateY 1).

Issues: #321


- note: ls -sl: Maya ['pPlane1', 'pPlane1.e[6]'], ours ['pPlane1']

### 3100_mo_publish_node: PASS

Modify > Asset > Publish Node (PublishNode) of the selected box in an asset: the name prompt answered with its default.


### 310_io_anim_tangent_angles: PASS

File interop: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve).


- note: pCube1.translateZ tangents: Maya fixed/fixed, ours free/free

### 310_io_anim_tangent_angles@fbx: PASS

File interop: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve).


- note: pCube1.translateZ tangents: Maya fixed/fixed, ours auto_clamped/free
- note: file interop row: not compared: history, outputs, selection

### 310_io_anim_tangent_angles@re-fbx: PASS

File interop: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: pCube1.translateZ tangents: Maya fixed/fixed, ours fixed/fixed
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 311_io_skin_chain: PASS

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.


### 311_io_skin_chain@fbx: PASS

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.


- note: file interop row: not compared: history, outputs, selection

### 311_io_skin_chain@re-fbx: PASS

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: joint2.rotateZ tangents: Maya auto/auto, ours auto/auto
- note: animation only in ours (file keys every channel): joint1.scaleX, joint1.scaleY, joint1.scaleZ, joint1.translateX, joint1.translateY, joint1.translateZ, joint1.rotateX, joint1.rotateY, joint1.rotateZ, joint2.scaleX, joint2.scaleY, joint2.scaleZ, joint2.translateX, joint2.translateY, joint2.translateZ, joint2.rotateX, joint2.rotateY, joint3.translateX, joint3.translateY, joint3.translateZ, joint3.scaleX, joint3.scaleY, joint3.scaleZ, joint3.rotateX, joint3.rotateY, joint3.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | Maya names the shape pCylinderShape1, ours pCylinder1Shape

### 312_io_joint_orient: PASS

File interop: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient.


### 312_io_joint_orient@fbx: PASS

File interop: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient.


- note: file interop row: not compared: history, outputs, selection

### 312_io_joint_orient@re-fbx: PASS

File interop: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): joint1.scaleX, joint1.scaleY, joint1.scaleZ, joint1.translateX, joint1.translateY, joint1.translateZ, joint1.rotateX, joint1.rotateY, joint1.rotateZ, joint2.scaleX, joint2.scaleY, joint2.scaleZ, joint2.translateX, joint2.translateY, joint2.translateZ, joint2.rotateX, joint2.rotateY, joint2.rotateZ, joint3.scaleX, joint3.scaleY, joint3.scaleZ, joint3.translateX, joint3.translateY, joint3.translateZ, joint3.rotateX, joint3.rotateY, joint3.rotateZ, joint4.translateX, joint4.translateY, joint4.translateZ, joint4.scaleX, joint4.scaleY, joint4.scaleZ, joint4.rotateX, joint4.rotateY, joint4.rotateZ
- note: file interop row: not compared: history, outputs, selection

### 313_io_camera: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


### 313_io_camera@fbx: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


- note: file interop row: not compared: history, outputs, selection

### 313_io_camera@abc: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


- note: file interop row: not compared: anim, history, outputs, selection

### 313_io_camera@re-fbx: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own FBX round trip (format limits, not counted): cameraShape1.orthographicWidth: Maya 10, ours 30

### 314_io_lights: PASS

File interop: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated.


### 314_io_lights@fbx: PASS

File interop: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated.


- note: file interop row: not compared: history, outputs, selection

### 314_io_lights@re-fbx: PASS

File interop: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 3 difference(s) also in Maya's own FBX round trip (format limits, not counted): directionalLight1 shape: Maya 'directionalLightShape1', ours 'directionalLight1Shape' | pointLight1 shape: Maya 'pointLightShape1', ours 'pointLight1Shape' | spotLight1 shape: Maya 'spotLightShape1', ours 'spotLight1Shape'

### 315_io_materials: PASS

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.


### 315_io_materials@fbx: PASS

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.


- note: file interop row: not compared: history, outputs, selection

### 315_io_materials@obj: PASS

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 315_io_materials@re-fbx: PASS

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 3 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape | materials of pCubeShape1: Maya ['blueMat', 'redMat'], ours not dumped

### 315_io_materials@re-obj: PASS

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.


- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 2 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pCubeShape1, ours pCube1Shape | materials of pCubeShape1: Maya ['blueMat', 'redMat'], ours not dumped

### 316_io_negative_scale: PASS

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).


### 316_io_negative_scale@fbx: PASS

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).


- note: file interop row: not compared: history, outputs, selection

### 316_io_negative_scale@obj: PASS

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).


- note: mesh transforms named differently in ours: pCube2 (ours: pCube1, pCube2flipGrp)
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya's mesh pCubeShape2 (pCube2) is pCube2flipGrpShape (pCube2flipGrp) in ours

### 316_io_negative_scale@abc: PASS

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).


- note: file interop row: not compared: anim, history, outputs, selection

### 316_io_negative_scale@re-fbx: PASS

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 4 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | pCube2 shape: Maya 'pCubeShape2', ours 'pCube2Shape' | Maya names the shape pCubeShape1, ours pCube1Shape | Maya names the shape pCubeShape2, ours pCube2Shape

### 317_io_uv_sets: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


### 317_io_uv_sets@fbx: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


- note: file interop row: not compared: history, outputs, selection

### 317_io_uv_sets@obj: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): pCubeShape1 UV sets: Maya ['map1', 'lightmap'], ours ['map1']

### 317_io_uv_sets@re-fbx: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 318_io_blendshape: PASS

File interop: a plane with a blend shape target (middle vertices raised), weight 0.5.


### 318_io_blendshape@fbx: PASS

File interop: a plane with a blend shape target (middle vertices raised), weight 0.5.


- note: file interop row: not compared: history, outputs, selection

### 318_io_blendshape@re-fbx: PASS

File interop: a plane with a blend shape target (middle vertices raised), weight 0.5.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): transforms only in ours: raised | mesh raisedShape only in ours

### 319_io_locator_group: PASS

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.


### 319_io_locator_group@fbx: PASS

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.


- note: file interop row: not compared: history, outputs, selection

### 319_io_locator_group@abc: PASS

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.


- note: file interop row: not compared: anim, history, outputs, selection

### 319_io_locator_group@re-fbx: PASS

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 3 difference(s) also in Maya's own FBX round trip (format limits, not counted): locator1 shape: Maya 'locatorShape1', ours 'locator1Shape' | pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 31_extrude_edge_local: PASS

polyExtrudeEdge on two border edges of a plane, localTranslateZ 1 (along the face normal side), 2 divisions.

Issues: #321


- note: ls -sl: Maya ['pPlane1', 'pPlane1.e[12]', 'pPlane1.e[16]'], ours ['pPlane1']

### 320_io_animated_camera: PASS

File interop: a camera keyed along X with its focal length keyed 35 -> 85.


- note: camera1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 320_io_animated_camera@fbx: PASS

File interop: a camera keyed along X with its focal length keyed 35 -> 85.


- note: camera1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: file interop row: not compared: history, outputs, selection

### 320_io_animated_camera@abc: PASS

File interop: a camera keyed along X with its focal length keyed 35 -> 85.


- note: file interop row: not compared: anim, history, outputs, selection

### 320_io_animated_camera@re-fbx: PASS

File interop: a camera keyed along X with its focal length keyed 35 -> 85.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: camera1.translateX tangents: Maya auto/auto, ours auto/auto
- note: animation only in ours (file keys every channel): camera1.translateY, camera1.translateZ, camera1.scaleX, camera1.scaleY, camera1.scaleZ, camera1.rotateX, camera1.rotateY, camera1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own FBX round trip (format limits, not counted): cameraShape1.orthographicWidth: Maya 10, ours 30

### 32_extrude_face_options: PASS

polyExtrudeFacet on two cube faces with keepFacesTogether off, offset 0.1, localTranslateZ 0.5.

Issues: #378, #418


### 3300_piv_ws_scaled_rotate: PASS

Separate pivots: xform -ws -piv on a rotated, non-uniformly scaled cube (rotate and scale pivots part), then rotate.


### 3301_piv_ra_shear_freeze: PASS

Separate pivots: rotateAxis and shear (xform -ra -sh), pivots moved, a child under it, then Freeze Transformations.


### 3302_piv_scale_p_partial_freeze: PASS

Separate pivots: scale -p and rotate -p on a cube (pivot translates), Freeze Transformations of rotate only, then Reset.


### 3303_piv_keyed_rotate_pivot: PASS

Separate pivots: keyed rotatePivot and scalePivot with a keyed rotate (pivot animation), sampled at frame 6.


- note: box.rotatePivotX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scalePivotX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3304_piv_locator_local_position: PASS

Separate pivots: spaceLocator -p (shape localPosition), then the locator rotated and its pivot moved in world space.


### 330_uv_edit_move_shell: PASS

UV Toolkit move: polyEditUV -u 0.1 -v 0.2 (relative) on the UVs of one face shell (cube top face).


### 331_uv_edit_rotate_shell: PASS

UV Toolkit rotate: polyEditUV -pu 0.5 -pv 0.5 -a 30 on the UVs of the cube's front face.


### 332_uv_edit_scale_shell: PASS

UV Toolkit scale: polyEditUV -pu 0.5 -pv 0.375 -su 0.5 -sv 2 on every UV of a cube.


### 333_uv_edit_absolute: PASS

polyEditUV -r 0 -u 0.9 -v 0.1 (absolute) on one UV of a plane; query its value back.


### 334_uv_flip_u_local: PASS

UV Toolkit Flip U: polyFlipUV -ft 0 -local on the cube's top face shell.


- note: ls -sl: Maya ['pCube1', 'pCube1.f[1]'], ours ['pCube1']

### 335_uv_flip_v_global: PASS

Flip V about the 0.5 line: polyFlipUV -ft 1 -local 0 on every face of a cube.


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 336_uv_rotate_shell_center: PASS

UV Toolkit Rotate -90 about the shell centre: polyEvaluate -bc2 of the top face's UVs, then polyEditUV -a -90.


### 337_uv_layout_spacing: PASS

UV Layout: polyLayoutUV -l 2 -sc 1 -rbf 0 -ps 5 (into square, uniform scale, 5% spacing) on a cube.


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 338_uv_layout_stretch: PASS

UV Layout: polyLayoutUV -l 1 -sc 2 -se 2 (along U, stretch to square, separate all) on a cylinder.


- note: ls -sl: Maya ['pCylinder1', 'pCylinder1.f[0:7]'], ours ['pCylinder1']

### 339_uv_texel_density_get: PASS

Texel density: texGetTexelDensity 1024 (MEL) on a 2x1x1 cube, then texSetTexelDensity 256 1024.


- note: mel:texGetTexelDensity is not in the kit's cmds shim: run through the harness stand-in allset.uv_texel_get (UV Toolkit > Texel Density > Get)
- note: mel:texSetTexelDensity is not in the kit's cmds shim: run through the harness stand-in allset.uv_texel_set (UV Toolkit > Texel Density > Set)

### 33_extrude_vertex: PASS

Edit Mesh > Extrude on one cube vertex (polyExtrudeVertex, length 1, width 0.5).


- note: ls -sl: Maya ['pCube1', 'pCube1.vtx[3]', 'pCube1.vtx[8:10]'], ours ['pCube1']

### 3400_mel_language_values: PASS

MEL: values, conversions and operators (float printing, int division, string +, vectors, matrices, compound assignment) as one string array


### 3401_mel_primitives_flags: PASS

MEL: polyCube / polySphere / polyCylinder / polyPlane / polyTorus with flags, then move / rotate / scale in command syntax


### 3402_mel_loop_grid: PASS

MEL: nested for loops build a named 3 x 4 grid of cubes, every other one taller


### 3403_mel_proc_ring_group: PASS

MEL: a global proc places N spheres on a circle (sin / cos / deg_to_rad) and groups them; the proc's string[] return


### 3404_mel_string_rename: PASS

MEL: rename with tokenize / substitute / substring / toupper over ls -type transform


### 3405_mel_attrs_connect: PASS

MEL: addAttr (double / long / bool / enum / string), setAttr with -type, connectAttr between transforms, getAttr results


### 3406_mel_keyframes: PASS

MEL: setKeyframe -t -v -at in a loop, keyframe -q -tc / -vc, currentTime


- note: bouncer.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: bouncer.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: bouncer.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3407_mel_hierarchy: PASS

MEL: group / parent / duplicate -rr / listRelatives -c / xform -q -ws -t


### 3408_mel_select_ls: PASS

MEL: select -r / -add / -tgl / -d, ls -sl, ls -type mesh, select -all


### 3409_mel_extrude_bevel: FAIL

MEL: polyExtrudeFacet -ltz on a face list, polyBevel3 -f -sg -oaf on edges, polyEvaluate -v -f

- chamferShape: same edges, different edge ids (6 of 24 edges)

### 340_uv_straighten_border: PASS

UV Straighten Border: polyStraightenUVBorder -c 0 -pl 1 -bo 0 on a jittered plane's UV border.


- note: ls -sl: Maya ['pPlane1', 'pPlane1.map[0:24]'], ours ['pPlane1']

### 3410_mel_switch_while: PASS

MEL: switch / case with fall-through and default, while and do-while loops pick which primitive each step makes


### 3411_mel_catch_eval: PASS

MEL: catch / catchQuiet return values, eval of built command strings, nested backquotes


### 3412_mel_joints_chain: PASS

MEL: joint -p chain from a float array, joint -e -oj xyz -sao yup -ch, joint -q -p


### 3413_mel_camera_lights: PASS

MEL: camera -fl / -ncp, pointLight -i, spotLight -ca -i, directionalLight, setAttr on the shapes


### 3414_mel_materials: PASS

MEL: shadingNode -asShader, sets -renderable -noSurfaceShader -empty, connectAttr outColor, sets -e -forceElement on objects and a face range


### 3415_mel_layers_sets: PASS

MEL: createDisplayLayer -name -nr, setAttr layer .visibility / .displayType, sets -n with members, sets -add


### 3416_mel_vectors_locators: PASS

MEL: vector math (unit, cross, mag, scalar *) places locators; xform -t -ro


### 3417_mel_xform_freeze: PASS

MEL: xform -ws -t / -ro / -piv / -cp, makeIdentity -apply true -t 1 -r 1 -s 1


### 3418_mel_arrays_procs: PASS

MEL: arrays passed to procs by reference, string[] returns, sort / stringArrayRemoveDuplicates / stringArrayRemove / appendStringArray / clear


### 3419_mel_curves: PASS

MEL: curve -d 3 -p ... (multi-use flag), curve -d 1 -p, circle -nr -r -s


### 341_uv_unfold3d_pinned: LIMIT

UV Unfold with pins: polyPinUV on two corner UVs of a planar-mapped bent plane, then u3dUnfold.

- pPlaneShape1: UVs differ on 16 of 16 faces
-   face 0 UVs: Maya ((0, 0), (0.2534, 3.407e-15), (0.2568, 0.2211), (0.0274, 0.2211)), ours ((0, 0), (0.2498, -0.0003079), (0.2497, 0.2492), (0.0002007, 0.2492))
-   face 1 UVs: Maya ((0.2534, 3.407e-15), (0.5, 0), (0.4871, 0.2211), (0.2568, 0.2211)), ours ((0.2498, -0.0003079), (0.5, 0), (0.4992, 0.2496), (0.2497, 0.2492))
-   face 2 UVs: Maya ((0.5, 0), (0.7126, -8.2e-15), (0.7092, 0.2211), (0.4871, 0.2211)), ours ((0.5, 0), (0.7501, 0.0011), (0.7485, 0.2507), (0.4992, 0.2496))
-   face 3 UVs: Maya ((0.7126, -8.2e-15), (0.932, -1.608e-14), (0.9303, 0.2211), (0.7092, 0.2211)), ours ((0.7501, 0.0011), (0.9997, 0.0029), (0.9979, 0.2521), (0.7485, 0.2507))
-   face 4 UVs: Maya ((0.0274, 0.2211), (0.2568, 0.2211), (0.26, 0.5665), (0.0373, 0.5665)), ours ((0.0002007, 0.2492), (0.2497, 0.2492), (0.249, 0.6389), (-0.0003928, 0.6384))
-   face 5 UVs: Maya ((0.2568, 0.2211), (0.4871, 0.2211), (0.4836, 0.5665), (0.26, 0.5665)), ours ((0.2497, 0.2492), (0.4992, 0.2496), (0.4982, 0.6397), (0.249, 0.6389))
-   face 6 UVs: Maya ((0.4871, 0.2211), (0.7092, 0.2211), (0.706, 0.5665), (0.4836, 0.5665)), ours ((0.4992, 0.2496), (0.7485, 0.2507), (0.7474, 0.6405), (0.4982, 0.6397))
-   face 7 UVs: Maya ((0.7092, 0.2211), (0.9303, 0.2211), (0.9274, 0.5665), (0.706, 0.5665)), ours ((0.7485, 0.2507), (0.9979, 0.2521), (0.9967, 0.641), (0.7474, 0.6405))
-   ... 8 more

- note: known limit: Maya Unfold3D algorithm

### 3420_mel_constraints: PASS

MEL: parentConstraint -mo, pointConstraint -w, orientConstraint driving cubes


### 3421_mel_duplicate_offsets: PASS

MEL: duplicate in a loop with -n, move -r offsets, setAttr scale from the index


### 3422_mel_query_results: PASS

MEL: query flags and return types (getAttr compound, xform -q -m, nodeType, objectType, polyEvaluate, objExists, attributeQuery -ex)


### 3423_mel_for_in_selection: PASS

MEL: for-in over ls -sl changes every selected object (string concatenation to plugs, setAttr, getAttr arithmetic)


### 3424_mel_smooth_delete_history: PASS

MEL: polySmooth -dv 1, delete -ch, polyTriangulate on another


### 3425_mel_global_vars: PASS

MEL: global variables seen by procs after `global` declarations, persisting between two mel.eval calls


### 3426_mel_source_file: PASS

MEL: source a .mel file (files/mel/lucy_ring.mel) and call its global proc


### 3427_mel_python_command: PASS

MEL: the python command returns Python values to MEL (int, string list)


### 3428_mel_string_builtins: PASS

MEL: string built-ins (match / gmatch / substitute / substituteAllString / strip / startsWith / endsWith / capitalizeString / stringToStringArray / stringArrayToString / plugAttr / basename)


### 3429_mel_function_syntax_cmds: PASS

MEL: commands in function syntax (getAttr("..."), setAttr, xform(...)) and flags given as variables


### 342_uv_unfold_legacy_pinned: PASS

Legacy Unfold: unfold -ps 1 (pin selected) with the plane's border UVs pinned.


- note: ls -sl: Maya ['pPlane1', 'pPlane1.f[0:15]'], ours ['pPlane1']

### 343_uv_move_uv_node: PASS

polyMoveUV -tu 0.25 -tv -0.1 -rx 0 -ra 15 -pvu 0.5 -pvv 0.5 on a cube's side faces.


- note: ls -sl: Maya ['pCube1', 'pCube1.map[4:9]'], ours ['pCube1']

### 34_bridge_edge: PASS

Two 1x1 planes combined, Edit Mesh > Bridge between facing border edges (default options: 0 divisions).

Issues: #337


- note: ls -sl: Maya ['polySurface1', 'polySurface1.e[3:4]'], ours ['polySurface1']

### 3500_ma_io_cube_transform: PASS

Maya ASCII: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya (scene of 300_io_cube_transform)


### 3500_ma_io_cube_transform@ma: PASS

Maya ASCII: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya (scene of 300_io_cube_transform)


- note: file interop row: not compared: outputs, selection

### 3500_ma_io_cube_transform@re-ma: PASS

Maya ASCII: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya (scene of 300_io_cube_transform)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3501_ma_io_hierarchy: PASS

Maya ASCII: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated (scene of 301_io_hierarchy)


### 3501_ma_io_hierarchy@ma: PASS

Maya ASCII: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated (scene of 301_io_hierarchy)


- note: file interop row: not compared: outputs, selection

### 3501_ma_io_hierarchy@re-ma: PASS

Maya ASCII: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated (scene of 301_io_hierarchy)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3502_ma_io_primitives: PASS

Maya ASCII: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs) (scene of 302_io_primitives)


### 3502_ma_io_primitives@ma: PASS

Maya ASCII: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs) (scene of 302_io_primitives)


- note: file interop row: not compared: outputs, selection

### 3502_ma_io_primitives@re-ma: PASS

Maya ASCII: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs) (scene of 302_io_primitives)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3503_ma_io_bevel_uv: LIMIT

Maya ASCII: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals (scene of 303_io_bevel_uv)

- pCubeShape1 UV count: Maya 132, ours 60
- pCubeShape1: UVs differ on 32 of 38 faces
-   face 0 UVs: Maya ((0.3633, 0.975), (0.3607, 0.9549), (0.3327, 0.7451), (0.3633, 0.775)), ours ((0.3633, 0.975), (0.33, 0.975), (0.33, 0.775), (0.3633, 0.775))
-   face 1 UVs: Maya ((0.3368, 0.002), (0.297, 0.025), (0.033, 0.025), (0.0595, 0.023)), ours ((0.297, 0), (0.297, 0.025), (0.033, 0.025), (0.033, 0))
-   face 2 UVs: Maya ((0.3633, 0.025), (0.3847, -0), (0.6086, -0), (0.63, 0.025)), ours ((0.3633, 0.025), (0.3633, 0), (0.63, 0), (0.63, 0.025))
-   face 3 UVs: Maya ((0.3847, 0.975), (0.3633, 0.975), (0.63, 0.975), (0.6086, 0.975)), ours ((0.3633, 1), (0.3633, 0.975), (0.63, 0.975), (0.63, 1))
-   face 4 UVs: Maya ((0.297, 0.025), (0.3302, 0.0265), (0.3312, 0.2247), (0.297, 0.225)), ours ((0.297, 0.025), (0.33, 0.025), (0.33, 0.225), (0.297, 0.225))
-   face 5 UVs: Maya ((0.3302, 0.0265), (0.3633, 0.025), (0.3633, 0.225), (0.3312, 0.2247)), ours ((0.33, 0.025), (0.3633, 0.025), (0.3633, 0.225), (0.33, 0.225))
-   face 6 UVs: Maya ((0.697, 0.025), (0.657, 0.002), (0.9393, 0.023), (0.9663, 0.025)), ours ((0.697, 0.025), (0.697, 0), (0.9663, 0), (0.9663, 0.025))
-   face 7 UVs: Maya ((0.6327, 0.9549), (0.63, 0.975), (0.63, 0.775), (0.6607, 0.7451)), ours ((0.6633, 0.975), (0.63, 0.975), (0.63, 0.775), (0.6633, 0.775))
-   ... 24 more

- note: known limit: Maya's 2-segment polyBevel3 UVs: it gives almost every bevel face its own UVs (132 UVs for 144 face corners, the kit 60) placed by an interpolation across the old face that shifts the corners off the strip lines (face 0: (0.3607, 0.9549), (0.3327, 0.7451)); the 1-segment strip-end UVs match (round 7), the multi-segment rule is not identified. Points and normals match (the @fbx / @obj / @abc rows pass)

### 3503_ma_io_bevel_uv@ma: LIMIT

Maya ASCII: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals (scene of 303_io_bevel_uv)

- pCubeShape1 UV count: Maya 132, ours 60
- pCubeShape1: UVs differ on 32 of 38 faces
-   face 0 UVs: Maya ((0.3633, 0.975), (0.3607, 0.9549), (0.3327, 0.7451), (0.3633, 0.775)), ours ((0.3633, 0.975), (0.33, 0.975), (0.33, 0.775), (0.3633, 0.775))
-   face 1 UVs: Maya ((0.3368, 0.002), (0.297, 0.025), (0.033, 0.025), (0.0595, 0.023)), ours ((0.297, 0), (0.297, 0.025), (0.033, 0.025), (0.033, 0))
-   face 2 UVs: Maya ((0.3633, 0.025), (0.3847, -0), (0.6086, -0), (0.63, 0.025)), ours ((0.3633, 0.025), (0.3633, 0), (0.63, 0), (0.63, 0.025))
-   face 3 UVs: Maya ((0.3847, 0.975), (0.3633, 0.975), (0.63, 0.975), (0.6086, 0.975)), ours ((0.3633, 1), (0.3633, 0.975), (0.63, 0.975), (0.63, 1))
-   face 4 UVs: Maya ((0.297, 0.025), (0.3302, 0.0265), (0.3312, 0.2247), (0.297, 0.225)), ours ((0.297, 0.025), (0.33, 0.025), (0.33, 0.225), (0.297, 0.225))
-   face 5 UVs: Maya ((0.3302, 0.0265), (0.3633, 0.025), (0.3633, 0.225), (0.3312, 0.2247)), ours ((0.33, 0.025), (0.3633, 0.025), (0.3633, 0.225), (0.33, 0.225))
-   face 6 UVs: Maya ((0.697, 0.025), (0.657, 0.002), (0.9393, 0.023), (0.9663, 0.025)), ours ((0.697, 0.025), (0.697, 0), (0.9663, 0), (0.9663, 0.025))
-   face 7 UVs: Maya ((0.6327, 0.9549), (0.63, 0.975), (0.63, 0.775), (0.6607, 0.7451)), ours ((0.6633, 0.975), (0.63, 0.975), (0.63, 0.775), (0.6633, 0.775))
-   ... 24 more

- note: file interop row: not compared: outputs, selection
- note: known limit: Maya's 2-segment polyBevel3 UVs: it gives almost every bevel face its own UVs (132 UVs for 144 face corners, the kit 60) placed by an interpolation across the old face that shifts the corners off the strip lines (face 0: (0.3607, 0.9549), (0.3327, 0.7451)); the 1-segment strip-end UVs match (round 7), the multi-segment rule is not identified. Points and normals match (the @fbx / @obj / @abc rows pass)

### 3503_ma_io_bevel_uv@re-ma: LIMIT

Maya ASCII: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals (scene of 303_io_bevel_uv)

- pCubeShape1: UVs differ on 32 of 38 faces
-   face 0 UVs: Maya ((0.3633, 0.975), (0.3607, 0.9549), (0.3327, 0.7451), (0.3633, 0.775)), ours ((0.3633, 0.975), (0.33, 0.975), (0.33, 0.775), (0.3633, 0.775))
-   face 1 UVs: Maya ((0.3368, 0.002), (0.297, 0.025), (0.033, 0.025), (0.0595, 0.023)), ours ((0.297, 0), (0.297, 0.025), (0.033, 0.025), (0.033, 0))
-   face 2 UVs: Maya ((0.3633, 0.025), (0.3847, -0), (0.6086, -0), (0.63, 0.025)), ours ((0.3633, 0.025), (0.3633, 0), (0.63, 0), (0.63, 0.025))
-   face 3 UVs: Maya ((0.3847, 0.975), (0.3633, 0.975), (0.63, 0.975), (0.6086, 0.975)), ours ((0.3633, 1), (0.3633, 0.975), (0.63, 0.975), (0.63, 1))
-   face 4 UVs: Maya ((0.297, 0.025), (0.3302, 0.0265), (0.3312, 0.2247), (0.297, 0.225)), ours ((0.297, 0.025), (0.33, 0.025), (0.33, 0.225), (0.297, 0.225))
-   face 5 UVs: Maya ((0.3302, 0.0265), (0.3633, 0.025), (0.3633, 0.225), (0.3312, 0.2247)), ours ((0.33, 0.025), (0.3633, 0.025), (0.3633, 0.225), (0.33, 0.225))
-   face 6 UVs: Maya ((0.697, 0.025), (0.657, 0.002), (0.9393, 0.023), (0.9663, 0.025)), ours ((0.697, 0.025), (0.697, 0), (0.9663, 0), (0.9663, 0.025))
-   face 7 UVs: Maya ((0.6327, 0.9549), (0.63, 0.975), (0.63, 0.775), (0.6607, 0.7451)), ours ((0.6633, 0.975), (0.63, 0.975), (0.63, 0.775), (0.6633, 0.775))
-   ... 24 more

- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: pCubeShape1 UV count: Maya 132 (with UVs no face uses), 66 used by faces like ours
- note: file interop row: not compared: history, outputs, selection
- note: known limit: Maya's 2-segment polyBevel3 UVs: it gives almost every bevel face its own UVs (132 UVs for 144 face corners, the kit 60) placed by an interpolation across the old face that shifts the corners off the strip lines (face 0: (0.3607, 0.9549), (0.3327, 0.7451)); the 1-segment strip-end UVs match (round 7), the multi-segment rule is not identified. Points and normals match (the @fbx / @obj / @abc rows pass)

### 3504_ma_io_hard_soft_normals: PASS

Maya ASCII: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals (scene of 304_io_hard_soft_normals)


### 3504_ma_io_hard_soft_normals@ma: PASS

Maya ASCII: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals (scene of 304_io_hard_soft_normals)


- note: file interop row: not compared: outputs, selection

### 3504_ma_io_hard_soft_normals@re-ma: PASS

Maya ASCII: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals (scene of 304_io_hard_soft_normals)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3505_ma_io_extrude_uvs: PASS

Maya ASCII: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection (scene of 305_io_extrude_uvs)


### 3505_ma_io_extrude_uvs@ma: PASS

Maya ASCII: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection (scene of 305_io_extrude_uvs)


- note: file interop row: not compared: outputs, selection

### 3505_ma_io_extrude_uvs@re-ma: PASS

Maya ASCII: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection (scene of 305_io_extrude_uvs)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3506_ma_io_rotate_orders: PASS

Maya ASCII: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx) (scene of 306_io_rotate_orders)


### 3506_ma_io_rotate_orders@ma: PASS

Maya ASCII: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx) (scene of 306_io_rotate_orders)


- note: file interop row: not compared: outputs, selection

### 3506_ma_io_rotate_orders@re-ma: PASS

Maya ASCII: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx) (scene of 306_io_rotate_orders)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3507_ma_io_pivots: PASS

Maya ASCII: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled (scene of 307_io_pivots)


### 3507_ma_io_pivots@ma: PASS

Maya ASCII: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled (scene of 307_io_pivots)


- note: file interop row: not compared: outputs, selection

### 3507_ma_io_pivots@re-ma: PASS

Maya ASCII: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled (scene of 307_io_pivots)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3508_ma_io_anim_linear: PASS

Maya ASCII: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24) (scene of 308_io_anim_linear)


- note: pCube1.translateX tangents: Maya linear/linear, ours vector/vector
- note: pCube1.rotateY tangents: Maya linear/linear, ours vector/vector

### 3508_ma_io_anim_linear@ma: PASS

Maya ASCII: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24) (scene of 308_io_anim_linear)


- note: pCube1.translateX tangents: Maya linear/linear, ours vector/vector
- note: pCube1.rotateY tangents: Maya linear/linear, ours vector/vector
- note: file interop row: not compared: outputs, selection

### 3508_ma_io_anim_linear@re-ma: PASS

Maya ASCII: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24) (scene of 308_io_anim_linear)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: pCube1.translateX tangents: Maya linear/linear, ours linear/linear
- note: pCube1.rotateY tangents: Maya linear/linear, ours linear/linear
- note: file interop row: not compared: history, outputs, selection

### 3509_ma_io_anim_tangents: PASS

Maya ASCII: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30) (scene of 309_io_anim_tangents)


- note: pCube1.translateY tangents: Maya spline/spline, ours auto/auto

### 3509_ma_io_anim_tangents@ma: PASS

Maya ASCII: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30) (scene of 309_io_anim_tangents)


- note: pCube1.translateY tangents: Maya spline/spline, ours auto/auto
- note: file interop row: not compared: outputs, selection

### 3509_ma_io_anim_tangents@re-ma: PASS

Maya ASCII: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30) (scene of 309_io_anim_tangents)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: pCube1.translateY tangents: Maya spline/spline, ours spline/spline
- note: file interop row: not compared: history, outputs, selection

### 350_layer_create_selection: PASS

Display layer from the selection: createDisplayLayer -n propsLayer -num 1 with two cubes selected.


### 3510_ma_io_anim_tangent_angles: PASS

Maya ASCII: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve) (scene of 310_io_anim_tangent_angles)


- note: pCube1.translateZ tangents: Maya fixed/fixed, ours free/free

### 3510_ma_io_anim_tangent_angles@ma: PASS

Maya ASCII: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve) (scene of 310_io_anim_tangent_angles)


- note: pCube1.translateZ tangents: Maya fixed/fixed, ours free/free
- note: file interop row: not compared: outputs, selection

### 3510_ma_io_anim_tangent_angles@re-ma: PASS

Maya ASCII: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve) (scene of 310_io_anim_tangent_angles)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: pCube1.translateZ tangents: Maya fixed/fixed, ours fixed/fixed
- note: file interop row: not compared: history, outputs, selection

### 3511_ma_io_skin_chain: PASS

Maya ASCII: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg (scene of 311_io_skin_chain)


### 3511_ma_io_skin_chain@ma: PASS

Maya ASCII: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg (scene of 311_io_skin_chain)


- note: file interop row: not compared: outputs, selection

### 3511_ma_io_skin_chain@re-ma: PASS

Maya ASCII: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg (scene of 311_io_skin_chain)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: joint2.rotateZ tangents: Maya auto/auto, ours auto/auto
- note: file interop row: not compared: history, outputs, selection

### 3512_ma_io_joint_orient: PASS

Maya ASCII: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient (scene of 312_io_joint_orient)


### 3512_ma_io_joint_orient@ma: PASS

Maya ASCII: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient (scene of 312_io_joint_orient)


- note: file interop row: not compared: outputs, selection

### 3512_ma_io_joint_orient@re-ma: PASS

Maya ASCII: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient (scene of 312_io_joint_orient)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3513_ma_io_camera: PASS

Maya ASCII: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0) (scene of 313_io_camera)


### 3513_ma_io_camera@ma: PASS

Maya ASCII: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0) (scene of 313_io_camera)


- note: file interop row: not compared: outputs, selection

### 3513_ma_io_camera@re-ma: PASS

Maya ASCII: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0) (scene of 313_io_camera)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3514_ma_io_lights: PASS

Maya ASCII: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated (scene of 314_io_lights)


### 3514_ma_io_lights@ma: PASS

Maya ASCII: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated (scene of 314_io_lights)


- note: file interop row: not compared: outputs, selection

### 3514_ma_io_lights@re-ma: PASS

Maya ASCII: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated (scene of 314_io_lights)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3515_ma_io_materials: PASS

Maya ASCII: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only (scene of 315_io_materials)


### 3515_ma_io_materials@ma: PASS

Maya ASCII: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only (scene of 315_io_materials)


- note: file interop row: not compared: outputs, selection

### 3515_ma_io_materials@re-ma: PASS

Maya ASCII: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only (scene of 315_io_materials)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3516_ma_io_negative_scale: PASS

Maya ASCII: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1) (scene of 316_io_negative_scale)


### 3516_ma_io_negative_scale@ma: PASS

Maya ASCII: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1) (scene of 316_io_negative_scale)


- note: file interop row: not compared: outputs, selection

### 3516_ma_io_negative_scale@re-ma: PASS

Maya ASCII: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1) (scene of 316_io_negative_scale)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3517_ma_io_uv_sets: PASS

Maya ASCII: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it (scene of 317_io_uv_sets)


### 3517_ma_io_uv_sets@ma: PASS

Maya ASCII: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it (scene of 317_io_uv_sets)


- note: file interop row: not compared: outputs, selection

### 3517_ma_io_uv_sets@re-ma: PASS

Maya ASCII: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it (scene of 317_io_uv_sets)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3518_ma_io_blendshape: PASS

Maya ASCII: a plane with a blend shape target (middle vertices raised), weight 0.5 (scene of 318_io_blendshape)


### 3518_ma_io_blendshape@ma: PASS

Maya ASCII: a plane with a blend shape target (middle vertices raised), weight 0.5 (scene of 318_io_blendshape)


- note: file interop row: not compared: outputs, selection

### 3518_ma_io_blendshape@re-ma: PASS

Maya ASCII: a plane with a blend shape target (middle vertices raised), weight 0.5 (scene of 318_io_blendshape)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3519_ma_io_locator_group: PASS

Maya ASCII: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms (scene of 319_io_locator_group)


### 3519_ma_io_locator_group@ma: PASS

Maya ASCII: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms (scene of 319_io_locator_group)


- note: file interop row: not compared: outputs, selection

### 3519_ma_io_locator_group@re-ma: PASS

Maya ASCII: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms (scene of 319_io_locator_group)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 351_layer_members_edit: PASS

editDisplayLayerMembers: an empty layer gets two cubes, then one is moved back to defaultLayer.


### 3520_ma_io_animated_camera: PASS

Maya ASCII: a camera keyed along X with its focal length keyed 35 -> 85 (scene of 320_io_animated_camera)


- note: camera1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3520_ma_io_animated_camera@ma: PASS

Maya ASCII: a camera keyed along X with its focal length keyed 35 -> 85 (scene of 320_io_animated_camera)


- note: camera1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: file interop row: not compared: outputs, selection

### 3520_ma_io_animated_camera@re-ma: PASS

Maya ASCII: a camera keyed along X with its focal length keyed 35 -> 85 (scene of 320_io_animated_camera)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: camera1.translateX tangents: Maya auto/auto, ours auto/auto
- note: file interop row: not compared: history, outputs, selection

### 3521_ma_layer_create_selection: PASS

Maya ASCII: Display layer from the selection: createDisplayLayer -n propsLayer -num 1 with two cubes selected (scene of 350_layer_create_selection)


### 3521_ma_layer_create_selection@ma: PASS

Maya ASCII: Display layer from the selection: createDisplayLayer -n propsLayer -num 1 with two cubes selected (scene of 350_layer_create_selection)


- note: file interop row: not compared: outputs, selection

### 3521_ma_layer_create_selection@re-ma: PASS

Maya ASCII: Display layer from the selection: createDisplayLayer -n propsLayer -num 1 with two cubes selected (scene of 350_layer_create_selection)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3522_ma_layer_members_edit: PASS

Maya ASCII: editDisplayLayerMembers: an empty layer gets two cubes, then one is moved back to defaultLayer (scene of 351_layer_members_edit)


### 3522_ma_layer_members_edit@ma: PASS

Maya ASCII: editDisplayLayerMembers: an empty layer gets two cubes, then one is moved back to defaultLayer (scene of 351_layer_members_edit)


- note: file interop row: not compared: outputs, selection

### 3522_ma_layer_members_edit@re-ma: PASS

Maya ASCII: editDisplayLayerMembers: an empty layer gets two cubes, then one is moved back to defaultLayer (scene of 351_layer_members_edit)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3523_ma_layer_visibility: PASS

Maya ASCII: Display layer V off: setAttr layer.visibility 0; the members' own visibility stays on (scene of 352_layer_visibility)


### 3523_ma_layer_visibility@ma: PASS

Maya ASCII: Display layer V off: setAttr layer.visibility 0; the members' own visibility stays on (scene of 352_layer_visibility)


- note: file interop row: not compared: outputs, selection

### 3523_ma_layer_visibility@re-ma: PASS

Maya ASCII: Display layer V off: setAttr layer.visibility 0; the members' own visibility stays on (scene of 352_layer_visibility)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3524_ma_layer_display_type: PASS

Maya ASCII: Display layer types: one layer Template (displayType 1), one Reference (2) (scene of 353_layer_display_type)


### 3524_ma_layer_display_type@ma: PASS

Maya ASCII: Display layer types: one layer Template (displayType 1), one Reference (2) (scene of 353_layer_display_type)


- note: file interop row: not compared: outputs, selection

### 3524_ma_layer_display_type@re-ma: PASS

Maya ASCII: Display layer types: one layer Template (displayType 1), one Reference (2) (scene of 353_layer_display_type)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3525_ma_layer_hierarchy: PASS

Maya ASCII: Display layer with a group: the group joins layerA, its child is moved into layerB (noRecurse) (scene of 355_layer_hierarchy)


### 3525_ma_layer_hierarchy@ma: PASS

Maya ASCII: Display layer with a group: the group joins layerA, its child is moved into layerB (noRecurse) (scene of 355_layer_hierarchy)


- note: file interop row: not compared: outputs, selection

### 3525_ma_layer_hierarchy@re-ma: PASS

Maya ASCII: Display layer with a group: the group joins layerA, its child is moved into layerB (noRecurse) (scene of 355_layer_hierarchy)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3526_ma_sets_create: PASS

Maya ASCII: Create > Sets > Set: sets -n mySet of two cubes; query members and isMember (scene of 356_sets_create)


### 3526_ma_sets_create@ma: PASS

Maya ASCII: Create > Sets > Set: sets -n mySet of two cubes; query members and isMember (scene of 356_sets_create)


- note: file interop row: not compared: outputs, selection

### 3526_ma_sets_create@re-ma: PASS

Maya ASCII: Create > Sets > Set: sets -n mySet of two cubes; query members and isMember (scene of 356_sets_create)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3527_ma_sets_add_remove: PASS

Maya ASCII: Set membership: sets -addElement then -remove; an empty set (-em) filled with -add (scene of 357_sets_add_remove)


### 3527_ma_sets_add_remove@ma: PASS

Maya ASCII: Set membership: sets -addElement then -remove; an empty set (-em) filled with -add (scene of 357_sets_add_remove)


- note: file interop row: not compared: outputs, selection

### 3527_ma_sets_add_remove@re-ma: PASS

Maya ASCII: Set membership: sets -addElement then -remove; an empty set (-em) filled with -add (scene of 357_sets_add_remove)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3528_ma_sets_components: PASS

Maya ASCII: Component set: sets -n faceSet of cube faces 0-2, then add face 5 and vertex 0 to a second set (scene of 358_sets_components)


### 3528_ma_sets_components@ma: PASS

Maya ASCII: Component set: sets -n faceSet of cube faces 0-2, then add face 5 and vertex 0 to a second set (scene of 358_sets_components)


- note: file interop row: not compared: outputs, selection

### 3528_ma_sets_components@re-ma: PASS

Maya ASCII: Component set: sets -n faceSet of cube faces 0-2, then add face 5 and vertex 0 to a second set (scene of 358_sets_components)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 352_layer_visibility: PASS

Display layer V off: setAttr layer.visibility 0; the members' own visibility stays on.


### 353_layer_display_type: PASS

Display layer types: one layer Template (displayType 1), one Reference (2).


### 354_layer_playback_delete: PASS

Display layers: hideOnPlayback on one layer, then delete a second layer (its member stays).


### 3550_ma_history_chain: FAIL

Maya ASCII: polyCube -> polyExtrudeFacet -> vertex tweak -> polySmooth, a per-face blinn (history replayed from the .ma)

- extShape UV count: Maya 55, ours 59
- extShape: UVs differ on 8 of 40 faces
-   face 28 UVs: Maya ((0.6633, 0.375), (0.6633, 0.5), (0.6633, 0.5), (0.6633, 0.375)), ours ((0.8317, 0.25), (1, 0.25), (1, 0.25), (0.8317, 0.25))
-   face 29 UVs: Maya ((0.6633, 0.5), (0.6633, 0.5), (0.6633, 0.375), (0.6633, 0.375)), ours ((1, 0.25), (1, 0.25), (0.8317, 0.25), (0.8317, 0.25))
-   face 30 UVs: Maya ((0.6633, 0.375), (0.6633, 0.25), (0.6633, 0.25), (0.6633, 0.375)), ours ((0.8317, 0.25), (0.6633, 0.25), (0.6633, 0.25), (0.8317, 0.25))
-   face 31 UVs: Maya ((0.6633, 0.25), (0.6633, 0.25), (0.6633, 0.375), (0.6633, 0.375)), ours ((0.6633, 0.25), (0.6633, 0.25), (0.8317, 0.25), (0.8317, 0.25))
-   face 36 UVs: Maya ((0.33, 0.375), (0.33, 0.25), (0.33, 0.25), (0.33, 0.375)), ours ((0.165, 0.25), (0.33, 0.25), (0.33, 0.25), (0.165, 0.25))
-   face 37 UVs: Maya ((0.33, 0.25), (0.33, 0.25), (0.33, 0.375), (0.33, 0.375)), ours ((0.33, 0.25), (0.33, 0.25), (0.165, 0.25), (0.165, 0.25))
-   face 38 UVs: Maya ((0.33, 0.375), (0.33, 0.5), (0.33, 0.5), (0.33, 0.375)), ours ((0.165, 0.25), (0, 0.25), (0, 0.25), (0.165, 0.25))
-   face 39 UVs: Maya ((0.33, 0.5), (0.33, 0.5), (0.33, 0.375), (0.33, 0.375)), ours ((0, 0.25), (0, 0.25), (0.165, 0.25), (0.165, 0.25))

### 3550_ma_history_chain@ma: FAIL

Maya ASCII: polyCube -> polyExtrudeFacet -> vertex tweak -> polySmooth, a per-face blinn (history replayed from the .ma)

- extShape UV count: Maya 55, ours 59
- extShape: UVs differ on 8 of 40 faces
-   face 28 UVs: Maya ((0.6633, 0.375), (0.6633, 0.5), (0.6633, 0.5), (0.6633, 0.375)), ours ((0.8317, 0.25), (1, 0.25), (1, 0.25), (0.8317, 0.25))
-   face 29 UVs: Maya ((0.6633, 0.5), (0.6633, 0.5), (0.6633, 0.375), (0.6633, 0.375)), ours ((1, 0.25), (1, 0.25), (0.8317, 0.25), (0.8317, 0.25))
-   face 30 UVs: Maya ((0.6633, 0.375), (0.6633, 0.25), (0.6633, 0.25), (0.6633, 0.375)), ours ((0.8317, 0.25), (0.6633, 0.25), (0.6633, 0.25), (0.8317, 0.25))
-   face 31 UVs: Maya ((0.6633, 0.25), (0.6633, 0.25), (0.6633, 0.375), (0.6633, 0.375)), ours ((0.6633, 0.25), (0.6633, 0.25), (0.8317, 0.25), (0.8317, 0.25))
-   face 36 UVs: Maya ((0.33, 0.375), (0.33, 0.25), (0.33, 0.25), (0.33, 0.375)), ours ((0.165, 0.25), (0.33, 0.25), (0.33, 0.25), (0.165, 0.25))
-   face 37 UVs: Maya ((0.33, 0.25), (0.33, 0.25), (0.33, 0.375), (0.33, 0.375)), ours ((0.33, 0.25), (0.33, 0.25), (0.165, 0.25), (0.165, 0.25))
-   face 38 UVs: Maya ((0.33, 0.375), (0.33, 0.5), (0.33, 0.5), (0.33, 0.375)), ours ((0.165, 0.25), (0, 0.25), (0, 0.25), (0.165, 0.25))
-   face 39 UVs: Maya ((0.33, 0.5), (0.33, 0.5), (0.33, 0.375), (0.33, 0.375)), ours ((0, 0.25), (0, 0.25), (0.165, 0.25), (0.165, 0.25))

- note: file interop row: not compared: outputs, selection

### 3550_ma_history_chain@re-ma: FAIL

Maya ASCII: polyCube -> polyExtrudeFacet -> vertex tweak -> polySmooth, a per-face blinn (history replayed from the .ma)

- extShape UV count: Maya 55, ours 59
- extShape: UVs differ on 8 of 40 faces
-   face 28 UVs: Maya ((0.6633, 0.375), (0.6633, 0.5), (0.6633, 0.5), (0.6633, 0.375)), ours ((0.8317, 0.25), (1, 0.25), (1, 0.25), (0.8317, 0.25))
-   face 29 UVs: Maya ((0.6633, 0.5), (0.6633, 0.5), (0.6633, 0.375), (0.6633, 0.375)), ours ((1, 0.25), (1, 0.25), (0.8317, 0.25), (0.8317, 0.25))
-   face 30 UVs: Maya ((0.6633, 0.375), (0.6633, 0.25), (0.6633, 0.25), (0.6633, 0.375)), ours ((0.8317, 0.25), (0.6633, 0.25), (0.6633, 0.25), (0.8317, 0.25))
-   face 31 UVs: Maya ((0.6633, 0.25), (0.6633, 0.25), (0.6633, 0.375), (0.6633, 0.375)), ours ((0.6633, 0.25), (0.6633, 0.25), (0.8317, 0.25), (0.8317, 0.25))
-   face 36 UVs: Maya ((0.33, 0.375), (0.33, 0.25), (0.33, 0.25), (0.33, 0.375)), ours ((0.165, 0.25), (0.33, 0.25), (0.33, 0.25), (0.165, 0.25))
-   face 37 UVs: Maya ((0.33, 0.25), (0.33, 0.25), (0.33, 0.375), (0.33, 0.375)), ours ((0.33, 0.25), (0.33, 0.25), (0.165, 0.25), (0.165, 0.25))
-   face 38 UVs: Maya ((0.33, 0.375), (0.33, 0.5), (0.33, 0.5), (0.33, 0.375)), ours ((0.165, 0.25), (0, 0.25), (0, 0.25), (0.165, 0.25))
-   face 39 UVs: Maya ((0.33, 0.5), (0.33, 0.5), (0.33, 0.375), (0.33, 0.375)), ours ((0, 0.25), (0, 0.25), (0.165, 0.25), (0.165, 0.25))

- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own MA round trip (format limits, not counted): extShape material differs on 36 of 40 faces (face 4: Maya openPBR_shader1, ours lambert1)

### 3551_ma_primitives_history: PASS

Maya ASCII: every polygon primitive with non-default creation flags, moved (creation nodes in the .ma)


### 3551_ma_primitives_history@ma: PASS

Maya ASCII: every polygon primitive with non-default creation flags, moved (creation nodes in the .ma)


- note: file interop row: not compared: outputs, selection

### 3551_ma_primitives_history@re-ma: PASS

Maya ASCII: every polygon primitive with non-default creation flags, moved (creation nodes in the .ma)


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3552_ma_curves_locators: PASS

Maya ASCII: NURBS curves (curve -d 3, circle history), a locator with a local position, a group with a pivot


### 3552_ma_curves_locators@ma: PASS

Maya ASCII: NURBS curves (curve -d 3, circle history), a locator with a local position, a group with a pivot


- note: file interop row: not compared: outputs, selection

### 3552_ma_curves_locators@re-ma: PASS

Maya ASCII: NURBS curves (curve -d 3, circle history), a locator with a local position, a group with a pivot


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection

### 3553_ma_custom_attrs_connections: PASS

Maya ASCII: custom attributes (double / long / bool / enum / string) keyed and connected between transforms


- note: ctrl.power tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3553_ma_custom_attrs_connections@ma: PASS

Maya ASCII: custom attributes (double / long / bool / enum / string) keyed and connected between transforms


- note: ctrl.power tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: file interop row: not compared: outputs, selection

### 3553_ma_custom_attrs_connections@re-ma: PASS

Maya ASCII: custom attributes (double / long / bool / enum / string) keyed and connected between transforms


- note: Maya File > Import of the kit's ma export; scene built by the kit's shim run of the scenario
- note: ctrl.power tangents: Maya auto/auto, ours auto/auto
- note: file interop row: not compared: history, outputs, selection

### 355_layer_hierarchy: PASS

Display layer with a group: the group joins layerA, its child is moved into layerB (noRecurse).


### 356_sets_create: PASS

Create > Sets > Set: sets -n mySet of two cubes; query members and isMember.


### 357_sets_add_remove: PASS

Set membership: sets -addElement then -remove; an empty set (-em) filled with -add.


### 358_sets_components: PASS

Component set: sets -n faceSet of cube faces 0-2, then add face 5 and vertex 0 to a second set.


### 359_partition: PASS

Partition: two sets in partition1 (exclusive membership); partition -q lists them.


### 35_bridge_divisions: PASS

Bridge with 3 divisions between the facing border edges of two combined planes.

Issues: #337


- note: ls -sl: Maya ['polySurface1', 'polySurface1.e[3:4]'], ours ['polySurface1']

### 3600_al_smart_direct_auto: PASS

bakeResults -smart on a cube keyed by its own Auto curves (full range): the curves' key times plus the range ends, same values and tangents.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3601_al_smart_direct_types: PASS

bakeResults -smart on curves with Linear / Spline / Clamped / Flat / Plateau / Step tangents (full range): types kept.


- note: c_clamped.translateY tangents: Maya clamped/clamped, ours auto_clamped/auto_clamped
- note: c_clamped.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_flat.translateY tangents: Maya flat/flat, ours free/free
- note: c_flat.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_linear.translateY tangents: Maya linear/linear, ours vector/vector
- note: c_linear.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_plateau.translateY tangents: Maya plateau/plateau, ours auto_clamped/auto_clamped
- note: c_plateau.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_spline.translateY tangents: Maya spline/spline, ours auto/auto
- note: c_spline.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_step.translateY tangents: Maya linear/step, ours vector/auto_clamped
- note: c_step.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3602_al_smart_direct_cut: PASS

bakeResults -smart -t 3:15 on curves of every tangent type: end keys with an Auto outer side and a Fixed inner side, neighbour keys re-measured.


- note: c_auto.translateY tangents: Maya auto/fixed, ours free/free
- note: c_auto.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_flat.translateY tangents: Maya auto/fixed, ours free/free
- note: c_flat.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_linear.translateY tangents: Maya auto/fixed, ours free/free
- note: c_linear.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_spline.translateY tangents: Maya auto/fixed, ours free/free
- note: c_spline.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_step.translateY tangents: Maya auto/fixed, ours free/free
- note: c_step.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3603_al_sparse_direct: PASS

bakeResults -sparseAnimCurveBake on curves driven by their own keys: full range, cut range (Auto end keys added), cut range with -preserveOutsideKeys (curve untouched).


- note: c_auto_cut.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_auto_cut.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_auto_cut_pok.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_auto_cut_pok.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_auto_full.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_auto_full.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_linear_cut.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_linear_cut.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_linear_cut_pok.translateY tangents: Maya linear/linear, ours vector/vector
- note: c_linear_cut_pok.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_linear_full.translateY tangents: Maya linear/linear, ours vector/vector
- note: c_linear_full.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_spline_cut.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_spline_cut.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_spline_cut_pok.translateY tangents: Maya spline/spline, ours auto/auto
- note: c_spline_cut_pok.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_spline_full.translateY tangents: Maya spline/spline, ours auto/auto
- note: c_spline_full.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_step_cut.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_step_cut.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_step_cut_pok.translateY tangents: Maya linear/step, ours vector/free
- note: c_step_cut_pok.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: c_step_full.translateY tangents: Maya linear/step, ours vector/free
- note: c_step_full.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3604_al_smart_constraint: PASS

bakeResults -smart on a point-constrained cube: keys at every key time of the target's curves (all channels) with Auto tangents.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3605_al_smart_fidelity_constraint: FAIL

bakeResults -smart true 2 (Increase Fidelity, 2 %) on a point-constrained cube: fidelity keys added where the smart curve strays.

- query out_ty: Maya ((1, 2, 3, 5, 7, 8, 9, 11, 13, 20), (0, 0.2963, 1.037, 2.963, 4, 3.7778, 3.2222, 1.7778, 1, 3), ('auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'), ('auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'), (0, 27.41, 41.63, 36.53, 0, -21.25, -33.69, -29.05, 0, 0), (0, 27.41, 41.63, 36.53, 0, -21.25, -33.69, -29.05, 0, 0)), ours ((1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 20), (0, 0.2963, 1.037, 2.963, 3.7037, 4, 3.7778, 3.2222, 1.7778, 1.2222, 1, 3), ('auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'), ('auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'), (0, 27.41, 41.63, 41.63, 27.41, 0, -21.25, -33.69, -33.69, -21.25, 0, 0), (0, 27.41, 41.63, 41.63, 27.41, 0, -21.25, -33.69, -33.69, -21.25, 0, 0))
- box.translateY key times: Maya (1, 2, 3, 5, 7, 8, 9, 11, 13, 20), ours (1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 20)
- box.translateY key values: Maya (0, 0.2963, 1.037, 2.963, 4, 3.7778, 3.2222, 1.7778, 1, 3), ours (0, 0.2963, 1.037, 2.963, 3.7037, 4, 3.7778, 3.2222, 1.7778, 1.2222, 1, 3)
- box.translateY in-between values differ on 4 frames (worst frame 6: Maya 3.6667, ours 3.7037)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3606_al_sparse_constraint: PASS

bakeResults -sparseAnimCurveBake on a constrained cube: not a direct curve, so every sample is keyed.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3607_al_oversampling: PASS

bakeResults -oversamplingRate 2 (half-frame keys) and -oversamplingRate 2 -sampleBy 2 (whole frames) on a constrained cube.


- note: box2.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: loc.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3608_al_bake_layered_plain: PASS

bakeResults on an object in an additive layer: BaseAnimation gets the layered result, the layer stays (Maya then adds it again).


### 3609_al_bake_layered_new_layer: PASS

bakeResults -bakeOnOverrideLayer (Bake To: New Layer): an Override layer BakeResults with the baked attributes.


- note: not compared (scenario header): selection

### 360_sets_union_intersection: PASS

Set queries: sets -union / -intersection / -subtract of two overlapping sets.


### 3610_al_bake_layered_remove_attrs: PASS

bakeResults -removeBakedAttributeFromLayer (Baked layers: Remove Attributes).


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3611_al_bake_layered_clear_anim: PASS

bakeResults -removeBakedAnimFromLayer (Baked layers: Clear Animation).


### 3612_al_bake_layered_smart: FAIL

bakeResults -smart on a layered object: keys at the base and layer key times.

- query out_keys: Maya {'BaseAnimation box.ty': [[1.0, 5.0, 10.0, 15.0, 20.0], [1.332, 3.0, 4.416, 2.0, 0.5], ['auto', 'fixed', 'fixed', 'auto', 'auto'], ['auto', 'fixed', 'fixed', 'auto', 'auto'], [0.0, 33.34, -15.1, -21.39, 0.0], [0.0, 33.31, -15.52, -21.39, 0.0]], 'BaseAnimation box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.ty': [[5.0, 15.0], [1.332, -0.5], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.tx': None}, ours {'BaseAnimation box.ty': [[1.0, 5.0, 10.0, 15.0, 20.0], [1.332, 3.0, 4.416, 2.0, 0.5], ['auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 18.91, 0.0, -21.39, 0.0], [0.0, 18.91, 0.0, -21.39, 0.0]], 'BaseAnimation box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.ty': [[5.0, 15.0], [1.332, -0.5], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.tx': None}
- query out_ty: Maya (2.6639, 2.8012, 3.169, 3.7013, 4.332, 4.8917, 5.2425, 5.3635, 5.2337, 4.832, 4.1944, 3.4492, 2.6896, 2.0087, 1.5, 1.0934, 0.69, 0.34, 0.0933, -0), ours (2.6639, 2.8603, 3.3266, 3.8786, 4.332, 4.6472, 4.8866, 5.0183, 5.0107, 4.832, 4.3722, 3.6492, 2.8229, 2.0532, 1.5, 1.0934, 0.69, 0.34, 0.0933, 0)

### 3613_al_bake_layered_sparse: PASS

bakeResults -sparseAnimCurveBake on a layered object: not a direct curve, every sample keyed.


### 3614_al_bake_layered_resolve: PASS

bakeResults -destinationLayer BaseAnimation -resolveWithoutLayer layerA (merge layerA into BaseAnimation).


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3615_al_bake_layered_two_new_layer_smart: FAIL

bakeResults -bakeOnOverrideLayer -smart with two additive layers.

- query out_keys: Maya {'BaseAnimation box.ty': [[1.0, 10.0, 20.0], [0.0, 4.0, 1.0], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], 'BaseAnimation box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.ty': [[5.0, 15.0], [1.332, -0.5], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.tx': None, 'layerB box.ty': [[12.0], [1.4163], ['auto'], ['auto'], [0.0], [0.0]], 'layerB box.tx': [[8.0], [0.3856], ['auto'], ['auto'], [0.0], [0.0]], 'BakeResults box.ty': [[1.0, 5.0, 10.0, 12.0, 15.0, 20.0], [2.7483, 4.4163, 5.8323, 5.0, 3.4163, 1.9163], ['auto', 'fixed', 'fixed', 'auto', 'auto', 'auto'], ['auto', 'fixed', 'fixed', 'auto', 'auto', 'auto'], [0.0, 33.34, -15.1, -25.79, -21.08, 0.0], [0.0, 33.31, -15.52, -25.79, -21.08, 0.0]], 'BakeResults box.tx': [[1.0, 8.0, 20.0], [1.3856, 2.0, 3.3856], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, 6.01, 0.0], [0.0, 6.01, 0.0]]}, ours {'BaseAnimation box.ty': [[1.0, 10.0, 20.0], [0.0, 4.0, 1.0], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], 'BaseAnimation box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.ty': [[5.0, 15.0], [1.332, -0.5], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'layerA box.tx': None, 'layerB box.ty': [[12.0], [1.4163], ['auto'], ['auto'], [0.0], [0.0]], 'layerB box.tx': [[8.0], [0.3856], ['auto'], ['auto'], [0.0], [0.0]], 'BakeResults box.ty': [[1.0, 5.0, 10.0, 12.0, 15.0, 20.0], [2.7483, 4.4163, 5.8323, 5.0, 3.4163, 1.9163], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 18.91, 0.0, -25.79, -21.08, 0.0], [0.0, 18.91, 0.0, -25.79, -21.08, 0.0]], 'BakeResults box.tx': [[1.0, 8.0, 20.0], [1.3856, 2.0, 3.3856], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, 6.01, 0.0], [0.0, 6.01, 0.0]]}
- query out_ty: Maya (2.7483, 2.8855, 3.2533, 3.7856, 4.4163, 5.0273, 5.5174, 5.8436, 5.9629, 5.8323, 5.4675, 5, 4.4603, 3.8908, 3.4163, 3.0136, 2.6108, 2.2593, 2.0106, 1.9163), ours (2.7483, 2.9446, 3.4109, 3.9629, 4.4163, 4.7829, 5.1614, 5.4983, 5.7398, 5.8323, 5.5369, 5, 4.4603, 3.8908, 3.4163, 3.0136, 2.6108, 2.2593, 2.0106, 1.9163)

- note: not compared (scenario header): selection

### 3620_al_merge_base_layer: PASS

Merge Layers (default options) with BaseAnimation and layerA selected: BaseAnimation gets the result on every frame, layerA goes.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.visibility tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3621_al_merge_two_layers: PASS

Merge Layers with layerA and layerB selected: a new additive Merged_Layer over their key range.


### 3622_al_merge_none_selected: PASS

Merge Layers with no layer selected: every layer but BaseAnimation merges.


### 3623_al_merge_keep_layers: PASS

Merge Layers with Delete Baked Layers off: the merged layers stay, muted.


### 3624_al_merge_sample_by2: PASS

Merge Layers with Sample by 2: keys every other frame from the range start.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.visibility tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3625_al_merge_result_override: PASS

Merge Layers with Result Layer Mode Override: Merged_Layer holds the full result.


### 3626_al_merge_smart_base: FAIL

Merge Layers with Smart Bake, BaseAnimation and layerA: keys at the base and layer key times.

- query out_keys: Maya {'BaseAnimation box.ty': None, 'BaseAnimation box.tx': None, 'direct box.ty': [[1.0, 5.0, 10.0, 15.0, 20.0], [1.332, 3.0, 4.416, 2.0, 0.5], ['auto', 'fixed', 'fixed', 'auto', 'auto'], ['auto', 'fixed', 'fixed', 'auto', 'auto'], [0.0, 33.34, -15.1, -21.39, 0.0], [0.0, 33.31, -15.52, -21.39, 0.0]], 'direct box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]]}, ours {'BaseAnimation box.ty': None, 'BaseAnimation box.tx': None, 'direct box.ty': [[1.0, 5.0, 10.0, 15.0, 20.0], [1.332, 3.0, 4.416, 2.0, 0.5], ['auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 18.91, 0.0, -21.39, 0.0], [0.0, 18.91, 0.0, -21.39, 0.0]], 'direct box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]]}
- query out_ty: Maya (1.332, 1.4692, 1.837, 2.3693, 3, 3.611, 4.1011, 4.4273, 4.5466, 4.416, 4.0496, 3.5535, 2.999, 2.4574, 2, 1.5934, 1.19, 0.84, 0.5933, 0.5), ours (1.332, 1.5283, 1.9946, 2.5466, 3, 3.3666, 3.7451, 4.082, 4.3235, 4.416, 4.2274, 3.7535, 3.1324, 2.5019, 2, 1.5934, 1.19, 0.84, 0.5933, 0.5)
- box.translateY in-between values differ on 11 frames (worst frame 7: Maya 4.1011, ours 3.7451)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.visibility tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3627_al_merge_smart_two_layers: FAIL

Merge Layers with Smart Bake, layerA and layerB: each attribute keyed at its own curves' key times and the range ends.

- query out_keys: Maya {'BaseAnimation box.ty': [[1.0, 10.0, 20.0], [0.0, 4.0, 1.0], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], 'BaseAnimation box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'Merged_Layer box.ty': [[5.0, 12.0, 15.0], [2.7483, 1.312, 0.9163], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, -10.38, 0.0], [0.0, -10.38, 0.0]], 'Merged_Layer box.tx': [[5.0, 8.0, 15.0], [0.3856, 0.3856, 0.3856], ['auto', 'auto', 'auto'], ['auto', 'fixed', 'auto'], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]}, ours {'BaseAnimation box.ty': [[1.0, 10.0, 20.0], [0.0, 4.0, 1.0], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], 'BaseAnimation box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]], 'Merged_Layer box.ty': [[5.0, 12.0, 15.0], [2.7483, 1.312, 0.9163], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, -10.38, 0.0], [0.0, -10.38, 0.0]], 'Merged_Layer box.tx': [[5.0, 8.0, 15.0], [0.3856, 0.3856, 0.3856], ['auto', 'auto', 'auto'], ['auto', 'auto', 'auto'], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]}

### 3628_al_merge_override_layer_base: FAIL

Merge Layers of an Override layer into BaseAnimation.

- query out_keys: Maya {'BaseAnimation box.ty': None, 'BaseAnimation box.tx': None, 'direct box.ty': [[1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0], [3.0, 3.0, 3.0, 3.0, 3.0, 2.972, 2.896, 2.784, 2.648, 2.5, 2.352, 2.216, 2.104, 2.028, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 0.0, 0.0, 0.0, 0.0, -2.98, -5.37, -7.07, -8.08, -8.42, -8.08, -7.07, -5.37, -2.98, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, -2.98, -5.37, -7.07, -8.08, -8.42, -8.08, -7.07, -5.37, -2.98, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], 'direct box.tx': [[1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0], [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]}, ours {'BaseAnimation box.ty': None, 'BaseAnimation box.tx': None, 'direct box.ty': [[1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0], [3.0, 3.0, 3.0, 3.0, 3.0, 2.972, 2.896, 2.784, 2.648, 2.5, 2.352, 2.216, 2.104, 2.028, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 0.0, 0.0, 0.0, 0.0, -2.98, -5.37, -7.07, -8.08, -8.42, -8.08, -7.07, -5.37, -2.98, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, -2.98, -5.37, -7.07, -8.08, -8.42, -8.08, -7.07, -5.37, -2.98, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], 'direct box.tx': [[1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0], [1.0, 1.016, 1.0618, 1.1338, 1.2286, 1.3426, 1.4724, 1.6144, 1.7651, 1.9211, 2.0789, 2.2349, 2.3856, 2.5276, 2.6574, 2.7714, 2.8662, 2.9382, 2.984, 3.0], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 1.77, 3.37, 4.77, 5.96, 6.95, 7.74, 8.33, 8.72, 8.92, 8.92, 8.72, 8.33, 7.74, 6.95, 5.96, 4.77, 3.37, 1.77, 0.0], [0.0, 1.77, 3.37, 4.77, 5.96, 6.95, 7.74, 8.33, 8.72, 8.92, 8.92, 8.72, 8.33, 7.74, 6.95, 5.96, 4.77, 3.37, 1.77, 0.0]]}
- query out_tx: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), ours (1, 1.016, 1.0618, 1.1338, 1.2286, 1.3426, 1.4724, 1.6144, 1.7651, 1.9211, 2.0789, 2.2349, 2.3856, 2.5276, 2.6574, 2.7714, 2.8662, 2.9382, 2.984, 3)
- box.translateX key values: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), ours (1, 1.016, 1.0618, 1.1338, 1.2286, 1.3426, 1.4724, 1.6144, 1.7651, 1.9211, 2.0789, 2.2349, 2.3856, 2.5276, 2.6574, 2.7714, 2.8662, 2.9382, 2.984, 3)
- box.translateX in-between values differ on 19 frames (worst frame 20: Maya 1, ours 3)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.visibility tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3629_al_merge_base_only_selected: PASS

Merge Layers with only BaseAnimation selected: it merges with the layer above it.


### 3630_al_merge_smart_fidelity: FAIL

Merge Layers with Smart Bake + Increase Fidelity 2 %.

- query out_keys: Maya {'BaseAnimation box.ty': None, 'BaseAnimation box.tx': None, 'direct box.ty': [[1.0, 5.0, 10.0, 15.0, 18.0, 20.0], [1.332, 3.0, 4.416, 2.0, 0.812, 0.5], ['auto', 'fixed', 'fixed', 'auto', 'auto', 'auto'], ['auto', 'fixed', 'fixed', 'auto', 'auto', 'auto'], [0.0, 33.34, -15.1, -24.25, -16.7, 0.0], [0.0, 33.31, -15.52, -24.25, -16.7, 0.0]], 'direct box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]]}, ours {'BaseAnimation box.ty': None, 'BaseAnimation box.tx': None, 'direct box.ty': [[1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 15.0, 18.0, 20.0], [1.332, 1.4691, 1.8368, 2.369, 3.0, 3.6126, 4.1044, 4.4315, 4.5499, 4.416, 4.0609, 3.5837, 3.0425, 2.0, 0.812, 0.5], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], ['auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto', 'auto'], [0.0, 14.17, 24.22, 30.18, 31.87, 28.91, 22.26, 12.56, 0.0, -13.74, -22.59, -26.98, -27.83, -24.04, -16.7, 0.0], [0.0, 14.17, 24.22, 30.18, 31.87, 28.91, 22.26, 12.56, 0.0, -13.74, -22.59, -26.98, -27.83, -24.04, -16.7, 0.0]], 'direct box.tx': [[1.0, 20.0], [1.0, 3.0], ['auto', 'auto'], ['auto', 'auto'], [0.0, 0.0], [0.0, 0.0]]}
- query out_ty: Maya (1.332, 1.4692, 1.837, 2.3693, 3, 3.611, 4.1011, 4.4273, 4.5466, 4.416, 4.059, 3.5818, 3.0414, 2.4951, 2, 1.5584, 1.1532, 0.812, 0.581, 0.5), ours (1.332, 1.4691, 1.8368, 2.369, 3, 3.6126, 4.1044, 4.4315, 4.5499, 4.416, 4.0609, 3.5837, 3.0425, 2.5008, 2, 1.5604, 1.1542, 0.812, 0.581, 0.5)
- box.translateY key times: Maya (1, 5, 10, 15, 18, 20), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 18, 20)
- box.translateY key values: Maya (1.332, 3, 4.416, 2, 0.812, 0.5), ours (1.332, 1.4691, 1.8368, 2.369, 3, 3.6126, 4.1044, 4.4315, 4.5499, 4.416, 4.0609, 3.5837, 3.0425, 2, 0.812, 0.5)
- box.translateY in-between values differ on 9 frames (worst frame 14: Maya 2.4951, ours 2.5008)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.visibility tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3631_al_merge_oversampling2: PASS

Merge Layers with Oversampling Rate 2: half-frame keys.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.visibility tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 36_append_polygon: PASS

Mesh Tools > Append to Polygon: polyAppend a face between two border edges of two combined planes.


### 3700_uifix_bridge_cmd_default: PASS

polyBridgeEdge with no flags (the command's own defaults: 1 division) between two planes' facing border edges;
the menu's plain click (Edit Mesh > Bridge, BridgeEdge) uses the option window's 0 divisions instead.


- note: ls -sl: Maya ['polySurface1', 'polySurface1.e[3:4]'], ours ['polySurface1']

### 3701_uifix_nurbs_plane_degrees: PASS

Create > NURBS Primitives > Plane / Square with the option windows' degrees 2, 5 and 7 (nurbsPlane -d, nurbsSquare
-d): CV positions (the nurbs dump) of evenly parameterised degree 2 / 5 / 7 grids and curves.


### 37_split_polysplit: PASS

Multi-Cut basics: polySplit across the front face of a cube, from the middle of e[0] to the middle of e[1].

Issues: #27


### 38_connect: PASS

Edit Mesh > Connect (polyConnectComponents) on two opposite edges of the front face.

Issues: #322, #421


### 39_insert_edge_loop: PASS

Insert Edge Loop (polySplitRing, weight 0.5) on the 4-edge ring around the cube's X axis.

Issues: #321


- note: ls -sl: Maya ['pCube1', 'pCube1.e[14]', 'pCube1.e[16]', 'pCube1.e[18:19]'], ours ['pCube1']

### 400_wf_table: LIMIT

Workflow: model a table. Cube 3x3 top, scale, extrude the 4 bottom corner faces into legs, bevel, smooth preview off,
move up, freeze, center pivot, rename, group.

- table_geoShape: 184 of 184 vertices differ (max 0.02231 cm)
-   vertex 57: Maya (0.62, 3.15, -0.31), ours (0.6, 3.15, -0.3)
-   vertex 41: Maya (0.62, 3.15, 0.3567), ours (0.6, 3.15, 0.3667)
-   vertex 53: Maya (-0.7134, 3.15, -0.31), ours (-0.7333, 3.15, -0.3)
-   vertex 37: Maya (-0.7134, 3.15, 0.3567), ours (-0.7333, 3.15, 0.3667)
-   vertex 54: Maya (-0.62, 3.15, -0.31), ours (-0.6, 3.15, -0.3)
-   vertex 38: Maya (-0.62, 3.15, 0.3567), ours (-0.6, 3.15, 0.3667)
-   vertex 58: Maya (0.7134, 3.15, -0.31), ours (0.7333, 3.15, -0.3)
-   vertex 42: Maya (0.7134, 3.15, 0.3567), ours (0.7333, 3.15, 0.3667)
-   ... 176 more

- note: known limit: polyBevel3 -fraction width base on subdivided / extruded meshes is not fully identified (probes/p58, p62): Maya uses half the shortest edge on a plane or a plain cube (as the kit), shortest edge x (sqrt 2 - 1) on a subdivided cube (3x1x3: 0.1381 x fraction) and 0.7 x half an edge once corner faces are extruded into legs (0.1167, whatever the leg length or object scale); the kit gives 1/6, so every point is 0.02 off

### 401_wf_mug: LIMIT

Workflow: model a mug. Cylinder, inset and push the top cap down for the inside, extrude two side faces twice for a
block handle, bevel the rim edges, soften edges.

- mugShape: 8 of 128 vertices differ (max 0.008038 cm)
-   vertex 125: Maya (0.8717, -0.5, -0.4788), ours (0.8738, -0.5, -0.471)
-   vertex 122: Maya (0.8505, -1, -0.5155), ours (0.8448, -1, -0.5212)
-   vertex 127: Maya (0.8505, -0.5, -0.5155), ours (0.8448, -0.5, -0.5212)
-   vertex 121: Maya (0.8717, -1, -0.4788), ours (0.8738, -1, -0.471)
-   vertex 123: Maya (0.8885, -0.5, -0.5225), ours (0.8865, -0.5, -0.5205)
-   vertex 124: Maya (0.866, -0.4682, -0.5), ours (0.866, -0.471, -0.5)
-   vertex 126: Maya (0.8635, -0.5, -0.4986), ours (0.8626, -0.5, -0.498)
-   vertex 120: Maya (0.8635, -1, -0.4986), ours (0.8626, -1, -0.498)

- note: mugShape: normals not compared (faces don't match)
- note: ls -sl: Maya ['mug', 'mug.e[*]'], ours ['mug', 'mug.f[12]', 'mug.f[24]']
- note: known limit: polyBevel3 -segments 2 on e[48:59] (ids taken before the extrudes): 6 of the 32 new points, at the bevel chain's ends beside the extruded handle (around (0.87, -1..-0.5, -0.5)), differ by up to 0.008; probes/p61: every step before the bevel matches Maya exactly (cylinder, inset, extrudes), so it is Maya's end placement for a 2-segment chain there, not identified

### 402_wf_uv_box: LIMIT

Workflow: UV a box. Automatic projection, sew the top to the front, cut one edge, unfold, layout.

- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.0078, 0.4915), (0.0078, 0.0078), (0.2497, 0.0078), (0.2497, 0.4915)), ours ((0.0164, 0.4914), (0.0164, 0.0164), (0.2539, 0.0163), (0.2539, 0.4915))
-   face 1 UVs: Maya ((0.2497, 0.4915), (0.2497, 0.0078), (0.4915, 0.0078), (0.4915, 0.4915)), ours ((0.2539, 0.4915), (0.2539, 0.0163), (0.4915, 0.0164), (0.4914, 0.4914))
-   face 2 UVs: Maya ((0.5022, 0.4915), (0.5022, 0.0078), (0.744, 0.0078), (0.744, 0.4915)), ours ((0.5077, 0.4953), (0.5077, 0.0203), (0.7452, 0.0203), (0.7452, 0.4953))
-   face 3 UVs: Maya ((0.5022, 0.9837), (0.5022, 0.5), (0.744, 0.5), (0.744, 0.9837)), ours ((0.0171, 0.9844), (0.0171, 0.5093), (0.2547, 0.5093), (0.2547, 0.9844))
-   face 4 UVs: Maya ((0.0078, 0.5), (0.2497, 0.5), (0.2497, 0.7419), (0.0078, 0.7419)), ours ((0.2717, 0.5139), (0.5092, 0.5139), (0.5092, 0.7514), (0.2717, 0.7514))
-   face 5 UVs: Maya ((0.0078, 0.7503), (0.2497, 0.7503), (0.2497, 0.9922), (0.0078, 0.9922)), ours ((0.5278, 0.5124), (0.7653, 0.5124), (0.7653, 0.7499), (0.5278, 0.7499))

- note: ls -sl: Maya ['box', 'box.e[5]'], ours ['box']
- note: known limit: Maya Unfold3D algorithm

### 403_wf_arm_rig: PASS

Workflow: rig a 3-joint arm. Joints, orient xyz/yup, IK RP + pole vector, bind a cylinder (max 2 influences), set
weights with skinPercent, key the IK handle at 1 and 10, sample frame 5.


- note: arm_ik.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: arm_ik.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: arm_ik.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 404_wf_bouncing_ball: PASS

Workflow: bouncing ball. ty keys 1/12/24 with flat tops and linear contact, squash scale keys, tx linear,
cycle and linear infinity, sampled frames.


- note: ball.translateY tangents: Maya flat/flat, ours free/free
- note: ball.translateX tangents: Maya linear/linear, ours vector/vector
- note: ball.scaleY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ball.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: ball.scaleZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 405_wf_camera_move: PASS

Workflow: camera move. Camera aimed at a locator (aim constraint, aim -Z), camera and target keyed, focal length
keyed; world position and rotation sampled.


- note: shotCam.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: shotCam.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: shotCam.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: shotCam_target.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 406_wf_housekeeping: PASS

Workflow: scene housekeeping. Bevelled, moved props; delete history, freeze, rename with #, group, parent a
light-weight locator, put the group in a display layer, make a set of the props.


### 407_wf_duplicate_array: PASS

Workflow: Duplicate Special array. A step moved off-centre, duplicated 10 times with translate 0.5 Y and
rotate 36 Y relative per copy (duplicate -rr + xform -r).


### 408_wf_mirror_geometry: PASS

Workflow: mirror geometry. 2x2x2 cube, -X half deleted, a vertex pulled, Mesh > Mirror across world X with merge.


### 409_wf_combine_separate: PASS

Workflow: combine / separate round trip. Cube, sphere and cylinder moved apart, combined, history deleted,
separated, parts renamed and ungrouped to world.


### 40_merge_vertex: PASS

Edit Mesh > Merge (polyMergeVertex, threshold 1.5) on the two front top vertices of a cube.

Issues: #530


- note: ls -sl: Maya ['pCube1', 'pCube1.vtx[2]'], ours ['pCube1']

### 410_wf_blendshape_face: PASS

Workflow: facial blend shape setup. Sphere head, three targets (smile, blink, jawOpen) with vertex moves, blendShape,
weights keyed over 20 frames, sampled.


### 411_wf_constraint_chain: PASS

Workflow: constraint chain. A keyed driver locator; cube A parent constraint (maintain offset), cube B point
constraint with offset, cube C orient constraint with offset; bake 1-10 (simulation), delete constraints.


- note: boxA.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxA.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxA.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxA.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxA.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxA.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxB.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxB.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxB.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxB.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxB.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxB.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxC.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxC.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxC.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxC.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxC.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: boxC.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: driver.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: driver.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 412_wf_stairs: PASS

Workflow: model stairs. A step cube; the front-top region built by extruding the front face forward and the top
face up four times (localTranslateZ), then center pivot and freeze.


### 413_wf_pillar: PASS

Workflow: model a pillar. Cylinder with 6 rows; the middle side rows scaled in (polyExtrudeFacet localScale),
both caps inset and pushed, top and bottom loops bevelled.


### 414_wf_blade: PASS

Workflow: model a blade. Thin long cube, an edge loop inserted (polySplitRing), tip vertices merged to center,
edge vertices scaled thin.


- note: ls -sl: Maya ['blade', 'blade.vtx[4]'], ours ['blade']

### 415_wf_rock: PASS

Workflow: low-poly rock. Sphere 10x8, a few vertices pushed (move -r), smoothed once, history deleted.


- note: ls -sl: Maya ['rock', 'rock.f[0:299]'], ours ['rock']

### 416_wf_uv_cylinder: LIMIT

Workflow: UV a cylinder. Cylindrical projection on the sides, planar on the caps, unfold, layout.

- canShape: UVs differ on 26 of 26 faces
-   face 0 UVs: Maya ((0.8269, 0.0083), (0.9088, 0.0081), (0.9095, 0.2454), (0.8276, 0.2457)), ours ((0.8197, 0.0185), (0.8993, 0.0184), (0.8981, 0.2495), (0.8185, 0.2504))
-   face 1 UVs: Maya ((0.9088, 0.0081), (0.9907, 0.0078), (0.9914, 0.2452), (0.9095, 0.2454)), ours ((0.8993, 0.0184), (0.9789, 0.019), (0.9778, 0.2479), (0.8981, 0.2495))
-   face 2 UVs: Maya ((0.0078, 0.0109), (0.0897, 0.0106), (0.0905, 0.248), (0.0086, 0.2482)), ours ((0.0156, 0.0227), (0.0962, 0.0186), (0.1019, 0.2492), (0.0222, 0.2507))
-   face 3 UVs: Maya ((0.0897, 0.0106), (0.1716, 0.0104), (0.1724, 0.2477), (0.0905, 0.248)), ours ((0.0962, 0.0186), (0.1773, 0.0165), (0.1815, 0.2483), (0.1019, 0.2492))
-   face 4 UVs: Maya ((0.1716, 0.0104), (0.2535, 0.0101), (0.2543, 0.2475), (0.1724, 0.2477)), ours ((0.1773, 0.0165), (0.2585, 0.0156), (0.261, 0.2479), (0.1815, 0.2483))
-   face 5 UVs: Maya ((0.2535, 0.0101), (0.3354, 0.0099), (0.3362, 0.2472), (0.2543, 0.2475)), ours ((0.2585, 0.0156), (0.3396, 0.0156), (0.3406, 0.248), (0.261, 0.2479))
-   face 6 UVs: Maya ((0.3354, 0.0099), (0.4173, 0.0096), (0.4181, 0.247), (0.3362, 0.2472)), ours ((0.3396, 0.0156), (0.4204, 0.0162), (0.4203, 0.2486), (0.3406, 0.248))
-   face 7 UVs: Maya ((0.4173, 0.0096), (0.4993, 0.0094), (0.5, 0.2467), (0.4181, 0.247)), ours ((0.4204, 0.0162), (0.5008, 0.0169), (0.5, 0.2493), (0.4203, 0.2486))
-   ... 18 more

- note: ls -sl: Maya ['can', 'can.f[24:25]'], ours ['can']
- note: known limit: Maya Unfold3D algorithm

### 417_wf_leg_ik_sc: PASS

Workflow: rig a leg with a single-chain IK. Hip/knee/ankle, IK SC, bind a box column, key the foot handle, sample.


- note: leg_ik.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: leg_ik.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 418_wf_retime: PASS

Workflow: block and retime. tx/ry keys on 1/10/20, a breakdown at 15, keys scaled to 1-40 (scaleKey), shifted
+5 (keyframe -tc relative), sampled.


- note: mover.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: mover.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 419_wf_squash_driven: PASS

Workflow: squash driven by height. Ball ty keyed, scaleY / scaleX driven keys from translateY (setDrivenKeyframe).


- note: ball.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 41_merge_to_center: PASS

Merge the 4 top vertices of a cube to their center (polyMergeVertex with a large threshold).

Issues: #530


- note: ls -sl: Maya ['pCube1', 'pCube1.vtx[2]'], ours ['pCube1']

### 420_wf_turntable: PASS

Workflow: turntable. A model grouped (pivot at origin), group rotateY keyed 0 -> 360 over 1-100 with linear
tangents, cycle infinity, camera parented to the group's opposite (counter-rotation sample).


- note: turntable_grp.rotateY tangents: Maya linear/linear, ours vector/vector

### 421_wf_cleanup_names: PASS

Workflow: tidy an imported-style scene. Nested groups with default names, search/replace pCube -> crate, ungroup the
inner group, center pivots, freeze, delete an empty group.


- note: mel:searchReplaceNames is not in the kit's cmds shim: run through the harness stand-in allset.search_replace_names (Modify > Search and Replace Names)

### 422_wf_mirror_rig: PASS

Workflow: mirror an arm rig. Left arm chain (L_ prefix), mirrorJoint across YZ with behavior and L_ -> R_,
IK RP on both sides, both handles moved, joint positions sampled.


- note: mirrorJoint is not in the kit's cmds shim: run through the harness stand-in allset.mirror_joints (Skeleton > Mirror Joints)

### 423_wf_lattice_bake: PASS

Workflow: shape with a lattice then bake. Cylinder, lattice 2x4x2, top lattice points scaled and moved, then the
history is deleted (the shape keeps the deformation).


### 424_wf_bend_bake: PASS

Workflow: bent plank. Long subdivided cube, nonlinear bend (curvature 90), deformer moved, history deleted.


### 425_wf_cluster_anim: PASS

Workflow: animate a few vertices with a cluster. Cylinder top ring clustered, cluster handle keyed (translate and
scale), sampled at frame 5.


- note: top_clHandle.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: top_clHandle.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 426_wf_handle_extrude_curve: PASS

Workflow: mug handle by extrude along a curve. Cylinder, one side face extruded along an arc curve
(polyExtrudeFacet -inputCurve, 6 divisions, taper 0.6).


- note: ls -sl: Maya ['handle_crv', 'mug.f[12]'], ours ['handle_crv', 'mug']

### 427_wf_door_boolean: PASS

Workflow: wall with a door opening. Wall cube minus a door cube (polyCBoolOp difference), history deleted,
renamed.


### 428_wf_uv_combined_layout: LIMIT

Workflow: shared UV layout of a set. Cube and cylinder with planar / auto UVs, combined, one u3dLayout for both.

- set_geoShape: UVs differ on 16 of 16 faces
-   face 0 UVs: Maya ((0.261, 0.0078), (0.5017, 0.0078), (0.5017, 0.2486), (0.261, 0.2486)), ours ((0.2594, 0.0156), (0.4876, 0.0156), (0.4876, 0.2438), (0.2594, 0.2438))
-   face 1 UVs: Maya ((0.0078, 0.5068), (0.2486, 0.5068), (0.2486, 0.7476), (0.0078, 0.7476)), ours ((0.2594, 0.2594), (0.4876, 0.2594), (0.4876, 0.4876), (0.2594, 0.4876))
-   face 2 UVs: Maya ((0.0078, 0.0078), (0.2486, 0.0078), (0.2486, 0.2486), (0.0078, 0.2486)), ours ((0.0156, 0.5032), (0.2438, 0.5032), (0.2438, 0.7314), (0.0156, 0.7314))
-   face 3 UVs: Maya ((0.261, 0.5068), (0.5017, 0.5068), (0.5017, 0.7476), (0.261, 0.7476)), ours ((0.2594, 0.5032), (0.4876, 0.5032), (0.4876, 0.7314), (0.2594, 0.7314))
-   face 4 UVs: Maya ((0.0078, 0.2573), (0.2486, 0.2573), (0.2486, 0.4981), (0.0078, 0.4981)), ours ((0.0156, 0.0156), (0.2438, 0.0156), (0.2438, 0.2438), (0.0156, 0.2438))
-   face 5 UVs: Maya ((0.261, 0.2573), (0.5017, 0.2573), (0.5017, 0.4981), (0.261, 0.4981)), ours ((0.5032, 0.0156), (0.7314, 0.0156), (0.7314, 0.2438), (0.5032, 0.2438))
-   face 6 UVs: Maya ((0.8789, 0.9922), (0.7903, 0.9922), (0.7903, 0.7417), (0.8789, 0.7417)), ours ((0.9148, 0.253), (0.8309, 0.253), (0.8309, 0.0156), (0.9148, 0.0156))
-   face 7 UVs: Maya ((0.7903, 0.9922), (0.7018, 0.9922), (0.7018, 0.7417), (0.7903, 0.7417)), ours ((0.8309, 0.253), (0.747, 0.253), (0.747, 0.0156), (0.8309, 0.0156))
-   ... 8 more

- note: known limit: Maya Unfold3D algorithm

### 429_wf_parent_hierarchy_anim: PASS

Workflow: a simple mechanism. Base / arm / hand groups parented, pivots moved to joints, rotateZ keyed on arm and
hand, world matrix of the hand sampled.


- note: arm.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: hand.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 42_collapse_edge: PASS

Edit Mesh > Collapse on one top edge of a cube (polyCollapseEdge).


### 43_collapse_facet: PASS

Collapse on the top face of a cube (polyCollapseFacet): the face becomes one vertex.


### 440_mn_cleanup_winged: PASS

Mesh > Cleanup basics (polyClean): a 3x3 plane's middle edges deleted without their vertices, then polyClean
removes the winged vertices / stray edges.


- note: ls -sl: Maya ['pl', 'pl.e[4]'], ours ['pl']

### 441_mn_fill_hole_two: PASS

Mesh > Fill Hole on a sphere with two separate holes (top cap faces and one side face deleted).


- note: ls -sl: Maya ['s', 's.e[10]', 's.e[18]', 's.e[32:39]', 's.e[50:51]'], ours ['s']

### 442_mn_mirror_y_nomerge: PASS

Mesh > Mirror across world Y, no merge (mergeMode 0), on a cube moved up 1.


### 443_mn_mirror_bbox_z: PASS

Mesh > Mirror across the object's bounding box -Z side (mirrorAxis 0 = bounding box, axis Z, direction negative).


### 444_mn_remesh_counts: LIMIT

Mesh > Remesh (polyRemesh, defaults) on a cube: face count range and bounding box only.

- cShape: same faces, different face ids (96 of 96 faces; Maya->ours 0->94, 1->27, 2->91, 3->24, 4->88, 5->21, 6->85, 7->68, 8->83, 9->65, 10->80, 11->62, 12->48, 13->76, 14->43, 15->73, 16)
- cShape: same edges, different edge ids (144 of 144 edges)

- note: known limit: counts, bounding box and the triangles themselves now match Maya (edges over maxEdgeLength 1 split in two until none is longer, probes/p56); only the face / edge numbering differs: Maya's remesher numbers its split points and triangles in its own internal traversal (diagonal midpoints first, then cube-edge midpoints, faces interleaved across the cube's sides), which Blender's bmesh subdivide can't reproduce

### 445_mn_retopo_counts: LIMIT

Mesh > Retopologize (polyRetopo, targetFaceCount 200) on a sphere: face count within 50% of the target.

- query out_bbox: Maya (-0.9841, -0.9822, -0.9799, 0.9621, 0.9764, 0.9829), ours (-0.9861, -0.9957, -0.996, 0.9909, 0.9951, 0.9846)
- sShape vertices: Maya 185, ours 205
- sShape edges: Maya 366, ours 406
- sShape faces: Maya 183, ours 203

- note: known limit: Maya's Retopologize solver is not public; the kit runs Blender's QuadriFlow (command_line/cmds_poly_ops3.py _retopo): both land in the scenario's own 100-300 range (Maya 183 faces, kit 203; out_in_range matches) but the exact counts and the field-aligned vertex positions (bbox) are each solver's own

### 446_mn_harden_sphere: PASS

Mesh Display > Harden Edge (polySoftEdge -a 0) on a sphere: per face-corner normals.


- note: ls -sl: Maya ['s', 's.e[*]'], ours ['s']

### 447_mn_soften_angle30: PASS

Mesh Display > Soften/Harden Edges with angle 30 (polySoftEdge -a 30) on a 12-sided cylinder: normals.


- note: ls -sl: Maya ['c', 'c.e[*]'], ours ['c']

### 448_mn_conform: PASS

Mesh Display > Conform (polyNormal -nm 2) after one cube face was reversed: face vertex order and normals.


- note: ls -sl: Maya ['c', 'c.f[1]'], ours ['c']

### 449_mn_reverse_faces: PASS

Mesh Display > Reverse on two selected faces of a cube (polyNormal -nm 0): face vertex order and normals.


- note: ls -sl: Maya ['c', 'c.f[0]', 'c.f[4]'], ours ['c']

### 44_delete_edge: PASS

Delete Edge/Vertex on the middle edge of a 2x1 plane (polyDelEdge -cv 1): one quad left.


### 450_mn_edge_flow: PASS

Edit Mesh > Edit Edge Flow (polyEditEdgeFlow, adjustEdgeFlow 1) on the middle loop of a 6-row sphere.


- note: ls -sl: Maya ['c', 'c.e[8:15]'], ours ['c']

### 451_mn_merge_two_center: PASS

Target-weld alternative: polyMergeVertex -am 1 of two non-adjacent vertices (merge at their center).


- note: ls -sl: Maya ['p', 'p.vtx[0]'], ours ['p']

### 452_mn_target_weld_snap: PASS

Target-weld alternative: vertex snapped onto its target (move -a), then polyMergeVertex -d 0.0001.


- note: ls -sl: Maya ['p', 'p.vtx[1]'], ours ['p']

### 453_mn_merge_d0_coincident: LIMIT

Edit Mesh > Merge with threshold 0 on a combined pair of touching cubes: only coincident vertices merge.

- query out_counts: Maya {'vertex': 12, 'face': 12}, ours {'vertex': 12, 'face': 11}
- polySurfaceShape1 faces: Maya 12, ours 11

- note: ls -sl: Maya ['polySurface1', 'polySurface1.vtx[0:11]'], ours ['polySurface1']
- note: known limit: BMesh can't hold duplicate faces

### 454_mn_bevel_segments3: PASS

Edit Mesh > Bevel options: segments 3 (fraction 0.5 default) on one cube edge.


### 455_mn_bevel_chamfer_off: LIMIT

Edit Mesh > Bevel options: chamfer off, segments 3, on the 4 top edges of a cube.

- cShape: same faces, different face ids (20 of 22 faces; Maya->ours 1->5, 2->6, 3->7, 4->8, 5->17, 6->18, 7->19, 8->20, 9->21, 10->12, 12->9, 13->10, 14->1, 15->2, 16->3, 17->4, 18->13, 19)
- cShape: same edges, different edge ids (40 of 44 edges)

- note: known limit: chamfer-off bevel strip order

### 456_mn_bevel_fraction03: PASS

Edit Mesh > Bevel options: fraction 0.3 on the whole cube (all edges), segments 1.


### 457_mn_bevel_mitering: PASS

Edit Mesh > Bevel options: mitering Uniform (1) and Patch (2) on the three edges at a cube corner, segments 2.


### 458_mn_extrude_local_translate: PASS

Edit Mesh > Extrude options: local translate Z 1 and local scale 0.5 on a sphere's two faces (kept together).


### 459_mn_extrude_divisions3: PASS

Edit Mesh > Extrude options: divisions 3, thickness 1.5 (translate Y world) on a cube's top face.


### 45_delete_vertex: PASS

Delete Edge/Vertex: polyDelEdge without cleaning vertices on the middle edge of a 2x1 plane, then polyDelVertex on the two left-over valence-2 vertices.


### 460_mn_extrude_separate_faces: PASS

Edit Mesh > Extrude options: keep faces together off, on the top and front faces of a cube (localTranslateZ 0.5).


### 461_mn_bridge_offset_curve: PASS

Edit Mesh > Bridge options: curve type Blend (1), divisions 5, between two offset planes' facing edges.


- note: ls -sl: Maya ['polySurface1', 'polySurface1.e[3:4]'], ours ['polySurface1']

### 462_mn_bridge_twist_taper: PASS

Edit Mesh > Bridge options: divisions 4, taper 0.5, twist 0, between two combined planes (linear path).


- note: ls -sl: Maya ['polySurface1', 'polySurface1.e[5:7]', 'polySurface1.e[9]'], ours ['polySurface1']

### 463_mn_smooth_div2: PASS

Mesh > Smooth options: divisions 2 (exponential) on a cube.


### 464_mn_smooth_linear: PASS

Mesh > Smooth options: Linear (method 1), divisions 1, on a cube.


- note: ls -sl: Maya ['c', 'c.f[0:23]'], ours ['c']

### 465_mn_smooth_keep_border_off: PASS

Mesh > Smooth options: keep border off, divisions 1, on a 2x2 plane.


- note: ls -sl: Maya ['p', 'p.f[0:15]'], ours ['p']

### 466_mn_instance_to_object: PASS

Modify > Convert > Instance to Object (ConvertInstanceToObject) on an instanced, moved cube; the original's mesh
is then edited and the converted copy must not follow.


- note: mel:ConvertInstanceToObject is not in the kit's cmds shim: run through the harness stand-in allset.instance_to_object (Modify > Convert > Instance to Object)

### 467_mn_smooth_preview_to_poly: PASS

Modify > Convert > Smooth Mesh Preview to Polygons on a cube with smooth preview on (3 key, level 2 default).


- note: mel:performSmoothMeshPreviewToPolygon is not in the kit's cmds shim: run through the harness stand-in allset.smooth_to_polygons (Modify > Convert > Smooth Mesh Preview to Polygons)
- note: ls -sl: Maya ['c', 'c.f[0:95]'], ours ['c']

### 468_mn_mirror_skin_weights: PASS

Skin > Mirror Skin Weights (copySkinWeights -mirrorMode YZ, closest point / closest joint) after the +X half was
painted onto the right joint.


### 469_mn_normalize_weights: PASS

Skin > Normalize Weights: normalization off, two influences set to 0.6 / 0.6, then
skinCluster -e -forceNormalizeWeights.


### 46_add_divisions: PASS

Edit Mesh > Add Divisions on the top face (polySubdivideFacet default: exponential, 1 level, quads).


- note: ls -sl: Maya ['pCube1', 'pCube1.f[1]', 'pCube1.f[6:8]'], ours ['pCube1']

### 470_mn_prune_weights: PASS

Skin > Prune Small Weights (skinPercent -pruneWeights 0.2) on a plane bound to three joints.


### 471_mn_wrap: PASS

Deform > Wrap (CreateWrap, default options): a 4x4 plane wrapped to a 1x1 plane above it; the driver's vertex
moved: deformed positions.


- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 472_mn_wire: PASS

Deform > Wire (wire -w curve, dropoff distance 2) on a subdivided plane; the curve's middle CVs moved up.


### 473_mn_sculpt: LIMIT

Deform > Sculpt (sculpt, defaults) on a sphere; the sculpt sphere moved into the mesh: deformed positions.

- query out_bbox: Maya (-1, -2, -2, 2.8, 2, 2), ours (-1.2, -1.835, -1.8369, 2.8, 1.835, 1.8369)
- sShape: 85 of 86 vertices differ (max 4 cm)
-   vertex 41: Maya (2.8, 0, 0), ours (-1.2, 1.109e-23, -1.47e-16)
-   vertex 29: Maya (1.8844, -1.6805, 0), ours (-1.1402, -0.4723, -3.566e-08)
-   vertex 53: Maya (1.8844, 1.6805, 0), ours (-1.1402, 0.4723, 3.566e-08)
-   vertex 40: Maya (1.5428, 0, -1.857), ours (-1.0917, 4.758e-08, -0.6303)
-   vertex 42: Maya (1.5428, 0, 1.857), ours (-1.0917, -4.758e-08, 0.6303)
-   vertex 30: Maya (1.3156, -1.2328, 1.4881), ours (-1.0331, -0.4941, 0.5964)
-   vertex 52: Maya (1.3156, 1.2328, -1.4881), ours (-1.0331, 0.4941, -0.5964)
-   vertex 28: Maya (1.3156, -1.2328, -1.4881), ours (-1.0331, -0.4941, -0.5964)
-   ... 77 more

- note: known limit: Maya's Sculpt (stretch) mapping is not identified (probes/p54, p60, a62, a63): with the default sculptor (radius 1, maxDisplacement 1) moved 0.3-5 cm every one of the 86 sphere points lands at exactly radius + maxDisplacement from the sculptor centre, even points 3.5 cm outside it; the y/z ratio of each point is kept but its x part follows no ray / sphere-intersection model tested; a sculptor scaled 0.5 moves nothing at its centre and only x components when moved. The kit keeps its documented stretch / flip / project model (command default maximumDisplacement now 1 like Maya)

### 474_mn_bake_sample_by2: PASS

Key > Bake Simulation variant: sampleBy 2 over 1-11 of a point-constrained cube; constraint deleted.


- note: locator1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 475_mn_bake_preserve_outside: PASS

Key > Bake Simulation variant: bake 5-10 of a keyed cube with preserveOutsideKeys on (keys at 1 and 20 kept).


- note: pCube1.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 476_mn_bake_sparse: PASS

Key > Bake Simulation variant: sparseAnimCurveBake on a constrained cube whose tz never changes (no tz curve keys
beyond the first / static removed).


- note: locator1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: pCube1.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 477_mn_bake_ik_joints: PASS

Key > Bake Simulation of an IK-driven chain's joint rotations (1-10), then the IK handle deleted.


### 478_mn_mirror_skin_xy: PASS

Skin > Mirror Skin Weights across XY (mirrorMode XY) on a plane along Z bound to front / back joints.


### 479_mn_fill_hole_triangulate: PASS

Mesh > Fill Hole then Mesh > Triangulate of only the new face (a 12-sided cylinder without its top cap).


- note: ls -sl: Maya ['c', 'c.f[13:22]'], ours ['c']

### 47_add_divisions_linear: PASS

Add Divisions linear: polySubdivideFacet -sbm 1 -duv 2 -dvv 3 on the top face.


- note: ls -sl: Maya ['pCube1', 'pCube1.f[1]', 'pCube1.f[6:10]'], ours ['pCube1']

### 48_poke: PASS

Edit Mesh > Poke Face on the top face (polyPoke, default).


- note: ls -sl: Maya ['pCube1', 'pCube1.f[1]', 'pCube1.f[6:8]'], ours ['pCube1']

### 49_wedge: PASS

Edit Mesh > Wedge: the top face around its back edge e[2], 90 degrees, 4 divisions.


- note: ls -sl: Maya ['pCube1', 'pCube1.f[1]'], ours ['pCube1']

### 500_ht_file_texture: PASS

Hypershade: Create > 2D Textures > File (shadingNode -asTexture -isColorManaged file); fileTextureName set; names,
colorSpace and other defaults.

Issues: #25, #122


### 501_ht_place2d_defaults: PASS

Hypershade: place2dTexture (shadingNode -asUtility) default attribute values.

Issues: #25, #122


### 502_ht_place2d_connect_file: PASS

Hypershade: file texture + place2dTexture wired like Create > File (coverage, translateFrame, ..., uv / uvFilterSize);
listConnections results, repeatUV edit.

Issues: #25, #122


### 503_ht_checker: PASS

Hypershade: Create > 2D Textures > Checker; color1 / color2 / contrast defaults, edit, connected to a lambert color.

Issues: #25, #122


### 504_ht_ramp: PASS

Hypershade: ramp texture defaults (type, interpolation) and two colour entries set by script.

Issues: #25, #122


### 505_ht_noise: PASS

Hypershade: noise texture default attributes.

Issues: #25, #122


### 506_ht_bump2d: PASS

Hypershade: bump2d utility (file.outAlpha -> bump2d.bumpValue -> blinn.normalCamera); defaults and connections.

Issues: #25, #122


### 507_ht_multiply_divide: PASS

Utility multiplyDivide: input1 (2, 3, 4) * input2 (5, 6, 0.5); default operation, output.

Issues: #122


### 508_ht_multiply_divide_ops: PASS

Utility multiplyDivide operations 0 (none), 1 (multiply), 2 (divide), 3 (power): output for each.

Issues: #122


### 509_ht_plus_minus_average: PASS

Utility plusMinusAverage: input1D[0..2] and input3D[0..1] with sum / subtract / average.

Issues: #122


### 50_chip_off: PASS

Edit Mesh > Chip Off on the top face (polyChipOff -dup 0) moved up 0.5.


- note: ls -sl: Maya ['pCube1', 'pCube1.f[1]'], ours ['pCube1']

### 510_ht_reverse: PASS

Utility reverse: input (0.2, 0.5, 1) -> output 1 - input.

Issues: #122


### 511_ht_condition: PASS

Utility condition: firstTerm 3 vs secondTerm 5 for operations 0-5 (==, !=, >, >=, <, <=); outColor true/false.

Issues: #122


### 512_ht_blend_colors: PASS

Utility blendColors: color1 red, color2 blue, blender 0.25 -> output (color1 * b + color2 * (1 - b)); defaults.

Issues: #122


### 513_ht_clamp: PASS

Utility clamp: min (0, 0, 0), max (1, 2, 3), input (-1, 1.5, 9) -> output.

Issues: #122


### 514_ht_remap_value: PASS

Utility remapValue: default ramp (linear 0..1), input 5 in [0, 10] to [2, 4]; then a mid point at 0.5 -> 0.2.

Issues: #122


### 515_ht_md_drives_transform: PASS

Node graph drives transforms: cube1.translateX -> multiplyDivide (x 2) -> cube2.translateY; reverse drives cube3
scale; evaluated channels.

Issues: #122


### 516_ht_node_names_ls: PASS

Hypershade naming: two of each texture / utility (checker, ramp, multiplyDivide, condition), ls -textures, ls -type,
nodeType.

Issues: #25, #122


### 517_ht_file_to_lambert: PASS

Hypershade: lambert assigned to a cube, file texture outColor -> lambert.color; disconnect and reconnect;
listConnections -plugs.

Issues: #25, #122


### 518_ht_set_range: PASS

Utility setRange: value (5, 0.5, 20), oldMin 0, oldMax 10, min 0, max 1 -> outValue.

Issues: #122


### 519_ht_condition_drives_vis: PASS

Node graph: condition (cube.translateY > 1) drives a second cube's visibility through outColorR; keyed ty, sampled.

Issues: #122


- note: ctrl.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 51_duplicate_face: PASS

Edit Mesh > Duplicate (Duplicate Face) on the top face: polyChipOff -dup 1 then polySeparate, as the menu does.


### 520_rs_render_globals: PASS

Render Settings defaults on a new scene: defaultRenderGlobals startFrame / endFrame / byFrameStep / animation /
imageFormat / extensionPadding / outFormatControl / putFrameBeforeExt / periodInExt.

Issues: #101, #123


### 521_rs_resolution: PASS

Render Settings defaults on a new scene: defaultResolution width / height / deviceAspectRatio / pixelAspect /
lockDeviceAspectRatio / dotsPerInch.

Issues: #101, #345


### 522_rs_current_renderer: PASS

Render Settings: current renderer (defaultRenderGlobals.currentRenderer) and the image file prefix of a new scene.
mayapy without the Arnold plug-in reports mayaSoftware (the GUI default with Arnold loaded is arnold).

Issues: #101, #123


### 523_rs_set_resolution: PASS

Render Settings: setAttr defaultResolution width 1920 / height 1080 (setAttr only: deviceAspectRatio is not
recomputed); camera filmFit unaffected.

Issues: #101, #345, #533


### 524_rs_frame_range: PASS

Render Settings: animation on, start 10 / end 50 / by frame 2; playbackOptions stay at the scene range.

Issues: #101


### 525_rs_image_format: PASS

Render Settings: image format PNG (32) then JPEG (8), and the imfPluginKey string.

Issues: #101


### 52_extract: PASS

Edit Mesh > Extract: polyChipOff -dup 0 on two faces, then polySeparate; names of the parts.


### 530_dp_hide_show: PASS

Display > Hide > Hide Selection (hide) then Display > Show > Show Selection (showHidden) on one of two cubes.

Issues: #322, #223


### 531_dp_show_hidden_all: PASS

Display > Hide on a group child and a cube, then Show > All (showHidden -all); a hidden child of a group stays
under the group.

Issues: #322, #223


### 532_dp_hide_group: PASS

Display > Hide on a group: only the group's visibility goes off (children keep visibility 1); ls -visible.

Issues: #223


### 533_dp_isolate_by_visibility: PASS

Isolate-style: four cubes, hide everything except the selection (cmds.hide on ls -assemblies minus selection).


### 534_dp_template: PASS

Display > Object Display > Template / Untemplate (toggle -template -state) on a cube; template attribute.


### 535_dp_override_reference: PASS

Attribute Editor > Display > Drawing Overrides: overrideEnabled on, overrideDisplayType 2 (Reference), then
1 (Template); defaults first.


### 536_dp_override_color: PASS

Drawing Overrides colour: overrideColor index 13 (red), then RGB mode with overrideColorRGB (0.2, 0.6, 1).


### 537_dp_override_shape: PASS

Drawing overrides on a joint chain's root and on a curve shape (overrideEnabled + overrideColor 17 on the shape),
values read back from transform and shape.


### 538_dp_display_smoothness: PASS

Display > Polygons smooth preview (displaySmoothness -polygonObject 3 / 1) and the shape's displaySmoothMesh /
smoothLevel values.


### 539_dp_smooth_level: PASS

Smooth Mesh Preview levels: displaySmoothness -po 3, then smoothLevel 3 on the shape (Page Up); the shape's
polySmooth-free counts stay those of the cage.


### 53_mirror_half: PASS

Mesh > Mirror on a half model: cube with its -X face deleted, moved +0.5 X, mirrored across world X (merge border).


### 540_dp_poly_options_normals: PASS

Display > Polygons > Face Normals (polyOptions -displayNormal true -facet) and Backface Culling
(polyOptions -backCulling); shape attributes read back.


### 541_dp_poly_options_query: PASS

polyOptions -sizeNormal 2.5 and -displayBorder; query (-q -sizeNormal / -displayBorder) and shape attributes.


### 545_ol_reorder_front: PASS

Outliner order: group of three cubes, reorder -front on the last child; listRelatives -children order.


### 546_ol_reorder_back: PASS

Outliner order: reorder -back on the first child of a group of four.


### 547_ol_reorder_relative: PASS

Outliner order: reorder -relative 2 then -relative -1 (moves past the end clamp).


### 548_ol_ls_dag_after_reorder: PASS

ls -dag / ls -assemblies order after reordering world-level objects (reorder -front at the world level).


### 549_ol_parent_add_instance: PASS

parent -add: a cube's transform added under a second group as an instance (two DAG paths); listRelatives
-allParents, ls -long.


- note: ls -sl: Maya ['g2|box'], ours ['box']

### 54_circularize: PASS

Mesh Tools > Circularize on the 4 middle faces of a 4x4 plane (polyCircularize defaults).

Issues: #465, #321


- note: ls -sl: Maya ['pPlane1', 'pPlane1.vtx[6:8]', 'pPlane1.vtx[11:13]', 'pPlane1.vtx[16:18]'], ours ['pPlane1']

### 550_ol_parent_shape: PASS

parent -relative -shape: the mesh shape of cube A moved under locator-free transform B (B moved); A keeps no shape.


- note: ls -sl: Maya ['boxAShape'], ours ['holder', 'boxAShape']

### 551_ol_all_descendents_order: PASS

listRelatives -allDescendents order on a three-level hierarchy (Maya lists deepest / last first), with and
without -type transform.


### 552_ol_all_descendents_shapes: PASS

listRelatives -allDescendents on a group of two cubes: shapes included; -type mesh; -fullPath.


### 553_ol_parent_world_order: PASS

Unparent (parent -world) puts the object at the end of the world list; group goes where its first member was.


### 554_ol_reorder_multi: PASS

reorder -front on two children at once (their relative order is kept).


### 55_triangulate: PASS

Mesh > Triangulate a cube (polyTriangulate).


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:11]'], ours ['pCube1']

### 560_ge_euler_filter: PASS

Graph Editor > Curves > Euler Filter (filterCurve, default euler): rotateX keyed 0, 170, -170, -10 (a 340 deg
flip) is unrolled.

Issues: #192, #110


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 561_ge_euler_filter_xyz: PASS

Euler Filter on rotateX/Y/Z together (filterCurve on the object: its three rotate curves): a 180-degree jump in Y with X/Z flips.

Issues: #192, #110


- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 562_ge_simplify: PASS

Graph Editor > Curves > Simplify Curve (filterCurve -filter simplify -timeTolerance 0.05): a dense linear-ish
curve (keys every frame on a straight line with one bump) loses its redundant keys.

Issues: #192


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 563_ge_keyframe_move_over: PASS

keyframe -edit -option over: the key at 5 moved by +5 onto the key at 10: Maya keeps
both keys (one at 10 - 1.7e-7), nothing is replaced.

Issues: #192


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 564_ge_keyframe_move_option: PASS

keyframe -edit -option move: moving the key at 5 by +3 (to 8, between 5 and 10) keeps the other keys.

Issues: #192


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 565_ge_set_key_insert: PASS

Key > Set Key with -insert (setKeyframe -insert) at frame 7 keeps the curve's value; then key count and values.

Issues: #192


- note: box.translateY tangents: Maya fixed/fixed, ours free/free

### 566_ge_snap_key_time: PASS

Graph Editor > Keys > Snap (snapKey -timeMultiple 1): keys at 2.4, 5.6, 8.5 snap to whole frames.

Issues: #192


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 567_ge_snap_key_value: PASS

snapKey -valueMultiple 0.5 -timeMultiple 2: values and times snapped.

Issues: #192


- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 568_ge_value_relative_multi: PASS

keyframe -edit -relative -valueChange 2 on keys 2-3 (index range) of four keys; others unchanged.

Issues: #192


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 569_ge_value_absolute_multi: PASS

keyframe -edit -absolute -valueChange 5 on the keys in time range 3-8, and -relative -timeChange 2 on all keys.

Issues: #192


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 56_quadrangulate: PASS

Mesh > Quadrangulate a triangulated 2x2 plane (polyQuad, angle 30).


- note: ls -sl: Maya ['pPlane1', 'pPlane1.f[0:3]'], ours ['pPlane1']

### 570_ge_infinity_linear: PASS

Curves > Pre/Post Infinity linear with spline keys: the end tangents extend the curve; sampled outside the range.

Issues: #192


- note: box.translateX tangents: Maya spline/spline, ours auto/auto

### 571_ge_infinity_cycle_offset: PASS

Post Infinity cycle with offset (cycleRelative) and Pre Infinity oscillate; linear tangents; sampled.

Issues: #192


- note: box.translateY tangents: Maya linear/linear, ours vector/vector

### 572_ge_infinity_constant_flat: PASS

Pre/Post Infinity constant (default) with flat tangents vs spline: values before / after the range.

Issues: #192


- note: box.translateZ tangents: Maya flat/flat, ours free/free

### 573_ge_cut_key_range: PASS

Graph Editor > Edit > Delete (cutKey -clear -time 4:8) on translateX and rotateY; remaining keys.

Issues: #192


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 575_df_delta_mush: PASS

Deform > Delta Mush (deltaMush, defaults) after a cluster that lifts one corner of a subdivided plane: deformed
positions (the mush smooths the deformation, not the rest shape).

Issues: #112


### 576_df_delta_mush_iter: PASS

deltaMush -smoothingIterations 20 -smoothingStep 0.8 on a bent cylinder (nonLinear bend 60 deg under it).

Issues: #112


### 577_df_tension: PASS

Deform > Tension (tension, defaults) on a plane stretched by a cluster: positions and default attributes.

Issues: #112


### 578_df_shrink_wrap: PASS

Deform > Shrink Wrap (CreateShrinkWrap, default options): a 6x6 plane above a sphere wrapped onto it.

Issues: #112


### 579_df_proximity_wrap: LIMIT

Deform > Proximity Wrap (proximityWrap + -addDrivers): a dense plane driven by a 1x1 plane whose corner moves.

Issues: #112

- drivenShape: 25 of 25 vertices differ (max 0.09023 cm)
-   vertex 14: Maya (1.0831, 0.5118, 0.0072), ours (1, 0.4773, 1.414e-08)
-   vertex 9: Maya (1.0659, 0.2877, 0.5057), ours (1, 0.2554, 0.5)
-   vertex 19: Maya (1.0659, 0.7216, -0.4943), ours (1, 0.6991, -0.5)
-   vertex 13: Maya (0.5633, 0.3899, 0.0055), ours (0.5, 0.3636, 3.39e-08)
-   vertex 8: Maya (0.5502, 0.2192, 0.5043), ours (0.5, 0.189, 0.5)
-   vertex 18: Maya (0.5502, 0.5498, -0.4957), ours (0.5, 0.5382, -0.5)
-   vertex 12: Maya (0.0435, 0.2681, 0.0038), ours (0, 0.25, 1.887e-08)
-   vertex 7: Maya (0.0345, 0.1507, 0.503), ours (-6.448e-09, 0.1364, 0.5)
-   ... 17 more

- note: known limit: Maya's proximityWrap surface mode (wrapMode 1, the default) is its own binding: driven points take the bent driver's rotation and leave its surface (vertex 14 x 1.083, z 0.007). probes/p59: wrapMode 0 (offset) / 2 (snap) give the Blender Surface Deform result the kit uses (vertex 14 (1, 0.477, 0)), and maxDrivers, falloffScale, smoothInfluences don't change the surface result here, so it isn't a falloff setting

### 57_reduce: LIMIT

Mesh > Reduce a 20x20 sphere to 50 percent (polyReduce defaults): counts and bounding box only.

- query out_counts: Maya {'vertex': 191, 'face': 255}, ours {'vertex': 191, 'face': 293}
- pSphereShape1 edges: Maya 444, ours 482
- pSphereShape1 faces: Maya 255, ours 293

- note: pSphereShape1: same counts and bounding box, other vertex positions (points not compared)
- note: known limit: polyReduce face count = Maya quadric tie-break order: vertex counts match, but a rigid rotation of the same sphere changes Maya's own face count (probes/p51: 255 -> 265 / 250 / 260 / 262; 1e-4 jitter 272 / 277 / 251), so which equal-cost edges collapse first is decided by float rounding inside Maya

### 580_df_soft_mod: PASS

Deform > Soft Modification (softMod -falloffRadius 2 at the plane centre): handle moved up 1.

Issues: #112


### 581_df_soft_mod_offcenter: PASS

softMod with falloffCenter (2, 0, 1), radius 1.5, handle translate (0, 0.5, 0) and rotate (0, 0, 20).

Issues: #112


### 582_df_wrap_move_driver: PASS

Deform > Wrap (CreateWrap) then the driver transform is moved and scaled: deformed positions.

Issues: #112


- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 583_df_jiggle: PASS

Deform > Jiggle (CreateJiggleDeformer, defaults) on a cube keyed 0 -> 5 in X over frames 1-5; frames stepped 1..8,
vtx[0] sampled on every frame (playback).

Issues: #112


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 584_df_deformer_counts: PASS

Deformer stack on one plane: cluster, deltaMush, softMod; listHistory deformers order and counts by type.

Issues: #112, #129


### 585_df_tension_bulge: PASS

Deform > Tension, then squashConstraint 0.5 / inwardConstraint 0.3 (setAttr), on a cylinder squashed by moving a
cluster on its top ring down 1.

Issues: #112


### 58_boolean_union: PASS

Mesh > Booleans > Union of two overlapping cubes (polyCBoolOp -op 1): result name, counts, bounding box.


### 590_al_create: PASS

Animation layers: animLayer creates BaseAnimation as the root; two layers; -q -root / -children / parent.

Issues: #111, #143


### 591_al_add_object: PASS

animLayer -edit -addSelectedObjects: a cube's keyable channels join the layer (animLayer -q -attribute).

Issues: #111, #143


### 592_al_key_on_layer: PASS

Keys on an additive layer: base translateY 0 -> 4 over 1-10, layer translateY +2 at 1 and 10; evaluated values.

Issues: #111, #143


### 593_al_weight: PASS

Layer weight 0.5 on an additive layer (+4 in X): evaluated translateX halves the layer offset; weight query.

Issues: #111, #143


### 594_al_mute: PASS

Mute an additive layer (animLayer -mute): evaluated value back to the base; unmute restores it.

Issues: #111, #143


### 595_al_override: PASS

Override layer (animLayer -override): layer key 7 replaces the base translateZ 3; weight 0.25 blends them.

Issues: #111, #143


### 596_cs_character_create: PASS

Key > Create Character Set (character) on a cube with -excludeScale -excludeVisibility; members query.

Issues: #103, #104


### 597_cs_character_key: PASS

setKeyframe on a character set keys every member attribute; keys moved by keyframe; evaluated translateX.

Issues: #103, #104


### 598_cs_character_add_remove: PASS

character -add / -remove of attributes and a second object; members query after each.

Issues: #103, #104


### 59_boolean_difference: PASS

Mesh > Booleans > Difference of two overlapping cubes (polyCBoolOp -op 2): result name, counts, bounding box.


### 600_cn_geometry: PASS

Constrain > Geometry (geometryConstraint): a locator at (3, 4, 0) snaps to the closest point of a sphere.

Issues: #106


### 601_cn_geometry_plane: PASS

geometryConstraint to a plane: a keyed locator (moving in Y) stays on the plane; sampled frames.

Issues: #106


- note: stick.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: stick.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 602_cn_normal: PASS

Constrain > Normal (normalConstraint, aim (0, 1, 0), worldUpType vector): a cone placed on a sphere by a
geometry constraint is aligned to its normal.

Issues: #106


### 603_cn_tangent: PASS

Constrain > Tangent (tangentConstraint): a cube near a cubic curve is aimed along the tangent at the closest
curve point (aim (1, 0, 0), up (0, 1, 0), world up vector).

Issues: #106


### 604_cn_pole_vector_rp: PASS

IK RP handle + poleVectorConstraint: moving the pole locator flips the elbow plane; elbow world position.

Issues: #106


### 605_cn_parent_multi_weights: PASS

parentConstraint with two targets, weight 1 and 3 (-w on the second call): the result sits 3/4 of the way.

Issues: #106


### 606_cn_parent_weight_edit: PASS

parentConstraint -edit -weight 0 on one of two targets: the object snaps to the other; weight aliases read back.

Issues: #106


### 607_cn_weight_keying: PASS

Keyed constraint weights (space switch): W0 1 -> 0 and W1 0 -> 1 over frames 1-10; sampled positions.

Issues: #106


### 608_cn_point_three_targets: PASS

pointConstraint with three targets and weights 1 / 2 / 1 (-weight per call); position and weight aliases.

Issues: #106


### 609_cn_orient_two_targets: PASS

orientConstraint with two targets (ry 0 and ry 90, rx 40 on the second), equal weights; interpType default.

Issues: #106


### 60_boolean_intersection: PASS

Mesh > Booleans > Intersection of two overlapping cubes (polyCBoolOp -op 3): result name, counts, bounding box.


### 610_cn_parent_offset_multi: PASS

parentConstraint -maintainOffset with two rotated targets; then A moved up 3 and B's
rotateY set to 30: blended world matrix.

Issues: #106


### 611_cn_aim_up_object: PASS

aimConstraint with worldUpType object (up object locator above-left) and aim (0, 0, 1).

Issues: #106


### 61_separate: PASS

Mesh > Combine two cubes, then Mesh > Separate: names, parents and counts of the parts.


### 620_nc_rebuild_default: PASS

Curves > Rebuild (rebuildCurve -rt 0 -s 4 -d 3 -kr 0, menu defaults) of a 5-CV cubic curve.

Issues: #114


### 621_nc_rebuild_linear8: PASS

rebuildCurve -s 8 -d 1 (linear, 8 spans) with keepRange 1 (keep original parameter range).

Issues: #114


### 622_nc_rebuild_kr2: PASS

rebuildCurve -s 3 -d 3 -kr 2 (parameter range 0 to #spans).

Issues: #114


### 623_nc_rebuild_keep_cps: PASS

rebuildCurve -kcp 1 -d 2 (keep control points: one span per CV, degree 2).

Issues: #114


### 624_nc_reverse: PASS

Curves > Reverse Direction (reverseCurve) of a 5-CV curve: the CV order flips.

Issues: #114


### 625_nc_offset_circle: LIMIT

Curves > Offset > Offset Curve (offsetCurve -d 1) of a radius-3 circle (Y normal): Maya offsets it inward, a closed cubic of 15 spans.

Issues: #114

- query out_len: Maya 13.1599, ours 12.5547
- offsetNurbsCurveShape1 spans: Maya (15), ours (32)
- offsetNurbsCurveShape1 cv_counts: Maya (18), ours (35)

- note: known limit: offsetCurve = Maya's adaptive tolerance refit of the offset: the same radius-3 circle gives 15 uneven spans inward (d 1), 12 outward (d -1), 24 at tolerance 0.001, CVs off the symmetric places by up to 1e-3 (probes/p08); the refit's sample / knot rule is not recoverable from its outputs

### 626_nc_offset_open: LIMIT

offsetCurve -d 0.5 of an open planar CV curve in the XY plane (normal Z).

Issues: #114

- offsetNurbsCurveShape1: 11 of 11 CVs differ (max 1.636 cm)
-   cv 7: Maya (4.6168, 1.2492, 0), ours (6.1729, 1.7532, 1.324e-07)
-   cv 8: Maya (6.0531, 1.8154, 0), ours (7.4323, 1.1407, 8.612e-08)
-   cv 3: Maya (2.4463, 2.3107, 0), ours (1.3175, 2.0681, 1.561e-07)
-   cv 4: Maya (3.4524, 1.5988, 0), ours (2.6973, 2.295, 1.733e-07)
-   cv 2: Maya (0.8496, 1.9607, 0), ours (0.3364, 1.3458, 1.016e-07)
-   cv 6: Maya (4.2107, 1.1964, 0), ours (4.926, 1.2809, 9.67e-08)
-   cv 9: Maya (7.565, 1.1657, 0), ours (8.0285, 0.6723, 5.076e-08)
-   cv 1: Maya (-0.0045, 0.8536, 0), ours (-0.1909, 0.6089, 4.597e-08)
-   ... 3 more

- note: known limit: offsetCurve = Maya's adaptive tolerance refit of the offset (probes/p08: the open C curve gives 8 / 3 / 11 uneven spans for tolerance 0.01 / 0.1 / 0.001, CVs not on any uniform or chord fit); the refit's sample / knot rule is not recoverable from its outputs

### 627_nc_fillet: PASS

Curves > Fillet (filletCurve -r 1) between two crossing straight lines: a circular arc curve.

Issues: #114


### 628_nc_attach: PASS

Curves > Attach (attachCurve, menu defaults: connect, keep multiple knots) of two end-to-end lines/curves.

Issues: #114


### 629_nc_attach_blend: PASS

attachCurve -m 1 -bb 0.5 (blend) of two curves with a gap between them.

Issues: #114


### 62_flip_edge: PASS

Edit Mesh > Flip (polyFlipEdge) on the diagonal of a triangulated 1x1 plane.


### 630_nc_detach: PASS

Curves > Detach (detachCurve at u=0.75 of a 2-span curve): two curves.

Issues: #114


### 631_nc_detach_two: PASS

detachCurve at two parameters (u=0.5 and u=1.5): three pieces.

Issues: #114


### 632_nc_extend: PASS

Curves > Extend > Extend Curve (extendCurve -d 2, menu defaults: linear, end at end) of a CV curve.

Issues: #114


### 633_nc_extend_circular_start: PASS

extendCurve -et 1 (circular) -s 0 (start) -d 1.

Issues: #114


### 634_nc_insert_knot: PASS

Curves > Insert Knot (insertKnotCurve -p 0.5 -nk 1) on a 2-span curve: shape kept, one more span.

Issues: #114


### 635_nc_insert_knot_between: PASS

insertKnotCurve between two params (-ib 1 -nk 2): two knots evenly between u=0 and u=1.

Issues: #114


### 636_nc_smooth: PASS

Curves > Smooth (smoothCurve -s 10) on all CVs of a zig-zag 7-CV curve, ends kept.

Issues: #114


### 637_nc_close: PASS

Curves > Open/Close (closeCurve -ps 1, menu: preserve shape) of an open 5-CV curve: periodic.

Issues: #114


### 638_nc_close_blend: PASS

closeCurve -ps 0 (ignore shape: move ends together) of an open curve.

Issues: #114


### 639_nc_open_circle: PASS

Open/Close on a periodic circle (closeCurve opens it): form open, CVs kept.

Issues: #114


### 63_soften_edge: PASS

Mesh Display > Soften Edge on a cube (polySoftEdge -a 180): per face-corner vertex normals.

Issues: #342


- note: ls -sl: Maya ['pCube1', 'pCube1.e[*]'], ours ['pCube1']

### 640_nc_curve_on_surface: PASS

curveOnSurface (degree 3, 4 UV points) on a default NURBS plane: CV count, arc length.

Issues: #114


- note: ls -sl: Maya ['plShape->curve1'], ours ['curve1']

### 641_nc_bezier: PASS

Bezier curve (curve -bezier, one segment) then bezierCurveToNurbs: shape type and CVs.

Issues: #114


### 642_nc_bezier_two_segments: PASS

Bezier curve with two segments (7 points) converted with bezierCurveToNurbs: midpoint position.

Issues: #114


### 643_nc_arclen: PASS

arclen of a CV curve, a radius-2 circle and a 10-unit line.

Issues: #114


### 644_nc_point_on_curve: PASS

pointOnCurve -pr 0.5 queries: position, normalized tangent, tangent, normal, curvature.

Issues: #114


### 645_nc_point_on_curve_percent: PASS

pointOnCurve -top 1 (turnOnPercentage) at 25 / 50 / 100 percent of a curve.

Issues: #114


### 646_nc_point_on_curve_node: PASS

pointOnCurve -ch 1 creates a pointOnCurveInfo node: its position attribute at u=1.2.

Issues: #114


### 64_harden_edge: PASS

Mesh Display > Harden Edge on a sphere (polySoftEdge -a 0): per face-corner vertex normals.

Issues: #342


- note: ls -sl: Maya ['pSphere1', 'pSphere1.e[*]'], ours ['pSphere1']

### 650_ns_loft_two: PASS

Surfaces > Loft (loft, menu defaults) of two circles: radius 2 at y 0, radius 1 at y 4.

Issues: #114, #138


### 651_ns_loft_three: PASS

loft of three circles (-u 1 -ss 1 -d 3): spans and degree.

Issues: #114, #138


### 652_ns_loft_ss2_linear: PASS

loft of three circles -d 1 -ss 2 (linear, two sections per span).

Issues: #114, #138


### 653_ns_loft_nonuniform: PASS

loft of three circles -u 0 (chord-length parameterization, not uniform) -d 3.

Issues: #114, #138


### 654_ns_revolve_default: PASS

Surfaces > Revolve (revolve, menu defaults: Y axis, 0-360, 8 segments) of a profile curve.

Issues: #114, #138


### 655_ns_revolve_half: PASS

revolve -ssw 0 -esw 180 -s 4 (half revolution, 4 segments).

Issues: #114, #138


### 656_ns_revolve_x_axis: PASS

revolve -ax 1 0 0 (about X) of a profile curve, 6 segments.

Issues: #114, #138


### 657_ns_revolve_linear: PASS

revolve -d 1 -s 6 (linear sweep: a faceted surface).

Issues: #114, #138


### 658_ns_extrude_tube: PASS

Surfaces > Extrude (extrude, Tube, at path, component pivot) of a circle along a curved path.

Issues: #114, #138


### 659_ns_extrude_distance: PASS

extrude -et 0 (distance) -l 5 along Z of a CV curve.

Issues: #114, #138


### 65_default_normals: PASS

Default normals of a cylinder and of a soft-edged (30 deg) cube: per face-corner normals. Note: in headless mayapy a fresh polyCylinder reports every edge hard (polyInfo -ev); confirm against GUI Maya before treating the side-normal difference as a kit bug.


- note: ls -sl: Maya ['pCube1', 'pCube1.e[*]'], ours ['pCube1']

### 660_ns_planar: PASS

Surfaces > Planar (planarSrf) of a closed linear square curve: a trimmed planar surface.

Issues: #114, #138


### 661_ns_birail1: PASS

Surfaces > Birail > Birail 1 (singleProfileBirailSurface): one profile between two straight rails.

Issues: #114, #138


### 662_ns_birail2: PASS

Birail 2 (doubleProfileBirailSurface): two profiles (arc and flat) at the rail ends.

Issues: #114, #138


### 663_ns_boundary: PASS

Surfaces > Boundary (boundary, menu defaults) of four curves meeting at corners.

Issues: #114, #138


### 664_ns_square: PASS

Surfaces > Square (squareSurface) of the same four corner-meeting curves.

Issues: #114, #138


### 665_ns_rebuild_surface: LIMIT

Surfaces > Rebuild (rebuildSurface -su 4 -sv 4 -du 3 -dv 3, menu defaults) of a NURBS sphere.

Issues: #114, #138

- ballShape: 20 of 28 CVs differ (max 0.02564 cm)
-   cv 15: Maya (-7.896e-15, -0.0008971, 1.6856), ours (-4.484e-17, -1.253e-07, 1.66)
-   cv 12: Maya (8.5e-15, 1.6845, -0.003), ours (-4.484e-17, 1.66, 1.253e-07)
-   cv 14: Maya (1.13e-14, -1.6819, -0.004), ours (-4.484e-17, -1.66, -1.253e-07)
-   cv 19: Maya (0.7836, -0.0006377, 1.1982), ours (0.7836, -8.909e-08, 1.18)
-   cv 11: Maya (-0.7836, -0.0006377, 1.1982), ours (-0.7836, -8.909e-08, 1.18)
-   cv 8: Maya (-0.7836, 1.1974, -0.0022), ours (-0.7836, 1.18, 8.909e-08)
-   cv 16: Maya (0.7836, 1.1974, -0.0022), ours (0.7836, 1.18, 8.909e-08)
-   cv 18: Maya (0.7836, -1.1955, -0.0029), ours (0.7836, -1.18, -8.909e-08)
-   ... 12 more

- note: known limit: rebuildSurface = Maya's surface refit: on a NURBS sphere Maya leaves CVs off the symmetry planes (cv 15 y -0.0009, cv 12 z -0.003 where the exact sphere is symmetric), i.e. an internal asymmetric sampling (probes p09-p13 found no fit that reproduces it)

### 666_ns_rebuild_surface_linear: PASS

rebuildSurface -du 1 -dv 1 -su 6 -sv 3 of a NURBS plane bent by moving CVs.

Issues: #114, #138


### 667_ns_reverse_u: PASS

Surfaces > Reverse Direction (reverseSurface -d 0, U) of a 3 x 2-span NURBS plane (CV order flips in U).

Issues: #114, #138


### 668_ns_reverse_swap: PASS

reverseSurface -d 3 (swap U and V) of a NURBS plane with 3 x 1 spans.

Issues: #114, #138


### 669_ns_insert_isoparm: PASS

Surfaces > Insert Isoparms (insertKnotSurface -d 0 -p 0.5) on a NURBS plane: one more U span.

Issues: #114, #138


### 66_reverse_normals: PASS

Mesh Display > Reverse (polyNormal -nm 0) on a cube's top face and on a whole plane.


- note: ls -sl: Maya ['pPlane1', 'pPlane1.f[*]'], ours ['pPlane1']

### 670_ns_point_on_surface: PASS

pointOnSurface -u 0.3 -v 0.6 on a NURBS sphere: position, normalized normal, tangents.

Issues: #114, #138


### 671_ns_point_on_surface_param: PASS

pointOnSurface -top 1 (turnOnPercentage) at 0.5 0.5 on a NURBS cylinder (radius 2, 8 sections, 2 spans).

Issues: #114, #138


### 672_nt_n2p_general: LIMIT

nurbsToPoly -f 2 (general) -pt 1 (quads) -un 3 -vn 3 -ut 1 -vt 1 (per span # of isoparms) of a NURBS sphere.

Issues: #114

- query out_counts: Maya {'vertex': 162, 'face': 160}, ours {'vertex': 266, 'face': 288}
- nurbsToPolyShape1 vertices: Maya 162, ours 266
- nurbsToPolyShape1 edges: Maya 320, ours 552
- nurbsToPolyShape1 faces: Maya 160, ours 288

- note: known limit: nurbsToPoly -ut 1 (isoparms in 3D) is not a function of -un: un 1 / 2 / 3 give the same 162 / 160 mesh, un 4 gives 134 / 144 (u in thirds), un 6 306 / 304, un 10 164 / 162 with uneven 3D steps (probes/p50); Maya's adaptive placement is not recoverable from these

### 673_nt_n2p_count_tris: LIMIT

nurbsToPoly -f 0 (count) -pt 0 (triangles) -pc 200 of a NURBS sphere.

Issues: #114

- nurbsToPolyShape1: 90 of 90 vertices differ (max 3.967 cm)
-   vertex 59: Maya (-0.9994, 1.7134, 0.2463), ours (0.9995, -1.7134, 0.2459)
-   vertex 56: Maya (-0.9994, 0.4873, 1.6599), ours (0.9995, 1.307e-07, -1.7316)
-   vertex 58: Maya (-0.9994, 1.3085, 1.1339), ours (0.9995, -1.5733, -0.7186)
-   vertex 48: Maya (-0.347, 1.9481, 0.28), ours (0.3466, -1.9482, 0.2796)
-   vertex 60: Maya (-1.5307, 1.168, -0.5334), ours (0.9995, -1.3083, 1.134)
-   vertex 31: Maya (1.5307, -1.168, -0.5334), ours (-0.9995, 1.7134, 0.2459)
-   vertex 57: Maya (-0.347, 1.4878, 1.2893), ours (0.9995, -0.9359, -1.4554)
-   vertex 30: Maya (1.5307, -1.943e-16, -1.2855), ours (-0.9995, 1.3083, 1.134)
-   ... 82 more

- note: known limit: nurbsToPoly -f 0 (count) = Maya's recursive quadtree split of a closed surface with poles: counts match, but the split points (u 0.4482 / 0.8898 / 1.3334 ..., v adds 4.0 and 6.0 to an even 0.727 step) and the vertex order come from Maya's adaptive subdivision (probes/p53)

### 674_nt_n2p_standard_chord: LIMIT

nurbsToPoly -f 1 (standard fit) -ch 1 -cht 0.1 -ucr 0 -chr 0.9 of a NURBS sphere.

Issues: #114

- query out_counts: Maya {'vertex': 200, 'face': 216}, ours {'vertex': 896, 'face': 864}
- nurbsToPolyShape1 vertices: Maya 200, ours 896
- nurbsToPolyShape1 edges: Maya 414, ours 1760
- nurbsToPolyShape1 faces: Maya 216, ours 864
- nurbsToPolyShape1 bounding box: Maya (-2, -1.9687, -2, 2, 1.9687, 2), ours (-2, -1.9965, -1.9965, 2, 1.9965, 1.9965)

- note: known limit: nurbsToPoly -f 1 (standard fit, chord height) = Maya's adaptive tessellation: 200 / 216 against Blender's even surface resolution, split points u 0.3345 / 0.669 / 1.0012 ..., v 0.4443 steps plus 6.0 (probes/p53); Maya's chord-height split rule is not recoverable from these

### 675_nt_n2p_general_uniform: PASS

nurbsToPoly -f 2 -ut 3 -vt 3 (general, # of isoparms in 3D) -un 6 -vn 6 of a NURBS plane.

Issues: #114


### 67_fill_hole: PASS

Mesh > Fill Hole (polyCloseBorder) on a cube with its top face deleted.


- note: ls -sl: Maya ['pCube1', 'pCube1.e[1:2]', 'pCube1.e[6:7]'], ours ['pCube1']

### 680_xm_spin_edge: PASS

Edit Mesh > Spin Edge Forward (polySpinEdge -off 1) of the inner edge e[3] of a 2 x 2 plane.

Issues: #321


- note: ls -sl: Maya ['pl', 'pl.e[3]'], ours ['pl']

### 681_xm_spin_edge_back: PASS

Edit Mesh > Spin Edge Backward (polySpinEdge -off 1 -rev 1) of e[3] on a 2 x 2 plane.

Issues: #321


- note: ls -sl: Maya ['pl', 'pl.e[3]'], ours ['pl']

### 682_xm_move_vertex_t: PASS

polyMoveVertex -t 0 1 0 (world translate) on cube vertex 2 (Transform Component node).

Issues: #321


- note: ls -sl: Maya ['box', 'box.vtx[2]'], ours ['box']

### 683_xm_move_vertex_local: PASS

polyMoveVertex -ltz 0.5 (local translate along the vertex normal) on cube vertices 2 and 3.

Issues: #321


- note: ls -sl: Maya ['box', 'box.vtx[2:3]'], ours ['box']

### 684_xm_move_edge_local: PASS

polyMoveEdge -ltz 0.5 (Transform Component, local Z = along the edge normal) on cube edge e[1].

Issues: #321


- note: ls -sl: Maya ['box', 'box.e[1]'], ours ['box']

### 685_xm_move_facet_local: PASS

polyMoveFacet -ltz 1 (Transform Component along the face normal) on the top face of a rotated cube.

Issues: #321


- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 686_xm_move_facet_scale: PASS

polyMoveFacet -ls 0.5 0.5 1 (local scale) plus -ltz 0.5 on the top face of a cube.

Issues: #321


- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 687_xm_move_facet_world_scale: PASS

polyMoveFacet -s 2 1 2 -pvt 0 0.5 0 (world scale about the face centre) on the top face.

Issues: #321


- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 688_xm_slide_edge: PASS

Edge slide (polySlideEdge -ed 0.25 -d 1, relative) of the middle vertical edges (e[3], e[8], e[13]) of a 2 x 3 plane.

Issues: #262, #391


### 689_xm_slide_edge_abs: PASS

polySlideEdge -a (absolute) -ed 0.2 -d 1 of the middle vertical edges of a 2 x 3 plane.

Issues: #262, #391


### 68_crease: PASS

Edit Mesh > Crease: polyCrease value 2 on the 4 top edges of a cube and query it.


- note: ls -sl: Maya ['pCube1', 'pCube1.e[1:2]', 'pCube1.e[6:7]'], ours ['pCube1']

### 690_xm_extrude_kft_off_div: PASS

polyExtrudeFacet -kft 0 -divisions 2 -ltz 1 on two adjacent cube faces (top and right).

Issues: #184, #418


### 691_xm_extrude_kft_on_div: PASS

polyExtrudeFacet -kft 1 -divisions 3 -ltz 1.5 on two adjacent cube faces.

Issues: #184, #418


### 692_xm_bevel_mitering_uniform: PASS

polyBevel3 -mitering 1 (uniform) -segments 2 -fraction 0.3 on all edges of a cube.

Issues: #149, #213


### 693_xm_bevel_mitering_patch: PASS

polyBevel3 -mitering 2 (patch) -segments 2 on the three edges at one cube corner.

Issues: #149, #213


### 694_xm_bevel_chamfer_off: PASS

polyBevel3 -chamfer 0 -segments 2 -fraction 0.4 on cube edge e[4].

Issues: #368


### 695_xm_bevel_chamfer_off_3seg: LIMIT

polyBevel3 -chamfer 0 -segments 3 -depth 1 on the four top edges of a cube.

Issues: #368

- boxShape: same faces, different face ids (20 of 22 faces; Maya->ours 1->5, 2->6, 3->7, 4->8, 5->17, 6->18, 7->19, 8->20, 9->21, 10->12, 12->9, 13->10, 14->1, 15->2, 16->3, 17->4, 18->13, 19)
- boxShape: same edges, different edge ids (40 of 44 edges)

- note: known limit: chamfer-off bevel strip order

### 696_xm_cut: PASS

Mesh Tools > Cut Faces (polyCut -pc 0 0.2 0 -ro 0 0 20) through a cube: faces split, nothing deleted.


### 697_xm_cut_delete: PASS

polyCut -df 1 (delete cut faces) through a cube at y 0.1 rotated 90 about X (cut plane faces Y).


### 698_xm_project_curve: PASS

Mesh Tools > Project Curve on Mesh (polyProjectCurve -d 0 -1 0) of a line over a plane: curve count.


### 699_xm_duplicate_edge: PASS

Mesh Tools > Offset Edge Loop (polyDuplicateEdge -of 0.5) of the middle loop of a 2-high cylinder.

Issues: #321


- note: ls -sl: Maya ['cyl', 'cyl.e[8:15]'], ours ['cyl']

### 69_crease_smooth: PASS

Crease 2 on the 4 top edges of a cube, then Mesh > Smooth (dv 1): the smoothed shape keeps the hard top.


- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:23]'], ours ['pCube1']

### 700_xm_duplicate_edge_quarter: PASS

polyDuplicateEdge -of 0.25 of one vertical edge of a 2 x 2 plane (a single edge offset).

Issues: #321


- note: ls -sl: Maya ['pl', 'pl.e[3]'], ours ['pl']

### 701_xm_merge_edge: PASS

polyMergeEdge (Merge Edge Tool) of the touching border edges of two combined 1 x 1 planes.


### 702_xm_merge_edge_first: PASS

polyMergeEdge -mm 0 (to the first edge) of two border edges 0.5 apart.


### 703_xm_bridge_blend_taper: PASS

Edit Mesh > Bridge (polyBridgeEdge -curveType 1 blend -divisions 3 -taper 0.5) across a cylinder's removed middle row.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 704_xm_bridge_linear_div: PASS

polyBridgeEdge -curveType 0 (linear) -divisions 2 -twist 0 across a cylinder's removed middle row.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 705_xm_bridge_smooth_path: PASS

polyBridgeEdge -curveType 2 (smooth path + curve, no curve given) -divisions 4 -taper 1.5.

Issues: #337


- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 706_xm_fill_hole_both_caps: PASS

Mesh > Fill Hole (polyCloseBorder) on a cylinder with both caps deleted: two 8-sided faces.

Issues: #337, #463


- note: ls -sl: Maya ['cyl', 'cyl.e[0:15]'], ours ['cyl']

### 707_xm_fill_hole_one_edge: PASS

Fill Hole with only one border edge of the bottom hole selected (fills that hole only).

Issues: #337, #463


- note: ls -sl: Maya ['cyl', 'cyl.e[0:7]'], ours ['cyl']

### 708_xm_fill_hole_plane_object: PASS

Fill Hole on a whole 3 x 3 plane with its centre face deleted: inner hole and outer border both filled.

Issues: #337, #463


- note: ls -sl: Maya ['pl', 'pl.e[0:2]', 'pl.e[4]', 'pl.e[6]', 'pl.e[8:10]', 'pl.e[12:13]', 'pl.e[15:16]', 'pl.e[20:23]'], ours ['pl']

### 709_xm_fill_hole_inner_edges: PASS

Fill Hole with the 4 edges of a plane's inner hole selected: only the hole is filled.

Issues: #337, #463


- note: ls -sl: Maya ['pl.e[9:10]', 'pl.e[12]', 'pl.e[16]'], ours ['pl']

### 70_poly_cube_options: PASS

polyCube -w 2 -h 3 -d 4 -sx 2 -sy 3 -sz 4: counts, positions, UVs.


### 710_xs_constraint_angle_edges: PASS

polySelectConstraint -m 3 -t 0x8000 -a 1 -ab 80 100 (edges whose faces meet at 80-100 deg) on a cylinder.

Issues: #435


### 711_xs_constraint_orient: PASS

polySelectConstraint -m 3 -t 8 -o 1 -oa 0 1 0 -ob 0 30 (faces facing up within 30 deg, orientation constraint) on a sphere.

Issues: #435


### 712_xs_constraint_border_edges: PASS

polySelectConstraint -m 3 -t 0x8000 -w 1 (border edges) on a 4 x 4 plane.


### 713_xs_constraint_border_verts: PASS

polySelectConstraint -m 3 -t 1 -w 2 (inside vertices, not on a border) on a 4 x 4 plane.


### 714_xs_constraint_area: PASS

polySelectConstraint -m 3 -t 8 -ga 1 -gab 0 0.3 (faces with area up to 0.3) on a sphere.


### 715_xs_constraint_order: PASS

polySelectConstraint -m 3 -t 1 -order 1 -orb 8 8 (vertices with 8 edges: the poles) on a sphere.


### 716_xs_constraint_sides: PASS

polySelectConstraint -m 3 -t 8 -sz 1 (triangles) on a sphere: the pole faces.


### 717_xs_hard_edges: PASS

Select > Select Hard Edges (polySelectConstraint -m 3 -t 0x8000 -sm 1) on a cylinder (caps hard, sides soft).


- note: ls -sl: Maya ['cyl.e[0:23]'], ours ['cyl.e[0:15]']

### 718_xs_mesh_border_mel: PASS

Select > Select Border Edge Tool's batch form: Select > Select Borders (polySelectConstraint -m 2 -t 0x8000 -w 1 on all edges) of a plane with a hole.

Issues: #463


### 719_xs_constraint_length: PASS

polySelectConstraint -m 3 -t 0x8000 -l 1 -lb 1.5 3 (edges 1.5-3 long) on a 1 x 2 x 3 box.


### 71_poly_sphere_options: PASS

polySphere -r 2 -sx 8 -sy 6.


### 720_xs_uvset_create: PASS

UV Set Editor > New (polyUVSet -create -uvSet map2): sets listed, current stays map1.


### 721_xs_uvset_rename: PASS

polyUVSet -rename -uvSet map1 -newUVSet baseUV.


### 722_xs_uvset_copy: PASS

polyUVSet -copy -uvSet map1 -newUVSet map3: new set with map1's UVs (made current: per-corner UVs compared).


### 723_xs_uvset_delete: PASS

polyUVSet -create map2 then -delete map2: back to map1 only.


### 724_xs_uvset_current: PASS

polyUVSet -currentUVSet -uvSet map2 then query current and perInstance-less list.


### 72_poly_cylinder_options: PASS

polyCylinder -r 1 -h 3 -sx 12 -sy 2 -sc 1 (cap subdivisions).

Issues: #12, #259


### 730_xo_freeze_normals: PASS

Modify > Freeze Transformations with Normals (makeIdentity -a 1 -t 1 -r 1 -s 1 -n 1) of a rotated, non-uniformly scaled cube.


### 731_xo_freeze_normals_n2: PASS

makeIdentity -a 1 -n 2 (freeze normals only for non-rigid) of a uniformly scaled, rotated cube.


### 732_xo_lock_normals: PASS

Mesh Display > Lock Normals (polyNormalPerVertex -fn 1) on cube vertices 0-3, then move a vertex: locked normals stay.

Issues: #342


### 733_xo_unlock_normals: PASS

Set normal (polyNormalPerVertex -xyz 0 1 0) on vertex 2 then Unlock Normals (-ufn 1): back to face normals.

Issues: #342


### 734_xo_set_normal_xyz: PASS

polyNormalPerVertex -xyz 0 1 0 on the top vertices of a cube: a flat-shaded top look (locked).

Issues: #342


### 735_xo_transfer_positions_component: PASS

Mesh > Transfer Attributes, positions by component (transferAttributes -pos 1 -spa 3) between same-topology planes.


### 736_xo_transfer_positions_world: PASS

transferAttributes -pos 1 -spa 0 (world, closest point) from a radius-1 sphere onto an overlapping radius-1.5 sphere.


### 737_xo_transfer_uvs: PASS

transferAttributes -uvs 2 -spa 0 (UVs, world) from a planar-projected plane to an identical plane.


### 738_xo_poly_transfer_vertices: PASS

polyTransfer -v 1 -ao src (vertex positions from an alternate object of the same topology).


### 739_xo_poly_transfer_uvs: PASS

polyTransfer -uv 1 -ao src (UVs only) from a plane whose UVs were moved.


### 73_poly_prism: PASS

Default polyPrism.


### 740_xo_smooth_exponential_c05: PASS

Mesh > Smooth, exponential (polySmooth -mth 0 -dv 1 -c 0.5 continuity) of a cube.


- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 741_xo_smooth_linear: PASS

Mesh > Smooth, linear (polySmooth -mth 1 -dv 1, 'Linear' method: quads from each n-gon, no rounding) of a cube.


- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 742_xo_smooth_linear_dv2: PASS

polySmooth -mth 1 -sl 2 of a 1 x 2 x 1 box (linear, two levels).


- note: ls -sl: Maya ['box', 'box.f[0:95]'], ours ['box']

### 743_xo_smooth_exp_keep_border_off: PASS

polySmooth -mth 0 -dv 1 -kb 0 (border not kept) of a 2 x 2 plane.


- note: ls -sl: Maya ['pl', 'pl.f[0:15]'], ours ['pl']

### 744_xo_smooth_exp_keep_border_on: PASS

polySmooth -mth 0 -dv 1 -kb 1 (keep border, default) of a 2 x 2 plane.


- note: ls -sl: Maya ['pl', 'pl.f[0:15]'], ours ['pl']

### 745_xo_reduce_30: LIMIT

Mesh > Reduce (polyReduce -ver 1 -p 30) of a 20 x 20 sphere: counts and bounds.

- query out_counts: Maya {'vertex': 267, 'face': 326}, ours {'vertex': 267, 'face': 340}
- ballShape edges: Maya 591, ours 605
- ballShape faces: Maya 326, ours 340

- note: ballShape: same counts and bounding box, other vertex positions (points not compared)
- note: known limit: polyReduce face count = Maya quadric tie-break order: vertex counts match, but a rigid rotation of the same sphere changes Maya's own face count (probes/p51: 255 -> 265 / 250 / 260 / 262; 1e-4 jitter 272 / 277 / 251), so which equal-cost edges collapse first is decided by float rounding inside Maya

### 746_xo_reduce_30_triangulate_off: LIMIT

polyReduce -ver 1 -p 30 -kqw 1 (keep quads weight) of a 12 x 12 plane.

- query out_counts: Maya {'vertex': 110, 'face': 90}, ours {'vertex': 118, 'face': 105}
- plShape vertices: Maya 110, ours 118
- plShape edges: Maya 199, ours 222
- plShape faces: Maya 90, ours 105

- note: known limit: polyReduce with Keep Quads Weight = Maya quadric tie-break order: a rigid rotation of the same plane changes Maya's own result, vertex count included (probes/p52, kqw 1: 110/90, rotated 90 deg about Y or Z 117/96; kqw 0.5: 115 / 118 / 111 / 107 vertices), so float rounding inside Maya decides it

### 74_poly_pyramid: PASS

Default polyPyramid.


### 750_ut_linear_mm: PASS

currentUnit -linear mm after a move in cm: getAttr / xform -ws / bbox read back in millimetres (back to cm at the end).

Issues: #229


### 751_ut_linear_m: PASS

currentUnit -linear m after a move in cm: getAttr / xform -ws / bbox read back in metres (back to cm at the end).

Issues: #229


### 752_ut_linear_in: PASS

currentUnit -linear in after a move in cm: getAttr / xform -ws / bbox read back in inches (back to cm at the end).

Issues: #229


### 753_ut_linear_ft: PASS

currentUnit -linear ft after a move in cm: getAttr / xform -ws / bbox read back in feet (back to cm at the end).

Issues: #229


### 754_ut_linear_mm_create: PASS

currentUnit -linear mm, then polyCube -w 20 -h 10 -d 5 and move 10 mm: back in cm the cube is 2 x 1 x 0.5 at x = 1.

Issues: #229


### 755_ut_linear_in_setattr: PASS

currentUnit -linear in, setAttr translateX 2 and move -r 0 1 0 (inches), back to cm: 5.08 / 2.54.

Issues: #229


### 756_ut_angle_rad_query: PASS

currentUnit -angle rad after rotate 45 30 0: getAttr / xform -q -ro read back in radians (scene stays in rad).

Issues: #229


### 757_ut_angle_rad_set: PASS

currentUnit -angle rad, rotate 0.5 0 0 and setAttr rotateY 1.0 (radians), back to deg: 28.648 / 57.296.

Issues: #229


### 758_ut_time_ntsc_keys: PASS

Keys at 1 / 24 / 48 (film), currentUnit -time ntsc: keys keep their seconds (1.25 / 30 / 60), time 24 -> 30, ranges scaled.

Issues: #308


- note: box.translateX tangents: Maya auto/auto, ours aligned/aligned

### 759_ut_time_pal_keys: PASS

Keys at 1 / 24 / 48 (film), currentUnit -time pal (25 fps): keys, current time and playback ranges retimed.

Issues: #308


- note: box.translateX tangents: Maya auto/auto, ours aligned/aligned

### 75_poly_pipe: PASS

Default polyPipe.


### 760_ut_time_game_keys: PASS

Keys at 1 / 24 / 48 (film), currentUnit -time game (15 fps): keys 0.625 / 15 / 30.

Issues: #308


- note: box.translateX tangents: Maya auto/auto, ours aligned/aligned

### 761_ut_time_ntsc_no_update: PASS

currentUnit -time ntsc -updateAnimation false: key frame numbers stay 1 / 24 / 48.

Issues: #308


- note: box.translateX tangents: Maya auto/auto, ours aligned/aligned

### 762_ut_time_48fps: PASS

currentUnit -time 48fps: Maya names it 'show'; keys 2 / 48 / 96.

Issues: #308


- note: box.translateX tangents: Maya auto/auto, ours aligned/aligned

### 763_ut_time_ntsc_values: PASS

After currentUnit -time ntsc the curve is the same in seconds: getAttr -time 15 / 30 / 45 = film 12 / 24 / 36.

Issues: #308


- note: box.translateX tangents: Maya auto/auto, ours aligned/aligned

### 764_ut_playback_by: PASS

playbackOptions -by 2, then -by 0.5: Playback By queried back.


### 765_ut_playback_speed: PASS

playbackOptions -playbackSpeed 0.5 -maxPlaybackSpeed 1, then -fps 25: speeds and fps queried back.

Issues: #308


### 766_ca_abc_roundtrip_anim: PASS

AbcExport -frameRange 1 10 -root |box of a keyed cube, delete it, AbcImport: names and world position / rotation at frames 1, 5, 10.

Issues: #123


### 767_ca_abc_uvwrite: PASS

AbcExport -uvWrite of a 2 x 2 plane, delete, AbcImport: mesh, UVs and polyEvaluate -uv come back.

Issues: #123


### 768_ca_abc_no_uvwrite: PASS

AbcExport without -uvWrite, delete, AbcImport: the plane comes back with no UVs (polyEvaluate -uv 0).

Issues: #123


### 769_ca_abc_worldspace: PASS

AbcExport -worldSpace -root |grp|box (group moved 5 and rotated 90): imported box is a root at its world position.

Issues: #123


### 76_poly_helix: PASS

Default polyHelix.


### 770_ca_abc_no_worldspace: PASS

AbcExport -root |grp|box without -worldSpace: imported box keeps only its local transform (0 2 0).

Issues: #123


### 771_ca_abc_strip_namespaces: PASS

AbcExport -stripNamespaces of chr:box, delete, AbcImport: comes back as box.

Issues: #123


### 772_ca_abc_keep_namespaces: PASS

AbcExport of chr:box without -stripNamespaces, delete, AbcImport: the imported name.

Issues: #123


### 773_ca_abc_partial_range: PASS

AbcExport -frameRange 3 6 of a cube keyed 1 -> 10: imported cache holds before 3 and after 6 (frames 1, 3, 6, 8).

Issues: #123


### 774_ca_abc_hierarchy_anim: PASS

AbcExport -worldSpace -uvWrite of a group rotating over 1-10 with a child cube, delete, AbcImport: hierarchy and child world positions at 1, 5, 10.

Issues: #123


### 776_au_sound_file: PASS

Audio > Import Audio: sound -file on a 2 s mono .wav: node type, file, offset, length (48 frames at film), end time.


### 777_au_sound_offset: PASS

sound -file -offset 10: the clip starts at frame 10, end time 58.


### 778_au_sound_name_edit: PASS

sound -name dialog, then sound -e -offset 5 -sourceStart 12 -sourceEnd 36: the trimmed clip's queries.


### 779_au_sound_setattr: PASS

setAttr on the audio node (offset 20, sourceStart 6, sourceEnd 30): sound -q reads the attributes back.


### 77_poly_platonic: PASS

Default polyPlatonic (Platonic Solids, modelingToolkit).


### 780_au_sound_ntsc: PASS

currentUnit -time ntsc, then sound -file: the 2 s clip is 60 frames long.


### 781_au_sound_two_delete: PASS

Two sounds (2 s and 1 s files), delete the first: ls -type audio lists the rest.


### 782_rl_lightlink_default: PASS

Light linking: a new point light lights every object (lightlink -q -light, transforms only).

Issues: #101, #123


### 783_rl_lightlink_break: PASS

Lighting/Shading > Break Light Links (lightlink -b) on boxA: the light lights ballB only, boxA has no light.

Issues: #101, #123


### 784_rl_lightlink_make: PASS

Break then Make Light Links (lightlink -make) on boxA: both lit again.

Issues: #101, #123


### 785_rl_lightlink_two_lights: PASS

Two lights, break key -> boxA only: boxA lit by fill only, ballB by both.

Issues: #101, #123


### 786_rl_shadowlink_break: PASS

Break Shadow Links (lightlink -b -shadow) on ballB: shadow query lists boxA only; light links unchanged.

Issues: #101, #123


### 787_rl_renderlayer_create: PASS

Legacy render layer: createRenderLayer boxA -name bg -noRecurse: layers and members.

Issues: #101, #123


### 788_rl_renderlayer_members: PASS

editRenderLayerMembers: add ballB, remove boxA from layer bg; members queried after each.

Issues: #101, #123


### 789_rl_renderlayer_current: PASS

editRenderLayerGlobals -currentRenderLayer bg and back: current layer queried.

Issues: #101, #123


### 78_freeze_translate_only: PASS

Freeze Transformations translate only (makeIdentity -a 1 -t 1) on a moved, rotated, scaled cube.


### 790_rl_rendersetup_override: PASS

Render Setup (Python API): layer 'beauty', collection 'balls' (pattern ball*), visibility override 0 on it, switch to the layer: members and visibility.

Issues: #101, #123


### 791_sl_initialize: PASS

Skin > Initialize Skin Layers on a 3-joint skinned cylinder: one base layer holding the skin's weights; skin weights unchanged.

Issues: #106, #164


- note: mel:InitializeSkinLayers is not in the kit's cmds shim: run through the harness stand-in allset.skin_layers_init (Skin > Initialize Skin Layers)

### 792_sl_add_layer: PASS

Skin layers: add an empty layer L2 on top (ngst2Layers -addLayer): layer list, current layer, its weights empty, skin unchanged.

Issues: #106, #164


- note: mel:InitializeSkinLayers is not in the kit's cmds shim: run through the harness stand-in allset.skin_layers_init (Skin > Initialize Skin Layers)

### 793_sl_layer_opacity_enabled: PASS

Skin layers: base layer opacity 0.5, second layer disabled: listLayers reads them back; skin weights unchanged.

Issues: #106, #164


- note: mel:InitializeSkinLayers is not in the kit's cmds shim: run through the harness stand-in allset.skin_layers_init (Skin > Initialize Skin Layers)

### 795_ek_cut_option_curve: PASS

Edit > Keys > Cut Keys, time 3:12, option curve: keys 5 and 10 go, keys at 3 and 12 keep the curve's shape there.

Issues: #467


- note: box.translateX tangents: Maya fixed/fixed, ours free/free

### 796_ek_cut_option_keys_paste: PASS

Cut Keys 5:10 (option keys) then Paste Keys at 30 on the same channel: the clipboard lands at 30.

Issues: #467


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 797_ek_paste_replace: PASS

Copy Keys 1:10, Paste Keys over 5:15 with option replace (dst keys in 5:15 replaced by the clipboard).

Issues: #467


- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 798_ek_paste_replace_completely: PASS

Copy Keys 1:10, Paste Keys with option replaceCompletely: dst curve = the clipboard.

Issues: #467


- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 799_ek_paste_merge_offsets: PASS

Copy Keys 1:10, Paste Keys option merge with timeOffset 20 and valueOffset 10.

Issues: #467


- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 79_freeze_rotate_only: PASS

Freeze Transformations rotate only (makeIdentity -a 1 -r 1) on a moved, rotated, scaled cube.


### 800_ek_paste_insert_copies: PASS

Copy Keys 1:10, Paste Keys at 12 option insert, copies 2: two copies and later keys pushed.

Issues: #467


- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 801_ek_delete_keys_range: PASS

Edit > Keys > Delete Keys over 3:12 (cutKey -clear): keys 5 and 10 removed, clipboard untouched.

Issues: #467


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 802_ek_delete_keys_object: PASS

Delete Keys on the object (cutKey -clear, no attribute): every channel's keys gone; values stay at the current time.

Issues: #467


### 803_ek_breakdown_follows_key: PASS

Key > Set Breakdown at 11 between keys 1 and 21; move key 21 -> 41: the breakdown keeps its relative time (21).

Issues: #496


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 804_ek_breakdown_convert: PASS

keyframe -e -breakdown true on a normal key and false on the breakdown: breakdown list swaps.

Issues: #496


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 805_ek_hold_current_keys: PASS

Key > Hold Current Keys (setKeyframe -insert on the selection) at 5: a key on the animated channel only, curve unchanged.

Issues: #467


- note: box.translateX tangents: Maya fixed/fixed, ours free/free

### 806_ek_mute_channel: PASS

Mute translateX at frame 4 (mute box.tx): the channel holds 3 at other frames; rotateY still animates.

Issues: #111


- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 807_ek_unmute: PASS

Mute translateX then Unmute (mute -disable -force): the channel animates again.

Issues: #111


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 808_ek_mute_two_channels: PASS

Mute translateX and rotateY at frame 4: both hold; mute -q lists them.

Issues: #111


### 809_ek_bake_driven_channel: PASS

Key > Bake Channel (bakeResults box.ty -t 1:5) of a driven key channel driven by a keyed locator: time keys 1-5.

Issues: #128, #469


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: drv.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 80_xform_pivot: PASS

xform -piv (1 0 0) on a cube, then rotate 90 Y around it: translate, pivots, world points.


### 810_ek_bake_channel_sample2: PASS

bakeResults on one channel of a constrained cube, -sampleBy 2 over 1:9, constraint kept.

Issues: #128, #469


- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: drv.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 811_ek_step_key_next_prev: PASS

Playback > Next / Previous Key (findKeyframe -which next / previous from frame 7) and first / last.

Issues: #467


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 812_ek_step_key_wrap: PASS

findKeyframe -which next from the last key wraps to the first; -which previous from the first wraps to the last.

Issues: #467


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 813_rc_character_options: PASS

Control > Create Character Set (option box defaults: exclude visibility and scale): members.

Issues: #103, #104


### 814_rc_character_all_keyable: PASS

character -name hero on a cube with no excludes: every keyable channel (translate, rotate, scale, visibility).

Issues: #103, #104


### 815_rc_character_channels: PASS

character box.tx box.ry -name hero: a character set from two channels.

Issues: #103, #104


### 816_rc_character_add_remove: PASS

Add to Character Set (a sphere's translate) and Remove from Character Set (box.tx).

Issues: #103, #104


### 817_rc_character_select_members: PASS

Control > Select Character Set Members: select the objects of the set's members.

Issues: #103, #104


### 818_rc_character_key: PASS

setKeyframe on the character set at 1 and 10 (box moved): every member channel keyed.

Issues: #103, #104


### 819_rc_rivet_vertex: PASS

Constrain > Rivet on a plane vertex (2027 uvPin): a locator at the vertex.

Issues: #112, #280


- note: mel:Rivet is not in the kit's cmds shim: run through the harness stand-in allset.rivet (Constrain > Rivet: a uvPin node driving a new pinOutput locator per selected component)

### 81_move_relative_os_ws: PASS

move -r -os and move -r -ws on a rotated cube: translate after each.


### 820_rc_rivet_face: PASS

Constrain > Rivet on a plane face: a locator at the face centre.

Issues: #112, #280


- note: mel:Rivet is not in the kit's cmds shim: run through the harness stand-in allset.rivet (Constrain > Rivet: a uvPin node driving a new pinOutput locator per selected component)

### 821_rc_rivet_follows: PASS

Rivet on a vertex, then move that vertex up 1 and the plane 3 in x: the locator follows.

Issues: #112, #280


- note: mel:Rivet is not in the kit's cmds shim: run through the harness stand-in allset.rivet (Constrain > Rivet: a uvPin node driving a new pinOutput locator per selected component)

### 822_rc_proximity_pin: PASS

Constrain > Proximity Pin (plane then locator selected), then move the plane: pinned locator's world position.

Issues: #112, #280


- note: mel:ProximityPin is not in the kit's cmds shim: run through the harness stand-in allset.proximity_pin (Constrain > Proximity Pin, default options)

### 823_rc_closest_point: PASS

Constrain > Closest Point (sphere then locator selected): the point on the sphere nearest (3, 0.5, 0.4).

Issues: #112, #280


- note: mel:ClosestPointOn is not in the kit's cmds shim: run through the harness stand-in allset.closest_point (Constrain > Closest Point: cpConstraintIn / cpConstraintPos locators)

### 824_rc_remove_target_cmd: PASS

pointConstraint with two targets, then -remove tgtB: one target, box at tgtA.

Issues: #112, #280


### 825_rc_remove_target_menu: PASS

Constrain > Remove Target (tgtB and box selected) on a parentConstraint with two targets.

Issues: #112, #280


- note: mel:RemoveConstraintTarget is not in the kit's cmds shim: run through the harness stand-in allset.remove_constraint_target (Constrain > Remove Target)

### 826_rc_remove_last_target: PASS

Remove Target on an orientConstraint's only target: the constraint node remains with no targets.

Issues: #112, #280


- note: mel:RemoveConstraintTarget is not in the kit's cmds shim: run through the harness stand-in allset.remove_constraint_target (Constrain > Remove Target)

### 82_rotate_relative_pivot: PASS

rotate -r 0 90 0 -p 1 0 0 on a cube at the origin, then rotate -r -os on a child.


### 830_me_bool_diff_ba: PASS

Mesh > Booleans > Difference (B - A): polyCBoolOp difference with the second-selected mesh first.


### 831_me_unsmooth: LIMIT

Mesh > Unsmooth (polyUnsmooth -divisionLevels 1) on a cube smoothed once: back to 8 vertices.

- boxShape: same faces, different face ids (6 of 6 faces; Maya->ours 0->5, 1->2, 2->3, 3->0, 4->1, 5->4)
- boxShape: same edges, different edge ids (12 of 12 edges)

- note: known limit: same 8 points, 6 faces and 12 edges as Maya; only the numbering differs. probes/p55: Maya's polyUnsmooth keeps a 2x2 plane's face order but scrambles closed meshes (cube faces in old order 5,2,3,0,1,4, a 5-sided cylinder 3,4,6,2,5,0,1) with start corners that follow no face-point, corner-walk, swap-remove or edge-discovery order tested (scratch simulations in round 8); the kit numbers faces by their first quad

### 832_me_transfer_shading_sets: PASS

Mesh > Transfer Shading Sets (default options) from a red-shaded cube to a sphere.


### 833_me_smooth_proxy: LIMIT

Mesh > Smooth Proxy > Subdiv Proxy (default options) on a cube: proxy group and smoothed mesh.

- query out_sel: Maya ('boxShape'), ours ('box', 'box1')

- note: ls -sl: Maya ['boxShape', 'box1.f[0:23]'], ours ['box', 'box1']
- note: known limit: design decision pending with the user: the kit's Subdiv Proxy is one object (the cage mesh + a Subsurf modifier, operators/global_keys4.py proxy_action), Maya makes a second smoothed mesh box1 (polySmoothProxy) and groups both under boxSmoothProxyGroup; matching needs a two-object proxy redesign, not done here

### 834_em_detach_vertex: PASS

Edit Mesh > Detach on one vertex of a 2x2x2 cube (polySplitVert): 4 new vertices.


### 835_em_detach_edge: LIMIT

Edit Mesh > Detach on one edge of a 2x2x2 cube (polySplitEdge).

- boxShape UV count: Maya 40, ours 39

- note: known limit: Maya gives coincident UVs separate ids; Blender's per-corner UVs can't (only the UV count differs)

### 836_em_merge_to_center: PASS

Edit Mesh > Merge to Center on three vertices of a 2x2x2 cube.


### 837_em_average_vertices: PASS

Edit Mesh > Average Vertices (polyAverageVertex -iterations 10) on all vertices of a 2x2x2 cube.


- note: ls -sl: Maya ['box', 'box.vtx[0:25]'], ours ['box.vtx[0:25]']

### 838_em_average_vertices_some: PASS

Edit Mesh > Average Vertices (10 iterations) on one raised vertex of a 4x4 plane.


- note: ls -sl: Maya ['grid', 'grid.vtx[12]'], ours ['grid.vtx[12]']

### 839_em_chamfer_vertex: PASS

Edit Mesh > Chamfer Vertices (width 0.25, delete face off) on a cube corner.


### 83_scale_pivot: PASS

scale -r 2 2 2 -p 1 0 0 on a cube, then scale -a 1 3 1.


### 840_em_spin_edge_backward: PASS

Edit Mesh > Spin Edge Backward (polySpinEdge -offset -1) on an inner edge of a 2x2 plane.


- note: ls -sl: Maya ['p', 'p.e[7]'], ours ['p']

### 841_em_duplicate_face: PASS

Edit Mesh > Duplicate (polyChipOff -duplicate 1 then polySeparate, the menu's default chain) on a cube's top face.


### 842_em_extract: PASS

Edit Mesh > Extract (polyChipOff -duplicate 0 then polySeparate, the menu's default chain) on a cube's top face.


### 843_mt_create_polygon: PASS

Mesh Tools > Create Polygon (polyCreateFacet) with four points: one quad.


### 844_mt_create_polygon_pentagon: PASS

Mesh Tools > Create Polygon (polyCreateFacet) with five points in the XY plane.


### 845_mt_target_weld: PASS

Mesh Tools > Target Weld (polyMergeVertex -mergeToComponents) vertex 0 onto vertex 1 of a plane.


- note: ls -sl: Maya ['grid', 'grid.vtx[0]'], ours ['grid']

### 846_mt_make_hole: LIMIT

Mesh Tools > Make Hole (polyMergeFacet, default merge mode) of a small face into a big face of one mesh.

- query out_counts: Maya {'vertex': 8, 'face': 1}, ours {'vertex': 8, 'face': 4}
- mShape edges: Maya 8, ours 12
- mShape faces: Maya 1, ours 4

- note: known limit: Blender has no faces with holes

### 847_md_average_normals: PASS

Mesh Display > Average (polyAverageNormal, distance 0.1, prenormalize) on a cube: averaged vertex normals.


### 848_md_conform_normals: PASS

Mesh Display > Conform (polyNormal -normalMode 2) after one face of a cube was reversed.


- note: ls -sl: Maya ['box', 'box.f[2]'], ours ['box']

### 849_md_set_to_face: PASS

Mesh Display > Set to Face (polySetToFaceNormal) on a sphere: face normals on every corner.


### 84_align_objects: PASS

Modify > Snap Align Objects > Align Objects (align -x min -atl): left sides of two cubes to the last one.


### 850_md_lock_normals: PASS

Mesh Display > Lock Normals (polyNormalPerVertex -freezeNormal) then a vertex moved: normals stay.


### 851_md_unlock_normals: PASS

Mesh Display > Unlock Normals (polyNormalPerVertex -unFreezeNormal) after a set normal.


### 852_md_soften_harden_30: PASS

Mesh Display > Soften/Harden Edges (polySoftEdge -angle 30) on a 20-sided cylinder.


- note: ls -sl: Maya ['cyl', 'cyl.e[*]'], ours ['cyl']

### 853_md_apply_color: PASS

Mesh Display > Apply Color (polyColorPerVertex 0.5 grey, alpha 1) on a cube.


### 854_md_color_set_create: PASS

Mesh Display > Create Empty Set (polyColorSet -create) on a cube.


### 855_md_color_set_delete: PASS

Mesh Display > Delete Current Set (polyColorSet -delete) with two colour sets.


### 856_md_color_set_rename: PASS

Mesh Display > Rename Current Set (polyColorSet -rename) colorSet1 -> paint.


### 857_md_display_colors: PASS

Mesh Display > Toggle Display Colors Attribute: the shape's displayColors on.


### 858_uv_auto_seams: PASS

UV > Auto Seams (u3dAutoSeam -splitShells 0 -projectionMethod 1) on a sphere: UV count.


### 859_uv_delete_uvs: PASS

UV > Delete UVs (polyMapDel) on one face of a cube.


- note: ls -sl: Maya ['box', 'box.f[0]'], ours ['box']

### 85_match_transform: PASS

Modify > Match Transformations > Match All (matchTransform) of a cube onto a moved, rotated, scaled locator.

Issues: #338


### 860_uv_delete_uvs_all: PASS

UV > Delete UVs (polyMapDel) on the whole plane.


- note: ls -sl: Maya ['grid', 'grid.f[0:15]'], ours ['grid']

### 861_uv_merge_uvs: PASS

UV > Merge UVs (polyMergeUV -distance 0.01) after cutting a plane's inner edge.


- note: ls -sl: Maya ['grid', 'grid.map[0:24]'], ours ['grid']

### 862_uv_sew_uv_edges: PASS

UV > Sew UV Edges (polyMapSew) on a cut inner edge of a plane.


- note: ls -sl: Maya ['grid', 'grid.e[12]'], ours ['grid']

### 863_uv_cut_uv_edges: PASS

UV > Cut UV Edges (polyMapCut) on two inner edges of a plane: UV count.


- note: ls -sl: Maya ['grid', 'grid.e[12:13]'], ours ['grid']

### 864_uv_split_uvs: PASS

UV > Split UVs on one inner UV of a plane (cut around the UV).


### 865_uv_contour_stretch: PASS

UV > Contour Stretch (polyContourProjection, defaults) on a 4x4 plane.


- note: ls -sl: Maya ['grid', 'grid.f[0:15]'], ours ['grid']

### 866_uv_camera_based: PASS

UV > Camera-based (polyProjection -type Planar -md p from the front camera) on a cube.


- note: ls -sl: Maya ['box', 'box.f[0:5]', 'polyPlanarProj1'], ours ['box', 'polyPlanarProj1']

### 867_mo_match_translation: PASS

Modify > Match Transformations > Match Translation (matchTransform -pos) of a cube to a moved, rotated, scaled locator.


### 868_mo_match_rotation: PASS

Modify > Match Transformations > Match Rotation (matchTransform -rot) of a cube to a moved, rotated, scaled locator.


### 869_mo_match_scaling: PASS

Modify > Match Transformations > Match Scaling (matchTransform -scl) of a cube to a moved, rotated, scaled locator.


### 86_match_translate_pivot: PASS

matchTransform -pos only, with a moved pivot on the source (pivots flag).


### 870_mo_match_pivots: PASS

Modify > Match Transformations > Match Pivots (matchTransform -piv) of a cube to a sphere with a moved pivot.


### 871_mo_zero_pivot: PASS

Modify > Zero Pivot (xform -zeroTransformPivots) on a cube with a moved pivot.


### 872_mo_reorder_rotation: PASS

Modify > Reorder Rotation (xform -rotateOrder zxy -preserve) keeps the orientation.


### 873_mo_add_attribute: PASS

Modify > Add Attribute (addAttr float, min 0, max 10, default 1, keyable).


### 874_mo_edit_attribute: PASS

Modify > Edit Attribute (addAttr -edit -max 20 -defaultValue 5) on a user attribute.


### 875_mo_delete_attribute: PASS

Modify > Delete Attribute (deleteAttr) of one of two user attributes.


### 876_mo_poly_edges_to_curve: PASS

Modify > Convert > Polygon Edges to Curve (polyToCurve -form 2 -degree 3) on a cylinder's cap ring.


### 877_mo_nurbs_to_bezier: PASS

Modify > Convert > NURBS Curve to Bezier (nurbsCurveToBezier) on a 4-CV curve.


### 878_mo_geometry_to_bbox: PASS

Modify > Convert > Geometry to Bounding Box (geomToBBox -single, suffix _BBox) on a sphere.


### 879_ed_delete_history: LIMIT

Edit > Delete by Type > History (delete -ch) on a bevelled cube: inputs gone, shape kept.

- boxShape UV count: Maya 38, ours 16

- note: known limit: Maya keeps the 22 UVs polyBevel3 leaves unused (38 UV ids, 16 on faces); Blender stores UVs per face corner, it can't hold unused ones (every face's UVs match)

### 87_parent_relative: PASS

parent -r keeps the local values (the child jumps), parent -a (default) keeps the world position.


### 880_ed_delete_all_history: PASS

Edit > Delete All by Type > History (delete -all -ch) with two meshes with history.


- note: ls -sl: Maya ['ballB', 'ballB.f[0:759]'], ours ['ballB']

### 881_ed_delete_nondeformer_history: PASS

Edit > Delete by Type > Non-Deformer History (bakePartialHistory -prePostDeformers) on a bevelled, clustered cube.


### 882_ed_delete_channels: PASS

Edit > Delete by Type > Channels (delete -channels) on a keyed cube.


### 883_ed_delete_static_channels: PASS

Edit > Delete by Type > Static Channels (delete -staticChannels): flat curves removed, animated kept.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 884_ed_delete_constraints: PASS

Edit > Delete by Type > Constraints (delete -constraints) on a parent-constrained cube: pose kept.


### 885_ed_delete_motion_paths: PASS

Edit > Delete by Type > Motion Paths (delete -motionPaths) on a cube on a path.


### 886_ed_delete_all_channels: PASS

Edit > Delete All by Type > Channels (delete -all -channels) with two keyed objects.


### 887_ed_delete_all_static_channels: PASS

Edit > Delete All by Type > Static Channels (delete -all -staticChannels).


- note: boxA.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 888_ed_delete_all_constraints: PASS

Edit > Delete All by Type > Constraints (delete -all -constraints) with point and orient constraints.


### 889_ed_delete_all_motion_paths: PASS

Edit > Delete All by Type > Motion Paths (delete -all -motionPaths).


### 88_parent_scaled: PASS

parent under a uniformly scaled, rotated group and back to the world: translate / rotate / scale.


### 890_ed_delete_all_joints: PASS

Edit > Delete All by Type > Joints (DeleteAllJoints).


- note: mel:DeleteAllJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Joints menu operator (runtime command DeleteAllJoints)

### 891_ed_delete_all_ik_handles: PASS

Edit > Delete All by Type > IK Handles (DeleteAllIKHandles).


- note: mel:DeleteAllIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > IK Handles menu operator (runtime command DeleteAllIKHandles)

### 892_ed_delete_all_clusters: PASS

Edit > Delete All by Type > Clusters (DeleteAllClusters).


- note: mel:DeleteAllClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Clusters menu operator (runtime command DeleteAllClusters)

### 893_ed_delete_all_lattices: PASS

Edit > Delete All by Type > Lattices (DeleteAllLattices).


- note: mel:DeleteAllLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Lattices menu operator (runtime command DeleteAllLattices)

### 894_ed_delete_all_nonlinears: PASS

Edit > Delete All by Type > Nonlinears (DeleteAllNonLinearDeformers).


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

### 898_ed_duplicate_with_transform: PASS

Edit > Duplicate with Transform (duplicate -smartTransform) repeated: copies step by the same offset.


### 899_ed_unparent: PASS

Edit > Unparent (parent -world) of a child under a moved, rotated group: world pose kept.


### 89_ungroup: PASS

Edit > Ungroup a moved, rotated group of two cubes (preserve position): children's values and parents.


### 900_ed_undo_redo: PASS

Edit > Undo / Redo (undo, redo) of a move.


### 901_cr_poly_disc: PASS

Create > Polygon Primitives > Polygon Disc (polyDisc -sides 3 -subdivisionMode 4 -subdivisions 3).


### 902_cr_poly_disc_quads: PASS

Create > Polygon Primitives > Polygon Disc (polyDisc -sides 6 -subdivisionMode 0, radius 2).


### 903_cr_poly_gear: PASS

Create > Polygon Primitives > Gear (polyGear, menu defaults).


### 904_cr_soccer_ball: PASS

Create > Polygon Primitives > Soccer Ball (polyPrimitive -polyType 0, radius 1).


### 905_cr_super_ellipse: PASS

Create > Polygon Primitives > Super Ellipse (polySuperShape -shape SuperEllipse, 16 x 16).


### 906_cr_spherical_harmonics: PASS

Create > Polygon Primitives > Spherical Harmonics (polySuperShape -shape SphericalHarmonics, 16 x 16).


### 907_cr_ultra_shape: PASS

Create > Polygon Primitives > Ultra Shape (polySuperShape -shape UltraShape, 16 x 16).


### 908_cr_area_light: PASS

Create > Lights > Area Light (default intensity and colour).


- note: mel:CreateAreaLight is not in the kit's cmds shim: run through the harness stand-in the kit's Create > Lights > Area Light menu operator (runtime command CreateAreaLight)

### 909_cr_empty_group: PASS

Create > Empty Group (group -empty) twice: null1, null2 at the origin.


### 90_ungroup_nested: PASS

Ungroup an inner group: its children move up to the outer group.


### 910_cr_set: PASS

Create > Sets > Set (sets on the selection) of two cubes.


### 911_cr_quick_select_set: PASS

Create > Sets > Quick Select Set (sets -text gCharacterSet) of a cube and a sphere.


### 912_cr_ep_curve: PASS

Create > Curve Tools > EP Curve Tool result (curve -editPoint, degree 3) through four points.


### 913_cr_cv_curve: PASS

Create > Curve Tools > CV Curve Tool result (curve -point, degree 3) with five CVs.


### 914_cr_bezier_curve: PASS

Create > Curve Tools > Bezier Curve Tool result (curve -bezier) with two segments.


### 915_cr_distance_tool: PASS

Create > Measure Tools > Distance Tool (distanceDimension) between (0,0,0) and (3,4,0).


- note: ls -sl: Maya ['locatorShape2', 'distanceDimension1'], ours ['locator2', 'distanceDimension1']

### 916_cr_annotation: PASS

Create > Annotation (annotate) on a cube with text 'hello'.


### 917_se_all_by_type_joints: PASS

Select > All by Type > Joints (SelectAllJoints) in a mixed scene.


- note: mel:SelectAllJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Joints menu operator (runtime command SelectAllJoints)

### 918_se_all_by_type_transforms: PASS

Select > All by Type > Transforms (SelectAllTransforms) in a mixed scene.


### 919_se_all_by_type_geometry: PASS

Select > All by Type > Geometry (SelectAllGeometry) in a mixed scene.


- note: mel:SelectAllGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Geometry menu operator (runtime command SelectAllGeometry)

### 91_instance: PASS

Edit > Duplicate Special instance (cmds.instance), move it, then move a vertex of the original: the instance follows.


### 920_se_all_by_type_nurbs_curves: PASS

Select > All by Type > NURBS Curves (SelectAllNURBSCurves) in a mixed scene.


- note: mel:SelectAllNURBSCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > NURBS Curves menu operator (runtime command SelectAllNURBSCurves)

### 921_se_all_by_type_nurbs_surfaces: PASS

Select > All by Type > NURBS Surfaces (SelectAllNURBSSurfaces) in a mixed scene.


- note: mel:SelectAllNURBSSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > NURBS Surfaces menu operator (runtime command SelectAllNURBSSurfaces)

### 922_se_all_by_type_polygon_geometry: PASS

Select > All by Type > Polygon Geometry (SelectAllPolygonGeometry) in a mixed scene.


- note: mel:SelectAllPolygonGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Polygon Geometry menu operator (runtime command SelectAllPolygonGeometry)

### 923_se_all_by_type_cameras: PASS

Select > All by Type > Cameras (SelectAllCameras) in a mixed scene.


### 924_se_all_by_type_lights: PASS

Select > All by Type > Lights (SelectAllLights) in a mixed scene.


- note: mel:SelectAllLights is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Lights menu operator (runtime command SelectAllLights)

### 925_se_all_by_type_ik_handles: PASS

Select > All by Type > IK Handles (SelectAllIKHandles).


- note: mel:SelectAllIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > IK Handles menu operator (runtime command SelectAllIKHandles)

### 926_se_all_by_type_clusters: PASS

Select > All by Type > Clusters (SelectAllClusters).


- note: mel:SelectAllClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Clusters menu operator (runtime command SelectAllClusters)

### 927_se_all_by_type_lattices: PASS

Select > All by Type > Lattices (SelectAllLattices).


- note: mel:SelectAllLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All by Type > Lattices menu operator (runtime command SelectAllLattices)

### 928_se_all_by_type_wires: PASS

Select > All by Type > Wires (SelectAllWires).


### 929_se_all: PASS

Select > All (SelectAll) with a cube, a sphere and a locator.


- note: mel:SelectAll is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All menu operator (runtime command SelectAll)

### 92_duplicate_rr: LIMIT

duplicate -rr of a group with a child, then duplicate -rr of a moved cube three times (Duplicate with Transform style).

- query out_dup_children: Maya ('pCube1'), ours ('pCube2')
- transforms missing in ours: |grp|pCube1
- transforms only in ours: pCube2
- pCube1 parent: Maya 'grp1', ours 'grp'
- mesh pCubeShape2 only in ours

- note: known limit: two Blender objects can't share a name

### 930_se_deselect_all: PASS

Select > Deselect All (select -clear) after selecting two cubes.


### 931_se_hierarchy: PASS

Select > Hierarchy (select -hierarchy) on a group of two cubes, one nested.


### 932_se_similar: PASS

Select > Similar (SelectSimilar) with a cube selected among cubes, a sphere and a locator.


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

### 939_se_convert_uvs: PASS

Select > Convert Selection > To UVs (ConvertSelectionToUVs) from grid.f[5].


- note: mel:ConvertSelectionToUVs is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UVs menu operator (runtime command ConvertSelectionToUVs)

### 93_mirror_scale_freeze: PASS

Mirror by scale -1 X, then Freeze Transformations: normals and vertex order of the frozen mesh.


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

### 946_se_convert_uv_shell: PASS

Select > Convert Selection > To UV Shell (ConvertSelectionToUVShell) from grid.map[6].


- note: mel:ConvertSelectionToUVShell is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UV Shell menu operator (runtime command ConvertSelectionToUVShell)

### 947_se_convert_uv_shell_border: PASS

Select > Convert Selection > To UV Shell Border (ConvertSelectionToUVShellBorder) from grid.map[6].


- note: mel:ConvertSelectionToUVShellBorder is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UV Shell Border menu operator (runtime command ConvertSelectionToUVShellBorder)

### 948_se_convert_uv_perimeter: PASS

Select > Convert Selection > To UV Perimeter (ConvertSelectionToUVPerimeter) from grid.f[5:6].


- note: mel:ConvertSelectionToUVPerimeter is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UV Perimeter menu operator (runtime command ConvertSelectionToUVPerimeter)

### 949_se_convert_uv_edge_loop: PASS

Select > Convert Selection > To UV Edge Loop (ConvertSelectionToUVEdgeLoop) from grid.e[16].


- note: mel:ConvertSelectionToUVEdgeLoop is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To UV Edge Loop menu operator (runtime command ConvertSelectionToUVEdgeLoop)

### 94_uv_cylindrical: PASS

UV > Cylindrical (polyCylindricalProjection) on every face of a default cylinder.

Issues: #442


- note: ls -sl: Maya ['pCylinder1', 'pCylinder1.f[0:21]'], ours ['pCylinder1']

### 950_se_convert_edge_loop: PASS

Select > Convert Selection > To Edge Loop (SelectEdgeLoopSp) from grid.e[16].


- note: mel:SelectEdgeLoopSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Loop menu operator (runtime command SelectEdgeLoopSp)

### 951_se_convert_edge_ring: PASS

Select > Convert Selection > To Edge Ring (SelectEdgeRingSp) from grid.e[16].


- note: mel:SelectEdgeRingSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Ring menu operator (runtime command SelectEdgeRingSp)

### 952_se_curve_all_cvs: PASS

Select > All CVs (SelectCurveCVsAll) on a 5-CV curve.


- note: mel:SelectCurveCVsAll is not in the kit's cmds shim: run through the harness stand-in the kit's Select > All CVs menu operator (runtime command SelectCurveCVsAll)

### 953_se_curve_first_cv: PASS

Select > First CV (SelectCurveCVsFirst) on a 5-CV curve.


- note: mel:SelectCurveCVsFirst is not in the kit's cmds shim: run through the harness stand-in the kit's Select > First CV menu operator (runtime command SelectCurveCVsFirst)

### 954_se_curve_last_cv: PASS

Select > Last CV (SelectCurveCVsLast) on a 5-CV curve.


- note: mel:SelectCurveCVsLast is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Last CV menu operator (runtime command SelectCurveCVsLast)

### 955_se_cv_selection_boundary: PASS

Select > CV Selection Boundary (nurbsSelect -borderSelection) on a NURBS plane's CV block.


- note: mel:SelectCVSelectionBoundary is not in the kit's cmds shim: run through the harness stand-in the kit's Select > CV Selection Boundary menu operator (runtime command SelectCVSelectionBoundary)

### 956_se_surface_border: PASS

Select > Surface Border on a NURBS plane.


- note: mel:SelectSurfaceBorder is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Surface Border menu operator (runtime command SelectSurfaceBorder)

### 957_de_nonlinear_flare: PASS

Deform > Nonlinear > Flare (nonLinear -type flare, curve=0.5) on a 4-unit cylinder: deformed points.


### 958_de_nonlinear_sine: PASS

Deform > Nonlinear > Sine (nonLinear -type sine, amplitude=0.3, wavelength=1) on a 4-unit cylinder: deformed points.


### 959_de_nonlinear_squash: PASS

Deform > Nonlinear > Squash (nonLinear -type squash, factor=-0.5) on a 4-unit cylinder: deformed points.


### 95_uv_spherical: PASS

UV > Spherical (polySphericalProjection) on every face of a 8x6 sphere.

Issues: #442


- note: ls -sl: Maya ['pSphere1', 'pSphere1.f[0:47]'], ours ['pSphere1']

### 960_de_nonlinear_wave: PASS

Deform > Nonlinear > Wave (nonLinear -type wave, amplitude=0.2, wavelength=1) on a 4-unit cylinder: deformed points.


### 961_de_point_on_curve: PASS

Deform > Point On Curve (pointCurveConstraint, history on) on edit point 1 of a curve, locator moved.


### 962_sk_insert_joint: PASS

Skeleton > Insert Joints (insertJoint) under j1: a joint halfway to j2.


### 963_sk_remove_joint: PASS

Skeleton > Remove Joints (removeJoint j2): j3 reparented to j1, world position kept.


- note: removeJoint is not in the kit's cmds shim: run through the harness stand-in allset.remove_joint (Skeleton > Remove Joints)

### 964_sk_connect_joint: PASS

Skeleton > Connect Joint (connectJoint -connectMode) of a second chain's root to j3.


### 965_sk_connect_joint_parent: PASS

Skeleton > Connect Joint (connectJoint -parentMode) of a second chain's root under j3.


### 966_sk_disconnect_joint: PASS

Skeleton > Disconnect Joint (disconnectJoint j2): j2 becomes a new root.


### 967_sk_reroot: PASS

Skeleton > Reroot Skeleton (reroot j2): j2 becomes the root.


### 968_sk_label_sides: PASS

Skeleton > Joint Labelling > Label Left / Right / Center / None (joint side attribute).


### 969_sk_label_types: PASS

Skeleton > Joint Labelling > Label Root ... Foot Thumb (joint type attribute, one joint each).


### 96_uv_cut: PASS

UV > Cut (polyMapCut) on the cube's front top edge: UV count and per-corner UVs.


- note: ls -sl: Maya ['pCube1', 'pCube1.e[1]'], ours ['pCube1']

### 970_sk_ik_spline: PASS

Skeleton > Create IK Spline Handle (ikHandle -solver ikSplineSolver, auto curve) on a 4-joint chain.


### 971_sk_set_preferred_angle: PASS

Skeleton > Set Preferred Angle (joint -edit -setPreferredAngles -children) after bending j2.


### 972_sk_assume_preferred_angle: PASS

Skeleton > Assume Preferred Angle (joint -edit -assumePreferredAngles -children).


### 973_sk_disable_ik_handle: PASS

Skeleton > Disable Selected IK Handles (ikHandle -edit -disableHandles) then the handle moved.


### 974_sk_enable_ik_handle: PASS

Skeleton > Enable Selected IK Handles (ikHandle -edit -enableHandles) after disabling.


### 975_sn_unbind: PASS

Skin > Unbind Skin (default options) on a bound cylinder after bending j2.


- note: mel:DetachSkin is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Unbind Skin menu operator (runtime command DetachSkin)

### 976_sn_go_to_bind_pose: PASS

Skin > Go to Bind Pose (dagPose -restore -global -bindPose) after bending j2.


### 977_sn_smooth_weights: PASS

Skin > Smooth Skin Weights (default options) on all vertices of a bound cylinder.


- note: mel:SmoothSkinWeights is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Smooth Skin Weights menu operator (runtime command SmoothSkinWeights)

### 978_sn_add_influence: PASS

Skin > Edit Influences > Add Influence (skinCluster -addInfluence, weight 0) of a new joint.


### 979_sn_remove_influence: PASS

Skin > Edit Influences > Remove Influence (skinCluster -removeInfluence j3).


### 97_uv_sew: PASS

UV > Move and Sew (polyMapSewMove) on a cube edge that is a UV border (e[10], back bottom left).

Issues: #483, #484


### 980_sn_remove_unused_influences: PASS

Skin > Edit Influences > Remove Unused Influences with one far joint that has no weight.


- note: mel:RemoveUnusedInfluences is not in the kit's cmds shim: run through the harness stand-in the kit's Skin > Edit Influences > Remove Unused Influences menu operator (runtime command RemoveUnusedInfluences)

### 981_sn_reset_default_weights: PASS

Skin > Reset Default Weights (skinPercent -resetToDefault) after setting weights by hand.


### 982_sn_normalize_mode_0: PASS

Skin > Normalize Weights > Disable Weight Normalization (skinCluster.normalizeWeights = 0).


### 983_sn_normalize_mode_2: PASS

Skin > Normalize Weights > Enable Weight Post Normalization (skinCluster.normalizeWeights = 2).


### 984_sn_normalize_mode_1: PASS

Skin > Normalize Weights > Enable Weight Normalization (skinCluster.normalizeWeights = 1).


### 985_sn_normalize_weights: PASS

Skin > Normalize Weights > Normalize Weights (skinCluster -forceNormalizeWeights) after post-mode edits.


### 986_cn_point_on_poly: PASS

Constrain > Point On Poly (pointOnPolyConstraint) of a locator to vertex 2 of a moved plane.


### 987_cn_attach_motion_path: PASS

Constrain > Motion Paths > Attach to Motion Path (pathAnimation, follow, start 1 end 24): position at 12.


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

### 98_uv_cut_sew_planar: PASS

Planar map a 2x2 plane, Cut its middle edges, Move and Sew them back.

Issues: #483, #484, #485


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

### 99_uv_layout_legacy: PASS

polyLayoutUV with default flags on a cube (legacy Layout).

Issues: #486


- note: ls -sl: Maya ['pCube1', 'pCube1.f[*]'], ours ['pCube1']
