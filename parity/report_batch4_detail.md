# Maya parity report

Generated 2026-11-24T16:42:17. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T16:33:02).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 400_wf_table | FAIL | 14 | adapter |  |
| 401_wf_mug | FAIL | 10 |  |  |
| 402_wf_uv_box | FAIL | 7 |  |  |
| 403_wf_arm_rig | FAIL | 4 |  |  |
| 404_wf_bouncing_ball | PASS | 0 |  |  |
| 405_wf_camera_move | FAIL | 4 |  |  |
| 406_wf_housekeeping | FAIL | 8 | adapter |  |
| 407_wf_duplicate_array | FAIL | 1 |  |  |
| 408_wf_mirror_geometry | FAIL | 2 | adapter |  |
| 409_wf_combine_separate | FAIL | 1 |  |  |
| 410_wf_blendshape_face | FAIL | 17 |  |  |
| 411_wf_constraint_chain | FAIL | 30 |  |  |
| 412_wf_stairs | FAIL | 1 |  |  |
| 413_wf_pillar | FAIL | 3 |  |  |
| 414_wf_blade | FAIL | 1 | adapter |  |
| 415_wf_rock | PASS | 0 |  |  |
| 416_wf_uv_cylinder | FAIL | 10 |  |  |
| 417_wf_leg_ik_sc | FAIL | 13 |  |  |
| 418_wf_retime | PASS | 0 |  |  |
| 419_wf_squash_driven | FAIL | 19 |  |  |
| 420_wf_turntable | PASS | 0 |  |  |
| 421_wf_cleanup_names | FAIL | 2 | adapter |  |
| 422_wf_mirror_rig | FAIL | 4 | adapter |  |
| 423_wf_lattice_bake | FAIL | 16 |  |  |
| 424_wf_bend_bake | PASS | 0 |  |  |
| 425_wf_cluster_anim | FAIL | 2 | adapter |  |
| 426_wf_handle_extrude_curve | FAIL | 10 | unsupported |  |
| 427_wf_door_boolean | FAIL | 2 |  |  |
| 428_wf_uv_combined_layout | FAIL | 10 |  |  |
| 429_wf_parent_hierarchy_anim | FAIL | 2 |  |  |
| 440_mn_cleanup_winged | FAIL | 4 | unsupported |  |
| 441_mn_fill_hole_two | FAIL | 1 |  |  |
| 442_mn_mirror_y_nomerge | FAIL | 2 | adapter |  |
| 443_mn_mirror_bbox_z | FAIL | 2 | adapter |  |
| 444_mn_remesh_counts | FAIL | 8 | unsupported |  |
| 445_mn_retopo_counts | FAIL | 8 | unsupported |  |
| 446_mn_harden_sphere | PASS | 0 |  |  |
| 447_mn_soften_angle30 | FAIL | 10 |  |  |
| 448_mn_conform | PASS | 0 |  |  |
| 449_mn_reverse_faces | PASS | 0 |  |  |
| 450_mn_edge_flow | FAIL | 1 | adapter |  |
| 451_mn_merge_two_center | PASS | 0 |  |  |
| 452_mn_target_weld_snap | FAIL | 1 | adapter |  |
| 453_mn_merge_d0_coincident | FAIL | 2 |  |  |
| 454_mn_bevel_segments3 | FAIL | 3 |  |  |
| 455_mn_bevel_chamfer_off | FAIL | 3 |  |  |
| 456_mn_bevel_fraction03 | FAIL | 1 |  |  |
| 457_mn_bevel_mitering | FAIL | 6 |  |  |
| 458_mn_extrude_local_translate | FAIL | 7 |  |  |
| 459_mn_extrude_divisions3 | PASS | 0 |  |  |
| 460_mn_extrude_separate_faces | FAIL | 1 |  |  |
| 461_mn_bridge_offset_curve | PASS | 0 |  |  |
| 462_mn_bridge_twist_taper | FAIL | 3 |  |  |
| 463_mn_smooth_div2 | FAIL | 2 |  |  |
| 464_mn_smooth_linear | FAIL | 7 |  |  |
| 465_mn_smooth_keep_border_off | PASS | 0 |  |  |
| 466_mn_instance_to_object | FAIL | 4 | adapter |  |
| 467_mn_smooth_preview_to_poly | FAIL | 11 | adapter |  |
| 468_mn_mirror_skin_weights | FAIL | 9 | adapter |  |
| 469_mn_normalize_weights | FAIL | 5 |  |  |
| 470_mn_prune_weights | FAIL | 12 |  |  |
| 471_mn_wrap | FAIL | 18 | unsupported |  |
| 472_mn_wire | FAIL | 14 | unsupported |  |
| 473_mn_sculpt | FAIL | 16 | unsupported |  |
| 474_mn_bake_sample_by2 | PASS | 0 |  |  |
| 475_mn_bake_preserve_outside | PASS | 0 |  |  |
| 476_mn_bake_sparse | PASS | 0 |  |  |
| 477_mn_bake_ik_joints | FAIL | 23 |  |  |
| 478_mn_mirror_skin_xy | FAIL | 9 | adapter |  |
| 479_mn_fill_hole_triangulate | FAIL | 11 |  |  |

## Details

### 400_wf_table: FAIL

Workflow: model a table. Cube 3x3 top, scale, extrude the 4 bottom corner faces into legs, bevel, smooth preview off,
move up, freeze, center pivot, rename, group.

- query out_bbox: Maya (-2, 0.35, -1, 2, 3.15, 1), ours (-2, 2.1, -1, 2, 3.15, 1)
- query out_rp: Maya (0, 1.75, 0), ours (0, 2.625, -0)
- table_geo rotate_pivot_wsY: Maya 1.75, ours 2.625
- table_grp rotate_pivot_wsY: Maya 1.75, ours 2.625
- table_geoShape: 184 of 184 vertices differ (max 1.75 cm)
-   vertex 137: Maya (-1.934, 0.355, -1), ours (-1.9333, 2.105, -1)
-   vertex 152: Maya (1.934, 0.355, -1), ours (1.9333, 2.105, -1)
-   vertex 146: Maya (-1.934, 0.355, -0.3333), ours (-1.9333, 2.105, -0.3333)
-   vertex 156: Maya (1.934, 0.355, -0.3333), ours (1.9333, 2.105, -0.3333)
-   vertex 161: Maya (-1.934, 0.355, 0.3333), ours (-1.9333, 2.105, 0.3333)
-   vertex 176: Maya (1.934, 0.355, 0.3333), ours (1.9333, 2.105, 0.3333)
-   vertex 170: Maya (-1.934, 0.355, 1), ours (-1.9333, 2.105, 1)
-   vertex 180: Maya (1.934, 0.355, 1), ours (1.9333, 2.105, 1)
-   ... 176 more

- note: displaySmoothness is not in the kit's cmds shim: run through the harness stand-in allset.smooth_preview (Display > Polygons > smooth preview 1/2/3)

### 401_wf_mug: FAIL

Workflow: model a mug. Cylinder, inset and push the top cap down for the inside, extrude two side faces twice for a
block handle, bevel the rim edges, soften edges.

- mugShape: 46 of 128 vertices differ (max 2.436 cm)
-   vertex 120: Maya (0.8635, -1, -0.4986), ours (0.4845, 1, 0.8391)
-   vertex 121: Maya (0.8717, -1, -0.4788), ours (0.4955, 0.9912, 0.8581)
-   vertex 122: Maya (0.8505, -1, -0.5155), ours (0.866, 0.97, 0.5)
-   vertex 83: Maya (0.515, 1, -0.851), ours (0.8738, -1, -0.471)
-   vertex 82: Maya (0.4845, 1, -0.8391), ours (0.8448, -1, -0.5212)
-   vertex 89: Maya (-0.5, 0.97, -0.866), ours (0.8626, -0.5, -0.498)
-   vertex 84: Maya (0.5, 0.97, -0.866), ours (0.8626, -1, -0.498)
-   vertex 123: Maya (0.8885, -0.5, -0.5225), ours (0.8391, 1, 0.4845)
-   ... 38 more

