# Maya parity report

Generated 2026-11-25T09:05:34. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-25T08:47:56).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 2600_fi_increment_and_save | FAIL | 3 | unsupported |  |
| 2601_ed_lod_generate_meshes | UNVERIFIED | 7 | adapter |  |
| 2602_cr_polygon_type | FAIL | 6 | unsupported |  |
| 2603_se_mask16_edit_point | UNVERIFIED | 3 | unsupported |  |
| 2604_se_mask16_isoparm | UNVERIFIED | 3 | unsupported |  |
| 2605_mo_evaluate_global_stitch | UNVERIFIED | 3 |  |  |
| 2606_mo_evaluate_nucleuses | UNVERIFIED | 3 |  |  |
| 2607_mo_nurbs_to_subdiv | FAIL | 6 | unsupported |  |
| 2608_mo_polygons_to_subdiv | FAIL | 7 | unsupported |  |
| 2609_mo_subdiv_to_polygons | FAIL | 6 | unsupported |  |
| 2610_mo_subdiv_to_nurbs | UNVERIFIED | 6 | unsupported |  |
| 2611_mo_type_to_curves | UNVERIFIED | 6 | unsupported |  |
| 2612_mo_texture_to_geometry | UNVERIFIED | 3 | unsupported |  |
| 2613_mo_displacement_with_history | FAIL | 11 | unsupported |  |
| 2614_mo_lock_unpublished | PASS | 0 |  |  |
| 2615_mo_unlock_unpublished | PASS | 0 |  |  |
| 2616_mo_unpublish_node | FAIL | 4 | unsupported |  |
| 2617_mo_unpublish_selection_transform | PASS | 0 |  |  |
| 2618_dp16_hide_strokes | UNVERIFIED | 4 | unsupported |  |
| 2619_dp16_show_strokes | UNVERIFIED | 4 | unsupported |  |
| 2620_dp16_hide_strokepathcurves | UNVERIFIED | 4 | unsupported |  |
| 2621_dp16_show_strokepathcurves | UNVERIFIED | 4 | unsupported |  |
| 2622_dp16_hide_strokecontrolcurves | UNVERIFIED | 4 | unsupported |  |
| 2623_dp16_show_strokecontrolcurves | UNVERIFIED | 4 | unsupported |  |
| 2624_dp16_hide_hairsystems | UNVERIFIED | 2 | unsupported |  |
| 2625_dp16_show_hairsystems | UNVERIFIED | 2 | unsupported |  |
| 2626_dp16_hide_markers | UNVERIFIED | 14 | unsupported |  |
| 2627_dp16_show_markers | UNVERIFIED | 14 | unsupported |  |
| 2628_dp_hide_unselected_cvs | UNVERIFIED | 3 | unsupported |  |
| 2629_dp_show_all_surface_cvs | UNVERIFIED | 3 | unsupported |  |
| 2630_dp_show_all_components | UNVERIFIED | 2 | unsupported |  |
| 2631_me_transfer_vertex_order | UNVERIFIED | 2 | unsupported |  |
| 2632_me_remove_proxy_mirror | FAIL | 11 | adapter |  |
| 2633_em_reorder_vertices | UNVERIFIED | 2 | unsupported |  |
| 2634_md_share_instances | UNVERIFIED | 4 | unsupported |  |
| 2635_md16_select_shared_instances | UNVERIFIED | 3 | unsupported |  |
| 2636_md16_prelight | UNVERIFIED | 3 | unsupported |  |
| 2637_cu_move_seam | UNVERIFIED | 2 | unsupported |  |
| 2638_su_move_seam | UNVERIFIED | 3 |  |  |
| 2639_su16_attach_without_moving | UNVERIFIED | 4 |  |  |
| 2640_su16_breaktangent | UNVERIFIED | 4 |  |  |
| 2641_su16_smoothtangent | UNVERIFIED | 4 |  |  |
| 2642_df16_curve_warp | UNVERIFIED | 13 |  |  |
| 2643_df_jiggle_disk_cache | UNVERIFIED | 4 | unsupported |  |
| 2644_df16_wire_add_holder | UNVERIFIED | 2 | unsupported |  |
| 2645_uv_assign_checker_shader | UNVERIFIED | 3 | unsupported |  |
| 2646_uve_assign_checker_shader | UNVERIFIED | 3 | unsupported |  |
| 2647_ge_attach_brush_to_curves | FAIL | 6 | unsupported |  |
| 2648_ge_make_collide | FAIL | 8 | unsupported |  |
| 2649_ge_flip_tube_direction | UNVERIFIED | 4 | unsupported |  |
| 2650_ge_apply_settings_selected | FAIL | 7 | unsupported |  |
| 2651_ge_apply_settings_last | FAIL | 7 | unsupported |  |
| 2652_ge_remove_brush_sharing | FAIL | 7 | unsupported |  |
| 2653_ge_create_modifier | FAIL | 5 | unsupported |  |
| 2654_ge_set_modifier_fill_object | FAIL | 5 | unsupported |  |
| 2655_ge_loopbrushanimation | UNVERIFIED | 7 | unsupported |  |
| 2656_ge_makebrushspring | UNVERIFIED | 7 | unsupported |  |
| 2657_ge_bakespringanimation | UNVERIFIED | 7 | unsupported |  |
| 2658_ge_simplify_stroke_path_curves | FAIL | 6 | unsupported |  |
| 2659_ge_set_stroke_control_curves | FAIL | 4 | unsupported |  |
| 2660_ge_transfer_strokes | FAIL | 7 | unsupported |  |
| 2661_ge_make_pressure_curve | FAIL | 5 | unsupported |  |
| 2662_tn_create_modifier | FAIL | 3 | unsupported |  |
| 2663_tn_add_new_toon_outline | FAIL | 5 | unsupported |  |
| 2664_tn_remove_toon_outlines | FAIL | 4 | unsupported |  |
| 2665_tn_convert_toon_to_polygons | FAIL | 7 | unsupported |  |
| 2666_sk_interactive_bind_skin | FAIL | 6 | unsupported |  |
| 2667_sk_move_weights_to_influences | FAIL | 4 | unsupported |  |
| 2668_sk_delete_skin_layers | FAIL | 4 | unsupported |  |
| 2669_cn_set_motion_path_key | FAIL | 17 | unsupported |  |
| 2670_pb_range_enabled_clips | UNVERIFIED | 2 | unsupported |  |
| 2671_pb_range_selected | UNVERIFIED | 2 | unsupported |  |
| 2672_pb_range_sound_length | UNVERIFIED | 2 | unsupported |  |
| 2673_vi_ghost_selected | UNVERIFIED | 2 | unsupported |  |
| 2674_vi_unghost_selected | UNVERIFIED | 2 | unsupported |  |
| 2675_vi_unghost_all | UNVERIFIED | 2 | unsupported |  |
| 2676_np16_per_point_emission | UNVERIFIED | 4 |  |  |
| 2677_fl_gradients | FAIL | 5 | unsupported |  |
| 2678_fl_with_curve | FAIL | 6 | unsupported |  |
| 2679_fl16_extend_fluid | UNVERIFIED | 3 | unsupported |  |
| 2680_fl16_edit_resolution | UNVERIFIED | 2 | unsupported |  |
| 2681_fl_make_motion_field | FAIL | 5 | unsupported |  |
| 2682_fl_dynamic_surface | FAIL | 5 | unsupported |  |
| 2683_nh_conv_current_positions | FAIL | 3 | unsupported |  |
| 2684_nh_conv_hair_constraints | FAIL | 3 | unsupported |  |
| 2685_nh_conv_start_curve_end_cvs | FAIL | 7 | unsupported |  |
| 2686_nh_conv_rest_curve_end_cvs | FAIL | 3 | unsupported |  |
| 2687_nh_conv_start_and_rest_end_cvs | FAIL | 7 | unsupported |  |
| 2688_nh16_display_all_curves | UNVERIFIED | 130 | unsupported |  |
| 2689_nh16_display_current_position | UNVERIFIED | 2 | unsupported |  |
| 2690_nh16_display_start_position | UNVERIFIED | 132 | unsupported |  |
| 2691_nh16_display_rest_position | UNVERIFIED | 4 | unsupported |  |
| 2692_nh16_display_current_and_start | UNVERIFIED | 130 | unsupported |  |
| 2693_nh16_display_current_and_rest | UNVERIFIED | 2 | unsupported |  |
| 2694_nh_make_curves_dynamic | FAIL | 7 | unsupported |  |
| 2695_nh_add_output_curves | FAIL | 5 | unsupported |  |
| 2696_nh_new_hair_system | FAIL | 6 | unsupported |  |
| 2697_nh_transplant_hair | FAIL | 198 | unsupported |  |
| 2698_ncn_replace_members | FAIL | 2 | unsupported |  |
| 2699_fs_volume_axis | FAIL | 1 |  |  |
| 2700_fs16_use_selected_as_source | UNVERIFIED | 5 | unsupported |  |
| 2701_fs_assign_to_selected | FAIL | 7 | unsupported |  |
| 2702_fs_initial_state_selected | FAIL | 3 | unsupported |  |
| 2703_fs_initial_state_clear | FAIL | 3 | unsupported |  |
| 2704_fs_initial_state_from_mesh | FAIL | 13 | unsupported |  |
| 2705_fs_relax_initial_state | FAIL | 12 | unsupported |  |
| 2706_fs_resolve_interpenetration | FAIL | 2 | unsupported |  |
| 2707_fs_set_initial_state | FAIL | 3 | unsupported |  |
| 2708_fs_new_solver | FAIL | 5 | unsupported |  |
| 2709_ef_fireworks | FAIL | 6 | unsupported |  |
| 2710_ef_shatter | UNVERIFIED | 4 | unsupported |  |
| 2711_ef16_create_curve_flow | UNVERIFIED | 5 | unsupported |  |
| 2712_ef_delete_selected_flow | FAIL | 3 | unsupported |  |
| 2713_ef16_smoke | UNVERIFIED | 2 | unsupported |  |
| 2714_ca_geometry_cache_create | FAIL | 7 |  |  |
| 2715_ca_gc_geometryexportcache | FAIL | 17 |  |  |
| 2716_ca_gc_disableallgeometrycache | FAIL | 17 |  |  |
| 2717_ca_gc_enableallgeometrycache | FAIL | 17 |  |  |
| 2718_ca_gc_geometryreplacecache | FAIL | 17 |  |  |
| 2719_ca_gc_geometrymergecache | FAIL | 17 |  |  |
| 2720_ca_gc_deletegeometrycache | FAIL | 17 |  |  |
| 2721_ca_gc_geometryappendcache | FAIL | 17 |  |  |
| 2722_ca_gc_geometryreplacecacheframes | FAIL | 17 |  |  |
| 2723_ca_gc_geometrydeletecacheframes | FAIL | 17 |  |  |
| 2724_ca_gc_deletehistoryaheadofgeomcache | FAIL | 17 |  |  |
| 2725_nc_create_ncloth_cache | FAIL | 19 | unsupported |  |
| 2726_nc_nclothmergecache | FAIL | 19 | unsupported |  |
| 2727_nc_nclothreplacecache | FAIL | 19 | unsupported |  |
| 2728_nc_enableallcaches | FAIL | 18 | unsupported |  |
| 2729_nc_disableallcaches | FAIL | 18 | unsupported |  |
| 2730_nc_cacheappend | FAIL | 18 | unsupported |  |
| 2731_nc_fluiddeletecache | FAIL | 17 | unsupported |  |
| 2732_nc_replacecacheframes | FAIL | 18 | unsupported |  |
| 2733_nc_fluiddeletecacheframes | FAIL | 18 | unsupported |  |
| 2734_nc_movecachetoinput | FAIL | 18 | unsupported |  |
| 2735_nc_create_fluid_cache | UNVERIFIED | 4 | unsupported |  |
| 2736_nc_fluidmergecache | UNVERIFIED | 4 | unsupported |  |
| 2737_nc_fluidreplacecache | UNVERIFIED | 4 | unsupported |  |
| 2738_nc_particle_disk_cache | FAIL | 3 | unsupported |  |
| 2739_nc_memory_enable | FAIL | 2 | unsupported |  |
| 2740_nc_memory_disable | FAIL | 2 | unsupported |  |
| 2741_nc_memory_delete | FAIL | 2 | unsupported |  |
| 2742_rn_set_nurbs_tessellation | FAIL | 3 | unsupported |  |
| 2743_st_make_links | UNVERIFIED | 5 |  |  |
| 2744_st_break_links | UNVERIFIED | 5 |  |  |
| 2745_ge16_select_all | PASS | 0 |  |  |
| 2746_ge16_select_curve | PASS | 0 |  |  |
| 2747_ge16_select_key | PASS | 0 |  |  |
| 2748_ge16_select_in_tangent | PASS | 0 |  |  |
| 2749_ge16_select_out_tangent | PASS | 0 |  |  |
| 2750_uve16_texsnapstackshells | UNVERIFIED | 3 | unsupported |  |
| 2751_uve16_texstackshells | UNVERIFIED | 3 | unsupported |  |
| 2752_uve16_snap_together | FAIL | 3 | unsupported |  |
| 2753_uve_share_uv_instances | UNVERIFIED | 3 | unsupported |  |
| 2754_uve_select_shared_uv_instances | UNVERIFIED | 3 | unsupported |  |
| 2755_uve_make_instance_current | UNVERIFIED | 3 | unsupported |  |
| 2756_hs_convert_to_file_texture | FAIL | 4 | unsupported |  |
| 2757_ref_save_reference_edits | FAIL | 5 | unsupported |  |
| 2758_tx_constraint_clip | FAIL | 3 | unsupported |  |
| 2759_tx_expression_clip | FAIL | 3 | unsupported |  |
| 2761_hs_export_selected_network | UNVERIFIED | 2 | unsupported |  |

## Details

### 2600_fi_increment_and_save: FAIL

File > Increment and Save (IncrementAndSave) of a scene saved as inc_scene.ma.

- unsupported: mel IncrementAndSave
- query out_files: Maya ('inc_scene.ma'), ours not reached
- query out_sn: Maya 'inc_scene.ma', ours not reached

### 2601_ed_lod_generate_meshes: UNVERIFIED

Edit > LOD (Level of Detail) > Generate LOD Meshes (LODGenerateMeshes, default options) of a 20x20 sphere.

- query out_lod: Maya (), ours ('LOD_Group_1')
- query out_m: Maya (('ballShape', 382, 400)), ours (('ballShape', 382, 400), ('ballShape1', 255, 340))
- query out_t: Maya ('ball'), ours ('LOD_0', 'LOD_1', 'LOD_Group_1', 'ball', 'ball1')
- transforms only in ours: LOD_Group_1, LOD_0, LOD_1, ball1
- ball parent: Maya None, ours 'LOD_0'
- mesh ballShape1 only in ours
- selection: Maya ['ball'], ours ['LOD_Group_1']

- note: mel:LODGenerateMeshes is not in the kit's cmds shim: run through the harness stand-in the kit's Edit > LOD (Level of Detail) > Generate LOD Meshes menu operator (runtime command LODGenerateMeshes)
- note: unverified: no change in headless mayapy (no lodGroup): record in GUI Maya (gui_record.py)

### 2602_cr_polygon_type: FAIL

Create > Polygon Type (CreatePolygonType, default options): a type node and its mesh.

- unsupported: mel CreatePolygonType
- query out_t: Maya ('typeMesh1'), ours not reached
- query out_text: Maya ('33 44 20 54 79 70 65'), ours not reached
- query out_type: Maya ('type1'), ours not reached
- transforms missing in ours: typeMesh1
- mesh typeMeshShape1 missing in ours

### 2603_se_mask16_edit_point: UNVERIFIED

Select > Components > Edit Point (SelectPointsMask: setSelectMode points Components): the component mask.

- unsupported: mel SelectPointsMask
- query out_m: Maya (None, None, None), ours not reached
- query out_mode: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (setSelectMode / selectType): record in GUI Maya (gui_record.py)

### 2604_se_mask16_isoparm: UNVERIFIED

Select > Components > Isoparm (SelectLinesMask: setSelectMode lines Components): the component mask.

- unsupported: mel SelectLinesMask
- query out_m: Maya (None, None, None), ours not reached
- query out_mode: Maya False, ours not reached

- note: unverified: the runtime command acts on UI state (setSelectMode / selectType): record in GUI Maya (gui_record.py)

### 2605_mo_evaluate_global_stitch: UNVERIFIED

Modify > Evaluate Nodes > Global Stitch off, then on (doEnableNodeItems false / true globalstitch).

- error in ours: RuntimeError: doEnableNodeItems: unknown node type globalstitch
- query out_off: Maya 0, ours not reached
- query out_on: Maya 0, ours not reached

- note: unverified: the runtime command acts on UI state (doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)): record in GUI Maya (gui_record.py)

### 2606_mo_evaluate_nucleuses: UNVERIFIED

Modify > Evaluate Nodes > nucleuses off, then on (doEnableNodeItems false / true nucleus).

- error in ours: RuntimeError: doEnableNodeItems: unknown node type nucleus
- query out_off: Maya True, ours not reached
- query out_on: Maya True, ours not reached

- note: unverified: the runtime command acts on UI state (doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)): record in GUI Maya (gui_record.py)

### 2607_mo_nurbs_to_subdiv: FAIL

Modify > Convert > NURBS to Subdiv (CreateSubdivSurface, default options) of a NURBS sphere.

- unsupported: mel CreateSubdivSurface
- query out_sd: Maya ('nurbsToSubdShape1'), ours not reached
- query out_t: Maya ('nurbsToSubd1'), ours not reached
- transforms missing in ours: nurbsToSubd1
- transforms only in ours: ns
- selection: Maya ['nurbsToSubd1'], ours ['ns']

### 2608_mo_polygons_to_subdiv: FAIL

Modify > Convert > Polygons to Subdiv (CreateSubdivSurfacePoly, default options) of a cube.

- unsupported: mel CreateSubdivSurfacePoly
- query out_sd: Maya ('polyToSubdShape1'), ours not reached
- query out_t: Maya ('polyToSubd1'), ours not reached
- transforms missing in ours: polyToSubd1
- transforms only in ours: box
- mesh boxShape only in ours
- selection: Maya ['polyToSubd1'], ours ['box']

### 2609_mo_subdiv_to_polygons: FAIL

Modify > Convert > Subdiv to Polygons (TesselateSubdivSurface, default options) of a subdiv cube.

- unsupported: polyToSubdiv
- query out_m: Maya (('boxShape', 8, 6)), ours not reached
- query out_sd: Maya ('subShape'), ours not reached
- query out_t: Maya ('box', 'sub'), ours not reached
- transforms missing in ours: sub
- selection: Maya ['sub'], ours ['box']

### 2610_mo_subdiv_to_nurbs: UNVERIFIED

Modify > Convert > Subdiv to NURBS (SubdivToNURBS, default options) of a subdiv cube.

- unsupported: polyToSubdiv
- query out_ns: Maya 0, ours not reached
- query out_sd: Maya ('subShape'), ours not reached
- query out_t: Maya ('box', 'sub'), ours not reached
- transforms missing in ours: sub
- selection: Maya ['sub'], ours ['box']

- note: unverified: no change in headless mayapy (no NURBS surface): record in GUI Maya (gui_record.py)

### 2611_mo_type_to_curves: UNVERIFIED

Modify > Convert > Type to Curves (ConvertTypeCapsToCurves) of a polygon type object.

- unsupported: mel CreatePolygonType
- query out_nc: Maya 0, ours not reached
- query out_t: Maya ('typeMesh1'), ours not reached
- transforms missing in ours: typeMesh1
- mesh typeMeshShape1 missing in ours
- selection: Maya ['typeExtrude1'], ours []

- note: unverified: no change in headless mayapy (no curves): record in GUI Maya (gui_record.py)

### 2612_mo_texture_to_geometry: UNVERIFIED

Modify > Convert > Texture to Geometry (TextureToGeometry, default options) of a plane with an 8x8 checker file texture.

- unsupported: mel TextureToGeometry
- query out_m: Maya (('plShape', 121, 100)), ours not reached
- query out_t: Maya ('pl'), ours not reached

- note: unverified: no change in headless mayapy (the plane unchanged): record in GUI Maya (gui_record.py)

### 2613_mo_displacement_with_history: FAIL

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

### 2614_mo_lock_unpublished: PASS

Modify > Asset > Lock Unpublished Attributes (LockContainer) of a selected asset.


### 2615_mo_unlock_unpublished: PASS

Modify > Asset > Unlock Unpublished Attributes (UnlockContainer) after Lock.


### 2616_mo_unpublish_node: FAIL

Modify > Asset > Unpublish Node (UnpublishNode) of a node published as 'pub'.

- unsupported: containerPublish
- query out_bn: Maya None, ours not reached
- query out_pn: Maya None, ours not reached
- selection: Maya ['box'], ours ['asset1']

### 2617_mo_unpublish_selection_transform: PASS

Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Selection Transform (UnpublishRootTransform).


### 2618_dp16_hide_strokes: UNVERIFIED

