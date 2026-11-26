# Maya parity report

Generated 2026-11-24T16:06:15. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T15:57:11).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 300_io_cube_transform | PASS | 0 |  |  |
| 300_io_cube_transform@fbx | FAIL | 2 |  |  |
| 300_io_cube_transform@obj | FAIL | 1 |  |  |
| 300_io_cube_transform@abc | FAIL | 1 |  |  |
| 300_io_cube_transform@re-fbx | PASS | 0 |  |  |
| 300_io_cube_transform@re-obj | PASS | 0 |  |  |
| 300_io_cube_transform@re-abc | PASS | 0 |  |  |
| 301_io_hierarchy | FAIL | 29 |  |  |
| 301_io_hierarchy@fbx | FAIL | 8 |  |  |
| 301_io_hierarchy@obj | FAIL | 2 |  |  |
| 301_io_hierarchy@abc | FAIL | 6 |  |  |
| 301_io_hierarchy@re-fbx | FAIL | 38 |  |  |
| 301_io_hierarchy@re-abc | FAIL | 32 |  |  |
| 302_io_primitives | PASS | 0 |  |  |
| 302_io_primitives@fbx | FAIL | 5 |  |  |
| 302_io_primitives@obj | FAIL | 5 |  |  |
| 302_io_primitives@abc | FAIL | 5 |  |  |
| 302_io_primitives@re-fbx | PASS | 0 |  |  |
| 302_io_primitives@re-obj | PASS | 0 |  |  |
| 303_io_bevel_uv | FAIL | 24 |  |  |
| 303_io_bevel_uv@fbx | FAIL | 1 |  |  |
| 303_io_bevel_uv@obj | FAIL | 1 |  |  |
| 303_io_bevel_uv@abc | FAIL | 1 |  |  |
| 303_io_bevel_uv@re-fbx | FAIL | 23 |  |  |
| 303_io_bevel_uv@re-obj | FAIL | 23 |  |  |
| 304_io_hard_soft_normals | FAIL | 3 | adapter |  |
| 304_io_hard_soft_normals@fbx | FAIL | 1 |  |  |
| 304_io_hard_soft_normals@obj | FAIL | 1 |  |  |
| 304_io_hard_soft_normals@abc | FAIL | 1 |  |  |
| 304_io_hard_soft_normals@re-fbx | PASS | 0 |  |  |
| 304_io_hard_soft_normals@re-obj | PASS | 0 |  |  |
| 305_io_extrude_uvs | FAIL | 3 |  |  |
| 305_io_extrude_uvs@fbx | FAIL | 1 |  |  |
| 305_io_extrude_uvs@obj | FAIL | 1 |  |  |
| 305_io_extrude_uvs@abc | FAIL | 1 |  |  |
| 305_io_extrude_uvs@re-fbx | FAIL | 3 |  |  |
| 305_io_extrude_uvs@re-obj | FAIL | 3 |  |  |
| 306_io_rotate_orders | PASS | 0 |  |  |
| 306_io_rotate_orders@fbx | FAIL | 10 |  |  |
| 306_io_rotate_orders@abc | FAIL | 10 |  |  |
| 306_io_rotate_orders@re-fbx | FAIL | 10 |  |  |
| 306_io_rotate_orders@re-abc | FAIL | 10 |  |  |
| 307_io_pivots | FAIL | 1 |  |  |
| 307_io_pivots@fbx | FAIL | 3 |  |  |
| 307_io_pivots@abc | FAIL | 2 |  |  |
| 307_io_pivots@re-fbx | FAIL | 2 |  |  |
| 308_io_anim_linear | FAIL | 2 |  |  |
| 308_io_anim_linear@fbx | FAIL | 1 |  |  |
| 308_io_anim_linear@abc | FAIL | 5 |  |  |
| 308_io_anim_linear@re-fbx | FAIL | 6 |  |  |
| 309_io_anim_tangents | FAIL | 3 | unsupported |  |
| 309_io_anim_tangents@fbx | FAIL | 2 |  |  |
| 309_io_anim_tangents@re-fbx | FAIL | 3 |  |  |
| 310_io_anim_tangent_angles | FAIL | 3 | unsupported |  |
| 310_io_anim_tangent_angles@fbx | FAIL | 2 |  |  |
| 310_io_anim_tangent_angles@re-fbx | FAIL | 3 |  |  |
| 311_io_skin_chain | FAIL | 10 |  |  |
| 311_io_skin_chain@fbx | FAIL | 1 |  |  |
| 311_io_skin_chain@re-fbx | FAIL | 12 |  |  |
| 312_io_joint_orient | PASS | 0 |  |  |
| 312_io_joint_orient@fbx | FAIL | 10 |  |  |
| 312_io_joint_orient@re-fbx | FAIL | 4 |  |  |
| 313_io_camera | FAIL | 1 |  |  |
| 313_io_camera@fbx | FAIL | 6 |  |  |
| 313_io_camera@abc | FAIL | 3 |  |  |
| 313_io_camera@re-fbx | FAIL | 4 |  |  |
| 314_io_lights | FAIL | 8 | adapter |  |
| 314_io_lights@fbx | FAIL | 23 |  |  |
| 314_io_lights@re-fbx | FAIL | 4 |  |  |
| 315_io_materials | FAIL | 2 | unsupported |  |
| 315_io_materials@fbx | FAIL | 1 |  |  |
| 315_io_materials@obj | FAIL | 1 |  |  |
| 315_io_materials@re-fbx | PASS | 0 |  |  |
| 315_io_materials@re-obj | PASS | 0 |  |  |
| 316_io_negative_scale | PASS | 0 |  |  |
| 316_io_negative_scale@fbx | FAIL | 7 |  |  |
| 316_io_negative_scale@obj | FAIL | 1 |  |  |
| 316_io_negative_scale@abc | FAIL | 4 |  |  |
| 316_io_negative_scale@re-fbx | FAIL | 6 |  |  |
| 317_io_uv_sets | FAIL | 4 | unsupported |  |
| 317_io_uv_sets@fbx | FAIL | 1 |  |  |
| 317_io_uv_sets@obj | FAIL | 2 |  |  |
| 317_io_uv_sets@re-fbx | PASS | 0 |  |  |
| 318_io_blendshape | FAIL | 1 |  |  |
| 318_io_blendshape@fbx | FAIL | 3 |  |  |
| 318_io_blendshape@re-fbx | PASS | 0 |  |  |
| 319_io_locator_group | PASS | 0 |  |  |
| 319_io_locator_group@fbx | FAIL | 8 |  |  |
| 319_io_locator_group@abc | FAIL | 5 |  |  |
| 319_io_locator_group@re-fbx | FAIL | 2 |  |  |
| 320_io_animated_camera | FAIL | 3 |  |  |
| 320_io_animated_camera@fbx | FAIL | 7 |  |  |
| 320_io_animated_camera@abc | FAIL | 6 |  |  |
| 320_io_animated_camera@re-fbx | FAIL | 6 |  |  |
| 330_uv_edit_move_shell | FAIL | 8 | unsupported |  |
| 331_uv_edit_rotate_shell | FAIL | 7 | unsupported |  |
| 332_uv_edit_scale_shell | FAIL | 9 | unsupported |  |
| 333_uv_edit_absolute | FAIL | 5 | unsupported |  |
| 334_uv_flip_u_local | FAIL | 5 | unsupported |  |
| 335_uv_flip_v_global | FAIL | 9 | unsupported |  |
| 336_uv_rotate_shell_center | FAIL | 9 | unsupported |  |
| 337_uv_layout_spacing | FAIL | 9 | adapter |  |
| 338_uv_layout_stretch | FAIL | 11 | adapter |  |
| 339_uv_texel_density_get | FAIL | 8 | adapter |  |
| 340_uv_straighten_border | FAIL | 7 | unsupported |  |
| 341_uv_unfold3d_pinned | FAIL | 12 | unsupported |  |
| 342_uv_unfold_legacy_pinned | FAIL | 12 | unsupported |  |
| 343_uv_move_uv_node | FAIL | 6 | unsupported |  |
| 350_layer_create_selection | FAIL | 1 | adapter |  |
| 351_layer_members_edit | FAIL | 2 | adapter |  |
| 352_layer_visibility | FAIL | 4 | adapter |  |
| 353_layer_display_type | FAIL | 4 | adapter |  |
| 354_layer_playback_delete | FAIL | 4 | adapter |  |
| 355_layer_hierarchy | PASS | 0 | adapter |  |
| 356_sets_create | PASS | 0 |  |  |
| 357_sets_add_remove | PASS | 0 |  |  |
| 358_sets_components | FAIL | 5 |  |  |
| 359_partition | FAIL | 2 | unsupported |  |
| 360_sets_union_intersection | FAIL | 4 | unsupported |  |

## Details

### 300_io_cube_transform: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


### 300_io_cube_transform@fbx: FAIL

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'
- pCube1 rotateX: Maya 20, ours 14.2249; rotateY: Maya 35, ours 35.4132; rotateZ: Maya 10, ours 8.1777

- note: file interop row: not compared: history, outputs, selection

### 300_io_cube_transform@obj: FAIL

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.

- pCubeShape1 UV set: Maya map1, ours UVMap

- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 300_io_cube_transform@abc: FAIL

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.

- pCubeShape1 UV set: Maya map1, ours uv

- note: file interop row: not compared: anim, history, outputs, selection

### 300_io_cube_transform@re-fbx: PASS

File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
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

### 301_io_hierarchy: FAIL

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.

- innerGrp translateX: Maya 2, ours 1.5; translateY: Maya 0, ours -0.134
- innerGrp rotate_pivot_wsX: Maya 1.6973, ours 1.2705; rotate_pivot_wsY: Maya 4, ours 3.866; rotate_pivot_wsZ: Maya -2.7308, ours -2.554
- innerGrp world position: Maya (2.0509, 3.134, -3.0843), ours (1.6241, 3, -2.9076)
- outerGrp rotate_pivot_wsX: Maya 0.9665, ours 0.7165; rotate_pivot_wsY: Maya 3.558, ours 3.491
- outerGrp world position: Maya (0.2831, 3, -1.3166), ours (0.2099, 3, -1.4934)
- pCylinder1 rotate_pivot_wsX: Maya 1.6973, ours 1.2705; rotate_pivot_wsY: Maya 4, ours 3.866; rotate_pivot_wsZ: Maya -2.7308, ours -2.554
- pCylinder1 world position: Maya (1.6973, 4, -2.7308), ours (1.2705, 3.866, -2.554)
- pSphere1 rotate_pivot_wsX: Maya 0.2831, ours 0.2099; rotate_pivot_wsZ: Maya -1.3166, ours -1.4934
- pSphere1 world position: Maya (0.2831, 3, -1.3166), ours (0.2099, 3, -1.4934)
- pCylinderShape1: 16 of 16 vertices differ (max 0.481 cm)
-   vertex 14: Maya (1.8102, 5.0428, -2.3437), ours (1.3835, 4.9088, -2.167)
-   vertex 8: Maya (1.3102, 5.0428, -2.8437), ours (0.8835, 4.9088, -2.667)
-   vertex 15: Maya (1.6499, 5.116, -2.6834), ours (1.2232, 4.9821, -2.5066)
-   vertex 11: Maya (1.0376, 4.616, -2.0711), ours (0.6108, 4.4821, -1.8943)
-   vertex 10: Maya (0.8772, 4.6892, -2.4107), ours (0.4505, 4.5553, -2.234)
-   vertex 12: Maya (1.3772, 4.6892, -1.9107), ours (0.9505, 4.5553, -1.734)
-   vertex 13: Maya (1.6973, 4.866, -2.0237), ours (1.2705, 4.7321, -1.8469)
-   vertex 7: Maya (2.357, 3.384, -3.3905), ours (1.9303, 3.25, -3.2138)
-   ... 8 more
- pSphereShape1: 42 of 42 vertices differ (max 0.1913 cm)
-   vertex 1: Maya (-0.0705, 2.134, -1.6701), ours (-0.1437, 2.134, -1.8469)
-   vertex 0: Maya (0.2831, 2.134, -1.8166), ours (0.2099, 2.134, -1.9934)
-   vertex 25: Maya (-0.3293, 3.5, -1.9289), ours (-0.4025, 3.5, -2.1057)
-   vertex 9: Maya (-0.3293, 2.5, -1.9289), ours (-0.4025, 2.5, -2.1057)
-   vertex 7: Maya (0.6366, 2.134, -1.6701), ours (0.5634, 2.134, -1.8469)
-   vertex 2: Maya (-0.2169, 2.134, -1.3166), ours (-0.2901, 2.134, -1.4934)
-   vertex 6: Maya (0.7831, 2.134, -1.3166), ours (0.7099, 2.134, -1.4934)
-   vertex 40: Maya (0.2831, 2, -1.3166), ours (0.2099, 2, -1.4934)
-   ... 34 more

### 301_io_hierarchy@fbx: FAIL

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.

