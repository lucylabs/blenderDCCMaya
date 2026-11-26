# Maya parity report

Generated 2026-11-24T21:44:49. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T21:43:38).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 1126_dp_show_lights | FAIL | 4 | adapter |  |
| 1127_dp_show_cameras | FAIL | 6 | adapter |  |
| 1129_ed_delete_all_nondeformer_history | FAIL | 2 | adapter |  |
| 1130_ed_delete_all_sg_materials | FAIL | 3 | adapter |  |
| 1131_cr_free_image_plane | FAIL | 5 | adapter |  |
| 1132_ed_delete_all_image_planes | FAIL | 2 | adapter |  |
| 1133_mo_bake_pivot | PASS | 0 | adapter |  |
| 1134_mo_replace_objects | FAIL | 5 | adapter |  |
| 1136_mo_make_live | FAIL | 4 | unsupported |  |
| 1137_me_bool_slice | FAIL | 11 |  |  |
| 1138_me_bool_hole_punch | FAIL | 11 |  |  |
| 1139_me_bool_cut_out | FAIL | 11 |  |  |
| 1140_me_bool_split_edges | FAIL | 11 |  |  |
| 1141_me_conform | FAIL | 1 | adapter |  |
| 1142_me_clipboard_uvs | FAIL | 2 | adapter |  |
| 1143_em_symmetrize | FAIL | 1 | unsupported |  |
| 1144_em_flip | FAIL | 1 | unsupported |  |
| 1145_em_transform_face | FAIL | 5 |  |  |
| 1146_em_transform_vertex | PASS | 0 |  |  |
| 1147_cv_align | FAIL | 2 | adapter |  |
| 1148_cv_cut | FAIL | 7 | adapter |  |
| 1150_cn_set_rest_position | FAIL | 2 | adapter |  |
| 1151_ct_tag_controller | FAIL | 3 | unsupported |  |
| 1152_ct_parent_controller | FAIL | 4 | unsupported |  |
| 1153_ct_subcharacter | FAIL | 3 |  |  |
| 1154_ky_hold_current_keys | FAIL | 3 | adapter |  |
| 1155_ky_set_ikfk_key | FAIL | 32 | adapter |  |
| 1156_sk_label_from_names | FAIL | 1 | adapter |  |
| 1157_sk_rename_from_labels | FAIL | 4 | adapter |  |
| 1158_sk_show_all_labels | PASS | 0 | adapter |  |
| 1159_sk_hide_all_labels | PASS | 0 | adapter |  |
| 1160_sk_toggle_selected_labels | PASS | 0 | adapter |  |
| 1161_vi_animation_snapshot | FAIL | 23 | adapter |  |
| 1164_ls_assign_new_material | PASS | 0 |  |  |
| 1165_ls_assign_existing_material | FAIL | 1 |  |  |
| 1166_rs_resolution | PASS | 0 |  |  |
| 1167_rs_frame_range | PASS | 0 |  |  |
| 1168_rs_defaults | PASS | 0 |  |  |
| 1169_rs_file_prefix | PASS | 0 |  |  |
| 1170_rs_renderable_camera | FAIL | 2 |  |  |
| 1171_ge_tangent_autoease | FAIL | 4 |  |  |
| 1172_ge_tangent_automix | FAIL | 4 |  |  |
| 1173_ge_tangent_autocustom | FAIL | 4 |  |  |
| 1174_ge_tangent_auto | PASS | 0 |  |  |
| 1175_ge_tangent_stepnext | FAIL | 3 |  |  |
| 1176_ge_tangent_fixed | PASS | 0 |  |  |
| 1177_ge_tangent_plateau | PASS | 0 |  |  |
| 1178_ge_tangent_step | PASS | 0 |  |  |
| 1179_ge_tangent_flat | PASS | 0 |  |  |
| 1180_ge_tangent_linear | PASS | 0 |  |  |
| 1181_ge_tangent_clamped | PASS | 0 |  |  |
| 1182_ge_tangent_spline | PASS | 0 |  |  |
| 1183_ge_in_tangent_linear | PASS | 0 |  |  |
| 1184_ge_in_tangent_flat | FAIL | 3 |  |  |
| 1185_ge_in_tangent_plateau | PASS | 0 |  |  |
| 1186_ge_in_tangent_spline | PASS | 0 |  |  |
| 1187_ge_out_tangent_linear | PASS | 0 |  |  |
| 1188_ge_out_tangent_flat | PASS | 0 |  |  |
| 1189_ge_out_tangent_step | PASS | 0 |  |  |
| 1190_ge_out_tangent_clamped | PASS | 0 |  |  |
| 1191_ge_default_in_linear | PASS | 0 |  |  |
| 1192_ge_default_out_flat | PASS | 0 |  |  |
| 1193_ge_default_out_step | PASS | 0 |  |  |
| 1194_ge_default_in_clamped | PASS | 0 |  |  |
| 1195_ge_break_tangents | FAIL | 4 |  |  |
| 1196_ge_unify_tangents | FAIL | 3 |  |  |
| 1197_ge_weighted_tangents | FAIL | 2 |  |  |
| 1198_ge_nonweighted_tangents | PASS | 0 |  |  |
| 1199_ge_free_tangent_length | FAIL | 4 |  |  |
| 1200_ge_lock_tangent_length | FAIL | 1 |  |  |
| 1201_ge_pre_infinity_cycle_offset | PASS | 0 |  |  |
| 1202_ge_post_infinity_constant | PASS | 0 |  |  |
| 1203_ge_post_infinity_cycle | PASS | 0 |  |  |
| 1204_ge_pre_infinity_linear | PASS | 0 |  |  |
| 1205_ge_filter_simplify | FAIL | 5 |  |  |
| 1206_ge_filter_resample | FAIL | 6 |  |  |
| 1207_ge_filter_keyreducer | FAIL | 3 |  |  |
| 1208_ge_filter_butterworth | FAIL | 5 |  |  |
| 1209_ge_filter_gaussian | FAIL | 3 |  |  |
| 1210_ge_filter_peakremover | FAIL | 5 |  |  |
| 1211_ge_mute_channel | PASS | 0 |  |  |
| 1212_ge_unmute_channel | PASS | 0 |  |  |
| 1213_ge_lock_channel | PASS | 0 |  |  |
| 1214_ge_unlock_channel | PASS | 0 |  |  |
| 1215_ge_bake_channel | PASS | 0 |  |  |
| 1216_ge_rot_interp_quaternionslerp | FAIL | 8 | adapter |  |
| 1217_ge_rot_interp_none | PASS | 0 | adapter |  |
| 1218_ge_cut_range | PASS | 0 |  |  |
| 1219_ge_delete_range | PASS | 0 |  |  |
| 1220_ge_copy_paste_merge | PASS | 0 |  |  |
| 1221_ge_paste_insert | PASS | 0 |  |  |
| 1222_ge_scale_keys | PASS | 0 |  |  |
| 1223_ds_scale_keys_range | PASS | 0 |  |  |
| 1224_ds_snap_keys | PASS | 0 |  |  |
| 1225_ge_convert_breakdown | PASS | 0 |  |  |
| 1226_ge_convert_key | PASS | 0 |  |  |
| 1227_ds_insert_keys | PASS | 0 |  |  |
| 1228_ds_move_keys | PASS | 0 |  |  |
| 1229_uve_planar_sphere | FAIL | 10 |  |  |
| 1230_uve_cylindrical_cylinder | FAIL | 4 |  |  |
| 1231_uve_spherical_sphere | FAIL | 12 |  |  |
| 1232_uve_automatic_torus | PASS | 0 |  |  |
| 1233_uve_contour_stretch_plane | FAIL | 12 | adapter |  |
| 1234_uve_flip_u | FAIL | 10 |  |  |
| 1235_uve_flip_v_local | PASS | 0 |  |  |
| 1236_uve_rotate_90 | PASS | 0 |  |  |
| 1237_uve_normalize | PASS | 0 |  |  |
| 1238_uve_unitize | FAIL | 11 | adapter |  |
| 1239_uve_layout_sphere | PASS | 0 |  |  |
| 1240_uve_unfold_cylinder | FAIL | 10 |  |  |
| 1241_uve_optimize_plane | FAIL | 10 |  |  |
| 1242_uve_straighten_border | PASS | 0 |  |  |
| 1243_uve_pin_selection | FAIL | 2 | unsupported |  |
| 1244_uve_unpin_all | FAIL | 3 | unsupported |  |
| 1245_uve_unpin_selection | FAIL | 2 | unsupported |  |
| 1246_uve_invert_pinning | FAIL | 2 | unsupported |  |
| 1247_uve_cut_sphere | FAIL | 10 |  |  |
| 1248_uve_sew_cylinder | FAIL | 2 | adapter |  |
| 1249_uve_move_and_sew | PASS | 0 |  |  |
| 1250_uve_merge_uvs | FAIL | 4 | adapter |  |
| 1251_uve_auto_seams_torus | FAIL | 1 |  |  |
| 1252_uve_create_uv_shell | FAIL | 6 | adapter |  |
| 1253_uve_uvset_create | PASS | 0 |  |  |
| 1254_uve_uvset_copy | PASS | 0 |  |  |
| 1255_uve_uvset_rename | FAIL | 1 |  |  |
| 1256_uve_uvset_delete | PASS | 0 |  |  |
| 1257_hs_checker | PASS | 0 |  |  |
| 1258_hs_file | PASS | 0 |  |  |
| 1259_hs_fractal | FAIL | 5 |  |  |
| 1260_hs_grid | FAIL | 5 |  |  |
| 1261_hs_mountain | FAIL | 5 |  |  |
| 1262_hs_noise | PASS | 0 |  |  |
| 1263_hs_ramp | PASS | 0 |  |  |
| 1264_hs_water | FAIL | 5 |  |  |
| 1265_hs_movie | FAIL | 5 |  |  |
| 1266_hs_psdfiletex | FAIL | 5 |  |  |
| 1267_hs_brownian | FAIL | 5 |  |  |
| 1268_hs_cloud | FAIL | 5 |  |  |
| 1269_hs_granite | FAIL | 5 |  |  |
| 1270_hs_leather | FAIL | 5 |  |  |
| 1271_hs_marble | FAIL | 5 |  |  |
| 1272_hs_rock | FAIL | 5 |  |  |
| 1273_hs_solidfractal | FAIL | 5 |  |  |
| 1274_hs_stucco | FAIL | 5 |  |  |
| 1275_hs_volumenoise | FAIL | 5 |  |  |
| 1276_hs_wood | FAIL | 5 |  |  |
| 1277_hs_envsky | FAIL | 5 |  |  |
| 1278_hs_envball | FAIL | 5 |  |  |
| 1279_hs_layeredtexture | FAIL | 5 |  |  |
| 1280_hs_bump2d | PASS | 0 |  |  |
| 1281_hs_bump3d | FAIL | 5 |  |  |
| 1282_hs_condition | PASS | 0 |  |  |
| 1283_hs_place2dtexture | PASS | 0 |  |  |
| 1284_hs_reverse | PASS | 0 |  |  |
| 1285_hs_samplerinfo | FAIL | 5 |  |  |
| 1286_hs_setrange | PASS | 0 |  |  |
| 1287_hs_multiplydivide | PASS | 0 |  |  |
| 1288_hs_plusminusaverage | PASS | 0 |  |  |
| 1289_hs_blendcolors | PASS | 0 |  |  |
| 1290_hs_clamp | PASS | 0 |  |  |
| 1291_hs_contrast | FAIL | 5 |  |  |
| 1292_hs_gammacorrect | FAIL | 5 |  |  |
| 1293_hs_hsvtorgb | FAIL | 5 |  |  |
| 1294_hs_rgbtohsv | FAIL | 5 |  |  |
| 1295_hs_luminance | FAIL | 5 |  |  |
| 1296_hs_remapvalue | PASS | 0 |  |  |
| 1297_hs_remapcolor | FAIL | 5 |  |  |
| 1298_hs_remaphsv | FAIL | 5 |  |  |
| 1299_hs_blendtwoattr | FAIL | 5 |  |  |
| 1300_hs_absolute | FAIL | 5 |  |  |
| 1301_hs_sum | FAIL | 4 |  |  |
| 1302_hs_multiply | FAIL | 4 |  |  |
| 1303_hs_divide | FAIL | 5 |  |  |
| 1304_hs_lerp | FAIL | 5 |  |  |
| 1305_hs_lightfog | FAIL | 5 |  |  |
| 1306_hs_volumefog | FAIL | 5 |  |  |
| 1307_hs_volumeshader | FAIL | 5 |  |  |
| 1308_hs_shadingmap | FAIL | 5 |  |  |
| 1309_hs_usebackground | FAIL | 2 |  |  |
| 1310_hs_hairtubeshader | FAIL | 5 |  |  |
| 1311_hs_light_pointlight | PASS | 0 |  |  |
| 1312_hs_light_spotlight | PASS | 0 |  |  |
| 1313_hs_light_directionallight | PASS | 0 |  |  |
| 1314_hs_light_arealight | PASS | 0 |  |  |
| 1315_hs_place3d | FAIL | 5 |  |  |
| 1316_hs_duplicate_network | FAIL | 4 |  |  |
| 1317_hs_duplicate_without_network | FAIL | 4 |  |  |
| 1318_hs_select_objects_with_materials | FAIL | 1 |  |  |
| 1319_hs_delete_unused | FAIL | 2 | adapter |  |

