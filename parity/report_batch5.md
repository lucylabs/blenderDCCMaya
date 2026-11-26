# Maya parity report

Generated 2026-11-24T17:12:29. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T17:05:51).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 500_ht_file_texture | FAIL | 6 | unsupported | #25, #122 |
| 501_ht_place2d_defaults | FAIL | 4 |  | #25, #122 |
| 502_ht_place2d_connect_file | FAIL | 6 | unsupported | #25, #122 |
| 503_ht_checker | FAIL | 6 |  | #25, #122 |
| 504_ht_ramp | FAIL | 6 |  | #25, #122 |
| 505_ht_noise | FAIL | 4 |  | #25, #122 |
| 506_ht_bump2d | FAIL | 6 | unsupported | #25, #122 |
| 507_ht_multiply_divide | FAIL | 6 |  | #122 |
| 508_ht_multiply_divide_ops | FAIL | 4 |  | #122 |
| 509_ht_plus_minus_average | FAIL | 4 |  | #122 |
| 510_ht_reverse | FAIL | 5 |  | #122 |
| 511_ht_condition | FAIL | 4 |  | #122 |
| 512_ht_blend_colors | FAIL | 4 |  | #122 |
| 513_ht_clamp | FAIL | 4 |  | #122 |
| 514_ht_remap_value | FAIL | 6 |  | #122 |
| 515_ht_md_drives_transform | FAIL | 42 |  | #122 |
| 516_ht_node_names_ls | FAIL | 6 |  | #25, #122 |
| 517_ht_file_to_lambert | FAIL | 6 | unsupported | #25, #122 |
| 518_ht_set_range | FAIL | 4 |  | #122 |
| 519_ht_condition_drives_vis | FAIL | 17 |  | #122 |
| 520_rs_render_globals | FAIL | 2 |  | #101, #123 |
| 521_rs_resolution | FAIL | 2 |  | #101, #345 |
| 522_rs_current_renderer | FAIL | 3 |  | #101, #123 |
| 523_rs_set_resolution | FAIL | 3 |  | #101, #345, #533 |
| 524_rs_frame_range | FAIL | 3 |  | #101 |
| 525_rs_image_format | FAIL | 4 |  | #101 |
| 530_dp_hide_show | PASS | 0 | adapter | #322, #223 |
| 531_dp_show_hidden_all | PASS | 0 | adapter | #322, #223 |
| 532_dp_hide_group | FAIL | 2 | adapter | #223 |
| 533_dp_isolate_by_visibility | FAIL | 5 | unsupported |  |
| 534_dp_template | FAIL | 3 | unsupported |  |
| 535_dp_override_reference | FAIL | 4 |  |  |
| 536_dp_override_color | FAIL | 3 |  |  |
| 537_dp_override_shape | FAIL | 3 |  |  |
| 538_dp_display_smoothness | FAIL | 4 |  |  |
| 539_dp_smooth_level | FAIL | 7 |  |  |
| 540_dp_poly_options_normals | FAIL | 3 |  |  |
| 541_dp_poly_options_query | FAIL | 3 | unsupported |  |
| 545_ol_reorder_front | FAIL | 2 | unsupported |  |
| 546_ol_reorder_back | FAIL | 2 | unsupported |  |
| 547_ol_reorder_relative | FAIL | 4 | unsupported |  |
| 548_ol_ls_dag_after_reorder | FAIL | 3 | unsupported |  |
| 549_ol_parent_add_instance | FAIL | 5 | unsupported |  |
| 550_ol_parent_shape | FAIL | 17 |  |  |
| 551_ol_all_descendents_order | PASS | 0 |  |  |
| 552_ol_all_descendents_shapes | PASS | 0 |  |  |
| 553_ol_parent_world_order | FAIL | 6 | unsupported |  |
| 554_ol_reorder_multi | FAIL | 2 | unsupported |  |
| 560_ge_euler_filter | FAIL | 6 | unsupported | #192, #110 |
| 561_ge_euler_filter_xyz | FAIL | 8 | unsupported | #192, #110 |
| 562_ge_simplify | FAIL | 6 | unsupported | #192 |
| 563_ge_keyframe_move_over | FAIL | 5 |  | #192 |
| 564_ge_keyframe_move_option | PASS | 0 |  | #192 |
| 565_ge_set_key_insert | PASS | 0 |  | #192 |
| 566_ge_snap_key_time | PASS | 0 | adapter | #192 |
| 567_ge_snap_key_value | FAIL | 18 | adapter | #192 |
| 568_ge_value_relative_multi | PASS | 0 |  | #192 |
| 569_ge_value_absolute_multi | PASS | 0 |  | #192 |
| 570_ge_infinity_linear | PASS | 0 |  | #192 |
| 571_ge_infinity_cycle_offset | PASS | 0 |  | #192 |
| 572_ge_infinity_constant_flat | PASS | 0 |  | #192 |
| 573_ge_cut_key_range | PASS | 0 |  | #192 |
| 575_df_delta_mush | FAIL | 15 | adapter | #112 |
| 576_df_delta_mush_iter | FAIL | 16 | adapter | #112 |
| 577_df_tension | FAIL | 14 | adapter | #112 |
| 578_df_shrink_wrap | FAIL | 13 | adapter | #112 |
| 579_df_proximity_wrap | FAIL | 14 | adapter | #112 |
| 580_df_soft_mod | FAIL | 3 | adapter | #112 |
| 581_df_soft_mod_offcenter | FAIL | 13 | adapter | #112 |
| 582_df_wrap_move_driver | FAIL | 4 | adapter | #112 |
| 583_df_jiggle | FAIL | 5 | adapter | #112 |
| 584_df_deformer_counts | FAIL | 15 | adapter | #112, #129 |
| 585_df_tension_bulge | FAIL | 14 | adapter | #112 |
| 590_al_create | FAIL | 7 | unsupported | #111, #143 |
| 591_al_add_object | FAIL | 3 | unsupported | #111, #143 |
| 592_al_key_on_layer | FAIL | 16 | unsupported | #111, #143 |
| 593_al_weight | FAIL | 16 | unsupported | #111, #143 |
| 594_al_mute | FAIL | 16 | unsupported | #111, #143 |
| 595_al_override | FAIL | 17 | unsupported | #111, #143 |
| 596_cs_character_create | FAIL | 4 | unsupported | #103, #104 |
| 597_cs_character_key | FAIL | 4 | unsupported | #103, #104 |
| 598_cs_character_add_remove | FAIL | 3 | unsupported | #103, #104 |
| 600_cn_geometry | FAIL | 2 | adapter | #106 |
| 601_cn_geometry_plane | FAIL | 4 | adapter | #106 |
| 602_cn_normal | FAIL | 4 | adapter | #106 |
| 603_cn_tangent | FAIL | 3 | adapter | #106 |
| 604_cn_pole_vector_rp | PASS | 0 |  | #106 |
| 605_cn_parent_multi_weights | FAIL | 13 |  | #106 |
| 606_cn_parent_weight_edit | FAIL | 3 |  | #106 |
| 607_cn_weight_keying | FAIL | 18 |  | #106 |
| 608_cn_point_three_targets | FAIL | 5 |  | #106 |
| 609_cn_orient_two_targets | FAIL | 4 |  | #106 |
| 610_cn_parent_offset_multi | FAIL | 15 |  | #106 |
| 611_cn_aim_up_object | FAIL | 1 |  | #106 |

## Details

### 500_ht_file_texture: FAIL

Hypershade: Create > 2D Textures > File (shadingNode -asTexture -isColorManaged file); fileTextureName set; names,
colorSpace and other defaults.

Issues: #25, #122

- unsupported: shadingNode: Invalid flag 'isColorManaged'
- query out_defaults: Maya {'colorSpace': 'sRGB Encoded Rec.709 (sRGB)', 'alphaGain': 1.0, 'alphaOffset': 0.0, 'colorGain': [[1.0, 1.0, 1.0]], 'colorOffset': [[0.0, 0.0, 0.0]], 'defaultColor': [[0.5, 0.5, 0.5]], 'filterType': 3, 'alphaIsLuminance': False, 'uvTilingMode': 0, 'ignoreColorSpaceFileRules': False}, ours not reached
- query out_name: Maya 'file1', ours not reached
- query out_path: Maya '/tmp/parity_missing_texture.png', ours not reached
- query out_type: Maya 'file', ours not reached
- selection: Maya ['file1'], ours []

### 501_ht_place2d_defaults: FAIL

Hypershade: place2dTexture (shadingNode -asUtility) default attribute values.

Issues: #25, #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'place2dTexture' node
- query out_defaults: Maya {'coverage': [[1.0, 1.0]], 'translateFrame': [[0.0, 0.0]], 'rotateFrame': 0.0, 'mirrorU': False, 'mirrorV': False, 'wrapU': True, 'wrapV': True, 'stagger': False, 'repeatUV': [[1.0, 1.0]], 'offset': [[0.0, 0.0]], 'rotateUV': 0.0, 'noiseUV': [[0.0, 0.0]]}, ours not reached
- query out_name: Maya 'place2dTexture1', ours not reached
- selection: Maya ['place2dTexture1'], ours []