- innerGrp rotateOrder: Maya 'xyz', ours 'xzy'
- innerGrp translateX: Maya 2, ours 2.5; translateY: Maya 0, ours 0.134
- innerGrp rotate_pivot_wsX: Maya 1.6973, ours 2.0508; rotate_pivot_wsY: Maya 4, ours 3.134; rotate_pivot_wsZ: Maya -2.7308, ours -3.0843
- outerGrp rotateOrder: Maya 'xyz', ours 'xzy'
- outerGrp translateX: Maya 0, ours 0.2831; translateZ: Maya -2, ours -1.3166
- outerGrp rotate_pivot_wsX: Maya 0.9665, ours 0.2831; rotate_pivot_wsY: Maya 3.558, ours 3; rotate_pivot_wsZ: Maya -2, ours -1.3166
- pCylinder1 rotateOrder: Maya 'xyz', ours 'xzy'
- pSphere1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 301_io_hierarchy@obj: FAIL

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.

- mesh outerGrp pCylinder1 innerGrpShape only in ours
- mesh pSphere1 outerGrpShape only in ours

- note: mesh transforms named differently in ours: pCylinder1, pSphere1 (ours: outerGrp pCylinder1 innerGrp, pSphere1 outerGrp)
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 2 difference(s) also in Maya's own OBJ round trip (format limits, not counted): mesh pCylinderShape1 missing in ours | mesh pSphereShape1 missing in ours

### 301_io_hierarchy@abc: FAIL

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.

- innerGrp translateX: Maya 2, ours 2.5; translateY: Maya 0, ours 0.134
- innerGrp rotate_pivot_wsX: Maya 1.6973, ours 2.0508; rotate_pivot_wsY: Maya 4, ours 3.134; rotate_pivot_wsZ: Maya -2.7308, ours -3.0843
- outerGrp translateX: Maya 0, ours 0.2831; translateZ: Maya -2, ours -1.3166
- outerGrp rotate_pivot_wsX: Maya 0.9665, ours 0.2831; rotate_pivot_wsY: Maya 3.558, ours 3; rotate_pivot_wsZ: Maya -2, ours -1.3166
- pCylinderShape1 UV set: Maya map1, ours uv
- pSphereShape1 UV set: Maya map1, ours uv

- note: file interop row: not compared: anim, history, outputs, selection

### 301_io_hierarchy@re-fbx: FAIL

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.

- innerGrp shape: Maya None, ours 'innerGrpShape'
- innerGrp shape_type: Maya None, ours 'locator'
- innerGrp translateX: Maya 2, ours 0.7835; translateY: Maya 0, ours 0.375
- innerGrp rotate_pivot_wsX: Maya 1.6973, ours 1.2705; rotate_pivot_wsY: Maya 4, ours 3.866; rotate_pivot_wsZ: Maya -2.7308, ours -2.554
- innerGrp world position: Maya (2.0509, 3.134, -3.0843), ours (1.2705, 3.866, -2.554)
- outerGrp shape: Maya None, ours 'outerGrpShape'
- outerGrp shape_type: Maya None, ours 'locator'
- outerGrp translateX: Maya 0, ours 0.7165; translateY: Maya 3, ours 3.491
- outerGrp rotate_pivot_wsX: Maya 0.9665, ours 0.7165; rotate_pivot_wsY: Maya 3.558, ours 3.491
- outerGrp world position: Maya (0.2831, 3, -1.3166), ours (0.7165, 3.491, -2)
- pCylinder1 translateX: Maya 0, ours -0.1875; translateY: Maya 1, ours -0.3248; translateZ: Maya 0, ours 0.375
- pCylinder1 rotateX: Maya 0, ours 90; rotateY: Maya 0, ours -30; rotateZ: Maya 0, ours -30
- pCylinder1 rotate_pivot_wsX: Maya 1.6973, ours 1.5357; rotate_pivot_wsY: Maya 4, ours 3.491; rotate_pivot_wsZ: Maya -2.7308, ours -2.2888
- pCylinder1 world matrix axes: Maya (0.6124, 0.5, -0.6124, 0, -0.3536, 0.866, 0.3536, 0, 0.7071, 0, 0.7071), ours (0.9659, 5.766e-08, -0.2588, 0, 0.2588, -3.329e-08, 0.9659, 0, 4.708e-08, -1, -4.708e-08)
- pCylinder1 world position: Maya (1.6973, 4, -2.7308), ours (1.5357, 3.491, -2.2888)
- pSphere1 translateX: Maya 0, ours -0.7165; translateY: Maya 0, ours -0.491
- pSphere1 rotate_pivot_wsX: Maya 0.2831, ours 0.2099; rotate_pivot_wsZ: Maya -1.3166, ours -1.4934
- pSphere1 world position: Maya (0.2831, 3, -1.3166), ours (0.2099, 3, -1.4934)
- pCylinderShape1: 16 of 16 vertices differ (max 2.145 cm)
-   vertex 14: Maya (1.8102, 5.0428, -2.3437), ours (2.136, 3.1375, -1.4144)
-   vertex 15: Maya (1.6499, 5.116, -2.6834), ours (2.2775, 3.491, -1.4523)
-   vertex 8: Maya (1.3102, 5.0428, -2.8437), ours (2.136, 3.8446, -1.4144)
-   vertex 13: Maya (1.6973, 4.866, -2.0237), ours (1.7945, 2.991, -1.3229)
-   vertex 9: Maya (0.9902, 4.866, -2.7308), ours (1.7945, 3.991, -1.3229)
-   vertex 12: Maya (1.3772, 4.6892, -1.9107), ours (1.453, 3.1375, -1.2314)
-   vertex 10: Maya (0.8772, 4.6892, -2.4107), ours (1.453, 3.8446, -1.2314)
-   vertex 11: Maya (1.0376, 4.616, -2.0711), ours (1.3115, 3.491, -1.1935)
-   ... 8 more
- pSphereShape1: 42 of 42 vertices differ (max 0.1913 cm)
-   vertex 22: Maya (1.2831, 3, -1.3166), ours (1.2099, 3, -1.4934)
-   vertex 14: Maya (1.1491, 2.5, -1.3166), ours (1.0759, 2.5, -1.4934)
-   vertex 30: Maya (1.1491, 3.5, -1.3166), ours (1.0759, 3.5, -1.4934)
-   vertex 8: Maya (0.2831, 2.5, -2.1826), ours (0.2099, 2.5, -2.3594)
-   vertex 24: Maya (0.2831, 3.5, -2.1826), ours (0.2099, 3.5, -2.3594)
-   vertex 16: Maya (0.2831, 3, -2.3166), ours (0.2099, 3, -2.4934)
-   vertex 6: Maya (0.7831, 2.134, -1.3166), ours (0.7099, 2.134, -1.4934)
-   vertex 38: Maya (0.7831, 3.866, -1.3166), ours (0.7099, 3.866, -1.4934)
-   ... 34 more

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): innerGrp.translateX, innerGrp.translateY, innerGrp.translateZ, innerGrp.scaleX, innerGrp.scaleY, innerGrp.scaleZ, innerGrp.rotateX, innerGrp.rotateY, innerGrp.rotateZ, outerGrp.translateX, outerGrp.translateY, outerGrp.translateZ, outerGrp.scaleX, outerGrp.scaleY, outerGrp.scaleZ, outerGrp.rotateX, outerGrp.rotateY, outerGrp.rotateZ, pCylinder1.translateX, pCylinder1.translateY, pCylinder1.translateZ, pCylinder1.scaleX, pCylinder1.scaleY, pCylinder1.scaleZ, pCylinder1.rotateX, pCylinder1.rotateY, pCylinder1.rotateZ, pSphere1.translateX, pSphere1.translateY, pSphere1.translateZ, pSphere1.scaleX, pSphere1.scaleY, pSphere1.scaleZ, pSphere1.rotateX, pSphere1.rotateY, pSphere1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 4 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | pSphere1 shape: Maya 'pSphereShape1', ours 'pSphere1Shape' | Maya names the shape pCylinderShape1, ours pCylinder1Shape | Maya names the shape pSphereShape1, ours pSphere1Shape

### 301_io_hierarchy@re-abc: FAIL

File interop: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated.

- innerGrp translateX: Maya 2, ours 0.7835; translateY: Maya 0, ours 0.375
- innerGrp rotate_pivot_wsX: Maya 1.6973, ours 1.2705; rotate_pivot_wsY: Maya 4, ours 3.866; rotate_pivot_wsZ: Maya -2.7308, ours -2.554
- innerGrp world position: Maya (2.0509, 3.134, -3.0843), ours (1.2705, 3.866, -2.554)
- outerGrp translateX: Maya 0, ours 0.7165; translateY: Maya 3, ours 3.491
- outerGrp rotate_pivot_wsX: Maya 0.9665, ours 0.7165; rotate_pivot_wsY: Maya 3.558, ours 3.491
- outerGrp world position: Maya (0.2831, 3, -1.3166), ours (0.7165, 3.491, -2)
- pCylinder1 translateY: Maya 1, ours 2.384e-07
- pCylinder1 rotate_pivot_wsX: Maya 1.6973, ours 1.2705; rotate_pivot_wsY: Maya 4, ours 3.866; rotate_pivot_wsZ: Maya -2.7308, ours -2.554
- pCylinder1 world position: Maya (1.6973, 4, -2.7308), ours (1.2705, 3.866, -2.554)
- pSphere1 translateX: Maya 0, ours -0.7165; translateY: Maya 0, ours -0.491
- pSphere1 rotate_pivot_wsX: Maya 0.2831, ours 0.2099; rotate_pivot_wsZ: Maya -1.3166, ours -1.4934
- pSphere1 world position: Maya (0.2831, 3, -1.3166), ours (0.2099, 3, -1.4934)
- pCylinderShape1: 16 of 16 vertices differ (max 0.481 cm)
-   vertex 7: Maya (2.357, 3.384, -3.3905), ours (1.9303, 3.25, -3.2138)
-   vertex 6: Maya (2.5174, 3.3108, -3.0509), ours (2.0906, 3.1768, -2.8741)
-   vertex 15: Maya (1.6499, 5.116, -2.6834), ours (1.2232, 4.9821, -2.5066)
-   vertex 14: Maya (1.8102, 5.0428, -2.3437), ours (1.3835, 4.9088, -2.167)
-   vertex 5: Maya (2.4044, 3.134, -2.7308), ours (1.9776, 3, -2.554)
-   vertex 0: Maya (2.0174, 3.3108, -3.5509), ours (1.5906, 3.1768, -3.3741)
-   vertex 3: Maya (1.7447, 2.884, -2.7782), ours (1.3179, 2.75, -2.6014)
-   vertex 1: Maya (1.6973, 3.134, -3.4379), ours (1.2705, 3, -3.2611)
-   ... 8 more
- pSphereShape1: 42 of 42 vertices differ (max 0.1913 cm)
-   vertex 22: Maya (1.2831, 3, -1.3166), ours (1.2099, 3, -1.4934)
-   vertex 21: Maya (0.9902, 3, -0.6095), ours (0.917, 3, -0.7862)
-   vertex 14: Maya (1.1491, 2.5, -1.3166), ours (1.0759, 2.5, -1.4934)
-   vertex 30: Maya (1.1491, 3.5, -1.3166), ours (1.0759, 3.5, -1.4934)
-   vertex 9: Maya (-0.3293, 2.5, -1.9289), ours (-0.4025, 2.5, -2.1057)
-   vertex 25: Maya (-0.3293, 3.5, -1.9289), ours (-0.4025, 3.5, -2.1057)
-   vertex 13: Maya (0.8955, 2.5, -0.7042), ours (0.8222, 2.5, -0.881)
-   vertex 29: Maya (0.8955, 3.5, -0.7042), ours (0.8222, 3.5, -0.881)
-   ... 34 more

- note: Maya File > Import of the kit's abc export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, history, outputs, selection

### 302_io_primitives: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


### 302_io_primitives@fbx: FAIL

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).

- pCone1 rotateOrder: Maya 'xyz', ours 'xzy'
- pCylinder1 rotateOrder: Maya 'xyz', ours 'xzy'
- pPlane1 rotateOrder: Maya 'xyz', ours 'xzy'
- pSphere1 rotateOrder: Maya 'xyz', ours 'xzy'
- pTorus1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 302_io_primitives@obj: FAIL

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).

- pConeShape1 UV set: Maya map1, ours UVMap
- pCylinderShape1 UV set: Maya map1, ours UVMap
- pPlaneShape1 UV set: Maya map1, ours UVMap
- pSphereShape1 UV set: Maya map1, ours UVMap
- pTorusShape1 UV set: Maya map1, ours UVMap

- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 302_io_primitives@abc: FAIL

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).

- pConeShape1 UV set: Maya map1, ours uv
- pCylinderShape1 UV set: Maya map1, ours uv
- pPlaneShape1 UV set: Maya map1, ours uv
- pSphereShape1 UV set: Maya map1, ours uv
- pTorusShape1 UV set: Maya map1, ours uv

- note: file interop row: not compared: anim, history, outputs, selection