## Batch 9 notes

189 scenarios (1100-1319, gaps = dropped ones): menu items the kit marks "runs" that had no scenario, Graph Editor /
Dope Sheet / UV Editor / Hypershade editor items included (linked by PARITY["menu"]; master/build_master.py also links
existing scenarios to the editor paths their commands serve: keyTangent / setInfinity / filterCurve / cutKey ... /
shadingNode types / polyUVSet / lightlink / character).

Left out (headless mayapy can't record them; not a kit verdict):
- Display > Hide / Show > Geometry, Kinematics, Deformers by type (hideShow runtime commands, 27 items): no-op in mayapy.
  Show > Lights / Cameras (plain showHidden) are kept. Show Last Hidden: mayapy has no showLastHidden procedure.
- Visualize > Ghost Selected / Unghost All: the ghosting command crashes mayapy (ghosting::postColourDefault).
- Modify > Snap Align Objects > Point to Point: "No points selected" in mayapy with two vertices selected.
- Curves > Move Seam: mayapy rejects the curve-point selection ("Select a single curve point").
- Lighting/Shading > Assign Material: mayapy's hyperShade -assign makes the shading group but leaves the shader
  unconnected; 1164 / 1165 / 1318 / 1319 assign with sets -forceElement (what the menu item does) instead.
- Recording gotcha: keyTangent -global and symmetricModelling persist across scenarios in one mayapy session; 1191-1194,
  1143-1144 restore them at the end.

## Details

### 1126_dp_show_lights: FAIL

Display > Show > Lights (ShowLights) after Display > Hide > All.

- latLattice shape: Maya 'latLatticeShape', ours 'ffd1LatticeShape'
- ballShape history: Maya lat, polySphere1, ours ffd1, latBase, polySphere1
- boxShape history: Maya cluHandleCluster, polyCube1, ours clu, polyCube1
- tubeShape history node types: Maya nonLinear, polyCylinder, ours geometryNodes, polyCylinder

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowLights is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Lights menu operator (runtime command ShowLights)

### 1127_dp_show_cameras: FAIL

Display > Show > Cameras (ShowCameras) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': True, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'srf': False, 'tube': False}
- camera1 visibility: Maya False, ours True
- latLattice shape: Maya 'latLatticeShape', ours 'ffd1LatticeShape'
- ballShape history: Maya lat, polySphere1, ours ffd1, latBase, polySphere1
- boxShape history: Maya cluHandleCluster, polyCube1, ours clu, polyCube1
- tubeShape history node types: Maya nonLinear, polyCylinder, ours geometryNodes, polyCylinder

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowCameras is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Cameras menu operator (runtime command ShowCameras)

### 1129_ed_delete_all_nondeformer_history: FAIL

Edit > Delete All by Type > Non-Deformer History (BakeAllNonDefHistory): a bevelled cube with a cluster, and a smoothed sphere.

- query out_hist_box: Maya ('cluHandleCluster', 'cluHandleShape'), ours ('clu', 'cluHandleShape')
- boxShape history: Maya cluHandleCluster, ours clu

- note: mel:BakeAllNonDefHistory is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Non-Deformer History menu operator (runtime command BakeAllNonDefHistory)

### 1130_ed_delete_all_sg_materials: FAIL

Edit > Delete All by Type > Shading Groups and Materials: two assigned materials and one unassigned.

- query out_box_sg: Maya ('initialShadingGroup'), ours ('blinnMatSG')
- query out_mats: Maya ('lambert1', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours ('blinnMat', 'lambert1', 'openPBR_shader1', 'particleCloud1', 'phongMat', 'standardSurface1')
- query out_sgs: Maya ('initialParticleSE', 'initialShadingGroup'), ours ('blinnMatSG', 'initialParticleSE', 'initialShadingGroup', 'phongMatSG')

- note: mel:DeleteAllShadingGroupsAndMaterials is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Shading Groups and Materials menu operator (runtime command DeleteAllShadingGroupsAndMaterials)
- note: ls -sl: Maya [], ours ['spareMat']

### 1131_cr_free_image_plane: FAIL

Create > Free Image Plane (imagePlane, default options).

- error in ours: ValueError: No object matches name: imagePlaneShape1
- query out_h: Maya 10, ours not reached
- query out_w: Maya 10, ours not reached
- imagePlane1 shape: Maya 'imagePlaneShape1', ours None
- imagePlane1 shape_type: Maya 'imagePlane', ours None

- note: imagePlane is not in the kit's cmds shim: run through the harness stand-in allset.create IMAGE_PLANE (Create > Free Image Plane)

### 1132_ed_delete_all_image_planes: FAIL

Edit > Delete All by Type > Image Planes (DeleteAllImagePlanes) with two free image planes and a cube.

- transforms missing in ours: imagePlane1, imagePlane2
- selection: Maya ['imagePlane2'], ours []

- note: imagePlane is not in the kit's cmds shim: run through the harness stand-in allset.create IMAGE_PLANE (Create > Free Image Plane)
- note: mel:DeleteAllImagePlanes is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > Delete All by Type > Image Planes menu operator (runtime command DeleteAllImagePlanes)

### 1133_mo_bake_pivot: PASS

Modify > Bake Pivot (BakeCustomPivot) on a rotated cube whose pivot was moved.


- note: mel:BakeCustomPivot is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Bake Pivot menu operator (runtime command BakeCustomPivot)

### 1134_mo_replace_objects: FAIL

Modify > Replace Objects (ReplaceObjects, defaults): a cube replaced by a sphere (sphere picked first, target last).

- query out_all: Maya ('box', 'box1'), ours ('ball', 'box')
- transforms missing in ours: box1
- transforms only in ours: ball
- mesh box1Shape missing in ours
- selection: Maya [], ours ['ball', 'box']

- note: mel:ReplaceObjects is not in the kit's cmds shim: run through the harness stand-in the kit's Modify > Replace Objects menu operator (runtime command ReplaceObjects)

### 1136_mo_make_live: FAIL

Modify > Make Live on a NURBS plane, then Make Live with nothing selected (clears it).

- unsupported: makeLive
- query out_live: Maya None, ours not reached
- query out_none: Maya None, ours not reached
- selection: Maya [], ours ['srf']

### 1137_me_bool_slice: FAIL

Mesh > Booleans > Slice (polyCBoolOp -op 4) cube with a cylinder.

- error in ours: RuntimeError: polyCBoolOp: -operation 4 is not supported (1, 2, 3)
- query out_node: Maya ('polySurface1', 'polyCBoolOp1'), ours not reached
- transforms missing in ours: polySurface1, transform1, transform2
- boxA shape: Maya None, ours 'boxAShape'
- boxA shape_type: Maya None, ours 'mesh'
- tube shape: Maya None, ours 'tubeShape'
- tube shape_type: Maya None, ours 'mesh'
- mesh polySurfaceShape1 missing in ours
- mesh boxAShape only in ours
- mesh tubeShape only in ours
- selection: Maya ['polySurface1'], ours ['tube']

### 1138_me_bool_hole_punch: FAIL

Mesh > Booleans > Hole Punch (polyCBoolOp -op 5) cube with a cylinder.

- error in ours: RuntimeError: polyCBoolOp: -operation 5 is not supported (1, 2, 3)
- query out_node: Maya ('polySurface1', 'polyCBoolOp1'), ours not reached
- transforms missing in ours: polySurface1, transform1, transform2
- boxA shape: Maya None, ours 'boxAShape'
- boxA shape_type: Maya None, ours 'mesh'
- tube shape: Maya None, ours 'tubeShape'
- tube shape_type: Maya None, ours 'mesh'
- mesh polySurfaceShape1 missing in ours
- mesh boxAShape only in ours
- mesh tubeShape only in ours
- selection: Maya ['polySurface1'], ours ['tube']

### 1139_me_bool_cut_out: FAIL

Mesh > Booleans > Cut Out (polyCBoolOp -op 6) cube with a cylinder.

- error in ours: RuntimeError: polyCBoolOp: -operation 6 is not supported (1, 2, 3)
- query out_node: Maya ('polySurface1', 'polyCBoolOp1'), ours not reached
- transforms missing in ours: polySurface1, transform1, transform2
- boxA shape: Maya None, ours 'boxAShape'
- boxA shape_type: Maya None, ours 'mesh'
- tube shape: Maya None, ours 'tubeShape'
- tube shape_type: Maya None, ours 'mesh'
- mesh polySurfaceShape1 missing in ours
- mesh boxAShape only in ours
- mesh tubeShape only in ours
- selection: Maya ['polySurface1'], ours ['tube']

### 1140_me_bool_split_edges: FAIL

Mesh > Booleans > Split Edges (polyCBoolOp -op 7) cube with a cylinder.

- error in ours: RuntimeError: polyCBoolOp: -operation 7 is not supported (1, 2, 3)
- query out_node: Maya ('polySurface1', 'polyCBoolOp1'), ours not reached
- transforms missing in ours: polySurface1, transform1, transform2
- boxA shape: Maya None, ours 'boxAShape'
- boxA shape_type: Maya None, ours 'mesh'
- tube shape: Maya None, ours 'tubeShape'
- tube shape_type: Maya None, ours 'mesh'
- mesh polySurfaceShape1 missing in ours
- mesh boxAShape only in ours
- mesh tubeShape only in ours
- selection: Maya ['polySurface1'], ours ['tube']

### 1141_me_conform: FAIL

Mesh > Conform (ConformPolygon, defaults): a subdivided plane above a sphere conformed onto it.

- ballShape history: Maya polySphere1, ours shrinkWrap1, polySphere1

- note: mel:ConformPolygon is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Conform menu operator (runtime command ConformPolygon)

### 1142_me_clipboard_uvs: FAIL

Mesh > Clipboard Actions > Copy Attributes / Paste Attributes (polyClipboard -uv): the top face of a planar-mapped cube copied, pasted onto a second cube.

- boxBShape UV count: Maya 24, ours 20
- boxBShape history: Maya polyTweakUV1, polyCube2, ours polyCube2

- note: polyClipboard is not in the kit's cmds shim: run through the harness stand-in allset.mesh_clipboard (Mesh > Clipboard Actions)

### 1143_em_symmetrize: FAIL

Edit Mesh > Symmetrize (Symmetrize, object X symmetry): a cube with its +X vertices moved.

- unsupported: symmetricModelling

- note: ls -sl: Maya ['box.vtx[0]'], ours ['box']

### 1144_em_flip: FAIL

Edit Mesh > Flip (FlipMesh, object X symmetry) on an asymmetric cube.

- unsupported: symmetricModelling

### 1145_em_transform_face: FAIL

Edit Mesh > Transform (polyMoveFacet) on the top face: local translate Z 0.5 and scale 0.5.

- boxShape: 4 of 8 vertices differ (max 0.25 cm)
-   vertex 4: Maya (-0.25, 0.5, -0.25), ours (-0.25, 0.75, -0.25)
-   vertex 5: Maya (0.25, 0.5, -0.25), ours (0.25, 0.75, -0.25)
-   vertex 2: Maya (-0.25, 0.5, 0.25), ours (-0.25, 0.75, 0.25)
-   vertex 3: Maya (0.25, 0.5, 0.25), ours (0.25, 0.75, 0.25)

- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 1146_em_transform_vertex: PASS

Edit Mesh > Transform (polyMoveVertex) on two vertices: translate (0.5, 1, 0).


- note: ls -sl: Maya ['box', 'box.vtx[2:3]'], ours ['box']

### 1147_cv_align: FAIL

Curves > Align (alignCurve, defaults: positional continuity, both modified) two open curves.

- query out_node: Maya ('crvA', 'crvB', 'alignCurve1'), ours None
- selection: Maya ['crvB'], ours ['crvA', 'crvB']

- note: alignCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_align (Curves > Align)

### 1148_cv_cut: FAIL

Curves > Cut (CutCurve, defaults: find intersections in 3D, cut all) two crossing curves.

- query out_curves: Maya ('curveShape1', 'curveShape2'), ours ('crvAdetachedCurveShape1', 'crvBdetachedCurveShape1', 'curveShape1', 'curveShape2')
- transforms only in ours: crvAdetachedCurve1, crvBdetachedCurve1
- curveShape1: 1 of 2 CVs differ (max 2 cm)
-   cv 1: Maya (2, 0, 0), ours (0, 0, 0)
- curveShape2: 1 of 2 CVs differ (max 2 cm)
-   cv 1: Maya (0, 2, 0), ours (0, 0, 0)
- NURBS shapes only in ours: crvAdetachedCurveShape1, crvBdetachedCurveShape1

- note: mel:CutCurve is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Cut menu operator (runtime command CutCurve)

### 1150_cn_set_rest_position: FAIL

Constrain > Set Rest Position (SetRestPosition) on a parent-constrained cube moved away from its target.

- error in ours: ValueError: No attribute 'restTranslate' on box_parentConstraint1
- query out_rest: Maya (0, 0, 0), ours not reached

- note: mel:SetRestPosition is not in the kit's cmds shim: run through the harness stand-in the kit's Constrain > Set Rest Position menu operator (runtime command SetRestPosition)

### 1151_ct_tag_controller: FAIL

Control > Tag As Controller (controller) on a curve control.

- unsupported: controller
- query out_all: Maya None, ours not reached
- query out_is: Maya None, ours not reached

### 1152_ct_parent_controller: FAIL

Control > Parent Controller (controller -p): child control tagged under its parent.

- unsupported: controller
- query out_children: Maya ('ctrlB'), ours not reached
- query out_parent: Maya 'ctrlA_tag', ours not reached
- selection: Maya ['ctrlA'], ours ['ctrlB']

### 1153_ct_subcharacter: FAIL

Key > Create Subcharacter Set: character(-name sub) added to a parent character set.

- error in ours: ValueError: No object matches name: arm
- query out_members: Maya ('arm', 'boxA.translateX', 'boxA.translateY'), ours not reached
- query out_sub: Maya ('boxB.rotateY'), ours not reached

### 1154_ky_hold_current_keys: FAIL

Key > Hold Current Keys (HoldCurrentKeys): keys inserted at frame 5 on every keyed channel of the selection.

- error in ours: RuntimeError: Operator bpy.ops.anim.keyframe_insert_by_name.poll() failed, context is incorrect
- query out_rtimes: Maya (1, 10), ours not reached
- query out_times: Maya (1, 10), ours not reached

- note: mel:HoldCurrentKeys is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Hold Current Keys menu operator (runtime command HoldCurrentKeys)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1155_ky_set_ikfk_key: FAIL

Key > IK/FK Keys > Set IK/FK Key (SetIKFKKeyframe) on an IK handle at frame 1.

- error in ours: ValueError: No object matches name: jb
- query out_joint_keyed: Maya ('jb_rotateX', 'jb_rotateY', 'jb_rotateZ'), ours not reached
- query out_keyed: Maya ('ikh_ikBlend', 'ikh_offset', 'ikh_poleVectorX', 'ikh_poleVectorY', 'ikh_poleVectorZ', 'ikh_roll', 'ikh_rotateX', 'ikh_rotateY', 'ikh_rotateZ', 'ikh_scaleX', 'ikh_scaleY', 'ikh_scaleZ', 'ikh_translateX', 'ikh_translateY', 'ikh_translateZ', 'ikh_twist', 'ikh_visibility'), ours ('ikh_ikBlend', 'ikh_poleVectorX', 'ikh_poleVectorY', 'ikh_poleVectorZ', 'ikh_rotateX', 'ikh_rotateY', 'ikh_rotateZ', 'ikh_scaleX', 'ikh_scaleY', 'ikh_scaleZ', 'ikh_translateX', 'ikh_translateY', 'ikh_translateZ', 'ikh_twist', 'ikh_visibility')
- animation ikh.ikBlend missing in ours
- animation ikh.offset missing in ours
- animation ikh.roll missing in ours
- animation ikh.twist missing in ours
- animation ikh.visibility missing in ours
- animation ikh.poleVectorX missing in ours
- animation ikh.poleVectorY missing in ours
- animation ikh.poleVectorZ missing in ours
- animation ja.rotateX missing in ours
- animation ja.rotateY missing in ours
- animation ja.rotateZ missing in ours
- animation ja.translateX missing in ours
- animation ja.translateY missing in ours
- animation ja.translateZ missing in ours
- animation ja.preferredAngleX missing in ours
- animation ja.preferredAngleY missing in ours
- animation ja.preferredAngleZ missing in ours
- animation jb.rotateX missing in ours
- animation jb.rotateY missing in ours
- animation jb.rotateZ missing in ours
- animation jb.preferredAngleX missing in ours
- animation jb.preferredAngleY missing in ours
- animation jb.preferredAngleZ missing in ours
- animation ikh.hide_viewport[0] only in ours
- animation ikh.["ikBlend"][0] only in ours
- animation ikh.["twist"][0] only in ours
- animation ikh.["poleVectorX"][0] only in ours
- animation ikh.["poleVectorY"][0] only in ours
- animation ikh.["poleVectorZ"][0] only in ours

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

### 1156_sk_label_from_names: FAIL

Skeleton > Joint Labelling > Label Based on Joint Names (LabelBasedOnJointNames) on root / L_arm / R_arm.

- query out_labels: Maya {'L_arm': [0, 0, 'jaw', False], 'R_arm': [0, 0, 'jaw', False], 'root': [0, 0, 'jaw', False]}, ours {'L_arm': [1, 10, 'jaw', False], 'R_arm': [2, 10, 'jaw', False], 'root': [0, 1, 'jaw', False]}

- note: mel:LabelBasedOnJointNames is not in the kit's cmds shim: run through the harness stand-in the kit's Skeleton > Joint Labelling > Label Based on Joint Names menu operator (runtime command LabelBasedOnJointNames)

### 1157_sk_rename_from_labels: FAIL

Skeleton > Joint Labelling > Rename Joints From Labels: left 'Other' joint labelled 'hand'.

- query out_joints: Maya ('L_arm', 'R_arm', 'root'), ours ('LeftOther', 'R_arm', 'root')
- transforms missing in ours: L_arm
- transforms only in ours: LeftOther
- selection: Maya ['L_arm'], ours ['LeftOther']

- note: mel:RenameJointsFromLabels is not in the kit's cmds shim: run through the harness stand-in the kit's Skeleton > Joint Labelling > Rename Joints From Labels menu operator (runtime command RenameJointsFromLabels)

### 1158_sk_show_all_labels: PASS

Skeleton > Joint Labelling > Show All Labels (drawLabel on every joint).


- note: mel:ShowAllLabels is not in the kit's cmds shim: run through the harness stand-in the kit's Skeleton > Joint Labelling > Show All Labels menu operator (runtime command ShowAllLabels)

### 1159_sk_hide_all_labels: PASS

Skeleton > Joint Labelling > Hide All Labels after Show All Labels.


- note: mel:HideAllLabels is not in the kit's cmds shim: run through the harness stand-in the kit's Skeleton > Joint Labelling > Hide All Labels menu operator (runtime command HideAllLabels)

### 1160_sk_toggle_selected_labels: PASS

Skeleton > Joint Labelling > Toggle Selected Labels on L_arm.


- note: mel:ToggleSelectedLabels is not in the kit's cmds shim: run through the harness stand-in the kit's Skeleton > Joint Labelling > Toggle Selected Labels menu operator (runtime command ToggleSelectedLabels)

### 1161_vi_animation_snapshot: FAIL

Visualize > Create Animation Snapshot (snapshot, menu defaults 1-10 by 1) of a cube keyed along X.

- query out_snap: Maya ('snapshot1Group', 'snapshot1'), ours ('snapshot1Group')
- snapshot1Group type: Maya 'geometryVarGroup', ours 'transform'
- snapshot1Group rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_1 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_2 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_3 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_4 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_5 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_6 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_7 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_8 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_9 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_10 rotateOrder: Maya 'xyz', ours 'xzy'
- transform1_Shape1 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape2 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape3 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape4 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape5 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape6 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape7 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape8 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape9 history: Maya snapshot1, polyCube1, ours (none)
- transform1_Shape10 history: Maya snapshot1, polyCube1, ours (none)

- note: snapshot is not in the kit's cmds shim: run through the harness stand-in allset.animation_snapshot (Visualize > Create Animation Snapshot)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1164_ls_assign_new_material: PASS

Lighting/Shading > Assign New Material > Phong on a selected sphere (shadingNode, shading group, sets -forceElement).


### 1165_ls_assign_existing_material: FAIL

Lighting/Shading > Assign Existing Material > lambert1 on a cube that had a blinn.

- material openPBR_shader1 colour: Maya (0.4, 0.4, 0.4), ours (0.8, 0.8, 0.8)

### 1166_rs_resolution: PASS

Render Settings: image size 1280 x 720 (defaultResolution width / height / aspect).


### 1167_rs_frame_range: PASS

Render Settings: animation on, frames 5-50 by 2 (defaultRenderGlobals).


### 1168_rs_defaults: PASS

Render Settings defaults in a new scene: size, frame range, image format.


### 1169_rs_file_prefix: PASS

Render Settings: file name prefix 'shot010/beauty'.


### 1170_rs_renderable_camera: FAIL

Render Settings: renderable camera switched from persp to a new camera.

- error in ours: ValueError: No attribute 'renderable' on shotCam1
- query out_r: Maya (True, False), ours not reached

### 1171_ge_tangent_autoease: FAIL

Graph Editor > Tangents > Auto > Auto Ease on all keys of translateY (keyTangent).

- error in ours: ValueError: Invalid tangent type 'autoease' (auto, spline, clamped, linear, flat, step, stepnext, plateau, fixed)
- query out_itt: Maya ('autoease', 'autoease', 'autoease', 'autoease'), ours not reached
- query out_ott: Maya ('autoease', 'autoease', 'autoease', 'autoease'), ours not reached
- query out_samples: Maya (1.906, 7.8262, 10.2891, 10.4375, 10.499, 5.25), ours not reached

- note: box.translateY tangents: Maya autoease/autoease, ours auto_clamped/auto_clamped

### 1172_ge_tangent_automix: FAIL

Graph Editor > Tangents > Auto > Auto Mix on all keys of translateY (keyTangent).

- error in ours: ValueError: Invalid tangent type 'automix' (auto, spline, clamped, linear, flat, step, stepnext, plateau, fixed)
- query out_itt: Maya ('automix', 'automix', 'automix', 'automix'), ours not reached
- query out_ott: Maya ('automix', 'automix', 'automix', 'automix'), ours not reached
- query out_samples: Maya (1.906, 7.8262, 10.2891, 10.4375, 10.499, 5.25), ours not reached

- note: box.translateY tangents: Maya automix/automix, ours auto_clamped/auto_clamped

### 1173_ge_tangent_autocustom: FAIL

Graph Editor > Tangents > Auto > Auto Custom on all keys of translateY (keyTangent).

- error in ours: ValueError: Invalid tangent type 'autocustom' (auto, spline, clamped, linear, flat, step, stepnext, plateau, fixed)
- query out_itt: Maya ('autocustom', 'autocustom', 'autocustom', 'autocustom'), ours not reached
- query out_ott: Maya ('autocustom', 'autocustom', 'autocustom', 'autocustom'), ours not reached
- query out_samples: Maya (1.906, 7.8262, 10.2891, 10.4375, 10.499, 5.25), ours not reached

- note: box.translateY tangents: Maya autocustom/autocustom, ours auto_clamped/auto_clamped

### 1174_ge_tangent_auto: PASS

Graph Editor > Tangents > Auto > Auto Span on all keys of translateY (keyTangent).


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1175_ge_tangent_stepnext: FAIL

Graph Editor > Tangents > Stepped Next on all keys of translateY (keyTangent).

- query out_ott: Maya ('stepnext', 'stepnext', 'stepnext', 'stepnext'), ours ('step', 'step', 'step', 'step')
- query out_samples: Maya (10, 10, 10.5, 10.5, 10.5, 0), ours (0, 0, 10, 10, 10, 10.5)
- box.translateY in-between values differ on 20 frames (worst frame 17: Maya 0, ours 10.5)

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

### 1184_ge_in_tangent_flat: FAIL

Graph Editor > Tangents > In Tangent > Flat on the key at frame 8.

- query out_itt: Maya ('auto', 'flat', 'auto', 'auto'), ours ('auto', 'fixed', 'auto', 'auto')
- query out_samples: Maya (1.9825, 8.0175, 10.2891, 10.4375, 10.499, 5.25), ours (1.906, 7.8262, 10.2891, 10.4375, 10.499, 5.25)
- box.translateY in-between values differ on 6 frames (worst frame 6: Maya 8.0175, ours 7.8262)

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

### 1190_ge_out_tangent_clamped: PASS

Graph Editor > Tangents > Out Tangent > Clamped on the key at frame 8.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1191_ge_default_in_linear: PASS

Graph Editor > Tangents > Default In Tangent > Linear, then keys set.


- note: box.translateY tangents: Maya linear/auto, ours vector/auto_clamped

### 1192_ge_default_out_flat: PASS

Graph Editor > Tangents > Default Out Tangent > Flat, then keys set.


- note: box.translateY tangents: Maya auto/flat, ours auto_clamped/free

### 1193_ge_default_out_step: PASS

Graph Editor > Tangents > Default Out Tangent > Stepped, then keys set.


- note: box.translateY tangents: Maya auto/step, ours auto_clamped/auto_clamped

### 1194_ge_default_in_clamped: PASS

Graph Editor > Tangents > Default In Tangent > Clamped, then keys set.


- note: box.translateY tangents: Maya clamped/auto, ours auto_clamped/auto_clamped

### 1195_ge_break_tangents: FAIL

Graph Editor > Tangents > Break Tangents on frame 8, then its in angle set to 40.

- query out_angles: Maya (40, 10.6197), ours (40, 40)
- query out_ott: Maya ('auto', 'auto', 'auto', 'auto'), ours ('auto', 'fixed', 'auto', 'auto')
- query out_samples: Maya (1.64, 7.1613, 10.2891, 10.4375, 10.499, 5.25), ours (1.64, 7.1613, 11.0221, 11.0891, 10.5703, 5.25)
- box.translateY in-between values differ on 7 frames (worst frame 11: Maya 10.3779, ours 11.1415)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1196_ge_unify_tangents: FAIL

Graph Editor > Tangents > Unify Tangents after breaking and moving the in tangent of frame 8.

- query out_angles: Maya (39.3803, 10), ours (10, 10)
- query out_samples: Maya (1.6475, 7.1799, 10.2765, 10.4263, 10.4978, 5.25), ours (1.9105, 7.8376, 10.2765, 10.4263, 10.4978, 5.25)
- box.translateY in-between values differ on 6 frames (worst frame 6: Maya 7.1799, ours 7.8376)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1197_ge_weighted_tangents: FAIL

Graph Editor > Curves > Weighted Tangents, then frame 8's weights set to 8.

- query out_samples: Maya (6.3169, 9.3821, 10.3615, 10.6749, 10.5701, 5.25), ours (5.3891, 9.3151, 10.3615, 10.6749, 10.5701, 5.25)
- box.translateY in-between values differ on 6 frames (worst frame 3: Maya 6.3169, ours 5.3891)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1198_ge_nonweighted_tangents: PASS

Graph Editor > Curves > Non-weighted Tangents after weighted ones.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1199_ge_free_tangent_length: FAIL

Graph Editor > Tangents > Free Tangent Length on a weighted curve, frame 8 in weight 3.

- query out_ott: Maya ('auto', 'fixed', 'auto', 'auto'), ours ('auto', 'auto', 'auto', 'auto')
- query out_samples: Maya (2.0863, 8.2193, 10.3082, 10.4711, 10.5039, 5.25), ours (2.0863, 8.2193, 10.2891, 10.4375, 10.499, 5.25)
- query out_wl: Maya (False), ours None
- box.translateY in-between values differ on 7 frames (worst frame 12: Maya 10.4711, ours 10.4375)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1200_ge_lock_tangent_length: FAIL

Graph Editor > Tangents > Lock Tangent Length after Free (weighted curve).

- query out_wl: Maya (True), ours None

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

### 1205_ge_filter_simplify: FAIL

Graph Editor > Curves > Simplify Curve (filterCurve -filter simplify) on 20 noisy keys.

- query out_times: Maya (1, 20), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20)
- query out_vals: Maya (0, 9.5), ours (0, 0.4, 1.1, 1.3, 2.2, 2, 3.1, 3.4, 4.6, 4.2, 5, 5.3, 6.4, 6.1, 7, 8.2, 8, 9.1, 9.5)
- box.translateX key times: Maya (1, 20), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20)
- box.translateX key values: Maya (0, 9.5), ours (0, 0.4, 1.1, 1.3, 2.2, 2, 3.1, 3.4, 4.6, 4.2, 5, 5.3, 6.4, 6.1, 7, 8.2, 8, 9.1, 9.5)
- box.translateX in-between values differ on 18 frames (worst frame 18: Maya 9.2064, ours 8)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1206_ge_filter_resample: FAIL

