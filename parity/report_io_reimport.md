# Maya parity report

Generated 2026-11-24T16:57:08. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T15:57:11).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 300_io_cube_transform | PASS | 0 |  |  |
| 300_io_cube_transform@fbx | PASS | 0 |  |  |
| 300_io_cube_transform@obj | PASS | 0 |  |  |
| 300_io_cube_transform@abc | PASS | 0 |  |  |
| 300_io_cube_transform@re-fbx | PASS | 0 |  |  |
| 300_io_cube_transform@re-obj | PASS | 0 |  |  |
| 300_io_cube_transform@re-abc | PASS | 0 |  |  |
| 301_io_hierarchy | FAIL | 29 |  |  |
| 301_io_hierarchy@fbx | PASS | 0 |  |  |
| 301_io_hierarchy@obj | PASS | 0 |  |  |
| 301_io_hierarchy@abc | PASS | 0 |  |  |
| 301_io_hierarchy@re-fbx | FAIL | 29 |  |  |
| 301_io_hierarchy@re-abc | FAIL | 32 |  |  |
| 302_io_primitives | PASS | 0 |  |  |
| 302_io_primitives@fbx | PASS | 0 |  |  |
| 302_io_primitives@obj | PASS | 0 |  |  |
| 302_io_primitives@abc | PASS | 0 |  |  |
| 302_io_primitives@re-fbx | PASS | 0 |  |  |
| 302_io_primitives@re-obj | PASS | 0 |  |  |
| 303_io_bevel_uv | FAIL | 24 |  |  |
| 303_io_bevel_uv@fbx | PASS | 0 |  |  |
| 303_io_bevel_uv@obj | PASS | 0 |  |  |
| 303_io_bevel_uv@abc | PASS | 0 |  |  |
| 303_io_bevel_uv@re-fbx | FAIL | 23 |  |  |
| 303_io_bevel_uv@re-obj | FAIL | 23 |  |  |
| 304_io_hard_soft_normals | PASS | 0 |  |  |
| 304_io_hard_soft_normals@fbx | PASS | 0 |  |  |
| 304_io_hard_soft_normals@obj | PASS | 0 |  |  |
| 304_io_hard_soft_normals@abc | PASS | 0 |  |  |
| 304_io_hard_soft_normals@re-fbx | PASS | 0 |  |  |
| 304_io_hard_soft_normals@re-obj | PASS | 0 |  |  |
| 305_io_extrude_uvs | FAIL | 3 |  |  |
| 305_io_extrude_uvs@fbx | PASS | 0 |  |  |
| 305_io_extrude_uvs@obj | PASS | 0 |  |  |
| 305_io_extrude_uvs@abc | PASS | 0 |  |  |
| 305_io_extrude_uvs@re-fbx | FAIL | 3 |  |  |
| 305_io_extrude_uvs@re-obj | FAIL | 3 |  |  |
| 306_io_rotate_orders | PASS | 0 |  |  |
| 306_io_rotate_orders@fbx | PASS | 0 |  |  |
| 306_io_rotate_orders@abc | PASS | 0 |  |  |
| 306_io_rotate_orders@re-fbx | PASS | 0 |  |  |
| 306_io_rotate_orders@re-abc | PASS | 0 |  |  |
| 307_io_pivots | FAIL | 1 |  |  |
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
| 310_io_anim_tangent_angles | PASS | 0 |  |  |
| 310_io_anim_tangent_angles@fbx | PASS | 0 |  |  |
| 310_io_anim_tangent_angles@re-fbx | PASS | 0 |  |  |
| 311_io_skin_chain | FAIL | 3 |  |  |
| 311_io_skin_chain@fbx | PASS | 0 |  |  |
| 311_io_skin_chain@re-fbx | PASS | 0 |  |  |
| 312_io_joint_orient | PASS | 0 |  |  |
| 312_io_joint_orient@fbx | PASS | 0 |  |  |
| 312_io_joint_orient@re-fbx | PASS | 0 |  |  |
| 313_io_camera | PASS | 0 |  |  |
| 313_io_camera@fbx | PASS | 0 |  |  |
| 313_io_camera@abc | PASS | 0 |  |  |
| 313_io_camera@re-fbx | FAIL | 1 |  |  |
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
| 317_io_uv_sets | FAIL | 4 | unsupported |  |
| 317_io_uv_sets@fbx | PASS | 0 |  |  |
| 317_io_uv_sets@obj | PASS | 0 |  |  |
| 317_io_uv_sets@re-fbx | PASS | 0 |  |  |
| 318_io_blendshape | FAIL | 1 |  |  |
| 318_io_blendshape@fbx | PASS | 0 |  |  |
| 318_io_blendshape@re-fbx | PASS | 0 |  |  |
| 319_io_locator_group | PASS | 0 |  |  |
| 319_io_locator_group@fbx | PASS | 0 |  |  |
| 319_io_locator_group@abc | PASS | 0 |  |  |
| 319_io_locator_group@re-fbx | PASS | 0 |  |  |
| 320_io_animated_camera | PASS | 0 |  |  |
| 320_io_animated_camera@fbx | PASS | 0 |  |  |
| 320_io_animated_camera@abc | PASS | 0 |  |  |
| 320_io_animated_camera@re-fbx | FAIL | 1 |  |  |

## Details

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

