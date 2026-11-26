# Maya parity report

Generated 2026-11-26T23:07:07. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-26T21:54:30).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 3900_mash_create_default | PASS | 0 |  |  |
| 3901_mash_instancer_linear | PASS | 0 |  |  |
| 3902_mash_repro_linear | PASS | 0 |  |  |
| 3903_mash_linear_params | PASS | 0 |  |  |
| 3904_mash_linear_center | PASS | 0 |  |  |
| 3905_mash_linear_rot_scale | PASS | 0 |  |  |
| 3906_mash_radial_default | PASS | 0 |  |  |
| 3907_mash_radial_params | PASS | 0 |  |  |
| 3908_mash_spherical_default | LIMIT | 20 |  |  |
| 3909_mash_spherical_params | LIMIT | 20 |  |  |
| 3910_mash_grid_default | PASS | 0 |  |  |
| 3911_mash_grid_params | PASS | 0 |  |  |
| 3912_mash_initial_state | PASS | 0 |  |  |
| 3913_mash_mesh_scatter | LIMIT | 30 |  |  |
| 3914_mash_mesh_vertex | PASS | 0 |  |  |
| 3915_mash_mesh_random_vertex | LIMIT | 30 |  |  |
| 3916_mash_mesh_face | PASS | 0 |  |  |
| 3917_mash_mesh_random_face | LIMIT | 30 |  |  |
| 3918_mash_mesh_voxel | PASS | 0 |  |  |
| 3919_mash_mesh_edge | PASS | 0 |  |  |
| 3920_mash_mesh_random_edge | LIMIT | 26 |  |  |
| 3921_mash_mesh_uv | LIMIT | 30 |  |  |
| 3922_mash_mesh_scatter_area | LIMIT | 30 |  |  |
| 3923_mash_mesh_vertex_plane | PASS | 0 |  |  |
| 3924_mash_mesh_face_plane | PASS | 0 |  |  |
| 3925_mash_volume | LIMIT | 20 |  |  |
| 3926_mash_set_point_count | PASS | 0 |  |  |
| 3927_mash_rename | PASS | 0 |  |  |
| 3928_mash_two_objects_repro | PASS | 0 |  |  |
| 3930_mash_random_default | LIMIT | 20 |  |  |
| 3931_mash_offset | PASS | 0 |  |  |
| 3932_mash_offset_multiply | PASS | 0 |  |  |
| 3933_mash_transform | PASS | 0 |  |  |
| 3934_mash_signal_noise | LIMIT | 30 |  |  |
| 3935_mash_signal_trig | PASS | 0 |  |  |
| 3936_mash_curve | TODO | 70 |  |  |
| 3937_mash_color | PASS | 0 |  |  |
| 3938_mash_id_two_objects | PASS | 0 |  |  |
| 3939_mash_id_cycle | LIMIT | 29 |  |  |
| 3940_mash_time | PASS | 0 |  |  |
| 3941_mash_visibility_falloff | PASS | 0 |  |  |
| 3942_mash_delay | PASS | 0 |  |  |
| 3943_mash_offset_falloff | PASS | 0 |  |  |
| 3944_mash_strength | PASS | 0 |  |  |
| 3945_mash_replicator | PASS | 0 |  |  |
| 3946_mash_orient_target | PASS | 0 |  |  |
| 3947_mash_influence | TODO | 30 |  |  |
| 3948_mash_python | TODO | 21 |  |  |
| 3949_mash_offset_keyed | PASS | 0 |  |  |
| 3950_mash_signal_trig_rot | PASS | 0 |  |  |
| 3951_mash_id_fixed | PASS | 0 |  |  |
| 3952_mash_offset_falloff_cube | PASS | 0 |  |  |
| 3953_mash_visibility_reverse | PASS | 0 |  |  |
| 3954_mash_instancer_offset | PASS | 0 |  |  |
| 3955_mash_chain | PASS | 0 |  |  |
| 3956_mash_orient_default | PASS | 0 |  |  |
| 3960_mash_switch_geometry | UNVERIFIED | 6 |  |  |
| 3961_mash_mesh_from_points | PASS | 0 |  |  |
| 3962_mash_instancer_pivot | TODO | 1 | unsupported |  |
| 3963_mash_mash_deformer | TODO | 2 | unsupported |  |
| 3964_mash_blend_deformer | TODO | 2 | unsupported |  |
| 3965_mash_jiggle_deformer | TODO | 2 | unsupported |  |
| 3966_mash_shell_dynamics | TODO | 6 |  |  |
| 3967_mash_add_solver | TODO | 4 |  |  |
| 3968_mash_particles_distribute | TODO | 3 | unsupported |  |
| 3969_mash_breakout | TODO | 4 |  |  |
| 3970_mash_noise | LIMIT | 30 |  |  |
| 3971_mash_trig | UNVERIFIED | 3 |  |  |
| 3972_mash_spring | TODO | 31 |  |  |
| 3973_mash_symmetry | PASS | 0 |  |  |
| 3974_mash_world | TODO | 6 |  |  |
| 3975_mash_explode | TODO | 11 |  |  |
| 3976_mash_blend | UNVERIFIED | 10 |  |  |
| 3977_mash_inherit | UNVERIFIED | 3 |  |  |
| 3978_mash_placer | PASS | 0 |  |  |
| 3979_mash_points | TODO | 2 |  |  |
| 3980_mash_flight | TODO | 18 |  |  |
| 3981_mash_trails | TODO | 3 |  |  |
| 3982_mash_visibility_plain | PASS | 0 |  |  |
| 3983_mash_strength_half | PASS | 0 |  |  |
| 3984_mash_falloff_inner_invert | PASS | 0 |  |  |
| 3985_mash_radial_amounts | PASS | 0 |  |  |
| 3986_mash_grid_amounts | PASS | 0 |  |  |
| 3987_mash_delay_offset | PASS | 0 |  |  |
| 3988_mash_replicator_points | PASS | 0 |  |  |
| 3989_mash_transform_falloff | PASS | 0 |  |  |
| 3990_mash_color_falloff | PASS | 0 |  |  |
| 3991_mash_orient_velocity | PASS | 0 |  |  |
| 3992_mash_radial_offset | TODO | 28 |  |  |
| 3993_mash_instancer_two_objects | PASS | 0 |  |  |
| 3994_mash_vertex_wrap | PASS | 0 |  |  |
| 3995_mash_linear_one | PASS | 0 |  |  |
| 3996_mash_signal_cos_scale | PASS | 0 |  |  |
| 3997_mash_maths | UNVERIFIED | 3 |  |  |
| 3998_mash_two_networks | PASS | 0 |  |  |
| 3999_mash_delete_network | PASS | 0 |  |  |

## Details

### 3900_mash_create_default: PASS

MASH: MASH > Create MASH Network (CreateMashNetwork) on a selected cube: Repro output, Linear distribution of 10 points.


### 3901_mash_instancer_linear: PASS

MASH: Create MASH Network with the Instancer output (MASH.api geometry='Instancer').


### 3902_mash_repro_linear: PASS

MASH: Create MASH Network with the Repro output: the ReproMesh holds one cube per point.


### 3903_mash_linear_params: PASS

MASH: Distribute Linear: 6 points, amplitude (12, 3, -4).


### 3904_mash_linear_center: PASS

MASH: Distribute Linear: Center Distribution on, 7 points.


### 3905_mash_linear_rot_scale: PASS

MASH: Distribute Linear with Rotate (0, 90, 45) and Scale (1, 2, 0) amounts.


### 3906_mash_radial_default: PASS

MASH: Distribute Radial (distributionStyle 2): defaults.


### 3907_mash_radial_params: PASS

MASH: Distribute Radial: 7 points, radius 6, angle 180.


### 3908_mash_spherical_default: LIMIT

MASH: Distribute Spherical (distributionStyle 3): defaults.

- MASH1_ReproMeshShape: 80 of 80 vertices differ (max 19.56 cm)
-   vertex 67: Maya (-7.5919, 2.6939, 5.9505), ours (8.4089, -4.9248, -2.3322)
-   vertex 65: Maya (-7.5919, 1.6939, 5.9505), ours (8.4089, -5.9248, -2.3322)
-   vertex 69: Maya (-7.5919, 2.6939, 4.9505), ours (8.4089, -4.9248, -3.3322)
-   vertex 71: Maya (-7.5919, 1.6939, 4.9505), ours (8.4089, -5.9248, -3.3322)
-   vertex 66: Maya (-8.5919, 2.6939, 5.9505), ours (7.4089, -4.9248, -2.3322)
-   vertex 64: Maya (-8.5919, 1.6939, 5.9505), ours (7.4089, -5.9248, -2.3322)
-   vertex 68: Maya (-8.5919, 2.6939, 4.9505), ours (7.4089, -4.9248, -3.3322)
-   vertex 70: Maya (-8.5919, 1.6939, 4.9505), ours (7.4089, -5.9248, -3.3322)
-   ... 72 more
- MASH MASH1 frame 1 position: 10 of 10 points differ
-   point 0: Maya (9.4212, 2.3912, 2.3501), ours (3.9197, -7.3127, -5.5821)
-   point 1: Maya (-2.7243, -2.0547, -9.3998), ours (-0.2705, 5.2755, 8.4909)
-   point 2: Maya (-0.7125, 9.5008, 3.0375), ours (-9.5002, -0.0913, 3.1204)
-   point 3: Maya (6.7448, 7.1696, -1.7619), ours (2.2957, 3.0319, -9.2486)
-   point 4: Maya (-5.2698, -4.7475, -7.0492), ours (5.7404, -8.1228, 1.0334)
-   point 5: Maya (-9.1435, -0.0074, -4.0493), ours (-6.7584, 6.7153, 3.0379)
-   point 6: Maya (-2.7588, -9.2982, 2.4358), ours (8.513, 5.2456, 0.1127)
-   point 7: Maya (-0.9641, 2.3599, -9.6696), ours (-1.768, -1.0923, -9.7817)
-   ... 2 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3909_mash_spherical_params: LIMIT