Graph Editor > Curves > Resample Curve (filterCurve -filter resample) on 20 noisy keys.

- error in ours: RuntimeError: filterCurve: filter 'resample' is not supported in Maya Workflow Kit
- query out_times: Maya (1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21), ours not reached
- query out_vals: Maya (0, 1.1, 2.2, 3.1, 4.6, 5, 6.4, 7, 8.2, 9.1, 9.5), ours not reached
- box.translateX key times: Maya (1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
- box.translateX key values: Maya (0, 1.1, 2.2, 3.1, 4.6, 5, 6.4, 7, 8.2, 9.1, 9.5), ours (0, 0.4, 1.1, 1.3, 2.2, 2, 3.1, 3.4, 4.6, 4.2, 5, 5.3, 6.4, 6.1, 7, 7.6, 8.2, 8, 9.1, 9.5)
- box.translateX in-between values differ on 11 frames (worst frame 21: Maya 9.5, ours None)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1207_ge_filter_keyreducer: FAIL

Graph Editor > Curves > Key Reducer Filter (filterCurve -filter keyReducer) on 20 noisy keys.

- error in ours: RuntimeError: filterCurve: filter 'keyReducer' is not supported in Maya Workflow Kit
- query out_times: Maya (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), ours not reached
- query out_vals: Maya (0, 0.4, 1.1, 1.3, 2.2, 2, 3.1, 3.4, 4.6, 4.2, 5, 5.3, 6.4, 6.1, 7, 7.6, 8.2, 8, 9.1, 9.5), ours not reached

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1208_ge_filter_butterworth: FAIL

Graph Editor > Curves > Smooth Filter (Butterworth) (filterCurve -filter butterworth) on 20 noisy keys.

- error in ours: RuntimeError: filterCurve: filter 'butterworth' is not supported in Maya Workflow Kit
- query out_times: Maya (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), ours not reached
- query out_vals: Maya (0, 0.4307, 0.9929, 1.5169, 1.9348, 2.2603, 2.8545, 3.6836, 4.2727, 4.4602, 4.8201, 5.529, 6.0895, 6.355, 6.8988, 7.6486, 8.0351, 8.263, 8.9293, 9.5), ours not reached
- box.translateX key values: Maya (0, 0.4307, 0.9929, 1.5169, 1.9348, 2.2603, 2.8545, 3.6836, 4.2727, 4.4602, 4.8201, 5.529, 6.0895, 6.355, 6.8988, 7.6486, 8.0351, 8.263, 8.9293, 9.5), ours (0, 0.4, 1.1, 1.3, 2.2, 2, 3.1, 3.4, 4.6, 4.2, 5, 5.3, 6.4, 6.1, 7, 7.6, 8.2, 8, 9.1, 9.5)
- box.translateX in-between values differ on 18 frames (worst frame 9: Maya 4.2727, ours 4.6)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1209_ge_filter_gaussian: FAIL

Graph Editor > Curves > Smooth Filter (Gaussian) (filterCurve -filter gaussian) on 20 noisy keys.

- error in ours: RuntimeError: filterCurve: filter 'gaussian' is not supported in Maya Workflow Kit
- query out_times: Maya (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), ours not reached
- query out_vals: Maya (0, 0.4, 1.1, 1.3, 2.2, 2, 3.1, 3.4, 4.6, 4.2, 5, 5.3, 6.4, 6.1, 7, 7.6, 8.2, 8, 9.1, 9.5), ours not reached

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1210_ge_filter_peakremover: FAIL

Graph Editor > Curves > Peak Removal Filter (filterCurve -filter peakRemover) on 20 noisy keys.

- error in ours: RuntimeError: filterCurve: filter 'peakRemover' is not supported in Maya Workflow Kit
- query out_times: Maya (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), ours not reached
- query out_vals: Maya (0, 0.4, 1.1, 1.3, 1.9, 2.5, 3.1, 3.4, 3.8, 4.2, 5, 5.3, 5.7, 6.1, 7, 7.6, 8.2, 8.65, 9.1, 9.5), ours not reached
- box.translateX key values: Maya (0, 0.4, 1.1, 1.3, 1.9, 2.5, 3.1, 3.4, 3.8, 4.2, 5, 5.3, 5.7, 6.1, 7, 7.6, 8.2, 8.65, 9.1, 9.5), ours (0, 0.4, 1.1, 1.3, 2.2, 2, 3.1, 3.4, 4.6, 4.2, 5, 5.3, 6.4, 6.1, 7, 7.6, 8.2, 8, 9.1, 9.5)
- box.translateX in-between values differ on 5 frames (worst frame 9: Maya 3.8, ours 4.6)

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

### 1216_ge_rot_interp_quaternionslerp: FAIL

Graph Editor > Curves > Change Rotation Interp > Quaternion Slerp (rotationInterpolation -c quaternionSlerp) on keyed rotations.

- query out_samples: Maya ((27.447, 14.0539, -8.5641), (55.538, 30.4365, -9.6453), (83.5259, 63.8228, 31.4424), (124.7504, 78.8974, 107.7698)), ours ((54.9614, 54.9614, -54.9614), (48.1552, 48.1552, -48.1552), (40.3898, 40.3898, -40.3898), (38.1277, 38.1277, -38.1277))
- animation box.rotateX missing in ours
- animation box.rotateY missing in ours
- animation box.rotateZ missing in ours
- animation box.rotation_quaternion[0] only in ours
- animation box.rotation_quaternion[1] only in ours
- animation box.rotation_quaternion[2] only in ours
- animation box.rotation_quaternion[3] only in ours

- note: rotationInterpolation is not in the kit's cmds shim: run through the harness stand-in allset.rotation_interp (Graph Editor > Curves > Change Rotation Interp)

### 1217_ge_rot_interp_none: PASS

Graph Editor > Curves > Change Rotation Interp > Independent Euler (rotationInterpolation -c none) on keyed rotations.


- note: rotationInterpolation is not in the kit's cmds shim: run through the harness stand-in allset.rotation_interp (Graph Editor > Curves > Change Rotation Interp)
- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1218_ge_cut_range: PASS

Graph Editor > Edit > Cut on the keys at 5-10 (cutKey -time 5:10, default option).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1219_ge_delete_range: PASS

Graph Editor > Edit > Delete on the keys at 10-15 (cutKey -clear).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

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

### 1229_uve_planar_sphere: FAIL

UV Editor > Create > Planar (polyPlanarProjection, defaults) on a sphere.

- ballShape: UVs differ on 96 of 96 faces
-   face 0 UVs: Maya ((0.6657, 0.0381), (0.5957, 0.0381), (0.6768, 0.1464), (0.8062, 0.1464)), ours ((0.5957, 0.0381), (0.6657, 0.0381), (0.8062, 0.1464), (0.6768, 0.1464))
-   face 1 UVs: Maya ((0.5957, 0.0381), (0.5, 0.0381), (0.5, 0.1464), (0.6768, 0.1464)), ours ((0.6657, 0.0381), (0.6913, 0.0381), (0.8536, 0.1464), (0.8062, 0.1464))
-   face 2 UVs: Maya ((0.5, 0.0381), (0.4043, 0.0381), (0.3232, 0.1464), (0.5, 0.1464)), ours ((0.6913, 0.0381), (0.6657, 0.0381), (0.8062, 0.1464), (0.8536, 0.1464))
-   face 3 UVs: Maya ((0.4043, 0.0381), (0.3343, 0.0381), (0.1938, 0.1464), (0.3232, 0.1464)), ours ((0.6657, 0.0381), (0.5957, 0.0381), (0.6768, 0.1464), (0.8062, 0.1464))
-   face 4 UVs: Maya ((0.3343, 0.0381), (0.3087, 0.0381), (0.1464, 0.1464), (0.1938, 0.1464)), ours ((0.5957, 0.0381), (0.5, 0.0381), (0.5, 0.1464), (0.6768, 0.1464))
-   face 5 UVs: Maya ((0.3087, 0.0381), (0.3343, 0.0381), (0.1938, 0.1464), (0.1464, 0.1464)), ours ((0.5, 0.0381), (0.4043, 0.0381), (0.3232, 0.1464), (0.5, 0.1464))
-   face 6 UVs: Maya ((0.3343, 0.0381), (0.4043, 0.0381), (0.3232, 0.1464), (0.1938, 0.1464)), ours ((0.4043, 0.0381), (0.3343, 0.0381), (0.1938, 0.1464), (0.3232, 0.1464))
-   face 7 UVs: Maya ((0.4043, 0.0381), (0.5, 0.0381), (0.5, 0.1464), (0.3232, 0.1464)), ours ((0.3343, 0.0381), (0.3087, 0.0381), (0.1464, 0.1464), (0.1938, 0.1464))
-   ... 88 more

- note: ls -sl: Maya ['ball', 'ball.f[0:95]'], ours ['ball']

### 1230_uve_cylindrical_cylinder: FAIL

UV Editor > Create > Cylindrical (polyCylindricalProjection) on a cylinder.

- query out_n: Maya 36, ours 26
- tubeShape UV count: Maya 36, ours 26
- tubeShape: UVs differ on 1 of 14 faces
-   face 13 UVs: Maya ((3.1667, 1), (1.3334, 1), (1.5, 1), (1.6667, 1), (1.8334, 1), (2, 1), (2.1667, 1), (2.3334, 1), (2.5, 1), (2.6667, 1), (2.8334, 1), (3, 1)), ours ((1.1667, 1), (1.3333, 1), (1.5, 1), (-0.3333, 1), (-0.1667, 1), (-1.11e-16, 1), (0.1667, 1), (0.3333, 1), (0.5, 1), (0.6667, 1), (0.8333, 1), (1, 1))

- note: ls -sl: Maya ['tube', 'tube.f[0:13]'], ours ['tube']

### 1231_uve_spherical_sphere: FAIL

UV Editor > Create > Spherical (polySphericalProjection) on a sphere.

- query out_n: Maya 93, ours 115
- ballShape UV count: Maya 93, ours 115
- ballShape: UVs differ on 24 of 96 faces
-   face 72 UVs: Maya ((1.3334, -0.25), (1.1667, -0.25), (0.5, -0.5)), ours ((1.3333, -0.25), (1.1667, -0.25), (1.25, -0.5))
-   face 73 UVs: Maya ((1.5, -0.25), (1.3334, -0.25), (0.5, -0.5)), ours ((1.5, -0.25), (1.3333, -0.25), (1.4167, -0.5))
-   face 74 UVs: Maya ((-0.3333, -0.25), (-0.5, -0.25), (0.5, -0.5)), ours ((-0.3333, -0.25), (-0.5, -0.25), (-0.4167, -0.5))
-   face 75 UVs: Maya ((-0.1666, -0.25), (-0.3333, -0.25), (0.5, -0.5)), ours ((-0.1667, -0.25), (-0.3333, -0.25), (-0.25, -0.5))
-   face 76 UVs: Maya ((3.183e-05, -0.25), (-0.1666, -0.25), (0.5, -0.5)), ours ((-1.11e-16, -0.25), (-0.1667, -0.25), (-0.0833, -0.5))
-   face 77 UVs: Maya ((0.1667, -0.25), (3.183e-05, -0.25), (0.5, -0.5)), ours ((0.1667, -0.25), (-1.11e-16, -0.25), (0.0833, -0.5))
-   face 78 UVs: Maya ((0.3334, -0.25), (0.1667, -0.25), (0.5, -0.5)), ours ((0.3333, -0.25), (0.1667, -0.25), (0.25, -0.5))
-   face 79 UVs: Maya ((0.5, -0.25), (0.3334, -0.25), (0.5, -0.5)), ours ((0.5, -0.25), (0.3333, -0.25), (0.4167, -0.5))
-   ... 16 more

- note: ls -sl: Maya ['ball', 'ball.f[0:95]'], ours ['ball']

### 1232_uve_automatic_torus: PASS

UV Editor > Create > Automatic (polyAutoProjection, defaults) on a torus.


- note: ls -sl: Maya ['ring', 'ring.f[0:95]'], ours ['ring']

### 1233_uve_contour_stretch_plane: FAIL

UV Editor > Create > Contour Stretch (polyContourProjection) on a 4x4 plane.

- query out_node: Maya ('polyContourProj1'), ours None
- sheetShape: UVs differ on 16 of 16 faces
-   face 0 UVs: Maya ((0, 1), (0, 0.75), (0.25, 0.75), (0.25, 1)), ours ((0, 0), (0.2225, 0), (0.2225, 0.2225), (0, 0.2225))
-   face 1 UVs: Maya ((0, 0.75), (0, 0.5), (0.2, 0.5), (0.25, 0.75)), ours ((0.2225, 0), (0.5, 0), (0.5, 0.2225), (0.2225, 0.2225))
-   face 2 UVs: Maya ((0, 0.5), (0, 0.25), (0.25, 0.25), (0.2, 0.5)), ours ((0.5, 0), (0.7775, 0), (0.7775, 0.2225), (0.5, 0.2225))
-   face 3 UVs: Maya ((0, 0.25), (0, 0), (0.25, 0), (0.25, 0.25)), ours ((0.7775, 0), (1, 0), (1, 0.2225), (0.7775, 0.2225))
-   face 4 UVs: Maya ((0.25, 1), (0.25, 0.75), (0.5, 0.8), (0.5, 1)), ours ((0, 0.2225), (0.2225, 0.2225), (0.2225, 0.5), (0, 0.5))
-   face 5 UVs: Maya ((0.25, 0.75), (0.2, 0.5), (0.5, 0.5), (0.5, 0.8)), ours ((0.2225, 0.2225), (0.5, 0.2225), (0.5, 0.5), (0.2225, 0.5))
-   face 6 UVs: Maya ((0.2, 0.5), (0.25, 0.25), (0.5, 0.2), (0.5, 0.5)), ours ((0.5, 0.2225), (0.7775, 0.2225), (0.7775, 0.5), (0.5, 0.5))
-   face 7 UVs: Maya ((0.25, 0.25), (0.25, 0), (0.5, 0), (0.5, 0.2)), ours ((0.7775, 0.2225), (1, 0.2225), (1, 0.5), (0.7775, 0.5))
-   ... 8 more
- sheetShape history: Maya polyContourProj1, polyTweak1, polyPlane1, ours polyPlane1

- note: polyContourProjection is not in the kit's cmds shim: run through the harness stand-in allset.uv_contour (UV > Contour Stretch)
- note: ls -sl: Maya ['sheet', 'sheet.f[0:15]'], ours ['sheet.f[0:15]']

### 1234_uve_flip_u: FAIL

UV Editor > Modify > Flip (polyFlipUV, horizontal) on all cube UVs.

- error in ours: RuntimeError: polyFlipUV: box.map[*] is not a face
- query out_node: Maya ('polyFlipUV1'), ours not reached
- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.67, 0), (0.3367, 0), (0.3367, 0.25), (0.67, 0.25)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0.67, 0.25), (0.3367, 0.25), (0.3367, 0.5), (0.67, 0.5)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0.67, 0.5), (0.3367, 0.5), (0.3367, 0.75), (0.67, 0.75)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 3 UVs: Maya ((0.67, 0.75), (0.3367, 0.75), (0.3367, 1), (0.67, 1)), ours ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1))
-   face 4 UVs: Maya ((0.3367, 0), (0, 0), (0, 0.25), (0.3367, 0.25)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((1, 0), (0.67, 0), (0.67, 0.25), (1, 0.25)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- boxShape history: Maya polyFlipUV1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 1235_uve_flip_v_local: PASS

UV Editor > Modify > Flip vertical, local (polyFlipUV -flipType 1 -local) on one face.


- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 1236_uve_rotate_90: PASS

UV Editor > Modify > Rotate 90 (polyEditUV -angle 90 about the UV centre) on one face.


### 1237_uve_normalize: PASS

UV Editor > Modify > Normalize (polyNormalizeUV, defaults) after a planar projection.


- note: ls -sl: Maya ['box', 'box.f[0:5]'], ours ['box']

### 1238_uve_unitize: FAIL

UV Editor > Modify > Unitize (polyForceUV -unitize) on a sphere's faces.

- ballShape: UVs differ on 15 of 48 faces
-   face 32 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (1, 1))
-   face 33 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (0.9998, 0.9998))
-   face 34 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (0.9996, 0.9996))
-   face 35 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (0.9994, 0.9994))
-   face 36 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (0.9992, 0.9992))
-   face 37 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (0.999, 0.999))
-   face 38 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (0.9988, 0.9988))
-   face 39 UVs: Maya ((0, 0), (1, 0), (1, 1)), ours ((0.0002, 0.0002), (0.9998, 0.0002), (0.9986, 0.9986))
-   ... 7 more
- ballShape history: Maya polyTweakUV1, polySphere1, ours polySphere1

