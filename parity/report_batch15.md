# Maya parity report

Generated 2026-11-25T08:02:32. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-25T07:50:31).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 2400_ncl_create | FAIL | 3 |  |  |
| 2401_ncl_passive_collider | PASS | 0 |  |  |
| 2402_ncl_remove | PASS | 0 |  |  |
| 2403_ncl_delete_history | FAIL | 6 | unsupported |  |
| 2404_ncl_display_input | FAIL | 5 | unsupported |  |
| 2405_ncl_display_current | FAIL | 3 | unsupported |  |
| 2406_ncl_rest_to_start | FAIL | 3 | unsupported |  |
| 2407_ncl_rest_to_input | FAIL | 3 | unsupported |  |
| 2408_ncl_rest_to_mesh | FAIL | 4 | unsupported |  |
| 2409_ncl_local_to_world | FAIL | 7 | unsupported |  |
| 2410_ncl_world_to_local | FAIL | 3 | unsupported |  |
| 2411_ncn_component | FAIL | 7 | unsupported |  |
| 2412_ncn_transform_constraint | FAIL | 7 | unsupported |  |
| 2413_ncn_component_to_component | FAIL | 7 | unsupported |  |
| 2414_ncn_force_field | FAIL | 7 | unsupported |  |
| 2415_ncn_point_to_surface | FAIL | 7 | unsupported |  |
| 2416_ncn_slide_on_surface | FAIL | 7 | unsupported |  |
| 2417_ncn_tearable_surface | FAIL | 9 | unsupported |  |
| 2418_ncn_disable_collision | FAIL | 7 | unsupported |  |
| 2419_ncn_attract_to_matching_mesh | FAIL | 7 | unsupported |  |
| 2420_ncn_weld_adjacent_borders | FAIL | 7 | unsupported |  |
| 2421_ncn_exclude_collide_pairs | FAIL | 7 | unsupported |  |
| 2422_ncn_add_members | FAIL | 3 | unsupported |  |
| 2423_ncn_remove_members | FAIL | 3 | unsupported |  |
| 2424_ncn_select_members | FAIL | 3 | unsupported |  |
| 2425_ncn_remove_dynamic_constraint | FAIL | 6 | unsupported |  |
| 2426_ed_delete_all_dynamic_constraints | FAIL | 6 | unsupported |  |
| 2427_se_all_dynamic_constraints | FAIL | 4 | unsupported |  |
| 2428_mo_evaluate_dynamic_constraints | UNVERIFIED | 5 | unsupported |  |
| 2429_mo_evaluate_ncloths | UNVERIFIED | 3 | unsupported |  |
| 2430_mo_evaluate_nparticles | UNVERIFIED | 3 | unsupported |  |
| 2431_mo_evaluate_nrigids | UNVERIFIED | 3 | unsupported |  |
| 2432_dp_hide_ncloths | UNVERIFIED | 2 | unsupported |  |
| 2433_dp_show_ncloths | UNVERIFIED | 2 | unsupported |  |
| 2434_dp_hide_nparticles | UNVERIFIED | 2 | unsupported |  |
| 2435_dp_show_nparticles | UNVERIFIED | 2 | unsupported |  |
| 2436_dp_hide_nrigids | UNVERIFIED | 2 | unsupported |  |
| 2437_dp_show_nrigids | UNVERIFIED | 2 | unsupported |  |
| 2438_dp_hide_dynamicconstraints | UNVERIFIED | 4 | unsupported |  |
| 2439_dp_show_dynamicconstraints | UNVERIFIED | 4 | unsupported |  |
| 2440_nh_create_hair | FAIL | 6 | unsupported |  |
| 2441_nh_unlock_length | PASS | 0 |  |  |
| 2442_nh_straighten | PASS | 0 | adapter |  |
| 2443_nh_smooth | FAIL | 3 | unsupported |  |
| 2444_nh_curl | PASS | 0 | adapter |  |
| 2445_nh_bend | PASS | 0 | adapter |  |
| 2446_nh_scale_curvature | PASS | 0 | adapter |  |
| 2447_fl_3d_container | PASS | 0 |  |  |
| 2448_fl_2d_container | PASS | 0 |  |  |
| 2449_fl_emitter | FAIL | 8 | unsupported |  |
| 2450_fl_emit_from_object | FAIL | 8 | unsupported |  |
| 2451_fl_ocean | FAIL | 5 | unsupported |  |
| 2452_fl_pond | FAIL | 8 | unsupported |  |
| 2455_fl_make_collide | FAIL | 8 | unsupported |  |
| 2456_tn_fill_solid | PASS | 0 |  |  |
| 2457_tn_fill_lightangle | PASS | 0 |  |  |
| 2458_tn_fill_shadedbrightness | FAIL | 1 |  |  |
| 2459_tn_fill_threetonebrightness | FAIL | 1 |  |  |
| 2460_tn_fill_darkprofile | FAIL | 1 |  |  |
| 2461_tn_fill_rimlight | FAIL | 1 |  |  |
| 2462_tn_fill_circlehighlight | FAIL | 1 |  |  |
| 2463_tn_reverse_surfaces | FAIL | 10 |  |  |
| 2464_tn_bg_color_persp | PASS | 0 |  |  |
| 2465_tn_bg_color_front | PASS | 0 |  |  |
| 2466_tn_bg_color_side | PASS | 0 |  |  |
| 2467_tn_bg_color_top | PASS | 0 |  |  |
| 2468_df_shrinkwrap_set_target | FAIL | 15 | adapter |  |
| 2469_df_shrinkwrap_remove_target | UNVERIFIED | 4 | adapter |  |
| 2470_df_shrinkwrap_set_inner | FAIL | 15 | adapter |  |
| 2471_df_shrinkwrap_remove_inner | UNVERIFIED | 15 | adapter |  |
| 2472_df_shrinkwrap_add_surfaces | FAIL | 16 | adapter |  |
| 2473_df_shrinkwrap_remove_surfaces | FAIL | 5 | adapter |  |
| 2475_df_blend_shape_swap | LIMIT | 4 |  |  |
| 2476_hs_delete | FAIL | 5 |  |  |
| 2477_hs_delete_all_utilities | UNVERIFIED | 4 | unsupported |  |
| 2478_hs_select_utilities | UNVERIFIED | 2 | unsupported |  |
| 2479_hs_delete_all_bake_sets | UNVERIFIED | 2 | unsupported |  |
| 2480_hs_select_bake_sets | UNVERIFIED | 3 | unsupported |  |
| 2481_hs_delete_duplicate_networks | FAIL | 5 | unsupported |  |
| 2482_hs_duplicate_with_connections | PASS | 0 |  |  |
| 2483_hs_hairphysicalshader | PASS | 0 |  |  |
| 2484_hs_fluidtexture2d | FAIL | 7 |  |  |
| 2485_hs_fluidtexture3d | FAIL | 7 |  |  |
| 2486_hs_heightfield | FAIL | 7 |  |  |
| 2487_hs_fluidshape | FAIL | 7 |  |  |
| 2488_hs_imageplane | FAIL | 7 |  |  |
| 2489_uv_camera_based | FAIL | 11 |  |  |
| 2490_se_to_face_path | PASS | 0 |  |  |
| 2491_uv_to_face_path | PASS | 0 |  |  |
| 2492_se_cluster_curve | FAIL | 5 |  |  |
| 2493_se_all_strokes | PASS | 0 |  |  |
| 2494_ed_delete_all_strokes | PASS | 0 |  |  |
| 2495_se_mask_vertex_face | UNVERIFIED | 3 | unsupported |  |
| 2496_se_mask_control_vertex | UNVERIFIED | 3 | unsupported |  |
| 2497_se_mask_curve_point | UNVERIFIED | 3 | unsupported |  |
| 2499_se_mask_hull | UNVERIFIED | 3 | unsupported |  |
| 2501_se_mask_surface_point | UNVERIFIED | 3 | unsupported |  |
| 2502_fs_volume_curve | FAIL | 5 | unsupported |  |
| 2504_fs_connect_to_time | FAIL | 2 |  |  |
| 2505_fs_initial_state_all | FAIL | 4 | unsupported |  |
| 2506_fs_barrier_constraint | FAIL | 6 | unsupported |  |
| 2507_fs_nail_constraint | FAIL | 1 |  |  |
| 2508_fs_rigid_body_collision | PASS | 0 |  |  |
| 2509_np_goal | FAIL | 3 | unsupported |  |
| 2510_np_create_springs | FAIL | 5 | unsupported |  |
| 2511_np_create_emitter | FAIL | 8 | unsupported |  |
| 2513_np_use_selected_emitter | FAIL | 4 | unsupported |  |
| 2515_ef_lightning | FAIL | 6 | unsupported |  |
| 2517_ef_surfaceflow | FAIL | 10 | unsupported |  |
| 2518_md_assign_new_set | FAIL | 4 | unsupported |  |
| 2521_sh_add_selection_combination | PASS | 0 |  |  |
| 2525_vi_update_snapshot | FAIL | 29 | unsupported |  |
| 2526_vi_bm_delete | UNVERIFIED | 2 | unsupported |  |
| 2527_vi_bm_delete_all | PASS | 0 |  |  |
| 2528_ge_set_curve_colors | PASS | 0 |  |  |
| 2529_pb_play | UNVERIFIED | 3 | unsupported |  |
| 2530_pb_backward | UNVERIFIED | 3 | unsupported |  |
| 2531_pb_stop | UNVERIFIED | 3 | unsupported |  |
| 2532_fi_archive_scene | FAIL | 3 | unsupported |  |
| 2533_cr_stereo_camera | FAIL | 6 |  |  |
| 2534_nh_delete_entire_hair_system | FAIL | 6 | unsupported |  |
| 2535_nh_delete_hair | FAIL | 5 | unsupported |  |
| 2542_nh_set_start_position_from_current | FAIL | 7 | unsupported |  |
| 2543_nh_set_start_position_from_rest | FAIL | 7 | unsupported |  |
| 2544_nh_set_rest_position_from_start | FAIL | 7 | unsupported |  |
| 2545_nh_set_rest_position_from_current | FAIL | 7 | unsupported |  |
| 2546_nh_convert_follicles | FAIL | 5 | unsupported |  |
| 2547_nh_convert_start_curves | FAIL | 5 | unsupported |  |
| 2548_nh_convert_rest_curves | FAIL | 5 | unsupported |  |
| 2549_nh_convert_hair_systems | FAIL | 5 | unsupported |  |
| 2550_nh_randomize_follicles | FAIL | 4 | unsupported |  |
| 2551_fl_addoceansurfacelocator | FAIL | 6 | unsupported |  |
| 2552_fl_addoceandynamiclocator | FAIL | 6 | unsupported |  |
| 2553_fl_addboatlocator | FAIL | 6 | unsupported |  |
| 2554_fl_addoceanpreviewplane | FAIL | 6 | unsupported |  |
| 2555_fl_floatselectedobjects | FAIL | 7 | unsupported |  |
| 2556_fl_makeboats | FAIL | 7 | unsupported |  |
| 2557_fl_makemotorboats | FAIL | 7 | unsupported |  |
| 2558_fl_createoceanwake | FAIL | 6 | unsupported |  |
| 2560_mo_convert_fluid_to_polygons | FAIL | 7 | unsupported |  |
| 2561_mo_convert_nparticle_to_polygons | FAIL | 8 | unsupported |  |
| 2562_mo_publish_selection_transform | PASS | 0 |  |  |
| 2563_mo_publish_parent_anchor | PASS | 0 |  |  |
| 2564_mo_publish_child_anchor | PASS | 0 |  |  |
| 2565_mo_unpublish_parent_anchor | PASS | 0 |  |  |
| 2566_mo_unpublish_child_anchor | PASS | 0 |  |  |
| 2568_mo_publish_connections | PASS | 0 |  |  |