MASH: Distribute Spherical: 40 points, radius 8, angles (180, 360).

- MASH1_ReproMeshShape: 320 of 320 vertices differ (max 15.88 cm)
-   vertex 72: Maya (-5.6779, -6.5218, 1.4632), ours (4.1816, 5.9228, 1.4111)
-   vertex 78: Maya (-5.6779, -6.5218, 0.4632), ours (4.1816, 5.9228, 0.4111)
-   vertex 73: Maya (-4.6779, -6.5218, 1.4632), ours (5.1816, 5.9228, 1.4111)
-   vertex 79: Maya (-4.6779, -6.5218, 0.4632), ours (5.1816, 5.9228, 0.4111)
-   vertex 74: Maya (-5.6779, -5.5218, 1.4632), ours (4.1816, 6.9228, 1.4111)
-   vertex 76: Maya (-5.6779, -5.5218, 0.4632), ours (4.1816, 6.9228, 0.4111)
-   vertex 75: Maya (-4.6779, -5.5218, 1.4632), ours (5.1816, 6.9228, 1.4111)
-   vertex 77: Maya (-4.6779, -5.5218, 0.4632), ours (5.1816, 6.9228, 0.4111)
-   ... 312 more
- MASH MASH1 frame 1 position: 40 of 40 points differ
-   point 0: Maya (7.716, 0.9639, 1.8801), ours (3.1358, -5.8502, -4.4657)
-   point 1: Maya (-0.8667, 2.5886, -7.5198), ours (-0.2164, 4.2204, 6.7927)
-   point 2: Maya (5.5875, -5.1841, 2.43), ours (-7.6002, -0.073, 2.4963)
-   point 3: Maya (3.1242, -7.2286, -1.4095), ours (1.8366, 2.4255, -7.3989)
-   point 4: Maya (-5.2972, -2.0342, -5.6393), ours (4.5923, -6.4982, 0.8267)
-   point 5: Maya (-0.003, 7.3148, -3.2395), ours (-5.4067, 5.3722, 2.4303)
-   point 6: Maya (-6.218, -4.641, 1.9486), ours (6.8104, 4.1965, 0.0901)
-   point 7: Maya (1.1371, 1.6929, -7.7357), ours (-1.4144, -0.8738, -7.8253)
-   ... 32 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3910_mash_grid_default: PASS

MASH: Distribute Grid (distributionStyle 6): defaults 3 x 1 x 3.


### 3911_mash_grid_params: PASS

MASH: Distribute Grid: 4 x 3 x 2, amplitudes (6, 4, 2).


### 3912_mash_initial_state: PASS

MASH: Distribute Initial State (distributionStyle 7): three locators' world matrices.


### 3913_mash_mesh_scatter: LIMIT

MASH: Distribute Mesh > Scatter (meshDistribute mode 1).

- MASH1_ReproMeshShape: 160 of 160 vertices differ (max 10.73 cm)
-   vertex 45: Maya (-0.3282, 5.0575, 1.5923), ours (-0.3844, -4.5493, -3.1769)
-   vertex 43: Maya (-1.252, 5.0575, 1.2096), ours (0.5395, -4.5493, -2.7942)
-   vertex 93: Maya (-2.3699, -4.8292, -1.7561), ours (2.7423, 4.1165, -1.7097)
-   vertex 44: Maya (0.0394, 5.3361, 0.705), ours (-0.1247, -3.8148, -3.8038)
-   vertex 92: Maya (-2.6296, -4.0947, -2.3831), ours (2.1153, 4.851, -1.45)
-   vertex 91: Maya (-1.446, -4.8292, -2.1388), ours (3.1249, 4.1165, -0.7858)
-   vertex 90: Maya (-1.7057, -4.0947, -2.7658), ours (2.498, 4.851, -0.5261)
-   vertex 125: Maya (4.9296, -2.5979, -0.1645), ours (-4.2248, 0.7688, -2.7203)
-   ... 152 more
- MASH MASH1 frame 1 position: 20 of 20 points differ
-   point 0: Maya (2.7782, 2.9182, 2.737), ours (1.8365, -0.9287, -3.9905)
-   point 1: Maya (3.8613, 0.5924, -2.3658), ours (-0.4411, -3.4234, 3.224)
-   point 2: Maya (4.6571, 0.8554, -0.2746), ours (-1.1247, 4.059, 2.3053)
-   point 3: Maya (-4.0845, -2.6266, 0.2872), ours (0.3876, -2.4291, 4.1886)
-   point 4: Maya (3.9154, -0.5882, 2.2381), ours (1.0174, 3.9732, -2.4355)
-   point 5: Maya (-0.553, 4.7166, 0.8287), ours (0.0669, -3.8427, -2.9597)
-   point 6: Maya (3.9316, -2.7533, -0.3508), ours (4.256, -0.7665, 1.3003)
-   point 7: Maya (-0.2227, 4.8989, -0.285), ours (-3.3374, 0.0636, 3.6006)
-   ... 12 more
- MASH MASH1 frame 1 rotation: 20 of 20 points differ
-   point 0: Maya (16.9221, -15.0516, -49.5175), ours (-66.8912, -12.827, -95.4117)
-   point 1: Maya (-21.9039, 5.2763, -77.1175), ours (119.4201, 38.8249, -70.5288)
-   point 2: Maya (-21.9039, 5.2763, -77.1175), ours (119.42, -38.8249, -109.4712)
-   point 3: Maya (163.0779, 15.0516, -49.5175), ours (66.8912, 12.827, -95.4117)
-   point 4: Maya (21.9039, 5.2763, -102.8825), ours (-60.5799, 38.825, -70.5288)
-   point 5: Maya (146.0802, -62.5377, -142.8424), ours (-60.58, -38.8249, -109.4712)
-   point 6: Maya (-16.9221, -15.0516, -130.4825), ours (21.9039, 5.2763, -102.8825)
-   point 7: Maya (33.9198, 117.4623, 37.1576), ours (113.1088, -12.827, -95.4117)
-   ... 12 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3914_mash_mesh_vertex: PASS

MASH: Distribute Mesh > Vertex (meshDistribute mode 2).


### 3915_mash_mesh_random_vertex: LIMIT

MASH: Distribute Mesh > Random Vertex (meshDistribute mode 3).

- MASH1_ReproMeshShape: 96 of 96 vertices differ (max 10.56 cm)
-   vertex 42: Maya (-2.6105, -4.4767, 1.9034), ours (4.5331, 3.1774, 0.5)
-   vertex 44: Maya (-1.9034, -4.4767, 2.6105), ours (4.5331, 3.1774, -0.5)
-   vertex 43: Maya (-2.0177, -5.0219, 1.3106), ours (5.0075, 2.297, 0.5)
-   vertex 45: Maya (-1.3106, -5.0219, 2.0177), ours (5.0075, 2.297, -0.5)
-   vertex 18: Maya (5.5, 0.5, 0.5), ours (-2.6105, -4.4767, 1.9034)
-   vertex 52: Maya (2.6105, -4.4767, 1.9034), ours (-2.8518, 3.1774, 3.5589)
-   vertex 20: Maya (5.5, 0.5, -0.5), ours (-1.9034, -4.4767, 2.6105)
-   vertex 50: Maya (1.9034, -4.4767, 2.6105), ours (-3.5589, 3.1774, 2.8518)
-   ... 88 more
- MASH MASH1 frame 1 position: 12 of 12 points differ
-   point 0: Maya (2.5, 4.3301, 0), ours (3.0619, -2.5, -3.0619)
-   point 1: Maya (-3.5355, 0, 3.5355), ours (-1.7678, 4.3301, 1.7678)
-   point 2: Maya (5, 0, 0), ours (-1.7678, -4.3301, 1.7678)
-   point 3: Maya (0, 4.3301, -2.5), ours (3.5355, 0, -3.5355)
-   point 4: Maya (3.0619, 2.5, -3.0619), ours (2.5, -4.3301, -0)
-   point 5: Maya (-1.7678, -4.3301, 1.7678), ours (4.3301, 2.5, 0)
-   point 6: Maya (1.7678, -4.3301, 1.7678), ours (-3.0619, 2.5, 3.0619)
-   point 7: Maya (0, 5, 0), ours (3.0619, 2.5, 3.0619)
-   ... 4 more
- MASH MASH1 frame 1 rotation: 12 of 12 points differ
-   point 0: Maya (-1e-06, 2.4e-05, -33.0359), ours (-41.3579, -19.5996, -110.8594)
-   point 1: Maya (135, 0, -90), ours (151.4023, -36.3551, -137.3965)
-   point 2: Maya (-3e-06, 0, -90), ours (151.4024, 36.3551, -42.6035)
-   point 3: Maya (-90, 56.9641, -90), ours (-45, 6e-06, -90)
-   point 4: Maya (-41.3579, 19.5996, -69.1406), ours (0, 3e-06, -146.9641)
-   point 5: Maya (151.4023, 36.3551, -42.6036), ours (0, 4e-06, -61.6803)
-   point 6: Maya (28.5976, 36.3551, -137.3965), ours (138.6421, -19.5996, -110.8594)
-   point 7: Maya (180, -57.2648, -180), ours (41.3579, -19.5996, -69.1406)
-   ... 4 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3916_mash_mesh_face: PASS

MASH: Distribute Mesh > Face Centre (meshDistribute mode 4).


### 3917_mash_mesh_random_face: LIMIT

MASH: Distribute Mesh > Random Face Centre (meshDistribute mode 5).