- note: mugShape: normals not compared (faces don't match)
- note: ls -sl: Maya ['mug', 'mug.e[*]'], ours ['mug', 'mug.f[12]', 'mug.f[24]']

### 402_wf_uv_box: FAIL

Workflow: UV a box. Automatic projection, sew the top to the front, cut one edge, unfold, layout.

- boxShape: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.0078, 0.4915), (0.0078, 0.0078), (0.2497, 0.0078), (0.2497, 0.4915)), ours ((0.0156, 0.4843), (0.0156, 0.0158), (0.2499, 0.0156), (0.25, 0.4844))
-   face 1 UVs: Maya ((0.2497, 0.4915), (0.2497, 0.0078), (0.4915, 0.0078), (0.4915, 0.4915)), ours ((0.25, 0.4844), (0.2499, 0.0156), (0.4843, 0.0157), (0.4843, 0.4843))
-   face 2 UVs: Maya ((0.5022, 0.4915), (0.5022, 0.0078), (0.744, 0.0078), (0.744, 0.4915)), ours ((0.9686, 0.25), (0.4999, 0.25), (0.4999, 0.0156), (0.9686, 0.0156))
-   face 3 UVs: Maya ((0.5022, 0.9837), (0.5022, 0.5), (0.744, 0.5), (0.744, 0.9837)), ours ((0.0156, 0.5001), (0.4843, 0.5001), (0.4843, 0.7344), (0.0156, 0.7344))
-   face 4 UVs: Maya ((0.0078, 0.5), (0.2497, 0.5), (0.2497, 0.7419), (0.0078, 0.7419)), ours ((0.7343, 0.7344), (0.4999, 0.7344), (0.4999, 0.5001), (0.7343, 0.5001))
-   face 5 UVs: Maya ((0.0078, 0.7503), (0.2497, 0.7503), (0.2497, 0.9922), (0.0078, 0.9922)), ours ((0.25, 0.9844), (0.0156, 0.9844), (0.0156, 0.75), (0.25, 0.75))

- note: ls -sl: Maya ['box', 'box.e[5]'], ours ['box']

### 403_wf_arm_rig: FAIL

Workflow: rig a 3-joint arm. Joints, orient xyz/yup, IK RP + pole vector, bind a cylinder (max 2 influences), set
weights with skinPercent, key the IK handle at 1 and 10, sample frame 5.

- transforms missing in ours: effector1
- transforms only in ours: ikHandle1Pole
- arm_ik type: Maya 'ikHandle', ours 'transform'
- constraints (owner, type): Maya [('arm_ik', 'poleVectorConstraint')], ours []

- note: constraint names: Maya ['arm_ik_poleVectorConstraint1'], ours []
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

### 405_wf_camera_move: FAIL

Workflow: camera move. Camera aimed at a locator (aim constraint, aim -Z), camera and target keyed, focal length
keyed; world position and rotation sampled.

- query out_samples: Maya {'1': [0.0, 5.0, 20.0, -14.036243467926484, 0.0, 0.0, 35.0], '12': [2.0803193897305996, 5.0, 18.613120406846267, -14.988279013528242, 4.68560001734836, 0.0, 37.0803193897306], '24': [7.2606744170366895, 5.0, 15.159550388642208, -17.285545893532518, 19.352824170158883, 4.213790057880653e-16, 42.26067441703669], '48': [15.0, 5.0, 10.0, -18.58966564543447, 47.72631099390624, 1.182058613731058e-15, 50.0]}, ours {'1': [0.0, 4.9999994114041435, 19.999999552965164, -104.03624615452947, 0.0, 0.0, 35.0], '12': [2.080319119684715, 4.9999994114041435, 18.61312061667917, -104.98827890218087, 4.685599416861604, 2.14159163588415e-07, 37.080318450927734], '24': [7.260674314334814, 4.999999888241291, 15.159549374292425, -107.28554472762296, 19.352825333948793, -4.524522234331505e-07, 42.26067352294922], '48': [14.999998711049578, 4.999999888241291, 10.000000730156877, -108.58966689679934, 47.72631565567928, 1.269225840964343e-06, 50.0]}
- shotCam rotateX: Maya -17.2855, ours -107.2855
- shotCam world matrix axes: Maya (0.9435, 6.939e-18, -0.3314, 0, -0.0985, 0.9548, -0.2803, 0, 0.3164, 0.2971, 0.9009), ours (0.9435, 1.757e-08, -0.3314, 0, -0.3164, -0.2971, -0.9009, 0, -0.0985, 0.9548, -0.2803)
- shotCamShape.centerOfInterest: Maya 5, ours 16.8274

- note: shotCam.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: shotCam.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: shotCam.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: shotCam_target.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 406_wf_housekeeping: FAIL

Workflow: scene housekeeping. Bevelled, moved props; delete history, freeze, rename with #, group, parent a
light-weight locator, put the group in a display layer, make a set of the props.

- query out_hist: Maya (('props_layer'), ('props_layer'), ('props_layer')), ours (None, None, None)
- crate_Shape1: same faces in the same order, 4 start at another corner
- crate_Shape2: same faces in the same order, 4 start at another corner
- crate_Shape3: same faces in the same order, 4 start at another corner
- crate_Shape1 history: Maya props_layer, ours (none)
- crate_Shape2 history: Maya props_layer, ours (none)
- crate_Shape3 history: Maya props_layer, ours (none)
- display layer props_layer: Maya {'members': ['crate_1', 'crate_2', 'crate_3', 'crates_grp'], 'visibility': True, 'displayType': 0, 'hideOnPlayback': False}, ours {'members': ['crates_grp'], 'visibility': True, 'displayType': 0, 'hideOnPlayback': False}

- note: createDisplayLayer is not in the kit's cmds shim: run through the harness stand-in allset.layer_new (Layer Editor > Create Layer)

### 407_wf_duplicate_array: FAIL

Workflow: Duplicate Special array. A step moved off-centre, duplicated 10 times with translate 0.5 Y and
rotate 36 Y relative per copy (duplicate -rr + xform -r).

- stepShape history: Maya polyCube1, ours (none)

### 408_wf_mirror_geometry: FAIL

Workflow: mirror geometry. 2x2x2 cube, -X half deleted, a vertex pulled, Mesh > Mirror across world X with merge.

- halfShape: same edges, different edge ids (20 of 48 edges)
- halfShape history: Maya polyMirror1, polyTweak1, deleteComponent1, polyCube1, ours (none)

- note: polyMirrorFace is not in the kit's cmds shim: run through the harness stand-in allset.mirror (Mesh > Mirror)

### 409_wf_combine_separate: FAIL

Workflow: combine / separate round trip. Cube, sphere and cylinder moved apart, combined, history deleted,
separated, parts renamed and ungrouped to world.

- selection: Maya [], ours ['piece_1', 'piece_2', 'piece_0']

### 410_wf_blendshape_face: FAIL

Workflow: facial blend shape setup. Sphere head, three targets (smile, blink, jawOpen) with vertex moves, blendShape,
weights keyed over 20 frames, sampled.

- error in ours: ValueError: No object matches name: face_bs
- query out_samples: Maya {'1': [0.0, 0.0, 0.0], '8': [0.873799741268158, 1.0, 0.21503134071826935], '10': [1.0, 0.25925925374031067, 0.32239392399787903], '15': [1.0, 0.0, 0.5800845623016357]}, ours not reached
- query out_targets: Maya ('smile', 'blink', 'jawOpen'), ours not reached
- headShape: 14 of 58 vertices differ (max 0.1954 cm)
-   vertex 17: Maya (0, -0.2079, -0.8365), ours (5.657e-17, -0.3827, -0.9239)
-   vertex 19: Maya (-0.9239, -0.2079, 0.0874), ours (-0.9239, -0.3827, -2.889e-08)
-   vertex 18: Maya (-0.6533, -0.2079, -0.5659), ours (-0.6533, -0.3827, -0.6533)
-   vertex 44: Maya (-0.5, 0.5571, 0.5), ours (-0.5, 0.7071, 0.5)
-   vertex 45: Maya (0, 0.5571, 0.7071), ours (-1.299e-16, 0.7071, 0.7071)
-   vertex 46: Maya (0.5, 0.5571, 0.5), ours (0.5, 0.7071, 0.5)
-   vertex 9: Maya (0, -0.7931, -0.6856), ours (4.33e-17, -0.7071, -0.7071)
-   vertex 8: Maya (0.5, -0.7931, -0.4785), ours (0.5, -0.7071, -0.5)
-   ... 6 more
- headShape blend shape weights: Maya (('blink', 1), ('jawOpen', 0.215), ('smile', 0.8738)), ours (('blink', 0), ('jawOpen', 0), ('smile', 0))
- headShape history: Maya face_bs, polySphere1, face_bs_smile, face_bs_blink, face_bs_jawOpen, ours polySphere1
- selection: Maya ['smile'], ours ['jawOpen']
- current time: Maya 8.0, ours 1.0

### 411_wf_constraint_chain: FAIL

Workflow: constraint chain. A keyed driver locator; cube A parent constraint (maintain offset), cube B point
constraint with offset, cube C orient constraint with offset; bake 1-10 (simulation), delete constraints.