- note: polyForceUV is not in the kit's cmds shim: run through the harness stand-in allset.uv_unitize (UV Editor > Modify > Unitize)
- note: ls -sl: Maya ['ball'], ours ['ball.f[0:47]']

### 1239_uve_layout_sphere: PASS

UV Editor > Modify > Layout (u3dLayout, defaults) after automatic projection of a sphere.


- note: ls -sl: Maya ['ball', 'ball.f[0:95]'], ours ['ball']

### 1240_uve_unfold_cylinder: FAIL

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

### 1241_uve_optimize_plane: FAIL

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

### 1242_uve_straighten_border: PASS

UV Editor > Modify > Straighten Border (polyStraightenUVBorder, defaults) on a sphere cap.


- note: ls -sl: Maya ['ball', 'ball.map[0:75]'], ours ['ball']

### 1243_uve_pin_selection: FAIL

UV Editor > Edit > Pin Selection (polyPinUV -value 1) on four UVs.

- unsupported: polyPinUV: Invalid flag 'q'
- query out_pin: Maya (1, 1, 1, 1, 0, 0), ours not reached

### 1244_uve_unpin_all: FAIL

UV Editor > Edit > Unpin All (polyPinUV -unpinned) after pinning four UVs.

- unsupported: polyPinUV: Invalid flag 'q'
- query out_pin: Maya (1, 1, 1, 1, 0, 0), ours not reached
- boxShape history: Maya polyPinUV1, polyCube1, ours polyPinUV2, polyPinUV1, polyCube1