- MASH1_ReproMeshShape: 96 of 96 vertices differ (max 9.964 cm)
-   vertex 43: Maya (-1.7236, -3.9984, 2.8546), ours (3.8642, 3.2639, -1.0594)
-   vertex 44: Maya (-1.0594, -3.2639, 3.8642), ours (2.8546, 3.9984, -1.7236)
-   vertex 45: Maya (-0.7997, -3.9984, 3.2373), ours (3.4815, 3.2639, -1.9833)
-   vertex 42: Maya (-1.9833, -3.2639, 3.4815), ours (3.2373, 3.9984, -0.7997)
-   vertex 18: Maya (4.5225, 1.8035, -1.3321), ours (-1.9833, -3.2639, 3.4815)
-   vertex 20: Maya (4.1398, 1.8035, -2.256), ours (-1.0594, -3.2639, 3.8642)
-   vertex 19: Maya (4.7445, 0.8328, -1.4241), ours (-1.7236, -3.9984, 2.8546)
-   vertex 21: Maya (4.3618, 0.8328, -2.3479), ours (-0.7997, -3.9984, 3.2373)
-   ... 88 more
- MASH MASH1 frame 1 position: 12 of 12 points differ
-   point 0: Maya (1.3549, -4.5747, -0.5612), ours (1.6543, -1.198, -3.9938)
-   point 1: Maya (-1.6543, 1.198, 3.9938), ours (-0.5612, -4.5747, 1.3549)
-   point 2: Maya (3.9938, 1.198, -1.6543), ours (-1.251, -3.2919, 3.0201)
-   point 3: Maya (-0.5612, -4.5747, -1.3549), ours (1.6543, 1.198, -3.9938)
-   point 4: Maya (1.251, 3.2919, -3.0201), ours (3.0201, -3.2919, -1.251)
-   point 5: Maya (-1.251, -3.2919, 3.0201), ours (3.0201, 3.2919, -1.251)
-   point 6: Maya (3.0201, -3.2919, 1.251), ours (-1.251, 3.2919, 3.0201)
-   point 7: Maya (-0.5612, 4.5747, -1.3549), ours (3.0201, 3.2919, 1.251)
-   ... 4 more
- MASH MASH1 frame 1 rotation: 12 of 12 points differ
-   point 0: Maya (-6.5816, -21.5639, -162.5718), ours (-66.8912, -12.827, -95.4117)
-   point 1: Maya (113.1088, -12.827, -95.4117), ours (146.0802, 62.5377, -37.1576)
-   point 2: Maya (-21.9039, 5.2763, -77.1175), ours (119.4201, 38.825, -70.5288)
-   point 3: Maya (-146.0802, -62.5377, -37.1576), ours (-66.8912, 12.827, -84.5883)
-   point 4: Maya (-60.58, 38.825, -70.5288), ours (-16.9221, -15.0516, -130.4825)
-   point 5: Maya (119.42, 38.825, -70.5288), ours (-16.9221, 15.0516, -49.5175)
-   point 6: Maya (16.9221, 15.0516, -130.4825), ours (119.42, -38.8249, -109.4712)
-   point 7: Maya (33.9198, 117.4623, 37.1576), ours (16.9221, -15.0516, -49.5175)
-   ... 4 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3918_mash_mesh_voxel: PASS

MASH: Distribute Mesh > Voxel (meshDistribute mode 6).


### 3919_mash_mesh_edge: PASS

MASH: Distribute Mesh > Edge (meshDistribute mode 8).


### 3920_mash_mesh_random_edge: LIMIT

MASH: Distribute Mesh > Random Edge (meshDistribute mode 9).

- MASH1_ReproMeshShape: 96 of 96 vertices differ (max 7.762 cm)
-   vertex 49: Maya (-3, 0.5, -0.5), ours (4.5, 0.5, 1.5)
-   vertex 55: Maya (-3, -0.5, -0.5), ours (4.5, -0.5, 1.5)
-   vertex 51: Maya (-3, 0.5, 0.5), ours (4.5, 0.5, 2.5)
-   vertex 53: Maya (-3, -0.5, 0.5), ours (4.5, -0.5, 2.5)
-   vertex 48: Maya (-2, 0.5, -0.5), ours (5.5, 0.5, 1.5)
-   vertex 54: Maya (-2, -0.5, -0.5), ours (5.5, -0.5, 1.5)
-   vertex 50: Maya (-2, 0.5, 0.5), ours (5.5, 0.5, 2.5)
-   vertex 52: Maya (-2, -0.5, 0.5), ours (5.5, -0.5, 2.5)
-   ... 88 more
- MASH MASH1 frame 1 position: 12 of 12 points differ
-   point 0: Maya (1.25, 0, -1), ours (1.25, -0, 3)
-   point 1: Maya (-1.25, -0, 1), ours (-3.75, 0, -1)
-   point 2: Maya (-2.5, 0, -2), ours (-3.75, 0, -3)
-   point 3: Maya (0, 0, 0), ours (2.5, 0, -2)
-   point 4: Maya (2.5, 0, -2), ours (3.75, 0, -1)
-   point 5: Maya (1.25, -0, 3), ours (-1.25, -0, 3)
-   point 6: Maya (-2.5, 0, 0), ours (5, -0, 2)
-   point 7: Maya (2.5, -0, 2), ours (-2.5, -0, 2)
-   ... 4 more
- MASH MASH1 frame 1 rotation: 5 of 12 points differ
-   point 2: Maya (90, -0, 180), ours (-90, 90, 0)
-   point 4: Maya (90, -0, 180), ours (-90, 90, 0)
-   point 8: Maya (90, -0, 180), ours (-90, 90, 0)
-   point 9: Maya (90, -0, 180), ours (-90, 90, 0)
-   point 10: Maya (-90, 90, 0), ours (90, -0, 180)

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3921_mash_mesh_uv: LIMIT

MASH: Distribute Mesh > UV Space (meshDistribute mode 10).

- MASH1_ReproMeshShape: 96 of 96 vertices differ (max 9.553 cm)
-   vertex 22: Maya (-4.123, -0.5, -2.6345), ours (5.1297, -0.5, -0.2592)
-   vertex 20: Maya (-4.123, 0.5, -2.6345), ours (5.1297, 0.5, -0.2592)
-   vertex 94: Maya (-4.9745, -0.5, -3.0922), ours (4.3821, -0.5, -1.2971)
-   vertex 92: Maya (-4.9745, 0.5, -3.0922), ours (4.3821, 0.5, -1.2971)
-   vertex 21: Maya (-3.123, 0.5, -2.6345), ours (5.1297, 0.5, 0.7408)
-   vertex 23: Maya (-3.123, -0.5, -2.6345), ours (5.1297, -0.5, 0.7408)
-   vertex 95: Maya (-3.9745, -0.5, -3.0922), ours (4.3821, -0.5, -0.2971)
-   vertex 93: Maya (-3.9745, 0.5, -3.0922), ours (4.3821, 0.5, -0.2971)
-   ... 88 more
- MASH MASH1 frame 1 position: 12 of 12 points differ
-   point 0: Maya (-1.012, -0, 0.9753), ours (1.5713, -0, 2.6045)
-   point 1: Maya (1.352, 0, -2.1645), ours (-0.6237, -0, 2.0091)
-   point 2: Maya (-3.623, 0, -2.1345), ours (4.6297, -0, 0.2408)
-   point 3: Maya (-2.762, -0, 2.8537), ours (2.8055, -0, 2.9433)
-   point 4: Maya (-0.0622, -0, 1.4922), ours (2.0124, -0, 0.5246)
-   point 5: Maya (-3.9011, 0, -2.642), ours (-2.5946, -0, 2.4673)
-   point 6: Maya (0.1704, 0, -0.7133), ours (3.9779, -0, 1.6132)
-   point 7: Maya (-4.9431, -0, 1.3305), ours (-2.3599, -0, 0.9491)
-   ... 4 more
- MASH MASH1 frame 1 rotation: 12 of 12 points differ
-   point 0: Maya (0, -0, 0), ours (-0, -90, 0)
-   point 1: Maya (0, -0, 0), ours (-0, -90, 0)
-   point 2: Maya (0, -0, 0), ours (-0, -90, 0)
-   point 3: Maya (0, -0, 0), ours (-0, -90, 0)
-   point 4: Maya (0, -0, 0), ours (-0, -90, 0)
-   point 5: Maya (0, -0, 0), ours (-0, -90, 0)
-   point 6: Maya (0, -0, 0), ours (-0, -90, 0)
-   point 7: Maya (0, -0, 0), ours (-0, -90, 0)
-   ... 4 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3922_mash_mesh_scatter_area: LIMIT

MASH: Distribute Mesh > Scatter with Area Based Scatter (meshDistribute mode 1).

- MASH1_ReproMeshShape: 160 of 160 vertices differ (max 10.99 cm)
-   vertex 27: Maya (0.1026, 4.7071, -3.0784), ours (0.0654, -3.0346, 4.7173)
-   vertex 61: Maya (3.6585, -0.9204, -3.9894), ours (-3.1072, -0.3016, 4.3513)
-   vertex 60: Maya (3.8805, 0.0503, -4.0813), ours (-3.0152, 0.6691, 4.1293)
-   vertex 58: Maya (4.2631, 0.0503, -3.1575), ours (-3.9391, 0.6691, 3.7466)
-   vertex 59: Maya (4.0411, -0.9204, -3.0655), ours (-4.0311, -0.3016, 3.9686)
-   vertex 132: Maya (1.3966, 4.6112, 2.3773), ours (-0.1125, -5.0582, -1.7724)
-   vertex 29: Maya (-0.8213, 4.7071, -2.6957), ours (0.9893, -3.0346, 4.3346)
-   vertex 130: Maya (0.4727, 4.6112, 2.7599), ours (0.8114, -5.0582, -1.3897)
-   ... 152 more
- MASH MASH1 frame 1 position: 20 of 20 points differ
-   point 0: Maya (1.3708, -4.4832, -1.347), ours (1.8365, -0.9287, -3.9905)
-   point 1: Maya (3.8613, 0.5924, -2.3658), ours (-0.4411, -3.4234, 3.224)
-   point 2: Maya (1.0256, 4.188, -2.2173), ours (-1.1247, 4.059, 2.3053)
-   point 3: Maya (-0.1223, 4.3662, -2.3147), ours (0.3876, -2.4291, 4.1886)
-   point 4: Maya (3.8177, 0.3293, 2.6414), ours (1.0174, 3.9732, -2.4355)
-   point 5: Maya (3.4751, -3.2743, -0.1949), ours (0.0669, -3.8427, -2.9597)
-   point 6: Maya (3.2538, -2.4133, 2.6546), ours (4.256, -0.7665, 1.3003)
-   point 7: Maya (3.5124, -0.3149, -3.3877), ours (-3.3374, 0.0636, 3.6006)
-   ... 12 more
- MASH MASH1 frame 1 rotation: 19 of 20 points differ
-   point 0: Maya (-6.5816, -21.5639, -162.5718), ours (-66.8912, -12.827, -95.4117)
-   point 1: Maya (-21.9039, 5.2763, -77.1175), ours (119.4201, 38.8249, -70.5288)
-   point 2: Maya (-60.58, 38.825, -70.5288), ours (119.42, -38.8249, -109.4712)
-   point 3: Maya (33.9198, 117.4623, 37.1576), ours (66.8912, 12.827, -95.4117)
-   point 4: Maya (21.9039, -5.2763, -77.1175), ours (-60.5799, 38.825, -70.5288)
-   point 5: Maya (-16.9221, -15.0516, -130.4825), ours (-60.58, -38.8249, -109.4712)
-   point 7: Maya (-21.9039, -5.2763, -102.8825), ours (113.1088, -12.827, -95.4117)
-   point 8: Maya (158.0961, 5.2763, -77.1175), ours (33.9198, 62.5377, -142.8425)
-   ... 11 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3923_mash_mesh_vertex_plane: PASS