Display > Hide > Strokes (HideStrokes): the visibility of those objects.

- unsupported: mel AttachBrushToCurves
- query out_v: Maya (('path', True), ('stroke1', True)), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2619_dp16_show_strokes: UNVERIFIED

Display > Show > Strokes (ShowStrokes): the visibility of those objects.

- unsupported: mel AttachBrushToCurves
- query out_v: Maya (('path', True), ('stroke1', True)), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2620_dp16_hide_strokepathcurves: UNVERIFIED

Display > Hide > Stroke Path Curves (HideStrokePathCurves): the visibility of those objects.

- unsupported: mel AttachBrushToCurves
- query out_v: Maya (('path', True), ('stroke1', True)), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2621_dp16_show_strokepathcurves: UNVERIFIED

Display > Show > Stroke Path Curves (ShowStrokePathCurves): the visibility of those objects.

- unsupported: mel AttachBrushToCurves
- query out_v: Maya (('path', True), ('stroke1', True)), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2622_dp16_hide_strokecontrolcurves: UNVERIFIED

Display > Hide > Stroke Control Curves (HideStrokeControlCurves): the visibility of those objects.

- unsupported: mel AttachBrushToCurves
- query out_v: Maya (('path', True), ('stroke1', True)), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2623_dp16_show_strokecontrolcurves: UNVERIFIED

Display > Show > Stroke Control Curves (ShowStrokeControlCurves): the visibility of those objects.

- unsupported: mel AttachBrushToCurves
- query out_v: Maya (('path', True), ('stroke1', True)), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2624_dp16_hide_hairsystems: UNVERIFIED

Display > Hide > Hair Systems (HideHairSystems): the visibility of those objects.