### 1245_uve_unpin_selection: FAIL

UV Editor > Edit > Unpin Selection (polyPinUV -operation 1) on two of four pinned UVs.

- unsupported: polyPinUV: Invalid flag 'q'
- query out_pin: Maya (0, 0, 1, 1, 0, 0), ours not reached

- note: ls -sl: Maya ['box', 'box.map[0:1]'], ours ['box']

### 1246_uve_invert_pinning: FAIL

UV Editor > Edit > Invert Pinning (polyPinUV -operation 2) on UVs 0-5 with 0-3 pinned.

- unsupported: polyPinUV: Invalid flag 'q'
- query out_pin: Maya (0, 0, 0, 0, 0, 0), ours not reached

- note: ls -sl: Maya ['box', 'box.map[0:5]'], ours ['box']

### 1247_uve_cut_sphere: FAIL

UV Editor > Cut/Sew > Cut (polyMapCut) on a sphere's equator edges.

- ballShape UV count: Maya 70, ours 69
- ballShape: UVs differ on 8 of 48 faces
-   face 24 UVs: Maya ((0, 0.6667), (0.125, 0.6667), (0.125, 0.8333), (0, 0.8333)), ours ((0.0001923, 0.6667), (0.1252, 0.6667), (0.125, 0.8333), (0, 0.8333))
-   face 25 UVs: Maya ((0.125, 0.6667), (0.25, 0.6667), (0.25, 0.8333), (0.125, 0.8333)), ours ((0.1252, 0.6667), (0.2502, 0.6668), (0.25, 0.8333), (0.125, 0.8333))
-   face 26 UVs: Maya ((0.25, 0.6667), (0.375, 0.6667), (0.375, 0.8333), (0.25, 0.8333)), ours ((0.2502, 0.6668), (0.3751, 0.6668), (0.375, 0.8333), (0.25, 0.8333))
-   face 27 UVs: Maya ((0.375, 0.6667), (0.5, 0.6667), (0.5, 0.8333), (0.375, 0.8333)), ours ((0.3751, 0.6668), (0.5, 0.6669), (0.5, 0.8333), (0.375, 0.8333))
-   face 28 UVs: Maya ((0.5, 0.6667), (0.625, 0.6667), (0.625, 0.8333), (0.5, 0.8333)), ours ((0.5, 0.6669), (0.6249, 0.6668), (0.625, 0.8333), (0.5, 0.8333))
-   face 29 UVs: Maya ((0.625, 0.6667), (0.75, 0.6667), (0.75, 0.8333), (0.625, 0.8333)), ours ((0.6249, 0.6668), (0.7498, 0.6668), (0.75, 0.8333), (0.625, 0.8333))
-   face 30 UVs: Maya ((0.75, 0.6667), (0.875, 0.6667), (0.875, 0.8333), (0.75, 0.8333)), ours ((0.7498, 0.6668), (0.8748, 0.6667), (0.875, 0.8333), (0.75, 0.8333))
-   face 31 UVs: Maya ((0.875, 0.6667), (1, 0.6667), (1, 0.8333), (0.875, 0.8333)), ours ((0.8748, 0.6667), (1, 0.6667), (1, 0.8333), (0.875, 0.8333))