MASH: Distribute Mesh > Vertex on a plane (normals up) (meshDistribute mode 2).


### 3924_mash_mesh_face_plane: PASS

MASH: Distribute Mesh > Face Centre on a plane (meshDistribute mode 4).


### 3925_mash_volume: LIMIT

MASH: Distribute Volume (distributionStyle 9), Sphere shape, 30 points.

- MASH1_ReproMeshShape: 240 of 240 vertices differ (max 7.76 cm)
-   vertex 34: Maya (-2.9008, 1.1972, 1.6149), ours (2.1228, -4.4789, -0.0461)
-   vertex 32: Maya (-2.9008, 0.1972, 1.6149), ours (2.1228, -5.4789, -0.0461)
-   vertex 36: Maya (-2.9008, 1.1972, 0.6149), ours (2.1228, -4.4789, -1.0461)
-   vertex 35: Maya (-1.9008, 1.1972, 1.6149), ours (3.1228, -4.4789, -0.0461)
-   vertex 33: Maya (-1.9008, 0.1972, 1.6149), ours (3.1228, -5.4789, -0.0461)
-   vertex 37: Maya (-1.9008, 1.1972, 0.6149), ours (3.1228, -4.4789, -1.0461)
-   vertex 38: Maya (-2.9008, 0.1972, 0.6149), ours (2.1228, -5.4789, -1.0461)
-   vertex 39: Maya (-1.9008, 0.1972, 0.6149), ours (3.1228, -5.4789, -1.0461)
-   ... 232 more
- MASH MASH1 frame 1 position: 30 of 30 points differ
-   point 0: Maya (0.476, -0.4473, 1.4944), ours (-3.6564, 3.4743, 2.6377)
-   point 1: Maya (-2.2137, 1.3451, -2.3144), ours (-2.4493, -0.0456, -0.5051)
-   point 2: Maya (-1.984, -0.8374, 1.3903), ours (1.5159, 2.8872, -4.0614)
-   point 3: Maya (-1.8, -2.3094, 0.3766), ours (-4.7165, 3.3577, -0.6723)
-   point 4: Maya (-2.4008, 0.6972, 1.1149), ours (2.6228, -4.9789, -0.5461)
-   point 5: Maya (0.8267, -2.4635, -1.9753), ours (2.2154, -2.7124, 4.4527)
-   point 6: Maya (2.0646, 1.5765, -1.7766), ours (4.0143, -4.6941, -4.7455)
-   point 7: Maya (0.7135, -0.8331, 1.5905), ours (0.4141, 4.3915, -1.188)
-   ... 22 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3926_mash_set_point_count: PASS

MASH: Network.setPointCount(25) on a Linear network.


### 3927_mash_rename: PASS

MASH: Network.rename('Rows'): every node of the network renamed with the new prefix.


### 3928_mash_two_objects_repro: PASS

MASH: Repro network of two selected objects (ids alternate only with an ID node).


### 3930_mash_random_default: LIMIT

MASH: Random node (defaults: position +-1 on X/Y/Z).

- MASH1_ReproMeshShape: 80 of 80 vertices differ (max 2.477 cm)
-   vertex 16: Maya (3.1509, -0.9216, 1.3725), ours (4.7473, -1.4388, -0.4491)
-   vertex 17: Maya (4.1509, -0.9216, 1.3725), ours (5.7473, -1.4388, -0.4491)
-   vertex 22: Maya (3.1509, -0.9216, 0.3725), ours (4.7473, -1.4388, -1.4491)
-   vertex 23: Maya (4.1509, -0.9216, 0.3725), ours (5.7473, -1.4388, -1.4491)
-   vertex 18: Maya (3.1509, 0.0784, 1.3725), ours (4.7473, -0.4388, -0.4491)
-   vertex 19: Maya (4.1509, 0.0784, 1.3725), ours (5.7473, -0.4388, -0.4491)
-   vertex 20: Maya (3.1509, 0.0784, 0.3725), ours (4.7473, -0.4388, -1.4491)
-   vertex 21: Maya (4.1509, 0.0784, 0.3725), ours (5.7473, -0.4388, -1.4491)
-   ... 72 more
- MASH MASH1 frame 1 position: 10 of 10 points differ
-   point 0: Maya (0.1904, 0.4838, -0.7646), ours (-0.7313, 0.6949, 0.5275)
-   point 1: Maya (1.3368, -0.9026, -0.7934), ours (1.2789, 0.6715, -0.1345)
-   point 2: Maya (3.6509, -0.4216, 0.8725), ours (5.2473, -0.9388, -0.9491)
-   point 3: Maya (5.9467, 0.6065, 0.0232), ours (6.1101, -0.1242, -0.0084)
-   point 4: Maya (7.9286, 0.2488, -0.8222), ours (9.564, 0.1129, 0.2846)
-   point 5: Maya (11.4418, 0.807, 0.4268), ours (11.5335, 0.8729, -0.1558)
-   point 6: Maya (14.1592, -0.2425, -0.8157), ours (13.3439, 0.178, -0.9309)
-   point 7: Maya (15.841, 0.0086, 0.0167), ours (15.9045, -0.2506, -0.1221)
-   ... 2 more

- note: known limit: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3931_mash_offset: PASS

MASH: Offset node: position (1, 2, 3), rotation (10, 20, 30), scale (0.5, 0.5, 0.5).


### 3932_mash_offset_multiply: PASS

MASH: Offset node, Multiply mode: position (2, 1, 1) on a Linear network.


### 3933_mash_transform: PASS

MASH: Transform node: position (0, 3, 0), rotation (0, 45, 0), scale (2, 1, 1).


### 3934_mash_signal_noise: LIMIT

MASH: Signal node, 4D Noise (default) over frames 1, 10.

- MASH1_ReproMeshShape: 80 of 80 vertices differ (max 5.232 cm)
-   vertex 58: Maya (14.8655, 0.7803, 0.1849), ours (15.8316, -4.2671, 1.167)
-   vertex 60: Maya (14.8655, 0.7803, -0.8151), ours (15.8316, -4.2671, 0.167)
-   vertex 59: Maya (15.8655, 0.7803, 0.1849), ours (16.8316, -4.2671, 1.167)
-   vertex 61: Maya (15.8655, 0.7803, -0.8151), ours (16.8316, -4.2671, 0.167)
-   vertex 56: Maya (14.8655, -0.2197, 0.1849), ours (15.8316, -5.2671, 1.167)
-   vertex 57: Maya (15.8655, -0.2197, 0.1849), ours (16.8316, -5.2671, 1.167)
-   vertex 62: Maya (14.8655, -0.2197, -0.8151), ours (15.8316, -5.2671, 0.167)
-   vertex 63: Maya (15.8655, -0.2197, -0.8151), ours (16.8316, -5.2671, 0.167)
-   ... 72 more
- MASH MASH1 frame 1 position: 10 of 10 points differ
-   point 0: Maya (0.0608, -1.2091, 0.1047), ours (0.5547, 1.6983, -0.8017)
-   point 1: Maya (2.0482, 0.2863, 0.0148), ours (1.9282, -0.3209, 0.0694)
-   point 2: Maya (4.172, 0.3541, 0.0971), ours (5.4011, -3.6968, 0.3425)
-   point 3: Maya (6.6004, 0.1415, -0.0481), ours (6.3951, -0.1116, -0.594)
-   point 4: Maya (8.7753, 0.5396, 0.145), ours (9.2213, -2.7234, -0.0839)
-   point 5: Maya (11.2005, 0.5725, -0.0594), ours (10.1926, 4.7429, -0.025)
-   point 6: Maya (13.0887, 0.2451, -0.1606), ours (13.2566, 2.1415, -0.1685)
-   point 7: Maya (15.3655, 0.2803, -0.3151), ours (16.3316, -4.7671, 0.667)
-   ... 2 more
- MASH MASH1 frame 10 position: 10 of 10 points differ
-   point 0: Maya (0, 0.3262, 0.1096), ours (0.1558, 2.6213, 0.9302)
-   point 1: Maya (2.1664, -0.0709, 0.0124), ours (2.6025, 2.0698, 0.3058)
-   point 2: Maya (4.6522, -0.4589, 0.2804), ours (4.7004, -4.9729, 0.6223)
-   point 3: Maya (6.5206, -1.1174, -0.2462), ours (6.6761, -3.2435, 0.9464)
-   point 4: Maya (8.9388, -1.1226, -0.0601), ours (9.8317, -3.953, 0.6933)
-   point 5: Maya (11.1059, -0.1271, -0.0512), ours (10.8618, -4.9405, -0.3868)
-   point 6: Maya (13.2846, 1.6136, -0.0333), ours (13.4824, 3.7395, 0.863)
-   point 7: Maya (15.8767, 1.4258, -0.0529), ours (15.2123, 0.8031, 0.6268)
-   ... 2 more