- unsupported: mel HideHairSystems
- query out_v: Maya (('curve1', True), ('curve10', True), ('curve11', True), ('curve12', True), ('curve13', True), ('curve14', True), ('curve15', True), ('curve16', True), ('curve17', True), ('curve18', True), ('curve19', True), ('curve2', True), ('curve20', True), ('curve21', True), ('curve22', True), ('curve23', True), ('curve24', True), ('curve25', True), ('curve26', True), ('curve27', True), ('curve28', True), ('curve29', True), ('curve3', True), ('curve30', True), ('curve31', True), ('curve32', True), ('curve33', True), ('curve34', True), ('curve35', True), ('curve36', True), ('curve37', True), ('curve38', True), ('curve39', True), ('curve4', True), ('curve40', True), ('curve41', True), ('curve42', True), ('curve43', True), ('curve44', True), ('curve45', True), ('curve46', True), ('curve47', True), ('curve48', True), ('curve49', True), ('curve5', True), ('curve50', True), ('curve51', True), ('curve52', True), ('curve53', True), ('curve54', True), ('curve55', True), ('curve56', True), ('curve57', True), ('curve58', True), ('curve59', True), ('curve6', True), ('curve60', True), ('curve61', True), ('curve62', True), ('curve63', True), ('curve64', True), ('curve7', True), ('curve8', True), ('curve9', True), ('hairSystem1', True), ('hairSystem1Follicles', True), ('nucleus1', True), ('pfxHair1', True), ('scalp', True), ('scalpFollicle1906', True), ('scalpFollicle1919', True), ('scalpFollicle1931', True), ('scalpFollicle1943', True), ('scalpFollicle1956', True), ('scalpFollicle1968', True), ('scalpFollicle1980', True), ('scalpFollicle1993', True), ('scalpFollicle3106', True), ('scalpFollicle3119', True), ('scalpFollicle3131', True), ('scalpFollicle3143', True), ('scalpFollicle3156', True), ('scalpFollicle3168', True), ('scalpFollicle3180', True), ('scalpFollicle3193', True), ('scalpFollicle4306', True), ('scalpFollicle4319', True), ('scalpFollicle4331', True), ('scalpFollicle4343', True), ('scalpFollicle4356', True), ('scalpFollicle4368', True), ('scalpFollicle4380', True), ('scalpFollicle4393', True), ('scalpFollicle5606', True), ('scalpFollicle5619', True), ('scalpFollicle5631', True), ('scalpFollicle5643', True), ('scalpFollicle5656', True), ('scalpFollicle5668', True), ('scalpFollicle5680', True), ('scalpFollicle5693', True), ('scalpFollicle606', True), ('scalpFollicle619', True), ('scalpFollicle631', True), ('scalpFollicle643', True), ('scalpFollicle656', True), ('scalpFollicle668', True), ('scalpFollicle680', True), ('scalpFollicle6806', True), ('scalpFollicle6819', True), ('scalpFollicle6831', True), ('scalpFollicle6843', True), ('scalpFollicle6856', True), ('scalpFollicle6868', True), ('scalpFollicle6880', True), ('scalpFollicle6893', True), ('scalpFollicle693', True), ('scalpFollicle8006', True), ('scalpFollicle8019', True), ('scalpFollicle8031', True), ('scalpFollicle8043', True), ('scalpFollicle8056', True), ('scalpFollicle8068', True), ('scalpFollicle8080', True), ('scalpFollicle8093', True), ('scalpFollicle9306', True), ('scalpFollicle9319', True), ('scalpFollicle9331', True), ('scalpFollicle9343', True), ('scalpFollicle9356', True), ('scalpFollicle9368', True), ('scalpFollicle9380', True), ('scalpFollicle9393', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2625_dp16_show_hairsystems: UNVERIFIED

Display > Show > Hair Systems (ShowHairSystems): the visibility of those objects.

- unsupported: mel HideHairSystems
- query out_v: Maya (('curve1', True), ('curve10', True), ('curve11', True), ('curve12', True), ('curve13', True), ('curve14', True), ('curve15', True), ('curve16', True), ('curve17', True), ('curve18', True), ('curve19', True), ('curve2', True), ('curve20', True), ('curve21', True), ('curve22', True), ('curve23', True), ('curve24', True), ('curve25', True), ('curve26', True), ('curve27', True), ('curve28', True), ('curve29', True), ('curve3', True), ('curve30', True), ('curve31', True), ('curve32', True), ('curve33', True), ('curve34', True), ('curve35', True), ('curve36', True), ('curve37', True), ('curve38', True), ('curve39', True), ('curve4', True), ('curve40', True), ('curve41', True), ('curve42', True), ('curve43', True), ('curve44', True), ('curve45', True), ('curve46', True), ('curve47', True), ('curve48', True), ('curve49', True), ('curve5', True), ('curve50', True), ('curve51', True), ('curve52', True), ('curve53', True), ('curve54', True), ('curve55', True), ('curve56', True), ('curve57', True), ('curve58', True), ('curve59', True), ('curve6', True), ('curve60', True), ('curve61', True), ('curve62', True), ('curve63', True), ('curve64', True), ('curve7', True), ('curve8', True), ('curve9', True), ('hairSystem1', True), ('hairSystem1Follicles', True), ('nucleus1', True), ('pfxHair1', True), ('scalp', True), ('scalpFollicle1906', True), ('scalpFollicle1919', True), ('scalpFollicle1931', True), ('scalpFollicle1943', True), ('scalpFollicle1956', True), ('scalpFollicle1968', True), ('scalpFollicle1980', True), ('scalpFollicle1993', True), ('scalpFollicle3106', True), ('scalpFollicle3119', True), ('scalpFollicle3131', True), ('scalpFollicle3143', True), ('scalpFollicle3156', True), ('scalpFollicle3168', True), ('scalpFollicle3180', True), ('scalpFollicle3193', True), ('scalpFollicle4306', True), ('scalpFollicle4319', True), ('scalpFollicle4331', True), ('scalpFollicle4343', True), ('scalpFollicle4356', True), ('scalpFollicle4368', True), ('scalpFollicle4380', True), ('scalpFollicle4393', True), ('scalpFollicle5606', True), ('scalpFollicle5619', True), ('scalpFollicle5631', True), ('scalpFollicle5643', True), ('scalpFollicle5656', True), ('scalpFollicle5668', True), ('scalpFollicle5680', True), ('scalpFollicle5693', True), ('scalpFollicle606', True), ('scalpFollicle619', True), ('scalpFollicle631', True), ('scalpFollicle643', True), ('scalpFollicle656', True), ('scalpFollicle668', True), ('scalpFollicle680', True), ('scalpFollicle6806', True), ('scalpFollicle6819', True), ('scalpFollicle6831', True), ('scalpFollicle6843', True), ('scalpFollicle6856', True), ('scalpFollicle6868', True), ('scalpFollicle6880', True), ('scalpFollicle6893', True), ('scalpFollicle693', True), ('scalpFollicle8006', True), ('scalpFollicle8019', True), ('scalpFollicle8031', True), ('scalpFollicle8043', True), ('scalpFollicle8056', True), ('scalpFollicle8068', True), ('scalpFollicle8080', True), ('scalpFollicle8093', True), ('scalpFollicle9306', True), ('scalpFollicle9319', True), ('scalpFollicle9331', True), ('scalpFollicle9343', True), ('scalpFollicle9356', True), ('scalpFollicle9368', True), ('scalpFollicle9380', True), ('scalpFollicle9393', True)), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2626_dp16_hide_markers: UNVERIFIED

Display > Hide > Animation Markers (HideMarkers): the visibility of those objects.

- unsupported: setKeyPath
- query out_v: Maya (('box', True), ('curve1', True), ('curveShape1->positionMarker1', True), ('curveShape1->positionMarker2', True)), ours not reached
- transforms missing in ours: curve1, positionMarker1, positionMarker2
- box rotateZ: Maya 26.5651, ours -0
- box world matrix axes: Maya (0.8944, 0.4472, 0, 0, -0.4472, 0.8944, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- boxShape: 8 of 8 vertices differ (max 0.3249 cm)
-   vertex 1: Maya (0.6708, -0.2236, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 4: Maya (-0.6708, 0.2236, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 3: Maya (0.2236, 0.6708, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.2236, -0.6708, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 2: Maya (-0.6708, 0.2236, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 7: Maya (0.6708, -0.2236, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 0: Maya (-0.2236, -0.6708, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 5: Maya (0.2236, 0.6708, -0.5), ours (0.5, 0.5, -0.5)

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2627_dp16_show_markers: UNVERIFIED

Display > Show > Animation Markers (ShowMarkers): the visibility of those objects.

- unsupported: setKeyPath
- query out_v: Maya (('box', True), ('curve1', True), ('curveShape1->positionMarker1', True), ('curveShape1->positionMarker2', True)), ours not reached
- transforms missing in ours: curve1, positionMarker1, positionMarker2
- box rotateZ: Maya 26.5651, ours -0
- box world matrix axes: Maya (0.8944, 0.4472, 0, 0, -0.4472, 0.8944, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- boxShape: 8 of 8 vertices differ (max 0.3249 cm)
-   vertex 1: Maya (0.6708, -0.2236, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 4: Maya (-0.6708, 0.2236, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 3: Maya (0.2236, 0.6708, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.2236, -0.6708, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 2: Maya (-0.6708, 0.2236, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 7: Maya (0.6708, -0.2236, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 0: Maya (-0.2236, -0.6708, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 5: Maya (0.2236, 0.6708, -0.5), ours (0.5, 0.5, -0.5)

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2628_dp_hide_unselected_cvs: UNVERIFIED

Display > Hide > Hide Unselected CVs (HideUnselectedCVs) with two CVs of a NURBS sphere selected.

- unsupported: mel HideUnselectedCVs
- query out_cvd: Maya (False), ours not reached
- query out_sel: Maya ('ns.cv[0][0]', 'ns.cv[1][1]'), ours not reached

- note: unverified: the runtime command acts on UI state (selectiveCvsDisplay draws CVs in the viewport): record in GUI Maya (gui_record.py)

### 2629_dp_show_all_surface_cvs: UNVERIFIED

Display > Show > All Surface CVs (ShowSurfaceCVs) after Hide Unselected CVs.

- unsupported: mel HideUnselectedCVs
- query out_cvd: Maya (False), ours not reached
- query out_sel: Maya ('ns'), ours not reached

- note: ls -sl: Maya ['ns'], ours ['ns.cv[0][0]']
- note: unverified: the runtime command acts on UI state (selectiveCvsDisplay draws CVs in the viewport): record in GUI Maya (gui_record.py)

### 2630_dp_show_all_components: UNVERIFIED

Display > Show > All Components (ShowAllPolyComponents) after hiding two faces of a cube.

- unsupported: polyHide
- query out_m: Maya (('boxShape', 8, 6)), ours not reached

- note: unverified: showAllComponents isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2631_me_transfer_vertex_order: UNVERIFIED

Mesh > Transfer Vertex Order (TransferVertexOrder): three vertices of a reordered copy, then the source.

- unsupported: mel TransferVertexOrder
- query out_m: Maya (('dstShape', 9, 4), ('srcShape', 9, 4)), ours not reached

- note: unverified: the runtime command acts on UI state (performTransferVertexOrder picks vertices interactively): record in GUI Maya (gui_record.py)

### 2632_me_remove_proxy_mirror: FAIL

Mesh > Smooth Proxy > Remove Subdiv Proxy Mirror (UnmirrorSmoothProxy) of a proxy made with mirror X.

- unsupported: mel UnmirrorSmoothProxy
- query out_after: Maya ('box', 'boxSmoothProxyGroup'), ours not reached
- query out_m: Maya (('boxShape', 16, 12)), ours not reached
- query out_t: Maya ('box', 'box1', 'boxSmoothProxyGroup'), ours ('box')
- transforms missing in ours: boxSmoothProxyGroup
- box parent: Maya 'boxSmoothProxyGroup', ours None
- boxShape vertices: Maya 16, ours 26
- boxShape edges: Maya 24, ours 48
- boxShape faces: Maya 12, ours 24
- boxShape bounding box: Maya (0.5, -0.5, -0.5, 2.5, 0.5, 0.5), ours (0.5802, -0.4198, -0.4198, 1.4198, 0.4198, 0.4198)
- boxShape history: Maya (none), ours polySmoothFace1, polyCube1

- note: mel:SmoothProxy is not in the kit's cmds shim: run through the harness stand-in the kit's Mesh > Smooth Proxy > Subdiv Proxy menu operator (runtime command SmoothProxy)
- note: ls -sl: Maya ['boxShape'], ours ['box']

### 2633_em_reorder_vertices: UNVERIFIED

Edit Mesh > Reorder Vertices (ReorderVertex) with three vertices of a plane selected.

- unsupported: mel ReorderVertex
- query out_m: Maya (('plShape', 9, 4)), ours not reached

- note: unverified: the runtime command acts on UI state (performPolyReorderVertex picks vertices interactively): record in GUI Maya (gui_record.py)

### 2634_md_share_instances: UNVERIFIED

Mesh Display > Per Instance Sharing > Share Instances (ShareColorInstances) of an instanced cube.

- unsupported: mel ShareColorInstances
- query out_ci: Maya ('colorSet1'), ours not reached
- query out_cs: Maya ('colorSet1'), ours not reached
- query out_sel: Maya ('boxInst'), ours not reached

- note: unverified: the runtime command acts on UI state (polyColorShareInstances reads per-instance colour sets): record in GUI Maya (gui_record.py)

### 2635_md16_select_shared_instances: UNVERIFIED

Mesh Display > Per Instance Sharing > Select Shared Instances (SelectSharedColorInstances).

- unsupported: mel SelectSharedColorInstances
- query out_sel: Maya (), ours not reached
- selection: Maya [], ours ['box']

- note: unverified: the runtime command acts on UI state (polyColorSelectSharedInstances (batch 15's headless run failed)): record in GUI Maya (gui_record.py)

### 2636_md16_prelight: UNVERIFIED

Mesh Display > Prelight (Maya) (PreflightPolygon, default options) of a lit cube.

- unsupported: mel PreflightPolygon
- query out_ci: Maya None, ours not reached
- query out_cs: Maya None, ours not reached

- note: unverified: the runtime command acts on UI state (performPrelight renders the lighting (batch 15's headless run failed)): record in GUI Maya (gui_record.py)

### 2637_cu_move_seam: UNVERIFIED

Curves > Move Seam (MoveCurveSeam) of a circle to the curve point u[2].

- unsupported: mel MoveCurveSeam
- query out_cv: Maya ((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)), ours not reached

- note: ls -sl: Maya ['ring.u[2]'], ours ['ring']
- note: unverified: no change in headless mayapy (the curve point pick): record in GUI Maya (gui_record.py)

### 2638_su_move_seam: UNVERIFIED

Surfaces > Move Seam (MoveSurfaceSeam) of a NURBS sphere to the isoparm u[1].

- error in ours: RuntimeError: Components are not supported: ns.v[2]
- query out_cv: Maya ((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)), ours not reached
- query out_rng: Maya (0, 4), ours not reached

- note: ls -sl: Maya ['ns.v[2]'], ours ['ns']
- note: unverified: no change in headless mayapy (the isoparm pick): record in GUI Maya (gui_record.py)

### 2639_su16_attach_without_moving: UNVERIFIED

Surfaces > Attach Without Moving (AttachSurfaceWithoutMoving) of two plane edge isoparms.

- error in ours: RuntimeError: Components are not supported: surfA.u[1]
- query out_ns: Maya 2, ours not reached
- query out_t: Maya ('surfA', 'surfB'), ours not reached
- selection: Maya ['surfA', 'surfB'], ours ['surfB']

- note: unverified: the runtime command acts on UI state (attachWithoutMoving (batch 15's isoparm pick failed headless)): record in GUI Maya (gui_record.py)

### 2640_su16_breaktangent: UNVERIFIED

Surfaces > Surface Editing > Break Tangent (BreakTangent) at the isoparm u[0.5] of a NURBS plane.

- error in ours: RuntimeError: Components are not supported: surf.u[0.5]
- query out_cvn: Maya 25, ours not reached
- query out_sp: Maya (2, 2), ours not reached
- query out_t: Maya ('surf'), ours not reached

- note: ls -sl: Maya ['surf.u[0.5]'], ours ['surf']
- note: unverified: the runtime command acts on UI state (the surface editing tool script (batch 15's isoparm pick failed headless)): record in GUI Maya (gui_record.py)

### 2641_su16_smoothtangent: UNVERIFIED

Surfaces > Surface Editing > Smooth Tangent (SmoothTangent) at the isoparm u[0.5] of a NURBS plane.

- error in ours: RuntimeError: Components are not supported: surf.u[0.5]
- query out_cvn: Maya 25, ours not reached
- query out_sp: Maya (2, 2), ours not reached
- query out_t: Maya ('surf'), ours not reached

- note: ls -sl: Maya ['surf.u[0.5]'], ours ['surf']
- note: unverified: the runtime command acts on UI state (the surface editing tool script (batch 15's isoparm pick failed headless)): record in GUI Maya (gui_record.py)

### 2642_df16_curve_warp: UNVERIFIED

Deform > Curve Warp (CurveWarp): a cylinder, then a curve.

- query out_cw: Maya (), ours ('curveWarp1')
- tubeShape: 180 of 180 vertices differ (max 3.491 cm)
-   vertex 169: Maya (-1, 2, 0), ours (-2.101, -1.3126, -1.587e-07)
-   vertex 170: Maya (-0.9511, 2, 0.309), ours (-2.0674, -1.277, 0.309)
-   vertex 168: Maya (-0.9511, 2, -0.309), ours (-2.0674, -1.277, -0.309)
-   vertex 171: Maya (-0.809, 2, 0.5878), ours (-1.9699, -1.1738, 0.5878)
-   vertex 167: Maya (-0.809, 2, -0.5878), ours (-1.9699, -1.1738, -0.5878)
-   vertex 179: Maya (1, 2, 0), ours (-1.3252, -0.4307, -9.213e-08)
-   vertex 160: Maya (0.9511, 2, -0.309), ours (-1.3306, -0.4437, -0.309)
-   vertex 178: Maya (0.9511, 2, 0.309), ours (-1.3306, -0.4437, 0.309)
-   ... 172 more
- tubeShape history: Maya polyCylinder1, ours curveWarp1, polyCylinder1
- selection: Maya ['tube', 'path'], ours ['tube']

- note: unverified: createCurveWarp isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2643_df_jiggle_disk_cache: UNVERIFIED

Deform > Jiggle > Jiggle Disk Cache (CreateDiskCache) of a jiggled, keyed cube.

- unsupported: deformer
- query out_dc: Maya (), ours not reached
- query out_j: Maya ('jiggle1'), ours not reached
- boxShape history: Maya jiggle1, polyCube1, ours polyCube1

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: unverified: no change in headless mayapy (no diskCache): record in GUI Maya (gui_record.py)

### 2644_df16_wire_add_holder: UNVERIFIED

Deform > Wire > Add Holder (AddHolder): the wire curve, then a holder curve.

- unsupported: mel AddHolder
- query out_bw: Maya ('wireCBaseWire'), ours not reached

- note: unverified: the runtime command acts on UI state (performWireAddHolder (batch 15's headless run failed)): record in GUI Maya (gui_record.py)

### 2645_uv_assign_checker_shader: UNVERIFIED

UV > Assign Checker Shader (TogglePolyUVsCreateShader) on a selected cube: a checker material assigned.

- unsupported: mel TogglePolyUVsCreateShader
- query out_sg: Maya ('initialShadingGroup'), ours not reached
- query out_tex: Maya (), ours not reached

- note: unverified: togglePolyCreateShaderWithMapping isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2646_uve_assign_checker_shader: UNVERIFIED

UV Editor > Create > Assign Checker Shader (TogglePolyUVsCreateShader) on a selected cube: a checker material assigned.

- unsupported: mel TogglePolyUVsCreateShader
- query out_sg: Maya ('initialShadingGroup'), ours not reached
- query out_tex: Maya (), ours not reached

- note: unverified: togglePolyCreateShaderWithMapping isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2647_ge_attach_brush_to_curves: FAIL

Generate > Curve Utilities > Attach Brush to Curves (AttachBrushToCurves) of a selected curve.

- unsupported: mel AttachBrushToCurves
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

### 2648_ge_make_collide: FAIL

Generate > Make Collide (PfxMakeCollide): a stroke, then a sphere.

- unsupported: mel AttachBrushToCurves
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_col: Maya ('ballShape'), ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('ball', 'path', 'stroke1'), ours not reached
- transforms missing in ours: ball, stroke1
- mesh ballShape missing in ours
- selection: Maya ['stroke1', 'ball'], ours ['path']

### 2649_ge_flip_tube_direction: UNVERIFIED

Generate > Flip Tube Direction (PfxFlipTubeDir) of a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_dir: Maya 0, ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: changeTubeDirection isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2650_ge_apply_settings_selected: FAIL

Generate > Apply Settings to Selected Strokes (ApplySettingsToSelectedStroke) of a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_bw: Maya 0.05, ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

### 2651_ge_apply_settings_last: FAIL

Generate > Apply Settings to Last Stroke (ApplySettingsToLastStroke).

- unsupported: mel AttachBrushToCurves
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_bw: Maya 0.05, ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

### 2652_ge_remove_brush_sharing: FAIL

Generate > Remove Brush Sharing (RemoveBrushSharing) of two strokes made with one brush.

- unsupported: mel AttachBrushToCurves
- query out_b: Maya ('defaultBrush1', 'defaultBrush2'), ours not reached
- query out_br: Maya ('defaultBrush', 'defaultBrush1', 'defaultBrush2'), ours not reached
- query out_st: Maya ('strokeShape1', 'strokeShape2'), ours not reached
- query out_t: Maya ('path', 'path2', 'stroke1', 'stroke2'), ours not reached
- transforms missing in ours: path2, stroke1, stroke2
- selection: Maya ['stroke1', 'stroke2'], ours ['path']

### 2653_ge_create_modifier: FAIL

Generate > Create Modifier (CreateLineModifier): a line modifier for a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_lm: Maya ('lineModifierShape1'), ours not reached
- query out_t: Maya ('lineModifier1', 'path', 'stroke1'), ours not reached
- transforms missing in ours: lineModifier1, stroke1
- selection: Maya ['lineModifier1'], ours ['path']

### 2654_ge_set_modifier_fill_object: FAIL

Generate > Set Modifier Fill Object (PfxSetLineModifierObject): a line modifier, then a sphere.

- unsupported: mel AttachBrushToCurves
- query out_c: Maya ('ballShape'), ours not reached
- transforms missing in ours: ball, lineModifier1, stroke1
- mesh ballShape missing in ours
- selection: Maya ['lineModifier1', 'ball'], ours ['path']

### 2655_ge_loopbrushanimation: UNVERIFIED

Generate > Brush Animation > Loop Brush Animation (LoopBrushAnimation, default options) of a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_ac: Maya ('time1'), ours not reached
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: no change in headless mayapy (no brush animation): record in GUI Maya (gui_record.py)

### 2656_ge_makebrushspring: UNVERIFIED

Generate > Brush Animation > Make Brush Spring (MakeBrushSpring, default options) of a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_ac: Maya ('time1'), ours not reached
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: no change in headless mayapy (no brush spring): record in GUI Maya (gui_record.py)

### 2657_ge_bakespringanimation: UNVERIFIED

Generate > Brush Animation > Bake Spring Animation (BakeSpringAnimation, default options) of a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_ac: Maya ('time1'), ours not reached
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

- note: unverified: no change in headless mayapy (no baked keys): record in GUI Maya (gui_record.py)

### 2658_ge_simplify_stroke_path_curves: FAIL

Generate > Curve Utilities > Simplify Stroke Path Curves (SimplifyStrokePathCurves) of a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya [], ours ['path']

### 2659_ge_set_stroke_control_curves: FAIL

Generate > Curve Utilities > Set Stroke Control Curves (SetStrokeControlCurves): a stroke, then two curves.

- unsupported: mel AttachBrushToCurves
- query out_cc: Maya ('curveShape1', 'curveShape2', 'curveShape3'), ours not reached
- transforms missing in ours: ctlA, ctlB, stroke1
- selection: Maya ['stroke1', 'ctlA', 'ctlB'], ours ['path']

### 2660_ge_transfer_strokes: FAIL

Generate > Curve Utilities > Transfer All Strokes to new Object (PfxBrushTransfer): a painted plane's stroke, then a sphere.

- unsupported: mel AttachBrushToCurves
- query out_br: Maya ('defaultBrush', 'defaultBrush1'), ours not reached
- query out_st: Maya ('strokeShape1'), ours not reached
- query out_t: Maya ('ball', 'path', 'stroke1'), ours not reached
- transforms missing in ours: ball, stroke1
- mesh ballShape missing in ours
- selection: Maya ['stroke1', 'ball'], ours ['path']

### 2661_ge_make_pressure_curve: FAIL

Generate > Curve Utilities > Make Pressure Curve (MakePressureCurve, default options) of a selected stroke.

- unsupported: mel AttachBrushToCurves
- query out_nc: Maya ('curveShape1'), ours not reached
- query out_t: Maya ('path', 'stroke1'), ours not reached
- transforms missing in ours: stroke1
- selection: Maya ['stroke1'], ours ['path']

### 2662_tn_create_modifier: FAIL

Toon > Create Modifier (CreateLineModifier) with nothing selected.

- unsupported: mel CreateLineModifier
- query out_lm: Maya (), ours not reached
- query out_t: Maya (), ours not reached

### 2663_tn_add_new_toon_outline: FAIL

Toon > Assign Outline > Add New Toon Outline (AssignNewPfxToon) of a selected sphere.

- unsupported: mel AssignNewPfxToon
- query out_pt: Maya ('pfxToonShape1'), ours not reached
- query out_t: Maya ('ball', 'pfxToon1'), ours not reached
- transforms missing in ours: pfxToon1
- selection: Maya ['pfxToon1'], ours ['ball']

### 2664_tn_remove_toon_outlines: FAIL

Toon > Assign Outline > Remove Current Toon Outlines (RemoveNewPfxToon) of a selected sphere.

- unsupported: mel AssignNewPfxToon
- query out_pt: Maya ('pfxToonShape1'), ours not reached
- query out_t: Maya ('ball', 'pfxToon1'), ours not reached
- transforms missing in ours: pfxToon1

### 2665_tn_convert_toon_to_polygons: FAIL

Toon > Convert Toon To Polygons (ConvertPaintEffectsToPoly) of a sphere's toon outline.

- unsupported: mel AssignNewPfxToon
- query out_nm: Maya 2, ours not reached
- query out_pt: Maya ('pfxToonShape1'), ours not reached
- query out_t: Maya ('Main', 'MeshGroup', 'ball', 'pfxToon1'), ours not reached
- transforms missing in ours: Main, MeshGroup, pfxToon1
- mesh MainShape missing in ours
- selection: Maya ['Main'], ours ['ball']

### 2666_sk_interactive_bind_skin: FAIL

Skin > Interactive Bind Skin (InteractiveBindSkin, default options): the joints, then the mesh.

- unsupported: mel InteractiveBindSkin
- query out_bm: Maya (0), ours not reached
- query out_sc: Maya ('skinCluster1'), ours not reached
- query out_w: Maya ((0.0794, 0, 0), (0.0794, 0, 0), (0.0794, 0, 0)), ours not reached
- armShape history: Maya skinCluster1, polyCylinder1, ours polyCylinder1
- selection: Maya ['j1'], ours ['arm', 'j1']

### 2667_sk_move_weights_to_influences: FAIL

Skin > Move Weights to Influences (MoveInfluence): two vertices, j1 (source), then j3 (target).

- unsupported: mel MoveInfluence
- query out_sc: Maya ('skinCluster1'), ours not reached
- query out_w: Maya ((0.9615, 0.0385, 0), (0, 0.0385, 0.9615), (0.8, 0.2, 0)), ours not reached
- selection: Maya ['arm', 'j1', 'j3'], ours ['arm']

### 2668_sk_delete_skin_layers: FAIL

Skin > Delete Skin Layers (DeleteSkinLayers) after Initialize Skin Layers.

- unsupported: mel exists
- query out_dn: Maya (), ours not reached
- query out_sc: Maya ('skinCluster1'), ours not reached
- query out_w: Maya ((0.9615, 0.0385, 0), (0.9615, 0.0385, 0), (0.8, 0.2, 0)), ours not reached

### 2669_cn_set_motion_path_key: FAIL

Constrain > Motion Paths > Set Motion Path Key (SetKeyPath) at frames 1 and 10: a path curve and motion path.

- unsupported: setKeyPath
- query out_mp: Maya ('motionPath1'), ours not reached
- query out_nc: Maya 1, ours not reached
- query out_p10: Maya (4, 2, 0), ours not reached
- query out_t: Maya ('box', 'curve1', 'curveShape1->positionMarker1', 'curveShape1->positionMarker2'), ours not reached
- transforms missing in ours: curve1, positionMarker1, positionMarker2
- box rotateZ: Maya 26.5651, ours -0
- box world matrix axes: Maya (0.8944, 0.4472, 0, 0, -0.4472, 0.8944, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- boxShape: 8 of 8 vertices differ (max 0.3249 cm)
-   vertex 1: Maya (0.6708, -0.2236, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 4: Maya (-0.6708, 0.2236, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 3: Maya (0.2236, 0.6708, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.2236, -0.6708, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 2: Maya (-0.6708, 0.2236, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 7: Maya (0.6708, -0.2236, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 0: Maya (-0.2236, -0.6708, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 5: Maya (0.2236, 0.6708, -0.5), ours (0.5, 0.5, -0.5)

### 2670_pb_range_enabled_clips: UNVERIFIED

Playback > Set Range to > Enabled Clips (PlaybackRangeEnabledClips) with one clip at 1-24.

- unsupported: mel PlaybackRangeEnabledClips
- query out_r: Maya (1, 120), ours not reached

- note: unverified: setPlaybackRangeToEnabledClips isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2671_pb_range_selected: UNVERIFIED

Playback > Set Range to > Selected (PlaybackRangeHighlight): the time slider highlight.

- unsupported: mel PlaybackRangeHighlight
- query out_r: Maya (1, 120), ours not reached

- note: unverified: setPlaybackRangeToHighlight (reads the Time Slider highlight) isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2672_pb_range_sound_length: UNVERIFIED

Playback > Set Range to > Sound Length (PlaybackRangeSound) with a 2 s clip at frame 1.

- unsupported: mel PlaybackRangeSound
- query out_r: Maya (1, 120), ours not reached

- note: unverified: setPlaybackRangeToSound isn't defined in headless mayapy: record in GUI Maya (gui_record.py)

### 2673_vi_ghost_selected: UNVERIFIED

Visualize > Ghost Selected (ghosting -action ghost) of a selected keyed cube.

- unsupported: about
- Maya run status error: RuntimeError: ghosting hangs in headless mayapy: GUI recording only

- note: unverified: ghosting hangs headless mayapy (the scenario stops there): record in GUI Maya (gui_record.py)

### 2674_vi_unghost_selected: UNVERIFIED

Visualize > Unghost Selected (ghosting -action unghost) after ghosting both objects.

- unsupported: about
- Maya run status error: RuntimeError: ghosting hangs in headless mayapy: GUI recording only

- note: unverified: ghosting hangs headless mayapy (the scenario stops there): record in GUI Maya (gui_record.py)

### 2675_vi_unghost_all: UNVERIFIED

Visualize > Unghost All (ghosting -action unghostAll) after ghosting both objects.

- unsupported: about
- Maya run status error: RuntimeError: ghosting hangs in headless mayapy: GUI recording only

- note: unverified: ghosting hangs headless mayapy (the scenario stops there): record in GUI Maya (gui_record.py)

### 2676_np16_per_point_emission: UNVERIFIED

nParticles > Per-Point Emission Rates (PerPointEmissionRates) of a selected point emitter.

- error in ours: RuntimeError: emitter: emitting from objects is not supported here (use Emit from Object)
- query out_a: Maya ('emRatePP', 'emRatePP0'), ours not reached
- transforms missing in ours: em
- selection: Maya ['em'], ours ['src']

- note: unverified: the runtime command acts on UI state (addPP -atr rate (batch 15's headless run failed)): record in GUI Maya (gui_record.py)

### 2677_fl_gradients: FAIL

Fluids > Add/Edit Contents > Gradients (FluidGradients, default options) of a selected 3D container.

- unsupported: mel FluidGradients
- query out_dg: Maya 6, ours not reached
- query out_dm: Maya 3, ours not reached
- query out_tm: Maya 0, ours not reached
- query out_vm: Maya 2, ours not reached

### 2678_fl_with_curve: FAIL

Fluids > Add/Edit Contents > With Curve (SetFluidAttrFromCurve, default options): a curve inside a container.

- unsupported: mel SetFluidAttrFromCurve
- query out_d: Maya 0, ours not reached
- query out_dg: Maya 4, ours not reached
- query out_dm: Maya 2, ours not reached
- query out_tm: Maya 0, ours not reached
- query out_vm: Maya 2, ours not reached

### 2679_fl16_extend_fluid: UNVERIFIED

Fluids > Extend Fluid (ExtendFluid, default options) of a selected 3D container.

- unsupported: mel ExtendFluid
- query out_res: Maya (10, 10, 10), ours not reached
- query out_size: Maya (10, 10, 10), ours not reached

- note: unverified: the runtime command acts on UI state (performFluids ExtendFluid (batch 15's headless run had a script error)): record in GUI Maya (gui_record.py)

### 2680_fl16_edit_resolution: UNVERIFIED

Fluids > Edit Fluid Resolution (EditFluidResolution, default options) of a selected 3D container.

- unsupported: mel EditFluidResolution
- query out_res: Maya (10, 10, 10), ours not reached

- note: unverified: the runtime command acts on UI state (performFluids ResampleFluid (batch 15's headless run had a script error)): record in GUI Maya (gui_record.py)

### 2681_fl_make_motion_field: FAIL

Fluids > Make Motion Field (MakeMotionField): a sphere, then the container.

- unsupported: mel MakeMotionField
- query out_f: Maya ('dragField'), ours not reached
- query out_t: Maya ('ball', 'fluid1', 'motionField1'), ours not reached
- transforms missing in ours: motionField1
- selection: Maya ['motionField1'], ours ['ball', 'fluid1']

### 2682_fl_dynamic_surface: FAIL

Fluids > Add Dynamic Locator > Dynamic Surface (AddDynamicBuoy) on a selected ocean.

- unsupported: mel AddDynamicBuoy
- query out_fl: Maya (), ours not reached
- query out_t: Maya ('locator1', 'nurbsSphere1', 'oceanPlane1', 'transform1'), ours not reached
- transforms missing in ours: locator1, nurbsSphere1
- selection: Maya ['locator1'], ours ['oceanPlane1']

### 2683_nh_conv_current_positions: FAIL

nHair > Convert Selection > To Current Positions (ConvertHairSelectionToCurrentPositions) of two selected follicles.

- unsupported: mel ConvertHairSelectionToCurrentPositions
- query out_sel: Maya ('pfxHair1'), ours not reached
- selection: Maya ['pfxHair1'], ours ['scalpFollicle606', 'scalpFollicle619']

### 2684_nh_conv_hair_constraints: FAIL

nHair > Convert Selection > To Hair Constraints (ConvertHairSelectionToConstraints) of two selected follicles.

- unsupported: mel ConvertHairSelectionToConstraints
- query out_sel: Maya (), ours not reached
- selection: Maya [], ours ['scalpFollicle606', 'scalpFollicle619']

### 2685_nh_conv_start_curve_end_cvs: FAIL

nHair > Convert Selection > To Start Curve End CVs (ConvertHairSelectionToStartCurveEndCVs) of two selected follicles.

- unsupported: mel ConvertHairSelectionToStartCurveEndCVs
- query out_sel: Maya ('curve1.cv[9]', 'curve2.cv[9]'), ours not reached
- curve1 shape: Maya 'curveShape1', ours None
- curve1 shape_type: Maya 'nurbsCurve', ours None
- curve2 shape: Maya 'curveShape2', ours None
- curve2 shape_type: Maya 'nurbsCurve', ours None
- selection: Maya ['curve1', 'curve2'], ours ['scalpFollicle606', 'scalpFollicle619']

### 2686_nh_conv_rest_curve_end_cvs: FAIL

nHair > Convert Selection > To Rest Curve End CVs (ConvertHairSelectionToRestCurveEndCVs) of two selected follicles.

- unsupported: mel ConvertHairSelectionToRestCurveEndCVs
- query out_sel: Maya (), ours not reached
- selection: Maya [], ours ['scalpFollicle606', 'scalpFollicle619']

### 2687_nh_conv_start_and_rest_end_cvs: FAIL

nHair > Convert Selection > To Start and Rest End CVs (ConvertHairSelectionToStartAndRestCurveEndCVs) of two selected follicles.

- unsupported: mel ConvertHairSelectionToStartAndRestCurveEndCVs
- query out_sel: Maya ('curve1.cv[9]', 'curve2.cv[9]'), ours not reached
- curve1 shape: Maya 'curveShape1', ours None
- curve1 shape_type: Maya 'nurbsCurve', ours None
- curve2 shape: Maya 'curveShape2', ours None
- curve2 shape_type: Maya 'nurbsCurve', ours None
- selection: Maya ['curve1', 'curve2'], ours ['scalpFollicle606', 'scalpFollicle619']

### 2688_nh16_display_all_curves: UNVERIFIED

nHair > Display > All Curves (DisplayHairCurves) of a hair system.

- unsupported: mel DisplayHairCurves
- query out_v: Maya (('curveShape1', True), ('curveShape10', True), ('curveShape11', True), ('curveShape12', True), ('curveShape13', True), ('curveShape14', True), ('curveShape15', True), ('curveShape16', True), ('curveShape17', True), ('curveShape18', True), ('curveShape19', True), ('curveShape2', True), ('curveShape20', True), ('curveShape21', True), ('curveShape22', True), ('curveShape23', True), ('curveShape24', True), ('curveShape25', True), ('curveShape26', True), ('curveShape27', True), ('curveShape28', True), ('curveShape29', True), ('curveShape3', True), ('curveShape30', True), ('curveShape31', True), ('curveShape32', True), ('curveShape33', True), ('curveShape34', True), ('curveShape35', True), ('curveShape36', True), ('curveShape37', True), ('curveShape38', True), ('curveShape39', True), ('curveShape4', True), ('curveShape40', True), ('curveShape41', True), ('curveShape42', True), ('curveShape43', True), ('curveShape44', True), ('curveShape45', True), ('curveShape46', True), ('curveShape47', True), ('curveShape48', True), ('curveShape49', True), ('curveShape5', True), ('curveShape50', True), ('curveShape51', True), ('curveShape52', True), ('curveShape53', True), ('curveShape54', True), ('curveShape55', True), ('curveShape56', True), ('curveShape57', True), ('curveShape58', True), ('curveShape59', True), ('curveShape6', True), ('curveShape60', True), ('curveShape61', True), ('curveShape62', True), ('curveShape63', True), ('curveShape64', True), ('curveShape7', True), ('curveShape8', True), ('curveShape9', True)), ours not reached
- curve1 shape: Maya 'curveShape1', ours None
- curve1 shape_type: Maya 'nurbsCurve', ours None
- curve2 shape: Maya 'curveShape2', ours None
- curve2 shape_type: Maya 'nurbsCurve', ours None
- curve3 shape: Maya 'curveShape3', ours None
- curve3 shape_type: Maya 'nurbsCurve', ours None
- curve4 shape: Maya 'curveShape4', ours None
- curve4 shape_type: Maya 'nurbsCurve', ours None
- curve5 shape: Maya 'curveShape5', ours None
- curve5 shape_type: Maya 'nurbsCurve', ours None
- curve6 shape: Maya 'curveShape6', ours None
- curve6 shape_type: Maya 'nurbsCurve', ours None
- curve7 shape: Maya 'curveShape7', ours None
- curve7 shape_type: Maya 'nurbsCurve', ours None
- curve8 shape: Maya 'curveShape8', ours None
- curve8 shape_type: Maya 'nurbsCurve', ours None
- curve9 shape: Maya 'curveShape9', ours None
- curve9 shape_type: Maya 'nurbsCurve', ours None
- curve10 shape: Maya 'curveShape10', ours None
- curve10 shape_type: Maya 'nurbsCurve', ours None
- curve11 shape: Maya 'curveShape11', ours None
- curve11 shape_type: Maya 'nurbsCurve', ours None
- curve12 shape: Maya 'curveShape12', ours None
- curve12 shape_type: Maya 'nurbsCurve', ours None
- curve13 shape: Maya 'curveShape13', ours None
- curve13 shape_type: Maya 'nurbsCurve', ours None
- curve14 shape: Maya 'curveShape14', ours None
- curve14 shape_type: Maya 'nurbsCurve', ours None
- curve15 shape: Maya 'curveShape15', ours None
- curve15 shape_type: Maya 'nurbsCurve', ours None
- curve16 shape: Maya 'curveShape16', ours None
- curve16 shape_type: Maya 'nurbsCurve', ours None
- curve17 shape: Maya 'curveShape17', ours None
- curve17 shape_type: Maya 'nurbsCurve', ours None
- curve18 shape: Maya 'curveShape18', ours None
- curve18 shape_type: Maya 'nurbsCurve', ours None
- curve19 shape: Maya 'curveShape19', ours None
- curve19 shape_type: Maya 'nurbsCurve', ours None
- curve20 shape: Maya 'curveShape20', ours None
- curve20 shape_type: Maya 'nurbsCurve', ours None
- curve21 shape: Maya 'curveShape21', ours None
- curve21 shape_type: Maya 'nurbsCurve', ours None
- curve22 shape: Maya 'curveShape22', ours None
- curve22 shape_type: Maya 'nurbsCurve', ours None
- curve23 shape: Maya 'curveShape23', ours None
- curve23 shape_type: Maya 'nurbsCurve', ours None
- curve24 shape: Maya 'curveShape24', ours None
- curve24 shape_type: Maya 'nurbsCurve', ours None
- curve25 shape: Maya 'curveShape25', ours None
- curve25 shape_type: Maya 'nurbsCurve', ours None
- curve26 shape: Maya 'curveShape26', ours None
- curve26 shape_type: Maya 'nurbsCurve', ours None
- curve27 shape: Maya 'curveShape27', ours None
- curve27 shape_type: Maya 'nurbsCurve', ours None
- curve28 shape: Maya 'curveShape28', ours None
- curve28 shape_type: Maya 'nurbsCurve', ours None
- curve29 shape: Maya 'curveShape29', ours None
- curve29 shape_type: Maya 'nurbsCurve', ours None
- curve30 shape: Maya 'curveShape30', ours None
- curve30 shape_type: Maya 'nurbsCurve', ours None
- curve31 shape: Maya 'curveShape31', ours None
- curve31 shape_type: Maya 'nurbsCurve', ours None
- curve32 shape: Maya 'curveShape32', ours None
- curve32 shape_type: Maya 'nurbsCurve', ours None
- curve33 shape: Maya 'curveShape33', ours None
- curve33 shape_type: Maya 'nurbsCurve', ours None
- curve34 shape: Maya 'curveShape34', ours None
- curve34 shape_type: Maya 'nurbsCurve', ours None
- curve35 shape: Maya 'curveShape35', ours None
- curve35 shape_type: Maya 'nurbsCurve', ours None
- curve36 shape: Maya 'curveShape36', ours None
- curve36 shape_type: Maya 'nurbsCurve', ours None
- curve37 shape: Maya 'curveShape37', ours None
- curve37 shape_type: Maya 'nurbsCurve', ours None
- curve38 shape: Maya 'curveShape38', ours None
- curve38 shape_type: Maya 'nurbsCurve', ours None
- curve39 shape: Maya 'curveShape39', ours None
- curve39 shape_type: Maya 'nurbsCurve', ours None
- curve40 shape: Maya 'curveShape40', ours None
- curve40 shape_type: Maya 'nurbsCurve', ours None
- curve41 shape: Maya 'curveShape41', ours None
- curve41 shape_type: Maya 'nurbsCurve', ours None
- curve42 shape: Maya 'curveShape42', ours None
- curve42 shape_type: Maya 'nurbsCurve', ours None
- curve43 shape: Maya 'curveShape43', ours None
- curve43 shape_type: Maya 'nurbsCurve', ours None
- curve44 shape: Maya 'curveShape44', ours None
- curve44 shape_type: Maya 'nurbsCurve', ours None
- curve45 shape: Maya 'curveShape45', ours None
- curve45 shape_type: Maya 'nurbsCurve', ours None
- curve46 shape: Maya 'curveShape46', ours None
- curve46 shape_type: Maya 'nurbsCurve', ours None
- curve47 shape: Maya 'curveShape47', ours None
- curve47 shape_type: Maya 'nurbsCurve', ours None
- curve48 shape: Maya 'curveShape48', ours None
- curve48 shape_type: Maya 'nurbsCurve', ours None
- curve49 shape: Maya 'curveShape49', ours None
- curve49 shape_type: Maya 'nurbsCurve', ours None
- curve50 shape: Maya 'curveShape50', ours None
- curve50 shape_type: Maya 'nurbsCurve', ours None
- curve51 shape: Maya 'curveShape51', ours None
- curve51 shape_type: Maya 'nurbsCurve', ours None
- curve52 shape: Maya 'curveShape52', ours None
- curve52 shape_type: Maya 'nurbsCurve', ours None
- curve53 shape: Maya 'curveShape53', ours None
- curve53 shape_type: Maya 'nurbsCurve', ours None
- curve54 shape: Maya 'curveShape54', ours None
- curve54 shape_type: Maya 'nurbsCurve', ours None
- curve55 shape: Maya 'curveShape55', ours None
- curve55 shape_type: Maya 'nurbsCurve', ours None
- curve56 shape: Maya 'curveShape56', ours None
- curve56 shape_type: Maya 'nurbsCurve', ours None
- curve57 shape: Maya 'curveShape57', ours None
- curve57 shape_type: Maya 'nurbsCurve', ours None
- curve58 shape: Maya 'curveShape58', ours None
- curve58 shape_type: Maya 'nurbsCurve', ours None
- curve59 shape: Maya 'curveShape59', ours None
- curve59 shape_type: Maya 'nurbsCurve', ours None
- curve60 shape: Maya 'curveShape60', ours None
- curve60 shape_type: Maya 'nurbsCurve', ours None
- curve61 shape: Maya 'curveShape61', ours None
- curve61 shape_type: Maya 'nurbsCurve', ours None
- curve62 shape: Maya 'curveShape62', ours None
- curve62 shape_type: Maya 'nurbsCurve', ours None
- curve63 shape: Maya 'curveShape63', ours None
- curve63 shape_type: Maya 'nurbsCurve', ours None
- curve64 shape: Maya 'curveShape64', ours None
- curve64 shape_type: Maya 'nurbsCurve', ours None

- note: unverified: the runtime command acts on UI state (displayHairCurves (batch 15's headless runs failed)): record in GUI Maya (gui_record.py)

### 2689_nh16_display_current_position: UNVERIFIED

nHair > Display > Current Position (DisplayCurrentHairCurves) of a hair system.

- unsupported: mel DisplayCurrentHairCurves
- query out_v: Maya (('curveShape1', True), ('curveShape10', True), ('curveShape11', True), ('curveShape12', True), ('curveShape13', True), ('curveShape14', True), ('curveShape15', True), ('curveShape16', True), ('curveShape17', True), ('curveShape18', True), ('curveShape19', True), ('curveShape2', True), ('curveShape20', True), ('curveShape21', True), ('curveShape22', True), ('curveShape23', True), ('curveShape24', True), ('curveShape25', True), ('curveShape26', True), ('curveShape27', True), ('curveShape28', True), ('curveShape29', True), ('curveShape3', True), ('curveShape30', True), ('curveShape31', True), ('curveShape32', True), ('curveShape33', True), ('curveShape34', True), ('curveShape35', True), ('curveShape36', True), ('curveShape37', True), ('curveShape38', True), ('curveShape39', True), ('curveShape4', True), ('curveShape40', True), ('curveShape41', True), ('curveShape42', True), ('curveShape43', True), ('curveShape44', True), ('curveShape45', True), ('curveShape46', True), ('curveShape47', True), ('curveShape48', True), ('curveShape49', True), ('curveShape5', True), ('curveShape50', True), ('curveShape51', True), ('curveShape52', True), ('curveShape53', True), ('curveShape54', True), ('curveShape55', True), ('curveShape56', True), ('curveShape57', True), ('curveShape58', True), ('curveShape59', True), ('curveShape6', True), ('curveShape60', True), ('curveShape61', True), ('curveShape62', True), ('curveShape63', True), ('curveShape64', True), ('curveShape7', True), ('curveShape8', True), ('curveShape9', True)), ours not reached

- note: unverified: the runtime command acts on UI state (displayHairCurves (batch 15's headless runs failed)): record in GUI Maya (gui_record.py)

### 2690_nh16_display_start_position: UNVERIFIED

nHair > Display > Start Position (DisplayHairCurvesStart) of a hair system.

- unsupported: mel DisplayHairCurvesStart
- query out_v: Maya (('curveShape1', True), ('curveShape10', True), ('curveShape11', True), ('curveShape12', True), ('curveShape13', True), ('curveShape14', True), ('curveShape15', True), ('curveShape16', True), ('curveShape17', True), ('curveShape18', True), ('curveShape19', True), ('curveShape2', True), ('curveShape20', True), ('curveShape21', True), ('curveShape22', True), ('curveShape23', True), ('curveShape24', True), ('curveShape25', True), ('curveShape26', True), ('curveShape27', True), ('curveShape28', True), ('curveShape29', True), ('curveShape3', True), ('curveShape30', True), ('curveShape31', True), ('curveShape32', True), ('curveShape33', True), ('curveShape34', True), ('curveShape35', True), ('curveShape36', True), ('curveShape37', True), ('curveShape38', True), ('curveShape39', True), ('curveShape4', True), ('curveShape40', True), ('curveShape41', True), ('curveShape42', True), ('curveShape43', True), ('curveShape44', True), ('curveShape45', True), ('curveShape46', True), ('curveShape47', True), ('curveShape48', True), ('curveShape49', True), ('curveShape5', True), ('curveShape50', True), ('curveShape51', True), ('curveShape52', True), ('curveShape53', True), ('curveShape54', True), ('curveShape55', True), ('curveShape56', True), ('curveShape57', True), ('curveShape58', True), ('curveShape59', True), ('curveShape6', True), ('curveShape60', True), ('curveShape61', True), ('curveShape62', True), ('curveShape63', True), ('curveShape64', True), ('curveShape7', True), ('curveShape8', True), ('curveShape9', True)), ours not reached
- curve1 shape: Maya 'curveShape1', ours None
- curve1 shape_type: Maya 'nurbsCurve', ours None
- curve2 shape: Maya 'curveShape2', ours None
- curve2 shape_type: Maya 'nurbsCurve', ours None
- curve3 shape: Maya 'curveShape3', ours None
- curve3 shape_type: Maya 'nurbsCurve', ours None
- curve4 shape: Maya 'curveShape4', ours None
- curve4 shape_type: Maya 'nurbsCurve', ours None
- curve5 shape: Maya 'curveShape5', ours None
- curve5 shape_type: Maya 'nurbsCurve', ours None
- curve6 shape: Maya 'curveShape6', ours None
- curve6 shape_type: Maya 'nurbsCurve', ours None
- curve7 shape: Maya 'curveShape7', ours None
- curve7 shape_type: Maya 'nurbsCurve', ours None
- curve8 shape: Maya 'curveShape8', ours None
- curve8 shape_type: Maya 'nurbsCurve', ours None
- curve9 shape: Maya 'curveShape9', ours None
- curve9 shape_type: Maya 'nurbsCurve', ours None
- curve10 shape: Maya 'curveShape10', ours None
- curve10 shape_type: Maya 'nurbsCurve', ours None
- curve11 shape: Maya 'curveShape11', ours None
- curve11 shape_type: Maya 'nurbsCurve', ours None
- curve12 shape: Maya 'curveShape12', ours None
- curve12 shape_type: Maya 'nurbsCurve', ours None
- curve13 shape: Maya 'curveShape13', ours None
- curve13 shape_type: Maya 'nurbsCurve', ours None
- curve14 shape: Maya 'curveShape14', ours None
- curve14 shape_type: Maya 'nurbsCurve', ours None
- curve15 shape: Maya 'curveShape15', ours None
- curve15 shape_type: Maya 'nurbsCurve', ours None
- curve16 shape: Maya 'curveShape16', ours None
- curve16 shape_type: Maya 'nurbsCurve', ours None
- curve17 shape: Maya 'curveShape17', ours None
- curve17 shape_type: Maya 'nurbsCurve', ours None
- curve18 shape: Maya 'curveShape18', ours None
- curve18 shape_type: Maya 'nurbsCurve', ours None
- curve19 shape: Maya 'curveShape19', ours None
- curve19 shape_type: Maya 'nurbsCurve', ours None
- curve20 shape: Maya 'curveShape20', ours None
- curve20 shape_type: Maya 'nurbsCurve', ours None
- curve21 shape: Maya 'curveShape21', ours None
- curve21 shape_type: Maya 'nurbsCurve', ours None
- curve22 shape: Maya 'curveShape22', ours None
- curve22 shape_type: Maya 'nurbsCurve', ours None
- curve23 shape: Maya 'curveShape23', ours None
- curve23 shape_type: Maya 'nurbsCurve', ours None
- curve24 shape: Maya 'curveShape24', ours None
- curve24 shape_type: Maya 'nurbsCurve', ours None
- curve25 shape: Maya 'curveShape25', ours None
- curve25 shape_type: Maya 'nurbsCurve', ours None
- curve26 shape: Maya 'curveShape26', ours None
- curve26 shape_type: Maya 'nurbsCurve', ours None
- curve27 shape: Maya 'curveShape27', ours None
- curve27 shape_type: Maya 'nurbsCurve', ours None
- curve28 shape: Maya 'curveShape28', ours None
- curve28 shape_type: Maya 'nurbsCurve', ours None
- curve29 shape: Maya 'curveShape29', ours None
- curve29 shape_type: Maya 'nurbsCurve', ours None
- curve30 shape: Maya 'curveShape30', ours None
- curve30 shape_type: Maya 'nurbsCurve', ours None
- curve31 shape: Maya 'curveShape31', ours None
- curve31 shape_type: Maya 'nurbsCurve', ours None
- curve32 shape: Maya 'curveShape32', ours None
- curve32 shape_type: Maya 'nurbsCurve', ours None
- curve33 shape: Maya 'curveShape33', ours None
- curve33 shape_type: Maya 'nurbsCurve', ours None
- curve34 shape: Maya 'curveShape34', ours None
- curve34 shape_type: Maya 'nurbsCurve', ours None
- curve35 shape: Maya 'curveShape35', ours None
- curve35 shape_type: Maya 'nurbsCurve', ours None
- curve36 shape: Maya 'curveShape36', ours None
- curve36 shape_type: Maya 'nurbsCurve', ours None
- curve37 shape: Maya 'curveShape37', ours None
- curve37 shape_type: Maya 'nurbsCurve', ours None
- curve38 shape: Maya 'curveShape38', ours None
- curve38 shape_type: Maya 'nurbsCurve', ours None
- curve39 shape: Maya 'curveShape39', ours None
- curve39 shape_type: Maya 'nurbsCurve', ours None
- curve40 shape: Maya 'curveShape40', ours None
- curve40 shape_type: Maya 'nurbsCurve', ours None
- curve41 shape: Maya 'curveShape41', ours None
- curve41 shape_type: Maya 'nurbsCurve', ours None
- curve42 shape: Maya 'curveShape42', ours None
- curve42 shape_type: Maya 'nurbsCurve', ours None
- curve43 shape: Maya 'curveShape43', ours None
- curve43 shape_type: Maya 'nurbsCurve', ours None
- curve44 shape: Maya 'curveShape44', ours None
- curve44 shape_type: Maya 'nurbsCurve', ours None
- curve45 shape: Maya 'curveShape45', ours None
- curve45 shape_type: Maya 'nurbsCurve', ours None
- curve46 shape: Maya 'curveShape46', ours None
- curve46 shape_type: Maya 'nurbsCurve', ours None
- curve47 shape: Maya 'curveShape47', ours None
- curve47 shape_type: Maya 'nurbsCurve', ours None
- curve48 shape: Maya 'curveShape48', ours None
- curve48 shape_type: Maya 'nurbsCurve', ours None
- curve49 shape: Maya 'curveShape49', ours None
- curve49 shape_type: Maya 'nurbsCurve', ours None
- curve50 shape: Maya 'curveShape50', ours None
- curve50 shape_type: Maya 'nurbsCurve', ours None
- curve51 shape: Maya 'curveShape51', ours None
- curve51 shape_type: Maya 'nurbsCurve', ours None
- curve52 shape: Maya 'curveShape52', ours None
- curve52 shape_type: Maya 'nurbsCurve', ours None
- curve53 shape: Maya 'curveShape53', ours None
- curve53 shape_type: Maya 'nurbsCurve', ours None
- curve54 shape: Maya 'curveShape54', ours None
- curve54 shape_type: Maya 'nurbsCurve', ours None
- curve55 shape: Maya 'curveShape55', ours None
- curve55 shape_type: Maya 'nurbsCurve', ours None
- curve56 shape: Maya 'curveShape56', ours None
- curve56 shape_type: Maya 'nurbsCurve', ours None
- curve57 shape: Maya 'curveShape57', ours None
- curve57 shape_type: Maya 'nurbsCurve', ours None
- curve58 shape: Maya 'curveShape58', ours None
- curve58 shape_type: Maya 'nurbsCurve', ours None
- curve59 shape: Maya 'curveShape59', ours None
- curve59 shape_type: Maya 'nurbsCurve', ours None
- curve60 shape: Maya 'curveShape60', ours None
- curve60 shape_type: Maya 'nurbsCurve', ours None
- curve61 shape: Maya 'curveShape61', ours None
- curve61 shape_type: Maya 'nurbsCurve', ours None
- curve62 shape: Maya 'curveShape62', ours None
- curve62 shape_type: Maya 'nurbsCurve', ours None
- curve63 shape: Maya 'curveShape63', ours None
- curve63 shape_type: Maya 'nurbsCurve', ours None
- curve64 shape: Maya 'curveShape64', ours None
- curve64 shape_type: Maya 'nurbsCurve', ours None
- pfxHair1 shape: Maya None, ours 'pfxHairShape1'
- pfxHair1 shape_type: Maya None, ours 'pfxHair'

- note: unverified: the runtime command acts on UI state (displayHairCurves (batch 15's headless runs failed)): record in GUI Maya (gui_record.py)

### 2691_nh16_display_rest_position: UNVERIFIED

nHair > Display > Rest Position (DisplayHairCurvesRestPosition) of a hair system.

- unsupported: mel DisplayHairCurvesRestPosition
- query out_v: Maya (('curveShape1', True), ('curveShape10', True), ('curveShape11', True), ('curveShape12', True), ('curveShape13', True), ('curveShape14', True), ('curveShape15', True), ('curveShape16', True), ('curveShape17', True), ('curveShape18', True), ('curveShape19', True), ('curveShape2', True), ('curveShape20', True), ('curveShape21', True), ('curveShape22', True), ('curveShape23', True), ('curveShape24', True), ('curveShape25', True), ('curveShape26', True), ('curveShape27', True), ('curveShape28', True), ('curveShape29', True), ('curveShape3', True), ('curveShape30', True), ('curveShape31', True), ('curveShape32', True), ('curveShape33', True), ('curveShape34', True), ('curveShape35', True), ('curveShape36', True), ('curveShape37', True), ('curveShape38', True), ('curveShape39', True), ('curveShape4', True), ('curveShape40', True), ('curveShape41', True), ('curveShape42', True), ('curveShape43', True), ('curveShape44', True), ('curveShape45', True), ('curveShape46', True), ('curveShape47', True), ('curveShape48', True), ('curveShape49', True), ('curveShape5', True), ('curveShape50', True), ('curveShape51', True), ('curveShape52', True), ('curveShape53', True), ('curveShape54', True), ('curveShape55', True), ('curveShape56', True), ('curveShape57', True), ('curveShape58', True), ('curveShape59', True), ('curveShape6', True), ('curveShape60', True), ('curveShape61', True), ('curveShape62', True), ('curveShape63', True), ('curveShape64', True), ('curveShape7', True), ('curveShape8', True), ('curveShape9', True)), ours not reached
- pfxHair1 shape: Maya None, ours 'pfxHairShape1'
- pfxHair1 shape_type: Maya None, ours 'pfxHair'

- note: unverified: the runtime command acts on UI state (displayHairCurves (batch 15's headless runs failed)): record in GUI Maya (gui_record.py)

### 2692_nh16_display_current_and_start: UNVERIFIED

nHair > Display > Current and Start (DisplayHairCurvesCurrentAndStart) of a hair system.

- unsupported: mel DisplayHairCurvesCurrentAndStart
- query out_v: Maya (('curveShape1', True), ('curveShape10', True), ('curveShape11', True), ('curveShape12', True), ('curveShape13', True), ('curveShape14', True), ('curveShape15', True), ('curveShape16', True), ('curveShape17', True), ('curveShape18', True), ('curveShape19', True), ('curveShape2', True), ('curveShape20', True), ('curveShape21', True), ('curveShape22', True), ('curveShape23', True), ('curveShape24', True), ('curveShape25', True), ('curveShape26', True), ('curveShape27', True), ('curveShape28', True), ('curveShape29', True), ('curveShape3', True), ('curveShape30', True), ('curveShape31', True), ('curveShape32', True), ('curveShape33', True), ('curveShape34', True), ('curveShape35', True), ('curveShape36', True), ('curveShape37', True), ('curveShape38', True), ('curveShape39', True), ('curveShape4', True), ('curveShape40', True), ('curveShape41', True), ('curveShape42', True), ('curveShape43', True), ('curveShape44', True), ('curveShape45', True), ('curveShape46', True), ('curveShape47', True), ('curveShape48', True), ('curveShape49', True), ('curveShape5', True), ('curveShape50', True), ('curveShape51', True), ('curveShape52', True), ('curveShape53', True), ('curveShape54', True), ('curveShape55', True), ('curveShape56', True), ('curveShape57', True), ('curveShape58', True), ('curveShape59', True), ('curveShape6', True), ('curveShape60', True), ('curveShape61', True), ('curveShape62', True), ('curveShape63', True), ('curveShape64', True), ('curveShape7', True), ('curveShape8', True), ('curveShape9', True)), ours not reached
- curve1 shape: Maya 'curveShape1', ours None
- curve1 shape_type: Maya 'nurbsCurve', ours None
- curve2 shape: Maya 'curveShape2', ours None
- curve2 shape_type: Maya 'nurbsCurve', ours None
- curve3 shape: Maya 'curveShape3', ours None
- curve3 shape_type: Maya 'nurbsCurve', ours None
- curve4 shape: Maya 'curveShape4', ours None
- curve4 shape_type: Maya 'nurbsCurve', ours None
- curve5 shape: Maya 'curveShape5', ours None
- curve5 shape_type: Maya 'nurbsCurve', ours None
- curve6 shape: Maya 'curveShape6', ours None
- curve6 shape_type: Maya 'nurbsCurve', ours None
- curve7 shape: Maya 'curveShape7', ours None
- curve7 shape_type: Maya 'nurbsCurve', ours None
- curve8 shape: Maya 'curveShape8', ours None
- curve8 shape_type: Maya 'nurbsCurve', ours None
- curve9 shape: Maya 'curveShape9', ours None
- curve9 shape_type: Maya 'nurbsCurve', ours None
- curve10 shape: Maya 'curveShape10', ours None
- curve10 shape_type: Maya 'nurbsCurve', ours None
- curve11 shape: Maya 'curveShape11', ours None
- curve11 shape_type: Maya 'nurbsCurve', ours None
- curve12 shape: Maya 'curveShape12', ours None
- curve12 shape_type: Maya 'nurbsCurve', ours None
- curve13 shape: Maya 'curveShape13', ours None
- curve13 shape_type: Maya 'nurbsCurve', ours None
- curve14 shape: Maya 'curveShape14', ours None
- curve14 shape_type: Maya 'nurbsCurve', ours None
- curve15 shape: Maya 'curveShape15', ours None
- curve15 shape_type: Maya 'nurbsCurve', ours None
- curve16 shape: Maya 'curveShape16', ours None
- curve16 shape_type: Maya 'nurbsCurve', ours None
- curve17 shape: Maya 'curveShape17', ours None
- curve17 shape_type: Maya 'nurbsCurve', ours None
- curve18 shape: Maya 'curveShape18', ours None
- curve18 shape_type: Maya 'nurbsCurve', ours None
- curve19 shape: Maya 'curveShape19', ours None
- curve19 shape_type: Maya 'nurbsCurve', ours None
- curve20 shape: Maya 'curveShape20', ours None
- curve20 shape_type: Maya 'nurbsCurve', ours None
- curve21 shape: Maya 'curveShape21', ours None
- curve21 shape_type: Maya 'nurbsCurve', ours None
- curve22 shape: Maya 'curveShape22', ours None
- curve22 shape_type: Maya 'nurbsCurve', ours None
- curve23 shape: Maya 'curveShape23', ours None
- curve23 shape_type: Maya 'nurbsCurve', ours None
- curve24 shape: Maya 'curveShape24', ours None
- curve24 shape_type: Maya 'nurbsCurve', ours None
- curve25 shape: Maya 'curveShape25', ours None
- curve25 shape_type: Maya 'nurbsCurve', ours None
- curve26 shape: Maya 'curveShape26', ours None
- curve26 shape_type: Maya 'nurbsCurve', ours None
- curve27 shape: Maya 'curveShape27', ours None
- curve27 shape_type: Maya 'nurbsCurve', ours None
- curve28 shape: Maya 'curveShape28', ours None
- curve28 shape_type: Maya 'nurbsCurve', ours None
- curve29 shape: Maya 'curveShape29', ours None
- curve29 shape_type: Maya 'nurbsCurve', ours None
- curve30 shape: Maya 'curveShape30', ours None
- curve30 shape_type: Maya 'nurbsCurve', ours None
- curve31 shape: Maya 'curveShape31', ours None
- curve31 shape_type: Maya 'nurbsCurve', ours None
- curve32 shape: Maya 'curveShape32', ours None
- curve32 shape_type: Maya 'nurbsCurve', ours None
- curve33 shape: Maya 'curveShape33', ours None
- curve33 shape_type: Maya 'nurbsCurve', ours None
- curve34 shape: Maya 'curveShape34', ours None
- curve34 shape_type: Maya 'nurbsCurve', ours None
- curve35 shape: Maya 'curveShape35', ours None
- curve35 shape_type: Maya 'nurbsCurve', ours None
- curve36 shape: Maya 'curveShape36', ours None
- curve36 shape_type: Maya 'nurbsCurve', ours None
- curve37 shape: Maya 'curveShape37', ours None
- curve37 shape_type: Maya 'nurbsCurve', ours None
- curve38 shape: Maya 'curveShape38', ours None
- curve38 shape_type: Maya 'nurbsCurve', ours None
- curve39 shape: Maya 'curveShape39', ours None
- curve39 shape_type: Maya 'nurbsCurve', ours None
- curve40 shape: Maya 'curveShape40', ours None
- curve40 shape_type: Maya 'nurbsCurve', ours None
- curve41 shape: Maya 'curveShape41', ours None
- curve41 shape_type: Maya 'nurbsCurve', ours None
- curve42 shape: Maya 'curveShape42', ours None
- curve42 shape_type: Maya 'nurbsCurve', ours None
- curve43 shape: Maya 'curveShape43', ours None
- curve43 shape_type: Maya 'nurbsCurve', ours None
- curve44 shape: Maya 'curveShape44', ours None
- curve44 shape_type: Maya 'nurbsCurve', ours None
- curve45 shape: Maya 'curveShape45', ours None
- curve45 shape_type: Maya 'nurbsCurve', ours None
- curve46 shape: Maya 'curveShape46', ours None
- curve46 shape_type: Maya 'nurbsCurve', ours None
- curve47 shape: Maya 'curveShape47', ours None
- curve47 shape_type: Maya 'nurbsCurve', ours None
- curve48 shape: Maya 'curveShape48', ours None
- curve48 shape_type: Maya 'nurbsCurve', ours None
- curve49 shape: Maya 'curveShape49', ours None
- curve49 shape_type: Maya 'nurbsCurve', ours None
- curve50 shape: Maya 'curveShape50', ours None
- curve50 shape_type: Maya 'nurbsCurve', ours None
- curve51 shape: Maya 'curveShape51', ours None
- curve51 shape_type: Maya 'nurbsCurve', ours None
- curve52 shape: Maya 'curveShape52', ours None
- curve52 shape_type: Maya 'nurbsCurve', ours None
- curve53 shape: Maya 'curveShape53', ours None
- curve53 shape_type: Maya 'nurbsCurve', ours None
- curve54 shape: Maya 'curveShape54', ours None
- curve54 shape_type: Maya 'nurbsCurve', ours None
- curve55 shape: Maya 'curveShape55', ours None
- curve55 shape_type: Maya 'nurbsCurve', ours None
- curve56 shape: Maya 'curveShape56', ours None
- curve56 shape_type: Maya 'nurbsCurve', ours None
- curve57 shape: Maya 'curveShape57', ours None
- curve57 shape_type: Maya 'nurbsCurve', ours None
- curve58 shape: Maya 'curveShape58', ours None
- curve58 shape_type: Maya 'nurbsCurve', ours None
- curve59 shape: Maya 'curveShape59', ours None
- curve59 shape_type: Maya 'nurbsCurve', ours None
- curve60 shape: Maya 'curveShape60', ours None
- curve60 shape_type: Maya 'nurbsCurve', ours None
- curve61 shape: Maya 'curveShape61', ours None
- curve61 shape_type: Maya 'nurbsCurve', ours None
- curve62 shape: Maya 'curveShape62', ours None
- curve62 shape_type: Maya 'nurbsCurve', ours None
- curve63 shape: Maya 'curveShape63', ours None
- curve63 shape_type: Maya 'nurbsCurve', ours None
- curve64 shape: Maya 'curveShape64', ours None
- curve64 shape_type: Maya 'nurbsCurve', ours None

- note: unverified: the runtime command acts on UI state (displayHairCurves (batch 15's headless runs failed)): record in GUI Maya (gui_record.py)

### 2693_nh16_display_current_and_rest: UNVERIFIED

nHair > Display > Current and Rest (DisplayHairCurvesCurrentAndRest) of a hair system.

- unsupported: mel DisplayHairCurvesCurrentAndRest
- query out_v: Maya (('curveShape1', True), ('curveShape10', True), ('curveShape11', True), ('curveShape12', True), ('curveShape13', True), ('curveShape14', True), ('curveShape15', True), ('curveShape16', True), ('curveShape17', True), ('curveShape18', True), ('curveShape19', True), ('curveShape2', True), ('curveShape20', True), ('curveShape21', True), ('curveShape22', True), ('curveShape23', True), ('curveShape24', True), ('curveShape25', True), ('curveShape26', True), ('curveShape27', True), ('curveShape28', True), ('curveShape29', True), ('curveShape3', True), ('curveShape30', True), ('curveShape31', True), ('curveShape32', True), ('curveShape33', True), ('curveShape34', True), ('curveShape35', True), ('curveShape36', True), ('curveShape37', True), ('curveShape38', True), ('curveShape39', True), ('curveShape4', True), ('curveShape40', True), ('curveShape41', True), ('curveShape42', True), ('curveShape43', True), ('curveShape44', True), ('curveShape45', True), ('curveShape46', True), ('curveShape47', True), ('curveShape48', True), ('curveShape49', True), ('curveShape5', True), ('curveShape50', True), ('curveShape51', True), ('curveShape52', True), ('curveShape53', True), ('curveShape54', True), ('curveShape55', True), ('curveShape56', True), ('curveShape57', True), ('curveShape58', True), ('curveShape59', True), ('curveShape6', True), ('curveShape60', True), ('curveShape61', True), ('curveShape62', True), ('curveShape63', True), ('curveShape64', True), ('curveShape7', True), ('curveShape8', True), ('curveShape9', True)), ours not reached

- note: unverified: the runtime command acts on UI state (displayHairCurves (batch 15's headless runs failed)): record in GUI Maya (gui_record.py)

### 2694_nh_make_curves_dynamic: FAIL

nHair > Make Selected Curves Dynamic (MakeCurvesDynamic, default options) of a selected curve.

- unsupported: mel MakeCurvesDynamic
- query out_f: Maya 1, ours not reached
- query out_hs: Maya ('hairSystemShape1'), ours not reached
- query out_t: Maya ('curve1', 'follicle1', 'hairSystem1', 'hairSystem1Follicles', 'hairSystem1OutputCurves', 'nucleus1', 'strand'), ours not reached
- transforms missing in ours: curve1, follicle1, hairSystem1, hairSystem1Follicles, hairSystem1OutputCurves, nucleus1
- strand parent: Maya 'follicle1', ours None
- selection: Maya ['hairSystem1'], ours ['strand']

### 2695_nh_add_output_curves: FAIL

nHair > Add Output Curves to Hair (AddCurvesToHairSystem) of a selected hair system.

- unsupported: mel AddCurvesToHairSystem
- query out_nc: Maya 128, ours not reached
- query out_t: Maya ('curve1', 'curve10', 'curve100', 'curve101', 'curve102', 'curve103', 'curve104', 'curve105', 'curve106', 'curve107', 'curve108', 'curve109', 'curve11', 'curve110', 'curve111', 'curve112', 'curve113', 'curve114', 'curve115', 'curve116', 'curve117', 'curve118', 'curve119', 'curve12', 'curve120', 'curve121', 'curve122', 'curve123', 'curve124', 'curve125', 'curve126', 'curve127', 'curve128', 'curve13', 'curve14', 'curve15', 'curve16', 'curve17', 'curve18', 'curve19', 'curve2', 'curve20', 'curve21', 'curve22', 'curve23', 'curve24', 'curve25', 'curve26', 'curve27', 'curve28', 'curve29', 'curve3', 'curve30', 'curve31', 'curve32', 'curve33', 'curve34', 'curve35', 'curve36', 'curve37', 'curve38', 'curve39', 'curve4', 'curve40', 'curve41', 'curve42', 'curve43', 'curve44', 'curve45', 'curve46', 'curve47', 'curve48', 'curve49', 'curve5', 'curve50', 'curve51', 'curve52', 'curve53', 'curve54', 'curve55', 'curve56', 'curve57', 'curve58', 'curve59', 'curve6', 'curve60', 'curve61', 'curve62', 'curve63', 'curve64', 'curve65', 'curve66', 'curve67', 'curve68', 'curve69', 'curve7', 'curve70', 'curve71', 'curve72', 'curve73', 'curve74', 'curve75', 'curve76', 'curve77', 'curve78', 'curve79', 'curve8', 'curve80', 'curve81', 'curve82', 'curve83', 'curve84', 'curve85', 'curve86', 'curve87', 'curve88', 'curve89', 'curve9', 'curve90', 'curve91', 'curve92', 'curve93', 'curve94', 'curve95', 'curve96', 'curve97', 'curve98', 'curve99', 'hairSystem1', 'hairSystem1Follicles', 'hairSystem1OutputCurves', 'nucleus1', 'pfxHair1', 'scalp', 'scalpFollicle1906', 'scalpFollicle1919', 'scalpFollicle1931', 'scalpFollicle1943', 'scalpFollicle1956', 'scalpFollicle1968', 'scalpFollicle1980', 'scalpFollicle1993', 'scalpFollicle3106', 'scalpFollicle3119', 'scalpFollicle3131', 'scalpFollicle3143', 'scalpFollicle3156', 'scalpFollicle3168', 'scalpFollicle3180', 'scalpFollicle3193', 'scalpFollicle4306', 'scalpFollicle4319', 'scalpFollicle4331', 'scalpFollicle4343', 'scalpFollicle4356', 'scalpFollicle4368', 'scalpFollicle4380', 'scalpFollicle4393', 'scalpFollicle5606', 'scalpFollicle5619', 'scalpFollicle5631', 'scalpFollicle5643', 'scalpFollicle5656', 'scalpFollicle5668', 'scalpFollicle5680', 'scalpFollicle5693', 'scalpFollicle606', 'scalpFollicle619', 'scalpFollicle631', 'scalpFollicle643', 'scalpFollicle656', 'scalpFollicle668', 'scalpFollicle680', 'scalpFollicle6806', 'scalpFollicle6819', 'scalpFollicle6831', 'scalpFollicle6843', 'scalpFollicle6856', 'scalpFollicle6868', 'scalpFollicle6880', 'scalpFollicle6893', 'scalpFollicle693', 'scalpFollicle8006', 'scalpFollicle8019', 'scalpFollicle8031', 'scalpFollicle8043', 'scalpFollicle8056', 'scalpFollicle8068', 'scalpFollicle8080', 'scalpFollicle8093', 'scalpFollicle9306', 'scalpFollicle9319', 'scalpFollicle9331', 'scalpFollicle9343', 'scalpFollicle9356', 'scalpFollicle9368', 'scalpFollicle9380', 'scalpFollicle9393'), ours not reached
- transforms missing in ours: curve65, curve66, curve67, curve68, curve69, curve70, curve71, curve72, curve73, curve74, curve75, curve76, curve77, curve78, curve79, curve80, curve81, curve82, curve83, curve84, curve85, curve86, curve87, curve88, curve89, curve90, curve91, curve92, curve93, curve94, curve95, curve96, curve97, curve98, curve99, curve100, curve101, curve102, curve103, curve104, curve105, curve106, curve107, curve108, curve109, curve110, curve111, curve112, curve113, curve114, curve115, curve116, curve117, curve118, curve119, curve120, curve121, curve122, curve123, curve124, curve125, curve126, curve127, curve128, hairSystem1OutputCurves
- selection: Maya ['curve128'], ours ['hairSystem1']

### 2696_nh_new_hair_system: FAIL

nHair > Assign Hair System > New Hair System (assignHairSystem "") of selected follicles.

- unsupported: mel assignHairSystem
- query out_c: Maya ('hairSystem1', 'hairSystemShape1copy'), ours not reached
- query out_hs: Maya ('hairSystemShape1', 'hairSystemShape1copyShape'), ours not reached
- transforms missing in ours: hairSystemShape1copy, hairSystemShape1copyFollicles, hairSystemShape1copyOutputCurves, pfxHair2
- scalpFollicle606 parent: Maya 'hairSystemShape1copyFollicles', ours 'hairSystem1Follicles'
- scalpFollicle619 parent: Maya 'hairSystemShape1copyFollicles', ours 'hairSystem1Follicles'

### 2697_nh_transplant_hair: FAIL

nHair > Transplant Hair (TransplantHair, default options): the hair system, then a new surface.

- unsupported: mel TransplantHair
- query out_f: Maya 64, ours not reached
- query out_par: Maya ('scalp2Shape'), ours not reached
- transforms missing in ours: scalp2Follicle6, scalp2Follicle19, scalp2Follicle31, scalp2Follicle43, scalp2Follicle56, scalp2Follicle68, scalp2Follicle80, scalp2Follicle93, scalp2Follicle94, scalp2Follicle95, scalp2Follicle96, scalp2Follicle97, scalp2Follicle98, scalp2Follicle99, scalp2Follicle100, scalp2Follicle101, scalp2Follicle102, scalp2Follicle103, scalp2Follicle104, scalp2Follicle105, scalp2Follicle106, scalp2Follicle107, scalp2Follicle108, scalp2Follicle109, scalp2Follicle110, scalp2Follicle111, scalp2Follicle112, scalp2Follicle113, scalp2Follicle114, scalp2Follicle115, scalp2Follicle116, scalp2Follicle117, scalp2Follicle118, scalp2Follicle119, scalp2Follicle120, scalp2Follicle121, scalp2Follicle122, scalp2Follicle123, scalp2Follicle124, scalp2Follicle125, scalp2Follicle126, scalp2Follicle127, scalp2Follicle128, scalp2Follicle129, scalp2Follicle130, scalp2Follicle131, scalp2Follicle132, scalp2Follicle133, scalp2Follicle134, scalp2Follicle135, scalp2Follicle136, scalp2Follicle137, scalp2Follicle138, scalp2Follicle139, scalp2Follicle140, scalp2Follicle141, scalp2Follicle142, scalp2Follicle143, scalp2Follicle144, scalp2Follicle145, scalp2Follicle146, scalp2Follicle147, scalp2Follicle148, scalp2Follicle149
- transforms only in ours: scalpFollicle606, scalpFollicle619, scalpFollicle631, scalpFollicle643, scalpFollicle656, scalpFollicle668, scalpFollicle680, scalpFollicle693, scalpFollicle1906, scalpFollicle1919, scalpFollicle1931, scalpFollicle1943, scalpFollicle1956, scalpFollicle1968, scalpFollicle1980, scalpFollicle1993, scalpFollicle3106, scalpFollicle3119, scalpFollicle3131, scalpFollicle3143, scalpFollicle3156, scalpFollicle3168, scalpFollicle3180, scalpFollicle3193, scalpFollicle4306, scalpFollicle4319, scalpFollicle4331, scalpFollicle4343, scalpFollicle4356, scalpFollicle4368, scalpFollicle4380, scalpFollicle4393, scalpFollicle5606, scalpFollicle5619, scalpFollicle5631, scalpFollicle5643, scalpFollicle5656, scalpFollicle5668, scalpFollicle5680, scalpFollicle5693, scalpFollicle6806, scalpFollicle6819, scalpFollicle6831, scalpFollicle6843, scalpFollicle6856, scalpFollicle6868, scalpFollicle6880, scalpFollicle6893, scalpFollicle8006, scalpFollicle8019, scalpFollicle8031, scalpFollicle8043, scalpFollicle8056, scalpFollicle8068, scalpFollicle8080, scalpFollicle8093, scalpFollicle9306, scalpFollicle9319, scalpFollicle9331, scalpFollicle9343, scalpFollicle9356, scalpFollicle9368, scalpFollicle9380, scalpFollicle9393
- curve1 parent: Maya 'scalp2Follicle6', ours 'scalpFollicle606'
- curve1 rotate_pivot_wsX: Maya 2, ours -0.875
- curve1 world position: Maya (2, -1.943e-16, 0.875), ours (-0.875, -6.606e-08, 0.875)
- curve2 parent: Maya 'scalp2Follicle19', ours 'scalpFollicle619'
- curve2 rotate_pivot_wsX: Maya 2, ours -0.875
- curve2 world position: Maya (2, -1.388e-16, 0.625), ours (-0.875, -4.719e-08, 0.625)
- curve3 parent: Maya 'scalp2Follicle31', ours 'scalpFollicle631'
- curve3 rotate_pivot_wsX: Maya 2, ours -0.875
- curve3 world position: Maya (2, -8.327e-17, 0.375), ours (-0.875, -2.831e-08, 0.375)
- curve4 parent: Maya 'scalp2Follicle43', ours 'scalpFollicle643'
- curve4 rotate_pivot_wsX: Maya 2, ours -0.875
- curve4 world position: Maya (2, -2.776e-17, 0.125), ours (-0.875, -9.437e-09, 0.125)
- curve5 parent: Maya 'scalp2Follicle56', ours 'scalpFollicle656'
- curve5 rotate_pivot_wsX: Maya 2, ours -0.875
- curve5 world position: Maya (2, 2.776e-17, -0.125), ours (-0.875, 9.437e-09, -0.125)
- curve6 parent: Maya 'scalp2Follicle68', ours 'scalpFollicle668'
- curve6 rotate_pivot_wsX: Maya 2, ours -0.875
- curve6 world position: Maya (2, 8.327e-17, -0.375), ours (-0.875, 2.831e-08, -0.375)
- curve7 parent: Maya 'scalp2Follicle80', ours 'scalpFollicle680'
- curve7 rotate_pivot_wsX: Maya 2, ours -0.875
- curve7 world position: Maya (2, 1.388e-16, -0.625), ours (-0.875, 4.719e-08, -0.625)
- curve8 parent: Maya 'scalp2Follicle93', ours 'scalpFollicle693'
- curve8 rotate_pivot_wsX: Maya 2, ours -0.875
- curve8 world position: Maya (2, 1.943e-16, -0.875), ours (-0.875, 6.606e-08, -0.875)
- curve9 parent: Maya 'scalp2Follicle94', ours 'scalpFollicle1906'
- curve9 rotate_pivot_wsX: Maya 2, ours -0.625
- curve9 world position: Maya (2, -1.943e-16, 0.875), ours (-0.625, -6.606e-08, 0.875)
- curve10 parent: Maya 'scalp2Follicle95', ours 'scalpFollicle1919'
- curve10 rotate_pivot_wsX: Maya 2, ours -0.625
- curve10 world position: Maya (2, -1.388e-16, 0.625), ours (-0.625, -4.719e-08, 0.625)
- curve11 parent: Maya 'scalp2Follicle96', ours 'scalpFollicle1931'
- curve11 rotate_pivot_wsX: Maya 2, ours -0.625
- curve11 world position: Maya (2, -8.327e-17, 0.375), ours (-0.625, -2.831e-08, 0.375)
- curve12 parent: Maya 'scalp2Follicle97', ours 'scalpFollicle1943'
- curve12 rotate_pivot_wsX: Maya 2, ours -0.625
- curve12 world position: Maya (2, -2.776e-17, 0.125), ours (-0.625, -9.437e-09, 0.125)
- curve13 parent: Maya 'scalp2Follicle98', ours 'scalpFollicle1956'
- curve13 rotate_pivot_wsX: Maya 2, ours -0.625
- curve13 world position: Maya (2, 2.776e-17, -0.125), ours (-0.625, 9.437e-09, -0.125)
- curve14 parent: Maya 'scalp2Follicle99', ours 'scalpFollicle1968'
- curve14 rotate_pivot_wsX: Maya 2, ours -0.625
- curve14 world position: Maya (2, 8.327e-17, -0.375), ours (-0.625, 2.831e-08, -0.375)
- curve15 parent: Maya 'scalp2Follicle100', ours 'scalpFollicle1980'
- curve15 rotate_pivot_wsX: Maya 2, ours -0.625
- curve15 world position: Maya (2, 1.388e-16, -0.625), ours (-0.625, 4.719e-08, -0.625)
- curve16 parent: Maya 'scalp2Follicle101', ours 'scalpFollicle1993'
- curve16 rotate_pivot_wsX: Maya 2, ours -0.625
- curve16 world position: Maya (2, 1.943e-16, -0.875), ours (-0.625, 6.606e-08, -0.875)
- curve17 parent: Maya 'scalp2Follicle102', ours 'scalpFollicle3106'
- curve17 rotate_pivot_wsX: Maya 2, ours -0.375
- curve17 world position: Maya (2, -1.943e-16, 0.875), ours (-0.375, -6.606e-08, 0.875)
- curve18 parent: Maya 'scalp2Follicle103', ours 'scalpFollicle3119'
- curve18 rotate_pivot_wsX: Maya 2, ours -0.375
- curve18 world position: Maya (2, -1.388e-16, 0.625), ours (-0.375, -4.719e-08, 0.625)
- curve19 parent: Maya 'scalp2Follicle104', ours 'scalpFollicle3131'
- curve19 rotate_pivot_wsX: Maya 2, ours -0.375
- curve19 world position: Maya (2, -8.327e-17, 0.375), ours (-0.375, -2.831e-08, 0.375)
- curve20 parent: Maya 'scalp2Follicle105', ours 'scalpFollicle3143'
- curve20 rotate_pivot_wsX: Maya 2, ours -0.375
- curve20 world position: Maya (2, -2.776e-17, 0.125), ours (-0.375, -9.437e-09, 0.125)
- curve21 parent: Maya 'scalp2Follicle106', ours 'scalpFollicle3156'
- curve21 rotate_pivot_wsX: Maya 2, ours -0.375
- curve21 world position: Maya (2, 2.776e-17, -0.125), ours (-0.375, 9.437e-09, -0.125)
- curve22 parent: Maya 'scalp2Follicle107', ours 'scalpFollicle3168'
- curve22 rotate_pivot_wsX: Maya 2, ours -0.375
- curve22 world position: Maya (2, 8.327e-17, -0.375), ours (-0.375, 2.831e-08, -0.375)
- curve23 parent: Maya 'scalp2Follicle108', ours 'scalpFollicle3180'
- curve23 rotate_pivot_wsX: Maya 2, ours -0.375
- curve23 world position: Maya (2, 1.388e-16, -0.625), ours (-0.375, 4.719e-08, -0.625)
- curve24 parent: Maya 'scalp2Follicle109', ours 'scalpFollicle3193'
- curve24 rotate_pivot_wsX: Maya 2, ours -0.375
- curve24 world position: Maya (2, 1.943e-16, -0.875), ours (-0.375, 6.606e-08, -0.875)
- curve25 parent: Maya 'scalp2Follicle110', ours 'scalpFollicle4306'
- curve25 rotate_pivot_wsX: Maya 2, ours -0.125
- curve25 world position: Maya (2, -1.943e-16, 0.875), ours (-0.125, -6.606e-08, 0.875)
- curve26 parent: Maya 'scalp2Follicle111', ours 'scalpFollicle4319'
- curve26 rotate_pivot_wsX: Maya 2, ours -0.125
- curve26 world position: Maya (2, -1.388e-16, 0.625), ours (-0.125, -4.719e-08, 0.625)
- curve27 parent: Maya 'scalp2Follicle112', ours 'scalpFollicle4331'
- curve27 rotate_pivot_wsX: Maya 2, ours -0.125
- curve27 world position: Maya (2, -8.327e-17, 0.375), ours (-0.125, -2.831e-08, 0.375)
- curve28 parent: Maya 'scalp2Follicle113', ours 'scalpFollicle4343'
- curve28 rotate_pivot_wsX: Maya 2, ours -0.125
- curve28 world position: Maya (2, -2.776e-17, 0.125), ours (-0.125, -9.437e-09, 0.125)
- curve29 parent: Maya 'scalp2Follicle114', ours 'scalpFollicle4356'
- curve29 rotate_pivot_wsX: Maya 2, ours -0.125
- curve29 world position: Maya (2, 2.776e-17, -0.125), ours (-0.125, 9.437e-09, -0.125)
- curve30 parent: Maya 'scalp2Follicle115', ours 'scalpFollicle4368'
- curve30 rotate_pivot_wsX: Maya 2, ours -0.125
- curve30 world position: Maya (2, 8.327e-17, -0.375), ours (-0.125, 2.831e-08, -0.375)
- curve31 parent: Maya 'scalp2Follicle116', ours 'scalpFollicle4380'
- curve31 rotate_pivot_wsX: Maya 2, ours -0.125
- curve31 world position: Maya (2, 1.388e-16, -0.625), ours (-0.125, 4.719e-08, -0.625)
- curve32 parent: Maya 'scalp2Follicle117', ours 'scalpFollicle4393'
- curve32 rotate_pivot_wsX: Maya 2, ours -0.125
- curve32 world position: Maya (2, 1.943e-16, -0.875), ours (-0.125, 6.606e-08, -0.875)
- curve33 parent: Maya 'scalp2Follicle118', ours 'scalpFollicle5606'
- curve33 rotate_pivot_wsX: Maya 2, ours 0.125
- curve33 world position: Maya (2, -1.943e-16, 0.875), ours (0.125, -6.606e-08, 0.875)
- curve34 parent: Maya 'scalp2Follicle119', ours 'scalpFollicle5619'
- curve34 rotate_pivot_wsX: Maya 2, ours 0.125
- curve34 world position: Maya (2, -1.388e-16, 0.625), ours (0.125, -4.719e-08, 0.625)
- curve35 parent: Maya 'scalp2Follicle120', ours 'scalpFollicle5631'
- curve35 rotate_pivot_wsX: Maya 2, ours 0.125
- curve35 world position: Maya (2, -8.327e-17, 0.375), ours (0.125, -2.831e-08, 0.375)
- curve36 parent: Maya 'scalp2Follicle121', ours 'scalpFollicle5643'
- curve36 rotate_pivot_wsX: Maya 2, ours 0.125
- curve36 world position: Maya (2, -2.776e-17, 0.125), ours (0.125, -9.437e-09, 0.125)
- curve37 parent: Maya 'scalp2Follicle122', ours 'scalpFollicle5656'
- curve37 rotate_pivot_wsX: Maya 2, ours 0.125
- curve37 world position: Maya (2, 2.776e-17, -0.125), ours (0.125, 9.437e-09, -0.125)
- curve38 parent: Maya 'scalp2Follicle123', ours 'scalpFollicle5668'
- curve38 rotate_pivot_wsX: Maya 2, ours 0.125
- curve38 world position: Maya (2, 8.327e-17, -0.375), ours (0.125, 2.831e-08, -0.375)
- curve39 parent: Maya 'scalp2Follicle124', ours 'scalpFollicle5680'
- curve39 rotate_pivot_wsX: Maya 2, ours 0.125
- curve39 world position: Maya (2, 1.388e-16, -0.625), ours (0.125, 4.719e-08, -0.625)
- curve40 parent: Maya 'scalp2Follicle125', ours 'scalpFollicle5693'
- curve40 rotate_pivot_wsX: Maya 2, ours 0.125
- curve40 world position: Maya (2, 1.943e-16, -0.875), ours (0.125, 6.606e-08, -0.875)
- curve41 parent: Maya 'scalp2Follicle126', ours 'scalpFollicle6806'
- curve41 rotate_pivot_wsX: Maya 2, ours 0.375
- curve41 world position: Maya (2, -1.943e-16, 0.875), ours (0.375, -6.606e-08, 0.875)
- curve42 parent: Maya 'scalp2Follicle127', ours 'scalpFollicle6819'
- curve42 rotate_pivot_wsX: Maya 2, ours 0.375
- curve42 world position: Maya (2, -1.388e-16, 0.625), ours (0.375, -4.719e-08, 0.625)
- curve43 parent: Maya 'scalp2Follicle128', ours 'scalpFollicle6831'
- curve43 rotate_pivot_wsX: Maya 2, ours 0.375
- curve43 world position: Maya (2, -8.327e-17, 0.375), ours (0.375, -2.831e-08, 0.375)
- curve44 parent: Maya 'scalp2Follicle129', ours 'scalpFollicle6843'
- curve44 rotate_pivot_wsX: Maya 2, ours 0.375
- curve44 world position: Maya (2, -2.776e-17, 0.125), ours (0.375, -9.437e-09, 0.125)
- curve45 parent: Maya 'scalp2Follicle130', ours 'scalpFollicle6856'
- curve45 rotate_pivot_wsX: Maya 2, ours 0.375
- curve45 world position: Maya (2, 2.776e-17, -0.125), ours (0.375, 9.437e-09, -0.125)
- curve46 parent: Maya 'scalp2Follicle131', ours 'scalpFollicle6868'
- curve46 rotate_pivot_wsX: Maya 2, ours 0.375
- curve46 world position: Maya (2, 8.327e-17, -0.375), ours (0.375, 2.831e-08, -0.375)
- curve47 parent: Maya 'scalp2Follicle132', ours 'scalpFollicle6880'
- curve47 rotate_pivot_wsX: Maya 2, ours 0.375
- curve47 world position: Maya (2, 1.388e-16, -0.625), ours (0.375, 4.719e-08, -0.625)
- curve48 parent: Maya 'scalp2Follicle133', ours 'scalpFollicle6893'
- curve48 rotate_pivot_wsX: Maya 2, ours 0.375
- curve48 world position: Maya (2, 1.943e-16, -0.875), ours (0.375, 6.606e-08, -0.875)
- curve49 parent: Maya 'scalp2Follicle134', ours 'scalpFollicle8006'
- curve49 rotate_pivot_wsX: Maya 2, ours 0.625
- curve49 world position: Maya (2, -1.943e-16, 0.875), ours (0.625, -6.606e-08, 0.875)
- curve50 parent: Maya 'scalp2Follicle135', ours 'scalpFollicle8019'
- curve50 rotate_pivot_wsX: Maya 2, ours 0.625
- curve50 world position: Maya (2, -1.388e-16, 0.625), ours (0.625, -4.719e-08, 0.625)
- curve51 parent: Maya 'scalp2Follicle136', ours 'scalpFollicle8031'
- curve51 rotate_pivot_wsX: Maya 2, ours 0.625
- curve51 world position: Maya (2, -8.327e-17, 0.375), ours (0.625, -2.831e-08, 0.375)
- curve52 parent: Maya 'scalp2Follicle137', ours 'scalpFollicle8043'
- curve52 rotate_pivot_wsX: Maya 2, ours 0.625
- curve52 world position: Maya (2, -2.776e-17, 0.125), ours (0.625, -9.437e-09, 0.125)
- curve53 parent: Maya 'scalp2Follicle138', ours 'scalpFollicle8056'
- curve53 rotate_pivot_wsX: Maya 2, ours 0.625
- curve53 world position: Maya (2, 2.776e-17, -0.125), ours (0.625, 9.437e-09, -0.125)
- curve54 parent: Maya 'scalp2Follicle139', ours 'scalpFollicle8068'
- curve54 rotate_pivot_wsX: Maya 2, ours 0.625
- curve54 world position: Maya (2, 8.327e-17, -0.375), ours (0.625, 2.831e-08, -0.375)
- curve55 parent: Maya 'scalp2Follicle140', ours 'scalpFollicle8080'
- curve55 rotate_pivot_wsX: Maya 2, ours 0.625
- curve55 world position: Maya (2, 1.388e-16, -0.625), ours (0.625, 4.719e-08, -0.625)
- curve56 parent: Maya 'scalp2Follicle141', ours 'scalpFollicle8093'
- curve56 rotate_pivot_wsX: Maya 2, ours 0.625
- curve56 world position: Maya (2, 1.943e-16, -0.875), ours (0.625, 6.606e-08, -0.875)
- curve57 parent: Maya 'scalp2Follicle142', ours 'scalpFollicle9306'
- curve57 rotate_pivot_wsX: Maya 2, ours 0.875
- curve57 world position: Maya (2, -1.943e-16, 0.875), ours (0.875, -6.606e-08, 0.875)
- curve58 parent: Maya 'scalp2Follicle143', ours 'scalpFollicle9319'
- curve58 rotate_pivot_wsX: Maya 2, ours 0.875
- curve58 world position: Maya (2, -1.388e-16, 0.625), ours (0.875, -4.719e-08, 0.625)
- curve59 parent: Maya 'scalp2Follicle144', ours 'scalpFollicle9331'
- curve59 rotate_pivot_wsX: Maya 2, ours 0.875
- curve59 world position: Maya (2, -8.327e-17, 0.375), ours (0.875, -2.831e-08, 0.375)
- curve60 parent: Maya 'scalp2Follicle145', ours 'scalpFollicle9343'
- curve60 rotate_pivot_wsX: Maya 2, ours 0.875
- curve60 world position: Maya (2, -2.776e-17, 0.125), ours (0.875, -9.437e-09, 0.125)
- curve61 parent: Maya 'scalp2Follicle146', ours 'scalpFollicle9356'
- curve61 rotate_pivot_wsX: Maya 2, ours 0.875
- curve61 world position: Maya (2, 2.776e-17, -0.125), ours (0.875, 9.437e-09, -0.125)
- curve62 parent: Maya 'scalp2Follicle147', ours 'scalpFollicle9368'
- curve62 rotate_pivot_wsX: Maya 2, ours 0.875
- curve62 world position: Maya (2, 8.327e-17, -0.375), ours (0.875, 2.831e-08, -0.375)
- curve63 parent: Maya 'scalp2Follicle148', ours 'scalpFollicle9380'
- curve63 rotate_pivot_wsX: Maya 2, ours 0.875
- curve63 world position: Maya (2, 1.388e-16, -0.625), ours (0.875, 4.719e-08, -0.625)
- curve64 parent: Maya 'scalp2Follicle149', ours 'scalpFollicle9393'
- curve64 rotate_pivot_wsX: Maya 2, ours 0.875
- curve64 world position: Maya (2, 1.943e-16, -0.875), ours (0.875, 6.606e-08, -0.875)
- selection: Maya ['scalp2Follicle6', 'scalp2Follicle19', 'scalp2Follicle31', 'scalp2Follicle43', 'scalp2Follicle56', 'scalp2Follicle68', 'scalp2Follicle80', 'scalp2Follicle93', 'scalp2Follicle94', 'scalp2Follicle95', 'scalp2Follicle96', 'scalp2Follicle97', 'scalp2Follicle98', 'scalp2Follicle99', 'scalp2Follicle100', 'scalp2Follicle101', 'scalp2Follicle102', 'scalp2Follicle103', 'scalp2Follicle104', 'scalp2Follicle105', 'scalp2Follicle106', 'scalp2Follicle107', 'scalp2Follicle108', 'scalp2Follicle109', 'scalp2Follicle110', 'scalp2Follicle111', 'scalp2Follicle112', 'scalp2Follicle113', 'scalp2Follicle114', 'scalp2Follicle115', 'scalp2Follicle116', 'scalp2Follicle117', 'scalp2Follicle118', 'scalp2Follicle119', 'scalp2Follicle120', 'scalp2Follicle121', 'scalp2Follicle122', 'scalp2Follicle123', 'scalp2Follicle124', 'scalp2Follicle125', 'scalp2Follicle126', 'scalp2Follicle127', 'scalp2Follicle128', 'scalp2Follicle129', 'scalp2Follicle130', 'scalp2Follicle131', 'scalp2Follicle132', 'scalp2Follicle133', 'scalp2Follicle134', 'scalp2Follicle135', 'scalp2Follicle136', 'scalp2Follicle137', 'scalp2Follicle138', 'scalp2Follicle139', 'scalp2Follicle140', 'scalp2Follicle141', 'scalp2Follicle142', 'scalp2Follicle143', 'scalp2Follicle144', 'scalp2Follicle145', 'scalp2Follicle146', 'scalp2Follicle147', 'scalp2Follicle148', 'scalp2Follicle149'], ours ['hairSystem1', 'scalp2']

### 2698_ncn_replace_members: FAIL

nConstraint > Replace Members (nConstraintReplaceMembers) with two other vertices.

- unsupported: mel nConstraintReplaceMembers
- query out_mem: Maya ('cloth.vtx[20]', 'cloth.vtx[21]'), ours not reached

### 2699_fs_volume_axis: FAIL

Fields/Solvers > Volume Axis (VolumeAxis, default options) of a selected particle object.

- query out_c: Maya ('volumeAxisField1', 'volumeAxisField1', 'volumeAxisField1'), ours None

### 2700_fs16_use_selected_as_source: UNVERIFIED

Fields/Solvers > Use Selected as Source of Field (AttachSelectedAsSourceField): a sphere, then a field.

- unsupported: mel AttachSelectedAsSourceField
- query out_p: Maya None, ours not reached
- query out_t: Maya ('ball', 'rad'), ours not reached
- rad parent: Maya 'ball', ours None
- selection: Maya ['ball'], ours ['ball', 'rad']

- note: unverified: the runtime command acts on UI state (addDynamic (batch 15's headless run failed)): record in GUI Maya (gui_record.py)

### 2701_fs_assign_to_selected: FAIL

Fields/Solvers > Assign to Selected (AffectSelectedObject): a particle object, then a field.

- unsupported: mel AffectSelectedObject
- query out_c: Maya ('grav', 'grav', 'grav', 'grav', 'grav'), ours not reached
- grav parent: Maya 'pts', ours None
- grav translateX: Maya 0.3333, ours 0; translateY: Maya 0.3333, ours 0
- grav rotate_pivot_wsX: Maya 0.3333, ours 0; rotate_pivot_wsY: Maya 0.3333, ours 0
- grav world position: Maya (0.3333, 0.3333, 0), ours (0, 0, 0)
- selection: Maya ['pts'], ours ['pts', 'grav']

### 2702_fs_initial_state_selected: FAIL

Fields/Solvers > Initial State > Set for Selected (setDynStartState) after moving a particle at frame 5.

- unsupported: mel setDynStartState
- query out_p1: Maya (2, 3, 4), ours not reached
- current time: Maya 1.0, ours 5.0

### 2703_fs_initial_state_clear: FAIL

Fields/Solvers > Initial State > Clear Initial State (clearDynStartState) after Set for Selected.

- unsupported: mel setDynStartState
- query out_n: Maya 0, ours not reached
- current time: Maya 1.0, ours 5.0

### 2704_fs_initial_state_from_mesh: FAIL

Fields/Solvers > Initial State > Set From Mesh (SetNClothStartFromMesh): a moved copy, then the cloth.

- unsupported: mel SetNClothStartFromMesh
- query out_pts: Maya ((-1, 5, 1), (0, 5, 0), (1, 5, -1)), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1', 'shapeMesh'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 3 cm)
-   vertex 0: Maya (-1, 5, 1), ours (-1, 2, 1)
-   vertex 4: Maya (1, 5, 1), ours (1, 2, 1)
-   vertex 1: Maya (-0.5, 5, 1), ours (-0.5, 2, 1)
-   vertex 2: Maya (0, 5, 1), ours (0, 2, 1)
-   vertex 3: Maya (0.5, 5, 1), ours (0.5, 2, 1)
-   vertex 20: Maya (-1, 5, -1), ours (-1, 2, -1)
-   vertex 21: Maya (-0.5, 5, -1), ours (-0.5, 2, -1)
-   vertex 22: Maya (0, 5, -1), ours (0, 2, -1)
-   ... 17 more

### 2705_fs_relax_initial_state: FAIL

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

### 2706_fs_resolve_interpenetration: FAIL

Fields/Solvers > Initial State > Resolve Interpenetration (ResolveInterpenetration, default options) of a cloth.

- unsupported: mel ResolveInterpenetration
- query out_pts: Maya ((-1, 2, 1), (0, 2, 0), (1, 2, -1)), ours not reached

### 2707_fs_set_initial_state: FAIL

Fields/Solvers > Initial State > Set Initial State (SetInitialState) of a fluid container at frame 3.

- unsupported: mel SetInitialState
- query out_ic: Maya None, ours not reached
- query out_ic2: Maya ('diskCache', 'time'), ours not reached

### 2708_fs_new_solver: FAIL

Fields/Solvers > Assign Solver > New Solver (assignNSolver "") of a selected cloth.

- unsupported: mel assignNSolver
- query out_c: Maya ('nucleus2', 'nucleus2', 'nucleus2', 'nucleus2'), ours not reached
- query out_nu: Maya ('nucleus1', 'nucleus2'), ours not reached
- transforms missing in ours: nucleus2
- selection: Maya ['nucleus2'], ours ['cloth']

### 2709_ef_fireworks: FAIL

Effects > Fireworks (Fireworks, default options).

- unsupported: mel Fireworks
- query out_t: Maya ('Fireworks', 'FireworksBurstPositionManip', 'FireworksBurstPositions', 'FireworksBurstSparks', 'FireworksBurstSparksColorCone0', 'FireworksBurstSparksColorCone1', 'FireworksBurstSparksColorCone10', 'FireworksBurstSparksColorCone11', 'FireworksBurstSparksColorCone12', 'FireworksBurstSparksColorCone13', 'FireworksBurstSparksColorCone14', 'FireworksBurstSparksColorCone15', 'FireworksBurstSparksColorCone16', 'FireworksBurstSparksColorCone17', 'FireworksBurstSparksColorCone18', 'FireworksBurstSparksColorCone19', 'FireworksBurstSparksColorCone2', 'FireworksBurstSparksColorCone20', 'FireworksBurstSparksColorCone21', 'FireworksBurstSparksColorCone22', 'FireworksBurstSparksColorCone23', 'FireworksBurstSparksColorCone24', 'FireworksBurstSparksColorCone25', 'FireworksBurstSparksColorCone26', 'FireworksBurstSparksColorCone27', 'FireworksBurstSparksColorCone28', 'FireworksBurstSparksColorCone29', 'FireworksBurstSparksColorCone3', 'FireworksBurstSparksColorCone30', 'FireworksBurstSparksColorCone31', 'FireworksBurstSparksColorCone4', 'FireworksBurstSparksColorCone5', 'FireworksBurstSparksColorCone6', 'FireworksBurstSparksColorCone7', 'FireworksBurstSparksColorCone8', 'FireworksBurstSparksColorCone9', 'FireworksBurstSparksColorCones', 'FireworksBurstSparksGroup', 'FireworksBurstSparksInstancer', 'FireworksLaunchPositionManip', 'FireworksLaunchPositions', 'FireworksRocketTrails', 'FireworksRocketTrailsColorCone0', 'FireworksRocketTrailsColorCone1', 'FireworksRocketTrailsColorCone2', 'FireworksRocketTrailsColorCone3', 'FireworksRocketTrailsColorCone4', 'FireworksRocketTrailsColorCones', 'FireworksRocketTrailsDrag', 'FireworksRocketTrailsGravity', 'FireworksRocketTrailsInstancer', 'FireworksRockets', 'FireworksRocketsEmitter', 'FireworksRocketsGravity', 'FireworksRocketsGravityHeadLocator', 'FireworksRocketsGravityTailLocator', 'FireworksRocketsGroup', 'FireworksRocketsHeadLocator', 'FireworksRocketsHeadLocator_pointConstraint1', 'FireworksRocketsTailLocator', 'FireworksRocketsTailLocator_pointConstraint1', 'FireworksSparksDrag', 'FireworksSparksGravity', 'FireworksTrailSparksGroup'), ours not reached
- query out_types: Maya ('locator', 'nurbsSurface', 'particle'), ours not reached
- transforms missing in ours: Fireworks, FireworksBurstPositionManip, FireworksBurstPositions, FireworksBurstSparks, FireworksBurstSparksColorCone0, FireworksBurstSparksColorCone1, FireworksBurstSparksColorCone2, FireworksBurstSparksColorCone3, FireworksBurstSparksColorCone4, FireworksBurstSparksColorCone5, FireworksBurstSparksColorCone6, FireworksBurstSparksColorCone7, FireworksBurstSparksColorCone8, FireworksBurstSparksColorCone9, FireworksBurstSparksColorCone10, FireworksBurstSparksColorCone11, FireworksBurstSparksColorCone12, FireworksBurstSparksColorCone13, FireworksBurstSparksColorCone14, FireworksBurstSparksColorCone15, FireworksBurstSparksColorCone16, FireworksBurstSparksColorCone17, FireworksBurstSparksColorCone18, FireworksBurstSparksColorCone19, FireworksBurstSparksColorCone20, FireworksBurstSparksColorCone21, FireworksBurstSparksColorCone22, FireworksBurstSparksColorCone23, FireworksBurstSparksColorCone24, FireworksBurstSparksColorCone25, FireworksBurstSparksColorCone26, FireworksBurstSparksColorCone27, FireworksBurstSparksColorCone28, FireworksBurstSparksColorCone29, FireworksBurstSparksColorCone30, FireworksBurstSparksColorCone31, FireworksBurstSparksColorCones, FireworksBurstSparksGroup, FireworksBurstSparksInstancer, FireworksLaunchPositionManip, FireworksLaunchPositions, FireworksRocketTrails, FireworksRocketTrailsColorCone0, FireworksRocketTrailsColorCone1, FireworksRocketTrailsColorCone2, FireworksRocketTrailsColorCone3, FireworksRocketTrailsColorCone4, FireworksRocketTrailsColorCones, FireworksRocketTrailsDrag, FireworksRocketTrailsGravity, FireworksRocketTrailsInstancer, FireworksRockets, FireworksRocketsEmitter, FireworksRocketsGravity, FireworksRocketsGravityHeadLocator, FireworksRocketsGravityTailLocator, FireworksRocketsGroup, FireworksRocketsHeadLocator, FireworksRocketsTailLocator, FireworksSparksDrag, FireworksSparksGravity, FireworksTrailSparksGroup
- constraints (owner, type): Maya [('FireworksRocketsHeadLocator', 'pointConstraint'), ('FireworksRocketsTailLocator', 'pointConstraint')], ours []
- selection: Maya ['Fireworks'], ours []

- note: constraint names: Maya ['FireworksRocketsHeadLocator_pointConstraint1', 'FireworksRocketsTailLocator_pointConstraint1'], ours []

### 2710_ef_shatter: UNVERIFIED

Effects > Shatter (Shatter, default options).

- unsupported: mel Shatter
- query out_t: Maya ('box'), ours not reached
- query out_types: Maya ('mesh'), ours not reached
- selection: Maya [], ours ['box']

- note: unverified: no change in headless mayapy (the cube not shattered): record in GUI Maya (gui_record.py)

### 2711_ef16_create_curve_flow: UNVERIFIED

Effects > Flow > Create Curve Flow (CurveFlow, default options) along a selected curve.

- unsupported: mel CurveFlow
- query out_t: Maya ('Circles', 'ControlObjects', 'Flow', 'Flow_circle_0_0', 'Flow_circle_0_0_pointConstraint1', 'Flow_circle_0_0_tangentConstraint1', 'Flow_circle_0_1', 'Flow_circle_0_1_pointConstraint1', 'Flow_circle_0_1_tangentConstraint1', 'Flow_circle_0_2', 'Flow_circle_0_2_pointConstraint1', 'Flow_circle_0_2_tangentConstraint1', 'Flow_circle_0_3', 'Flow_circle_0_3_pointConstraint1', 'Flow_circle_0_3_tangentConstraint1', 'Flow_circle_0_4', 'Flow_circle_0_4_pointConstraint1', 'Flow_circle_0_4_tangentConstraint1', 'Flow_circle_1_1', 'Flow_circle_1_1_pointConstraint1', 'Flow_circle_1_1_tangentConstraint1', 'Flow_circle_1_2', 'Flow_circle_1_2_pointConstraint1', 'Flow_circle_1_2_tangentConstraint1', 'Flow_circle_1_3', 'Flow_circle_1_3_pointConstraint1', 'Flow_circle_1_3_tangentConstraint1', 'Flow_circle_1_4', 'Flow_circle_1_4_pointConstraint1', 'Flow_circle_1_4_tangentConstraint1', 'Flow_circle_2_1', 'Flow_circle_2_1_pointConstraint1', 'Flow_circle_2_1_tangentConstraint1', 'Flow_circle_2_2', 'Flow_circle_2_2_pointConstraint1', 'Flow_circle_2_2_tangentConstraint1', 'Flow_circle_2_3', 'Flow_circle_2_3_pointConstraint1', 'Flow_circle_2_3_tangentConstraint1', 'Flow_circle_2_4', 'Flow_circle_2_4_pointConstraint1', 'Flow_circle_2_4_tangentConstraint1', 'Flow_circle_3_1', 'Flow_circle_3_1_pointConstraint1', 'Flow_circle_3_1_tangentConstraint1', 'Flow_circle_3_2', 'Flow_circle_3_2_pointConstraint1', 'Flow_circle_3_2_tangentConstraint1', 'Flow_circle_3_3', 'Flow_circle_3_3_pointConstraint1', 'Flow_circle_3_3_tangentConstraint1', 'Flow_circle_3_4', 'Flow_circle_3_4_pointConstraint1', 'Flow_circle_3_4_tangentConstraint1', 'Flow_circle_4_1', 'Flow_circle_4_1_pointConstraint1', 'Flow_circle_4_1_tangentConstraint1', 'Flow_circle_4_2', 'Flow_circle_4_2_pointConstraint1', 'Flow_circle_4_2_tangentConstraint1', 'Flow_circle_4_3', 'Flow_circle_4_3_pointConstraint1', 'Flow_circle_4_3_tangentConstraint1', 'Flow_circle_4_4', 'Flow_circle_4_4_pointConstraint1', 'Flow_circle_4_4_tangentConstraint1', 'Flow_circles', 'Flow_controlCircles', 'Flow_controlLocators', 'Flow_distanceShell', 'Flow_emitter', 'Flow_goal', 'Flow_locator_0_0', 'Flow_locator_0_1', 'Flow_locator_0_2', 'Flow_locator_0_3', 'Flow_locator_0_4', 'Flow_locator_1_1', 'Flow_locator_1_2', 'Flow_locator_1_3', 'Flow_locator_1_4', 'Flow_locator_2_1', 'Flow_locator_2_2', 'Flow_locator_2_3', 'Flow_locator_2_4', 'Flow_locator_3_1', 'Flow_locator_3_2', 'Flow_locator_3_3', 'Flow_locator_3_4', 'Flow_locator_4_1', 'Flow_locator_4_2', 'Flow_locator_4_3', 'Flow_locator_4_4', 'Flow_locators', 'Flow_particle', 'Flow_scalableCircles', 'Flow_subCircles', 'Flow_subLocators', 'Locators', 'SelectionLocal', 'SelectionLocator', 'SelectionLocator_pointConstraint1', 'control_Circle_0', 'control_Circle_0_pointConstraint1', 'control_Circle_0_tangentConstraint1', 'control_Circle_1', 'control_Circle_1_pointConstraint1', 'control_Circle_1_tangentConstraint1', 'control_Circle_2', 'control_Circle_2_pointConstraint1', 'control_Circle_2_tangentConstraint1', 'control_Circle_3', 'control_Circle_3_pointConstraint1', 'control_Circle_3_tangentConstraint1', 'control_Circle_4', 'control_Circle_4_pointConstraint1', 'control_Circle_4_tangentConstraint1', 'control_Circle_5', 'control_Circle_5_pointConstraint1', 'control_Circle_5_tangentConstraint1', 'path', 'superDuplicatedCurve1', 'superDuplicatedCurveShape1->Flow_controlLocator_0', 'superDuplicatedCurveShape1->Flow_controlLocator_1', 'superDuplicatedCurveShape1->Flow_controlLocator_2', 'superDuplicatedCurveShape1->Flow_controlLocator_3', 'superDuplicatedCurveShape1->Flow_controlLocator_4', 'superDuplicatedCurveShape1->Flow_controlLocator_5'), ours not reached
- transforms missing in ours: Circles, ControlObjects, Flow, Flow_circle_0_0, Flow_circle_0_1, Flow_circle_0_2, Flow_circle_0_3, Flow_circle_0_4, Flow_circle_1_1, Flow_circle_1_2, Flow_circle_1_3, Flow_circle_1_4, Flow_circle_2_1, Flow_circle_2_2, Flow_circle_2_3, Flow_circle_2_4, Flow_circle_3_1, Flow_circle_3_2, Flow_circle_3_3, Flow_circle_3_4, Flow_circle_4_1, Flow_circle_4_2, Flow_circle_4_3, Flow_circle_4_4, Flow_circles, Flow_controlCircles, Flow_controlLocator_0, Flow_controlLocator_1, Flow_controlLocator_2, Flow_controlLocator_3, Flow_controlLocator_4, Flow_controlLocator_5, Flow_controlLocators, Flow_distanceShell, Flow_emitter, Flow_goal, Flow_locator_0_0, Flow_locator_0_1, Flow_locator_0_2, Flow_locator_0_3, Flow_locator_0_4, Flow_locator_1_1, Flow_locator_1_2, Flow_locator_1_3, Flow_locator_1_4, Flow_locator_2_1, Flow_locator_2_2, Flow_locator_2_3, Flow_locator_2_4, Flow_locator_3_1, Flow_locator_3_2, Flow_locator_3_3, Flow_locator_3_4, Flow_locator_4_1, Flow_locator_4_2, Flow_locator_4_3, Flow_locator_4_4, Flow_locators, Flow_particle, Flow_scalableCircles, Flow_subCircles, Flow_subLocators, Locators, SelectionLocal, SelectionLocator, control_Circle_0, control_Circle_1, control_Circle_2, control_Circle_3, control_Circle_4, control_Circle_5, superDuplicatedCurve1
- constraints (owner, type): Maya [('Flow_circle_0_0', 'pointConstraint'), ('Flow_circle_0_0', 'tangentConstraint'), ('Flow_circle_0_1', 'pointConstraint'), ('Flow_circle_0_1', 'tangentConstraint'), ('Flow_circle_0_2', 'pointConstraint'), ('Flow_circle_0_2', 'tangentConstraint'), ('Flow_circle_0_3', 'pointConstraint'), ('Flow_circle_0_3', 'tangentConstraint'), ('Flow_circle_0_4', 'pointConstraint'), ('Flow_circle_0_4', 'tangentConstraint'), ('Flow_circle_1_1', 'pointConstraint'), ('Flow_circle_1_1', 'tangentConstraint'), ('Flow_circle_1_2', 'pointConstraint'), ('Flow_circle_1_2', 'tangentConstraint'), ('Flow_circle_1_3', 'pointConstraint'), ('Flow_circle_1_3', 'tangentConstraint'), ('Flow_circle_1_4', 'pointConstraint'), ('Flow_circle_1_4', 'tangentConstraint'), ('Flow_circle_2_1', 'pointConstraint'), ('Flow_circle_2_1', 'tangentConstraint'), ('Flow_circle_2_2', 'pointConstraint'), ('Flow_circle_2_2', 'tangentConstraint'), ('Flow_circle_2_3', 'pointConstraint'), ('Flow_circle_2_3', 'tangentConstraint'), ('Flow_circle_2_4', 'pointConstraint'), ('Flow_circle_2_4', 'tangentConstraint'), ('Flow_circle_3_1', 'pointConstraint'), ('Flow_circle_3_1', 'tangentConstraint'), ('Flow_circle_3_2', 'pointConstraint'), ('Flow_circle_3_2', 'tangentConstraint'), ('Flow_circle_3_3', 'pointConstraint'), ('Flow_circle_3_3', 'tangentConstraint'), ('Flow_circle_3_4', 'pointConstraint'), ('Flow_circle_3_4', 'tangentConstraint'), ('Flow_circle_4_1', 'pointConstraint'), ('Flow_circle_4_1', 'tangentConstraint'), ('Flow_circle_4_2', 'pointConstraint'), ('Flow_circle_4_2', 'tangentConstraint'), ('Flow_circle_4_3', 'pointConstraint'), ('Flow_circle_4_3', 'tangentConstraint'), ('Flow_circle_4_4', 'pointConstraint'), ('Flow_circle_4_4', 'tangentConstraint'), ('SelectionLocator', 'pointConstraint'), ('control_Circle_0', 'pointConstraint'), ('control_Circle_0', 'tangentConstraint'), ('control_Circle_1', 'pointConstraint'), ('control_Circle_1', 'tangentConstraint'), ('control_Circle_2', 'pointConstraint'), ('control_Circle_2', 'tangentConstraint'), ('control_Circle_3', 'pointConstraint'), ('control_Circle_3', 'tangentConstraint'), ('control_Circle_4', 'pointConstraint'), ('control_Circle_4', 'tangentConstraint'), ('control_Circle_5', 'pointConstraint'), ('control_Circle_5', 'tangentConstraint')], ours []
- selection: Maya ['Flow'], ours ['path']

- note: constraint names: Maya ['Flow_circle_0_0_pointConstraint1', 'Flow_circle_0_0_tangentConstraint1', 'Flow_circle_0_1_pointConstraint1', 'Flow_circle_0_1_tangentConstraint1', 'Flow_circle_0_2_pointConstraint1', 'Flow_circle_0_2_tangentConstraint1', 'Flow_circle_0_3_pointConstraint1', 'Flow_circle_0_3_tangentConstraint1', 'Flow_circle_0_4_pointConstraint1', 'Flow_circle_0_4_tangentConstraint1', 'Flow_circle_1_1_pointConstraint1', 'Flow_circle_1_1_tangentConstraint1', 'Flow_circle_1_2_pointConstraint1', 'Flow_circle_1_2_tangentConstraint1', 'Flow_circle_1_3_pointConstraint1', 'Flow_circle_1_3_tangentConstraint1', 'Flow_circle_1_4_pointConstraint1', 'Flow_circle_1_4_tangentConstraint1', 'Flow_circle_2_1_pointConstraint1', 'Flow_circle_2_1_tangentConstraint1', 'Flow_circle_2_2_pointConstraint1', 'Flow_circle_2_2_tangentConstraint1', 'Flow_circle_2_3_pointConstraint1', 'Flow_circle_2_3_tangentConstraint1', 'Flow_circle_2_4_pointConstraint1', 'Flow_circle_2_4_tangentConstraint1', 'Flow_circle_3_1_pointConstraint1', 'Flow_circle_3_1_tangentConstraint1', 'Flow_circle_3_2_pointConstraint1', 'Flow_circle_3_2_tangentConstraint1', 'Flow_circle_3_3_pointConstraint1', 'Flow_circle_3_3_tangentConstraint1', 'Flow_circle_3_4_pointConstraint1', 'Flow_circle_3_4_tangentConstraint1', 'Flow_circle_4_1_pointConstraint1', 'Flow_circle_4_1_tangentConstraint1', 'Flow_circle_4_2_pointConstraint1', 'Flow_circle_4_2_tangentConstraint1', 'Flow_circle_4_3_pointConstraint1', 'Flow_circle_4_3_tangentConstraint1', 'Flow_circle_4_4_pointConstraint1', 'Flow_circle_4_4_tangentConstraint1', 'SelectionLocator_pointConstraint1', 'control_Circle_0_pointConstraint1', 'control_Circle_0_tangentConstraint1', 'control_Circle_1_pointConstraint1', 'control_Circle_1_tangentConstraint1', 'control_Circle_2_pointConstraint1', 'control_Circle_2_tangentConstraint1', 'control_Circle_3_pointConstraint1', 'control_Circle_3_tangentConstraint1', 'control_Circle_4_pointConstraint1', 'control_Circle_4_tangentConstraint1', 'control_Circle_5_pointConstraint1', 'control_Circle_5_tangentConstraint1'], ours []
- note: unverified: the runtime command acts on UI state (performDynamicsClipEffects Flow (batch 15's headless run failed)): record in GUI Maya (gui_record.py)

### 2712_ef_delete_selected_flow: FAIL

Effects > Flow > Delete Selected Flow (DeleteSurfaceFlow) of a selected surface flow.

- unsupported: mel exists
- query out_t: Maya ('surf'), ours not reached
- selection: Maya [], ours ['surf']

### 2713_ef16_smoke: UNVERIFIED

Effects > Smoke (Smoke, default options) of a selected sphere.

- unsupported: mel Smoke
- query out_t: Maya ('ball'), ours not reached

- note: unverified: the runtime command acts on UI state (the Smoke sprite images (batch 15's headless run failed)): record in GUI Maya (gui_record.py)

### 2714_ca_geometry_cache_create: FAIL

Cache > Geometry Cache > Create New Cache (geometryCache, default options) of a bent, keyed cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_p3: Maya (-0.1671, 0.8037, 0.5), ours not reached
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']

### 2715_ca_gc_geometryexportcache: FAIL

Cache > Geometry Cache > Export Cache (geometryExportCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 5.0, ours 1.0

### 2716_ca_gc_disableallgeometrycache: FAIL

Cache > Geometry Cache > Disable All Caches On Selected (DisableAllGeometryCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (False), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 5.0, ours 1.0

### 2717_ca_gc_enableallgeometrycache: FAIL

Cache > Geometry Cache > Enable All Caches On Selected (EnableAllGeometryCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 5.0, ours 1.0

### 2718_ca_gc_geometryreplacecache: FAIL

Cache > Geometry Cache > Replace Cache (geometryReplaceCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 5.0, ours 1.0

### 2719_ca_gc_geometrymergecache: FAIL

Cache > Geometry Cache > Merge Caches (geometryMergeCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1', 'boxShapeCache2'), ours not reached
- query out_en: Maya (False, True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheBlend', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, cacheBlend1, boxShapeCache1, time1, boxShapeCache2, ours bend1, polyCube1
- selection: Maya ['cacheBlend1'], ours ['bend1Handle']
- current time: Maya 5.0, ours 1.0

### 2720_ca_gc_deletegeometrycache: FAIL

Cache > Geometry Cache > Delete Cache (deleteGeometryCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya (), ours not reached
- query out_en: Maya (), ours not reached
- query out_hc: Maya (), ours not reached
- query out_hist: Maya ('animCurveTA', 'deformBend', 'mesh', 'nonLinear', 'polyCube', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya bend1, polyCube1, bend1_curvature, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 5.0, ours 1.0

### 2721_ca_gc_geometryappendcache: FAIL

Cache > Geometry Cache > Append to Cache (geometryAppendCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 8.0, ours 1.0

### 2722_ca_gc_geometryreplacecacheframes: FAIL

Cache > Geometry Cache > Replace Cache Frame (geometryReplaceCacheFrames, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.4506 cm)
-   vertex 2: Maya (-0.1671, 0.8037, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.1671, -0.8037, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (-0.1671, -0.8037, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (-0.1671, 0.8037, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.54, -0.0966, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.54, 0.0966, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.54, 0.0966, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.54, -0.0966, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 3.0, ours 1.0

### 2723_ca_gc_geometrydeletecacheframes: FAIL

Cache > Geometry Cache > Delete Cache Frame (geometryDeleteCacheFrames, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 3.0, ours 1.0

### 2724_ca_gc_deletehistoryaheadofgeomcache: FAIL

Cache > Geometry Cache > Delete History Ahead of Cache (deleteHistoryAheadOfGeomCache, default options) of a cached cube.

- error in ours: ValueError: No object matches name: bend1
- query out_cf: Maya ('boxShapeCache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_hist: Maya ('animCurveTA', 'cacheFile', 'deformBend', 'historySwitch', 'mesh', 'nonLinear', 'polyCube', 'time', 'transform'), ours not reached
- boxShape: 8 of 8 vertices differ (max 0.878 cm)
-   vertex 2: Maya (0.3183, 0.8183, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 6: Maya (0.3183, -0.8183, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (0.3183, -0.8183, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 4: Maya (0.3183, 0.8183, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 1: Maya (0.3183, 0.1817, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 5: Maya (0.3183, -0.1817, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 3: Maya (0.3183, -0.1817, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 7: Maya (0.3183, 0.1817, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya cacheSwitch1, bend1, polyCube1, bend1_curvature, boxShapeCache1, time1, ours bend1, polyCube1
- selection: Maya ['box'], ours ['bend1Handle']
- current time: Maya 5.0, ours 1.0

### 2725_nc_create_ncloth_cache: FAIL

nCache > Create New Cache > nObject (nClothCache, default options) of a cloth over frames 1-5.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya (), ours not reached
- query out_pts: Maya ((-1, 1.8634, 1), (0, 1.8634, 0), (1, 1.8634, -1)), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- selection: Maya ['nCloth1'], ours ['cloth']
- current time: Maya 5.0, ours 1.0

### 2726_nc_nclothmergecache: FAIL

nCache > Merge Caches > nObject (nClothMergeCache, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya ('cacheBlend1'), ours not reached
- query out_cf: Maya ('nClothShape1Cache1', 'nClothShape1Cache2'), ours not reached
- query out_en: Maya (False, True), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, cacheBlend1, nClothShape1Cache1, nClothShape1Cache2, ours time1, polyPlane1
- selection: Maya ['cacheBlend1'], ours ['cloth']
- current time: Maya 5.0, ours 1.0

### 2727_nc_nclothreplacecache: FAIL

nCache > Replace Caches > nObject (nClothReplaceCache, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- selection: Maya ['nCloth1'], ours ['cloth']
- current time: Maya 5.0, ours 1.0

### 2728_nc_enableallcaches: FAIL

nCache > Enable All Caches on Selected (EnableAllCaches, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- current time: Maya 5.0, ours 1.0

### 2729_nc_disableallcaches: FAIL

nCache > Disable All Caches on Selected (DisableAllCaches, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (False), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- current time: Maya 5.0, ours 1.0

### 2730_nc_cacheappend: FAIL

nCache > Append to Cache (cacheAppend, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.3858 cm)
-   vertex 20: Maya (-1, 1.6142, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.6142, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.6142, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.6142, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.6142, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.6142, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.6142, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.6142, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- current time: Maya 8.0, ours 1.0

### 2731_nc_fluiddeletecache: FAIL

nCache > Delete Cache (fluidDeleteCache, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya (), ours not reached
- query out_en: Maya (), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- current time: Maya 5.0, ours 1.0

### 2732_nc_replacecacheframes: FAIL

nCache > Replace Cache Frame (replaceCacheFrames, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.03799 cm)
-   vertex 20: Maya (-1, 1.962, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.962, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.962, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.962, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.962, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.962, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.962, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.962, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- current time: Maya 3.0, ours 1.0

### 2733_nc_fluiddeletecacheframes: FAIL

nCache > Delete Cache Frame (fluidDeleteCacheFrames, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya (), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- current time: Maya 3.0, ours 1.0

### 2734_nc_movecachetoinput: FAIL

nCache > Transfer Cache To Input Mesh (MoveCacheToInput, default options) of a cached cloth.

- unsupported: mel nClothCache
- query out_cb: Maya (), ours not reached
- query out_cf: Maya ('nClothShape1Cache1'), ours not reached
- query out_en: Maya (True), ours not reached
- query out_hc: Maya ('cacheSwitch1'), ours not reached
- query out_t: Maya ('cloth', 'nCloth1', 'nucleus1'), ours not reached
- outputCloth1: 25 of 25 vertices differ (max 0.1366 cm)
-   vertex 20: Maya (-1, 1.8634, -1), ours (-1, 2, -1)
-   vertex 24: Maya (1, 1.8634, -1), ours (1, 2, -1)
-   vertex 21: Maya (-0.5, 1.8634, -1), ours (-0.5, 2, -1)
-   vertex 23: Maya (0.5, 1.8634, -1), ours (0.5, 2, -1)
-   vertex 22: Maya (0, 1.8634, -1), ours (0, 2, -1)
-   vertex 5: Maya (-1, 1.8634, 0.5), ours (-1, 2, 0.5)
-   vertex 9: Maya (1, 1.8634, 0.5), ours (1, 2, 0.5)
-   vertex 6: Maya (-0.5, 1.8634, 0.5), ours (-0.5, 2, 0.5)
-   ... 17 more
- outputCloth1 history: Maya time1, cacheSwitch1, polyPlane1, nClothShape1Cache1, ours time1, polyPlane1
- current time: Maya 4.0, ours 1.0

### 2735_nc_create_fluid_cache: UNVERIFIED

nCache > Create New Cache > Maya Fluid (CreateFluidCache, default options) of a 3D container.

- unsupported: mel CreateFluidCache
- query out_cf: Maya (), ours not reached
- query out_en: Maya (), ours not reached
- query out_hc: Maya (), ours not reached

- note: unverified: no change in headless mayapy (no fluid cacheFile): record in GUI Maya (gui_record.py)

### 2736_nc_fluidmergecache: UNVERIFIED

nCache > Merge Caches > Maya Fluid (fluidMergeCache, default options) of a cached 3D container.

- unsupported: mel CreateFluidCache
- query out_cf: Maya (), ours not reached
- query out_en: Maya (), ours not reached
- query out_hc: Maya (), ours not reached

- note: unverified: no change in headless mayapy (no fluid cacheFile): record in GUI Maya (gui_record.py)

### 2737_nc_fluidreplacecache: UNVERIFIED

nCache > Replace Caches > Maya Fluid (fluidReplaceCache, default options) of a cached 3D container.

- unsupported: mel CreateFluidCache
- query out_cf: Maya (), ours not reached
- query out_en: Maya (), ours not reached
- query out_hc: Maya (), ours not reached

- note: unverified: no change in headless mayapy (no fluid cacheFile): record in GUI Maya (gui_record.py)

### 2738_nc_particle_disk_cache: FAIL

nCache > Create Particle Disk Cache (CreateParticleDiskCache, default options) of a particle emitter.

- unsupported: mel CreateParticleDiskCache
- query out_dg: Maya ('dynGlobals1'), ours not reached
- query out_pdc: Maya 'dynGlobals1', ours not reached

### 2739_nc_memory_enable: FAIL

nCache > Memory Caching > Enable (EnableMemoryCaching) of a selected particle object.

- unsupported: mel EnableMemoryCaching
- query out_cd: Maya True, ours not reached

### 2740_nc_memory_disable: FAIL

nCache > Memory Caching > Disable (DisableMemoryCaching) of a selected particle object.

- unsupported: mel EnableMemoryCaching
- query out_cd: Maya False, ours not reached

### 2741_nc_memory_delete: FAIL

nCache > Memory Caching > Delete (DeleteMemoryCaching) of a selected particle object.

- unsupported: mel EnableMemoryCaching
- query out_cd: Maya True, ours not reached

### 2742_rn_set_nurbs_tessellation: FAIL

Render > Set NURBS Tessellation (PerformTessellationSetup, default options) of a selected NURBS sphere.

- unsupported: mel PerformTessellationSetup
- query out_tess: Maya (1, 7, 1, 13, False, True, False, 0.983, False, True, 2, 1.5, 1.5), ours not reached
- current time: Maya 10.0, ours 1.0

### 2743_st_make_links: UNVERIFIED

Stereo > Make Links (MakeStereoLinks): a stereo rig and a camera set selected.

- error in ours: RuntimeError: createNode: the kit can't make a 'cameraSet' node
- query out_cs: Maya ('camSet'), ours not reached
- query out_l: Maya (), ours not reached
- query out_t: Maya ('stereoCamera', 'stereoCameraLeft', 'stereoCameraRight'), ours not reached
- selection: Maya ['stereoCamera', 'camSet'], ours ['stereoCamera']

- note: unverified: no change in headless mayapy (no camera set link): record in GUI Maya (gui_record.py)

### 2744_st_break_links: UNVERIFIED

Stereo > Break Links (BreakStereoRigs) after Make Links.

- error in ours: RuntimeError: createNode: the kit can't make a 'cameraSet' node
- query out_cs: Maya ('camSet'), ours not reached
- query out_l: Maya (), ours not reached
- query out_t: Maya ('stereoCamera', 'stereoCameraLeft', 'stereoCameraRight'), ours not reached
- selection: Maya ['stereoCamera', 'camSet'], ours ['stereoCamera']

- note: unverified: no change in headless mayapy (no camera set link): record in GUI Maya (gui_record.py)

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

### 2750_uve16_texsnapstackshells: UNVERIFIED

UV Editor > Modify > Snap and Stack (texSnapStackShells) of the two shells of a cut plane.

- unsupported: mel texSnapStackShells
- Maya run status error: line 1: file: /usr/autodesk/maya2027/scripts/others/getComponentMask.mel line 16: Invalid expression type for IF test condition.
- selection: Maya ['pl'], ours ['pl', 'polyPlanarProj1']

- note: unverified: the runtime command acts on UI state (getComponentMask reads the UV Editor (an error in headless mayapy, batch 10)): record in GUI Maya (gui_record.py)

### 2751_uve16_texstackshells: UNVERIFIED

UV Editor > Modify > Stack Shells (texStackShells({})) of the two shells of a cut plane.

- unsupported: mel texStackShells({})
- Maya run status error: line 1: file: /usr/autodesk/maya2027/scripts/others/getComponentMask.mel line 16: Invalid expression type for IF test condition.
- selection: Maya ['pl'], ours ['pl', 'polyPlanarProj1']

- note: unverified: the runtime command acts on UI state (getComponentMask reads the UV Editor (an error in headless mayapy, batch 10)): record in GUI Maya (gui_record.py)

### 2752_uve16_snap_together: FAIL

UV Editor > Modify > Snap Together (UVSnapTogether, default options): two UVs of one shell, then two of the other.

- unsupported: mel UVSnapTogether
- query out_uv: Maya ((0, 0), (0.5, 0), (0.5, 1), (0, 1), (1, 0), (1, 1)), ours not reached
- selection: Maya ['pl'], ours ['pl', 'polyPlanarProj1']

### 2753_uve_share_uv_instances: UNVERIFIED

UV Editor > UV Sets > Per Instance Sharing > Share Instances (ShareUVInstances) of an instanced cube.

- unsupported: mel ShareUVInstances
- query out_sel: Maya ('boxInst'), ours not reached
- query out_us: Maya ('map1'), ours not reached

- note: unverified: the runtime command acts on UI state (per-instance UV sets): record in GUI Maya (gui_record.py)

### 2754_uve_select_shared_uv_instances: UNVERIFIED

UV Editor > UV Sets > Per Instance Sharing > Select Shared Instances (SelectSharedUVInstances).

- unsupported: mel SelectSharedUVInstances
- query out_sel: Maya (), ours not reached
- selection: Maya [], ours ['box']

- note: unverified: the runtime command acts on UI state (per-instance UV sets): record in GUI Maya (gui_record.py)

### 2755_uve_make_instance_current: UNVERIFIED

UV Editor > UV Sets > Per Instance Sharing > Make Selected Instance Current (MakeUVInstanceCurrent).

- unsupported: mel MakeUVInstanceCurrent
- query out_sel: Maya ('boxInst'), ours not reached
- query out_us: Maya ('map1'), ours not reached

- note: unverified: the runtime command acts on UI state (per-instance UV sets): record in GUI Maya (gui_record.py)

### 2756_hs_convert_to_file_texture: FAIL

Hypershade > Edit > Convert to File Texture (Maya Software) (convertSolidTx, the menu's 256x256 default) of a ramp on a plane.

- unsupported: convertSolidTx
- query out_f: Maya ('file1'), ours not reached
- query out_mat: Maya ('lambert1', 'mat', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached
- query out_tex: Maya ('file1', 'rmp'), ours not reached

### 2757_ref_save_reference_edits: FAIL

Reference Editor > File > Save Reference Edits (file -saveReference) after moving the referenced cube.

- unsupported: file: Invalid flag 'saveReference'
- query out_edits: Maya 0, ours not reached
- query out_pos: Maya (0, 3, 0), ours not reached
- transforms only in ours: prop:box
- mesh prop:boxShape only in ours

### 2758_tx_constraint_clip: FAIL

Trax Editor > Create > Constraint Clip (CreateConstraintClip, default options) of a point-constrained cube in a character.

- unsupported: mel CreateConstraintClip
- query out_all: Maya ('constraint1', 'constraint1Source'), ours not reached
- query out_t: Maya ('box', 'box_pointConstraint1', 'drv'), ours not reached

### 2759_tx_expression_clip: FAIL

Trax Editor > Create > Expression Clip (CreateExpressionClip, default options) of an expression-driven cube in a character.

- unsupported: mel CreateExpressionClip
- query out_all: Maya ('expr1', 'expr1Source'), ours not reached
- query out_t: Maya ('box'), ours not reached

### 2761_hs_export_selected_network: UNVERIFIED

Hypershade > File > Export Selected Network (HypershadeExportSelectedNetwork) of a selected material.

- unsupported: mel HypershadeExportSelectedNetwork
- query out_mat: Maya ('lambert1', 'matA', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached

- note: unverified: the runtime command acts on UI state (hyperShadePanelMenuCommand isn't in headless mayapy; it opens a file dialog): record in GUI Maya (gui_record.py)

## Not scriptable

Untested menu items that only open a window / editor / tool or change UI state (no scriptable scene result): record nothing (973).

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

Scriptable but still untested (70).

- Effects/Apply Effect: no runtime command: the menu item's command string must be read in GUI Maya (menuItem -q -command) first
- Effects/Collide with Effect: no runtime command: the menu item's command string must be read in GUI Maya (menuItem -q -command) first
- Graph Editor/Select/Only Curve: no runtime command: the menu item's command string must be read in GUI Maya (menuItem -q -command) first
- UV Editor/Select/Filter Selection/Faces of Selected Images: no runtime command: the menu item's command string must be read in GUI Maya (menuItem -q -command) first
- UV Editor/Select/Filter Selection/Connected Faces: no runtime command: the menu item's command string must be read in GUI Maya (menuItem -q -command) first
- Hypershade/Edit/Convert PSD to Layered Texture: needs a layered Photoshop PSD source file
- Hypershade/Create/Color Utilities/Cpv Color: no cpvColor node type in this Maya (a renderer plug-in node)
- Reference Editor/Proxy/Switch Tag for Active Proxy to: the proxy procedures' arguments aren't public (needs a GUI recording of the menu items)
- Reference Editor/Proxy/Switch Tag for Proxy: the proxy procedures' arguments aren't public (needs a GUI recording of the menu items)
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