- note: ls -sl: Maya ['ball', 'ball.e[24:31]'], ours ['ball']

### 1248_uve_sew_cylinder: FAIL

UV Editor > Cut/Sew > Sew (polyMapSew) the seam edge of a cylinder.

- query out_node: Maya ('polyMapSew1'), ours None
- tubeShape history: Maya polyMapSew1, polyCylinder1, ours polyCylinder1

- note: polyMapSew is not in the kit's cmds shim: run through the harness stand-in allset.uv_sew (UV > Sew UV Edges)
- note: ls -sl: Maya ['tube', 'tube.e[16]'], ours ['tube.e[16]']

### 1249_uve_move_and_sew: PASS

UV Editor > Cut/Sew > Move and Sew (polyMapSewMove) after cutting a cube face out.


### 1250_uve_merge_uvs: FAIL

UV Editor > Cut/Sew > Merge (polyMergeUV -distance 0.01) on a cut cylinder seam.

- error in ours: RuntimeError: select: components of type ['map'] are not supported
- query out_n: Maya 16, ours not reached
- query out_node: Maya ('polyMergeUV1'), ours not reached
- tubeShape history: Maya polyMergeUV1, polyPlanarProj1, polyCylinder1, ours polyPlanarProj1, polyCylinder1

- note: polyMergeUV is not in the kit's cmds shim: run through the harness stand-in allset.uv_merge (UV > Merge UVs)
- note: ls -sl: Maya ['tube', 'tube.map[0:15]'], ours ['tube']

### 1251_uve_auto_seams_torus: FAIL

UV Editor > Cut/Sew > Auto Seams (u3dAutoSeam -s 0 -p 1) on a torus.

- ringShape history: Maya polyMapCut1, polyTorus1, ours polyTorus1

- note: ls -sl: Maya ['ring', 'ring.e[30:35]', 'ring.e[126]', 'ring.e[138]'], ours ['ring']

### 1252_uve_create_uv_shell: FAIL

UV Editor > Cut/Sew > Create UV Shell (CreateUVShellAlongBorder) from four faces of a sphere.

- ballShape: UVs differ on 4 of 48 faces
-   face 8 UVs: Maya ((0, 0.3333), (0.125, 0.3333), (0.125, 0.5), (0, 0.5)), ours ((0.0001897, 0.3334), (0.1252, 0.3334), (0.1252, 0.4999), (0.0001897, 0.4999))
-   face 9 UVs: Maya ((0.125, 0.3333), (0.25, 0.3333), (0.25, 0.5), (0.125, 0.5)), ours ((0.1252, 0.3334), (0.25, 0.3335), (0.25, 0.4998), (0.1252, 0.4999))
-   face 10 UVs: Maya ((0.25, 0.3333), (0.375, 0.3333), (0.375, 0.5), (0.25, 0.5)), ours ((0.25, 0.3335), (0.3748, 0.3334), (0.3748, 0.4999), (0.25, 0.4998))
-   face 11 UVs: Maya ((0.375, 0.3333), (0.5, 0.3333), (0.5, 0.5), (0.375, 0.5)), ours ((0.3748, 0.3334), (0.4998, 0.3334), (0.4998, 0.4999), (0.3748, 0.4999))
- ballShape history: Maya polyMapCut1, polySphere1, ours polySphere1