- query out_samples: Maya {'1': [[1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 2.0, 0.0, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0, -2.0, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 0.984807753012208, 0.17364817766693033, 0.0, 0.0, -0.17364817766693033, 0.984807753012208, 0.0, 0.0, 0.0, 3.0, 1.0]], '4': [[0.918216106880274, 0.0, -0.39607976603915696, 0.0, 0.0, 1.0, 0.0, 0.0, 0.39607976603915696, 0.0, 0.918216106880274, 0.0, 1.5555555555555556, 2.0, 0.0, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5555555555555556, 1.0, -2.0, 1.0], [0.918216106880274, 0.0, -0.3960797660391569, 0.0, 0.0687785295834437, 0.984807753012208, 0.15944655366418284, 0.0, 0.39006242440662314, -0.17364817766693028, 0.9042663409963801, 0.0, 0.0, 0.0, 3.0, 1.0]], '10': [[2.220446049250313e-16, 0.0, -1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 2.220446049250313e-16, 0.0, 6.0, 2.0, 0.0, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 6.0, 1.0, -2.0, 1.0], [1.1102230246251565e-16, -1.387778780781446e-17, -1.0, 0.0, 0.1736481776669304, 0.984807753012208, 1.387778780781446e-17, 0.0, 0.9848077530122081, -0.1736481776669304, 1.1102230246251565e-16, 0.0, 0.0, 0.0, 3.0, 1.0]]}, ours {'1': [[1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.9999999552965166, 3.019915983061349e-07, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, -2.2649370583502838e-07, 2.9999999329447746, 1.0]], '4': [[0.9182161092758179, 5.980638206892763e-08, -0.39607977867126465, 0.0, -5.980638206892763e-08, 1.0, 1.2349019584689813e-08, 0.0, 0.39607977867126465, 1.234902669011717e-08, 0.9182161092758179, 0.0, 1.5555557856957059, 1.9999999552965166, 3.2142909126428865e-07, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5555557856957059, 0.0, 0.0, 1.0], [0.9182161092758179, 5.980638206892763e-08, -0.39607977867126465, 0.0, -5.980638206892763e-08, 1.0, 1.2349019584689813e-08, 0.0, 0.39607977867126465, 1.234902669011717e-08, 0.9182161092758179, 0.0, 1.19209286886246e-07, -2.2649370583502838e-07, 2.9999999329447746, 1.0]], '10': [[7.549790126404332e-08, 7.549790126404332e-08, -1.0, 0.0, -1.5099578831723193e-07, 1.0, 7.54978870531886e-08, 0.0, 1.0, 1.5099578831723193e-07, 7.549791547489804e-08, 0.0, 5.999999865889549, 1.9999999552965166, 3.019915983061349e-07, 1.0], [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 5.999999865889549, 0.0, 0.0, 1.0], [7.549790126404332e-08, 7.549790126404332e-08, -1.0, 0.0, -1.5099578831723193e-07, 1.0, 7.54978870531886e-08, 0.0, 1.0, 1.5099578831723193e-07, 7.549791547489804e-08, 0.0, 0.0, -2.2649370583502838e-07, 2.9999999329447746, 1.0]]}
- boxB translateY: Maya 1, ours 0; translateZ: Maya -2, ours -0
- boxB rotate_pivot_wsY: Maya 1, ours 0; rotate_pivot_wsZ: Maya -2, ours -0
- boxB world position: Maya (1.5556, 1, -2), ours (1.5556, 0, 0)
- boxC rotateX: Maya 10, ours 3.853e-07
- boxC world matrix axes: Maya (0.9182, 0, -0.3961, 0, 0.0688, 0.9848, 0.1594, 0, 0.3901, -0.1736, 0.9043), ours (0.9182, 5.981e-08, -0.3961, 0, -5.981e-08, 1, 1.235e-08, 0, 0.3961, 1.235e-08, 0.9182)
- boxBShape: 8 of 8 vertices differ (max 2.236 cm)
-   vertex 2: Maya (1.0556, 1.5, -1.5), ours (1.0556, 0.5, 0.5)
-   vertex 3: Maya (2.0556, 1.5, -1.5), ours (2.0556, 0.5, 0.5)
-   vertex 4: Maya (1.0556, 1.5, -2.5), ours (1.0556, 0.5, -0.5)
-   vertex 5: Maya (2.0556, 1.5, -2.5), ours (2.0556, 0.5, -0.5)
-   vertex 0: Maya (1.0556, 0.5, -1.5), ours (1.0556, -0.5, 0.5)
-   vertex 1: Maya (2.0556, 0.5, -1.5), ours (2.0556, -0.5, 0.5)
-   vertex 6: Maya (1.0556, 0.5, -2.5), ours (1.0556, -0.5, -0.5)
-   vertex 7: Maya (2.0556, 0.5, -2.5), ours (2.0556, -0.5, -0.5)
- boxCShape: 8 of 8 vertices differ (max 0.1233 cm)
-   vertex 4: Maya (-0.6198, 0.5792, 2.8256), ours (-0.6571, 0.5, 2.7389)
-   vertex 5: Maya (0.2985, 0.5792, 2.4296), ours (0.2611, 0.5, 2.3429)
-   vertex 7: Maya (0.2297, -0.4056, 2.2701), ours (0.2611, -0.5, 2.3429)
-   vertex 6: Maya (-0.6885, -0.4056, 2.6662), ours (-0.6571, -0.5, 2.7389)
-   vertex 3: Maya (0.6885, 0.4056, 3.3338), ours (0.6571, 0.5, 3.2611)
-   vertex 2: Maya (-0.2297, 0.4056, 3.7299), ours (-0.2611, 0.5, 3.6571)
-   vertex 1: Maya (0.6198, -0.5792, 3.1744), ours (0.6571, -0.5, 3.2611)
-   vertex 0: Maya (-0.2985, -0.5792, 3.5704), ours (-0.2611, -0.5, 3.6571)
- boxB.translateY key values: Maya (1, 1, 1, 1, 1, 1, 1, 1, 1, 1), ours (0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
- boxB.translateY in-between values differ on 10 frames (worst frame 1: Maya 1, ours 0)
- boxB.translateZ key values: Maya (-2, -2, -2, -2, -2, -2, -2, -2, -2, -2), ours (-0, -0, -0, -0, -0, -0, -0, -0, -0, -0)
- boxB.translateZ in-between values differ on 10 frames (worst frame 1: Maya -2, ours -0)
- boxC.rotateX key values: Maya (10, 10, 10, 10, 10, 10, 10, 10, 10, 10), ours (-0, -0, 8.641e-08, 3.853e-07, 1.129e-06, 2.775e-06, 6.596e-06, 1.764e-05, 7.601e-05, -4.326e-06)
- boxC.rotateX in-between values differ on 10 frames (worst frame 10: Maya 10, ours -4.326e-06)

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

### 412_wf_stairs: FAIL

Workflow: model stairs. A step cube; the front-top region built by extruding the front face forward and the top
face up four times (localTranslateZ), then center pivot and freeze.

- stairsShape history: Maya polyExtrudeFace8, polyExtrudeFace7, polyExtrudeFace6, polyExtrudeFace5, polyExtrudeFace4, polyExtrudeFace3, polyExtrudeFace2, polyExtrudeFace1, polyCube1, ours transformGeometry1, polyExtrudeFace8, polyExtrudeFace7, polyExtrudeFace6, polyExtrudeFace5, polyExtrudeFace4, polyExtrudeFace3, polyExtrudeFace2, polyExtrudeFace1, polyCube1

### 413_wf_pillar: FAIL

Workflow: model a pillar. Cylinder with 6 rows; the middle side rows scaled in (polyExtrudeFacet localScale),
both caps inset and pushed, top and bottom loops bevelled.

- pillarShape: same shape, different vertex order (2 of 208 vertices; Maya->ours 192->193, 193->192)
- pillarShape: same faces in the same order, 64 start at another corner
- pillarShape: same edges, different edge ids (2 of 400 edges)

### 414_wf_blade: FAIL

Workflow: model a blade. Thin long cube, an edge loop inserted (polySplitRing), tip vertices merged to center,
edge vertices scaled thin.

- bladeShape history: Maya polyMergeVert1, polySplitRing1, polyCube1, ours (none)

- note: pointPosition is not in the kit's cmds shim: run through the harness stand-in evaluated mesh vertex in world space, Maya axes / units (no pointPosition in the shim)
- note: ls -sl: Maya ['blade', 'blade.vtx[4]'], ours ['blade']

### 415_wf_rock: PASS

Workflow: low-poly rock. Sphere 10x8, a few vertices pushed (move -r), smoothed once, history deleted.


- note: ls -sl: Maya ['rock', 'rock.f[0:299]'], ours ['rock']

### 416_wf_uv_cylinder: FAIL

Workflow: UV a cylinder. Cylindrical projection on the sides, planar on the caps, unfold, layout.

- canShape: UVs differ on 26 of 26 faces
-   face 0 UVs: Maya ((0.8269, 0.0083), (0.9088, 0.0081), (0.9095, 0.2454), (0.8276, 0.2457)), ours ((0.0161, 0.1822), (0.0156, 0.1028), (0.2461, 0.1028), (0.2475, 0.1822))
-   face 1 UVs: Maya ((0.9088, 0.0081), (0.9907, 0.0078), (0.9914, 0.2452), (0.9095, 0.2454)), ours ((0.0156, 0.1028), (0.0159, 0.0234), (0.2442, 0.0233), (0.2461, 0.1028))
-   face 2 UVs: Maya ((0.0078, 0.0109), (0.0897, 0.0106), (0.0905, 0.248), (0.0086, 0.2482)), ours ((0.0243, 0.9844), (0.0198, 0.904), (0.2499, 0.8972), (0.2518, 0.9767))
-   face 3 UVs: Maya ((0.0897, 0.0106), (0.1716, 0.0104), (0.1724, 0.2477), (0.0905, 0.248)), ours ((0.0198, 0.904), (0.0173, 0.8231), (0.2485, 0.8178), (0.2499, 0.8972))
-   face 4 UVs: Maya ((0.1716, 0.0104), (0.2535, 0.0101), (0.2543, 0.2475), (0.1724, 0.2477)), ours ((0.0173, 0.8231), (0.016, 0.7421), (0.2477, 0.7384), (0.2485, 0.8178))
-   face 5 UVs: Maya ((0.2535, 0.0101), (0.3354, 0.0099), (0.3362, 0.2472), (0.2543, 0.2475)), ours ((0.016, 0.7421), (0.0156, 0.6612), (0.2475, 0.659), (0.2477, 0.7384))
-   face 6 UVs: Maya ((0.3354, 0.0099), (0.4173, 0.0096), (0.4181, 0.247), (0.3362, 0.2472)), ours ((0.0156, 0.6612), (0.0158, 0.5806), (0.2476, 0.5795), (0.2475, 0.659))
-   face 7 UVs: Maya ((0.4173, 0.0096), (0.4993, 0.0094), (0.5, 0.2467), (0.4181, 0.247)), ours ((0.0158, 0.5806), (0.0161, 0.5004), (0.248, 0.5), (0.2476, 0.5795))
-   ... 18 more

- note: ls -sl: Maya ['can', 'can.f[24:25]'], ours ['can']

### 417_wf_leg_ik_sc: FAIL

Workflow: rig a leg with a single-chain IK. Hip/knee/ankle, IK SC, bind a box column, key the foot handle, sample.

- transforms missing in ours: effector1
- transforms only in ours: ikHandle1Pole
- leg_ik type: Maya 'ikHandle', ours 'transform'
- leg_geoShape: 24 of 36 vertices differ (max 0.4141 cm)
-   vertex 26: Maya (-0.3, 5.9674, 2.5915), ours (-0.3, 5.5746, 2.7224)
-   vertex 27: Maya (0.3, 5.9674, 2.5915), ours (0.3, 5.5746, 2.7224)
-   vertex 28: Maya (-0.3, 4.9921, 2.3705), ours (-0.3, 4.9517, 2.4802)
-   vertex 29: Maya (0.3, 4.9921, 2.3705), ours (0.3, 4.9517, 2.4802)
-   vertex 8: Maya (-0.3, 5.8348, 3.1767), ours (-0.3, 5.7365, 3.2094)
-   vertex 9: Maya (0.3, 5.8348, 3.1767), ours (0.3, 5.7365, 3.2094)
-   vertex 31: Maya (0.3, 4.0168, 2.1495), ours (0.3, 4.016, 2.1642)
-   vertex 30: Maya (-0.3, 4.0168, 2.1495), ours (-0.3, 4.016, 2.1642)
-   ... 16 more

- note: leg_geoShape: skin weights not compared (vertices don't match)
- note: leg_ik.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: leg_ik.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 418_wf_retime: PASS

Workflow: block and retime. tx/ry keys on 1/10/20, a breakdown at 15, keys scaled to 1-40 (scaleKey), shifted
+5 (keyframe -tc relative), sampled.


- note: mover.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: mover.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 419_wf_squash_driven: FAIL

Workflow: squash driven by height. Ball ty keyed, scaleY / scaleX driven keys from translateY (setDrivenKeyframe).

- error in ours: RuntimeError: setAttr: The attribute 'ball.scaleY' is locked or connected and cannot be modified.
- query out_samples: Maya {'1': [5.0, 1.1, 0.95], '5': [2.9149519890260627, 1.0858365776829113, 0.9570817111585443], '8': [0.6310013717421139, 0.86578318112649, 1.0979078359998657], '10': [0.0, 0.6, 1.3]}, ours not reached
- ball translateY: Maya 0.631, ours 1
- ball scaleX: Maya 1.0979, ours 1.3; scaleY: Maya 0.8658, ours 0.6
- ball rotate_pivot_wsY: Maya 0.631, ours 1
- ball world matrix axes: Maya (1.0979, 0, 0, 0, 0, 0.8658, 0, 0, 0, 0, 1), ours (1.3, 0, 0, 0, 0, 0.6, -3.02e-08, 0, 0, -3.02e-08, 1)
- ball world position: Maya (0, 0.631, 0), ours (0, 1, 7.55e-08)
- ballShape: 382 of 382 vertices differ (max 0.6348 cm)
-   vertex 380: Maya (0, -0.2348, 0), ours (0, 0.4, 3.02e-08)
-   vertex 19: Maya (0.1718, -0.2241, 0), ours (0.2034, 0.4074, 3.076e-08)
-   vertex 9: Maya (-0.1718, -0.2241, 0), ours (-0.2034, 0.4074, 3.076e-08)
-   vertex 18: Maya (0.1633, -0.2241, 0.0483), ours (0.1934, 0.4074, 0.0483)
-   vertex 8: Maya (-0.1633, -0.2241, -0.0483), ours (-0.1934, 0.4074, -0.0483)
-   vertex 10: Maya (-0.1633, -0.2241, 0.0483), ours (-0.1934, 0.4074, 0.0483)
-   vertex 0: Maya (0.1633, -0.2241, -0.0483), ours (0.1934, 0.4074, -0.0483)
-   vertex 17: Maya (0.1389, -0.2241, 0.0919), ours (0.1645, 0.4074, 0.0919)
-   ... 374 more
- animation ball.translateY missing in ours
- current time: Maya 8.0, ours 1.0

### 420_wf_turntable: PASS

Workflow: turntable. A model grouped (pivot at origin), group rotateY keyed 0 -> 360 over 1-100 with linear
tangents, cycle infinity, camera parented to the group's opposite (counter-rotation sample).


- note: turntable_grp.rotateY tangents: Maya linear/linear, ours vector/vector

### 421_wf_cleanup_names: FAIL

Workflow: tidy an imported-style scene. Nested groups with default names, search/replace pCube -> crate, ungroup the
inner group, center pivots, freeze, delete an empty group.

- crateShape1 history: Maya polyCube1, ours transformGeometry2, polyCube1
- crateShape2 history: Maya transformGeometry2, polyCube2, ours transformGeometry3, polyCube2

- note: mel:searchReplaceNames is not in the kit's cmds shim: run through the harness stand-in allset.search_replace_names (Modify > Search and Replace Names)

### 422_wf_mirror_rig: FAIL

Workflow: mirror an arm rig. Left arm chain (L_ prefix), mirrorJoint across YZ with behavior and L_ -> R_,
IK RP on both sides, both handles moved, joint positions sampled.

- transforms missing in ours: effector1, effector2
- transforms only in ours: ikHandle1Pole, ikHandle2Pole
- L_arm_ik type: Maya 'ikHandle', ours 'transform'
- R_arm_ik type: Maya 'ikHandle', ours 'transform'

- note: mirrorJoint is not in the kit's cmds shim: run through the harness stand-in allset.mirror_joints (Skeleton > Mirror Joints)

### 423_wf_lattice_bake: FAIL

Workflow: shape with a lattice then bake. Cylinder, lattice 2x4x2, top lattice points scaled and moved, then the
history is deleted (the shape keeps the deformation).

- error in ours: RuntimeError: Components are not supported: ffd1Lattice.pt[0:1][3][0:1]
- query out_bbox: Maya (-1.6, -2, -1.6, 1.6, 2.5, 1.6), ours not reached
- query out_exists: Maya False, ours not reached
- transforms only in ours: ffd1Lattice
- vaseShape: 96 of 108 vertices differ (max 0.781 cm)
-   vertex 98: Maya (0, 2.5, -1.6), ours (6.123e-17, 2, -1)
-   vertex 97: Maya (0.8, 2.5, -1.3856), ours (0.5, 2, -0.866)
-   vertex 99: Maya (-0.8, 2.5, -1.3856), ours (-0.5, 2, -0.866)
-   vertex 101: Maya (-1.6, 2.5, 0), ours (-1, 2, 1.51e-07)
-   vertex 107: Maya (1.6, 2.5, 0), ours (1, 2, 1.51e-07)
-   vertex 96: Maya (1.3856, 2.5, -0.8), ours (0.866, 2, -0.5)
-   vertex 100: Maya (-1.3856, 2.5, -0.8), ours (-0.866, 2, -0.5)
-   vertex 104: Maya (0, 2.5, 1.6), ours (-1.837e-16, 2, 1)
-   ... 88 more
- vaseShape history: Maya (none), ours ffd1, polyCylinder1
- selection: Maya [], ours ['ffd1Lattice']

### 424_wf_bend_bake: PASS

Workflow: bent plank. Long subdivided cube, nonlinear bend (curvature 90), deformer moved, history deleted.


### 425_wf_cluster_anim: FAIL

Workflow: animate a few vertices with a cluster. Cylinder top ring clustered, cluster handle keyed (translate and
scale), sampled at frame 5.

- top_clHandle shape: Maya 'top_clHandleShape', ours None
- top_clHandle shape_type: Maya 'clusterHandle', ours None

- note: pointPosition is not in the kit's cmds shim: run through the harness stand-in evaluated mesh vertex in world space, Maya axes / units (no pointPosition in the shim)
- note: top_clHandle.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: top_clHandle.scaleX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 426_wf_handle_extrude_curve: FAIL

Workflow: mug handle by extrude along a curve. Cylinder, one side face extruded along an arc curve
(polyExtrudeFacet -inputCurve, 6 divisions, taper 0.6).

- unsupported: polyExtrudeFacet: Invalid flag 'inputCurve'
- query out_bbox: Maya (-1, -1, -1, 1.9653, 1, 1), ours not reached
- query out_counts: Maya {'vertex': 72, 'face': 62}, ours not reached
- query out_node: Maya ('polyExtrudeFace1'), ours not reached
- mugShape vertices: Maya 72, ours 48
- mugShape edges: Maya 132, ours 84
- mugShape faces: Maya 62, ours 38
- mugShape bounding box: Maya (-1, -1, -1, 1.9653, 1, 1), ours (-1, -1, -1, 1, 1, 1)
- mugShape history: Maya polyExtrudeFace1, polyCylinder1, ours polyCylinder1
- selection: Maya ['handle_crv', 'mug'], ours ['handle_crv']

### 427_wf_door_boolean: FAIL

Workflow: wall with a door opening. Wall cube minus a door cube (polyCBoolOp difference), history deleted,
renamed.

- wall_geoShape: same faces, different face ids (9 of 10 faces; Maya->ours 0->9, 1->3, 2->8, 3->1, 4->7, 6->2, 7->0, 8->4, 9->6)
- wall_geoShape: same edges, different edge ids (24 of 24 edges)

### 428_wf_uv_combined_layout: FAIL

Workflow: shared UV layout of a set. Cube and cylinder with planar / auto UVs, combined, one u3dLayout for both.

- set_geoShape: UVs differ on 16 of 16 faces
-   face 0 UVs: Maya ((0.261, 0.0078), (0.5017, 0.0078), (0.5017, 0.2486), (0.261, 0.2486)), ours ((0.016, 0.4401), (0.2449, 0.4401), (0.2449, 0.669), (0.016, 0.669))
-   face 1 UVs: Maya ((0.0078, 0.5068), (0.2486, 0.5068), (0.2486, 0.7476), (0.0078, 0.7476)), ours ((0.016, 0.016), (0.2449, 0.016), (0.2449, 0.2449), (0.016, 0.2449))
-   face 2 UVs: Maya ((0.0078, 0.0078), (0.2486, 0.0078), (0.2486, 0.2486), (0.0078, 0.2486)), ours ((0.5129, 0.6723), (0.7418, 0.6723), (0.7418, 0.9012), (0.5129, 0.9012))
-   face 3 UVs: Maya ((0.261, 0.5068), (0.5017, 0.5068), (0.5017, 0.7476), (0.261, 0.7476)), ours ((0.5611, 0.1783), (0.79, 0.1783), (0.79, 0.4073), (0.5611, 0.4073))
-   face 4 UVs: Maya ((0.0078, 0.2573), (0.2486, 0.2573), (0.2486, 0.4981), (0.0078, 0.4981)), ours ((0.2649, 0.6703), (0.4939, 0.6703), (0.4939, 0.8993), (0.2649, 0.8993))
-   face 5 UVs: Maya ((0.261, 0.2573), (0.5017, 0.2573), (0.5017, 0.4981), (0.261, 0.4981)), ours ((0.4391, 0.4243), (0.668, 0.4243), (0.668, 0.6533), (0.4391, 0.6533))
-   face 6 UVs: Maya ((0.8789, 0.9922), (0.7903, 0.9922), (0.7903, 0.7417), (0.8789, 0.7417)), ours ((0.1849, 0.9248), (0.1007, 0.9248), (0.1007, 0.6866), (0.1849, 0.6866))
-   face 7 UVs: Maya ((0.7903, 0.9922), (0.7018, 0.9922), (0.7018, 0.7417), (0.7903, 0.7417)), ours ((0.1007, 0.9248), (0.0165, 0.9248), (0.0165, 0.6866), (0.1007, 0.6866))
-   ... 8 more

### 429_wf_parent_hierarchy_anim: FAIL

Workflow: a simple mechanism. Base / arm / hand groups parented, pivots moved to joints, rotateZ keyed on arm and
hand, world matrix of the hand sampled.

- armShape history: Maya polyCube2, ours (none)
- handShape history: Maya polyCube3, ours (none)

- note: arm.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: hand.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 440_mn_cleanup_winged: FAIL

Mesh > Cleanup basics (polyClean): a 3x3 plane's middle edges deleted without their vertices, then polyClean
removes the winged vertices / stray edges.

- unsupported: polyClean
- query out_after: Maya {'vertex': 16, 'edge': 23, 'face': 8}, ours not reached
- plShape: same faces in the same order, 1 start at another corner
- plShape history: Maya polyClean1, polyDelEdge1, polyPlane1, ours polyDelEdge1, polyPlane1

- note: ls -sl: Maya ['pl', 'pl.e[4]'], ours ['pl']

### 441_mn_fill_hole_two: FAIL

Mesh > Fill Hole on a sphere with two separate holes (top cap faces and one side face deleted).

- sShape: same faces in the same order, 1 start at another corner

- note: ls -sl: Maya ['s', 's.e[10]', 's.e[18]', 's.e[32:39]', 's.e[50:51]'], ours ['s']

### 442_mn_mirror_y_nomerge: FAIL

Mesh > Mirror across world Y, no merge (mergeMode 0), on a cube moved up 1.

- cShape: same edges, different edge ids (10 of 24 edges)
- cShape history: Maya polyMirror1, polyCube1, ours (none)

- note: polyMirrorFace is not in the kit's cmds shim: run through the harness stand-in allset.mirror (Mesh > Mirror)

### 443_mn_mirror_bbox_z: FAIL

Mesh > Mirror across the object's bounding box -Z side (mirrorAxis 0 = bounding box, axis Z, direction negative).

- cShape: same edges, different edge ids (8 of 24 edges)
- cShape history: Maya polyMirror1, polyCone1, ours (none)

- note: polyMirrorFace is not in the kit's cmds shim: run through the harness stand-in allset.mirror (Mesh > Mirror)

### 444_mn_remesh_counts: FAIL

Mesh > Remesh (polyRemesh, defaults) on a cube: face count range and bounding box only.

- unsupported: polyRemesh
- query out_bbox: Maya (-1, -1, -1, 1, 1, 1), ours not reached
- query out_faces_gt: Maya True, ours not reached
- query out_node: Maya ('polyRemesh1'), ours not reached
- cShape vertices: Maya 50, ours 8
- cShape edges: Maya 144, ours 12
- cShape faces: Maya 96, ours 6
- cShape history: Maya polyRemesh1, polyCube1, ours polyCube1

### 445_mn_retopo_counts: FAIL

Mesh > Retopologize (polyRetopo, targetFaceCount 200) on a sphere: face count within 50% of the target.

- unsupported: polyRetopo
- query out_bbox: Maya (-0.9841, -0.9822, -0.9799, 0.9621, 0.9764, 0.9829), ours not reached
- query out_in_range: Maya True, ours not reached
- query out_node: Maya ('polyRetopo1'), ours not reached
- sShape vertices: Maya 185, ours 382
- sShape edges: Maya 366, ours 780
- sShape faces: Maya 183, ours 400
- sShape history: Maya polyRetopo1, polySphere1, ours polySphere1

### 446_mn_harden_sphere: PASS

Mesh Display > Harden Edge (polySoftEdge -a 0) on a sphere: per face-corner normals.


- note: ls -sl: Maya ['s', 's.e[*]'], ours ['s']

### 447_mn_soften_angle30: FAIL

Mesh Display > Soften/Harden Edges with angle 30 (polySoftEdge -a 30) on a 12-sided cylinder: normals.

- cShape: vertex normals differ on 12 of 14 faces
-   face 0 normals: Maya ((0.7071, 0, -0.7071), (0.7071, 0, -0.7071), (0.7071, 0, -0.7071), (0.7071, 0, -0.7071)), ours ((0.866, 3.775e-08, -0.5), (0.5, 6.538e-08, -0.866), (0.5, 6.538e-08, -0.866), (0.866, 3.775e-08, -0.5))
-   face 1 normals: Maya ((0.2588, 0, -0.9659), (0.2588, 0, -0.9659), (0.2588, 0, -0.9659), (0.2588, 0, -0.9659)), ours ((0.5, 6.538e-08, -0.866), (0, 7.55e-08, -1), (0, 7.55e-08, -1), (0.5, 6.538e-08, -0.866))
-   face 2 normals: Maya ((-0.2588, 0, -0.9659), (-0.2588, 0, -0.9659), (-0.2588, 0, -0.9659), (-0.2588, 0, -0.9659)), ours ((0, 7.55e-08, -1), (-0.5, 6.538e-08, -0.866), (-0.5, 6.538e-08, -0.866), (0, 7.55e-08, -1))
-   face 3 normals: Maya ((-0.7071, 0, -0.7071), (-0.7071, 0, -0.7071), (-0.7071, 0, -0.7071), (-0.7071, 0, -0.7071)), ours ((-0.5, 6.538e-08, -0.866), (-0.866, 3.775e-08, -0.5), (-0.866, 3.775e-08, -0.5), (-0.5, 6.538e-08, -0.866))
-   face 4 normals: Maya ((-0.9659, 0, -0.2588), (-0.9659, 0, -0.2588), (-0.9659, 0, -0.2588), (-0.9659, 0, -0.2588)), ours ((-0.866, 3.775e-08, -0.5), (-1, 0, 0), (-1, 0, 0), (-0.866, 3.775e-08, -0.5))
-   face 5 normals: Maya ((-0.9659, 0, 0.2588), (-0.9659, 0, 0.2588), (-0.9659, 0, 0.2588), (-0.9659, 0, 0.2588)), ours ((-1, 0, 0), (-0.866, -3.775e-08, 0.5), (-0.866, -3.775e-08, 0.5), (-1, 0, 0))
-   face 6 normals: Maya ((-0.7071, 0, 0.7071), (-0.7071, 0, 0.7071), (-0.7071, 0, 0.7071), (-0.7071, 0, 0.7071)), ours ((-0.866, -3.775e-08, 0.5), (-0.5, -6.538e-08, 0.866), (-0.5, -6.538e-08, 0.866), (-0.866, -3.775e-08, 0.5))
-   face 7 normals: Maya ((-0.2588, 0, 0.9659), (-0.2588, 0, 0.9659), (-0.2588, 0, 0.9659), (-0.2588, 0, 0.9659)), ours ((-0.5, -6.538e-08, 0.866), (0, -7.55e-08, 1), (0, -7.55e-08, 1), (-0.5, -6.538e-08, 0.866))
-   ... 4 more

- note: ls -sl: Maya ['c', 'c.e[*]'], ours ['c']

### 448_mn_conform: PASS

Mesh Display > Conform (polyNormal -nm 2) after one cube face was reversed: face vertex order and normals.


- note: ls -sl: Maya ['c', 'c.f[1]'], ours ['c']

### 449_mn_reverse_faces: PASS

Mesh Display > Reverse on two selected faces of a cube (polyNormal -nm 0): face vertex order and normals.


- note: ls -sl: Maya ['c', 'c.f[0]', 'c.f[4]'], ours ['c']

### 450_mn_edge_flow: FAIL

Edit Mesh > Edit Edge Flow (polyEditEdgeFlow, adjustEdgeFlow 1) on the middle loop of a 6-row sphere.

- cShape history: Maya polyEditEdgeFlow1, polyTweak1, polyCylinder1, ours (none)

- note: polyEditEdgeFlow is not in the kit's cmds shim: run through the harness stand-in allset.edge_flow (Edit Mesh > Edit Edge Flow)
- note: pointPosition is not in the kit's cmds shim: run through the harness stand-in evaluated mesh vertex in world space, Maya axes / units (no pointPosition in the shim)
- note: ls -sl: Maya ['c', 'c.e[8:15]'], ours ['c']

### 451_mn_merge_two_center: PASS

Target-weld alternative: polyMergeVertex -am 1 of two non-adjacent vertices (merge at their center).


- note: ls -sl: Maya ['p', 'p.vtx[0]'], ours ['p']

### 452_mn_target_weld_snap: FAIL

Target-weld alternative: vertex snapped onto its target (move -a), then polyMergeVertex -d 0.0001.

- pShape history: Maya polyMergeVert1, polyTweak1, polyPlane1, ours (none)

- note: pointPosition is not in the kit's cmds shim: run through the harness stand-in evaluated mesh vertex in world space, Maya axes / units (no pointPosition in the shim)
- note: ls -sl: Maya ['p', 'p.vtx[1]'], ours ['p']

### 453_mn_merge_d0_coincident: FAIL

Edit Mesh > Merge with threshold 0 on a combined pair of touching cubes: only coincident vertices merge.

- query out_counts: Maya {'vertex': 12, 'face': 12}, ours {'vertex': 12, 'face': 11}
- polySurfaceShape1 faces: Maya 12, ours 11

- note: ls -sl: Maya ['polySurface1', 'polySurface1.vtx[0:11]'], ours ['polySurface1']

### 454_mn_bevel_segments3: FAIL

Edit Mesh > Bevel options: segments 3 (fraction 0.5 default) on one cube edge.

- cShape: same shape, different vertex order (5 of 14 vertices; Maya->ours 7->8, 8->9, 9->7, 10->11, 11->10)
- cShape: same faces, different face ids (6 of 9 faces; Maya->ours 0->6, 1->0, 2->1, 3->5, 5->3, 6->2)
- cShape: same edges, different edge ids (13 of 21 edges)

### 455_mn_bevel_chamfer_off: FAIL

Edit Mesh > Bevel options: chamfer off, segments 3, on the 4 top edges of a cube.

- cShape: same shape, different vertex order (18 of 24 vertices; Maya->ours 4->5, 5->8, 6->7, 7->6, 8->4, 10->11, 11->12, 12->13, 13->10, 14->15)
- cShape: same faces, different face ids (21 of 22 faces; Maya->ours 1->4, 2->3, 3->2, 4->1, 5->18, 6->17, 7->21, 8->20, 9->19, 10->13, 11->14, 12->16, 13->15, 14->12, 15->11, 16->10, 17->9)
- cShape: same edges, different edge ids (38 of 44 edges)

### 456_mn_bevel_fraction03: FAIL

Edit Mesh > Bevel options: fraction 0.3 on the whole cube (all edges), segments 1.

- cShape: same faces in the same order, 4 start at another corner

### 457_mn_bevel_mitering: FAIL

Edit Mesh > Bevel options: mitering Uniform (1) and Patch (2) on the three edges at a cube corner, segments 2.

- patchShape: same shape, different vertex order (13 of 19 vertices; Maya->ours 4->8, 5->7, 6->9, 7->15, 8->10, 9->13, 10->11, 11->14, 13->4, 14->6)
- patchShape: same faces, different face ids (11 of 13 faces; Maya->ours 0->2, 2->6, 3->5, 4->3, 5->4, 6->8, 7->10, 8->9, 9->11, 10->0, 11->7)
- patchShape: same edges, different edge ids (30 of 30 edges)
- uniformShape: same shape, different vertex order (13 of 19 vertices; Maya->ours 4->8, 5->7, 6->9, 7->15, 8->10, 9->13, 10->11, 11->14, 13->4, 14->6)
- uniformShape: same faces, different face ids (11 of 13 faces; Maya->ours 0->2, 2->6, 3->5, 4->3, 5->4, 6->8, 7->10, 8->9, 9->11, 10->0, 11->7)
- uniformShape: same edges, different edge ids (30 of 30 edges)

### 458_mn_extrude_local_translate: FAIL

Edit Mesh > Extrude options: local translate Z 1 and local scale 0.5 on a sphere's two faces (kept together).

- sShape: 6 of 48 vertices differ (max 0.00536 cm)
-   vertex 45: Maya (-0.8431, 0.6101, 1.6024), ours (-0.8426, 0.6153, 1.6012)
-   vertex 47: Maya (0.8431, 0.6101, 1.6024), ours (0.8426, 0.6153, 1.6012)
-   vertex 42: Maya (-0.8905, 0.3601, 1.6497), ours (-0.89, 0.3653, 1.6486)
-   vertex 46: Maya (0.8905, 0.3601, 1.6497), ours (0.89, 0.3653, 1.6486)
-   vertex 44: Maya (-5.96e-08, 0.6101, 1.7292), ours (-1.591e-16, 0.6153, 1.728)
-   vertex 43: Maya (-5.96e-08, 0.3601, 1.7962), ours (-1.837e-16, 0.3653, 1.795)

### 459_mn_extrude_divisions3: PASS

Edit Mesh > Extrude options: divisions 3, thickness 1.5 (translate Y world) on a cube's top face.


### 460_mn_extrude_separate_faces: FAIL

Edit Mesh > Extrude options: keep faces together off, on the top and front faces of a cube (localTranslateZ 0.5).

- cShape: same faces in the same order, 8 start at another corner

### 461_mn_bridge_offset_curve: PASS

Edit Mesh > Bridge options: curve type Blend (1), divisions 5, between two offset planes' facing edges.


- note: ls -sl: Maya ['polySurface1', 'polySurface1.e[3:4]'], ours ['polySurface1']

### 462_mn_bridge_twist_taper: FAIL

Edit Mesh > Bridge options: divisions 4, taper 0.5, twist 0, between two combined planes (linear path).

- polySurfaceShape1: same shape, different vertex order (12 of 24 vertices; Maya->ours 12->14, 13->12, 14->13, 15->17, 16->15, 17->16, 18->20, 19->18, 20->19, 21->23)
- polySurfaceShape1: same faces, different face ids (9 of 14 faces; Maya->ours 5->9, 6->10, 7->5, 8->11, 9->6, 10->12, 11->7, 12->13, 13->8)
- polySurfaceShape1: same edges, different edge ids (22 of 37 edges)

- note: ls -sl: Maya ['polySurface1', 'polySurface1.e[5:7]', 'polySurface1.e[9]'], ours ['polySurface1']

### 463_mn_smooth_div2: FAIL

Mesh > Smooth options: divisions 2 (exponential) on a cube.

- cShape: same faces, different face ids (6 of 96 faces; Maya->ours 0->5, 1->4, 2->3, 3->2, 4->1, 5->0)
- cShape: same edges, different edge ids (36 of 192 edges)

### 464_mn_smooth_linear: FAIL

Mesh > Smooth options: Linear (method 1), divisions 1, on a cube.

- error in ours: RuntimeError: polySmooth: -method 1 is not supported (the kit uses 0)
- query out_counts: Maya {'vertex': 26, 'face': 24}, ours not reached
- query out_node: Maya ('polySmoothFace1'), ours not reached
- cShape vertices: Maya 26, ours 8
- cShape edges: Maya 48, ours 12
- cShape faces: Maya 24, ours 6
- cShape history: Maya polySmoothFace1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['c', 'c.f[0:23]'], ours ['c']

### 465_mn_smooth_keep_border_off: PASS

Mesh > Smooth options: keep border off, divisions 1, on a 2x2 plane.


- note: ls -sl: Maya ['p', 'p.f[0:15]'], ours ['p']

### 466_mn_instance_to_object: FAIL

Modify > Convert > Instance to Object (ConvertInstanceToObject) on an instanced, moved cube; the original's mesh
is then edited and the converted copy must not follow.

- query out_pt: Maya (2.5, -0.5, 0.5), ours (2.5, 0.5, 0.5)
- query out_shape_parents: Maya ('c_inst'), ours ('c', 'c_inst')
- cShape: 1 of 8 vertices differ (max 1 cm)
-   vertex 0: Maya (2.5, -0.5, 0.5), ours (2.5, 0.5, 0.5)

- note: mel:ConvertInstanceToObject is not in the kit's cmds shim: run through the harness stand-in object.duplicates_make_real (Modify > Convert > Instance to Object)
- note: pointPosition is not in the kit's cmds shim: run through the harness stand-in evaluated mesh vertex in world space, Maya axes / units (no pointPosition in the shim)

### 467_mn_smooth_preview_to_poly: FAIL

Modify > Convert > Smooth Mesh Preview to Polygons on a cube with smooth preview on (3 key, level 2 default).

- cShape: 98 of 98 vertices differ (max 0.8727 cm)
-   vertex 14: Maya (0, -0.3216, 0.3216), ours (-0.1483, 0.2865, -0.2865)
-   vertex 95: Maya (0.2995, -0.2995, 0.151), ours (-0.3645, 0.1581, -0.1581)
-   vertex 44: Maya (0.3819, 0.1632, -0.1632), ours (-0.1581, -0.1581, 0.3645)
-   vertex 13: Maya (-0.3216, -0.3216, 1.234e-08), ours (0.1483, 0.2865, 0.2865)
-   vertex 94: Maya (0.2995, -0.2995, -0.151), ours (-0.3909, -1.537e-08, 0.1666)
-   vertex 64: Maya (1.49e-08, -0.4097, 0.1753), ours (0.1581, 0.1581, -0.3645)
-   vertex 49: Maya (-0.3819, 0.1632, -0.1632), ours (0.1666, -3.417e-08, 0.3909)
-   vertex 25: Maya (-0.4392, -4.657e-10, -4.657e-10), ours (0.2865, 0.1483, 0.2865)
-   ... 90 more
- cShape history: Maya polySmoothFace1, polyCube1, ours (none)

- note: displaySmoothness is not in the kit's cmds shim: run through the harness stand-in allset.smooth_preview (Display > Polygons > smooth preview 1/2/3)
- note: mel:performSmoothMeshPreviewToPolygon is not in the kit's cmds shim: run through the harness stand-in allset.smooth_to_polygons (Modify > Convert > Smooth Mesh Preview to Polygons)
- note: ls -sl: Maya ['c', 'c.f[0:95]'], ours ['c']

### 468_mn_mirror_skin_weights: FAIL

Skin > Mirror Skin Weights (copySkinWeights -mirrorMode YZ, closest point / closest joint) after the +X half was
painted onto the right joint.

- error in ours: RuntimeError: copySkinWeights: -mirrorMode is not supported in Maya Workflow Kit
- query out_w: Maya (0.5, 0, 0.5), ours not reached
- pShape: skin weights differ on 6 of 10 vertices
-   vertex 2: Maya (('R_tip', 0.0034), ('root', 0.9966)), ours (('L_tip', 0.0034), ('R_tip', 0.0034), ('root', 0.9931))
-   vertex 3: Maya (('R_tip', 0.0385), ('root', 0.9615)), ours (('R_tip', 1))
-   vertex 4: Maya (('R_tip', 0.5), ('root', 0.5)), ours (('R_tip', 1))
-   vertex 7: Maya (('R_tip', 0.0034), ('root', 0.9966)), ours (('L_tip', 0.0034), ('R_tip', 0.0034), ('root', 0.9931))
-   vertex 8: Maya (('R_tip', 0.0385), ('root', 0.9615)), ours (('R_tip', 1))
-   vertex 9: Maya (('R_tip', 0.5), ('root', 0.5)), ours (('R_tip', 1))

- note: pointPosition is not in the kit's cmds shim: run through the harness stand-in evaluated mesh vertex in world space, Maya axes / units (no pointPosition in the shim)

### 469_mn_normalize_weights: FAIL

Skin > Normalize Weights: normalization off, two influences set to 0.6 / 0.6, then
skinCluster -e -forceNormalizeWeights.

- error in ours: ValueError: No object matches name: skinCluster1
- query out_after: Maya (0.5, 0.5), ours not reached
- query out_before: Maya (0.6, 0.6), ours not reached
- pShape: skin weights differ on 1 of 4 vertices
-   vertex 0: Maya (('joint1', 0.5), ('joint2', 0.5)), ours (('joint1', 0.9615), ('joint2', 0.0385))

### 470_mn_prune_weights: FAIL

Skin > Prune Small Weights (skinPercent -pruneWeights 0.2) on a plane bound to three joints.

- error in ours: RuntimeError: skinPercent: -pruneWeights is not supported in Maya Workflow Kit
- query out_w: Maya ((1, 0, 0), (1, 0, 0), (1, 0, 0), (0.5, 0.5, 0)), ours not reached
- pShape: skin weights differ on 18 of 18 vertices
-   vertex 0: Maya (('joint1', 1)), ours (('joint1', 0.9963), ('joint2', 0.0034), ('joint3', 0.0002358))
-   vertex 1: Maya (('joint1', 1)), ours (('joint1', 0.9897), ('joint2', 0.0099), ('joint3', 0.0003959))
-   vertex 2: Maya (('joint1', 1)), ours (('joint1', 0.9609), ('joint2', 0.0384), ('joint3', 0.0007019))
-   vertex 3: Maya (('joint1', 1)), ours (('joint1', 0.7991), ('joint2', 0.1998), ('joint3', 0.0012))
-   vertex 4: Maya (('joint1', 0.5), ('joint2', 0.5)), ours (('joint1', 0.4991), ('joint2', 0.4991), ('joint3', 0.0017))
-   vertex 5: Maya (('joint2', 1)), ours (('joint1', 0.1984), ('joint2', 0.7937), ('joint3', 0.0079))
-   vertex 6: Maya (('joint2', 1)), ours (('joint1', 0.037), ('joint2', 0.9259), ('joint3', 0.037))
-   vertex 7: Maya (('joint2', 1)), ours (('joint1', 0.0079), ('joint2', 0.7937), ('joint3', 0.1984))
-   ... 10 more

### 471_mn_wrap: FAIL

Deform > Wrap (CreateWrap, default options): a 4x4 plane wrapped to a 1x1 plane above it; the driver's vertex
moved: deformed positions.

- unsupported: mel CreateWrap
- query out_pt: Maya ((-1, -2.22e-16, 1), (-2.22e-16, 0, 0), (1, 0.9091, -1)), ours not reached
- transforms missing in ours: driverBase
- mesh driverBaseShape missing in ours
- drivenShape: 10 of 25 vertices differ (max 0.9091 cm)
-   vertex 24: Maya (1, 0.9091, -1), ours (1, 7.55e-08, -1)
-   vertex 19: Maya (1, 0.6818, -0.5), ours (1, 3.775e-08, -0.5)
-   vertex 23: Maya (0.5, 0.6818, -1), ours (0.5, 7.55e-08, -1)
-   vertex 14: Maya (1, 0.4545, -2.22e-16), ours (1, 0, 0)
-   vertex 18: Maya (0.5, 0.4545, -0.5), ours (0.5, 3.775e-08, -0.5)
-   vertex 22: Maya (-1.11e-16, 0.4545, -1), ours (0, 7.55e-08, -1)
-   vertex 9: Maya (1, 0.2273, 0.5), ours (1, -3.775e-08, 0.5)
-   vertex 13: Maya (0.5, 0.2273, -2.22e-16), ours (0.5, 0, 0)
-   ... 2 more
- driverShape: 1 of 4 vertices differ (max 1 cm)
-   vertex 3: Maya (1.1, 1, -1.1), ours (1.1, 8.305e-08, -1.1)
- drivenShape history: Maya wrap1, polyPlane1, polyPlane2, ours polyPlane1
- selection: Maya ['driven'], ours ['driven', 'driver']

### 472_mn_wire: FAIL

Deform > Wire (wire -w curve, dropoff distance 2) on a subdivided plane; the curve's middle CVs moved up.

- unsupported: wire
- query out_pt: Maya ((0, 0.75, 0), (-2, 0, 0), (0, -4.441e-16, 2)), ours not reached
- transforms missing in ours: wire_crvBaseWire
- pShape: 49 of 81 vertices differ (max 0.75 cm)
-   vertex 40: Maya (0, 0.75, 0), ours (0, 0, 0)
-   vertex 39: Maya (-0.5, 0.7042, 0), ours (-0.5, 0, 0)
-   vertex 41: Maya (0.5, 0.7042, 0), ours (0.5, 0, 0)
-   vertex 31: Maya (0, 0.7031, 0.5), ours (0, -3.775e-08, 0.5)
-   vertex 49: Maya (0, 0.7031, -0.5), ours (0, 3.775e-08, -0.5)
-   vertex 30: Maya (-0.5, 0.6602, 0.5), ours (-0.5, -3.775e-08, 0.5)
-   vertex 32: Maya (0.5, 0.6602, 0.5), ours (0.5, -3.775e-08, 0.5)
-   vertex 48: Maya (-0.5, 0.6602, -0.5), ours (-0.5, 3.775e-08, -0.5)
-   ... 41 more
- pShape history: Maya wire1, polyPlane1, ours polyPlane1

### 473_mn_sculpt: FAIL

Deform > Sculpt (sculpt, defaults) on a sphere; the sculpt sphere moved into the mesh: deformed positions.

- unsupported: sculpt
- query out_bbox: Maya (-1, -2, -2, 2.8, 2, 2), ours not reached
- query out_sculpt: Maya ('sculpt1', 'sculptor1', 'sculpt1StretchOrigin'), ours not reached
- transforms missing in ours: sculpt1StretchOrigin, sculptor1
- sShape: 86 of 86 vertices differ (max 3.8 cm)
-   vertex 41: Maya (2.8, 0, 0), ours (-1, 9.246e-24, -1.225e-16)
-   vertex 29: Maya (1.8844, -1.6805, 0), ours (-0.9239, -0.3827, -2.889e-08)
-   vertex 53: Maya (1.8844, 1.6805, 0), ours (-0.9239, 0.3827, 2.889e-08)
-   vertex 40: Maya (1.5428, 0, -1.857), ours (-0.866, 3.775e-08, -0.5)
-   vertex 42: Maya (1.5428, 0, 1.857), ours (-0.866, -3.775e-08, 0.5)
-   vertex 30: Maya (1.3156, -1.2328, 1.4881), ours (-0.8001, -0.3827, 0.4619)
-   vertex 52: Maya (1.3156, 1.2328, -1.4881), ours (-0.8001, 0.3827, -0.4619)
-   vertex 28: Maya (1.3156, -1.2328, -1.4881), ours (-0.8001, -0.3827, -0.4619)
-   ... 78 more
- sShape history: Maya sculpt1, polySphere1, ours polySphere1
- selection: Maya ['sculptor1'], ours ['s']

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

### 477_mn_bake_ik_joints: FAIL

Key > Bake Simulation of an IK-driven chain's joint rotations (1-10), then the IK handle deleted.

- error in ours: ValueError: No object matches name: joint1
- query out_ws: Maya ((0, 0, 0), (0, 3.9381, 0.861), (0, 7.8762, 1.7219)), ours not reached
- transforms only in ours: ikHandle1, ikHandle1Pole
- joint1 rotateX: Maya 5.2074, ours 4.269e-07
- joint1 world matrix axes: Maya (1, 0, 0, 0, 0, 0.9959, 0.0908, 0, 0, -0.0908, 0.9959), ours (1, 4.658e-15, -4.405e-08, 0, -4.214e-15, 1, -3.725e-08, 0, 4.405e-08, -5.215e-08, 1)
- joint2 rotateX: Maya 14.2494, ours 2.348e-06
- joint2 rotate_pivot_wsY: Maya 3.9381, ours 4; rotate_pivot_wsZ: Maya 0.861, ours 0.5
- joint2 world matrix axes: Maya (1, 0, 0, 0, 0, 0.9429, 0.3331, 0, 0, -0.3331, 0.9429), ours (1, 4.658e-15, -4.405e-08, 0, -1.549e-15, 1, 2.235e-08, 0, 4.405e-08, -7.451e-08, 1)
- joint2 world position: Maya (0, 3.9381, 0.861), ours (2.203e-08, 4, 0.5)
- joint2 joint world position: Maya (0, 3.9381, 0.861), ours (2.203e-08, 4, 0.5)
- joint3 rotate_pivot_wsY: Maya 7.8762, ours 8; rotate_pivot_wsZ: Maya 1.7219, ours 6.636e-07
- joint3 world matrix axes: Maya (1, 0, 0, 0, 0, 0.9429, 0.3331, 0, 0, -0.3331, 0.9429), ours (1, 1.143e-15, -4.405e-08, 0, -1.549e-15, 1, 2.235e-08, 0, 4.405e-08, -1.49e-08, 1)
- joint3 world position: Maya (0, 7.8762, 1.7219), ours (8.882e-15, 8, 6.636e-07)
- joint3 joint world position: Maya (0, 7.8762, 1.7219), ours (8.882e-15, 8, 6.636e-07)
- animation joint1.rotateX missing in ours
- animation joint1.rotateY missing in ours
- animation joint1.rotateZ missing in ours
- animation joint2.rotateX missing in ours
- animation joint2.rotateY missing in ours
- animation joint2.rotateZ missing in ours
- animation ikHandle1.translateZ only in ours
- selection: Maya [], ours ['ikHandle1']
- current time: Maya 6.0, ours 1.0

### 478_mn_mirror_skin_xy: FAIL

Skin > Mirror Skin Weights across XY (mirrorMode XY) on a plane along Z bound to front / back joints.

- error in ours: RuntimeError: copySkinWeights: -mirrorMode is not supported in Maya Workflow Kit
- query out_w: Maya (0.2, 0.8, 0), ours not reached
- pShape: skin weights differ on 6 of 10 vertices
-   vertex 4: Maya (('front', 0.0034), ('root', 0.9966)), ours (('back', 0.0034), ('front', 0.0034), ('root', 0.9931))
-   vertex 5: Maya (('front', 0.0034), ('root', 0.9966)), ours (('back', 0.0034), ('front', 0.0034), ('root', 0.9931))
-   vertex 6: Maya (('back', 0.8), ('root', 0.2)), ours (('back', 0.0384), ('front', 0.0007019), ('root', 0.9609))
-   vertex 7: Maya (('back', 0.8), ('root', 0.2)), ours (('back', 0.0384), ('front', 0.0007019), ('root', 0.9609))
-   vertex 8: Maya (('back', 0.8), ('root', 0.2)), ours (('back', 0.4999), ('front', 0.0001183), ('root', 0.4999))
-   vertex 9: Maya (('back', 0.8), ('root', 0.2)), ours (('back', 0.4999), ('front', 0.0001183), ('root', 0.4999))

- note: pointPosition is not in the kit's cmds shim: run through the harness stand-in evaluated mesh vertex in world space, Maya axes / units (no pointPosition in the shim)

### 479_mn_fill_hole_triangulate: FAIL

Mesh > Fill Hole then Mesh > Triangulate of only the new face (a 12-sided cylinder without its top cap).

- cShape: 10 faces differ in their vertices
-   face 13: Maya [13, 14, 12], ours [15, 19, 23]
-   face 14: Maya [14, 15, 12], ours [23, 12, 13]
-   face 15: Maya [15, 16, 12], ours [13, 14, 23]
-   face 16: Maya [16, 17, 12], ours [14, 15, 23]
-   face 17: Maya [17, 18, 12], ours [15, 16, 17]
-   face 18: Maya [18, 19, 12], ours [17, 18, 19]
-   face 19: Maya [19, 20, 12], ours [19, 20, 23]
-   face 20: Maya [20, 21, 12], ours [20, 21, 23]
-   ... 2 more
- cShape: edges differ (different topology)

- note: ls -sl: Maya ['c', 'c.f[13:22]'], ours ['c']