### 302_io_primitives@re-fbx: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): pCone1.translateX, pCone1.translateY, pCone1.translateZ, pCone1.scaleX, pCone1.scaleY, pCone1.scaleZ, pCone1.rotateX, pCone1.rotateY, pCone1.rotateZ, pCylinder1.translateX, pCylinder1.translateY, pCylinder1.translateZ, pCylinder1.scaleX, pCylinder1.scaleY, pCylinder1.scaleZ, pCylinder1.rotateX, pCylinder1.rotateY, pCylinder1.rotateZ, pPlane1.translateX, pPlane1.translateY, pPlane1.translateZ, pPlane1.scaleX, pPlane1.scaleY, pPlane1.scaleZ, pPlane1.rotateX, pPlane1.rotateY, pPlane1.rotateZ, pSphere1.translateX, pSphere1.translateY, pSphere1.translateZ, pSphere1.scaleX, pSphere1.scaleY, pSphere1.scaleZ, pSphere1.rotateX, pSphere1.rotateY, pSphere1.rotateZ, pTorus1.translateX, pTorus1.translateY, pTorus1.translateZ, pTorus1.scaleX, pTorus1.scaleY, pTorus1.scaleZ, pTorus1.rotateX, pTorus1.rotateY, pTorus1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 10 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCone1 shape: Maya 'pConeShape1', ours 'pCone1Shape' | pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | pPlane1 shape: Maya 'pPlaneShape1', ours 'pPlane1Shape' | pSphere1 shape: Maya 'pSphereShape1', ours 'pSphere1Shape' | pTorus1 shape: Maya 'pTorusShape1', ours 'pTorus1Shape' | Maya names the shape pConeShape1, ours pCone1Shape | Maya names the shape pCylinderShape1, ours pCylinder1Shape | Maya names the shape pPlaneShape1, ours pPlane1Shape | Maya names the shape pSphereShape1, ours pSphere1Shape | Maya names the shape pTorusShape1, ours pTorus1Shape

### 302_io_primitives@re-obj: PASS

File interop: polySphere, polyCylinder, polyCone, polyTorus and polyPlane side by side (default UVs).


- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 5 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pConeShape1, ours pCone1Shape | Maya names the shape pCylinderShape1, ours pCylinder1Shape | Maya names the shape pPlaneShape1, ours pPlane1Shape | Maya names the shape pSphereShape1, ours pSphere1Shape | Maya names the shape pTorusShape1, ours pTorus1Shape

### 303_io_bevel_uv: FAIL

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1: same shape, different vertex order (40 of 48 vertices; Maya->ours 0->5, 1->0, 2->3, 3->1, 5->2, 6->9, 8->10, 9->8, 10->11, 11->6)
- pCubeShape1: same faces, different face ids (38 of 38 faces; Maya->ours 0->28, 1->29, 2->9, 3->8, 4->17, 5->16, 6->30, 7->31, 8->19, 9->18, 10->21, 11->20, 12->11, 13->10, 14->23, 15->22, 16->)
- pCubeShape1: same edges, different edge ids (82 of 84 edges)
- pCubeShape1: vertex normals differ on 30 of 38 faces
-   face 0 normals: Maya ((-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0)), ours ((-0.0311, -0.999, 0.0311), (-0.3827, -0.9239, -6.975e-08), (-0.3827, -0.9239, -6.975e-08), (-0.0311, -0.999, -0.0311))
-   face 1 normals: Maya ((-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0)), ours ((-0.9239, -0.3827, -2.889e-08), (-0.999, -0.0311, 0.0311), (-0.999, -0.0311, -0.0311), (-0.9239, -0.3827, -2.889e-08))
-   face 2 normals: Maya ((0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239)), ours ((-0.0311, -0.0311, 0.999), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0.0311, -0.0311, 0.999))
-   face 3 normals: Maya ((0, -0.9239, 0.3827), (0, -0.9239, 0.3827), (0, -0.9239, 0.3827), (0, -0.9239, 0.3827)), ours ((0, -0.9239, 0.3827), (-0.0311, -0.999, 0.0311), (0.0311, -0.999, 0.0311), (0, -0.9239, 0.3827))
-   face 4 normals: Maya ((-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827)), ours ((-0.999, -0.0311, 0.0311), (-0.9239, -2.889e-08, 0.3827), (-0.9239, -2.889e-08, 0.3827), (-0.999, 0.0311, 0.0311))
-   face 5 normals: Maya ((-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239)), ours ((-0.3827, -6.975e-08, 0.9239), (-0.0311, -0.0311, 0.999), (-0.0311, 0.0311, 0.999), (-0.3827, -6.975e-08, 0.9239))
-   face 6 normals: Maya ((0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0)), ours ((0.999, -0.0311, 0.0311), (0.9239, -0.3827, -2.889e-08), (0.9239, -0.3827, -2.889e-08), (0.999, -0.0311, -0.0311))
-   face 7 normals: Maya ((0.3827, -0.9239, 0), (0.3827, -0.9239, 0), (0.3827, -0.9239, 0), (0.3827, -0.9239, 0)), ours ((0.3827, -0.9239, -6.975e-08), (0.0311, -0.999, 0.0311), (0.0311, -0.999, -0.0311), (0.3827, -0.9239, -6.975e-08))
-   ... 22 more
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

### 303_io_bevel_uv@fbx: FAIL

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: pCubeShape1 UV count: Maya 132 (with UVs no face uses), 66 used by faces like ours
- note: file interop row: not compared: history, outputs, selection

### 303_io_bevel_uv@obj: FAIL

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1 UV set: Maya map1, ours UVMap

- note: pCubeShape1 UV count: Maya 132 (with UVs no face uses), 66 used by faces like ours
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 303_io_bevel_uv@abc: FAIL

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1 UV set: Maya map1, ours uv

- note: pCubeShape1 UV count: Maya 132 (with UVs no face uses), 66 used by faces like ours
- note: file interop row: not compared: anim, history, outputs, selection

### 303_io_bevel_uv@re-fbx: FAIL

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1: same shape, different vertex order (40 of 48 vertices; Maya->ours 0->5, 1->0, 2->3, 3->1, 5->2, 6->9, 8->10, 9->8, 10->11, 11->6)
- pCubeShape1: same faces, different face ids (38 of 38 faces; Maya->ours 0->28, 1->29, 2->9, 3->8, 4->17, 5->16, 6->30, 7->31, 8->19, 9->18, 10->21, 11->20, 12->11, 13->10, 14->23, 15->22, 16->)
- pCubeShape1: vertex normals differ on 30 of 38 faces
-   face 0 normals: Maya ((-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0)), ours ((-0.0311, -0.999, 0.0311), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.0311, -0.999, -0.0311))
-   face 1 normals: Maya ((-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0)), ours ((-0.9239, -0.3827, 0), (-0.999, -0.0311, 0.0311), (-0.999, -0.0311, -0.0311), (-0.9239, -0.3827, 0))
-   face 2 normals: Maya ((0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239)), ours ((-0.0311, -0.0311, 0.999), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0.0311, -0.0311, 0.999))
-   face 3 normals: Maya ((0, -0.9239, 0.3827), (0, -0.9239, 0.3827), (0, -0.9239, 0.3827), (0, -0.9239, 0.3827)), ours ((0, -0.9239, 0.3827), (-0.0311, -0.999, 0.0311), (0.0311, -0.999, 0.0311), (0, -0.9239, 0.3827))
-   face 4 normals: Maya ((-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827)), ours ((-0.999, -0.0311, 0.0311), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.999, 0.0311, 0.0311))
-   face 5 normals: Maya ((-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239)), ours ((-0.3827, 0, 0.9239), (-0.0311, -0.0311, 0.999), (-0.0311, 0.0311, 0.999), (-0.3827, 0, 0.9239))
-   face 6 normals: Maya ((0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0)), ours ((0.999, -0.0311, 0.0311), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.999, -0.0311, -0.0311))
-   face 7 normals: Maya ((0.3827, -0.9239, 0), (0.3827, -0.9239, 0), (0.3827, -0.9239, 0), (0.3827, -0.9239, 0)), ours ((0.3827, -0.9239, 0), (0.0311, -0.999, 0.0311), (0.0311, -0.999, -0.0311), (0.3827, -0.9239, 0))
-   ... 22 more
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
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 303_io_bevel_uv@re-obj: FAIL

File interop: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals.

- pCubeShape1: same shape, different vertex order (40 of 48 vertices; Maya->ours 0->5, 1->0, 2->3, 3->1, 5->2, 6->9, 8->10, 9->8, 10->11, 11->6)
- pCubeShape1: same faces, different face ids (38 of 38 faces; Maya->ours 0->28, 1->29, 2->9, 3->8, 4->17, 5->16, 6->30, 7->31, 8->19, 9->18, 10->21, 11->20, 12->11, 13->10, 14->23, 15->22, 16->)
- pCubeShape1: vertex normals differ on 30 of 38 faces
-   face 0 normals: Maya ((-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0)), ours ((-0.0311, -0.999, 0.0311), (-0.3827, -0.9239, 0), (-0.3827, -0.9239, 0), (-0.0311, -0.999, -0.0311))
-   face 1 normals: Maya ((-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0), (-0.9239, -0.3827, 0)), ours ((-0.9239, -0.3827, 0), (-0.999, -0.0311, 0.0311), (-0.999, -0.0311, -0.0311), (-0.9239, -0.3827, 0))
-   face 2 normals: Maya ((0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239)), ours ((-0.0311, -0.0311, 0.999), (0, -0.3827, 0.9239), (0, -0.3827, 0.9239), (0.0311, -0.0311, 0.999))
-   face 3 normals: Maya ((0, -0.9239, 0.3827), (0, -0.9239, 0.3827), (0, -0.9239, 0.3827), (0, -0.9239, 0.3827)), ours ((0, -0.9239, 0.3827), (-0.0311, -0.999, 0.0311), (0.0311, -0.999, 0.0311), (0, -0.9239, 0.3827))
-   face 4 normals: Maya ((-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827)), ours ((-0.999, -0.0311, 0.0311), (-0.9239, 0, 0.3827), (-0.9239, 0, 0.3827), (-0.999, 0.0311, 0.0311))
-   face 5 normals: Maya ((-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239), (-0.3827, 0, 0.9239)), ours ((-0.3827, 0, 0.9239), (-0.0311, -0.0311, 0.999), (-0.0311, 0.0311, 0.999), (-0.3827, 0, 0.9239))
-   face 6 normals: Maya ((0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0)), ours ((0.999, -0.0311, 0.0311), (0.9239, -0.3827, 0), (0.9239, -0.3827, 0), (0.999, -0.0311, -0.0311))
-   face 7 normals: Maya ((0.3827, -0.9239, 0), (0.3827, -0.9239, 0), (0.3827, -0.9239, 0), (0.3827, -0.9239, 0)), ours ((0.3827, -0.9239, 0), (0.0311, -0.999, 0.0311), (0.0311, -0.999, -0.0311), (0.3827, -0.9239, 0))
-   ... 22 more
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

### 304_io_hard_soft_normals: FAIL

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.

- error in ours: RuntimeError: Components are not supported: pCylinder1.e[16]
- pCylinderShape1 history: Maya polySoftEdge2, polySoftEdge1, polyCylinder1, ours polyCylinder1
- selection: Maya [], ours ['pCylinder1']

- note: polySoftEdge is not in the kit's cmds shim: run through the harness stand-in allset.soften_harden (Mesh Display > Soften/Harden Edges)

### 304_io_hard_soft_normals@fbx: FAIL

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.

- pCylinder1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 304_io_hard_soft_normals@obj: FAIL

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.

- pCylinderShape1 UV set: Maya map1, ours UVMap

- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 304_io_hard_soft_normals@abc: FAIL

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.

- pCylinderShape1 UV set: Maya map1, ours uv

- note: file interop row: not compared: anim, history, outputs, selection

### 304_io_hard_soft_normals@re-fbx: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: animation only in ours (file keys every channel): pCylinder1.translateX, pCylinder1.translateY, pCylinder1.translateZ, pCylinder1.scaleX, pCylinder1.scaleY, pCylinder1.scaleZ, pCylinder1.rotateX, pCylinder1.rotateY, pCylinder1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | Maya names the shape pCylinderShape1, ours pCylinder1Shape

### 304_io_hard_soft_normals@re-obj: PASS

File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals.


- note: Maya File > Import of the kit's obj export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pCylinderShape1, ours pCylinder1Shape

### 305_io_extrude_uvs: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlaneShape1 vertices: Maya 17, ours 16
- pPlaneShape1 edges: Maya 28, ours 27
- pPlaneShape1 UV count: Maya 17, ours 16