- note: mel:CreateUVShellAlongBorder is not in the kit's cmds shim: run through the harness stand-in the kit's UV Editor > Cut > Sew > Create UV Shell menu operator (runtime command CreateUVShellAlongBorder)

### 1253_uve_uvset_create: PASS

UV Editor > UV Sets > Create Empty UV Set on a sphere.


### 1254_uve_uvset_copy: PASS

UV Editor > UV Sets > Copy UVs to UV Set > Copy into New UV Set on a sphere.


### 1255_uve_uvset_rename: FAIL

UV Editor > UV Sets > Rename Current UV Set... on a sphere.

- query out_r: Maya None, ours ('base')

### 1256_uve_uvset_delete: PASS

UV Editor > UV Sets > Delete Current UV Set on a sphere.


### 1257_hs_checker: PASS

Hypershade > Create > 2D Textures > Checker (shadingNode -asTexture checker): node name, type and default values.


### 1258_hs_file: PASS

Hypershade > Create > 2D Textures > File (shadingNode -asTexture file): node name, type and default values.


### 1259_hs_fractal: FAIL

Hypershade > Create > 2D Textures > Fractal (shadingNode -asTexture fractal): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'fractal' node (texture nodes: file)
- query out_attrs: Maya {'amplitude': 1.0, 'ratio': 0.7070000171661377, 'threshold': 0.0}, ours not reached
- query out_name: Maya 'fractal1', ours not reached
- query out_type: Maya 'fractal', ours not reached
- selection: Maya ['fractal1'], ours []

### 1260_hs_grid: FAIL

Hypershade > Create > 2D Textures > Grid (shadingNode -asTexture grid): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'grid' node (texture nodes: file)
- query out_attrs: Maya {'lineColor': [[1.0, 1.0, 1.0]], 'fillerColor': [[0.0, 0.0, 0.0]], 'uWidth': 0.10000000149011612}, ours not reached
- query out_name: Maya 'grid1', ours not reached
- query out_type: Maya 'grid', ours not reached
- selection: Maya ['grid1'], ours []

### 1261_hs_mountain: FAIL

Hypershade > Create > 2D Textures > Mountain (shadingNode -asTexture mountain): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'mountain' node (texture nodes: file)
- query out_attrs: Maya {'snowColor': [[1.0, 1.0, 1.0]], 'rockColor': [[0.2619999945163727, 0.10199999809265137, 0.0]], 'amplitude': 1.0}, ours not reached
- query out_name: Maya 'mountain1', ours not reached
- query out_type: Maya 'mountain', ours not reached
- selection: Maya ['mountain1'], ours []

### 1262_hs_noise: PASS

Hypershade > Create > 2D Textures > Noise (shadingNode -asTexture noise): node name, type and default values.


### 1263_hs_ramp: PASS

Hypershade > Create > 2D Textures > Ramp (shadingNode -asTexture ramp): node name, type and default values.


### 1264_hs_water: FAIL

Hypershade > Create > 2D Textures > Water (shadingNode -asTexture water): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'water' node (texture nodes: file)
- query out_attrs: Maya {'numberOfWaves': 8, 'waveTime': 0.0}, ours not reached
- query out_name: Maya 'water1', ours not reached
- query out_type: Maya 'water', ours not reached
- selection: Maya ['water1'], ours []

### 1265_hs_movie: FAIL

Hypershade > Create > 2D Textures > Movie (shadingNode -asTexture movie): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'movie' node (texture nodes: file)
- query out_attrs: Maya {'colorGain': [[1.0, 1.0, 1.0]], 'useFrameExtension': False}, ours not reached
- query out_name: Maya 'movie1', ours not reached
- query out_type: Maya 'movie', ours not reached
- selection: Maya ['movie1'], ours []

### 1266_hs_psdfiletex: FAIL

Hypershade > Create > 2D Textures > PSD File (shadingNode -asTexture psdFileTex): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'psdFileTex' node (texture nodes: file)
- query out_attrs: Maya {'colorGain': [[1.0, 1.0, 1.0]], 'filterType': 3}, ours not reached
- query out_name: Maya 'psdFileTex1', ours not reached
- query out_type: Maya 'psdFileTex', ours not reached
- selection: Maya ['psdFileTex1'], ours []

### 1267_hs_brownian: FAIL

Hypershade > Create > 3D Textures > Brownian (shadingNode -asTexture brownian): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'brownian' node (texture nodes: file)
- query out_attrs: Maya {'lacunarity': 4.0, 'increment': 0.10000000149011612, 'octaves': 3.0}, ours not reached
- query out_name: Maya 'brownian1', ours not reached
- query out_type: Maya 'brownian', ours not reached
- selection: Maya ['brownian1'], ours []

### 1268_hs_cloud: FAIL

Hypershade > Create > 3D Textures > Cloud (shadingNode -asTexture cloud): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'cloud' node (texture nodes: file)
- query out_attrs: Maya {'color1': [[0.0, 0.0, 0.0]], 'color2': [[1.0, 1.0, 1.0]], 'contrast': 0.5}, ours not reached
- query out_name: Maya 'cloud1', ours not reached
- query out_type: Maya 'cloud', ours not reached
- selection: Maya ['cloud1'], ours []

### 1269_hs_granite: FAIL

Hypershade > Create > 3D Textures > Granite (shadingNode -asTexture granite): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'granite' node (texture nodes: file)
- query out_attrs: Maya {'color1': [[0.0, 0.0, 0.0]], 'cellSize': 0.15000000596046448, 'density': 1.0}, ours not reached
- query out_name: Maya 'granite1', ours not reached
- query out_type: Maya 'granite', ours not reached
- selection: Maya ['granite1'], ours []

### 1270_hs_leather: FAIL

Hypershade > Create > 3D Textures > Leather (shadingNode -asTexture leather): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'leather' node (texture nodes: file)
- query out_attrs: Maya {'cellColor': [[0.37299999594688416, 0.15700000524520874, 0.05900000035762787]], 'creaseColor': [[0.23499999940395355, 0.11800000071525574, 0.0]], 'cellSize': 0.5}, ours not reached
- query out_name: Maya 'leather1', ours not reached
- query out_type: Maya 'leather', ours not reached
- selection: Maya ['leather1'], ours []

### 1271_hs_marble: FAIL

Hypershade > Create > 3D Textures > Marble (shadingNode -asTexture marble): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'marble' node (texture nodes: file)
- query out_attrs: Maya {'fillerColor': [[1.0, 1.0, 1.0]], 'veinColor': [[0.2980000078678131, 0.0, 0.0]], 'veinWidth': 0.10000000149011612}, ours not reached
- query out_name: Maya 'marble1', ours not reached
- query out_type: Maya 'marble', ours not reached
- selection: Maya ['marble1'], ours []

### 1272_hs_rock: FAIL

Hypershade > Create > 3D Textures > Rock (shadingNode -asTexture rock): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'rock' node (texture nodes: file)
- query out_attrs: Maya {'color1': [[0.23499999940395355, 0.0, 0.0]], 'color2': [[1.0, 1.0, 1.0]], 'grainSize': 0.009999999776482582}, ours not reached
- query out_name: Maya 'rock1', ours not reached
- query out_type: Maya 'rock', ours not reached
- selection: Maya ['rock1'], ours []

### 1273_hs_solidfractal: FAIL

Hypershade > Create > 3D Textures > Solid Fractal (shadingNode -asTexture solidFractal): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'solidFractal' node (texture nodes: file)
- query out_attrs: Maya {'amplitude': 1.0, 'ratio': 0.7070000171661377, 'threshold': 0.0}, ours not reached
- query out_name: Maya 'solidFractal1', ours not reached
- query out_type: Maya 'solidFractal', ours not reached
- selection: Maya ['solidFractal1'], ours []

### 1274_hs_stucco: FAIL

Hypershade > Create > 3D Textures > Stucco (shadingNode -asTexture stucco): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'stucco' node (texture nodes: file)
- query out_attrs: Maya {'shaker': 20.0, 'channel1': [[1.0, 0.0, 0.0]]}, ours not reached
- query out_name: Maya 'stucco1', ours not reached
- query out_type: Maya 'stucco', ours not reached
- selection: Maya ['stucco1'], ours []

### 1275_hs_volumenoise: FAIL

Hypershade > Create > 3D Textures > Volume Noise (shadingNode -asTexture volumeNoise): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'volumeNoise' node (texture nodes: file)
- query out_attrs: Maya {'threshold': 0.0, 'amplitude': 1.0, 'frequencyRatio': 2.0}, ours not reached
- query out_name: Maya 'volumeNoise1', ours not reached
- query out_type: Maya 'volumeNoise', ours not reached
- selection: Maya ['volumeNoise1'], ours []

### 1276_hs_wood: FAIL

Hypershade > Create > 3D Textures > Wood (shadingNode -asTexture wood): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'wood' node (texture nodes: file)
- query out_attrs: Maya {'fillerColor': [[0.8240000009536743, 0.6269999742507935, 0.47099998593330383]], 'veinColor': [[0.15700000524520874, 0.07800000160932541, 0.039000000804662704]], 'veinSpread': 0.25}, ours not reached
- query out_name: Maya 'wood1', ours not reached
- query out_type: Maya 'wood', ours not reached
- selection: Maya ['wood1'], ours []

### 1277_hs_envsky: FAIL

Hypershade > Create > Environment Textures > Env Sky (shadingNode -asTexture envSky): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'envSky' node (texture nodes: file)
- query out_attrs: Maya {'totalBrightness': 1.0, 'elevation': 45.0}, ours not reached
- query out_name: Maya 'envSky1', ours not reached
- query out_type: Maya 'envSky', ours not reached
- selection: Maya ['envSky1'], ours []

### 1278_hs_envball: FAIL

Hypershade > Create > Environment Textures > Env Ball (shadingNode -asTexture envBall): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'envBall' node (texture nodes: file)
- query out_attrs: Maya {'eyeSpace': False, 'reflect': True}, ours not reached
- query out_name: Maya 'envBall1', ours not reached
- query out_type: Maya 'envBall', ours not reached
- selection: Maya ['envBall1'], ours []

### 1279_hs_layeredtexture: FAIL

Hypershade > Create > Layered Texture (shadingNode -asTexture layeredTexture): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'layeredTexture' node (texture nodes: file)
- query out_attrs: Maya {'alphaIsLuminance': False}, ours not reached
- query out_name: Maya 'layeredTexture1', ours not reached
- query out_type: Maya 'layeredTexture', ours not reached
- selection: Maya ['layeredTexture1'], ours []

### 1280_hs_bump2d: PASS

Hypershade > Create > General Utilities > Bump 2d (shadingNode -asUtility bump2d): node name, type and default values.


### 1281_hs_bump3d: FAIL

Hypershade > Create > General Utilities > Bump 3d (shadingNode -asUtility bump3d): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'bump3d' node
- query out_attrs: Maya {'bumpDepth': 1.0}, ours not reached
- query out_name: Maya 'bump3d1', ours not reached
- query out_type: Maya 'bump3d', ours not reached
- selection: Maya ['bump3d1'], ours []