- note: known limit: MASH's 4D noise function is its own: values can't be reproduced; counts and ids compared

### 3935_mash_signal_trig: PASS

MASH: Signal node, Trigonometry, position Y amplitude 5, frames 1, 5, 10.


### 3936_mash_curve: TODO

MASH: Curve node: points animated along a NURBS curve, frames 1, 10, 20.

- MASH1_ReproMeshShape: 80 of 80 vertices differ (max 3.144 cm)
-   vertex 79: Maya (22.7868, -0.2969, 1.6475), ours (20.5, -0.5, -0.5)
-   vertex 77: Maya (22.6951, 0.6959, 1.5703), ours (20.5, 0.5, -0.5)
-   vertex 78: Maya (21.9672, -0.4161, 1.087), ours (19.5, -0.5, -0.5)
-   vertex 71: Maya (20.3636, -0.3305, 1.5203), ours (18.2778, -0.5, -0.5)
-   vertex 76: Maya (21.8756, 0.5767, 1.0098), ours (19.5, 0.5, -0.5)
-   vertex 69: Maya (20.2833, 0.6639, 1.4512), ours (18.2778, 0.5, -0.5)
-   vertex 70: Maya (19.556, -0.4361, 0.9401), ours (17.2778, -0.5, -0.5)
-   vertex 63: Maya (17.9431, -0.3606, 1.3876), ours (16.0556, -0.5, -0.5)
-   ... 72 more
- MASH MASH1 frame 1 position: 10 of 10 points differ
-   point 0: Maya (0.358, 0.0043, 0.3493), ours (0, 0, 0)
-   point 1: Maya (2.7585, 0.0097, 0.5166), ours (2.2222, 0, 0)
-   point 2: Maya (5.1605, 0.0174, 0.6807), ours (4.4444, 0, 0)
-   point 3: Maya (7.5653, 0.0274, 0.8426), ours (6.6667, 0, 0)
-   point 4: Maya (9.9726, 0.0401, 1.0015), ours (8.8889, 0, 0)
-   point 5: Maya (12.3825, 0.0554, 1.1572), ours (11.1111, 0, 0)
-   point 6: Maya (14.7945, 0.0734, 1.309), ours (13.3333, 0, 0)
-   point 7: Maya (17.2096, 0.0944, 1.4573), ours (15.5556, 0, 0)
-   ... 2 more
- MASH MASH1 frame 1 rotation: 10 of 10 points differ
-   point 0: Maya (-0.9791, -43.525, 1.4119), ours (0, 0, 0)
-   point 1: Maya (-1.462, -42.7442, 2.112), ours (0, 0, 0)
-   point 2: Maya (-1.9468, -41.9126, 2.8252), ours (0, 0, 0)
-   point 3: Maya (-2.4339, -41.0198, 3.5563), ours (0, 0, 0)
-   point 4: Maya (-2.9231, -40.0625, 4.3039), ours (0, 0, 0)
-   point 5: Maya (-3.4133, -39.0345, 5.0679), ours (0, 0, 0)
-   point 6: Maya (-3.9014, -37.9336, 5.8454), ours (0, 0, 0)
-   point 7: Maya (-4.3884, -36.7467, 6.6404), ours (0, 0, 0)
-   ... 2 more
- MASH MASH1 frame 10 position: 10 of 10 points differ
-   point 0: Maya (4.0662, 0.59, 2.7289), ours (0, 0, 0)
-   point 1: Maya (6.5157, 0.6587, 2.7855), ours (2.2222, 0, 0)
-   point 2: Maya (8.9667, 0.7314, 2.8302), ours (4.4444, 0, 0)
-   point 3: Maya (11.4185, 0.8078, 2.8623), ours (6.6667, 0, 0)
-   point 4: Maya (13.8705, 0.8877, 2.8812), ours (8.8889, 0, 0)
-   point 5: Maya (16.3223, 0.9705, 2.8867), ours (11.1111, 0, 0)
-   point 6: Maya (18.7731, 1.0558, 2.8785), ours (13.3333, 0, 0)
-   point 7: Maya (21.2222, 1.143, 2.8567), ours (15.5556, 0, 0)
-   ... 2 more
- MASH MASH1 frame 10 rotation: 10 of 10 points differ
-   point 0: Maya (-8.9717, -14.7532, 16.4164), ours (0, 0, 0)
-   point 1: Maya (-9.1827, -11.9385, 17.2451), ours (0, 0, 0)
-   point 2: Maya (-9.3475, -8.995, 18.0444), ours (0, 0, 0)
-   point 3: Maya (-9.4649, -5.9425, 18.8058), ours (0, 0, 0)
-   point 4: Maya (-9.5361, -2.8067, 19.5205), ours (0, 0, 0)
-   point 5: Maya (-9.5639, 0.3837, 20.1796), ours (0, 0, 0)
-   point 6: Maya (-9.5537, 3.5945, 20.7734), ours (0, 0, 0)
-   point 7: Maya (-9.5132, 6.7913, 21.2931), ours (0, 0, 0)
-   ... 2 more
- MASH MASH1 frame 20 position: 10 of 10 points differ
-   point 0: Maya (8.4125, 2.2189, 1.4967), ours (0, 0, 0)
-   point 1: Maya (10.8158, 2.2741, 1.3427), ours (2.2222, 0, 0)
-   point 2: Maya (13.2177, 2.3241, 1.1841), ours (4.4444, 0, 0)
-   point 3: Maya (15.6172, 2.3685, 1.0226), ours (6.6667, 0, 0)
-   point 4: Maya (18.0153, 2.407, 0.858), ours (8.8889, 0, 0)
-   point 5: Maya (20.4123, 2.4393, 0.6908), ours (11.1111, 0, 0)
-   point 6: Maya (22.8084, 2.4651, 0.5216), ours (13.3333, 0, 0)
-   point 7: Maya (25.2038, 2.484, 0.3507), ours (15.5556, 0, 0)
-   ... 2 more
- MASH MASH1 frame 20 rotation: 10 of 10 points differ
-   point 0: Maya (-11.8936, 38.4903, 17.5339), ours (0, 0, 0)
-   point 1: Maya (-12.694, 39.798, 16.249), ours (0, 0, 0)
-   point 2: Maya (-13.6251, 40.9699, 14.7957), ours (0, 0, 0)
-   point 3: Maya (-14.6851, 41.9974, 13.1803), ours (0, 0, 0)
-   point 4: Maya (-15.8793, 42.883, 11.3961), ours (0, 0, 0)
-   point 5: Maya (-17.2081, 43.6226, 9.4429), ours (0, 0, 0)
-   point 6: Maya (-18.6691, 44.2111, 7.3234), ours (0, 0, 0)
-   point 7: Maya (-20.2565, 44.642, 5.0431), ours (0, 0, 0)
-   ... 2 more

- note: todo: Curve node (points travelling along the curve, their frames and offsets)

### 3937_mash_color: PASS

MASH: Color node: colour (1, 0.2, 0) on a Repro network.


### 3938_mash_id_two_objects: PASS

MASH: ID node on a network of two objects: ids 0, 1, 0, 1 ... (numObjects 2).


### 3939_mash_id_cycle: LIMIT

MASH: ID node Cycle mode, 3 ids, frames 1, 2, 5.

- MASH1_ReproMeshShape vertices: Maya 1228, ours 1976
- MASH1_ReproMeshShape edges: Maya 2480, ours 4016
- MASH1_ReproMeshShape faces: Maya 1272, ours 2060
- MASH1_ReproMeshShape bounding box: Maya (-0.5, -1, -1, 21, 1, 1), ours (-0.5, -1, -1, 20.5, 1, 1)
- MASH1_ReproMeshShape UV count: Maya 1471, ours 2321
- MASH MASH1 frame 1 objectIndex: 3 of 10 points differ
-   point 1: Maya 0, ours 2
-   point 5: Maya 0, ours 1
-   point 9: Maya 2, ours 1
- MASH MASH1 frame 2 objectIndex: 9 of 10 points differ
-   point 0: Maya 1, ours 0
-   point 1: Maya 1, ours 2
-   point 2: Maya 1, ours 0
-   point 3: Maya 2, ours 1
-   point 4: Maya 1, ours 0
-   point 6: Maya 2, ours 1
-   point 7: Maya 2, ours 1
-   point 8: Maya 0, ours 2
-   ... 1 more
- MASH MASH1 frame 5 objectIndex: 9 of 10 points differ
-   point 0: Maya 1, ours 0
-   point 1: Maya 1, ours 2
-   point 2: Maya 1, ours 0
-   point 3: Maya 2, ours 1
-   point 4: Maya 1, ours 0
-   point 6: Maya 2, ours 1
-   point 7: Maya 2, ours 1
-   point 8: Maya 0, ours 2
-   ... 1 more

- note: known limit: the ID node's Cycle mode picks ids from MASH's random stream: MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, the random values differ

### 3940_mash_time: PASS

MASH: Time node: Time Offset 5 on a network of an animated cube (frame per point), frames 1, 10.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 3941_mash_visibility_falloff: PASS

MASH: Visibility node with a Sphere falloff at x = 10 (radius 5): points inside hidden.


- note: ls -sl: Maya ['Falloff_MASH1_VisibilityShape'], ours ['Falloff_MASH1_Visibility']

### 3942_mash_delay: PASS

MASH: Delay node after a keyed Offset (Y 0 -> 10, frames 1 -> 10): frames 1, 5, 10, 15.


### 3943_mash_offset_falloff: PASS

MASH: Offset node (Y 5) with a Sphere falloff at x = 10, scale 6.


- note: ls -sl: Maya ['Falloff_MASH1_OffsetShape'], ours ['Falloff_MASH1_Offset']

### 3944_mash_strength: PASS

MASH: Strength node after an Offset (Y 4): strength 0.5 on position.