- note: pPlaneShape1: normals not compared (faces don't match)

### 305_io_extrude_uvs@fbx: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlane1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 305_io_extrude_uvs@obj: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlaneShape1 UV set: Maya map1, ours UVMap

- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 305_io_extrude_uvs@abc: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlaneShape1 UV set: Maya map1, ours uv

- note: file interop row: not compared: anim, history, outputs, selection

### 305_io_extrude_uvs@re-fbx: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlaneShape1 vertices: Maya 17, ours 16
- pPlaneShape1 edges: Maya 28, ours 27
- pPlaneShape1 UV count: Maya 17, ours 16

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: pPlaneShape1: normals not compared (faces don't match)
- note: animation only in ours (file keys every channel): pPlane1.translateX, pPlane1.translateY, pPlane1.translateZ, pPlane1.scaleX, pPlane1.scaleY, pPlane1.scaleZ, pPlane1.rotateX, pPlane1.rotateY, pPlane1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pPlane1 shape: Maya 'pPlaneShape1', ours 'pPlane1Shape' | Maya names the shape pPlaneShape1, ours pPlane1Shape

### 305_io_extrude_uvs@re-obj: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlaneShape1 vertices: Maya 17, ours 16
- pPlaneShape1 edges: Maya 28, ours 27
- pPlaneShape1 UV count: Maya 17, ours 16

- note: Maya File > Import of the kit's obj export; scene built by the kit's shim run of the scenario
- note: pPlaneShape1: normals not compared (faces don't match)
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pPlaneShape1, ours pPlane1Shape

### 306_io_rotate_orders: PASS

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).


### 306_io_rotate_orders@fbx: FAIL

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).

- ro_xyz rotateOrder: Maya 'xyz', ours 'xzy'
- ro_xyz rotateX: Maya 30, ours -20.7685; rotateY: Maya 45, ours 63.435; rotateZ: Maya 60, ours 37.7612
- ro_yxz rotateOrder: Maya 'yxz', ours 'xzy'
- ro_yxz rotateX: Maya 30, ours -45.1704; rotateY: Maya 45, ours 85.577; rotateZ: Maya 60, ours 52.1061
- ro_yzx rotateOrder: Maya 'yzx', ours 'xzy'
- ro_yzx rotateX: Maya 30, ours -22.2077; rotateY: Maya 45, ours 40.8934; rotateZ: Maya 60, ours 62.1144
- ro_zxy rotateOrder: Maya 'zxy', ours 'xzy'
- ro_zxy rotateX: Maya 30, ours 49.1066; rotateY: Maya 45, ours 4.1066; rotateZ: Maya 60, ours 48.5904
- ro_zyx rotateOrder: Maya 'zyx', ours 'xzy'
- ro_zyx rotateX: Maya 30, ours 70.2661; rotateY: Maya 45, ours -19.7339; rotateZ: Maya 60, ours 67.9378

- note: file interop row: not compared: history, outputs, selection

### 306_io_rotate_orders@abc: FAIL

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).

- ro_xzy rotateOrder: Maya 'xzy', ours 'xyz'
- ro_xzy rotateX: Maya 30, ours 70.8934; rotateY: Maya 45, ours 20.7048; rotateZ: Maya 60, ours 67.7924
- ro_yxz rotateOrder: Maya 'yxz', ours 'xyz'
- ro_yxz rotateX: Maya 30, ours 39.2315; rotateY: Maya 45, ours 37.7612; rotateZ: Maya 60, ours 86.5651
- ro_yzx rotateOrder: Maya 'yzx', ours 'xyz'
- ro_yzx rotateX: Maya 30, ours 15.2252; rotateY: Maya 45, ours 17.8295; rotateZ: Maya 60, ours 68.1986
- ro_zxy rotateOrder: Maya 'zxy', ours 'xyz'
- ro_zxy rotateX: Maya 30, ours 52.1889; rotateY: Maya 45, ours 2.715; rotateZ: Maya 60, ours 48.6634
- ro_zyx rotateOrder: Maya 'zyx', ours 'xyz'
- ro_zyx rotateX: Maya 30, ours 51.8766; rotateY: Maya 45, ours -7.2863; rotateZ: Maya 60, ours 69.1188

- note: file interop row: not compared: anim, history, outputs, selection

### 306_io_rotate_orders@re-fbx: FAIL

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).

- ro_xzy rotateOrder: Maya 'xzy', ours 'xyz'
- ro_xzy rotateX: Maya 30, ours 70.8934; rotateY: Maya 45, ours 20.7048; rotateZ: Maya 60, ours 67.7924
- ro_yxz rotateOrder: Maya 'yxz', ours 'xyz'
- ro_yxz rotateX: Maya 30, ours 39.2315; rotateY: Maya 45, ours 37.7612; rotateZ: Maya 60, ours 86.5651
- ro_yzx rotateOrder: Maya 'yzx', ours 'xyz'
- ro_yzx rotateX: Maya 30, ours 15.2252; rotateY: Maya 45, ours 17.8295; rotateZ: Maya 60, ours 68.1986
- ro_zxy rotateOrder: Maya 'zxy', ours 'xyz'
- ro_zxy rotateX: Maya 30, ours 52.1889; rotateY: Maya 45, ours 2.715; rotateZ: Maya 60, ours 48.6634
- ro_zyx rotateOrder: Maya 'zyx', ours 'xyz'
- ro_zyx rotateX: Maya 30, ours 51.8766; rotateY: Maya 45, ours -7.2862; rotateZ: Maya 60, ours 69.1188

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): ro_xyz.translateX, ro_xyz.translateY, ro_xyz.translateZ, ro_xyz.scaleX, ro_xyz.scaleY, ro_xyz.scaleZ, ro_xyz.rotateX, ro_xyz.rotateY, ro_xyz.rotateZ, ro_xzy.translateX, ro_xzy.translateY, ro_xzy.translateZ, ro_xzy.scaleX, ro_xzy.scaleY, ro_xzy.scaleZ, ro_xzy.rotateX, ro_xzy.rotateY, ro_xzy.rotateZ, ro_yxz.translateX, ro_yxz.translateY, ro_yxz.translateZ, ro_yxz.scaleX, ro_yxz.scaleY, ro_yxz.scaleZ, ro_yxz.rotateX, ro_yxz.rotateY, ro_yxz.rotateZ, ro_yzx.translateX, ro_yzx.translateY, ro_yzx.translateZ, ro_yzx.scaleX, ro_yzx.scaleY, ro_yzx.scaleZ, ro_yzx.rotateX, ro_yzx.rotateY, ro_yzx.rotateZ, ro_zxy.translateX, ro_zxy.translateY, ro_zxy.translateZ, ro_zxy.scaleX, ro_zxy.scaleY, ro_zxy.scaleZ, ro_zxy.rotateX, ro_zxy.rotateY, ro_zxy.rotateZ, ro_zyx.translateX, ro_zyx.translateY, ro_zyx.translateZ, ro_zyx.scaleX, ro_zyx.scaleY, ro_zyx.scaleZ, ro_zyx.rotateX, ro_zyx.rotateY, ro_zyx.rotateZ
- note: file interop row: not compared: history, outputs, selection

### 306_io_rotate_orders@re-abc: FAIL

File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx).

- ro_xzy rotateOrder: Maya 'xzy', ours 'xyz'
- ro_xzy rotateX: Maya 30, ours 70.8934; rotateY: Maya 45, ours 20.7048; rotateZ: Maya 60, ours 67.7923
- ro_yxz rotateOrder: Maya 'yxz', ours 'xyz'
- ro_yxz rotateX: Maya 30, ours 39.2315; rotateY: Maya 45, ours 37.7612; rotateZ: Maya 60, ours 86.5651
- ro_yzx rotateOrder: Maya 'yzx', ours 'xyz'
- ro_yzx rotateX: Maya 30, ours 15.2252; rotateY: Maya 45, ours 17.8295; rotateZ: Maya 60, ours 68.1986
- ro_zxy rotateOrder: Maya 'zxy', ours 'xyz'
- ro_zxy rotateX: Maya 30, ours 52.1889; rotateY: Maya 45, ours 2.715; rotateZ: Maya 60, ours 48.6634
- ro_zyx rotateOrder: Maya 'zyx', ours 'xyz'
- ro_zyx rotateX: Maya 30, ours 51.8766; rotateY: Maya 45, ours -7.2862; rotateZ: Maya 60, ours 69.1188

- note: Maya File > Import of the kit's abc export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: anim, history, outputs, selection

### 307_io_pivots: FAIL

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.

- pCubeShape1 history: Maya polyCube1, ours (none)

### 307_io_pivots@fbx: FAIL

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'
- pCube1 translateX: Maya 2, ours 1.4393; translateY: Maya 0, ours -0.5; translateZ: Maya 0, ours -0.25
- pCube1 rotate_pivot_wsX: Maya 2.5, ours 1.4393; rotate_pivot_wsZ: Maya 0.5, ours -0.25

- note: file interop row: not compared: history, outputs, selection

### 307_io_pivots@abc: FAIL

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.

- pCube1 translateX: Maya 2, ours 1.4393; translateY: Maya 0, ours -0.5; translateZ: Maya 0, ours -0.25
- pCube1 rotate_pivot_wsX: Maya 2.5, ours 1.4393; rotate_pivot_wsZ: Maya 0.5, ours -0.25

- note: file interop row: not compared: anim, history, outputs, selection

### 307_io_pivots@re-fbx: FAIL

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.

- pCube1 translateX: Maya 2, ours 2.5; translateY: Maya 0, ours -0.5; translateZ: Maya 0, ours 0.5
- pCube1 world position: Maya (1.4393, -0.5, -0.25), ours (2.5, -0.5, 0.5)

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 308_io_anim_linear: FAIL

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).

- pCube1.translateX in-between values differ on 20 frames (worst frame 21: Maya -0.25, ours -0.9062)
- pCube1.rotateY in-between values differ on 21 frames (worst frame 19: Maya 142.5, ours 160.4662)

- note: pCube1.translateX tangents: Maya linear/linear, ours auto_clamped/auto_clamped
- note: pCube1.rotateY tangents: Maya linear/linear, ours auto_clamped/auto_clamped

### 308_io_anim_linear@fbx: FAIL

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: pCube1.translateX tangents: Maya linear/linear, ours auto_clamped/auto_clamped
- note: pCube1.rotateY tangents: Maya linear/linear, ours auto_clamped/auto_clamped
- note: animation only in ours (file keys every channel): pCube1.translateZ, pCube1.translateY, pCube1.rotateX, pCube1.rotateZ, pCube1.scaleX, pCube1.scaleZ, pCube1.scaleY
- note: file interop row: not compared: history, outputs, selection

### 308_io_anim_linear@abc: FAIL

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).

- pCube1 translateX: Maya 0, ours -2
- pCube1 rotateY: Maya 0, ours 180
- pCube1 rotate_pivot_wsX: Maya 0, ours -2
- pCube1 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (-1, -2.46e-14, 3.258e-07, 0, 2.46e-14, 1, 1.51e-07, 0, -3.258e-07, 1.51e-07, -1)
- pCube1 world position: Maya (0, 0, 0), ours (-2, 0, 0)

- note: file interop row: not compared: anim, history, outputs, selection

### 308_io_anim_linear@re-fbx: FAIL

File interop: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24).

- pCube1.translateX key times: Maya (1, 12, 24), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250)
- pCube1.translateX key values: Maya (0, 5, -2), ours (0, 0.1165, 0.4358, 0.9128, 1.5026, 2.16, 2.84, 3.4974, 4.0872, 4.5642, 4.8835, 5, 4.8623, 4.4815, 3.9062, 3.1852, 2.3669, 1.5, 0.6331, -0.1852, -0.9062, -1.4815, -1.8623, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2)
- pCube1.translateX in-between values differ on 5 frames (worst frame 21: Maya -0.25, ours -0.9062)
- pCube1.rotateY key times: Maya (1, 12, 24), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250)
- pCube1.rotateY key values: Maya (0, 90, 180), ours (-0, 1.1223, 4.3379, 9.4195, 16.1402, 24.2728, 33.5901, 43.8652, 54.8708, 66.3799, 78.1653, 90, 101.6723, 113.0328, 123.9473, 134.282, 143.9026, 152.6754, 160.4662, 167.141, 172.5658, 176.6066, 179.1293, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180, 180)
- pCube1.rotateY in-between values differ on 5 frames (worst frame 5: Maya 32.7273, ours 16.1402)

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: pCube1.translateX tangents: Maya linear/linear, ours fixed/fixed
- note: pCube1.rotateY tangents: Maya linear/linear, ours fixed/fixed
- note: animation only in ours (file keys every channel): pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 309_io_anim_tangents: FAIL

File interop: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30).

- unsupported: keyTangent
- pCube1.translateY in-between values differ on 26 frames (worst frame 29: Maya 1, ours 2.944)
- selection: Maya [], ours ['pCube1']

- note: pCube1.translateY tangents: Maya spline/spline, ours auto_clamped/auto_clamped

### 309_io_anim_tangents@fbx: FAIL

File interop: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30).

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'
- pCube1.translateY in-between values differ on 26 frames (worst frame 29: Maya 1, ours 2.8)

- note: pCube1.translateY tangents: Maya spline/spline, ours auto_clamped/auto_clamped
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateZ, pCube1.rotateX, pCube1.rotateZ, pCube1.rotateY, pCube1.scaleX, pCube1.scaleZ, pCube1.scaleY
- note: file interop row: not compared: history, outputs, selection

### 309_io_anim_tangents@re-fbx: FAIL

File interop: translate Y keys with spline, flat, clamped and stepped tangents (frames 1-30).