### 1282_hs_condition: PASS

Hypershade > Create > General Utilities > Condition (shadingNode -asUtility condition): node name, type and default values.


### 1283_hs_place2dtexture: PASS

Hypershade > Create > General Utilities > 2d Placement (shadingNode -asUtility place2dTexture): node name, type and default values.


### 1284_hs_reverse: PASS

Hypershade > Create > General Utilities > Reverse (shadingNode -asUtility reverse): node name, type and default values.


### 1285_hs_samplerinfo: FAIL

Hypershade > Create > General Utilities > Sampler Info (shadingNode -asUtility samplerInfo): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'samplerInfo' node
- query out_attrs: Maya {'facingRatio': 0.0}, ours not reached
- query out_name: Maya 'samplerInfo1', ours not reached
- query out_type: Maya 'samplerInfo', ours not reached
- selection: Maya ['samplerInfo1'], ours []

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


### 1291_hs_contrast: FAIL

Hypershade > Create > Color Utilities > Contrast (shadingNode -asUtility contrast): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'contrast' node
- query out_attrs: Maya {'contrast': [[2.0, 2.0, 2.0]], 'bias': [[0.5, 0.5, 0.5]]}, ours not reached
- query out_name: Maya 'contrast1', ours not reached
- query out_type: Maya 'contrast', ours not reached
- selection: Maya ['contrast1'], ours []

### 1292_hs_gammacorrect: FAIL

Hypershade > Create > Color Utilities > Gamma Correct (shadingNode -asUtility gammaCorrect): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'gammaCorrect' node
- query out_attrs: Maya {'gamma': [[1.0, 1.0, 1.0]]}, ours not reached
- query out_name: Maya 'gammaCorrect1', ours not reached
- query out_type: Maya 'gammaCorrect', ours not reached
- selection: Maya ['gammaCorrect1'], ours []

### 1293_hs_hsvtorgb: FAIL

Hypershade > Create > Color Utilities > Hsv To Rgb (shadingNode -asUtility hsvToRgb): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'hsvToRgb' node
- query out_attrs: Maya {'inHsv': [[0.0, 0.0, 0.0]]}, ours not reached
- query out_name: Maya 'hsvToRgb1', ours not reached
- query out_type: Maya 'hsvToRgb', ours not reached
- selection: Maya ['hsvToRgb1'], ours []

### 1294_hs_rgbtohsv: FAIL

Hypershade > Create > Color Utilities > Rgb To Hsv (shadingNode -asUtility rgbToHsv): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'rgbToHsv' node
- query out_attrs: Maya {'inRgb': [[0.0, 0.0, 0.0]]}, ours not reached
- query out_name: Maya 'rgbToHsv1', ours not reached
- query out_type: Maya 'rgbToHsv', ours not reached
- selection: Maya ['rgbToHsv1'], ours []

### 1295_hs_luminance: FAIL

Hypershade > Create > Color Utilities > Luminance (shadingNode -asUtility luminance): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'luminance' node
- query out_attrs: Maya {'value': [[0.0, 0.0, 0.0]]}, ours not reached
- query out_name: Maya 'luminance1', ours not reached
- query out_type: Maya 'luminance', ours not reached
- selection: Maya ['luminance1'], ours []

### 1296_hs_remapvalue: PASS

Hypershade > Create > Color Utilities > Remap Value (shadingNode -asUtility remapValue): node name, type and default values.


### 1297_hs_remapcolor: FAIL

Hypershade > Create > Color Utilities > Remap Color (shadingNode -asUtility remapColor): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'remapColor' node
- query out_attrs: Maya {'inputMin': 0.0, 'inputMax': 1.0}, ours not reached
- query out_name: Maya 'remapColor1', ours not reached
- query out_type: Maya 'remapColor', ours not reached
- selection: Maya ['remapColor1'], ours []

### 1298_hs_remaphsv: FAIL

Hypershade > Create > Color Utilities > Remap Hsv (shadingNode -asUtility remapHsv): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'remapHsv' node
- query out_attrs: Maya {'inputMin': 0.0, 'inputMax': 1.0}, ours not reached
- query out_name: Maya 'remapHsv1', ours not reached
- query out_type: Maya 'remapHsv', ours not reached
- selection: Maya ['remapHsv1'], ours []

### 1299_hs_blendtwoattr: FAIL

Hypershade > Create > Scalar Utilities > Blend Two Attr (shadingNode -asUtility blendTwoAttr): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'blendTwoAttr' node
- query out_attrs: Maya {'attributesBlender': 0.0}, ours not reached
- query out_name: Maya 'blendTwoAttr1', ours not reached
- query out_type: Maya 'blendTwoAttr', ours not reached
- selection: Maya ['blendTwoAttr1'], ours []

### 1300_hs_absolute: FAIL

Hypershade > Create > Math Utilities > Operation > Absolute (shadingNode -asUtility absolute): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'absolute' node
- query out_attrs: Maya {'input': 0.0}, ours not reached
- query out_name: Maya 'absolute1', ours not reached
- query out_type: Maya 'absolute', ours not reached
- selection: Maya ['absolute1'], ours []

### 1301_hs_sum: FAIL

Hypershade > Create > Math Utilities > Operation > Sum (shadingNode -asUtility sum): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'sum' node
- query out_name: Maya 'sum1', ours not reached
- query out_type: Maya 'sum', ours not reached
- selection: Maya ['sum1'], ours []

### 1302_hs_multiply: FAIL

Hypershade > Create > Math Utilities > Operation > Multiply (shadingNode -asUtility multiply): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'multiply' node
- query out_name: Maya 'multiply1', ours not reached
- query out_type: Maya 'multiply', ours not reached
- selection: Maya ['multiply1'], ours []

### 1303_hs_divide: FAIL

Hypershade > Create > Math Utilities > Operation > Divide (shadingNode -asUtility divide): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'divide' node
- query out_attrs: Maya {'input1': 0.0, 'input2': 1.0}, ours not reached
- query out_name: Maya 'divide1', ours not reached
- query out_type: Maya 'divide', ours not reached
- selection: Maya ['divide1'], ours []

### 1304_hs_lerp: FAIL

Hypershade > Create > Math Utilities > Operation > Lerp (shadingNode -asUtility lerp): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'lerp' node
- query out_attrs: Maya {'input1': 0.0, 'input2': 0.0, 'weight': 0.0}, ours not reached
- query out_name: Maya 'lerp1', ours not reached
- query out_type: Maya 'lerp', ours not reached
- selection: Maya ['lerp1'], ours []

### 1305_hs_lightfog: FAIL

Hypershade > Create > Volumetric Materials > Light Fog (shadingNode -asShader lightFog): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'lightFog' node
- query out_attrs: Maya {'color': [[1.0, 1.0, 1.0]], 'density': 1.0}, ours not reached
- query out_name: Maya 'lightFog1', ours not reached
- query out_type: Maya 'lightFog', ours not reached
- selection: Maya ['lightFog1'], ours []

### 1306_hs_volumefog: FAIL

Hypershade > Create > Volumetric Materials > Volume Fog (shadingNode -asShader volumeFog): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'volumeFog' node
- query out_attrs: Maya {'color': [[0.8999999761581421, 0.8999999761581421, 0.8999999761581421]], 'density': 1.0}, ours not reached
- query out_name: Maya 'volumeFog1', ours not reached
- query out_type: Maya 'volumeFog', ours not reached
- selection: Maya ['volumeFog1'], ours []

### 1307_hs_volumeshader: FAIL

Hypershade > Create > Volumetric Materials > Volume Shader (shadingNode -asShader volumeShader): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'volumeShader' node
- query out_attrs: Maya {'outColor': [[0.0, 0.0, 0.0]]}, ours not reached
- query out_name: Maya 'volumeShader1', ours not reached
- query out_type: Maya 'volumeShader', ours not reached
- selection: Maya ['volumeShader1'], ours []

### 1308_hs_shadingmap: FAIL

Hypershade > Create > Materials > Shading Map (shadingNode -asShader shadingMap): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'shadingMap' node
- query out_attrs: Maya {'color': [[0.5, 0.5, 0.5]]}, ours not reached
- query out_name: Maya 'shadingMap1', ours not reached
- query out_type: Maya 'shadingMap', ours not reached
- selection: Maya ['shadingMap1'], ours []

### 1309_hs_usebackground: FAIL

Hypershade > Create > Materials > Use Background (shadingNode -asShader useBackground): node name, type and default values.

- error in ours: ValueError: No object matches name: useBackground1
- query out_attrs: Maya {'specularColor': [[0.5, 0.5, 0.5]], 'reflectivity': 0.5}, ours not reached

### 1310_hs_hairtubeshader: FAIL

Hypershade > Create > Materials > Hair Tube Shader (shadingNode -asShader hairTubeShader): node name, type and default values.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'hairTubeShader' node
- query out_attrs: Maya {'specularPower': 20.0}, ours not reached
- query out_name: Maya 'hairTubeShader1', ours not reached
- query out_type: Maya 'hairTubeShader', ours not reached
- selection: Maya ['hairTubeShader1'], ours []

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

### 1315_hs_place3d: FAIL

Hypershade > Create > General Utilities > 3d Placement (shadingNode -asUtility place3dTexture): a transform node.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'place3dTexture' node
- query out_name: Maya 'place3dTexture1', ours not reached
- query out_type: Maya 'place3dTexture', ours not reached
- transforms missing in ours: place3dTexture1
- selection: Maya ['place3dTexture1'], ours []

### 1316_hs_duplicate_network: FAIL

Hypershade > Edit > Duplicate > Shading Network (duplicate -upstreamNodes) of a blinn with a checker.

- error in ours: ValueError: No object matches name: blinn1
- query out_dup: Maya ('blinn2', 'checker2'), ours not reached
- query out_mats: Maya ('blinn1', 'blinn2', 'lambert1', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached
- query out_up: Maya ('checker2'), ours not reached

### 1317_hs_duplicate_without_network: FAIL

Hypershade > Edit > Duplicate > Without Network (duplicate) of a blinn with a checker.

- error in ours: ValueError: No object matches name: blinn1
- query out_dup: Maya ('blinn2'), ours not reached
- query out_mats: Maya ('blinn1', 'blinn2', 'lambert1', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached
- query out_up: Maya None, ours not reached

### 1318_hs_select_objects_with_materials: FAIL

Hypershade > Edit > Select Objects with Materials (hyperShade -objects) for a blinn on two of three cubes.

- query out_sel: Maya ('box0Shape', 'box2Shape'), ours ('box0', 'box2')

- note: ls -sl: Maya ['box0Shape', 'box2Shape'], ours ['box0', 'box2']

### 1319_hs_delete_unused: FAIL

Hypershade > Edit > Delete Unused Nodes (MLdeleteUnused): an assigned blinn stays, an unassigned phong with a checker goes.

- query out_tex: Maya (), ours ('checker1')
- selection: Maya [], ours ['checker1']

- note: mel:MLdeleteUnused is not in the kit's cmds shim: run through the harness stand-in the kit's Hypershade > Edit > Delete Unused Nodes menu operator (runtime command MLdeleteUnused)