## Details

### 2400_ncl_create: FAIL

nCloth > Create nCloth (nClothCreate) on a 4x4 plane: nCloth1, nucleus1, the output mesh.

- error in ours: ValueError: No attribute 'localSpaceOutput' on nCloth1
- query out_sh: Maya (('clothShape', True), ('outputCloth1', False)), ours (('outputCloth1', False))
- query out_space: Maya True, ours not reached

### 2401_ncl_passive_collider: PASS

nCloth > Create Passive Collider (nClothMakeCollide) on a cube next to a cloth.


### 2402_ncl_remove: PASS

nCloth > Remove nCloth (nClothRemove) of the selected cloth: the nCloth node goes, the mesh stays.


### 2403_ncl_delete_history: FAIL

nCloth > Delete History (nClothDeleteHistory) of the selected cloth.

- unsupported: mel nClothDeleteHistory
- query out_c: Maya ('nClothShape1'), ours not reached
- query out_nu: Maya ('nucleus1'), ours not reached
- query out_sh: Maya (('clothShape', True), ('outputCloth1', False)), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1 history: Maya time1, ours time1, polyPlane1

### 2404_ncl_display_input: FAIL

nCloth > Display Input Mesh (nClothDisplayInputMesh): the input shape shown, the output hidden.

- unsupported: mel nClothDisplayInputMesh
- query out_sh: Maya (('clothShape', False), ('outputCloth1', True)), ours not reached
- query out_v: Maya (('clothShape', True), ('outputCloth1', True)), ours not reached
- cloth shape: Maya 'clothShape', ours 'outputCloth1'
- Maya names the shape clothShape, ours outputCloth1

### 2405_ncl_display_current: FAIL

nCloth > Display Current Mesh (nClothDisplayCurrentMesh) after Display Input Mesh.

- unsupported: mel nClothDisplayInputMesh
- query out_sh: Maya (('clothShape', True), ('outputCloth1', False)), ours not reached
- query out_v: Maya (('clothShape', True), ('outputCloth1', True)), ours not reached

### 2406_ncl_rest_to_start: FAIL

nCloth > Rest Shape > Set Rest To Start Shape (nClothRestToInputStart).

- unsupported: mel nClothRestToInputStart
- query out_rest: Maya None, ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached

### 2407_ncl_rest_to_input: FAIL

nCloth > Rest Shape > Connect Input Mesh to Rest Shape (nClothRestToInput).

- unsupported: mel nClothRestToInput
- query out_rest: Maya ('clothShape'), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached

### 2408_ncl_rest_to_mesh: FAIL

nCloth > Rest Shape > Connect Selected Mesh to Rest Shape (nClothRestToMesh): a second plane, then the cloth.

- unsupported: mel nClothRestToMesh
- query out_rest: Maya ('restMeshShape'), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1', 'restMesh'), ours not reached
- outputCloth1 history: Maya time1, polyPlane1, polyPlane2, ours time1, polyPlane1

### 2409_ncl_local_to_world: FAIL

nCloth > Convert nCloth Output Space > Local Space -> World Space (nClothLocalToWorld).

- unsupported: mel nClothLocalToWorld
- query out_space: Maya False, ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1', 'polySurface1'), ours not reached
- transforms missing in ours: polySurface1
- cloth shape: Maya None, ours 'outputCloth1'
- cloth shape_type: Maya None, ours 'mesh'
- selection: Maya ['polySurface1'], ours ['cloth']

### 2410_ncl_world_to_local: FAIL

nCloth > Convert nCloth Output Space > World Space -> Local Space (nClothWorldToLocal).

- unsupported: mel nClothLocalToWorld
- query out_space: Maya True, ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached

- note: ls -sl: Maya ['outputCloth1'], ours ['cloth']

### 2411_ncn_component: FAIL

nConstraint > Component (nConstraintComponent) on a cloth plane.