- pCube1.translateY key times: Maya (1, 10, 20, 30), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200)
- pCube1.translateY key values: Maya (0, 4, 1, 3), ours (0, 0.4444, 0.8889, 1.3333, 1.7778, 2.2222, 2.6667, 3.1111, 3.5556, 4, 3.7, 3.4, 3.1, 2.8, 2.5, 2.2, 1.9, 1.6, 1.3, 1, 1.2, 1.4, 1.6, 1.8, 2, 2.2, 2.4, 2.6, 2.8, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3)
- pCube1.translateY in-between values differ on 8 frames (worst frame 28: Maya 1, ours 2.6)

- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: pCube1.translateY tangents: Maya spline/spline, ours fixed/fixed
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 310_io_anim_tangent_angles: FAIL

File interop: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve).

- unsupported: keyTangent
- pCube1.translateZ in-between values differ on 21 frames (worst frame 4: Maya 2.8314, ours 1.0954)
- selection: Maya [], ours ['pCube1']

- note: pCube1.translateZ tangents: Maya fixed/fixed, ours auto_clamped/auto_clamped

### 310_io_anim_tangent_angles@fbx: FAIL

File interop: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve).

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'
- pCube1.translateZ in-between values differ on 21 frames (worst frame 5: Maya 3.3789, ours 2.1818)

- note: pCube1.translateZ tangents: Maya fixed/fixed, ours auto_clamped/auto_clamped
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.rotateX, pCube1.rotateZ, pCube1.rotateY, pCube1.scaleX, pCube1.scaleZ, pCube1.scaleY
- note: file interop row: not compared: history, outputs, selection

### 310_io_anim_tangent_angles@re-fbx: FAIL

File interop: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve).

- pCube1.translateZ key times: Maya (1, 12, 24), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200)
- pCube1.translateZ key values: Maya (0, 6, 0), ours (0, 0.5455, 1.0909, 1.6364, 2.1818, 2.7273, 3.2727, 3.8182, 4.3636, 4.9091, 5.4545, 6, 5.5, 5, 4.5, 4, 3.5, 3, 2.5, 2, 1.5, 1, 0.5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
- pCube1.translateZ in-between values differ on 7 frames (worst frame 4: Maya 2.8314, ours 1.6364)

- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: pCube1.translateZ tangents: Maya fixed/fixed, ours fixed/fixed
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 311_io_skin_chain: FAIL

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.

- error in ours: ValueError: No object matches name: joint2
- pCylinderShape1: skin weights differ on 6 of 30 vertices
-   vertex 18: Maya (('joint2', 0.9615), ('joint3', 0.0385)), ours (('joint1', 0.0385), ('joint2', 0.9615))
-   vertex 19: Maya (('joint2', 0.9615), ('joint3', 0.0385)), ours (('joint1', 0.0385), ('joint2', 0.9615))
-   vertex 20: Maya (('joint2', 0.9615), ('joint3', 0.0385)), ours (('joint1', 0.0385), ('joint2', 0.9615))
-   vertex 21: Maya (('joint2', 0.9615), ('joint3', 0.0385)), ours (('joint1', 0.0385), ('joint2', 0.9615))
-   vertex 22: Maya (('joint2', 0.9615), ('joint3', 0.0385)), ours (('joint1', 0.0385), ('joint2', 0.9615))
-   vertex 23: Maya (('joint2', 0.9615), ('joint3', 0.0385)), ours (('joint1', 0.0385), ('joint2', 0.9615))
- animation joint2.rotateZ missing in ours
- selection: Maya [], ours ['joint1']

### 311_io_skin_chain@fbx: FAIL

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.

- pCylinder1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: animation only in ours (file keys every channel): joint2.rotateX, joint2.rotateY
- note: file interop row: not compared: history, outputs, selection

### 311_io_skin_chain@re-fbx: FAIL

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.

- joint1 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (1.332e-07, 1, -4.371e-08, 0, -1.332e-07, 4.371e-08, 1, 0, 1, -1.332e-07, 1.332e-07)
- joint1 jointOrient: Maya (0, 0, 0), ours (90, 2.504e-06, 90)
- joint1 radius: Maya 1, ours 0.099
- joint2 translateX: Maya 0, ours 2; translateY: Maya 2, ours -2.22e-16
- joint2 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (1.332e-07, 1, -4.371e-08, 0, -1.332e-07, 4.371e-08, 1, 0, 1, -1.332e-07, 1.332e-07)
- joint2 radius: Maya 1, ours 0.0495
- joint3 translateX: Maya 0, ours 2; translateY: Maya 2, ours -2.22e-16
- joint3 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (1.332e-07, 1, -4.371e-08, 0, -1.332e-07, 4.371e-08, 1, 0, 1, -1.332e-07, 1.332e-07)
- joint3 radius: Maya 1, ours 0.0495
- joint2.rotateZ key times: Maya (1, 20), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200)
- joint2.rotateZ key values: Maya (0, 45), ours (0, -1.63e-15, 5.406e-16, -6.236e-14, -1.449e-14, 1.111e-14, 2.348e-14, -2.62e-14, -3.989e-22, -6.436e-14, 2.401e-14, -2.845e-14, 9.267e-14, 6.165e-14, 6.397e-14, 1.144e-13, -1.314e-21, 5.623e-14, -1.499e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21, -1.527e-21)
- joint2.rotateZ in-between values differ on 6 frames (worst frame 19: Maya 44.6392, ours -1.499e-21)

- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: joint2.rotateZ tangents: Maya auto/auto, ours fixed/fixed
- note: animation only in ours (file keys every channel): joint1.scaleX, joint1.scaleY, joint1.scaleZ, joint1.translateX, joint1.translateY, joint1.translateZ, joint1.rotateX, joint1.rotateY, joint1.rotateZ, joint2.scaleX, joint2.scaleY, joint2.scaleZ, joint2.translateX, joint2.translateY, joint2.translateZ, joint2.rotateX, joint2.rotateY, joint3.translateX, joint3.translateY, joint3.translateZ, joint3.scaleX, joint3.scaleY, joint3.scaleZ, joint3.rotateX, joint3.rotateY, joint3.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCylinder1 shape: Maya 'pCylinderShape1', ours 'pCylinder1Shape' | Maya names the shape pCylinderShape1, ours pCylinder1Shape

### 312_io_joint_orient: PASS

File interop: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient.


### 312_io_joint_orient@fbx: FAIL

File interop: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient.

- joint1 world matrix axes: Maya (0.8944, 0.4472, 0, 0, -0.4472, 0.8944, 0, 0, 0, 0, 1), ours (1, -9.036e-15, -6.822e-22, 0, -2.985e-15, 1, 0, 0, -2.254e-22, 2.132e-14, 1)
- joint1 jointOrient: Maya (0, -0, 26.5651), ours (0, 0, 0)
- joint2 translateX: Maya 2.2361, ours 2; translateY: Maya 2.22e-16, ours 1
- joint2 world matrix axes: Maya (0.8944, -2.776e-16, 0.4472, 0, 3.331e-16, 1, 0, 0, -0.4472, 1.388e-16, 0.8944), ours (1, 1.066e-14, -1.443e-15, 0, 1.984e-15, 1, 0, 0, 1.498e-22, -7.105e-15, 1)
- joint2 jointOrient: Maya (8.89e-16, -26.5651, -26.5651), ours (0, 0, 0)
- joint3 translateX: Maya 2.2361, ours 2; translateZ: Maya -2.22e-16, ours 1
- joint3 world matrix axes: Maya (0.4472, 0.8944, -1.665e-16, 0, -0.8944, 0.4472, -3.331e-16, 0, -3.331e-16, 3.608e-16, 1), ours (1, -2.507e-15, 5.329e-15, 0, 3.178e-14, 1, 1.421e-14, 0, -7.105e-15, -7.105e-15, 1)
- joint3 jointOrient: Maya (24.0948, 11.537, 65.9052), ours (0, 0, 0)
- joint4 translateX: Maya 2.2361, ours 1; translateY: Maya -1.221e-15, ours 2
- joint4 jointOrient: Maya (0, 0, -63.4349), ours (0, 0, 0)

- note: file interop row: not compared: history, outputs, selection

### 312_io_joint_orient@re-fbx: FAIL

File interop: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient.

- joint1 radius: Maya 1, ours 0.099
- joint2 radius: Maya 1, ours 0.099
- joint3 radius: Maya 1, ours 0.099
- joint4 radius: Maya 1, ours 0.099

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): joint1.scaleX, joint1.scaleY, joint1.scaleZ, joint1.translateX, joint1.translateY, joint1.translateZ, joint1.rotateX, joint1.rotateY, joint1.rotateZ, joint2.scaleX, joint2.scaleY, joint2.scaleZ, joint2.translateX, joint2.translateY, joint2.translateZ, joint2.rotateX, joint2.rotateY, joint2.rotateZ, joint3.scaleX, joint3.scaleY, joint3.scaleZ, joint3.translateX, joint3.translateY, joint3.translateZ, joint3.rotateX, joint3.rotateY, joint3.rotateZ, joint4.translateX, joint4.translateY, joint4.translateZ, joint4.scaleX, joint4.scaleY, joint4.scaleZ, joint4.rotateX, joint4.rotateY, joint4.rotateZ
- note: file interop row: not compared: history, outputs, selection

### 313_io_camera: FAIL

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).

- camera1 rotateX: Maya -20, ours -110

### 313_io_camera@fbx: FAIL

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).

- camera1 shape: Maya 'cameraShape1', ours 'camera1'
- camera1 rotateOrder: Maya 'xyz', ours 'xzy'
- camera1 world matrix axes: Maya (0.866, 0, -0.5, 0, -0.171, 0.9397, -0.2962, 0, 0.4698, 0.342, 0.8138), ours (0.866, -1.924e-08, -0.5, 0, 0.4698, 0.342, 0.8138, 0, 0.171, -0.9397, 0.2962)
- cameraShape1.orthographicWidth: Maya 10, ours 1
- cameraShape1.fStop: Maya 5.6, ours 2.8
- cameraShape1.filmFit: Maya 1, ours 4

- note: file interop row: not compared: history, outputs, selection

### 313_io_camera@abc: FAIL

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).

- camera1 world matrix axes: Maya (0.866, 0, -0.5, 0, -0.171, 0.9397, -0.2962, 0, 0.4698, 0.342, 0.8138), ours (0.866, 2.061e-08, -0.5, 0, 0.4698, 0.342, 0.8138, 0, 0.171, -0.9397, 0.2962)
- cameraShape1.orthographicWidth: Maya 10, ours 6
- cameraShape1.filmFit: Maya 1, ours 4

- note: file interop row: not compared: anim, history, outputs, selection

### 313_io_camera@re-fbx: FAIL

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).

- camera1 rotateX: Maya -20, ours -121.5667; rotateY: Maya 30, ours -17.2294; rotateZ: Maya 0, ours -79.6859
- camera1 world matrix axes: Maya (0.866, 0, -0.5, 0, -0.171, 0.9397, -0.2962, 0, 0.4698, 0.342, 0.8138), ours (0.866, 1.688e-07, -0.5, 0, -0.4698, -0.342, -0.8138, 0, -0.171, 0.9397, -0.2962)
- cameraShape1.centerOfInterest: Maya 5, ours 1
- cameraShape1.focusDistance: Maya 5, ours 4999.9995

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): camera1.translateX, camera1.translateY, camera1.translateZ, camera1.scaleX, camera1.scaleY, camera1.scaleZ, camera1.rotateX, camera1.rotateY, camera1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own FBX round trip (format limits, not counted): cameraShape1.orthographicWidth: Maya 10, ours 30

### 314_io_lights: FAIL

File interop: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated.

- unsupported: Invalid flag 'coneAngle'
- transforms missing in ours: directionalLight1, spotLight1
- kit getAttr can't read pointLightShape1.color/decayRate/emitDiffuse/emitSpecular (cameras: compared from Blender data below)
- pointLightShape1.color: Maya (1, 0.5, 0.25), ours "error: No attribute 'color' on pointLight1"
- pointLightShape1.decayRate: Maya 0, ours "error: No attribute 'decayRate' on pointLight1"
- pointLightShape1.emitDiffuse: Maya True, ours "error: No attribute 'emitDiffuse' on pointLight1"
- pointLightShape1.emitSpecular: Maya True, ours "error: No attribute 'emitSpecular' on pointLight1"
- selection: Maya [], ours ['pointLight1']

- note: pointLight is not in the kit's cmds shim: run through the harness stand-in allset.create POINT_LIGHT (Create > Lights > Point Light)
- note: spotLight is not in the kit's cmds shim: run through the harness stand-in allset.create SPOT_LIGHT (Create > Lights > Spot Light)

### 314_io_lights@fbx: FAIL

File interop: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated.