### 502_ht_place2d_connect_file: FAIL

Hypershade: file texture + place2dTexture wired like Create > File (coverage, translateFrame, ..., uv / uvFilterSize);
listConnections results, repeatUV edit.

Issues: #25, #122

- unsupported: shadingNode: Invalid flag 'isColorManaged'
- query out_connected: Maya True, ours not reached
- query out_dst: Maya ('defaultRenderUtilityList1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1', 'file1'), ours not reached
- query out_repeat: Maya ((4, 2)), ours not reached
- query out_src: Maya ('place2dTexture1.outUV'), ours not reached
- selection: Maya ['place2dTexture1'], ours []

### 503_ht_checker: FAIL

Hypershade: Create > 2D Textures > Checker; color1 / color2 / contrast defaults, edit, connected to a lambert color.

Issues: #25, #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'checker' node (texture nodes: file)
- query out_color1: Maya ((1, 0, 0)), ours not reached
- query out_conn: Maya ('checker1.outColor'), ours not reached
- query out_defaults: Maya (((1, 1, 1)), ((0, 0, 0)), 1), ours not reached
- query out_names: Maya ('checker1', 'lambert2'), ours not reached
- selection: Maya ['lambert2'], ours []

### 504_ht_ramp: FAIL

Hypershade: ramp texture defaults (type, interpolation) and two colour entries set by script.

Issues: #25, #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'ramp' node (texture nodes: file)
- query out_defaults: Maya (0, 1, 0, 0), ours not reached
- query out_entries: Maya (0, 1), ours not reached
- query out_entry1: Maya ((0, 0, 1)), ours not reached
- query out_type: Maya 1, ours not reached
- selection: Maya ['ramp1'], ours []

### 505_ht_noise: FAIL

Hypershade: noise texture default attributes.

Issues: #25, #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'noise' node (texture nodes: file)
- query out_defaults: Maya {'threshold': 0.0, 'amplitude': 1.0, 'ratio': 0.7070000171661377, 'frequencyRatio': 2.0, 'depthMax': 3, 'inflection': False, 'time': 0.0, 'frequency': 8.0, 'noiseType': 1, 'density': 1.0}, ours not reached
- query out_name: Maya 'noise1', ours not reached
- selection: Maya ['noise1'], ours []

### 506_ht_bump2d: FAIL

Hypershade: bump2d utility (file.outAlpha -> bump2d.bumpValue -> blinn.normalCamera); defaults and connections.

Issues: #25, #122

- unsupported: shadingNode: Invalid flag 'isColorManaged'
- query out_defaults: Maya (1, 0, 1), ours not reached
- query out_in: Maya ('file1.outAlpha'), ours not reached
- query out_names: Maya ('file1', 'bump2d1', 'blinn1'), ours not reached
- query out_out: Maya ('bump2d1.outNormal'), ours not reached
- selection: Maya ['blinn1'], ours []

### 507_ht_multiply_divide: FAIL

Utility multiplyDivide: input1 (2, 3, 4) * input2 (5, 6, 0.5); default operation, output.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'multiplyDivide' node
- query out_default_in2: Maya ((1, 1, 1)), ours not reached
- query out_default_op: Maya 1, ours not reached
- query out_mult: Maya ((10, 18, 2)), ours not reached
- query out_outputX: Maya 10, ours not reached
- selection: Maya ['multiplyDivide1'], ours []

### 508_ht_multiply_divide_ops: FAIL

Utility multiplyDivide operations 0 (none), 1 (multiply), 2 (divide), 3 (power): output for each.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'multiplyDivide' node
- query out_name: Maya 'md_ops', ours not reached
- query out_ops: Maya ((2, 9, -3), (8, 4.5, -6), (0.5, 18, -1.5), (16, 3, 9)), ours not reached
- selection: Maya ['md_ops'], ours []

### 509_ht_plus_minus_average: FAIL

Utility plusMinusAverage: input1D[0..2] and input3D[0..1] with sum / subtract / average.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'plusMinusAverage' node
- query out_default_op: Maya 1, ours not reached
- query out_res: Maya ((3.5, (11, 22, 33)), (-0.5, (-9, -18, -27)), (1.1667, (5.5, 11, 16.5))), ours not reached
- selection: Maya ['plusMinusAverage1'], ours []

### 510_ht_reverse: FAIL

Utility reverse: input (0.2, 0.5, 1) -> output 1 - input.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'reverse' node
- query out_name: Maya 'reverse1', ours not reached
- query out_output: Maya ((0.8, 0.5, 0)), ours not reached
- query out_outputZ: Maya 0, ours not reached
- selection: Maya ['reverse1'], ours []

### 511_ht_condition: FAIL

Utility condition: firstTerm 3 vs secondTerm 5 for operations 0-5 (==, !=, >, >=, <, <=); outColor true/false.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'condition' node
- query out_defaults: Maya (0, ((0, 0, 0)), ((1, 1, 1))), ours not reached
- query out_res: Maya ((0, 0, 1), (1, 0, 0), (0, 0, 1), (0, 0, 1), (1, 0, 0), (1, 0, 0)), ours not reached
- selection: Maya ['condition1'], ours []

### 512_ht_blend_colors: FAIL

Utility blendColors: color1 red, color2 blue, blender 0.25 -> output (color1 * b + color2 * (1 - b)); defaults.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'blendColors' node
- query out_defaults: Maya (0.5, ((1, 0, 0)), ((0, 0, 1)), ((0.5, 0, 0.5))), ours not reached
- query out_output: Maya ((0.25, 0, 0.75)), ours not reached
- selection: Maya ['blendColors1'], ours []

### 513_ht_clamp: FAIL

Utility clamp: min (0, 0, 0), max (1, 2, 3), input (-1, 1.5, 9) -> output.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'clamp' node
- query out_defaults: Maya (((0, 0, 0)), ((0, 0, 0))), ours not reached
- query out_output: Maya ((0, 1.5, 3)), ours not reached
- selection: Maya ['clamp1'], ours []

### 514_ht_remap_value: FAIL

Utility remapValue: default ramp (linear 0..1), input 5 in [0, 10] to [2, 4]; then a mid point at 0.5 -> 0.2.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'remapValue' node
- query out_entries: Maya (0, 1), ours not reached
- query out_value: Maya 3, ours not reached
- query out_value_75: Maya 3.2, ours not reached
- query out_value_mid: Maya 2.4, ours not reached
- selection: Maya ['remapValue1'], ours []

### 515_ht_md_drives_transform: FAIL