### 301_io_hierarchy@re-fbx: FAIL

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
-   vertex 11: Maya (1.0376, 4.616, -2.0711), ours (0.6108, 4.4821, -1.8943)
-   vertex 10: Maya (0.8772, 4.6892, -2.4107), ours (0.4505, 4.5553, -2.234)
-   vertex 9: Maya (0.9902, 4.866, -2.7308), ours (0.5634, 4.7321, -2.554)
-   vertex 3: Maya (1.7447, 2.884, -2.7782), ours (1.3179, 2.75, -2.6014)
-   vertex 2: Maya (1.5843, 2.9572, -3.1178), ours (1.1576, 2.8232, -2.9411)
-   vertex 1: Maya (1.6973, 3.134, -3.4379), ours (1.2705, 3, -3.2611)
-   vertex 12: Maya (1.3772, 4.6892, -1.9107), ours (0.9505, 4.5553, -1.734)
-   vertex 15: Maya (1.6499, 5.116, -2.6834), ours (1.2232, 4.9821, -2.5066)
-   ... 8 more
- pSphereShape1: 42 of 42 vertices differ (max 0.1913 cm)
-   vertex 9: Maya (-0.3293, 2.5, -1.9289), ours (-0.4025, 2.5, -2.1057)
-   vertex 25: Maya (-0.3293, 3.5, -1.9289), ours (-0.4025, 3.5, -2.1057)
-   vertex 17: Maya (-0.424, 3, -2.0237), ours (-0.4972, 3, -2.2005)
-   vertex 16: Maya (0.2831, 3, -2.3166), ours (0.2099, 3, -2.4934)
-   vertex 8: Maya (0.2831, 2.5, -2.1826), ours (0.2099, 2.5, -2.3594)
-   vertex 24: Maya (0.2831, 3.5, -2.1826), ours (0.2099, 3.5, -2.3594)
-   vertex 1: Maya (-0.0705, 2.134, -1.6701), ours (-0.1437, 2.134, -1.8469)
-   vertex 33: Maya (-0.0705, 3.866, -1.6701), ours (-0.1437, 3.866, -1.8469)
-   ... 34 more

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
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

### 305_io_extrude_uvs: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlaneShape1 vertices: Maya 17, ours 16
- pPlaneShape1 edges: Maya 28, ours 27
- pPlaneShape1 UV count: Maya 17, ours 16

- note: pPlaneShape1: normals not compared (faces don't match)

### 305_io_extrude_uvs@fbx: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: file interop row: not compared: history, outputs, selection

### 305_io_extrude_uvs@obj: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms

### 305_io_extrude_uvs@abc: PASS

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.


- note: file interop row: not compared: anim, history, outputs, selection

### 305_io_extrude_uvs@re-fbx: FAIL

File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection.

- pPlaneShape1 vertices: Maya 17, ours 16
- pPlaneShape1 edges: Maya 28, ours 27
- pPlaneShape1 UV count: Maya 17, ours 16

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: pPlaneShape1: normals not compared (faces don't match)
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

### 307_io_pivots: FAIL

File interop: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled.

- pCubeShape1 history: Maya polyCube1, ours (none)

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

### 311_io_skin_chain: FAIL

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.

- error in ours: ValueError: No object matches name: joint2
- animation joint2.rotateZ missing in ours
- selection: Maya [], ours ['joint1']

### 311_io_skin_chain@fbx: PASS

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.


- note: animation only in ours (file keys every channel): joint2.rotateX, joint2.rotateY
- note: file interop row: not compared: history, outputs, selection

### 311_io_skin_chain@re-fbx: PASS

File interop: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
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

### 313_io_camera@re-fbx: FAIL

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).

- cameraShape1.focusDistance: Maya 5, ours 4999.9995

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

### 317_io_uv_sets: FAIL

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.

- unsupported: polyUVSet
- pCubeShape1 UV sets: Maya ['map1', 'lightmap'], ours ['map1']
- pCubeShape1 history: Maya polyPlanarProj1, copyUVSet1, polyCube1, ours polyCube1
- selection: Maya [], ours ['pCube1']

### 317_io_uv_sets@fbx: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


- note: file interop row: not compared: history, outputs, selection

### 317_io_uv_sets@obj: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


- note: file interop row: not compared: anim, constraints, history, outputs, selection, transforms
- note: 1 difference(s) also in Maya's own OBJ round trip (format limits, not counted): pCubeShape1 UV sets: Maya ['map1', 'lightmap'], ours ['map1']

### 317_io_uv_sets@re-fbx: PASS

File interop: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's FBX import of Maya's file (round trip; the shim run did not complete)
- note: file interop row: not compared: history, outputs, selection
- note: 2 difference(s) also in Maya's own FBX round trip (format limits, not counted): pCube1 shape: Maya 'pCubeShape1', ours 'pCube1Shape' | Maya names the shape pCubeShape1, ours pCube1Shape

### 318_io_blendshape: FAIL

File interop: a plane with a blend shape target (middle vertices raised), weight 0.5.

- baseShape history: Maya faceBS, polyPlane1, ours polyPlane1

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

### 320_io_animated_camera@re-fbx: FAIL

File interop: a camera keyed along X with its focal length keyed 35 -> 85.

- cameraShape1.focusDistance: Maya 5, ours 4999.9995

- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: camera1.translateX tangents: Maya auto/auto, ours auto/auto
- note: animation only in ours (file keys every channel): camera1.translateY, camera1.translateZ, camera1.scaleX, camera1.scaleY, camera1.scaleZ, camera1.rotateX, camera1.rotateY, camera1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own FBX round trip (format limits, not counted): cameraShape1.orthographicWidth: Maya 10, ours 30