- directionalLight1 shape: Maya 'directionalLightShape1', ours 'Light.002'
- directionalLight1 rotateOrder: Maya 'xyz', ours 'xzy'
- directionalLight1 world matrix axes: Maya (0.866, -2.776e-17, 0.5, 0, 0.3536, 0.7071, -0.6124, 0, -0.3536, 0.7071, 0.6124), ours (0.866, -4.439e-08, 0.5, 0, -0.3536, 0.7071, 0.6124, 0, -0.3536, -0.7071, 0.6124)
- kit getAttr can't read Light.002.intensity/color (cameras: compared from Blender data below)
- directionalLightShape1.intensity: Maya 0.8, ours "error: No attribute '002.intensity' on pointLight1"
- directionalLightShape1.color: Maya (1, 1, 1), ours "error: No attribute '002.color' on pointLight1"
- pointLight1 shape: Maya 'pointLightShape1', ours 'Light'
- pointLight1 rotateOrder: Maya 'xyz', ours 'xzy'
- kit getAttr can't read Light.color/decayRate/emitDiffuse/emitSpecular (cameras: compared from Blender data below)
- pointLightShape1.color: Maya (1, 0.5, 0.25), ours "error: No attribute 'color' on pointLight1"
- pointLightShape1.decayRate: Maya 0, ours "error: No attribute 'decayRate' on pointLight1"
- pointLightShape1.emitDiffuse: Maya True, ours "error: No attribute 'emitDiffuse' on pointLight1"
- pointLightShape1.emitSpecular: Maya True, ours "error: No attribute 'emitSpecular' on pointLight1"
- spotLight1 shape: Maya 'spotLightShape1', ours 'Light.001'
- spotLight1 rotateOrder: Maya 'xyz', ours 'xzy'
- spotLight1 world matrix axes: Maya (0.866, -5.551e-17, -0.5, 0, -0.433, 0.5, -0.75, 0, 0.25, 0.866, 0.433), ours (0.866, 1.974e-08, -0.5, 0, 0.25, 0.866, 0.433, 0, 0.433, -0.5, 0.75)
- kit getAttr can't read Light.001.intensity/color/decayRate/coneAngle/penumbraAngle/dropoff (cameras: compared from Blender data below)
- spotLightShape1.intensity: Maya 1.5, ours "error: No attribute '001.intensity' on pointLight1"
- spotLightShape1.color: Maya (0.2, 0.4, 1), ours "error: No attribute '001.color' on pointLight1"
- spotLightShape1.decayRate: Maya 0, ours "error: No attribute '001.decayRate' on pointLight1"
- spotLightShape1.coneAngle: Maya 50, ours "error: No attribute '001.coneAngle' on pointLight1"
- spotLightShape1.penumbraAngle: Maya 0, ours "error: No attribute '001.penumbraAngle' on pointLight1"
- spotLightShape1.dropoff: Maya 0, ours "error: No attribute '001.dropoff' on pointLight1"

- note: file interop row: not compared: history, outputs, selection

### 314_io_lights@re-fbx: FAIL

File interop: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated.

- directionalLight1 rotateX: Maya -45, ours 45
- pointLightShape1.decayRate: Maya 0, ours 2
- spotLight1 rotateX: Maya -60, ours 30
- spotLightShape1.decayRate: Maya 0, ours 2

- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: animation only in ours (file keys every channel): directionalLight1.translateX, directionalLight1.translateY, directionalLight1.translateZ, directionalLight1.scaleX, directionalLight1.scaleY, directionalLight1.scaleZ, directionalLight1.rotateX, directionalLight1.rotateY, directionalLight1.rotateZ, pointLight1.translateX, pointLight1.translateY, pointLight1.translateZ, pointLight1.scaleX, pointLight1.scaleY, pointLight1.scaleZ, pointLight1.rotateX, pointLight1.rotateY, pointLight1.rotateZ, spotLight1.translateX, spotLight1.translateY, spotLight1.translateZ, spotLight1.scaleX, spotLight1.scaleY, spotLight1.scaleZ, spotLight1.rotateX, spotLight1.rotateY, spotLight1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 3 difference(s) also in Maya's own FBX round trip (format limits, not counted): directionalLight1 shape: Maya 'directionalLightShape1', ours 'directionalLight1Shape' | pointLight1 shape: Maya 'pointLightShape1', ours 'pointLight1Shape' | spotLight1 shape: Maya 'spotLightShape1', ours 'spotLight1Shape'

### 315_io_materials: FAIL

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.

- unsupported: sets: Invalid flag 'renderable'
- pCubeShape1 material differs on 6 of 6 faces (face 0: Maya blueMat, ours openPBR_shader1)

- note: ls -sl: Maya [], ours ['blueMat']

### 315_io_materials@fbx: FAIL

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 315_io_materials@obj: FAIL

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.

- pCubeShape1 material differs on 6 of 6 faces (face 0: Maya blueMat, ours blueMatSG)

- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 315_io_materials@re-fbx: PASS

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 3 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape | materials of pCubeShape1: Maya ['blueMat', 'redMat'], ours not dumped

### 315_io_materials@re-obj: PASS

File interop: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only.


- note: Maya File > Import of the kit's obj export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 2 difference(s) also in Maya's own OBJ round trip (format limits, not counted): Maya names the shape pCubeShape1, ours pCube1Shape | materials of pCubeShape1: Maya ['blueMat', 'redMat'], ours not dumped

### 316_io_negative_scale: PASS

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).


### 316_io_negative_scale@fbx: FAIL

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).

- flipGrp rotateOrder: Maya 'xyz', ours 'xzy'
- flipGrp rotateY: Maya 0, ours 180
- flipGrp scaleX: Maya 1, ours -1; scaleZ: Maya 1, ours -1
- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'
- pCube1 rotateX: Maya 0, ours 180
- pCube1 scaleY: Maya 1, ours -1; scaleZ: Maya 1, ours -1
- pCube2 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 316_io_negative_scale@obj: FAIL

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).

- Maya's mesh pCubeShape2 (pCube2) is pCube2 flipGrpShape (pCube2 flipGrp) in ours

- note: mesh transforms named differently in ours: pCube2 (ours: pCube1, pCube2 flipGrp)
- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 316_io_negative_scale@abc: FAIL

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).

- flipGrp rotateY: Maya 0, ours -180
- flipGrp scaleX: Maya 1, ours -1; scaleZ: Maya 1, ours -1
- pCube1 rotateX: Maya 0, ours -180
- pCube1 scaleY: Maya 1, ours -1; scaleZ: Maya 1, ours -1

- note: file interop row: not compared: anim, history, outputs, selection

### 316_io_negative_scale@re-fbx: FAIL

File interop: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1).

- flipGrp shape: Maya None, ours 'flipGrpShape'
- flipGrp shape_type: Maya None, ours 'locator'
- flipGrp rotateY: Maya 0, ours -180
- flipGrp scaleX: Maya 1, ours -1; scaleZ: Maya 1, ours -1
- pCube1 rotateX: Maya 0, ours 180
- pCube1 scaleY: Maya 1, ours -1; scaleZ: Maya 1, ours -1

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): flipGrp.translateX, flipGrp.translateY, flipGrp.translateZ, flipGrp.scaleX, flipGrp.scaleY, flipGrp.scaleZ, flipGrp.rotateX, flipGrp.rotateY, flipGrp.rotateZ, pCube1.translateX, pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ, pCube2.translateX, pCube2.translateY, pCube2.translateZ, pCube2.scaleX, pCube2.scaleY, pCube2.scaleZ, pCube2.rotateX, pCube2.rotateY, pCube2.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 4 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | pCube2 shape: Maya 'pCubeShape2', ours 'pCube2Shape' | Maya names the shape pCubeShape1, ours pCube1Shape | Maya names the shape pCubeShape2, ours pCube2Shape

### 317_io_uv_sets: FAIL

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.

- unsupported: polyUVSet
- pCubeShape1 UV sets: Maya ['map1', 'lightmap'], ours ['map1']
- pCubeShape1 history: Maya polyPlanarProj1, copyUVSet1, polyCube1, ours polyCube1
- selection: Maya [], ours ['pCube1']

### 317_io_uv_sets@fbx: FAIL

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.

- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 317_io_uv_sets@obj: FAIL

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.

- pCubeShape1 UV sets: Maya ['map1', 'lightmap'], ours ['UVMap']
- pCubeShape1 UV set: Maya map1, ours UVMap

- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 317_io_uv_sets@re-fbx: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: animation only in ours (file keys every channel): pCube1.translateX, pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 318_io_blendshape: FAIL

File interop: a plane with a blend shape target (middle vertices raised), weight 0.5.

- baseShape history: Maya faceBS, polyPlane1, ours polyPlane1

### 318_io_blendshape@fbx: FAIL

File interop: a plane with a blend shape target (middle vertices raised), weight 0.5.

- base rotateOrder: Maya 'xyz', ours 'xzy'
- baseShape: 1 of 9 vertices differ (max 0.7071 cm)
-   vertex 4: Maya (0, 0.5, 0), ours (0, 3.775e-08, -0.5)

- note: file interop row: not compared: history, outputs, selection

### 318_io_blendshape@re-fbx: PASS

File interop: a plane with a blend shape target (middle vertices raised), weight 0.5.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): base.translateX, base.translateY, base.translateZ, base.scaleX, base.scaleY, base.scaleZ, base.rotateX, base.rotateY, base.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): transforms only in ours: raised | mesh raisedShape only in ours

### 319_io_locator_group: PASS

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.


### 319_io_locator_group@fbx: FAIL

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.

- emptyGrp rotateOrder: Maya 'xyz', ours 'xzy'
- locator1 shape: Maya 'locatorShape1', ours None
- locator1 shape_type: Maya 'locator', ours None
- locator1 rotateOrder: Maya 'xyz', ours 'xzy'
- locator1 rotateX: Maya 10, ours -1.1702; rotateY: Maya 20, ours 22.7959; rotateZ: Maya 30, ours 28.0243
- locatorShape1.localPosition: Maya (0, 0, 0), ours None
- locatorShape1.localScale: Maya (1, 1, 1), ours None
- pCube1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: file interop row: not compared: history, outputs, selection

### 319_io_locator_group@abc: FAIL

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.

- transforms only in ours: locatorShape1
- locator1 shape: Maya 'locatorShape1', ours None
- locator1 shape_type: Maya 'locator', ours None
- locatorShape1.localPosition: Maya (0, 0, 0), ours None
- locatorShape1.localScale: Maya (1, 1, 1), ours None

- note: file interop row: not compared: anim, history, outputs, selection

### 319_io_locator_group@re-fbx: FAIL

File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms.

- emptyGrp shape: Maya None, ours 'emptyGrpShape'
- emptyGrp shape_type: Maya None, ours 'locator'

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: animation only in ours (file keys every channel): emptyGrp.translateX, emptyGrp.translateY, emptyGrp.translateZ, emptyGrp.scaleX, emptyGrp.scaleY, emptyGrp.scaleZ, emptyGrp.rotateX, emptyGrp.rotateY, emptyGrp.rotateZ, locator1.translateX, locator1.translateY, locator1.translateZ, locator1.scaleX, locator1.scaleY, locator1.scaleZ, locator1.rotateX, locator1.rotateY, locator1.rotateZ, pCube1.translateX, pCube1.translateY, pCube1.translateZ, pCube1.scaleX, pCube1.scaleY, pCube1.scaleZ, pCube1.rotateX, pCube1.rotateY, pCube1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 3 difference(s) also in Maya's own FBX round trip (format limits, not counted): locator1 shape: Maya 'locatorShape1', ours 'locator1Shape' | pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 320_io_animated_camera: FAIL

File interop: a camera keyed along X with its focal length keyed 35 -> 85.

- error in ours: ValueError: No attribute 'focalLength' on camera1
- camera1 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, -4.371e-08, 1, 0, 0, -1, -4.371e-08)
- selection: Maya [], ours ['camera1']

- note: camera1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 320_io_animated_camera@fbx: FAIL

File interop: a camera keyed along X with its focal length keyed 35 -> 85.

- camera1 shape: Maya 'cameraShape1', ours 'camera1'
- camera1 rotateOrder: Maya 'xyz', ours 'xzy'
- camera1 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (1, 9e-15, -1.192e-07, 0, 1.192e-07, -4.371e-08, 1, 0, 3.789e-15, -1, -4.371e-08)
- cameraShape1.orthographicWidth: Maya 10, ours 1
- cameraShape1.fStop: Maya 5.6, ours 2.8
- cameraShape1.filmFit: Maya 1, ours 4
- camera1.translateX in-between values differ on 22 frames (worst frame 19: Maya 8.7877, ours 7.8261)

- note: camera1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: animation only in ours (file keys every channel): camera1.translateZ, camera1.translateY, camera1.rotateX, camera1.rotateZ, camera1.rotateY, camera1.scaleX, camera1.scaleZ, camera1.scaleY
- note: file interop row: not compared: history, outputs, selection

### 320_io_animated_camera@abc: FAIL

File interop: a camera keyed along X with its focal length keyed 35 -> 85.

- camera1 translateX: Maya 0, ours 10
- camera1 rotate_pivot_wsX: Maya 0, ours 10
- camera1 world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, -4.371e-08, 1, 0, 0, -1, -4.371e-08)
- camera1 world position: Maya (0, 0, 0), ours (10, 0, 0)
- cameraShape1.orthographicWidth: Maya 10, ours 6
- cameraShape1.filmFit: Maya 1, ours 4

- note: file interop row: not compared: anim, history, outputs, selection

### 320_io_animated_camera@re-fbx: FAIL

File interop: a camera keyed along X with its focal length keyed 35 -> 85.