Node graph drives transforms: cube1.translateX -> multiplyDivide (x 2) -> cube2.translateY; reverse drives cube3
scale; evaluated channels.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'multiplyDivide' node
- query out_conns: Maya ('multiplyDivide1.message', 'defaultRenderUtilityList1.utilities[0]', 'multiplyDivide1.input1X', 'src.translateX', 'multiplyDivide1.outputX', 'dst.translateY'), ours not reached
- query out_sz: Maya 0.75, ours not reached
- query out_ty: Maya 3, ours not reached
- dst translateY: Maya 3, ours 0
- dst rotate_pivot_wsY: Maya 3, ours 0
- dst world position: Maya (0, 3, 0), ours (0, 0, 0)
- dst2 scaleZ: Maya 0.75, ours 1
- dst2 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0.75), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- src translateX: Maya 1.5, ours 0
- src scaleX: Maya 0.25, ours 1
- src rotate_pivot_wsX: Maya 1.5, ours 0
- src world matrix axes: Maya (0.25, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- src world position: Maya (1.5, 0, 0), ours (0, 0, 0)
- dstShape: 8 of 8 vertices differ (max 3 cm)
-   vertex 0: Maya (-0.5, 2.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 1: Maya (0.5, 2.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 2: Maya (-0.5, 3.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (0.5, 3.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.5, 2.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (0.5, 2.5, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 4: Maya (-0.5, 3.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (0.5, 3.5, -0.5), ours (0.5, 0.5, -0.5)
- dst2Shape: 8 of 8 vertices differ (max 0.125 cm)
-   vertex 2: Maya (-0.5, 0.5, 0.375), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (0.5, 0.5, 0.375), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.5, -0.5, -0.375), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (0.5, -0.5, -0.375), ours (0.5, -0.5, -0.5)
-   vertex 0: Maya (-0.5, -0.5, 0.375), ours (-0.5, -0.5, 0.5)
-   vertex 1: Maya (0.5, -0.5, 0.375), ours (0.5, -0.5, 0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.375), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (0.5, 0.5, -0.375), ours (0.5, 0.5, -0.5)
- srcShape: 8 of 8 vertices differ (max 1.875 cm)
-   vertex 0: Maya (1.375, -0.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 2: Maya (1.375, 0.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 4: Maya (1.375, 0.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 6: Maya (1.375, -0.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 1: Maya (1.625, -0.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 3: Maya (1.625, 0.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 5: Maya (1.625, 0.5, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 7: Maya (1.625, -0.5, -0.5), ours (0.5, -0.5, -0.5)
- selection: Maya ['reverse1'], ours ['dst2']

### 516_ht_node_names_ls: FAIL

Hypershade naming: two of each texture / utility (checker, ramp, multiplyDivide, condition), ls -textures, ls -type,
nodeType.

Issues: #25, #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'checker' node (texture nodes: file)
- query out_md: Maya ('multiplyDivide1', 'multiplyDivide2'), ours not reached
- query out_names: Maya ('checker1', 'checker2', 'ramp1', 'ramp2', 'multiplyDivide1', 'multiplyDivide2', 'condition1', 'condition2'), ours not reached
- query out_textures: Maya ('checker1', 'checker2', 'ramp1', 'ramp2'), ours not reached
- query out_types: Maya ('checker', 'checker', 'ramp', 'ramp', 'multiplyDivide', 'multiplyDivide', 'condition', 'condition'), ours not reached
- selection: Maya ['condition2'], ours []

### 517_ht_file_to_lambert: FAIL

Hypershade: lambert assigned to a cube, file texture outColor -> lambert.color; disconnect and reconnect;
listConnections -plugs.

Issues: #25, #122

- unsupported: shadingNode: Invalid flag 'isColorManaged'
- query out_after: Maya None, ours not reached
- query out_before: Maya ('boxTex.outColor'), ours not reached
- query out_sg: Maya ('boxMat'), ours not reached
- query out_tr: Maya ('boxTex.outTransparency'), ours not reached
- selection: Maya ['boxTex'], ours ['boxMat']

### 518_ht_set_range: FAIL

Utility setRange: value (5, 0.5, 20), oldMin 0, oldMax 10, min 0, max 1 -> outValue.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'setRange' node
- query out_name: Maya 'setRange1', ours not reached
- query out_value: Maya ((0.5, 0.05, 1)), ours not reached
- selection: Maya ['setRange1'], ours []

### 519_ht_condition_drives_vis: FAIL

Node graph: condition (cube.translateY > 1) drives a second cube's visibility through outColorR; keyed ty, sampled.

Issues: #122

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'condition' node
- query out_vis: Maya {'1': False, '4': False, '6': True, '10': True}, ours not reached
- ctrl translateY: Maya 2, ours 0
- ctrl rotate_pivot_wsY: Maya 2, ours 0
- ctrl world position: Maya (0, 2, 0), ours (0, 0, 0)
- ctrlShape: 8 of 8 vertices differ (max 2 cm)
-   vertex 0: Maya (-0.5, 1.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 1: Maya (0.5, 1.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 2: Maya (-0.5, 2.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (0.5, 2.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.5, 1.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (0.5, 1.5, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 4: Maya (-0.5, 2.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (0.5, 2.5, -0.5), ours (0.5, 0.5, -0.5)
- animation ctrl.translateY missing in ours
- selection: Maya ['condition1'], ours ['shown']
- current time: Maya 10.0, ours 1.0

### 520_rs_render_globals: FAIL

Render Settings defaults on a new scene: defaultRenderGlobals startFrame / endFrame / byFrameStep / animation /
imageFormat / extensionPadding / outFormatControl / putFrameBeforeExt / periodInExt.

Issues: #101, #123

- error in ours: ValueError: No object matches name: defaultRenderGlobals
- query out_globals: Maya {'startFrame': 1.0, 'endFrame': 10.0, 'byFrameStep': 1.0, 'animation': False, 'imageFormat': 32, 'extensionPadding': 4, 'outFormatControl': 0, 'putFrameBeforeExt': False, 'periodInExt': 1}, ours not reached

### 521_rs_resolution: FAIL

Render Settings defaults on a new scene: defaultResolution width / height / deviceAspectRatio / pixelAspect /
lockDeviceAspectRatio / dotsPerInch.

Issues: #101, #345

- error in ours: ValueError: No object matches name: defaultResolution
- query out_res: Maya {'width': 960, 'height': 540, 'deviceAspectRatio': 1.7777776718139648, 'pixelAspect': 1.0, 'lockDeviceAspectRatio': False, 'dotsPerInch': 72.0}, ours not reached

### 522_rs_current_renderer: FAIL

Render Settings: current renderer (defaultRenderGlobals.currentRenderer) and the image file prefix of a new scene.
mayapy without the Arnold plug-in reports mayaSoftware (the GUI default with Arnold loaded is arnold).

Issues: #101, #123

- error in ours: ValueError: No object matches name: defaultRenderGlobals
- query out_prefix: Maya None, ours not reached
- query out_renderer: Maya 'mayaSoftware', ours not reached

### 523_rs_set_resolution: FAIL

Render Settings: setAttr defaultResolution width 1920 / height 1080 (setAttr only: deviceAspectRatio is not
recomputed); camera filmFit unaffected.

Issues: #101, #345, #533

- error in ours: ValueError: No object matches name: defaultResolution
- query out_dar: Maya 1.7778, ours not reached
- query out_res: Maya (1920, 1080, 1.7778), ours not reached

### 524_rs_frame_range: FAIL

Render Settings: animation on, start 10 / end 50 / by frame 2; playbackOptions stay at the scene range.

Issues: #101

- error in ours: ValueError: No object matches name: defaultRenderGlobals
- query out_pb: Maya (1, 120), ours not reached
- query out_rg: Maya (True, 10, 50, 2), ours not reached

### 525_rs_image_format: FAIL

Render Settings: image format PNG (32) then JPEG (8), and the imfPluginKey string.

Issues: #101

- error in ours: ValueError: No object matches name: defaultRenderGlobals
- query out_default: Maya (32, ''), ours not reached
- query out_jpg: Maya 8, ours not reached
- query out_png: Maya 32, ours not reached

### 530_dp_hide_show: PASS

Display > Hide > Hide Selection (hide) then Display > Show > Show Selection (showHidden) on one of two cubes.

Issues: #322, #223


- note: hide is not in the kit's cmds shim: run through the harness stand-in allset.visibility HIDE (Display > Hide > Hide Selection)
- note: showHidden is not in the kit's cmds shim: run through the harness stand-in allset.visibility SHOW_SELECTED / SHOW_ALL (Display > Show > Show Selection / All)

### 531_dp_show_hidden_all: PASS

Display > Hide on a group child and a cube, then Show > All (showHidden -all); a hidden child of a group stays
under the group.

Issues: #322, #223


- note: hide is not in the kit's cmds shim: run through the harness stand-in allset.visibility HIDE (Display > Hide > Hide Selection)
- note: showHidden is not in the kit's cmds shim: run through the harness stand-in allset.visibility SHOW_SELECTED / SHOW_ALL (Display > Show > Show Selection / All)

### 532_dp_hide_group: FAIL

Display > Hide on a group: only the group's visibility goes off (children keep visibility 1); ls -visible.

Issues: #223

- unsupported: ls: Invalid flag 'visible'
- query out_visible: Maya (), ours not reached

- note: hide is not in the kit's cmds shim: run through the harness stand-in allset.visibility HIDE (Display > Hide > Hide Selection)

### 533_dp_isolate_by_visibility: FAIL

Isolate-style: four cubes, hide everything except the selection (cmds.hide on ls -assemblies minus selection).

- unsupported: ls: Invalid flag 'assemblies'
- query out_others: Maya ('box0', 'box2'), ours not reached
- query out_vis: Maya (False, True, False, True), ours not reached
- box0 visibility: Maya False, ours True
- box2 visibility: Maya False, ours True

### 534_dp_template: FAIL

Display > Object Display > Template / Untemplate (toggle -template -state) on a cube; template attribute.

- unsupported: toggle
- query out_off: Maya (True, False), ours not reached
- query out_on: Maya (True, True), ours not reached

### 535_dp_override_reference: FAIL

Attribute Editor > Display > Drawing Overrides: overrideEnabled on, overrideDisplayType 2 (Reference), then
1 (Template); defaults first.

- error in ours: ValueError: No attribute 'overrideEnabled' on boxA
- query out_defaults: Maya (False, 0, True, True), ours not reached
- query out_ref: Maya (True, 2), ours not reached
- query out_tmpl: Maya 1, ours not reached

### 536_dp_override_color: FAIL

Drawing Overrides colour: overrideColor index 13 (red), then RGB mode with overrideColorRGB (0.2, 0.6, 1).

- error in ours: ValueError: No attribute 'overrideEnabled' on boxA
- query out_index: Maya (13, False), ours not reached
- query out_rgb: Maya (True, ((0.2, 0.6, 1))), ours not reached

### 537_dp_override_shape: FAIL

Drawing overrides on a joint chain's root and on a curve shape (overrideEnabled + overrideColor 17 on the shape),
values read back from transform and shape.

- error in ours: ValueError: No attribute 'overrideEnabled' on ctrl
- query out_shape: Maya ('ctrlShape', True, 17), ours not reached
- query out_xform: Maya (False, 0), ours not reached

### 538_dp_display_smoothness: FAIL

Display > Polygons smooth preview (displaySmoothness -polygonObject 3 / 1) and the shape's displaySmoothMesh /
smoothLevel values.

- error in ours: ValueError: No attribute 'displaySmoothMesh' on boxA
- query out_default: Maya (0, 2), ours not reached
- query out_off: Maya 0, ours not reached
- query out_on: Maya (2, 2), ours not reached

### 539_dp_smooth_level: FAIL

Smooth Mesh Preview levels: displaySmoothness -po 3, then smoothLevel 3 on the shape (Page Up); the shape's
polySmooth-free counts stay those of the cage.

- error in ours: ValueError: No attribute 'smoothLevel' on boxA
- query out_counts: Maya {'vertex': 8, 'face': 6}, ours not reached
- query out_level: Maya 3, ours not reached
- boxAShape vertices: Maya 8, ours 98
- boxAShape edges: Maya 12, ours 192
- boxAShape faces: Maya 6, ours 96
- boxAShape bounding box: Maya (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5), ours (-0.4198, -0.4198, -0.4198, 0.4198, 0.4198, 0.4198)

### 540_dp_poly_options_normals: FAIL

Display > Polygons > Face Normals (polyOptions -displayNormal true -facet) and Backface Culling
(polyOptions -backCulling); shape attributes read back.

- error in ours: ValueError: No attribute 'displayNormal' on boxA
- query out_default: Maya (False, 0, 0, 0.4), ours not reached
- query out_on: Maya (True, 1, 0), ours not reached

### 541_dp_poly_options_query: FAIL

polyOptions -sizeNormal 2.5 and -displayBorder; query (-q -sizeNormal / -displayBorder) and shape attributes.

- unsupported: polyOptions
- query out_attr: Maya (2.5, True), ours not reached
- query out_q: Maya ((2.5), (True)), ours not reached

### 545_ol_reorder_front: FAIL

Outliner order: group of three cubes, reorder -front on the last child; listRelatives -children order.

- unsupported: reorder
- query out_after: Maya ('c', 'a', 'b'), ours not reached

### 546_ol_reorder_back: FAIL

Outliner order: reorder -back on the first child of a group of four.

- unsupported: reorder
- query out_after: Maya ('b', 'c', 'd', 'a'), ours not reached

### 547_ol_reorder_relative: FAIL

Outliner order: reorder -relative 2 then -relative -1 (moves past the end clamp).

- unsupported: reorder
- query out_r10: Maya ('a', 'e', 'c', 'd', 'b'), ours not reached
- query out_r2: Maya ('a', 'c', 'd', 'b', 'e'), ours not reached
- query out_rm3: Maya ('a', 'e', 'c', 'd', 'b'), ours not reached

### 548_ol_ls_dag_after_reorder: FAIL

ls -dag / ls -assemblies order after reordering world-level objects (reorder -front at the world level).

- unsupported: reorder
- query out_assemblies: Maya ('c', 'a', 'b'), ours not reached
- query out_dag: Maya ('c', 'a', 'b'), ours not reached

### 549_ol_parent_add_instance: FAIL

parent -add: a cube's transform added under a second group as an instance (two DAG paths); listRelatives
-allParents, ls -long.

- unsupported: parent: Invalid flag 'add'
- query out_long: Maya ('|g1|box'), ours not reached
- query out_parents: Maya ('g1', 'g2'), ours not reached
- query out_pos: Maya ((0, 0, 0), (5, 0, 0)), ours not reached
- selection: Maya ['box'], ours ['g2']

### 550_ol_parent_shape: FAIL

parent -relative -shape: the mesh shape of cube A moved under locator-free transform B (B moved); A keeps no shape.

- error in ours: RuntimeError: parent: boxA has no curve shape to move.
- query out_a_shapes: Maya None, ours not reached
- query out_b_shapes: Maya ('boxAShape'), ours not reached
- query out_bbox: Maya (-0.5, 2.5, -0.5, 0.5, 3.5, 0.5), ours not reached
- boxA shape: Maya None, ours 'boxAShape'
- boxA shape_type: Maya None, ours 'mesh'
- holder shape: Maya 'boxAShape', ours None
- holder shape_type: Maya 'mesh', ours None
- boxAShape: 8 of 8 vertices differ (max 3 cm)
-   vertex 0: Maya (-0.5, 2.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 1: Maya (0.5, 2.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 2: Maya (-0.5, 3.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (0.5, 3.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.5, 2.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (0.5, 2.5, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 4: Maya (-0.5, 3.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (0.5, 3.5, -0.5), ours (0.5, 0.5, -0.5)

- note: ls -sl: Maya ['boxAShape'], ours ['holder']

### 551_ol_all_descendents_order: PASS

listRelatives -allDescendents order on a three-level hierarchy (Maya lists deepest / last first), with and
without -type transform.


### 552_ol_all_descendents_shapes: PASS

listRelatives -allDescendents on a group of two cubes: shapes included; -type mesh; -fullPath.


### 553_ol_parent_world_order: FAIL

Unparent (parent -world) puts the object at the end of the world list; group goes where its first member was.

- unsupported: ls: Invalid flag 'assemblies'
- query out_after_group: Maya ('a', 'd', 'grp'), ours not reached
- query out_after_unparent: Maya ('a', 'd', 'grp', 'b'), ours not reached
- query out_grp: Maya ('c'), ours not reached
- b parent: Maya None, ours 'grp'
- selection: Maya ['b'], ours ['grp']

### 554_ol_reorder_multi: FAIL

reorder -front on two children at once (their relative order is kept).

- unsupported: reorder
- query out_after: Maya ('c', 'd', 'a', 'b'), ours not reached

### 560_ge_euler_filter: FAIL

Graph Editor > Curves > Euler Filter (filterCurve, default euler): rotateX keyed 0, 170, -170, -10 (a 340 deg
flip) is unrolled.

Issues: #192, #110

- unsupported: filterCurve
- query out_crv: Maya ('box_rotateX'), ours not reached
- query out_times: Maya (1, 5, 10, 15), ours not reached
- query out_vals: Maya (0, 170, 190, 350), ours not reached
- box.rotateX key values: Maya (0, 170, 190, 350), ours (0, 170, -170, -10)
- box.rotateX in-between values differ on 13 frames (worst frame 12: Maya 254.96, ours -113.68)

- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 561_ge_euler_filter_xyz: FAIL

Euler Filter on rotateX/Y/Z together (filterCurve on the object: its three rotate curves): a 180-degree jump in Y with X/Z flips.

Issues: #192, #110

- unsupported: filterCurve
- query out_vals: Maya ((0, 0, 0, 0), (10, 80, 80, 10), (0, 0, 0, 0)), ours not reached
- box.rotateX key values: Maya (0, 0, 0, 0), ours (0, 0, 180, 180)
- box.rotateX in-between values differ on 10 frames (worst frame 10: Maya 0, ours 180)
- box.rotateY key values: Maya (10, 80, 80, 10), ours (10, 80, 100, 170)
- box.rotateY in-between values differ on 13 frames (worst frame 15: Maya 10, ours 170)
- box.rotateZ key values: Maya (0, 0, 0, 0), ours (-0, -0, 180, 180)
- box.rotateZ in-between values differ on 10 frames (worst frame 10: Maya 0, ours 180)

- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 562_ge_simplify: FAIL

Graph Editor > Curves > Simplify Curve (filterCurve -filter simplify -timeTolerance 0.05): a dense linear-ish
curve (keys every frame on a straight line with one bump) loses its redundant keys.

Issues: #192

- unsupported: filterCurve
- query out_count: Maya 4, ours not reached
- query out_times: Maya (1, 10, 13, 20), ours not reached
- box.translateX key times: Maya (1, 10, 13, 20), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
- box.translateX key values: Maya (0.5, 7, 6.5, 10), ours (0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 7, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10)
- box.translateX in-between values differ on 16 frames (worst frame 9: Maya 6.7771, ours 4.5)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 563_ge_keyframe_move_over: FAIL

keyframe -edit -option over: the key at 5 moved by +5 onto the key at 10: Maya keeps
both keys (one at 10 - 1.7e-7), nothing is replaced.

Issues: #192

- query out_times: Maya (1, 10, 10, 15), ours (1, 10, 15)
- query out_vals: Maya (0, 4, 2, 6), ours (0, 2, 6)
- box.translateY key times: Maya (1, 10, 10, 15), ours (1, 10, 15)
- box.translateY key values: Maya (0, 4, 2, 6), ours (0, 2, 6)
- box.translateY in-between values differ on 12 frames (worst frame 9: Maya 3.8628, ours 1.5928)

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


- note: snapKey is not in the kit's cmds shim: run through the harness stand-in allset.time_keys SNAP (Key > Snap Keys, time multiple 1)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 567_ge_snap_key_value: FAIL

snapKey -valueMultiple 0.5 -timeMultiple 2: values and times snapped.

Issues: #192

- unsupported: Invalid flag 'timeMultiple'
- query out_times: Maya (2, 4, 10), ours not reached
- query out_vals: Maya (0.5, 1.5, -1), ours not reached
- box translateZ: Maya 0.5, ours 0.3
- box rotate_pivot_wsZ: Maya 0.5, ours 0.3
- box world position: Maya (0, 0, 0.5), ours (0, -2.265e-08, 0.3)
- boxShape: 8 of 8 vertices differ (max 0.2 cm)
-   vertex 0: Maya (-0.5, -0.5, 1), ours (-0.5, -0.5, 0.8)
-   vertex 1: Maya (0.5, -0.5, 1), ours (0.5, -0.5, 0.8)
-   vertex 6: Maya (-0.5, -0.5, 0), ours (-0.5, -0.5, -0.2)
-   vertex 7: Maya (0.5, -0.5, 0), ours (0.5, -0.5, -0.2)
-   vertex 2: Maya (-0.5, 0.5, 1), ours (-0.5, 0.5, 0.8)
-   vertex 3: Maya (0.5, 0.5, 1), ours (0.5, 0.5, 0.8)
-   vertex 4: Maya (-0.5, 0.5, 0), ours (-0.5, 0.5, -0.2)
-   vertex 5: Maya (0.5, 0.5, 0), ours (0.5, 0.5, -0.2)
- box.translateZ key times: Maya (2, 4, 10), ours (1, 4, 9)
- box.translateZ key values: Maya (0.5, 1.5, -1), ours (0.3, 1.74, -0.8)
- box.translateZ in-between values differ on 9 frames (worst frame 10: Maya -1, ours None)

- note: snapKey is not in the kit's cmds shim: run through the harness stand-in allset.time_keys SNAP (Key > Snap Keys, time multiple 1)
- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 568_ge_value_relative_multi: PASS

keyframe -edit -relative -valueChange 2 on keys 2-3 (index range) of four keys; others unchanged.

Issues: #192


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 569_ge_value_absolute_multi: PASS

keyframe -edit -absolute -valueChange 5 on the keys in time range 3-8, and -relative -timeChange 2 on all keys.

Issues: #192


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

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

### 575_df_delta_mush: FAIL

Deform > Delta Mush (deltaMush, defaults) after a cluster that lifts one corner of a subdivided plane: deformed
positions (the mush smooths the deformation, not the rest shape).

Issues: #112

- error in ours: ValueError: No object matches name: deltaMush1
- query out_defaults: Maya (10, 0.5, 0, 0, 1), ours not reached
- query out_hist: Maya ('deltaMush1', 'lift'), ours not reached
- sheetShape: 21 of 49 vertices differ (max 0.008456 cm)
-   vertex 23: Maya (-0.6667, 0.1324, -8.138e-10), ours (-0.6667, 0.1408, 1.063e-08)
-   vertex 24: Maya (4.698e-10, 0.0734, -1.27e-10), ours (0, 0.0815, 6.151e-09)
-   vertex 17: Maya (1.355e-09, 0.1734, 0.6667), ours (0, 0.1806, 0.6667)
-   vertex 18: Maya (0.6667, 0.0626, 0.6667), ours (0.6667, 0.0686, 0.6667)
-   vertex 22: Maya (-1.3333, 0.1248, -9.229e-10), ours (-1.3333, 0.1306, 9.86e-09)
-   vertex 30: Maya (-0.6667, 0.0383, -0.6667), ours (-0.6667, 0.044, -0.6667)
-   vertex 16: Maya (-0.6667, 0.3567, 0.6667), ours (-0.6667, 0.3623, 0.6667)
-   vertex 25: Maya (0.6667, 0.0276, -2.494e-11), ours (0.6667, 0.0328, 2.479e-09)
-   ... 13 more
- sheetShape history: Maya deltaMush1, lift, polyPlane1, ours lift, deltaMush1, polyPlane1
- selection: Maya ['deltaMush1'], ours ['sheet']

- note: deltaMush is not in the kit's cmds shim: run through the harness stand-in allset.deformer DELTA_MUSH (Deform > Delta Mush); flags set with setAttr afterwards

### 576_df_delta_mush_iter: FAIL

deltaMush -smoothingIterations 20 -smoothingStep 0.8 on a bent cylinder (nonLinear bend 60 deg under it).

Issues: #112

- error in ours: ValueError: No object matches name: deltaMush1
- query out_attrs: Maya (20, 0.8), ours not reached
- bend1Handle shape: Maya 'bend1HandleShape', ours None
- bend1Handle shape_type: Maya 'deformBend', ours None
- tubeShape: 104 of 104 vertices differ (max 0.194 cm)
-   vertex 48: Maya (0.6495, -2.975e-08, -0.3355), ours (0.4561, 2.6e-08, -0.3506)
-   vertex 54: Maya (0.6495, -2.84e-08, 0.3355), ours (0.4561, -2.693e-08, 0.3506)
-   vertex 103: Maya (1.7158, 2.356, -0.0133), ours (1.7447, 2.1658, 1.635e-07)
-   vertex 7: Maya (1.7157, -2.3561, 2.412e-07), ours (1.7447, -2.1658, -1.635e-07)
-   vertex 99: Maya (0.8645, 2.8854, -0.0272), ours (1.0535, 2.879, 2.174e-07)
-   vertex 3: Maya (0.8651, -2.8857, -2.567e-07), ours (1.0535, -2.879, -2.174e-07)
-   vertex 40: Maya (0.6796, -0.4075, -0.3352), ours (0.4927, -0.4186, -0.3506)
-   vertex 62: Maya (0.6794, 0.4075, 0.3355), ours (0.4927, 0.4186, 0.3506)
-   ... 96 more
- tubeShape history: Maya deltaMush1, bend1, polyCylinder1, ours bend1, deltaMush1, polyCylinder1
- selection: Maya ['deltaMush1'], ours ['tube']

- note: deltaMush is not in the kit's cmds shim: run through the harness stand-in allset.deformer DELTA_MUSH (Deform > Delta Mush); flags set with setAttr afterwards

### 577_df_tension: FAIL

Deform > Tension (tension, defaults) on a plane stretched by a cluster: positions and default attributes.

Issues: #112

- error in ours: ValueError: No object matches name: tension1
- query out_defaults: Maya (10, 1, 0, 0, 1, 1), ours not reached
- sheetShape: 9 of 25 vertices differ (max 0.1512 cm)
-   vertex 12: Maya (0, -4.979e-17, 0.3694), ours (0, -1.648e-08, 0.2182)
-   vertex 7: Maya (0, -2.578e-16, 1.6506), ours (0, -1.16e-07, 1.536)
-   vertex 11: Maya (-0.9497, -3.128e-17, 0.2659), ours (-1.0068, -1.616e-08, 0.214)
-   vertex 13: Maya (0.9497, -3.128e-17, 0.2659), ours (1.0068, -1.616e-08, 0.214)
-   vertex 6: Maya (-1.0599, -2.493e-16, 1.5869), ours (-1.0353, -1.148e-07, 1.521)
-   vertex 8: Maya (1.0599, -2.493e-16, 1.5869), ours (1.0353, -1.148e-07, 1.521)
-   vertex 17: Maya (0, 1.958e-16, -0.8665), ours (0, 7.064e-08, -0.9357)
-   vertex 16: Maya (-0.9607, 2.014e-16, -0.8938), ours (-1.0004, 7.07e-08, -0.9365)
-   ... 1 more
- sheetShape history: Maya tension1, pull, polyPlane1, ours pull, tension1, polyPlane1
- selection: Maya ['tension1'], ours ['sheet']

- note: tension is not in the kit's cmds shim: run through the harness stand-in allset.deformer_tss TENSION (Deform > Tension)

### 578_df_shrink_wrap: FAIL

Deform > Shrink Wrap (CreateShrinkWrap, default options): a 6x6 plane above a sphere wrapped onto it.

Issues: #112

- query out_proj: Maya (0), ours ()
- query out_sw: Maya ('shrinkWrap1'), ours ()
- wrappedShape: 24 of 25 vertices differ (max 1.64 cm)
-   vertex 0: Maya (-0.5532, 0.5532, 0.5532), ours (-1.5, 1.5, 1.5)
-   vertex 4: Maya (0.5532, 0.5532, 0.5532), ours (1.5, 1.5, 1.5)
-   vertex 20: Maya (-0.5532, 0.5532, -0.5532), ours (-1.5, 1.5, -1.5)
-   vertex 24: Maya (0.5532, 0.5532, -0.5532), ours (1.5, 1.5, -1.5)
-   vertex 5: Maya (-0.6545, 0.6545, 0.3273), ours (-1.5, 1.5, 0.75)
-   vertex 3: Maya (0.3273, 0.6545, 0.6545), ours (0.75, 1.5, 1.5)
-   vertex 21: Maya (-0.3273, 0.6545, -0.6545), ours (-0.75, 1.5, -1.5)
-   vertex 19: Maya (0.6545, 0.6545, -0.3273), ours (1.5, 1.5, -0.75)
-   ... 16 more
- wrappedShape history: Maya shrinkWrap1, polyPlane1, polySphere1, ours shrinkWrap1, polyPlane1

- note: mel:CreateShrinkWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)

### 579_df_proximity_wrap: FAIL

Deform > Proximity Wrap (proximityWrap + -addDrivers): a dense plane driven by a 1x1 plane whose corner moves.

Issues: #112

- error in ours: RuntimeError: No object matches name: proximityWrap1
- query out_type: Maya 'proximityWrap', ours not reached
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
- drivenShape history: Maya proximityWrap1, polyPlane1, polyPlane2, ours proximityWrap1, polyPlane1
- selection: Maya ['driver'], ours ['driver', 'driven']

- note: proximityWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer PROXIMITY_WRAP (Deform > Proximity Wrap) at -addDrivers

### 580_df_soft_mod: FAIL

Deform > Soft Modification (softMod -falloffRadius 2 at the plane centre): handle moved up 1.

Issues: #112

- error in ours: ValueError: No object matches name: softMod1
- query out_attrs: Maya (2, 0, False), ours not reached
- softMod1Handle rotateOrder: Maya 'xyz', ours 'xzy'

- note: softMod is not in the kit's cmds shim: run through the harness stand-in allset.soft_mod (Deform > Soft Modification); -falloffCenter places the handle

### 581_df_soft_mod_offcenter: FAIL

softMod with falloffCenter (2, 0, 1), radius 1.5, handle translate (0, 0.5, 0) and rotate (0, 0, 20).

Issues: #112

- softMod1Handle rotateOrder: Maya 'xyz', ours 'xzy'
- softMod1Handle rotate_pivot_wsX: Maya 2, ours 0; rotate_pivot_wsZ: Maya 1, ours -0
- softMod1Handle world position: Maya (0.1206, -0.184, 0), ours (0, 0.5, 3.775e-08)
- sheetShape: 25 of 169 vertices differ (max 0.6946 cm)
-   vertex 62: Maya (2, 0.5, 1), ours (1.8794, 1.184, 1)
-   vertex 61: Maya (1.517, 0.2456, 1), ours (1.4321, 0.7606, 1)
-   vertex 63: Maya (2.483, 0.5044, 1), ours (2.3868, 1.0174, 1)
-   vertex 75: Maya (2, 0.375, 0.5), ours (1.9094, 0.889, 0.5)
-   vertex 49: Maya (2, 0.375, 1.5), ours (1.9094, 0.889, 1.5)
-   vertex 74: Maya (1.509, 0.1779, 0.5), ours (1.4507, 0.5518, 0.5)
-   vertex 48: Maya (1.509, 0.1779, 1.5), ours (1.4507, 0.5518, 1.5)
-   vertex 76: Maya (2.491, 0.367, 0.5), ours (2.4179, 0.7381, 0.5)
-   ... 17 more

- note: softMod is not in the kit's cmds shim: run through the harness stand-in allset.soft_mod (Deform > Soft Modification); -falloffCenter places the handle

### 582_df_wrap_move_driver: FAIL

Deform > Wrap (CreateWrap) then the driver transform is moved and scaled: deformed positions.

Issues: #112

- query out_wrap: Maya ('wrap1'), ours ()
- transforms missing in ours: driverBase
- mesh driverBaseShape missing in ours
- drivenShape history: Maya wrap1, polyCube1, polyCube2, ours wrap1, polyCube1

- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 583_df_jiggle: FAIL

Deform > Jiggle (CreateJiggleDeformer, defaults) on a cube keyed 0 -> 5 in X over frames 1-5; frames stepped 1..8,
vtx[0] sampled on every frame (playback).

Issues: #112

- error in ours: ValueError: No object matches name: jiggle1
- query out_attrs: Maya (0.5, 0.5, 1), ours not reached
- query out_jiggle: Maya ('jiggle1'), ours ()
- boxShape history: Maya jiggle1, polyCube1, time1, jiggle1Cache, ours jiggle1, polyCube1
- selection: Maya ['jiggle1Cache'], ours ['box']

- note: mel:CreateJiggleDeformer is not in the kit's cmds shim: run through the harness stand-in allset.jiggle (Deform > Jiggle)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 584_df_deformer_counts: FAIL

Deformer stack on one plane: cluster, deltaMush, softMod; listHistory deformers order and counts by type.

Issues: #112, #129

- query out_counts: Maya (1, 1, 1), ours (0, 0, 0)
- query out_stack: Maya ('softMod1', 'deltaMush1', 'c1'), ours ()
- softMod1Handle rotateOrder: Maya 'xyz', ours 'xzy'
- softMod1Handle rotate_pivot_wsX: Maya -2, ours 0; rotate_pivot_wsZ: Maya -2, ours -0
- sheetShape: 9 of 25 vertices differ (max 0.01029 cm)
-   vertex 12: Maya (0, 0.0621, 0), ours (0, 0.0518, 3.911e-09)
-   vertex 7: Maya (0, 0.043, 1), ours (0, 0.0363, 1)
-   vertex 11: Maya (-1, 0.043, 0), ours (-1, 0.0363, 2.739e-09)
-   vertex 13: Maya (1, 0.043, 0), ours (1, 0.0363, 2.739e-09)
-   vertex 17: Maya (0, 0.043, -1), ours (0, 0.0363, -1)
-   vertex 6: Maya (-1, 0.0298, 1), ours (-1, 0.0254, 1)
-   vertex 8: Maya (1, 0.0298, 1), ours (1, 0.0254, 1)
-   vertex 16: Maya (-1, 0.0298, -1), ours (-1, 0.0254, -1)
-   ... 1 more
- sheetShape history: Maya softMod1, deltaMush1, c1, polyPlane1, ours c1, deltaMush1, softMod1, polyPlane1

- note: deltaMush is not in the kit's cmds shim: run through the harness stand-in allset.deformer DELTA_MUSH (Deform > Delta Mush); flags set with setAttr afterwards
- note: softMod is not in the kit's cmds shim: run through the harness stand-in allset.soft_mod (Deform > Soft Modification); -falloffCenter places the handle

### 585_df_tension_bulge: FAIL

Deform > Tension, then squashConstraint 0.5 / inwardConstraint 0.3 (setAttr), on a cylinder squashed by moving a
cluster on its top ring down 1.

Issues: #112

- error in ours: ValueError: No object matches name: tension1
- query out_attrs: Maya (0.5, 0.3), ours not reached
- tubeShape: 40 of 40 vertices differ (max 0.6012 cm)
-   vertex 24: Maya (1.0113, 0.876, -1.0113), ours (0.9726, 0.9758, -0.4196)
-   vertex 26: Maya (-1.0113, 0.876, -1.0113), ours (-0.4196, 0.9758, -0.9726)
-   vertex 28: Maya (-1.0113, 0.876, 1.0113), ours (-0.9726, 0.9758, 0.4196)
-   vertex 30: Maya (1.0113, 0.876, 1.0113), ours (0.4196, 0.9758, 0.9726)
-   vertex 25: Maya (-1.118e-08, 0.876, -1.4301), ours (0.3909, 0.9734, -0.9876)
-   vertex 27: Maya (-1.4301, 0.876, -4.005e-08), ours (-0.9876, 0.9734, -0.3909)
-   vertex 31: Maya (1.4301, 0.876, 1.946e-07), ours (0.9876, 0.9734, 0.3909)
-   vertex 29: Maya (-1.76e-07, 0.876, 1.4301), ours (-0.3909, 0.9734, 0.9876)
-   ... 32 more
- tubeShape history: Maya tension1, topRing, polyCylinder1, ours topRing, tension1, polyCylinder1
- selection: Maya ['tension1'], ours ['tube']

- note: tension is not in the kit's cmds shim: run through the harness stand-in allset.deformer_tss TENSION (Deform > Tension)

### 590_al_create: FAIL

Animation layers: animLayer creates BaseAnimation as the root; two layers; -q -root / -children / parent.

Issues: #111, #143

- unsupported: animLayer
- query out_children: Maya ('layerA', 'layerB'), ours not reached
- query out_names: Maya ('layerA', 'layerB'), ours not reached
- query out_parent: Maya 'BaseAnimation', ours not reached
- query out_root: Maya 'BaseAnimation', ours not reached
- query out_type: Maya 'animLayer', ours not reached
- query out_weights: Maya (1, 1), ours not reached

### 591_al_add_object: FAIL

animLayer -edit -addSelectedObjects: a cube's keyable channels join the layer (animLayer -q -attribute).

Issues: #111, #143

- unsupported: animLayer
- query out_attrs: Maya ('box.rotateX', 'box.rotateY', 'box.rotateZ', 'box.scaleX', 'box.scaleY', 'box.scaleZ', 'box.translateX', 'box.translateY', 'box.translateZ', 'box.visibility'), ours not reached
- query out_layers: Maya ('layerA', 'BaseAnimation'), ours not reached

### 592_al_key_on_layer: FAIL

Keys on an additive layer: base translateY 0 -> 4 over 1-10, layer translateY +2 at 1 and 10; evaluated values.

Issues: #111, #143

- unsupported: animLayer
- query out_samples: Maya {'1': 2.0, '5': 2.0, '10': 2.0}, ours not reached
- box translateY: Maya 2, ours 0
- box rotate_pivot_wsY: Maya 2, ours 0
- box world position: Maya (0, 2, 0), ours (0, 0, 0)
- boxShape: 8 of 8 vertices differ (max 2 cm)
-   vertex 0: Maya (-0.5, 1.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 1: Maya (0.5, 1.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 2: Maya (-0.5, 2.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (0.5, 2.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.5, 1.5, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (0.5, 1.5, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 4: Maya (-0.5, 2.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (0.5, 2.5, -0.5), ours (0.5, 0.5, -0.5)
- animation box.translateY only in ours
- current time: Maya 5.0, ours 1.0

### 593_al_weight: FAIL

Layer weight 0.5 on an additive layer (+4 in X): evaluated translateX halves the layer offset; weight query.

Issues: #111, #143

- unsupported: animLayer
- query out_tx: Maya 2.5, ours not reached
- query out_weight: Maya 0.5, ours not reached
- box translateX: Maya 2.5, ours 1
- box rotate_pivot_wsX: Maya 2.5, ours 1
- box world position: Maya (2.5, 0, 0), ours (1, 0, 0)
- boxShape: 8 of 8 vertices differ (max 1.5 cm)
-   vertex 1: Maya (3, -0.5, 0.5), ours (1.5, -0.5, 0.5)
-   vertex 3: Maya (3, 0.5, 0.5), ours (1.5, 0.5, 0.5)
-   vertex 5: Maya (3, 0.5, -0.5), ours (1.5, 0.5, -0.5)
-   vertex 7: Maya (3, -0.5, -0.5), ours (1.5, -0.5, -0.5)
-   vertex 0: Maya (2, -0.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 2: Maya (2, 0.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 4: Maya (2, 0.5, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 6: Maya (2, -0.5, -0.5), ours (0.5, -0.5, -0.5)
- animation box.translateX only in ours

### 594_al_mute: FAIL

Mute an additive layer (animLayer -mute): evaluated value back to the base; unmute restores it.

Issues: #111, #143

- unsupported: animLayer
- query out_muted: Maya 10, ours not reached
- query out_on: Maya 30, ours not reached
- query out_unmuted: Maya 30, ours not reached
- box rotateY: Maya 30, ours 10
- box world matrix axes: Maya (0.866, 0, -0.5, 0, 0, 1, 0, 0, 0.5, 0, 0.866), ours (0.9848, 1.311e-08, -0.1736, 0, -1.311e-08, 1, 1.147e-09, 0, 0.1736, 1.147e-09, 0.9848)
- boxShape: 8 of 8 vertices differ (max 0.2456 cm)
-   vertex 3: Maya (0.683, 0.5, 0.183), ours (0.5792, 0.5, 0.4056)
-   vertex 6: Maya (-0.683, -0.5, -0.183), ours (-0.5792, -0.5, -0.4056)
-   vertex 0: Maya (-0.183, -0.5, 0.683), ours (-0.4056, -0.5, 0.5792)
-   vertex 5: Maya (0.183, 0.5, -0.683), ours (0.4056, 0.5, -0.5792)
-   vertex 2: Maya (-0.183, 0.5, 0.683), ours (-0.4056, 0.5, 0.5792)
-   vertex 7: Maya (0.183, -0.5, -0.683), ours (0.4056, -0.5, -0.5792)
-   vertex 1: Maya (0.683, -0.5, 0.183), ours (0.5792, -0.5, 0.4056)
-   vertex 4: Maya (-0.683, 0.5, -0.183), ours (-0.5792, 0.5, -0.4056)
- animation box.rotateY only in ours

### 595_al_override: FAIL

Override layer (animLayer -override): layer key 7 replaces the base translateZ 3; weight 0.25 blends them.

Issues: #111, #143

- unsupported: animLayer
- query out_full: Maya 7, ours not reached
- query out_override: Maya True, ours not reached
- query out_quarter: Maya 4, ours not reached
- box translateZ: Maya 4, ours 3
- box rotate_pivot_wsZ: Maya 4, ours 3
- box world position: Maya (0, 0, 4), ours (0, -2.265e-07, 3)
- boxShape: 8 of 8 vertices differ (max 1 cm)
-   vertex 2: Maya (-0.5, 0.5, 4.5), ours (-0.5, 0.5, 3.5)
-   vertex 3: Maya (0.5, 0.5, 4.5), ours (0.5, 0.5, 3.5)
-   vertex 0: Maya (-0.5, -0.5, 4.5), ours (-0.5, -0.5, 3.5)
-   vertex 1: Maya (0.5, -0.5, 4.5), ours (0.5, -0.5, 3.5)
-   vertex 4: Maya (-0.5, 0.5, 3.5), ours (-0.5, 0.5, 2.5)
-   vertex 5: Maya (0.5, 0.5, 3.5), ours (0.5, 0.5, 2.5)
-   vertex 6: Maya (-0.5, -0.5, 3.5), ours (-0.5, -0.5, 2.5)
-   vertex 7: Maya (0.5, -0.5, 3.5), ours (0.5, -0.5, 2.5)
- animation box.translateZ only in ours

### 596_cs_character_create: FAIL

Key > Create Character Set (character) on a cube with -excludeScale -excludeVisibility; members query.

Issues: #103, #104

- unsupported: character
- query out_members: Maya ('box.rotateX', 'box.rotateY', 'box.rotateZ', 'box.translateX', 'box.translateY', 'box.translateZ'), ours not reached
- query out_name: Maya 'hero', ours not reached
- query out_type: Maya 'character', ours not reached

### 597_cs_character_key: FAIL

setKeyframe on a character set keys every member attribute; keys moved by keyframe; evaluated translateX.

Issues: #103, #104

- unsupported: character
- query out_count: Maya 6, ours not reached
- query out_keyed: Maya ('hero_box_rotateY', 'hero_box_translateX', 'hero_box_translateY'), ours not reached
- current time: Maya 5.0, ours 1.0

### 598_cs_character_add_remove: FAIL

character -add / -remove of attributes and a second object; members query after each.

Issues: #103, #104

- unsupported: character
- query out_added: Maya ('boxA.translateX', 'boxA.translateY', 'boxB.rotateZ'), ours not reached
- query out_removed: Maya ('boxA.translateY', 'boxB.rotateZ'), ours not reached

### 600_cn_geometry: FAIL

Constrain > Geometry (geometryConstraint): a locator at (3, 4, 0) snaps to the closest point of a sphere.

Issues: #106

- stick translateX: Maya 1.1111, ours 3; translateY: Maya 1.6629, ours 4
- constraints (owner, type): Maya [('stick', 'geometryConstraint')], ours [('stick', 'SHRINKWRAP')]

- note: geometryConstraint is not in the kit's cmds shim: run through the harness stand-in allset.constrain SHRINKWRAP (Constrain > Geometry)
- note: constraint names: Maya ['stick_geometryConstraint1'], ours ['Shrinkwrap']

### 601_cn_geometry_plane: FAIL

geometryConstraint to a plane: a keyed locator (moving in Y) stays on the plane; sampled frames.

Issues: #106

- stick translateX: Maya 1.6821, ours 0.085; translateY: Maya 0.6122, ours 5
- constraints (owner, type): Maya [('stick', 'geometryConstraint')], ours [('stick', 'SHRINKWRAP')]
- stick.translateX in-between values differ on 10 frames (worst frame 1: Maya -1.5693, ours -2)
- stick.translateY in-between values differ on 1 frames (worst frame 1: Maya 1.1255, ours 5)

- note: geometryConstraint is not in the kit's cmds shim: run through the harness stand-in allset.constrain SHRINKWRAP (Constrain > Geometry)
- note: constraint names: Maya ['stick_geometryConstraint1'], ours ['Shrinkwrap']
- note: stick.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: stick.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 602_cn_normal: FAIL

Constrain > Normal (normalConstraint, aim (0, 1, 0), worldUpType vector): a cone placed on a sphere by a
geometry constraint is aligned to its normal.

Issues: #106

- transforms only in ours: spike_normalConstraint1Aim
- spike translateX: Maya 1.2746, ours 2; translateY: Maya 1.3612, ours 2; translateZ: Maya 0.6995, ours 1
- spikeShape history: Maya polyCone1, ours polyCone1, Shrinkwrap, spike_normalConstraint1
- constraints (owner, type): Maya [('spike', 'geometryConstraint'), ('spike', 'normalConstraint')], ours [('spike', 'SHRINKWRAP'), ('spike', 'aimConstraint')]

- note: geometryConstraint is not in the kit's cmds shim: run through the harness stand-in allset.constrain SHRINKWRAP (Constrain > Geometry)
- note: normalConstraint is not in the kit's cmds shim: run through the harness stand-in allset.normal_constraint (Constrain > Normal)
- note: constraint names: Maya ['spike_geometryConstraint1', 'spike_normalConstraint1'], ours ['Normal Constraint ball', 'Shrinkwrap']

### 603_cn_tangent: FAIL

Constrain > Tangent (tangentConstraint): a cube near a cubic curve is aimed along the tangent at the closest
curve point (aim (1, 0, 0), up (0, 1, 0), world up vector).

Issues: #106

- transforms only in ours: rider_tangentConstraint1Aim
- riderShape history: Maya polyCube1, ours polyCube1, rider_tangentConstraint1
- constraints (owner, type): Maya [('rider', 'tangentConstraint')], ours [('rider', 'aimConstraint')]

- note: tangentConstraint is not in the kit's cmds shim: run through the harness stand-in allset.tangent_constraint (Constrain > Tangent)
- note: constraint names: Maya ['rider_tangentConstraint1'], ours ['Tangent Constraint path']

### 604_cn_pole_vector_rp: PASS

IK RP handle + poleVectorConstraint: moving the pole locator flips the elbow plane; elbow world position.

Issues: #106


### 605_cn_parent_multi_weights: FAIL

parentConstraint with two targets, weight 1 and 3 (-w on the second call): the result sits 3/4 of the way.

Issues: #106

- box rotateY: Maya 68.4018, ours 67.5
- box world matrix axes: Maya (0.3681, 0, -0.9298, 0, 0, 1, 0, 0, 0.9298, 0, 0.3681), ours (0.3827, 6.975e-08, -0.9239, 0, -6.975e-08, 1, 4.661e-08, 0, 0.9239, 4.661e-08, 0.3827)
- boxShape: 8 of 8 vertices differ (max 0.01113 cm)
-   vertex 2: Maya (6.2808, 3.5, 0.6489), ours (6.2706, 3.5, 0.6533)
-   vertex 0: Maya (6.2808, 2.5, 0.6489), ours (6.2706, 2.5, 0.6533)
-   vertex 3: Maya (6.6489, 3.5, -0.2808), ours (6.6533, 3.5, -0.2706)
-   vertex 1: Maya (6.6489, 2.5, -0.2808), ours (6.6533, 2.5, -0.2706)
-   vertex 7: Maya (5.7192, 2.5, -0.6489), ours (5.7294, 2.5, -0.6533)
-   vertex 6: Maya (5.3511, 2.5, 0.2808), ours (5.3467, 2.5, 0.2706)
-   vertex 5: Maya (5.7192, 3.5, -0.6489), ours (5.7294, 3.5, -0.6533)
-   vertex 4: Maya (5.3511, 3.5, 0.2808), ours (5.3467, 3.5, 0.2706)
- boxShape history: Maya polyCube1, ours polyCube1, box_parentConstraint1, box_parentConstraint2
- constraints (owner, type): Maya [('box', 'parentConstraint')], ours [('box', 'parentConstraint'), ('box', 'parentConstraint')]

- note: constraint names: Maya ['box_parentConstraint1'], ours ['box_parentConstraint1', 'box_parentConstraint1 1']

### 606_cn_parent_weight_edit: FAIL

parentConstraint -edit -weight 0 on one of two targets: the object snaps to the other; weight aliases read back.

Issues: #106

- query out_mid: Maya (2, 0, 1), ours (1, 0, 1)
- boxShape history: Maya polyCube1, ours polyCube1, box_parentConstraint1, box_parentConstraint2
- constraints (owner, type): Maya [('box', 'parentConstraint')], ours [('box', 'parentConstraint'), ('box', 'parentConstraint')]

- note: constraint names: Maya ['box_parentConstraint1'], ours ['box_parentConstraint1', 'box_parentConstraint1 1']

### 607_cn_weight_keying: FAIL

Keyed constraint weights (space switch): W0 1 -> 0 and W1 0 -> 1 over frames 1-10; sampled positions.

Issues: #106

- error in ours: ValueError: No object matches name: box_pointConstraint1
- query out_aliases: Maya ('tgtAW0', 'tgtBW1'), ours not reached
- query out_samples: Maya {'1': [0.0, 0.0, 0.0], '4': [2.5925925925925926, 0.0, 0.0], '10': [10.0, 0.0, 0.0]}, ours not reached
- box translateX: Maya 2.5926, ours 5
- box rotate_pivot_wsX: Maya 2.5926, ours 5
- box world position: Maya (2.5926, 0, 0), ours (5, 0, 0)
- boxShape: 8 of 8 vertices differ (max 2.407 cm)
-   vertex 0: Maya (2.0926, -0.5, 0.5), ours (4.5, -0.5, 0.5)
-   vertex 2: Maya (2.0926, 0.5, 0.5), ours (4.5, 0.5, 0.5)
-   vertex 4: Maya (2.0926, 0.5, -0.5), ours (4.5, 0.5, -0.5)
-   vertex 6: Maya (2.0926, -0.5, -0.5), ours (4.5, -0.5, -0.5)
-   vertex 1: Maya (3.0926, -0.5, 0.5), ours (5.5, -0.5, 0.5)
-   vertex 3: Maya (3.0926, 0.5, 0.5), ours (5.5, 0.5, 0.5)
-   vertex 5: Maya (3.0926, 0.5, -0.5), ours (5.5, 0.5, -0.5)
-   vertex 7: Maya (3.0926, -0.5, -0.5), ours (5.5, -0.5, -0.5)
- boxShape history: Maya polyCube1, ours polyCube1, box_pointConstraint1, box_pointConstraint2
- constraints (owner, type): Maya [('box', 'pointConstraint')], ours [('box', 'pointConstraint'), ('box', 'pointConstraint')]
- current time: Maya 4.0, ours 1.0

- note: constraint names: Maya ['box_pointConstraint1'], ours ['box_pointConstraint1', 'box_pointConstraint1 1']

### 608_cn_point_three_targets: FAIL

pointConstraint with three targets and weights 1 / 2 / 1 (-weight per call); position and weight aliases.

Issues: #106

- p0 shape: Maya 'p0Shape', ours 'pShape0'
- p1 shape: Maya 'p1Shape', ours 'pShape1'
- p2 shape: Maya 'p2Shape', ours 'pShape2'
- boxShape history: Maya polyCube1, ours polyCube1, box_pointConstraint1, box_pointConstraint2, box_pointConstraint3
- constraints (owner, type): Maya [('box', 'pointConstraint')], ours [('box', 'pointConstraint'), ('box', 'pointConstraint'), ('box', 'pointConstraint')]

- note: constraint names: Maya ['box_pointConstraint1'], ours ['box_pointConstraint1', 'box_pointConstraint1 1', 'box_pointConstraint1 2']

### 609_cn_orient_two_targets: FAIL

orientConstraint with two targets (ry 0 and ry 90, rx 40 on the second), equal weights; interpType default.

Issues: #106

- error in ours: ValueError: No attribute 'interpType' on box_orientConstraint1
- query out_interp: Maya 1, ours not reached
- boxShape history: Maya polyCube1, ours polyCube1, box_orientConstraint1, box_orientConstraint2
- constraints (owner, type): Maya [('box', 'orientConstraint')], ours [('box', 'orientConstraint'), ('box', 'orientConstraint')]

- note: constraint names: Maya ['box_orientConstraint1'], ours ['box_orientConstraint1', 'box_orientConstraint1 1']

### 610_cn_parent_offset_multi: FAIL

parentConstraint -maintainOffset with two rotated targets; then A moved up 3 and B's
rotateY set to 30: blended world matrix.

Issues: #106

- query out_m: Maya (0.983, -0.017, -0.183, 0, -0.017, 0.983, -0.183, 0, 0.183, 0.183, 0.9659, 0, 0.3108, 2.8108, 1.6401, 1), ours (0.983, -0.017, -0.183, 0, -0.017, 0.983, -0.183, 0, 0.183, 0.183, 0.9659, 0, 0.2103, 4.2103, 1.1098, 1)
- box translateX: Maya 0.3108, ours 0.2103; translateY: Maya 2.8108, ours 4.2103; translateZ: Maya 1.6401, ours 1.1098
- box rotate_pivot_wsX: Maya 0.3108, ours 0.2103; rotate_pivot_wsY: Maya 2.8108, ours 4.2103; rotate_pivot_wsZ: Maya 1.6401, ours 1.1098
- box world position: Maya (0.3108, 2.8108, 1.6401), ours (0.2103, 4.2103, 1.1098)
- boxShape: 8 of 8 vertices differ (max 1.5 cm)
-   vertex 2: Maya (-0.0977, 3.4023, 2.1231), ours (-0.1982, 4.8018, 1.5928)
-   vertex 5: Maya (0.7022, 3.2022, 0.9741), ours (0.6017, 4.6017, 0.4438)
-   vertex 6: Maya (-0.2637, 2.2363, 1.3402), ours (-0.3642, 3.6358, 0.8098)
-   vertex 7: Maya (0.7192, 2.2192, 1.1572), ours (0.6188, 3.6188, 0.6268)
-   vertex 4: Maya (-0.2808, 3.2192, 1.1572), ours (-0.3812, 4.6188, 0.6268)
-   vertex 1: Maya (0.9023, 2.4023, 2.1231), ours (0.8018, 3.8018, 1.5928)
-   vertex 3: Maya (0.8852, 3.3852, 1.9401), ours (0.7847, 4.7847, 1.4097)
-   vertex 0: Maya (-0.0807, 2.4193, 2.3061), ours (-0.1812, 3.8188, 1.7758)
- boxShape history: Maya polyCube1, ours polyCube1, box_parentConstraint1, box_parentConstraint2
- constraints (owner, type): Maya [('box', 'parentConstraint')], ours [('box', 'parentConstraint'), ('box', 'parentConstraint')]

- note: constraint names: Maya ['box_parentConstraint1'], ours ['box_parentConstraint1', 'box_parentConstraint1 1']

### 611_cn_aim_up_object: FAIL

aimConstraint with worldUpType object (up object locator above-left) and aim (0, 0, 1).

Issues: #106

- boxShape history: Maya polyCube1, ours polyCube1, box_aimConstraint1