### 3945_mash_replicator: PASS

MASH: Replicator node: 3 replicants, offset Z -2 (default).


### 3946_mash_orient_target: PASS

MASH: Orient node, Aim at Target (0, 10, 0).


### 3947_mash_influence: TODO

MASH: Influence node with two locator guides.

- MASH1_ReproMeshShape: 80 of 80 vertices differ (max 0.7108 cm)
-   vertex 3: Maya (0.0896, 0.0896, 0.0896), ours (0.5, 0.5, 0.5)
-   vertex 6: Maya (-0.0896, -0.0896, -0.0896), ours (-0.5, -0.5, -0.5)
-   vertex 0: Maya (-0.0896, -0.0896, 0.0896), ours (-0.5, -0.5, 0.5)
-   vertex 5: Maya (0.0896, 0.0896, -0.0896), ours (0.5, 0.5, -0.5)
-   vertex 1: Maya (0.0896, -0.0896, 0.0896), ours (0.5, -0.5, 0.5)
-   vertex 4: Maya (-0.0896, 0.0896, -0.0896), ours (-0.5, 0.5, -0.5)
-   vertex 2: Maya (-0.0896, 0.0896, 0.0896), ours (-0.5, 0.5, 0.5)
-   vertex 7: Maya (0.0896, -0.0896, -0.0896), ours (0.5, -0.5, -0.5)
-   ... 72 more
- MASH MASH1 frame 1 rotation: 10 of 10 points differ
-   point 0: Maya (0, 0.0223, 0), ours (0, 0, 0)
-   point 1: Maya (0, 0.148, 0), ours (0, 0, 0)
-   point 2: Maya (0, 0.5761, 0), ours (0, 0, 0)
-   point 3: Maya (0, 1.652, 0), ours (0, 0, 0)
-   point 4: Maya (0, 3.852, 0), ours (0, 0, 0)
-   point 5: Maya (0, 7.5849, 0), ours (0, 0, 0)
-   point 6: Maya (0, 12.2397, 0), ours (0, 0, 0)
-   point 7: Maya (0, 13.7777, 0), ours (0, 0, 0)
-   ... 2 more
- MASH MASH1 frame 1 scale: 10 of 10 points differ
-   point 0: Maya (0.1792, 0.1792, 0.1792), ours (1, 1, 1)
-   point 1: Maya (0.3236, 0.3236, 0.3236), ours (1, 1, 1)
-   point 2: Maya (0.4563, 0.4563, 0.4563), ours (1, 1, 1)
-   point 3: Maya (0.4452, 0.4452, 0.4452), ours (1, 1, 1)
-   point 4: Maya (0.3728, 0.3728, 0.3728), ours (1, 1, 1)
-   point 5: Maya (0.3777, 0.3777, 0.3777), ours (1, 1, 1)
-   point 6: Maya (0.4617, 0.4617, 0.4617), ours (1, 1, 1)
-   point 7: Maya (0.478, 0.478, 0.478), ours (1, 1, 1)
-   ... 2 more

- note: todo: Influence node (guide rotation / scale blend by distance)

### 3948_mash_python: TODO

MASH: Python node with its default script (y = point index).

- MASH1_ReproMeshShape: 72 of 80 vertices differ (max 9 cm)
-   vertex 73: Maya (20.5, 8.5, 0.5), ours (20.5, -0.5, 0.5)
-   vertex 72: Maya (19.5, 8.5, 0.5), ours (19.5, -0.5, 0.5)
-   vertex 75: Maya (20.5, 9.5, 0.5), ours (20.5, 0.5, 0.5)
-   vertex 74: Maya (19.5, 9.5, 0.5), ours (19.5, 0.5, 0.5)
-   vertex 79: Maya (20.5, 8.5, -0.5), ours (20.5, -0.5, -0.5)
-   vertex 78: Maya (19.5, 8.5, -0.5), ours (19.5, -0.5, -0.5)
-   vertex 76: Maya (19.5, 9.5, -0.5), ours (19.5, 0.5, -0.5)
-   vertex 77: Maya (20.5, 9.5, -0.5), ours (20.5, 0.5, -0.5)
-   ... 64 more
- MASH MASH1 frame 1 position: 9 of 10 points differ
-   point 1: Maya (2.2222, 1, 0), ours (2.2222, 0, 0)
-   point 2: Maya (4.4444, 2, 0), ours (4.4444, 0, 0)
-   point 3: Maya (6.6667, 3, 0), ours (6.6667, 0, 0)
-   point 4: Maya (8.8889, 4, 0), ours (8.8889, 0, 0)
-   point 5: Maya (11.1111, 5, 0), ours (11.1111, 0, 0)
-   point 6: Maya (13.3333, 6, 0), ours (13.3333, 0, 0)
-   point 7: Maya (15.5556, 7, 0), ours (15.5556, 0, 0)
-   point 8: Maya (17.7778, 8, 0), ours (17.7778, 0, 0)
-   ... 1 more
- MASH MASH1 frame 1: no cs_colorSet in ours

- note: todo: Python node: run the node's openMASH script (MASHData) on the point arrays

### 3949_mash_offset_keyed: PASS

MASH: Offset node with keyed position X (0 at frame 1, 6 at frame 10): frames 1, 5, 10.


### 3950_mash_signal_trig_rot: PASS

MASH: Signal Trigonometry on rotation Y (90) and scale, time scale 2: frames 1, 7.


### 3951_mash_id_fixed: PASS

MASH: ID node Fixed mode (fixed id 1) on two objects.


### 3952_mash_offset_falloff_cube: PASS

MASH: Offset node (scale 1) with a Cube falloff.


- note: ls -sl: Maya ['Falloff_MASH1_OffsetShape'], ours ['Falloff_MASH1_Offset']

### 3953_mash_visibility_reverse: PASS

MASH: Visibility node, Reverse on, with a falloff at x = 5 (radius 4).


- note: ls -sl: Maya ['Falloff_MASH1_VisibilityShape'], ours ['Falloff_MASH1_Visibility']

### 3954_mash_instancer_offset: PASS

MASH: Instancer network with an Offset node (position Y 2, rotation Z 30).


### 3955_mash_chain: PASS

MASH: Node chain: Grid -> Offset (rotation Y 45) -> Transform (scale 1.5) -> Color (blue).


### 3956_mash_orient_default: PASS

MASH: Orient node defaults (Aim at Target, target at the origin) after a keyed Offset: frames 2, 6.


### 3960_mash_switch_geometry: UNVERIFIED

MASH: MASH > Utilities > Switch MASH Geometry Type (Repro -> Instancer) with the waiter selected.

- query out_nodes: Maya ('MASH1_Repro'), ours ('MASH1_Instancer')
- transforms missing in ours: MASH1_ReproMesh
- transforms only in ours: MASH1_Instancer
- mesh MASH1_ReproMeshShape missing in ours
- MASH MASH1 output: Maya MASH_Repro, ours instancer
- MASH MASH1 output node: Maya MASH1_Repro, ours MASH1_Instancer

- note: unverified: SwitchMashGeometryType changes nothing in headless mayapy (waiter, Repro mesh, Repro node or Distribute selected): needs a GUI Maya recording

### 3961_mash_mesh_from_points: PASS

MASH: MASH > Utilities > Create Mesh from MASH Points (createMeshFromPoints -waiter MASH1).


### 3962_mash_instancer_pivot: TODO

MASH: MASH > Utilities > Create Instancer Pivot on an Instancer network.

- unsupported: mel CreateInstancerPivot

- note: todo: Create Instancer Pivot

### 3963_mash_mash_deformer: TODO

MASH: MASH > Utilities > Create MASH Deformer on a mesh.

- unsupported: mel AddMashDeformer
- query out_nodes: Maya (), ours not reached

- note: todo: MASH Deformer (points of a mesh driven by a network)

### 3964_mash_blend_deformer: TODO

MASH: MASH > Utilities > Create MASH Blend Deformer on two meshes.

- unsupported: mel AddMashBlendDeformer
- query out_nodes: Maya (), ours not reached

- note: todo: MASH Blend Deformer

### 3965_mash_jiggle_deformer: TODO

MASH: MASH > Utilities > Create Jiggle Deformer on a mesh.

- unsupported: mel AddMashJiggleDeformer
- query out_nodes: Maya (), ours not reached

- note: todo: MASH Jiggle deformer

### 3966_mash_shell_dynamics: TODO

MASH: MASH > Dynamics > Add Shell Dynamics (createShellDynamics) on a cube.

- error in ours: NotImplementedError: MASH Shell Dynamics (Bullet) is not in the kit yet
- query out_nodes: Maya ('MASH_BulletShape1', 'MASH_Shell_Network', 'MASH_Shell_Network_Dynamics'), ours not reached
- transforms missing in ours: MASH_Shell_Network_BulletSolver
- MASH network MASH_Shell_Network missing in ours
- boxShape history: Maya MASH_Shell_Network_ShellDeformer, polyCube1, time1, MASH_Shell_Network_Dynamics, MASH_Shell_Network, MASH_Shell_Network_DynamicsInitialState1, ours polyCube1
- selection: Maya ['MASH_Shell_Network_BulletSolver'], ours ['box']