- camera1 rotateY: Maya 0, ours 90
- cameraShape1.centerOfInterest: Maya 5, ours 1
- cameraShape1.focusDistance: Maya 5, ours 4999.9995
- camera1.translateX key times: Maya (1, 24), ours (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200)
- camera1.translateX key values: Maya (0, 10), ours (0, 0.4348, 0.8696, 1.3043, 1.7391, 2.1739, 2.6087, 3.0435, 3.4783, 3.913, 4.3478, 4.7826, 5.2174, 5.6522, 6.087, 6.5217, 6.9565, 7.3913, 7.8261, 8.2609, 8.6957, 9.1304, 9.5652, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10)
- camera1.translateX in-between values differ on 7 frames (worst frame 19: Maya 8.7877, ours 7.8261)

- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: camera1.translateX tangents: Maya auto/auto, ours fixed/fixed
- note: animation only in ours (file keys every channel): camera1.translateY, camera1.translateZ, camera1.scaleX, camera1.scaleY, camera1.scaleZ, camera1.rotateX, camera1.rotateY, camera1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own FBX round trip (format limits, not counted): cameraShape1.orthographicWidth: Maya 10, ours 30

### 330_uv_edit_move_shell: FAIL

UV Toolkit move: polyEditUV -u 0.1 -v 0.2 (relative) on the UVs of one face shell (cube top face).

- unsupported: polyListComponentConversion
- pCubeShape1: UVs differ on 5 of 6 faces
-   face 0 UVs: Maya ((0.33, 0), (0.6633, 0), (0.7633, 0.45), (0.43, 0.45)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0.43, 0.45), (0.7633, 0.45), (0.7633, 0.7), (0.43, 0.7)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0.43, 0.7), (0.7633, 0.7), (0.6633, 0.75), (0.33, 0.75)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 4 UVs: Maya ((0.6633, 0), (1, 0), (1, 0.25), (0.7633, 0.45)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((0, 0), (0.33, 0), (0.43, 0.45), (0, 0.25)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- pCubeShape1 history: Maya polyTweakUV1, polyCube1, ours polyCube1

### 331_uv_edit_rotate_shell: FAIL

UV Toolkit rotate: polyEditUV -pu 0.5 -pv 0.5 -a 30 on the UVs of the cube's front face.

- unsupported: polyListComponentConversion
- pCubeShape1: UVs differ on 4 of 6 faces
-   face 0 UVs: Maya ((0.6028, -0.018), (0.8915, 0.1487), (0.7665, 0.3652), (0.4778, 0.1985)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0.4778, 0.1985), (0.7665, 0.3652), (0.6633, 0.5), (0.33, 0.5)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 4 UVs: Maya ((0.8915, 0.1487), (1, 0), (1, 0.25), (0.7665, 0.3652)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((0, 0), (0.6028, -0.018), (0.4778, 0.1985), (0, 0.25)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- pCubeShape1 history: Maya polyTweakUV1, polyCube1, ours polyCube1

### 332_uv_edit_scale_shell: FAIL

UV Toolkit scale: polyEditUV -pu 0.5 -pv 0.375 -su 0.5 -sv 2 on every UV of a cube.

- unsupported: polyEditUV
- pCubeShape1: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.415, -0.375), (0.5817, -0.375), (0.5817, 0.125), (0.415, 0.125)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0.415, 0.125), (0.5817, 0.125), (0.5817, 0.625), (0.415, 0.625)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0.415, 0.625), (0.5817, 0.625), (0.5817, 1.125), (0.415, 1.125)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 3 UVs: Maya ((0.415, 1.125), (0.5817, 1.125), (0.5817, 1.625), (0.415, 1.625)), ours ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1))
-   face 4 UVs: Maya ((0.5817, -0.375), (0.75, -0.375), (0.75, 0.125), (0.5817, 0.125)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((0.25, -0.375), (0.415, -0.375), (0.415, 0.125), (0.25, 0.125)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- pCubeShape1 history: Maya polyTweakUV1, polyCube1, ours polyCube1

### 333_uv_edit_absolute: FAIL

polyEditUV -r 0 -u 0.9 -v 0.1 (absolute) on one UV of a plane; query its value back.

- unsupported: polyEditUV
- query out_uv: Maya (0.9, 0.1), ours not reached
- pPlaneShape1: UVs differ on 1 of 1 faces
-   face 0 UVs: Maya ((0.9, 0.1), (1, 0), (1, 1), (0, 1)), ours ((0, 0), (1, 0), (1, 1), (0, 1))
- pPlaneShape1 history: Maya polyTweakUV1, polyPlane1, ours polyPlane1

### 334_uv_flip_u_local: FAIL

UV Toolkit Flip U: polyFlipUV -ft 0 -local on the cube's top face shell.

- unsupported: polyFlipUV
- pCubeShape1 UV count: Maya 18, ours 14
- pCubeShape1: UVs differ on 1 of 6 faces
-   face 1 UVs: Maya ((0.6633, 0.25), (0.33, 0.25), (0.33, 0.5), (0.6633, 0.5)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
- pCubeShape1 history: Maya polyFlipUV1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['pCube1', 'pCube1.f[1]'], ours ['pCube1']

### 335_uv_flip_v_global: FAIL

Flip V about the 0.5 line: polyFlipUV -ft 1 -local 0 on every face of a cube.

- unsupported: polyFlipUV
- pCubeShape1: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.33, 0), (0.6633, 0), (0.6633, -0.25), (0.33, -0.25)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0.33, -0.25), (0.6633, -0.25), (0.6633, -0.5), (0.33, -0.5)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0.33, -0.5), (0.6633, -0.5), (0.6633, -0.75), (0.33, -0.75)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 3 UVs: Maya ((0.33, -0.75), (0.6633, -0.75), (0.6633, -1), (0.33, -1)), ours ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1))
-   face 4 UVs: Maya ((0.6633, 0), (1, 0), (1, -0.25), (0.6633, -0.25)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((0, 0), (0.33, 0), (0.33, -0.25), (0, -0.25)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- pCubeShape1 history: Maya polyFlipUV1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 336_uv_rotate_shell_center: FAIL

UV Toolkit Rotate -90 about the shell centre: polyEvaluate -bc2 of the top face's UVs, then polyEditUV -a -90.

- unsupported: polyListComponentConversion
- query out_bb: Maya ((0.33, 0.6633), (0.25, 0.5)), ours not reached
- pCubeShape1: UVs differ on 5 of 6 faces
-   face 0 UVs: Maya ((0.33, 0), (0.6633, 0), (0.3717, 0.2083), (0.3717, 0.5417)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0.3717, 0.5417), (0.3717, 0.2083), (0.6217, 0.2083), (0.6217, 0.5417)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0.6217, 0.5417), (0.6217, 0.2083), (0.6633, 0.75), (0.33, 0.75)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 4 UVs: Maya ((0.6633, 0), (1, 0), (1, 0.25), (0.3717, 0.2083)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((0, 0), (0.33, 0), (0.3717, 0.5417), (0, 0.25)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- pCubeShape1 history: Maya polyTweakUV1, polyCube1, ours polyCube1

### 337_uv_layout_spacing: FAIL

UV Layout: polyLayoutUV -l 2 -sc 1 -rbf 0 -ps 5 (into square, uniform scale, 5% spacing) on a cube.

- unsupported: Invalid flag 'layout'
- pCubeShape1: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.3455, 0.0455), (0.6485, 0.0455), (0.6485, 0.2727), (0.3455, 0.2727)), ours ((0.33, 0), (0.6633, 0), (0.6633, 0.25), (0.33, 0.25))
-   face 1 UVs: Maya ((0.3455, 0.2727), (0.6485, 0.2727), (0.6485, 0.5), (0.3455, 0.5)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0.3455, 0.5), (0.6485, 0.5), (0.6485, 0.7273), (0.3455, 0.7273)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 3 UVs: Maya ((0.3455, 0.7273), (0.6485, 0.7273), (0.6485, 0.9545), (0.3455, 0.9545)), ours ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1))
-   face 4 UVs: Maya ((0.6485, 0.0455), (0.9545, 0.0455), (0.9545, 0.2727), (0.6485, 0.2727)), ours ((0.6633, 0), (1, 0), (1, 0.25), (0.6633, 0.25))
-   face 5 UVs: Maya ((0.0455, 0.0455), (0.3455, 0.0455), (0.3455, 0.2727), (0.0455, 0.2727)), ours ((0, 0), (0.33, 0), (0.33, 0.25), (0, 0.25))
- pCubeShape1 history: Maya polyLayoutUV1, polyCube1, ours polyCube1

- note: polyLayoutUV is not in the kit's cmds shim: run through the harness stand-in allset.uv_layout (UV > Layout)
- note: ls -sl: Maya ['pCube1', 'pCube1.f[0:5]'], ours ['pCube1']

### 338_uv_layout_stretch: FAIL

UV Layout: polyLayoutUV -l 1 -sc 2 -se 2 (along U, stretch to square, separate all) on a cylinder.

- unsupported: Invalid flag 'layout'
- pCylinderShape1: UVs differ on 8 of 8 faces
-   face 0 UVs: Maya ((0, 0), (0.0556, 0), (0.0556, 1), (0, 1)), ours ((0, 0.25), (0.1667, 0.25), (0.1667, 0.75), (0, 0.75))
-   face 1 UVs: Maya ((0.0556, 0), (0.1111, 0), (0.1111, 1), (0.0556, 1)), ours ((0.1667, 0.25), (0.3333, 0.25), (0.3333, 0.75), (0.1667, 0.75))
-   face 2 UVs: Maya ((0.1111, 0), (0.1667, 0), (0.1667, 1), (0.1111, 1)), ours ((0.3333, 0.25), (0.5, 0.25), (0.5, 0.75), (0.3333, 0.75))
-   face 3 UVs: Maya ((0.1667, 0), (0.2222, 0), (0.2222, 1), (0.1667, 1)), ours ((0.5, 0.25), (0.6667, 0.25), (0.6667, 0.75), (0.5, 0.75))
-   face 4 UVs: Maya ((0.2222, 0), (0.2778, 0), (0.2778, 1), (0.2222, 1)), ours ((0.6667, 0.25), (0.8333, 0.25), (0.8333, 0.75), (0.6667, 0.75))
-   face 5 UVs: Maya ((0.2778, 0), (0.3333, 0), (0.3333, 1), (0.2778, 1)), ours ((0.8333, 0.25), (1, 0.25), (1, 0.75), (0.8333, 0.75))
-   face 6 UVs: Maya ((0.5833, 2.98e-08), (0.6667, 0.2165), (0.5833, 0.433), (0.4167, 0.433), (0.3333, 0.2165), (0.4167, 0)), ours ((0.7519, 0.0167), (1.0019, 0.125), (0.7519, 0.2333), (0.2519, 0.2333), (0.0019, 0.125), (0.2519, 0.0167))
-   face 7 UVs: Maya ((0.9167, 0.433), (0.75, 0.433), (0.6667, 0.2165), (0.75, 0), (0.9167, 0), (1, 0.2165)), ours ((0.7519, 0.9833), (0.2519, 0.9833), (0.0019, 0.875), (0.2519, 0.7667), (0.7519, 0.7667), (1.0019, 0.875))
- pCylinderShape1 history: Maya polyLayoutUV1, polyCylinder1, ours polyCylinder1

- note: polyLayoutUV is not in the kit's cmds shim: run through the harness stand-in allset.uv_layout (UV > Layout)
- note: ls -sl: Maya ['pCylinder1', 'pCylinder1.f[0:7]'], ours ['pCylinder1']

### 339_uv_texel_density_get: FAIL

Texel density: texGetTexelDensity 1024 (MEL) on a 2x1x1 cube, then texSetTexelDensity 256 1024.

- pCubeShape1: UVs differ on 6 of 6 faces
-   face 0 UVs: Maya ((0.3099, -0.059), (0.6826, -0.059), (0.6826, 0.2205), (0.3099, 0.2205)), ours ((0.3103, -0.0443), (0.6829, -0.0443), (0.6829, 0.2352), (0.3103, 0.2352))
-   face 1 UVs: Maya ((0.3099, 0.2205), (0.6826, 0.2205), (0.6826, 0.5), (0.3099, 0.5)), ours ((0.3103, 0.2352), (0.6829, 0.2352), (0.6829, 0.5148), (0.3103, 0.5148))
-   face 2 UVs: Maya ((0.3099, 0.5), (0.6826, 0.5), (0.6826, 0.7795), (0.3099, 0.7795)), ours ((0.3103, 0.5148), (0.6829, 0.5148), (0.6829, 0.7943), (0.3103, 0.7943))
-   face 3 UVs: Maya ((0.3099, 0.7795), (0.6826, 0.7795), (0.6826, 1.059), (0.3099, 1.059)), ours ((0.3103, 0.7943), (0.6829, 0.7943), (0.6829, 1.0738), (0.3103, 1.0738))
-   face 4 UVs: Maya ((0.6826, -0.059), (1.059, -0.059), (1.059, 0.2205), (0.6826, 0.2205)), ours ((0.6829, -0.0443), (1.0593, -0.0443), (1.0593, 0.2352), (0.6829, 0.2352))
-   face 5 UVs: Maya ((-0.059, -0.059), (0.3099, -0.059), (0.3099, 0.2205), (-0.059, 0.2205)), ours ((-0.0587, -0.0443), (0.3103, -0.0443), (0.3103, 0.2352), (-0.0587, 0.2352))
- pCubeShape1 history: Maya polyTweakUV1, polyCube1, ours polyCube1