- unsupported: mel nConstraintComponent
- query out_cr: Maya (0), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('cloth', 'dynamicConstraint1', 'nCloth1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2412_ncn_transform_constraint: FAIL

nConstraint > Transform Constraint (nConstraintTransform) on a cloth plane.

- unsupported: mel nConstraintTransform
- query out_cr: Maya (0), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('cloth', 'dynamicConstraint1', 'nCloth1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2413_ncn_component_to_component: FAIL

nConstraint > Component to Component (nConstraintComponentToComponent) on a cloth plane.

- unsupported: mel nConstraintComponentToComponent
- query out_cr: Maya (2), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('cloth', 'dynamicConstraint1', 'nCloth1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2414_ncn_force_field: FAIL

nConstraint > Force Field (nConstraintForceField) on a cloth plane.

- unsupported: mel nConstraintForceField
- query out_cr: Maya (0), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('cloth', 'dynamicConstraint1', 'nCloth1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2415_ncn_point_to_surface: FAIL

nConstraint > Point to Surface (nConstraintPointToSurface) on a cloth plane.

- unsupported: mel nConstraintPointToSurface
- query out_cr: Maya (0), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('box', 'cloth', 'dynamicConstraint1', 'nCloth1', 'nRigid1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1, nRigid1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2416_ncn_slide_on_surface: FAIL

nConstraint > Slide on Surface (nConstraintSlideOnSurface) on a cloth plane.

- unsupported: mel nConstraintSlideOnSurface
- query out_cr: Maya (0), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('box', 'cloth', 'dynamicConstraint1', 'nCloth1', 'nRigid1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1, nRigid1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2417_ncn_tearable_surface: FAIL

nConstraint > Tearable Surface (nConstraintTearableSurface) on a cloth plane.

- unsupported: mel nConstraintTearableSurface
- query out_cr: Maya (1), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (0), ours not reached
- query out_t: Maya ('cloth', 'dynamicConstraint1', 'nCloth1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- outputCloth1: same edges, different edge ids (37 of 40 edges)
- outputCloth1 history: Maya polySoftEdge1, polyMergeVert1, time1, polySplitVert1, polyPlane1, ours time1, polyPlane1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2418_ncn_disable_collision: FAIL

nConstraint > Disable Collision (nConstraintDisableCollision) on a cloth plane.

- unsupported: mel nConstraintDisableCollision
- query out_cr: Maya (0), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('cloth', 'dynamicConstraint1', 'nCloth1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2419_ncn_attract_to_matching_mesh: FAIL

nConstraint > Attract to Matching Mesh (nConstraintAttractToMatch) on a cloth plane.

- unsupported: mel nConstraintAttractToMatch
- query out_cr: Maya (0), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('cloth', 'dynamicConstraint1', 'match', 'nCloth1', 'nRigid1', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1, nRigid1
- selection: Maya ['dynamicConstraint1'], ours ['cloth', 'match']

### 2420_ncn_weld_adjacent_borders: FAIL

nConstraint > Weld Adjacent Borders (nConstraintWeldBorders) of two side-by-side cloths.

- unsupported: mel nConstraintWeldBorders
- query out_cr: Maya (1), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (0), ours not reached
- query out_t: Maya ('cloth', 'cloth2', 'dynamicConstraint1', 'nCloth1', 'nCloth2', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth', 'cloth2']

### 2421_ncn_exclude_collide_pairs: FAIL

nConstraint > Exclude Collide Pairs (nConstraintCollisionExclusion) of two cloths.

- unsupported: mel nConstraintCollisionExclusion
- query out_cr: Maya (2), ours not reached
- query out_dc: Maya ('dynamicConstraintShape1'), ours not reached
- query out_m: Maya (1), ours not reached
- query out_t: Maya ('cloth', 'cloth2', 'dynamicConstraint1', 'nCloth1', 'nCloth2', 'nucleus1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth', 'cloth2']

### 2422_ncn_add_members: FAIL

nConstraint > Add Members (nConstraintAddMembers) of two more vertices.

- unsupported: mel nConstraintComponent
- query out_mem: Maya ('cloth.vtx[0]', 'cloth.vtx[1]', 'cloth.vtx[2]', 'cloth.vtx[3]', 'cloth.vtx[4]', 'cloth.vtx[5]', 'cloth.vtx[6]', 'cloth.vtx[7]', 'cloth.vtx[8]', 'cloth.vtx[9]', 'cloth.vtx[10]', 'cloth.vtx[11]'), ours not reached
- transforms missing in ours: dynamicConstraint1

- note: ls -sl: Maya ['cloth.vtx[0:11]'], ours ['cloth.vtx[0:4]']

### 2423_ncn_remove_members: FAIL

nConstraint > Remove Members (nConstraintRemoveMembers) of one vertex.

- unsupported: mel nConstraintComponent
- query out_mem: Maya ('cloth.vtx[1]', 'cloth.vtx[2]', 'cloth.vtx[3]', 'cloth.vtx[4]', 'cloth.vtx[5]', 'cloth.vtx[6]', 'cloth.vtx[7]', 'cloth.vtx[8]', 'cloth.vtx[9]'), ours not reached
- transforms missing in ours: dynamicConstraint1

- note: ls -sl: Maya ['cloth.vtx[1:9]'], ours ['cloth.vtx[0:4]']

### 2424_ncn_select_members: FAIL

nConstraint > Select Members (nConstraintSelectMembers) of the constraint.

- unsupported: mel nConstraintComponent
- query out_sel: Maya ('cloth.vtx[0]', 'cloth.vtx[1]', 'cloth.vtx[2]', 'cloth.vtx[3]', 'cloth.vtx[4]', 'cloth.vtx[5]', 'cloth.vtx[6]', 'cloth.vtx[7]', 'cloth.vtx[8]', 'cloth.vtx[9]'), ours not reached
- transforms missing in ours: dynamicConstraint1

- note: ls -sl: Maya ['cloth.vtx[0:9]'], ours ['cloth.vtx[0:4]']

### 2425_ncn_remove_dynamic_constraint: FAIL

nConstraint > Remove Dynamic Constraint (dynamicConstraintRemove) of the selected constraint.

- unsupported: mel nConstraintComponent
- query out_cr: Maya (), ours not reached
- query out_dc: Maya (), ours not reached
- query out_m: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- selection: Maya [], ours ['cloth']

### 2426_ed_delete_all_dynamic_constraints: FAIL

Edit > Delete All by Type > Dynamic Constraints (DeleteAllDynamicConstraints).

- unsupported: mel nConstraintComponent
- query out_cr: Maya (), ours not reached
- query out_dc: Maya (), ours not reached
- query out_m: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- selection: Maya [], ours ['cloth']

### 2427_se_all_dynamic_constraints: FAIL

Select > All by Type > Dynamic Constraints (SelectAllDynamicConstraints).

- unsupported: mel nConstraintComponent
- query out_sel: Maya ('dynamicConstraint1'), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

### 2428_mo_evaluate_dynamic_constraints: UNVERIFIED

Modify > Evaluate Nodes > Dynamic Constraints off, then on (doEnableNodeItems dynamicConstraint).

- unsupported: mel nConstraintComponent
- query out_off: Maya True, ours not reached
- query out_on: Maya True, ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

- note: unverified: the runtime command acts on UI state (doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)): record in GUI Maya (gui_record.py)

### 2429_mo_evaluate_ncloths: UNVERIFIED

Modify > Evaluate Nodes > nCloths off, then on (doEnableNodeItems false / true nCloth).

- unsupported: mel doEnableNodeItems
- query out_off: Maya True, ours not reached
- query out_on: Maya True, ours not reached

- note: unverified: the runtime command acts on UI state (doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)): record in GUI Maya (gui_record.py)

### 2430_mo_evaluate_nparticles: UNVERIFIED

Modify > Evaluate Nodes > nParticles off, then on (doEnableNodeItems false / true nParticle).

- unsupported: mel doEnableNodeItems
- query out_off: Maya True, ours not reached
- query out_on: Maya True, ours not reached

- note: unverified: the runtime command acts on UI state (doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)): record in GUI Maya (gui_record.py)

### 2431_mo_evaluate_nrigids: UNVERIFIED

Modify > Evaluate Nodes > nRigids off, then on (doEnableNodeItems false / true nRigid).

- unsupported: mel doEnableNodeItems
- query out_off: Maya True, ours not reached
- query out_on: Maya True, ours not reached

- note: unverified: the runtime command acts on UI state (doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)): record in GUI Maya (gui_record.py)

### 2432_dp_hide_ncloths: UNVERIFIED

Display > Hide > nCloths (HideNCloths): the visibility of those objects.

- unsupported: mel HideNCloths
- query out_v: Maya (('cloth', True), ('nCloth1', True), ('nucleus1', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2433_dp_show_ncloths: UNVERIFIED

Display > Show > nCloths (ShowNCloths): the visibility of those objects.

- unsupported: mel HideNCloths
- query out_v: Maya (('cloth', True), ('nCloth1', True), ('nucleus1', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2434_dp_hide_nparticles: UNVERIFIED

Display > Hide > nParticles (HideNParticles): the visibility of those objects.

- unsupported: mel HideNParticles
- query out_v: Maya (('nParticle1', True), ('nucleus1', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2435_dp_show_nparticles: UNVERIFIED

Display > Show > nParticles (ShowNParticles): the visibility of those objects.

- unsupported: mel HideNParticles
- query out_v: Maya (('nParticle1', True), ('nucleus1', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2436_dp_hide_nrigids: UNVERIFIED

Display > Hide > nRigids (HideNRigids): the visibility of those objects.

- unsupported: mel HideNRigids
- query out_v: Maya (('box', True), ('nRigid1', True), ('nucleus1', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2437_dp_show_nrigids: UNVERIFIED

Display > Show > nRigids (ShowNRigids): the visibility of those objects.

- unsupported: mel HideNRigids
- query out_v: Maya (('box', True), ('nRigid1', True), ('nucleus1', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2438_dp_hide_dynamicconstraints: UNVERIFIED

Display > Hide > Dynamic Constraints (HideDynamicConstraints): the visibility of those objects.

- unsupported: mel nConstraintComponent
- query out_v: Maya (('cloth', True), ('dynamicConstraint1', True), ('nCloth1', True), ('nucleus1', True)), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2439_dp_show_dynamicconstraints: UNVERIFIED

Display > Show > Dynamic Constraints (ShowDynamicConstraints): the visibility of those objects.

- unsupported: mel nConstraintComponent
- query out_v: Maya (('cloth', True), ('dynamicConstraint1', True), ('nCloth1', True), ('nucleus1', True)), ours not reached
- transforms missing in ours: dynamicConstraint1
- selection: Maya ['dynamicConstraint1'], ours ['cloth']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2440_nh_create_hair: FAIL

nHair > Create Hair (CreateHair, default options) on a 2x2 plane.

- unsupported: mel CreateHair
- query out_f: Maya 64, ours not reached
- query out_hs: Maya ('hairSystemShape1'), ours not reached
- query out_nu: Maya ('nucleus1'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya ['hairSystem1'], ours ['scalp']

### 2441_nh_unlock_length: PASS

nHair > Modify Curves > Unlock Length (UnlockCurveLength) after Lock Length on a curve.


### 2442_nh_straighten: PASS

nHair > Modify Curves > Straighten (StraightenCurves, default options) of a selected NURBS curve.


- note: mel:StraightenCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Curves > Straighten menu operator (runtime command StraightenCurves)

### 2443_nh_smooth: FAIL

nHair > Modify Curves > Smooth (SmoothHairCurves, default options) of a selected NURBS curve.

- unsupported: mel SmoothHairCurves
- query out_cv: Maya ((0, 0, 0), (0.0189, 1, 0.0224), (0.0259, 2, 0.0302), (0.0178, 3, 0.0203), (0, 4, 0)), ours not reached
- query out_t: Maya ('strand'), ours not reached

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


### 2449_fl_emitter: FAIL

Fluids > Add/Edit Contents > Emitter (FluidEmitter) in a selected 3D container.

- unsupported: mel FluidEmitter
- query out_em: Maya ('fluidEmitter1'), ours not reached
- query out_fl: Maya ('fluidShape1'), ours not reached
- query out_res: Maya ((10, 10, 10)), ours not reached
- query out_size: Maya ((10, 10, 10)), ours not reached
- query out_t: Maya ('fluid1', 'fluidEmitter1'), ours not reached
- transforms missing in ours: fluidEmitter1
- selection: Maya ['fluidEmitter1'], ours ['fluid1']

### 2450_fl_emit_from_object: FAIL

Fluids > Add/Edit Contents > Emit from Object (EmitFluidFromObject): a sphere, then the container.

- unsupported: mel EmitFluidFromObject
- query out_em: Maya ('fluidEmitter1'), ours not reached
- query out_fl: Maya ('fluidShape1'), ours not reached
- query out_res: Maya ((10, 10, 10)), ours not reached
- query out_size: Maya ((10, 10, 10)), ours not reached
- query out_t: Maya ('ball', 'fluid1', 'fluidEmitter1'), ours not reached
- transforms missing in ours: fluidEmitter1
- selection: Maya ['fluid1', 'fluidEmitter1'], ours ['ball', 'fluid1']

### 2451_fl_ocean: FAIL

Fluids > Ocean (CreateOcean, default options).

- unsupported: mel CreateOcean
- query out_os: Maya ('oceanShader1'), ours not reached
- query out_t: Maya ('oceanPlane1', 'transform1'), ours not reached
- transforms missing in ours: oceanPlane1, transform1
- selection: Maya ['transform1'], ours []

### 2452_fl_pond: FAIL

Fluids > Pond (CreatePond, default options).

- unsupported: mel CreatePond
- query out_em: Maya (), ours not reached
- query out_fl: Maya ('PondShape1'), ours not reached
- query out_res: Maya ((100, 100, 1)), ours not reached
- query out_size: Maya ((20, 20, 3)), ours not reached
- query out_t: Maya ('Pond1'), ours not reached
- transforms missing in ours: Pond1
- selection: Maya ['Pond1'], ours []

### 2455_fl_make_collide: FAIL

Fluids > Make Collide (MakeFluidCollide): a container, then a cube.

- unsupported: mel MakeFluidCollide
- query out_em: Maya (), ours not reached
- query out_fl: Maya ('fluidShape1'), ours not reached
- query out_g: Maya ('geoConnector1'), ours not reached
- query out_res: Maya ((10, 10, 10)), ours not reached
- query out_size: Maya ((10, 10, 10)), ours not reached
- query out_t: Maya ('box', 'fluid1'), ours not reached
- selection: Maya ['geoConnector1'], ours ['fluid1', 'box']

### 2456_tn_fill_solid: PASS

Toon > Assign Fill Shader > Solid Color (AssignToonShaderSolid) on a selected sphere.


### 2457_tn_fill_lightangle: PASS

Toon > Assign Fill Shader > Light Angle Two Tone (AssignToonShaderLightAngle) on a selected sphere.


### 2458_tn_fill_shadedbrightness: FAIL

Toon > Assign Fill Shader > Shaded Brightness Two Tone (AssignToonShaderShadedBrightness) on a selected sphere.

- material shadedBrightnessShader colour: Maya (0.5, 0.5, 0.5), ours (0, 0, 0)

### 2459_tn_fill_threetonebrightness: FAIL

Toon > Assign Fill Shader > Shaded Brightness Three Tone (AssignToonShaderThreeToneBrightness) on a selected sphere.

- material threeToneBrightnessShader colour: Maya (0.63, 0.0737, 0.0233), ours (0, 0, 0)

### 2460_tn_fill_darkprofile: FAIL

Toon > Assign Fill Shader > Dark Profile (AssignToonShaderDarkProfile) on a selected sphere.

- material darkProfileShader colour: Maya (0.2, 0.2, 0.2), ours (0, 0, 0)

### 2461_tn_fill_rimlight: FAIL

Toon > Assign Fill Shader > Rim Light (AssignToonShaderRimLight) on a selected sphere.

- material rimLightShader colour: Maya (1.2, 1.2, 1.2), ours (0, 0, 0)

### 2462_tn_fill_circlehighlight: FAIL

Toon > Assign Fill Shader > Circle Highlight (AssignToonShaderCircleHighlight) on a selected sphere.

- material circleHighlightShader colour: Maya (0.6, 0.3, 0.3), ours (0, 0, 0)

### 2463_tn_reverse_surfaces: FAIL

Toon > Reverse Surfaces (ReverseToonObjects) of a selected sphere: the normals reversed.

- ballShape: vertex normals differ on 24 of 24 faces
-   face 0 normals: Maya ((-1.859e-07, 0.3377, 0.9413), (-1.859e-07, 0.3377, 0.9413), (-1.859e-07, 0.3377, 0.9413), (-1.859e-07, 0.3377, 0.9413)), ours ((-0.3798, 0.6503, 0.6579), (0, -7.55e-08, 1), (0, -7.55e-08, 1), (0.3798, 0.6503, 0.6579))
-   face 1 normals: Maya ((0.8152, 0.3377, 0.4706), (0.8152, 0.3377, 0.4706), (0.8152, 0.3377, 0.4706), (0.8152, 0.3377, 0.4706)), ours ((0.3798, 0.6503, 0.6579), (0.866, -3.775e-08, 0.5), (0.866, -3.775e-08, 0.5), (0.7597, 0.6503, 4.91e-08))
-   face 2 normals: Maya ((0.8152, 0.3377, -0.4706), (0.8152, 0.3377, -0.4706), (0.8152, 0.3377, -0.4706), (0.8152, 0.3377, -0.4706)), ours ((0.7597, 0.6503, 4.91e-08), (0.866, 3.775e-08, -0.5), (0.866, 3.775e-08, -0.5), (0.3798, 0.6503, -0.6579))
-   face 3 normals: Maya ((0, 0.3377, -0.9413), (0, 0.3377, -0.9413), (0, 0.3377, -0.9413), (0, 0.3377, -0.9413)), ours ((0.3798, 0.6503, -0.6579), (0, 7.55e-08, -1), (0, 7.55e-08, -1), (-0.3798, 0.6503, -0.6579))
-   face 4 normals: Maya ((-0.8152, 0.3377, -0.4706), (-0.8152, 0.3377, -0.4706), (-0.8152, 0.3377, -0.4706), (-0.8152, 0.3377, -0.4706)), ours ((-0.3798, 0.6503, -0.6579), (-0.866, 3.775e-08, -0.5), (-0.866, 3.775e-08, -0.5), (-0.7597, 0.6503, 4.91e-08))
-   face 5 normals: Maya ((-0.8152, 0.3377, 0.4706), (-0.8152, 0.3377, 0.4706), (-0.8152, 0.3377, 0.4706), (-0.8152, 0.3377, 0.4706)), ours ((-0.7597, 0.6503, 4.91e-08), (-0.866, -3.775e-08, 0.5), (-0.866, -3.775e-08, 0.5), (-0.3798, 0.6503, 0.6579))
-   face 6 normals: Maya ((-1.859e-07, -0.3377, 0.9413), (-1.859e-07, -0.3377, 0.9413), (-1.859e-07, -0.3377, 0.9413), (-1.859e-07, -0.3377, 0.9413)), ours ((0, -7.55e-08, 1), (-0.3798, -0.6503, 0.6579), (0.3798, -0.6503, 0.6579), (0, -7.55e-08, 1))
-   face 7 normals: Maya ((0.8152, -0.3377, 0.4706), (0.8152, -0.3377, 0.4706), (0.8152, -0.3377, 0.4706), (0.8152, -0.3377, 0.4706)), ours ((0.866, -3.775e-08, 0.5), (0.3798, -0.6503, 0.6579), (0.7597, -0.6503, -4.91e-08), (0.866, -3.775e-08, 0.5))
-   ... 16 more

- note: ls -sl: Maya ['ball', 'ball.f[*]'], ours ['ball.f[0:23]']

### 2464_tn_bg_color_persp: PASS

Toon > Set Camera Background Color > persp (the camera's backgroundColor).


### 2465_tn_bg_color_front: PASS

Toon > Set Camera Background Color > front (the camera's backgroundColor).


### 2466_tn_bg_color_side: PASS

Toon > Set Camera Background Color > side (the camera's backgroundColor).


### 2467_tn_bg_color_top: PASS

Toon > Set Camera Background Color > top (the camera's backgroundColor).


### 2468_df_shrinkwrap_set_target: FAIL

Deform > ShrinkWrap > Set Target (SetShrinkWrapTarget): the wrapped plane, then a cube.

- unsupported: mel SetShrinkWrapTarget
- query out_in: Maya None, ours not reached
- query out_tg: Maya ('box'), ours not reached
- query out_ts: Maya None, ours not reached
- wrappedShape: 25 of 25 vertices differ (max 0.75 cm)
-   vertex 12: Maya (0, 0.25, 0), ours (0, 1, 7.55e-08)
-   vertex 17: Maya (0, 0.25, -0.125), ours (0, 0.8842, -0.4421)
-   vertex 11: Maya (-0.125, 0.25, 0), ours (-0.4421, 0.8842, 6.675e-08)
-   vertex 13: Maya (0.125, 0.25, 1.11e-16), ours (0.4421, 0.8842, 6.675e-08)
-   vertex 7: Maya (0, 0.25, 0.125), ours (0, 0.8842, 0.4421)
-   vertex 16: Maya (-0.125, 0.25, -0.125), ours (-0.3961, 0.7921, -0.3961)
-   vertex 18: Maya (0.125, 0.25, -0.125), ours (0.3961, 0.7921, -0.3961)
-   vertex 6: Maya (-0.125, 0.25, 0.125), ours (-0.3961, 0.7921, 0.3961)
-   ... 17 more
- wrappedShape history: Maya shrinkWrap1, polyPlane1, polyCube1, ours shrinkWrap1, polyPlane1, polySphere1

- note: mel:CreateShrinkWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)

### 2469_df_shrinkwrap_remove_target: UNVERIFIED

Deform > ShrinkWrap > Remove Target (RemoveShrinkWrapTarget): the wrapped plane, then its target.

- unsupported: mel RemoveShrinkWrapTarget
- query out_in: Maya None, ours not reached
- query out_tg: Maya ('target'), ours not reached
- query out_ts: Maya None, ours not reached

- note: mel:CreateShrinkWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)
- note: unverified: the runtime command acts on UI state (doShrinkWrapArgList finds no shrinkwrap for any selection order in headless mayapy): record in GUI Maya (gui_record.py)

### 2470_df_shrinkwrap_set_inner: FAIL

Deform > ShrinkWrap > Set Inner Object (SetShrinkWrapInnerObject): the wrapped plane, then a cube.

- unsupported: mel SetShrinkWrapInnerObject
- query out_in: Maya ('box'), ours not reached
- query out_tg: Maya ('target'), ours not reached
- query out_ts: Maya None, ours not reached
- wrappedShape: 25 of 25 vertices differ (max 1.64 cm)
-   vertex 20: Maya (-1.5, 1.5, -1.5), ours (-0.5532, 0.5532, -0.5532)
-   vertex 24: Maya (1.5, 1.5, -1.5), ours (0.5532, 0.5532, -0.5532)
-   vertex 0: Maya (-1.5, 1.5, 1.5), ours (-0.5532, 0.5532, 0.5532)
-   vertex 15: Maya (-1.5, 1.5, -0.75), ours (-0.6545, 0.6545, -0.3273)
-   vertex 19: Maya (1.5, 1.5, -0.75), ours (0.6545, 0.6545, -0.3273)
-   vertex 21: Maya (-0.75, 1.5, -1.5), ours (-0.3273, 0.6545, -0.6545)
-   vertex 23: Maya (0.75, 1.5, -1.5), ours (0.3273, 0.6545, -0.6545)
-   vertex 1: Maya (-0.75, 1.5, 1.5), ours (-0.3273, 0.6545, 0.6545)
-   ... 17 more
- wrappedShape history: Maya shrinkWrap1, polyPlane1, polySphere1, polyCube1, ours shrinkWrap1, polyPlane1, polySphere1

- note: mel:CreateShrinkWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)

### 2471_df_shrinkwrap_remove_inner: UNVERIFIED

Deform > ShrinkWrap > Remove Inner Object (RemoveShrinkWrapInnerObject) after Set Inner Object.

- unsupported: mel SetShrinkWrapInnerObject
- query out_in: Maya ('box'), ours not reached
- query out_tg: Maya ('target'), ours not reached
- query out_ts: Maya None, ours not reached
- wrappedShape: 25 of 25 vertices differ (max 1.64 cm)
-   vertex 20: Maya (-1.5, 1.5, -1.5), ours (-0.5532, 0.5532, -0.5532)
-   vertex 24: Maya (1.5, 1.5, -1.5), ours (0.5532, 0.5532, -0.5532)
-   vertex 0: Maya (-1.5, 1.5, 1.5), ours (-0.5532, 0.5532, 0.5532)
-   vertex 15: Maya (-1.5, 1.5, -0.75), ours (-0.6545, 0.6545, -0.3273)
-   vertex 19: Maya (1.5, 1.5, -0.75), ours (0.6545, 0.6545, -0.3273)
-   vertex 21: Maya (-0.75, 1.5, -1.5), ours (-0.3273, 0.6545, -0.6545)
-   vertex 23: Maya (0.75, 1.5, -1.5), ours (0.3273, 0.6545, -0.6545)
-   vertex 1: Maya (-0.75, 1.5, 1.5), ours (-0.3273, 0.6545, 0.6545)
-   ... 17 more
- wrappedShape history: Maya shrinkWrap1, polyPlane1, polySphere1, polyCube1, ours shrinkWrap1, polyPlane1, polySphere1

- note: mel:CreateShrinkWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)
- note: unverified: the runtime command acts on UI state (doShrinkWrapArgList finds no shrinkwrap for any selection order in headless mayapy): record in GUI Maya (gui_record.py)

### 2472_df_shrinkwrap_add_surfaces: FAIL

Deform > ShrinkWrap > Add surfaces (AddShrinkWrapSurfaces): the wrapped plane, then a cube.

- unsupported: mel AddShrinkWrapSurfaces
- query out_in: Maya None, ours not reached
- query out_src: Maya ('box', 'target', 'wrapped'), ours not reached
- query out_tg: Maya ('target'), ours not reached
- query out_ts: Maya None, ours not reached
- boxShape: 8 of 8 vertices differ (max 1.185 cm)
-   vertex 0: Maya (-0.6679, -0.1113, 0.6679), ours (-1.5, -0.25, 1.5)
-   vertex 1: Maya (0.6679, -0.1113, 0.6679), ours (1.5, -0.25, 1.5)
-   vertex 4: Maya (-0.6679, 0.1113, -0.6679), ours (-1.5, 0.25, -1.5)
-   vertex 5: Maya (0.6679, 0.1113, -0.6679), ours (1.5, 0.25, -1.5)
-   vertex 2: Maya (-0.6679, 0.1113, 0.6679), ours (-1.5, 0.25, 1.5)
-   vertex 3: Maya (0.6679, 0.1113, 0.6679), ours (1.5, 0.25, 1.5)
-   vertex 6: Maya (-0.6679, -0.1113, -0.6679), ours (-1.5, -0.25, -1.5)
-   vertex 7: Maya (0.6679, -0.1113, -0.6679), ours (1.5, -0.25, -1.5)
- boxShape history: Maya shrinkWrap1, polyCube1, polyPlane1, polySphere1, ours polyCube1
- wrappedShape history: Maya shrinkWrap1, polyPlane1, polyCube1, polySphere1, ours shrinkWrap1, polyPlane1, polySphere1

- note: mel:CreateShrinkWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)

### 2473_df_shrinkwrap_remove_surfaces: FAIL

Deform > ShrinkWrap > Remove surfaces (RemoveShrinkWrapSurfaces) after Add surfaces.

- unsupported: mel AddShrinkWrapSurfaces
- query out_in: Maya None, ours not reached
- query out_src: Maya ('target', 'wrapped'), ours not reached
- query out_tg: Maya ('target'), ours not reached
- query out_ts: Maya None, ours not reached

- note: mel:CreateShrinkWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)

### 2475_df_blend_shape_swap: LIMIT

Deform > Blend Shape > Swap (SwapBlendShape) of two blend shape deformers on one mesh.

- error in ours: ValueError: No object matches name: bsA
- query out_h: Maya ('bsB', 'bsA'), ours not reached
- baseShape history: Maya bsB, bsA, polyCube1, polyCube2, polyCube3, ours bsB, polyCube1, polyCube2, polyCube3
- selection: Maya ['bsA', 'bsB'], ours ['t2']

- note: known limit: a Blender mesh has one shape-key stack: the kit can't hold two blendShape deformers on one mesh (bsA, bsB)

### 2476_hs_delete: FAIL

Hypershade > Edit > Delete (delete the selected material).

- error in ours: RuntimeError: Nothing selected
- query out_mat: Maya ('lambert1', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached
- query out_tex: Maya ('chk'), ours not reached
- query out_util: Maya ('md', 'rev'), ours not reached
- selection: Maya [], ours ['matA']

### 2477_hs_delete_all_utilities: UNVERIFIED

Hypershade > Edit > Delete All by Type > Utilities (HypershadeDeleteAllUtilities).

- unsupported: mel HypershadeDeleteAllUtilities
- query out_mat: Maya ('lambert1', 'matA', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached
- query out_tex: Maya ('chk'), ours not reached
- query out_util: Maya ('md', 'rev'), ours not reached

- note: unverified: the runtime command acts on UI state (hyperShadePanelMenuCommand isn't in headless mayapy): record in GUI Maya (gui_record.py)

### 2478_hs_select_utilities: UNVERIFIED

Hypershade > Edit > Select All by Type > Utilities (HypershadeSelectUtilities).

- unsupported: mel HypershadeSelectUtilities
- query out_sel: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (hyperShadePanelMenuCommand isn't in headless mayapy): record in GUI Maya (gui_record.py)

### 2479_hs_delete_all_bake_sets: UNVERIFIED

Hypershade > Edit > Delete All by Type > Bake Sets (HypershadeDeleteAllBakeSets).

- unsupported: mel AssignNewSet
- query out_bs: Maya ('vertexBakeSet1'), ours not reached

- note: unverified: the runtime command acts on UI state (hyperShadePanelMenuCommand isn't in headless mayapy): record in GUI Maya (gui_record.py)

### 2480_hs_select_bake_sets: UNVERIFIED

Hypershade > Edit > Select All by Type > Bake Sets (HypershadeSelectBakeSets).

- unsupported: mel AssignNewSet
- query out_sel: Maya (), ours not reached
- selection: Maya [], ours ['ball']

- note: unverified: the runtime command acts on UI state (hyperShadePanelMenuCommand isn't in headless mayapy): record in GUI Maya (gui_record.py)

### 2481_hs_delete_duplicate_networks: FAIL

Hypershade > Edit > Delete Duplicate Shading Networks (HypershadeDeleteDuplicateShadingNetworks) of two identical lamberts.

- unsupported: mel HypershadeDeleteDuplicateShadingNetworks
- query out_mat: Maya ('lambert1', 'mat0', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached
- query out_sg: Maya ('mat0SG', 'mat0SG'), ours not reached
- selection: Maya [], ours ['mat1']
- boxBShape material differs on 6 of 6 faces (face 0: Maya mat0, ours mat1)

### 2482_hs_duplicate_with_connections: PASS

Hypershade > Edit > Duplicate > With Connections to Network (duplicate -inputConnections) of a textured lambert.


### 2483_hs_hairphysicalshader: PASS

Hypershade > Create > Materials/Hair Physical Shader (shadingNode hairPhysicalShader -asShader).


### 2484_hs_fluidtexture2d: FAIL

Hypershade > Create > 2D Textures/Fluid Texture 2D (shadingNode fluidTexture2D -asTexture).

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'fluidTexture2D' node (texture nodes: file)
- query out_n: Maya 'fluidTexture2DShape1', ours not reached
- query out_p: Maya ('fluidTexture2D1'), ours not reached
- query out_t: Maya ('fluidTexture2D1'), ours not reached
- query out_type: Maya 'fluidTexture2D', ours not reached
- transforms missing in ours: fluidTexture2D1
- selection: Maya ['fluidTexture2D1'], ours []

### 2485_hs_fluidtexture3d: FAIL

Hypershade > Create > 3D Textures/Fluid Texture 3D (shadingNode fluidTexture3D -asTexture).

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'fluidTexture3D' node (texture nodes: file)
- query out_n: Maya 'fluidTexture3DShape1', ours not reached
- query out_p: Maya ('fluidTexture3D1'), ours not reached
- query out_t: Maya ('fluidTexture3D1'), ours not reached
- query out_type: Maya 'fluidTexture3D', ours not reached
- transforms missing in ours: fluidTexture3D1
- selection: Maya ['fluidTexture3D1'], ours []

### 2486_hs_heightfield: FAIL

Hypershade > Create > General Utilities/Height Field (shadingNode heightField -asUtility).

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'heightField' node
- query out_n: Maya 'heightField1', ours not reached
- query out_p: Maya ('transform1'), ours not reached
- query out_t: Maya ('transform1'), ours not reached
- query out_type: Maya 'heightField', ours not reached
- transforms missing in ours: transform1
- selection: Maya ['transform1'], ours []

### 2487_hs_fluidshape: FAIL

Hypershade > Create > Volumetric Materials/Fluid Shape (shadingNode fluidShape -asShader).

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'fluidShape' node
- query out_n: Maya 'fluidShape1', ours not reached
- query out_p: Maya ('fluid1'), ours not reached
- query out_t: Maya ('fluid1'), ours not reached
- query out_type: Maya 'fluidShape', ours not reached
- transforms missing in ours: fluid1
- selection: Maya ['fluid1'], ours []

### 2488_hs_imageplane: FAIL

Hypershade > Create > Image Plane (shadingNode imagePlane -asUtility).

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'imagePlane' node
- query out_n: Maya 'imagePlaneShape1', ours not reached
- query out_p: Maya ('imagePlane1'), ours not reached
- query out_t: Maya ('imagePlane1'), ours not reached
- query out_type: Maya 'imagePlane', ours not reached
- transforms missing in ours: imagePlane1
- selection: Maya ['imagePlane1'], ours []

### 2489_uv_camera_based: FAIL

UV Editor > Create > Camera-based (UVCameraBasedProjection) of a selected cube from the persp camera.

- error in ours: ValueError: No object matches name: persp
- query out_h: Maya ('mesh', 'polyPlanarProj', 'polyCube'), ours not reached
- boxShape UV count: Maya 8, ours 14
- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((1, 5.96e-08), (1, 1), (1, 1), (1, 0)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((1, 0), (1, 1), (-5.96e-08, 1), (-2.98e-08, 0)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((-2.98e-08, 0), (-5.96e-08, 1), (-5.96e-08, 1), (-2.98e-08, 0)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 3 UVs: Maya ((-2.98e-08, 0), (-5.96e-08, 1), (1, 1), (1, 5.96e-08)), ours ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1))
-   face 4 UVs: Maya ((1, 1), (-5.96e-08, 1), (-5.96e-08, 1), (1, 1)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((-2.98e-08, 0), (1, 5.96e-08), (1, 0), (-2.98e-08, 0)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- boxShape history: Maya polyPlanarProj1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box.f[0:5]'], ours ['box']

### 2490_se_to_face_path: PASS

Select > Convert Selection > To Face Path (SelectFacePath) of one edge of a 4x4 grid.


### 2491_uv_to_face_path: PASS

UV Editor > Select > Convert Selection > To Face Path (SelectFacePath) of one edge of a 4x4 grid.


### 2492_se_cluster_curve: FAIL

Select > Cluster Curve (ClusterCurve) of a selected 4-CV curve: one cluster per CV.

- error in ours: AttributeError: 'Curve' object has no attribute 'vertices'
- query out_cl: Maya ('cluster1', 'cluster2', 'cluster3', 'cluster4'), ours not reached
- query out_t: Maya ('cluster1Handle', 'cluster2Handle', 'cluster3Handle', 'cluster4Handle', 'crv'), ours not reached
- transforms missing in ours: cluster1Handle, cluster2Handle, cluster3Handle, cluster4Handle
- selection: Maya ['cluster4Handle'], ours ['crv']

### 2493_se_all_strokes: PASS

Select > All by Type > Strokes (SelectAllStrokes) in a scene without strokes: nothing selected.


### 2494_ed_delete_all_strokes: PASS

Edit > Delete All by Type > Strokes (DeleteAllStrokes) in a scene without strokes: nothing goes.


### 2495_se_mask_vertex_face: UNVERIFIED

Select > Components > Vertex Face (SelectVertexFaceMask): the component selection mask.

- unsupported: mel SelectVertexFaceMask
- query out_m: Maya (None, None), ours not reached
- query out_mode: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (setSelectMode / selectType): record in GUI Maya (gui_record.py)

### 2496_se_mask_control_vertex: UNVERIFIED

Select > Components > Control Vertex (SelectCVsMask): the component selection mask.

- unsupported: mel SelectCVsMask
- query out_m: Maya (None, None), ours not reached
- query out_mode: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (setSelectMode / selectType): record in GUI Maya (gui_record.py)

### 2497_se_mask_curve_point: UNVERIFIED

Select > Components > Curve Point (SelectCurvePointsMask): the component selection mask.

- unsupported: mel SelectCurvePointsMask
- query out_m: Maya (None, None), ours not reached
- query out_mode: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (setSelectMode / selectType): record in GUI Maya (gui_record.py)

### 2499_se_mask_hull: UNVERIFIED

Select > Components > Hull (SelectHullsMask): the component selection mask.

- unsupported: mel SelectHullsMask
- query out_m: Maya (None, None), ours not reached
- query out_mode: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (setSelectMode / selectType): record in GUI Maya (gui_record.py)

### 2501_se_mask_surface_point: UNVERIFIED

Select > Components > Surface Point (SelectSurfacePointsMask): the component selection mask.

- unsupported: mel SelectSurfacePointsMask
- query out_m: Maya (None, None), ours not reached
- query out_mode: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (setSelectMode / selectType): record in GUI Maya (gui_record.py)

### 2502_fs_volume_curve: FAIL

Fields/Solvers > Volume Curve (CreateCurveField) along a selected curve.

- unsupported: mel CreateCurveField
- query out_f: Maya ('volumeAxisField1'), ours not reached
- query out_t: Maya ('path', 'volumeAxisField1'), ours not reached
- transforms missing in ours: volumeAxisField1
- selection: Maya ['volumeAxisField1'], ours ['path']

### 2504_fs_connect_to_time: FAIL

Fields/Solvers > Connect to Time (ConnectToTime) of a selected particle object.

- error in ours: ValueError: No object matches name: time1
- query out_c: Maya ('time1'), ours not reached

### 2505_fs_initial_state_all: FAIL

Fields/Solvers > Initial State > Set for All Dynamic (SaveInitialStateAll) after moving a particle at frame 5.

- unsupported: particle: Invalid flag 'e'
- query out_n: Maya 3, ours not reached
- query out_p1: Maya (2, 3, 4), ours not reached
- current time: Maya 1.0, ours 5.0

### 2506_fs_barrier_constraint: FAIL

Fields/Solvers > Create Barrier Constraint (CreateBarrierConstraint) of a rigid cube.

- unsupported: mel CreateBarrierConstraint
- query out_ct: Maya (5), ours not reached
- query out_rc: Maya ('rigidBarrierConstraint1'), ours not reached
- query out_t: Maya ('box', 'rigidBarrierConstraint1'), ours not reached
- transforms missing in ours: rigidBarrierConstraint1
- selection: Maya ['rigidBarrierConstraint1'], ours ['box']

### 2507_fs_nail_constraint: FAIL

Fields/Solvers > Create Nail Constraint (CreateNailConstraint) of a rigid cube.

- query out_ct: Maya (2), ours (0)

### 2508_fs_rigid_body_collision: PASS

Fields/Solvers > Set Rigid Body Collision (SetRigidBodyCollision) of two rigid cubes after Interpenetration.


### 2509_np_goal: FAIL

nParticles > Goal (Goal, default weight 0.5): a particle object, then a sphere.

- unsupported: mel Goal
- query out_g: Maya ('ballShape'), ours not reached
- query out_w: Maya 0.5, ours not reached

### 2510_np_create_springs: FAIL

nParticles > Create Springs (CreateSpring, default options) of a selected particle object.

- unsupported: mel CreateSpring
- query out_s: Maya ('springShape1'), ours not reached
- query out_t: Maya ('pts', 'spring1'), ours not reached
- transforms missing in ours: spring1
- selection: Maya ['spring1'], ours ['pts']

### 2511_np_create_emitter: FAIL

nParticles > Create Emitter (NCreateEmitter, default options): an omni emitter, nParticle and nucleus.

- unsupported: mel NCreateEmitter
- query out_e: Maya ('emitter1'), ours not reached
- query out_np: Maya ('nParticleShape1'), ours not reached
- query out_nu: Maya ('nucleus1'), ours not reached
- query out_rate: Maya (100), ours not reached
- query out_t: Maya ('emitter1', 'nParticle1', 'nucleus1'), ours not reached
- transforms missing in ours: emitter1, nParticle1, nucleus1
- selection: Maya ['emitter1'], ours []

### 2513_np_use_selected_emitter: FAIL

nParticles > Use Selected Emitter (UseSelectedEmitter): a particle object, then an emitter.

- unsupported: emitter
- query out_c: Maya ('em', 'em', 'em', 'em', 'em', 'em'), ours not reached
- transforms missing in ours: em
- selection: Maya ['pts', 'em'], ours ['pts']

### 2515_ef_lightning: FAIL

Effects > Lightning (Lightning, default options).

- unsupported: mel Lightning
- query out_t: Maya ('Lightning1', 'LightningSurface1', 'ballA', 'ballB', 'controlGeometries1', 'fromControl1', 'fromDir1', 'fromDir1_pointConstraint1', 'fromDirHandle1', 'fromPoint1', 'fromPoint1_orientConstraint1', 'fromPoint1_pointConstraint1', 'joint1', 'joint1_pointConstraint1', 'joint2', 'joint2_pointConstraint1', 'joint3', 'joint3_pointConstraint1', 'joint4', 'joint4_pointConstraint1', 'lightningCurve1', 'lightningCurve1Particle', 'nurbsCircle1', 'pointLight1', 'toControl1', 'toDir1', 'toDir1_pointConstraint1', 'toDirHandle1', 'toPoint1', 'toPoint1_orientConstraint1', 'toPoint1_pointConstraint1'), ours not reached
- query out_types: Maya (), ours not reached
- transforms missing in ours: Lightning1, LightningSurface1, controlGeometries1, fromControl1, fromDir1, fromDirHandle1, fromPoint1, joint1, joint2, joint3, joint4, lightningCurve1, lightningCurve1Particle, nurbsCircle1, pointLight1, toControl1, toDir1, toDirHandle1, toPoint1
- constraints (owner, type): Maya [('fromDir1', 'pointConstraint'), ('fromPoint1', 'orientConstraint'), ('fromPoint1', 'pointConstraint'), ('joint1', 'pointConstraint'), ('joint2', 'pointConstraint'), ('joint3', 'pointConstraint'), ('joint4', 'pointConstraint'), ('toDir1', 'pointConstraint'), ('toPoint1', 'orientConstraint'), ('toPoint1', 'pointConstraint')], ours []
- selection: Maya ['Lightning1'], ours ['ballA', 'ballB']

- note: constraint names: Maya ['fromDir1_pointConstraint1', 'fromPoint1_orientConstraint1', 'fromPoint1_pointConstraint1', 'joint1_pointConstraint1', 'joint2_pointConstraint1', 'joint3_pointConstraint1', 'joint4_pointConstraint1', 'toDir1_pointConstraint1', 'toPoint1_orientConstraint1', 'toPoint1_pointConstraint1'], ours []

### 2517_ef_surfaceflow: FAIL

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

### 2518_md_assign_new_set: FAIL

Mesh Display > Assign New Set (AssignNewSet: a vertex bake set) to a selected sphere.

- unsupported: mel AssignNewSet
- query out_bs: Maya ('vertexBakeSet1'), ours not reached
- query out_mem: Maya ('ballShape'), ours not reached
- query out_type: Maya ('vertexBakeSet'), ours not reached

### 2521_sh_add_selection_combination: PASS

Shape Editor > Create > Add Selection as Combination Target (a third target driven by targets 0 and 1).


### 2525_vi_update_snapshot: FAIL

Visualize > Update Snapshot (UpdateSnapshot) of an animation snapshot after a key changes.

- unsupported: mel UpdateSnapshot
- query out_t: Maya ('box', 'snapshot1Group', 'transform1_1', 'transform1_2', 'transform1_3', 'transform1_4'), ours not reached
- transform1_Shape2: 8 of 8 vertices differ (max 1.296 cm)
-   vertex 0: Maya (0.537, -0.5, 0.5), ours (1.8333, -0.5, 0.5)
-   vertex 2: Maya (0.537, 0.5, 0.5), ours (1.8333, 0.5, 0.5)
-   vertex 4: Maya (0.537, 0.5, -0.5), ours (1.8333, 0.5, -0.5)
-   vertex 6: Maya (0.537, -0.5, -0.5), ours (1.8333, -0.5, -0.5)
-   vertex 1: Maya (1.537, -0.5, 0.5), ours (2.8333, -0.5, 0.5)
-   vertex 3: Maya (1.537, 0.5, 0.5), ours (2.8333, 0.5, 0.5)
-   vertex 5: Maya (1.537, 0.5, -0.5), ours (2.8333, 0.5, -0.5)
-   vertex 7: Maya (1.537, -0.5, -0.5), ours (2.8333, -0.5, -0.5)
- transform1_Shape3: 8 of 8 vertices differ (max 3.704 cm)
-   vertex 0: Maya (2.463, -0.5, 0.5), ours (6.1667, -0.5, 0.5)
-   vertex 2: Maya (2.463, 0.5, 0.5), ours (6.1667, 0.5, 0.5)
-   vertex 4: Maya (2.463, 0.5, -0.5), ours (6.1667, 0.5, -0.5)
-   vertex 6: Maya (2.463, -0.5, -0.5), ours (6.1667, -0.5, -0.5)
-   vertex 1: Maya (3.463, -0.5, 0.5), ours (7.1667, -0.5, 0.5)
-   vertex 3: Maya (3.463, 0.5, 0.5), ours (7.1667, 0.5, 0.5)
-   vertex 5: Maya (3.463, 0.5, -0.5), ours (7.1667, 0.5, -0.5)
-   vertex 7: Maya (3.463, -0.5, -0.5), ours (7.1667, -0.5, -0.5)
- transform1_Shape4: 8 of 8 vertices differ (max 5 cm)
-   vertex 0: Maya (3.5, -0.5, 0.5), ours (8.5, -0.5, 0.5)
-   vertex 2: Maya (3.5, 0.5, 0.5), ours (8.5, 0.5, 0.5)
-   vertex 4: Maya (3.5, 0.5, -0.5), ours (8.5, 0.5, -0.5)
-   vertex 6: Maya (3.5, -0.5, -0.5), ours (8.5, -0.5, -0.5)
-   vertex 1: Maya (4.5, -0.5, 0.5), ours (9.5, -0.5, 0.5)
-   vertex 3: Maya (4.5, 0.5, 0.5), ours (9.5, 0.5, 0.5)
-   vertex 5: Maya (4.5, 0.5, -0.5), ours (9.5, 0.5, -0.5)
-   vertex 7: Maya (4.5, -0.5, -0.5), ours (9.5, -0.5, -0.5)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2526_vi_bm_delete: UNVERIFIED

Visualize > Time Slider Bookmarks > Delete (DeleteCurrentBookmark) at frame 15.

- unsupported: mel DeleteCurrentBookmark
- query out_bm: Maya ('bmA', 'bmB'), ours not reached

- note: unverified: the runtime command acts on UI state (deleteBookmarkAtCurrentTime reads the time slider, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2527_vi_bm_delete_all: PASS

Visualize > Time Slider Bookmarks > Delete All Bookmarks (DeleteAllBookmarks).


### 2528_ge_set_curve_colors: PASS

Graph Editor > Edit > Set Curve Colors (the curve's useCurveColor on, curveColor).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2529_pb_play: UNVERIFIED

Playback > Play (PlaybackForward), then the play state.

- unsupported: mel PlaybackForward
- query out_fwd: Maya None, ours not reached
- query out_state: Maya None, ours not reached

- note: unverified: the runtime command acts on UI state (play: headless mayapy doesn't play): record in GUI Maya (gui_record.py)

### 2530_pb_backward: UNVERIFIED

Playback > Backward (PlaybackBackward), then the play state.

- unsupported: mel PlaybackBackward
- query out_fwd: Maya None, ours not reached
- query out_state: Maya None, ours not reached

- note: unverified: the runtime command acts on UI state (play: headless mayapy doesn't play): record in GUI Maya (gui_record.py)

### 2531_pb_stop: UNVERIFIED

Playback > Stop (PlaybackStop), then the play state.

- unsupported: mel PlaybackStop
- query out_fwd: Maya None, ours not reached
- query out_state: Maya None, ours not reached

- note: unverified: the runtime command acts on UI state (play: headless mayapy doesn't play): record in GUI Maya (gui_record.py)

### 2532_fi_archive_scene: FAIL

File > Archive Scene (ArchiveScene) of a saved scene: the zip file next to it.

- unsupported: mel ArchiveScene
- query out_names: Maya ('arch.ma', 'workspace.mel'), ours not reached
- query out_zip: Maya True, ours not reached

### 2533_cr_stereo_camera: FAIL

Create > Cameras > Stereo Camera (stereoCameraRig.createStereoCameraRig): the rig and its three cameras.

- error in ours: ModuleNotFoundError: No module named 'maya.app.stereo'
- query out_cams: Maya ('stereoCameraCenterCamShape', 'stereoCameraLeftShape', 'stereoCameraRightShape'), ours not reached
- query out_r: Maya ('stereoCamera', 'stereoCameraLeft', 'stereoCameraRight'), ours not reached
- query out_t: Maya ('stereoCamera', 'stereoCameraLeft', 'stereoCameraRight'), ours not reached
- transforms missing in ours: stereoCamera, stereoCameraLeft, stereoCameraRight
- selection: Maya ['stereoCamera'], ours []

### 2534_nh_delete_entire_hair_system: FAIL

nHair > Delete Entire Hair System (DeleteEntireHairSystem) of a selected hair system.

- unsupported: mel CreateHair
- query out_f: Maya 0, ours not reached
- query out_hs: Maya (), ours not reached
- query out_t: Maya ('nucleus1', 'scalp'), ours not reached
- transforms missing in ours: nucleus1
- selection: Maya [], ours ['scalp']

### 2535_nh_delete_hair: FAIL

nHair > Delete Hair (DeleteHair) of two selected follicles.

- unsupported: mel CreateHair
- query out_f: Maya 62, ours not reached
- query out_hs: Maya ('hairSystemShape1'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya [], ours ['scalp']

### 2542_nh_set_start_position_from_current: FAIL

nHair > Set Start Position > From Current (SetHairStartPositionFromCurrent) of a selected hair system: the follicle's curves.

- unsupported: mel CreateHair
- query out_c: Maya ('curve66'), ours not reached
- query out_rest: Maya 0, ours not reached
- query out_rp: Maya None, ours not reached
- query out_sp: Maya ('curve66'), ours not reached
- transforms missing in ours: curve66, curve67, curve68, curve69, curve70, curve71, curve72, curve73, curve74, curve75, curve76, curve77, curve78, curve79, curve80, curve81, curve82, curve83, curve84, curve85, curve86, curve87, curve88, curve89, curve90, curve91, curve92, curve93, curve94, curve95, curve96, curve97, curve98, curve99, curve100, curve101, curve102, curve103, curve104, curve105, curve106, curve107, curve108, curve109, curve110, curve111, curve112, curve113, curve114, curve115, curve116, curve117, curve118, curve119, curve120, curve121, curve122, curve123, curve124, curve125, curve126, curve127, curve128, curve129, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya ['curve129'], ours ['scalp']

### 2543_nh_set_start_position_from_rest: FAIL

nHair > Set Start Position > From Rest (SetHairStartPositionFromRest) of a selected hair system: the follicle's curves.

- unsupported: mel CreateHair
- query out_c: Maya ('curve9'), ours not reached
- query out_rest: Maya 0, ours not reached
- query out_rp: Maya None, ours not reached
- query out_sp: Maya ('curve9'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya [], ours ['scalp']

### 2544_nh_set_rest_position_from_start: FAIL

nHair > Set Rest Position > From Start (SetHairRestPositionFromStart) of a selected hair system: the follicle's curves.

- unsupported: mel CreateHair
- query out_c: Maya ('curve65', 'curve9'), ours not reached
- query out_rest: Maya 3, ours not reached
- query out_rp: Maya ('curve65'), ours not reached
- query out_sp: Maya ('curve9'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, curve65, curve66, curve67, curve68, curve69, curve70, curve71, curve72, curve73, curve74, curve75, curve76, curve77, curve78, curve79, curve80, curve81, curve82, curve83, curve84, curve85, curve86, curve87, curve88, curve89, curve90, curve91, curve92, curve93, curve94, curve95, curve96, curve97, curve98, curve99, curve100, curve101, curve102, curve103, curve104, curve105, curve106, curve107, curve108, curve109, curve110, curve111, curve112, curve113, curve114, curve115, curve116, curve117, curve118, curve119, curve120, curve121, curve122, curve123, curve124, curve125, curve126, curve127, curve128, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya [], ours ['scalp']

### 2545_nh_set_rest_position_from_current: FAIL

nHair > Set Rest Position > From Current (SetHairRestPositionFromCurrent) of a selected hair system: the follicle's curves.

- unsupported: mel CreateHair
- query out_c: Maya ('curve66', 'curve9'), ours not reached
- query out_rest: Maya 3, ours not reached
- query out_rp: Maya ('curve66'), ours not reached
- query out_sp: Maya ('curve9'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, curve66, curve67, curve68, curve69, curve70, curve71, curve72, curve73, curve74, curve75, curve76, curve77, curve78, curve79, curve80, curve81, curve82, curve83, curve84, curve85, curve86, curve87, curve88, curve89, curve90, curve91, curve92, curve93, curve94, curve95, curve96, curve97, curve98, curve99, curve100, curve101, curve102, curve103, curve104, curve105, curve106, curve107, curve108, curve109, curve110, curve111, curve112, curve113, curve114, curve115, curve116, curve117, curve118, curve119, curve120, curve121, curve122, curve123, curve124, curve125, curve126, curve127, curve128, curve129, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya ['curve129'], ours ['scalp']

### 2546_nh_convert_follicles: FAIL

nHair > Convert Selection > To Follicles (ConvertHairSelectionToFollicles) of the selected hair system.

- unsupported: mel CreateHair
- query out_n: Maya 64, ours not reached
- query out_types: Maya ('follicle'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya ['scalpFollicle606', 'scalpFollicle619', 'scalpFollicle631', 'scalpFollicle643', 'scalpFollicle656', 'scalpFollicle668', 'scalpFollicle680', 'scalpFollicle693', 'scalpFollicle1906', 'scalpFollicle1919', 'scalpFollicle1931', 'scalpFollicle1943', 'scalpFollicle1956', 'scalpFollicle1968', 'scalpFollicle1980', 'scalpFollicle1993', 'scalpFollicle3106', 'scalpFollicle3119', 'scalpFollicle3131', 'scalpFollicle3143', 'scalpFollicle3156', 'scalpFollicle3168', 'scalpFollicle3180', 'scalpFollicle3193', 'scalpFollicle4306', 'scalpFollicle4319', 'scalpFollicle4331', 'scalpFollicle4343', 'scalpFollicle4356', 'scalpFollicle4368', 'scalpFollicle4380', 'scalpFollicle4393', 'scalpFollicle5606', 'scalpFollicle5619', 'scalpFollicle5631', 'scalpFollicle5643', 'scalpFollicle5656', 'scalpFollicle5668', 'scalpFollicle5680', 'scalpFollicle5693', 'scalpFollicle6806', 'scalpFollicle6819', 'scalpFollicle6831', 'scalpFollicle6843', 'scalpFollicle6856', 'scalpFollicle6868', 'scalpFollicle6880', 'scalpFollicle6893', 'scalpFollicle8006', 'scalpFollicle8019', 'scalpFollicle8031', 'scalpFollicle8043', 'scalpFollicle8056', 'scalpFollicle8068', 'scalpFollicle8080', 'scalpFollicle8093', 'scalpFollicle9306', 'scalpFollicle9319', 'scalpFollicle9331', 'scalpFollicle9343', 'scalpFollicle9356', 'scalpFollicle9368', 'scalpFollicle9380', 'scalpFollicle9393'], ours ['scalp']

### 2547_nh_convert_start_curves: FAIL

nHair > Convert Selection > To Start Curves (ConvertHairSelectionToStartCurves) of the selected hair system.

- unsupported: mel CreateHair
- query out_n: Maya 64, ours not reached
- query out_types: Maya ('nurbsCurve'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya ['curve1', 'curve2', 'curve3', 'curve4', 'curve5', 'curve6', 'curve7', 'curve8', 'curve9', 'curve10', 'curve11', 'curve12', 'curve13', 'curve14', 'curve15', 'curve16', 'curve17', 'curve18', 'curve19', 'curve20', 'curve21', 'curve22', 'curve23', 'curve24', 'curve25', 'curve26', 'curve27', 'curve28', 'curve29', 'curve30', 'curve31', 'curve32', 'curve33', 'curve34', 'curve35', 'curve36', 'curve37', 'curve38', 'curve39', 'curve40', 'curve41', 'curve42', 'curve43', 'curve44', 'curve45', 'curve46', 'curve47', 'curve48', 'curve49', 'curve50', 'curve51', 'curve52', 'curve53', 'curve54', 'curve55', 'curve56', 'curve57', 'curve58', 'curve59', 'curve60', 'curve61', 'curve62', 'curve63', 'curve64'], ours ['scalp']

### 2548_nh_convert_rest_curves: FAIL

nHair > Convert Selection > To Rest Curves (ConvertHairSelectionToRestCurves) of the selected hair system.

- unsupported: mel CreateHair
- query out_n: Maya 0, ours not reached
- query out_types: Maya (), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya [], ours ['scalp']

### 2549_nh_convert_hair_systems: FAIL

nHair > Convert Selection > To Hair Systems (ConvertHairSelectionToHairSystems) of the selected hair system.

- unsupported: mel CreateHair
- query out_n: Maya 1, ours not reached
- query out_types: Maya ('hairSystem'), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya ['hairSystem1'], ours ['scalp']

### 2550_nh_randomize_follicles: FAIL

nHair > Randomize Follicles (RandomizeFollicles, default options) of the selected follicles.

- unsupported: mel CreateHair
- query out_uv: Maya (0.1957, 0.0874), ours not reached
- transforms missing in ours: curve1, curve2, curve3, curve4, curve5, curve6, curve7, curve8, curve9, curve10, curve11, curve12, curve13, curve14, curve15, curve16, curve17, curve18, curve19, curve20, curve21, curve22, curve23, curve24, curve25, curve26, curve27, curve28, curve29, curve30, curve31, curve32, curve33, curve34, curve35, curve36, curve37, curve38, curve39, curve40, curve41, curve42, curve43, curve44, curve45, curve46, curve47, curve48, curve49, curve50, curve51, curve52, curve53, curve54, curve55, curve56, curve57, curve58, curve59, curve60, curve61, curve62, curve63, curve64, hairSystem1, hairSystem1Follicles, nucleus1, pfxHair1, scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- selection: Maya ['scalpFollicle1906', 'scalpFollicle1919', 'scalpFollicle1931', 'scalpFollicle1943', 'scalpFollicle1956', 'scalpFollicle1968', 'scalpFollicle1980', 'scalpFollicle1993', 'scalpFollicle3106', 'scalpFollicle3119', 'scalpFollicle3131', 'scalpFollicle3143', 'scalpFollicle3156', 'scalpFollicle3168', 'scalpFollicle3180', 'scalpFollicle3193', 'scalpFollicle4306', 'scalpFollicle4319', 'scalpFollicle4331', 'scalpFollicle4343', 'scalpFollicle4356', 'scalpFollicle4368', 'scalpFollicle4380', 'scalpFollicle4393', 'scalpFollicle5606', 'scalpFollicle5619', 'scalpFollicle5631', 'scalpFollicle5643', 'scalpFollicle5656', 'scalpFollicle5668', 'scalpFollicle5680', 'scalpFollicle5693', 'scalpFollicle606', 'scalpFollicle619', 'scalpFollicle631', 'scalpFollicle643', 'scalpFollicle656', 'scalpFollicle668', 'scalpFollicle680', 'scalpFollicle6806', 'scalpFollicle6819', 'scalpFollicle6831', 'scalpFollicle6843', 'scalpFollicle6856', 'scalpFollicle6868', 'scalpFollicle6880', 'scalpFollicle6893', 'scalpFollicle693', 'scalpFollicle8006', 'scalpFollicle8019', 'scalpFollicle8031', 'scalpFollicle8043', 'scalpFollicle8056', 'scalpFollicle8068', 'scalpFollicle8080', 'scalpFollicle8093', 'scalpFollicle9306', 'scalpFollicle9319', 'scalpFollicle9331', 'scalpFollicle9343', 'scalpFollicle9356', 'scalpFollicle9368', 'scalpFollicle9380', 'scalpFollicle9393'], ours ['scalp']

### 2551_fl_addoceansurfacelocator: FAIL

Fluids > Add Dynamic Locator > Surface (AddOceanSurfaceLocator) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya ('locatorShape1'), ours not reached
- query out_t: Maya ('locator1', 'oceanPlane1', 'transform1'), ours not reached
- query out_types: Maya ('heightField', 'locator', 'nurbsSurface'), ours not reached
- transforms missing in ours: locator1, oceanPlane1, transform1
- selection: Maya ['locator1'], ours []

### 2552_fl_addoceandynamiclocator: FAIL

Fluids > Add Dynamic Locator > Dynamic Simple (AddOceanDynamicLocator) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya ('locatorShape1'), ours not reached
- query out_t: Maya ('locator1', 'oceanPlane1', 'transform1'), ours not reached
- query out_types: Maya ('heightField', 'locator', 'nurbsSurface'), ours not reached
- transforms missing in ours: locator1, oceanPlane1, transform1
- selection: Maya ['locator1'], ours []

### 2553_fl_addboatlocator: FAIL

Fluids > Add Dynamic Locator > Dynamic Boat (AddBoatLocator) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya ('locatorShape1'), ours not reached
- query out_t: Maya ('locator1', 'oceanPlane1', 'transform1'), ours not reached
- query out_types: Maya ('heightField', 'locator', 'nurbsSurface'), ours not reached
- transforms missing in ours: locator1, oceanPlane1, transform1
- selection: Maya ['locator1'], ours []

### 2554_fl_addoceanpreviewplane: FAIL

Fluids > Add Preview Plane (AddOceanPreviewPlane) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya (), ours not reached
- query out_t: Maya ('oceanPlane1', 'transform1', 'transform2'), ours not reached
- query out_types: Maya ('heightField', 'nurbsSurface'), ours not reached
- transforms missing in ours: oceanPlane1, transform1, transform2
- selection: Maya ['transform2'], ours []

### 2555_fl_floatselectedobjects: FAIL

Fluids > Create Boat > Float Selected Object(s) (FloatSelectedObjects) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya ('locatorShape1'), ours not reached
- query out_t: Maya ('boat', 'locator1', 'oceanPlane1', 'transform1'), ours not reached
- query out_types: Maya ('heightField', 'locator', 'mesh', 'nurbsSurface'), ours not reached
- transforms missing in ours: boat, locator1, oceanPlane1, transform1
- mesh boatShape missing in ours
- selection: Maya ['locator1'], ours []

### 2556_fl_makeboats: FAIL

Fluids > Create Boat > Make Boat (MakeBoats) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya ('locatorShape1'), ours not reached
- query out_t: Maya ('boat', 'locator1', 'oceanPlane1', 'transform1'), ours not reached
- query out_types: Maya ('heightField', 'locator', 'mesh', 'nurbsSurface'), ours not reached
- transforms missing in ours: boat, locator1, oceanPlane1, transform1
- mesh boatShape missing in ours
- selection: Maya ['locator1'], ours []

### 2557_fl_makemotorboats: FAIL

Fluids > Create Boat > Make Motor Boat (MakeMotorBoats) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya ('locatorShape1'), ours not reached
- query out_t: Maya ('boat', 'locator1', 'oceanPlane1', 'transform1'), ours not reached
- query out_types: Maya ('heightField', 'locator', 'mesh', 'nurbsSurface'), ours not reached
- transforms missing in ours: boat, locator1, oceanPlane1, transform1
- mesh boatShape missing in ours
- selection: Maya ['locator1'], ours []

### 2558_fl_createoceanwake: FAIL

Fluids > Create Wake (CreateOceanWake) on an ocean.

- unsupported: mel CreateOcean
- query out_loc: Maya (), ours not reached
- query out_t: Maya ('OceanWakeEmitter2', 'fluidTexture3D1', 'oceanPlane1', 'transform1'), ours not reached
- query out_types: Maya ('fluidTexture3D', 'heightField', 'nurbsSurface'), ours not reached
- transforms missing in ours: OceanWakeEmitter2, fluidTexture3D1, oceanPlane1, transform1
- selection: Maya ['OceanWakeEmitter2'], ours []

### 2560_mo_convert_fluid_to_polygons: FAIL

Modify > Convert > Fluid to Polygons (FluidsToPolygons) of a selected 3D container after emitting 5 frames.

- unsupported: mel Create3DContainerEmitter
- query out_m: Maya ('polySurfaceShape1'), ours not reached
- query out_t: Maya ('fluid1', 'fluidEmitter1', 'polySurface1'), ours not reached
- transforms missing in ours: fluid1, fluidEmitter1, polySurface1
- mesh polySurfaceShape1 missing in ours
- selection: Maya ['polySurface1'], ours []
- current time: Maya 5.0, ours 1.0

### 2561_mo_convert_nparticle_to_polygons: FAIL

Modify > Convert > nParticle to Polygons (NParticleToPolygons) of a selected 3-point nParticle.

- unsupported: mel NParticleToPolygons
- query out_m: Maya ('polySurfaceShape1'), ours not reached
- query out_t: Maya ('nParticle1', 'nucleus1', 'polySurface1'), ours not reached
- transforms missing in ours: polySurface1
- nParticle1 shape: Maya None, ours 'nParticleShape1'
- nParticle1 shape_type: Maya None, ours 'nParticle'
- mesh polySurfaceShape1 missing in ours
- selection: Maya ['polySurface1'], ours ['nParticle1']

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

## Not scriptable

Untested menu items that only open a window / editor / tool or change UI state (no scriptable scene result): record nothing (945).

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
- Mesh Display/Color Set Editor: opens a window / dialog or acts on the UI (no scene result)
- Mesh Display/Assign Existing Set/No bakesets defined: viewport / UI state or a submenu of a window (no scene result)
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
- Deform/Pose Space Deformation/Pose Editor: opens a window / dialog or acts on the UI (no scene result)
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
- UV/3D Cut and Sew UV Tool: interactive tool (a context, no scriptable result)
- UV/3D Grab UV Tool: interactive tool (a context, no scriptable result)
- Generate/Paint Effects Tool: interactive tool (a context, no scriptable result)
- Generate/Get Brush...: opens a window / dialog or acts on the UI (no scene result)
- Generate/Template Brush Settings...: opens a window / dialog or acts on the UI (no scene result)
- Generate/Reset Template Brush: interactive tool (a context, no scriptable result)
- Generate/Paint on Paintable Objects: interactive tool (a context, no scriptable result)
- Generate/Paint on View Plane: interactive tool (a context, no scriptable result)
- Generate/Share One Brush: interactive tool (a context, no scriptable result)
- Generate/Select Brush/Stroke Names Containing...: opens a window / dialog or acts on the UI (no scene result)
- Generate/Auto Paint/Paint Grid: interactive tool (a context, no scriptable result)
- Generate/Auto Paint/Paint Random: interactive tool (a context, no scriptable result)
- Generate/Paint Effects Globals: interactive tool (a context, no scriptable result)
- Generate/Save Brush Preset...: opens a window / dialog or acts on the UI (no scene result)
- Skin/Skin Tools...: opens a window / dialog or acts on the UI (no scene result)
- Skin/Paint Skin Weights: interactive tool (a context, no scriptable result)
- Skin/Export Weight Maps...: opens a window / dialog or acts on the UI (no scene result)
- Skin/Import Weights Maps...: opens a window / dialog or acts on the UI (no scene result)
- Skin/Interactive Bind Skin Tool: interactive tool (a context, no scriptable result)
- Skin/Bake Deformation to Skin Weights...: opens a window / dialog or acts on the UI (no scene result)
- Control/Attribute Editor: opens a window / dialog or acts on the UI (no scene result)
- Key/Attribute Editor: opens a window / dialog or acts on the UI (no scene result)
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
- UV Editor/Select/Shortest Edge Path Tool: interactive tool (a context, no scriptable result)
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

Scriptable but left for a later round (98): Paint Effects strokes / toon outlines (the kit has none), nHair display / paint, nCloth / nConstraint texture-vertex map conversions, caches (geometry / nCache / GPU / Alembic reference), headless-mayapy failures (Extend Fluid / Edit Fluid Resolution script errors, isoparm picks for Attach Without Moving / Break / Smooth Tangent, Wire Add Holder, Use Selected as Source, Curve Flow, Per-Point Emission, Smoke sprites, Prelight, per-instance colour sets, Publish Node prompt), and items whose runtime command wasn't found.

- File/Save Preferences
- Create/Cameras/Multi Stereo Rig
- Display/Polygons/Metadata/Visualize Metadata
- Mesh Display/Modify Current Set
- Mesh Display/Edit Assigned Set
- Deform/Wrinkle
- Deform/Jiggle/Jiggle Disk Cache Attributes
- Deform/Blend Shape/Edit Normalization Groups
- UV/Best Plane
- Generate/Make Paintable
- Generate/Get Settings from Selected Stroke
- Generate/Mesh Quality Attributes
- Generate/Preset Blending
- Skeleton/Enable IK/FK Control
- Control/Set Current Character Set
- Key/Set Current Character Set
- Audio/Mute
- Audio/Adjust Volume
- Effects/Apply Effect
- Effects/Collide with Effect
- Lighting/Shading/Assign Favorite Material
- Render/Export Pre-Compositing
- Stereo/Create/Multi Stereo Rig
- Graph Editor/Select/Only Curve
- UV Editor/Create/Best Plane
- UV Editor/Select/Filter Selection/Faces of Selected Images
- UV Editor/Select/Filter Selection/Connected Faces
- UV Editor/Modify/Symmetrize
- UV Editor/Modify/Warp Image
- Hypershade/Edit/Convert PSD to Layered Texture
- Hypershade/Edit/Edit Texture
- Hypershade/Edit/Test Texture
- Hypershade/Edit/Render Texture Range
- Hypershade/Create/2D Textures/2D Normal
- Hypershade/Create/Color Utilities/Cpv Color
- Reference Editor/Proxy/Switch Tag for Active Proxy to
- Reference Editor/Proxy/Switch Tag for Proxy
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