- note: todo: MASH Bullet dynamics (no Bullet solver in Blender's GN)

### 3967_mash_add_solver: TODO

MASH: MASH > Dynamics > Add Solver (a Dynamics node and a Bullet solver).

- query out_nodes: Maya ('MASH1_BulletSolverShape', 'MASH1_Dynamics'), ours ('MASH1_Dynamics')
- query out_solver: Maya 'MASH1_BulletSolverShape', ours None
- transforms missing in ours: MASH1_BulletSolver
- MASH1_ReproMeshShape history: Maya MASH1_Repro, time1, MASH1_Dynamics, MASH1, MASH1_Distribute, polyCube1, ours MASH1_Repro, MASH1, MASH1_Dynamics, time1, MASH1_Distribute, polyCube1

- note: todo: MASH Dynamics / Bullet solver

### 3968_mash_particles_distribute: TODO

MASH: MASH > Utilities > Use nParticles to distribute MASH points (MASHnNetworkConnect).

- unsupported: mel ConnectMashToParticles
- query out_nodes: Maya ('MASH1'), ours not reached
- selection: Maya [], ours ['MASH1']

- note: todo: MASH <-> nParticles

### 3969_mash_breakout: TODO

MASH: Breakout node: the first two points drive two locators.

- error in ours: ValueError: No object matches name: MASH1_Breakout
- transforms missing in ours: out2
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, MASH1_Distribute, polyCube1, ours MASH1_Repro, MASH1, MASH1_Breakout, MASH1_Distribute, polyCube1
- selection: Maya ['out2'], ours ['out1']

- note: todo: Breakout node (per-point outputs to transforms)

### 3970_mash_noise: LIMIT

MASH: Noise node (defaults) over frames 1, 10.

- MASH1_ReproMeshShape: 72 of 80 vertices differ (max 20 cm)
-   vertex 72: Maya (-0.5, -0.5, 0.5), ours (19.5, -0.5, 0.5)
-   vertex 74: Maya (-0.5, 0.5, 0.5), ours (19.5, 0.5, 0.5)
-   vertex 76: Maya (-0.5, 0.5, -0.5), ours (19.5, 0.5, -0.5)
-   vertex 78: Maya (-0.5, -0.5, -0.5), ours (19.5, -0.5, -0.5)
-   vertex 73: Maya (0.5, -0.5, 0.5), ours (20.5, -0.5, 0.5)
-   vertex 75: Maya (0.5, 0.5, 0.5), ours (20.5, 0.5, 0.5)
-   vertex 77: Maya (0.5, 0.5, -0.5), ours (20.5, 0.5, -0.5)
-   vertex 79: Maya (0.5, -0.5, -0.5), ours (20.5, -0.5, -0.5)
-   ... 64 more
- MASH MASH1 frame 1 position: 9 of 10 points differ
-   point 1: Maya (0, 0, 0), ours (2.2222, 0, 0)
-   point 2: Maya (0, 0, 0), ours (4.4444, 0, 0)
-   point 3: Maya (0, 0, 0), ours (6.6667, 0, 0)
-   point 4: Maya (0, 0, 0), ours (8.8889, 0, 0)
-   point 5: Maya (0, 0, 0), ours (11.1111, 0, 0)
-   point 6: Maya (0, 0, 0), ours (13.3333, 0, 0)
-   point 7: Maya (0, 0, 0), ours (15.5556, 0, 0)
-   point 8: Maya (0, 0, 0), ours (17.7778, 0, 0)
-   ... 1 more
- MASH MASH1 frame 10 position: 9 of 10 points differ
-   point 1: Maya (0, 0, 0), ours (2.2222, 0, 0)
-   point 2: Maya (0, 0, 0), ours (4.4444, 0, 0)
-   point 3: Maya (0, 0, 0), ours (6.6667, 0, 0)
-   point 4: Maya (0, 0, 0), ours (8.8889, 0, 0)
-   point 5: Maya (0, 0, 0), ours (11.1111, 0, 0)
-   point 6: Maya (0, 0, 0), ours (13.3333, 0, 0)
-   point 7: Maya (0, 0, 0), ours (15.5556, 0, 0)
-   point 8: Maya (0, 0, 0), ours (17.7778, 0, 0)
-   ... 1 more

- note: known limit: MASH's noise function is its own: values can't be reproduced; counts and ids compared

### 3971_mash_trig: UNVERIFIED

MASH: Trig node (defaults: amplitude 5, frequencies 0.1 / 0.2 / 0.3) over frames 1, 5, 12.

- Maya run status error: file: /usr/autodesk/maya2027/plug-ins/MASH/scripts/AEMASH_WaiterTemplate.mel line 979: No object matches name:
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, polyCube1, ours MASH1_Repro, MASH1, MASH1_Trig, time1, MASH1_Distribute, polyCube1
- selection: Maya [], ours ['MASH1_Trig']

- note: unverified: MASH.api addNode of this node type fails in headless mayapy (the waiter's Attribute Editor template refresh raises; the node is not made): needs a GUI Maya recording

### 3972_mash_spring: TODO

MASH: Spring node after a keyed Offset: frames 1, 5, 10, 15.

- MASH MASH1 frame 5 position: 10 of 10 points differ
-   point 0: Maya (0, 0.834, 0), ours (0, 4.1701, 0)
-   point 1: Maya (2.2222, 0.834, 0), ours (2.2222, 4.1701, 0)
-   point 2: Maya (4.4444, 0.834, 0), ours (4.4444, 4.1701, 0)
-   point 3: Maya (6.6667, 0.834, 0), ours (6.6667, 4.1701, 0)
-   point 4: Maya (8.8889, 0.834, 0), ours (8.8889, 4.1701, 0)
-   point 5: Maya (11.1111, 0.834, 0), ours (11.1111, 4.1701, 0)
-   point 6: Maya (13.3333, 0.834, 0), ours (13.3333, 4.1701, 0)
-   point 7: Maya (15.5556, 0.834, 0), ours (15.5556, 4.1701, 0)
-   ... 2 more
- MASH MASH1 frame 10 position: 10 of 10 points differ
-   point 0: Maya (0, 3.201, 0), ours (0, 10, 0)
-   point 1: Maya (2.2222, 3.201, 0), ours (2.2222, 10, 0)
-   point 2: Maya (4.4444, 3.201, 0), ours (4.4444, 10, 0)
-   point 3: Maya (6.6667, 3.201, 0), ours (6.6667, 10, 0)
-   point 4: Maya (8.8889, 3.201, 0), ours (8.8889, 10, 0)
-   point 5: Maya (11.1111, 3.201, 0), ours (11.1111, 10, 0)
-   point 6: Maya (13.3333, 3.201, 0), ours (13.3333, 10, 0)
-   point 7: Maya (15.5556, 3.201, 0), ours (15.5556, 10, 0)
-   ... 2 more
- MASH MASH1 frame 15 position: 10 of 10 points differ
-   point 0: Maya (0, 6.0757, 0), ours (0, 10, 0)
-   point 1: Maya (2.2222, 6.0757, 0), ours (2.2222, 10, 0)
-   point 2: Maya (4.4444, 6.0757, 0), ours (4.4444, 10, 0)
-   point 3: Maya (6.6667, 6.0757, 0), ours (6.6667, 10, 0)
-   point 4: Maya (8.8889, 6.0757, 0), ours (8.8889, 10, 0)
-   point 5: Maya (11.1111, 6.0757, 0), ours (11.1111, 10, 0)
-   point 6: Maya (13.3333, 6.0757, 0), ours (13.3333, 10, 0)
-   point 7: Maya (15.5556, 6.0757, 0), ours (15.5556, 10, 0)
-   ... 2 more
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, MASH1_Spring, time1, MASH1_Offset, MASH1_Distribute, MASH1_Offset_positionOffsetY, polyCube1, ours MASH1_Repro, MASH1, MASH1_Spring, MASH1_Offset, time1, MASH1_Distribute, MASH1_Offset_positionOffsetY, polyCube1

- note: todo: Spring node (simulated, frame by frame)

### 3973_mash_symmetry: PASS

MASH: Symmetry node (defaults) on a Linear network.


### 3974_mash_world: TODO

MASH: World node (defaults) on a Grid network.

- MASH1_ReproMeshShape vertices: Maya 792, ours 72
- MASH1_ReproMeshShape edges: Maya 1188, ours 108
- MASH1_ReproMeshShape faces: Maya 594, ours 54
- MASH1_ReproMeshShape bounding box: Maya (-12.3369, -10.3007, -12.7149, 9.455, 9.3385, 9.322), ours (-3, -0.5, -3, 3, 0.5, 3)
- MASH1_ReproMeshShape UV count: Maya 1386, ours 126
- MASH MASH1 frame 1: 99 points in Maya, 9 in ours

- note: todo: World node (ecosystem placement)

### 3975_mash_explode: TODO

MASH: Explode node on a polySphere (Node.addExplodeMesh).

- error in ours: NotImplementedError: MASH Explode is not in the kit yet
- transforms missing in ours: ball1
- ball shape: Maya None, ours 'ballShape'
- ball shape_type: Maya None, ours 'mesh'
- Maya's mesh ball1Shape (ball1) is ballShape (ball) in ours
- ball1Shape vertices: Maya 176, ours 42
- ball1Shape edges: Maya 176, ours 88
- ball1Shape bounding box: Maya (-0.3763, -0.2604, -0.3763, 20.3622, 0.2604, 0.3763), ours (-1, -1, -1, 1, 1, 1)
- ball1Shape UV count: Maya 176, ours 61
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, MASH1_Distribute, polyCube1, ours MASH1_Repro, MASH1, MASH1_Explode, MASH1_Distribute, polyCube1
- selection: Maya ['ball1'], ours ['MASH1_Explode']

- note: todo: Explode node (a mesh broken into its faces)

### 3976_mash_blend: UNVERIFIED

MASH: Blend node after an Offset (Y 4).

- Maya run status error: file: /usr/autodesk/maya2027/plug-ins/MASH/scripts/AEMASH_WaiterTemplate.mel line 979: No object matches name:
- MASH1_ReproMeshShape vertices: Maya 0, ours 80
- MASH1_ReproMeshShape edges: Maya 0, ours 120
- MASH1_ReproMeshShape faces: Maya 0, ours 60
- MASH1_ReproMeshShape bounding box: Maya (), ours (-0.5, 3.5, -0.5, 20.5, 4.5, 0.5)
- MASH1_ReproMeshShape UV set: Maya None, ours map1
- MASH1_ReproMeshShape UV count: Maya 0, ours 140
- MASH MASH1 frame 1: 0 points in Maya, 10 in ours
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, MASH1_Offset, time1, polyCube1, ours MASH1_Repro, MASH1, MASH1_Blend, MASH1_Offset, time1, MASH1_Distribute, polyCube1
- selection: Maya [], ours ['MASH1_Blend']

- note: unverified: MASH.api addNode of this node type fails in headless mayapy (the waiter's Attribute Editor template refresh raises; the node is not made): needs a GUI Maya recording

### 3977_mash_inherit: UNVERIFIED

MASH: Inherit node (defaults).

- Maya run status error: file: /usr/autodesk/maya2027/plug-ins/MASH/scripts/AEMASH_WaiterTemplate.mel line 979: No object matches name:
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, polyCube1, ours MASH1_Repro, MASH1, MASH1_Inherit, MASH1_Distribute, polyCube1
- selection: Maya [], ours ['MASH1_Inherit']

- note: unverified: MASH.api addNode of this node type fails in headless mayapy (the waiter's Attribute Editor template refresh raises; the node is not made): needs a GUI Maya recording

### 3978_mash_placer: PASS

MASH: Placer node (defaults, no painted points).


### 3979_mash_points: TODO

MASH: Points node (defaults).

- transforms missing in ours: MASH1_Points
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, MASH1_Distribute, polyCube1, ours MASH1_Repro, MASH1, MASH1_Points, MASH1_Distribute, polyCube1

- note: ls -sl: Maya ['MASH1_PointsShape'], ours ['MASH1_Points']
- note: todo: Points node (point display / particle-like output)

### 3980_mash_flight: TODO

MASH: Flight node (defaults) over frames 1, 5.

- transforms missing in ours: MASH1_Flight
- MASH MASH1 frame 5 position: 10 of 10 points differ
-   point 0: Maya (-0.013, 0.6052, 0.5979), ours (0, 0, 0)
-   point 1: Maya (1.1832, 0.1069, 0.1939), ours (2.2222, 0, 0)
-   point 2: Maya (0.6438, 0.7706, 0.9106), ours (4.4444, 0, 0)
-   point 3: Maya (0.8988, 0.1195, 0.5237), ours (6.6667, 0, 0)
-   point 4: Maya (1.5688, 0.0914, 0.5707), ours (8.8889, 0, 0)
-   point 5: Maya (1.4557, 1.8277, 1.6047), ours (11.1111, 0, 0)
-   point 6: Maya (1.9246, 1.6697, 0.6318), ours (13.3333, 0, 0)
-   point 7: Maya (0.3329, 0.2026, 1.8583), ours (15.5556, 0, 0)
-   ... 2 more
- MASH MASH1 frame 5 rotation: 5 of 10 points differ
-   point 4: Maya (92.7991, -71.1992, -180), ours (0, 0, 0)
-   point 5: Maya (129.3346, -44.0759, -180), ours (0, 0, 0)
-   point 6: Maya (128.2711, -72.7317, -180), ours (0, 0, 0)
-   point 7: Maya (95.9827, -13.1373, -180), ours (0, 0, 0)
-   point 9: Maya (120.0685, -42.5363, -180), ours (0, 0, 0)
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, time1, MASH1_Distribute, polyCube1, ours MASH1_Repro, MASH1, MASH1_Flight, MASH1_Distribute, polyCube1

- note: ls -sl: Maya ['MASH1_FlightShape'], ours ['MASH1_Flight']
- note: todo: Flight node (flocking simulation)

### 3981_mash_trails: TODO

MASH: Trails node (defaults) after a keyed Offset: frames 1, 5, 10.

- transforms missing in ours: MASH1_Trails_Mesh
- mesh MASH1_Trails_MeshShape missing in ours
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, MASH1_Offset, time1, MASH1_Distribute, MASH1_Offset_positionOffsetY, polyCube1, ours MASH1_Repro, MASH1, MASH1_Trails, MASH1_Offset, time1, MASH1_Distribute, MASH1_Offset_positionOffsetY, polyCube1

- note: todo: Trails node (trail curves / meshes)

### 3982_mash_visibility_plain: PASS

MASH: Visibility node without a falloff (defaults).


### 3983_mash_strength_half: PASS

MASH: Strength node (position strength 0.5) after an Offset (Y 4).


### 3984_mash_falloff_inner_invert: PASS

MASH: Offset (Y 5) with a Sphere falloff: inner radius 0, invert on, at x = 10 scale 6.


- note: ls -sl: Maya ['Falloff_MASH1_OffsetShape'], ours ['Falloff_MASH1_Offset']

### 3985_mash_radial_amounts: PASS

MASH: Distribute Radial with Rotate (30, 0, 0) and Scale (1, 1, 1) amounts.


### 3986_mash_grid_amounts: PASS

MASH: Distribute Grid with Rotate (0, 90, 0) amount.


### 3987_mash_delay_offset: PASS

MASH: Delay node (time step 4, offset 2) after a keyed Offset: frames 5, 10.


### 3988_mash_replicator_points: PASS

MASH: Replicator node: 2 replicants, rotate points (0, 15, 0), scale points (0.5, 0, 0).


### 3989_mash_transform_falloff: PASS

MASH: Transform node (position Y 4) with a Sphere falloff at x = 0, scale 8.


- note: ls -sl: Maya ['Falloff_MASH1_TransformShape'], ours ['Falloff_MASH1_Transform']

### 3990_mash_color_falloff: PASS

MASH: Color node (red) with a Sphere falloff at x = 20, scale 9.


- note: ls -sl: Maya ['Falloff_MASH1_ColorShape'], ours ['Falloff_MASH1_Color']

### 3991_mash_orient_velocity: PASS

MASH: Orient node, Velocity mode, after a keyed Offset: frames 2, 6.


### 3992_mash_radial_offset: TODO

MASH: Distribute Radial with radial offset (0, 2, 0).

- MASH1_ReproMeshShape: 64 of 80 vertices differ (max 0.006091 cm)
-   vertex 69: Maya (-9.8319, 3.7203, -0.4939), ours (-9.8316, 3.7202, -0.5)
-   vertex 61: Maya (-10.1409, -2.7693, -0.4939), ours (-10.1406, -2.7692, -0.5)
-   vertex 66: Maya (-10.1403, 2.769, 0.5061), ours (-10.1406, 2.7692, 0.5)
-   vertex 19: Maya (10.1409, 2.7693, 0.4939), ours (10.1406, 2.7691, 0.5)
-   vertex 58: Maya (-9.8313, -3.7202, 0.5061), ours (-9.8316, -3.7202, 0.5)
-   vertex 27: Maya (9.8319, -3.7203, 0.4939), ours (9.8316, -3.7202, 0.5)
-   vertex 28: Maya (10.1403, -2.769, -0.5061), ours (10.1406, -2.7692, -0.5)
-   vertex 18: Maya (9.8319, 3.7203, 0.4939), ours (9.8316, 3.7202, 0.5)
-   ... 56 more
- MASH MASH1 frame 1 position: 8 of 10 points differ
-   point 1: Maya (5.8778, 8.0902, -0.0036), ours (5.8779, 8.0902, 0)
-   point 2: Maya (9.5106, 3.0902, -0.0058), ours (9.5106, 3.0902, 0)
-   point 3: Maya (9.5106, -3.0902, -0.0058), ours (9.5106, -3.0902, 0)
-   point 4: Maya (5.8779, -8.0902, -0.0036), ours (5.8779, -8.0902, 0)
-   point 6: Maya (-5.8778, -8.0902, 0.0036), ours (-5.8779, -8.0902, 0)
-   point 7: Maya (-9.5106, -3.0902, 0.0058), ours (-9.5106, -3.0902, 0)
-   point 8: Maya (-9.5106, 3.0901, 0.0058), ours (-9.5106, 3.0902, 0)
-   point 9: Maya (-5.8779, 8.0901, 0.0036), ours (-5.8779, 8.0902, 0)
- MASH MASH1 frame 1 rotation: 8 of 10 points differ
-   point 1: Maya (-0.0205, -0, -36), ours (0, 0, -36)
-   point 2: Maya (-0.0332, -0, -71.9999), ours (0, 0, -72)
-   point 3: Maya (-0.0332, -0, -107.9999), ours (0, 0, -108)
-   point 4: Maya (-0.0205, -0, -143.9999), ours (0, 0, -144)
-   point 6: Maya (0.0205, -0, 144.0002), ours (0, 0, -216)
-   point 7: Maya (0.0332, -0, 108.0002), ours (0, 0, -252)
-   point 8: Maya (0.0332, 0, 72.0002), ours (0, 0, -288)
-   point 9: Maya (0.0205, 0, 36.0003), ours (0, 0, -324)

- note: todo: Distribute radial offset (a small tilt Maya applies from radialOffset)

### 3993_mash_instancer_two_objects: PASS

MASH: Instancer network of two objects (ID node: object index 0, 1, 0, 1 ...).


### 3994_mash_vertex_wrap: PASS

MASH: Distribute Mesh > Vertex with more points (12) than the cube's 8 vertices.


### 3995_mash_linear_one: PASS

MASH: Distribute Linear with a single point.


### 3996_mash_signal_cos_scale: PASS

MASH: Signal Trigonometry, cosine on X, signal scale 2, step 50: frames 1, 4.


### 3997_mash_maths: UNVERIFIED

MASH: Maths node (defaults).

- Maya run status error: file: /usr/autodesk/maya2027/plug-ins/MASH/scripts/AEMASH_WaiterTemplate.mel line 979: No object matches name:
- MASH1_ReproMeshShape history: Maya MASH1_Repro, MASH1, polyCube1, ours MASH1_Repro, MASH1, MASH1_Maths, MASH1_Distribute, polyCube1
- selection: Maya [], ours ['MASH1_Maths']

- note: unverified: MASH.api addNode of this node type fails in headless mayapy (the waiter's Attribute Editor template refresh raises; the node is not made): needs a GUI Maya recording

### 3998_mash_two_networks: PASS

MASH: Two networks on one cube (MASH1 Linear, MASH2 Grid), second network named by Maya.


### 3999_mash_delete_network: PASS

MASH: Delete a network's waiter: Maya deletes the network's nodes and its Repro mesh.


- note: ls -sl: Maya [], ours ['MASH1_Offset']