- note: mel:texGetTexelDensity is not in the kit's cmds shim: run through the harness stand-in allset.uv_texel_get (UV Toolkit > Texel Density > Get)
- note: mel:texSetTexelDensity is not in the kit's cmds shim: run through the harness stand-in allset.uv_texel_set (UV Toolkit > Texel Density > Set)

### 340_uv_straighten_border: FAIL

UV Straighten Border: polyStraightenUVBorder -c 0 -pl 1 -bo 0 on a jittered plane's UV border.

- unsupported: polyEditUV
- pPlaneShape1: UVs differ on 4 of 16 faces
-   face 0 UVs: Maya ((0, 0), (0.28, 0), (0.25, 0.25), (0, 0.25)), ours ((0, 0), (0.25, 0), (0.25, 0.25), (0, 0.25))
-   face 1 UVs: Maya ((0.28, 0), (0.5, -0.02), (0.5, 0.25), (0.25, 0.25)), ours ((0.25, 0), (0.5, 0), (0.5, 0.25), (0.25, 0.25))
-   face 2 UVs: Maya ((0.5, -0.02), (0.73, 0.01), (0.75, 0.25), (0.5, 0.25)), ours ((0.5, 0), (0.75, 0), (0.75, 0.25), (0.5, 0.25))
-   face 3 UVs: Maya ((0.73, 0.01), (1.01, 0.03), (1, 0.25), (0.75, 0.25)), ours ((0.75, 0), (1, 0), (1, 0.25), (0.75, 0.25))
- pPlaneShape1 history: Maya polyStraightenUVBorder1, polyTweakUV1, polyPlane1, ours polyPlane1

- note: ls -sl: Maya ['pPlane1', 'pPlane1.map[0:24]'], ours ['pPlane1']

### 341_uv_unfold3d_pinned: FAIL

UV Unfold with pins: polyPinUV on two corner UVs of a planar-mapped bent plane, then u3dUnfold.

- unsupported: polyPinUV
- pPlaneShape1: UVs differ on 16 of 16 faces
-   face 0 UVs: Maya ((0, 0), (0.2534, 3.407e-15), (0.2568, 0.2211), (0.0274, 0.2211)), ours ((0, 0), (0.25, 0), (0.25, 0.25), (0, 0.25))
-   face 1 UVs: Maya ((0.2534, 3.407e-15), (0.5, 0), (0.4871, 0.2211), (0.2568, 0.2211)), ours ((0.25, 0), (0.5, 0), (0.5, 0.25), (0.25, 0.25))
-   face 2 UVs: Maya ((0.5, 0), (0.7126, -8.2e-15), (0.7092, 0.2211), (0.4871, 0.2211)), ours ((0.5, 0), (0.75, 0), (0.75, 0.25), (0.5, 0.25))
-   face 3 UVs: Maya ((0.7126, -8.2e-15), (0.932, -1.608e-14), (0.9303, 0.2211), (0.7092, 0.2211)), ours ((0.75, 0), (1, 0), (1, 0.25), (0.75, 0.25))
-   face 4 UVs: Maya ((0.0274, 0.2211), (0.2568, 0.2211), (0.26, 0.5665), (0.0373, 0.5665)), ours ((0, 0.25), (0.25, 0.25), (0.25, 0.5), (0, 0.5))
-   face 5 UVs: Maya ((0.2568, 0.2211), (0.4871, 0.2211), (0.4836, 0.5665), (0.26, 0.5665)), ours ((0.25, 0.25), (0.5, 0.25), (0.5, 0.5), (0.25, 0.5))
-   face 6 UVs: Maya ((0.4871, 0.2211), (0.7092, 0.2211), (0.706, 0.5665), (0.4836, 0.5665)), ours ((0.5, 0.25), (0.75, 0.25), (0.75, 0.5), (0.5, 0.5))
-   face 7 UVs: Maya ((0.7092, 0.2211), (0.9303, 0.2211), (0.9274, 0.5665), (0.706, 0.5665)), ours ((0.75, 0.25), (1, 0.25), (1, 0.5), (0.75, 0.5))
-   ... 8 more
- pPlaneShape1 history: Maya polyTweakUV1, polyPinUV1, polyPlanarProj1, polyTweak1, polyPlane1, ours polyPlanarProj1

### 342_uv_unfold_legacy_pinned: FAIL

Legacy Unfold: unfold -ps 1 (pin selected) with the plane's border UVs pinned.

- unsupported: unfold
- pPlaneShape1: UVs differ on 12 of 16 faces
-   face 1 UVs: Maya ((0.25, 0), (0.5, 0), (0.5, 0.266), (0.254, 0.254)), ours ((0.25, 0), (0.5, 0), (0.5, 0.25), (0.25, 0.25))
-   face 2 UVs: Maya ((0.5, 0), (0.75, 0), (0.746, 0.254), (0.5, 0.266)), ours ((0.5, 0), (0.75, 0), (0.75, 0.25), (0.5, 0.25))
-   face 4 UVs: Maya ((0, 0.25), (0.254, 0.254), (0.266, 0.5), (0, 0.5)), ours ((0, 0.25), (0.25, 0.25), (0.25, 0.5), (0, 0.5))
-   face 5 UVs: Maya ((0.254, 0.254), (0.5, 0.266), (0.5, 0.5), (0.266, 0.5)), ours ((0.25, 0.25), (0.5, 0.25), (0.5, 0.5), (0.25, 0.5))
-   face 6 UVs: Maya ((0.5, 0.266), (0.746, 0.254), (0.734, 0.5), (0.5, 0.5)), ours ((0.5, 0.25), (0.75, 0.25), (0.75, 0.5), (0.5, 0.5))
-   face 7 UVs: Maya ((0.746, 0.254), (1, 0.25), (1, 0.5), (0.734, 0.5)), ours ((0.75, 0.25), (1, 0.25), (1, 0.5), (0.75, 0.5))
-   face 8 UVs: Maya ((0, 0.5), (0.266, 0.5), (0.254, 0.746), (0, 0.75)), ours ((0, 0.5), (0.25, 0.5), (0.25, 0.75), (0, 0.75))
-   face 9 UVs: Maya ((0.266, 0.5), (0.5, 0.5), (0.5, 0.734), (0.254, 0.746)), ours ((0.25, 0.5), (0.5, 0.5), (0.5, 0.75), (0.25, 0.75))
-   ... 4 more
- pPlaneShape1 history: Maya polyTweakUV1, polyPlanarProj1, polyTweak1, polyPlane1, ours polyPlanarProj1

- note: ls -sl: Maya ['pPlane1', 'pPlane1.f[0:15]'], ours ['pPlane1']

### 343_uv_move_uv_node: FAIL

polyMoveUV -tu 0.25 -tv -0.1 -rx 0 -ra 15 -pvu 0.5 -pvv 0.5 on a cube's side faces.

- unsupported: polyMoveUV
- pCubeShape1: UVs differ on 3 of 6 faces
-   face 1 UVs: Maya ((0.33, 0.25), (0.6633, 0.25), (0.9078, 0.4423), (0.5858, 0.356)), ours ((0.33, 0.25), (0.6633, 0.25), (0.6633, 0.5), (0.33, 0.5))
-   face 2 UVs: Maya ((0.5858, 0.356), (0.9078, 0.4423), (0.8431, 0.6838), (0.5211, 0.5975)), ours ((0.33, 0.5), (0.6633, 0.5), (0.6633, 0.75), (0.33, 0.75))
-   face 3 UVs: Maya ((0.5211, 0.5975), (0.8431, 0.6838), (0.7784, 0.9252), (0.4564, 0.839)), ours ((0.33, 0.75), (0.6633, 0.75), (0.6633, 1), (0.33, 1))
- pCubeShape1 history: Maya polyMoveUV1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['pCube1', 'pCube1.map[4:9]'], ours ['pCube1']

### 350_layer_create_selection: FAIL

Display layer from the selection: createDisplayLayer -n propsLayer -num 1 with two cubes selected.

- query out_members: Maya ('pCube1', 'pCube2', 'pCubeShape1', 'pCubeShape2'), ours ('pCube1', 'pCube2')

- note: createDisplayLayer is not in the kit's cmds shim: run through the harness stand-in allset.layer_new (Layer Editor > Create Layer)
- note: editDisplayLayerMembers is not in the kit's cmds shim: run through the harness stand-in allset.layer_assign (Layer Editor > Add Selected Objects)

### 351_layer_members_edit: FAIL

editDisplayLayerMembers: an empty layer gets two cubes, then one is moved back to defaultLayer.

- error in ours: RuntimeError: No attribute 'drawOverride' on pCube2
- query out_layer_of_b: Maya None, ours not reached

- note: createDisplayLayer is not in the kit's cmds shim: run through the harness stand-in allset.layer_new (Layer Editor > Create Layer)
- note: editDisplayLayerMembers is not in the kit's cmds shim: run through the harness stand-in allset.layer_assign (Layer Editor > Add Selected Objects)

### 352_layer_visibility: FAIL

Display layer V off: setAttr layer.visibility 0; the members' own visibility stays on.

- error in ours: ValueError: No object matches name: hiddenLayer
- query out_obj_vis: Maya True, ours not reached
- query out_vis: Maya False, ours not reached
- display layer hiddenLayer: Maya {'members': ['pCube1'], 'visibility': False, 'displayType': 0, 'hideOnPlayback': False}, ours {'members': ['pCube1'], 'visibility': True, 'displayType': 0, 'hideOnPlayback': False}

- note: createDisplayLayer is not in the kit's cmds shim: run through the harness stand-in allset.layer_new (Layer Editor > Create Layer)

### 353_layer_display_type: FAIL

Display layer types: one layer Template (displayType 1), one Reference (2).

- error in ours: ValueError: No object matches name: templateLayer
- query out_types: Maya (1, 2), ours not reached
- display layer refLayer: Maya {'members': ['pSphere1'], 'visibility': True, 'displayType': 2, 'hideOnPlayback': False}, ours {'members': ['pSphere1'], 'visibility': True, 'displayType': 0, 'hideOnPlayback': False}
- display layer templateLayer: Maya {'members': ['pCube1'], 'visibility': True, 'displayType': 1, 'hideOnPlayback': False}, ours {'members': ['pCube1'], 'visibility': True, 'displayType': 0, 'hideOnPlayback': False}

- note: createDisplayLayer is not in the kit's cmds shim: run through the harness stand-in allset.layer_new (Layer Editor > Create Layer)

### 354_layer_playback_delete: FAIL

Display layers: hideOnPlayback on one layer, then delete a second layer (its member stays).

- error in ours: ValueError: No object matches name: pbLayer
- query out_layers: Maya ('pbLayer'), ours not reached
- selection: Maya ['pCube2'], ours ['pCube1']
- display layer pbLayer: Maya {'members': ['pCube1'], 'visibility': True, 'displayType': 0, 'hideOnPlayback': True}, ours {'members': ['pCube1'], 'visibility': True, 'displayType': 0, 'hideOnPlayback': False}

- note: createDisplayLayer is not in the kit's cmds shim: run through the harness stand-in allset.layer_new (Layer Editor > Create Layer)

### 355_layer_hierarchy: PASS

Display layer with a group: the group joins layerA, its child is moved into layerB (noRecurse).


- note: createDisplayLayer is not in the kit's cmds shim: run through the harness stand-in allset.layer_new (Layer Editor > Create Layer)
- note: editDisplayLayerMembers is not in the kit's cmds shim: run through the harness stand-in allset.layer_assign (Layer Editor > Add Selected Objects)

### 356_sets_create: PASS

Create > Sets > Set: sets -n mySet of two cubes; query members and isMember.


### 357_sets_add_remove: PASS

Set membership: sets -addElement then -remove; an empty set (-em) filled with -add.


### 358_sets_components: FAIL

Component set: sets -n faceSet of cube faces 0-2, then add face 5 and vertex 0 to a second set.

- error in ours: RuntimeError: Components are not supported: pCube1.f[0:2]
- query out_f: Maya ('pCube1.f[0:2]', 'pCube1.f[5]'), ours not reached
- query out_v: Maya ('pCube1.vtx[0]'), ours not reached
- set faceSet missing in ours
- set vtxSet missing in ours

### 359_partition: FAIL

Partition: two sets in partition1 (exclusive membership); partition -q lists them.

- unsupported: partition
- query out_sets: Maya ('partA', 'partB'), ours not reached

### 360_sets_union_intersection: FAIL

Set queries: sets -union / -intersection / -subtract of two overlapping sets.

- unsupported: sets: Invalid flag 'union'
- query out_inter: Maya ('pCube2'), ours not reached
- query out_sub: Maya ('pCube3'), ours not reached
- query out_union: Maya ('pCube1', 'pCube2', 'pCube3'), ours not reached
