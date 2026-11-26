# Maya parity report

Generated 2026-11-26T22:25:18. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-26T21:56:35).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 4000_ig_create_default | LIMIT | 1 |  |  |
| 4001_ig_create_params | LIMIT | 1 |  |  |
| 4002_ig_create_seed | LIMIT | 4 |  |  |
| 4003_ig_density_rounding | LIMIT | 1 |  |  |
| 4004_ig_sphere | LIMIT | 4 |  |  |
| 4005_ig_no_hair | PASS | 0 |  |  |
| 4006_ig_cvcount10 | LIMIT | 1 |  |  |
| 4007_ig_transformed_mesh | LIMIT | 1 |  |  |
| 4008_ig_two_descriptions | LIMIT | 4 |  |  |
| 4009_ig_query | LIMIT | 1 |  |  |
| 4010_ig_rebuild_cv8 | LIMIT | 1 |  |  |
| 4011_ig_rebuild_global_4 | LIMIT | 1 |  |  |
| 4012_ig_density_scale | LIMIT | 1 |  |  |
| 4013_ig_width | LIMIT | 1 |  |  |
| 4014_ig_delete | PASS | 0 |  |  |
| 4015_ig_base_attrs_baked | LIMIT | 1 |  |  |
| 4016_ig_mod_scale | LIMIT | 1 |  |  |
| 4017_ig_mod_scale_mask | LIMIT | 1 |  |  |
| 4018_ig_mod_scale_mask_scale | LIMIT | 1 |  |  |
| 4019_ig_mod_cut_amount | LIMIT | 1 |  |  |
| 4020_ig_mod_cut_percentage | LIMIT | 1 |  |  |
| 4021_ig_mod_cut_default_percentage | LIMIT | 1 |  |  |
| 4022_ig_mod_cut_no_redistribute | LIMIT | 1 |  |  |
| 4023_ig_mod_cut_min_remain | LIMIT | 1 |  |  |
| 4024_ig_mod_cut_all | LIMIT | 1 |  |  |
| 4025_ig_mod_cut_default | LIMIT | 1 |  |  |
| 4026_ig_mod_displacement | LIMIT | 1 |  |  |
| 4027_ig_mod_displacement_offset_scale | LIMIT | 1 |  |  |
| 4028_ig_mod_displacement_base | TODO | 1 |  |  |
| 4029_ig_mod_noise | LIMIT | 2 |  |  |
| 4030_ig_mod_noise_params | LIMIT | 2 |  |  |
| 4031_ig_mod_noise_muted | LIMIT | 1 |  |  |
| 4032_ig_mod_clump | LIMIT | 1 |  |  |
| 4033_ig_mod_collision | LIMIT | 1 |  |  |
| 4034_ig_mod_linear_wire | LIMIT | 1 |  |  |
| 4035_ig_mod_guide | LIMIT | 1 |  |  |
| 4036_ig_mod_stack | LIMIT | 1 |  |  |
| 4037_ig_mod_scale_muted | LIMIT | 1 |  |  |
| 4038_ig_mod_displacement_sphere | LIMIT | 1 |  |  |
| 4039_ig_to_polygons | LIMIT | 2 |  |  |
| 4040_ig_to_polygons_separate | LIMIT | 5 |  |  |
| 4041_ig_to_polygons_joints | TODO | 9 | unsupported |  |
| 4042_ig_curves_to_splines | TODO | 1 |  |  |
| 4043_ig_curves_to_splines_replace | TODO | 1 |  |  |
| 4044_ig_cache_to_curves | TODO | 11 | unsupported |  |
| 4050_xg_create_spline_random | PASS | 0 |  |  |
| 4051_xg_create_card_uniform | PASS | 0 |  |  |
| 4052_xg_create_sphere | PASS | 0 |  |  |
| 4053_xg_create_archive | PASS | 0 |  |  |
| 4054_xg_set_attr | PASS | 0 |  |  |
| 4055_xg_fx_modules | PASS | 0 |  |  |
| 4056_xg_two_descriptions | PASS | 0 |  |  |
| 4057_xg_export_palette | PASS | 0 |  |  |
| 4058_xg_delete_description | PASS | 0 |  |  |
| 4080_bif_graph_create | UNVERIFIED | 2 |  |  |
| 4081_bif_scatter_points | UNVERIFIED | 5 |  |  |
| 4082_bif_volume_to_mesh | UNVERIFIED | 5 |  |  |
| 4083_boss_ocean | UNVERIFIED | 5 |  |  |

## Details

### 4000_ig_create_default: LIMIT

Generate > Create Interactive Groom Splines with the defaults (density 1 per cm2, length 1, width 1, 5 CVs) on a 10 x 10 plane: 100 splines straight along the normal.

- description1_Shape: 100 of 100 spline roots placed differently (max 10.77 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4001_ig_create_params: LIMIT

Create Interactive Groom Splines: density 0.04, length 2, width 0.1, 5 CVs, seed 1 (4 splines on a 100 cm2 plane).

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4002_ig_create_seed: LIMIT

Create Interactive Groom Splines: density 0.5, seed 7, length 1.5, 6 CVs.

- query out_count: Maya 49, ours 50
- groom_Shape spline count: Maya 49, ours 50
- groom_Shape CVs per spline: Maya 49 x 6 CVs, ours 50 x 6 CVs
- groom_Shape: 49 of 49 spline roots placed differently (max 10.02 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4003_ig_density_rounding: LIMIT

Spline count = world area x density, rounded: 3 x 7 plane at density 0.33 (6.93 -> 7).

- groom_Shape: 7 of 7 spline roots placed differently (max 1.951 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4004_ig_sphere: LIMIT

Create Interactive Groom Splines on a sphere (radius 2, density 2, length 0.5, 4 CVs): splines along the interpolated vertex normals.

- query out_count: Maya 96, ours 99
- groom_Shape spline count: Maya 96, ours 99
- groom_Shape CVs per spline: Maya 96 x 4 CVs, ours 99 x 4 CVs
- groom_Shape: 96 of 96 spline roots placed differently (max 3.129 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4005_ig_no_hair: PASS

xgmCreateSplineDescription without -createDefaultHair: an empty description (0 splines) with its base / scale / sculpt nodes.


### 4006_ig_cvcount10: LIMIT

Create Interactive Groom Splines with 10 CVs and length 3 (one spline: density 0.01 on 100 cm2).

- groom_Shape: 1 of 1 spline roots placed differently (max 5.009 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4007_ig_transformed_mesh: LIMIT

Create Interactive Groom Splines on a moved, rotated (30 X) and scaled (2 X) plane: count from the world area (200 cm2), splines in world space, the description's transform stays at the origin.

- groom_Shape: 8 of 8 spline roots placed differently (max 12.15 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4008_ig_two_descriptions: LIMIT

Two descriptions named "groom": the second becomes groom1 (groom1_base, scale1, sculpt1, hairPhysicalShader2).

- groom1_Shape spline count: Maya 1, ours 2
- groom1_Shape CVs per spline: Maya 1 x 4 CVs, ours 2 x 4 CVs
- groom1_Shape: 1 of 1 spline roots placed differently (max 4.692 cm)
- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4009_ig_query: LIMIT

xgmSplineQuery: -isSplineDescription (description / mesh), -listBoundMeshes, -listSplineDescriptions, -listSelectedSplineDescriptions, -splineCount.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4010_ig_rebuild_cv8: LIMIT

Interactive Groom Editor > Rebuild (xgmRebuildSplineDescription -cvCount 8): every spline resampled to 8 CVs.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4011_ig_rebuild_global_4: LIMIT

xgmRebuildSplineDescription -cvCount 4 -cvMode global (Maya 2027: unitLength "is not supported yet"; fewer than 4 CVs is refused).

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4012_ig_density_scale: LIMIT

Base density scale (xgmSplineBaseDensityScaleChangeCmd -value 2): twice the splines.

- groom_Shape: 8 of 8 spline roots placed differently (max 6.507 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4013_ig_width: LIMIT

Create Interactive Groom Splines -width 0.3 -widthScale 2: the base's initWidth and the shape's width.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4014_ig_delete: PASS

Delete a description: its base / scale / sculpt nodes go, the hair shader stays.


### 4015_ig_base_attrs_baked: LIMIT

setAttr of the base's initLength / cvCount / generatorSeed after creation: the splines are baked at creation and don't change.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4016_ig_mod_scale: LIMIT

Scale modifier (the default stack's scale node) scale 0.5: half-length splines.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4017_ig_mod_scale_mask: LIMIT

Scale modifier mask 0.5 (scale 1).

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4018_ig_mod_scale_mask_scale: LIMIT

Scale modifier mask 0.5, scale 0.5.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4019_ig_mod_cut_amount: LIMIT

Cut modifier (xgmModifierCut, Amount mode) amount 0.5: 0.5 cm off every tip, CVs redistributed.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4020_ig_mod_cut_percentage: LIMIT

Cut modifier Percentage mode, 50 %.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4021_ig_mod_cut_default_percentage: LIMIT

Cut modifier Percentage mode with the default 10 %.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4022_ig_mod_cut_no_redistribute: LIMIT

Cut modifier amount 0.5 with Redistribute CVs off: CVs past the cut sit on the cut point.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4023_ig_mod_cut_min_remain: LIMIT

Cut modifier amount 1.9 with Min Remain Length 0.5.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4024_ig_mod_cut_all: LIMIT

Cut modifier amount 3 on 2 cm splines: zero-length splines at the roots.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4025_ig_mod_cut_default: LIMIT

Cut modifier with its defaults (Amount mode, amount 0): no change.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4026_ig_mod_displacement: LIMIT

Displacement modifier displacement 1: splines moved 1 cm along the surface normal.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4027_ig_mod_displacement_offset_scale: LIMIT

Displacement modifier displacement 0.25, offset 0.5, scale 2.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.944 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4028_ig_mod_displacement_base: TODO

Displacement modifier base 1.

- groom_Shape: 4 of 4 spline roots placed differently (max 6.745 cm)

- note: todo: Displacement base: Maya moves the roots by (-1, -2, -1) on a +Y plane; rule not identified

### 4029_ig_mod_noise: LIMIT

Noise modifier with its defaults (frequency 1, magnitude 1).

- groom_Shape: 4 of 4 spline lengths differ (Maya 2.0441, ours 2.0185)
- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared; XGen's own noise function (the kit's Noise modifier uses Blender's noise: different offsets per CV)

### 4030_ig_mod_noise_params: LIMIT

Noise modifier frequency 2, magnitude 0.3, correlation 0.5.

- groom_Shape: 4 of 4 spline lengths differ (Maya 1.9448, ours 1.9906)
- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared; XGen's own noise function (the kit's Noise modifier uses Blender's noise: different offsets per CV)

### 4031_ig_mod_noise_muted: LIMIT

Noise modifier muted: no change.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4032_ig_mod_clump: LIMIT

Clump modifier with its defaults (no clump map generated headless: no change).

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4033_ig_mod_collision: LIMIT

Collision modifier with no collider: no change.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4034_ig_mod_linear_wire: LIMIT

Linear Wire modifier with no wires: no change.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4035_ig_mod_guide: LIMIT

Guide modifier with no guides: no change.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4036_ig_mod_stack: LIMIT

Cut (amount 0.5) then Scale 0.5 on top of the default stack: order matters (2 -> 1.5 -> 0.75).

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4037_ig_mod_scale_muted: LIMIT

The stack's scale node at 0.5, muted: no change.

- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4038_ig_mod_displacement_sphere: LIMIT

Displacement 0.5 on a sphere groom: along each root's normal.

- groom_Shape: 25 of 25 spline roots placed differently (max 4.611 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared

### 4039_ig_to_polygons: LIMIT

Generate > Convert Interactive Groom to Polygons (xgmSplineGeometryConvert, no joints): one combined card mesh, 2 vertices per CV.

- polySurfaceShape1 bounding box: Maya (-2.7648, -7.79e-16, -3.0045, 2.7215, 2, 3.5388), ours (-4.2372, -2.345e-07, -4.4629, 4.7246, 2, 3.106)
- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared; card orientation faces the current view's camera (none headless)

### 4040_ig_to_polygons_separate: LIMIT

Convert Interactive Groom to Polygons with Combine Mesh off: one card mesh per spline.

- polySurfaceShape1 bounding box: Maya (2.6718, -3.424e-16, 1.4986, 2.7215, 2, 1.5854), ours (-4.2372, -2.345e-07, 3.006, -4.2372, 2, 3.106)
- polySurfaceShape2 bounding box: Maya (-2.6585, 3.749e-16, -1.7307, -2.6044, 2, -1.6465), ours (4.7246, -2.116e-07, 2.7025, 4.7246, 2, 2.8025)
- polySurfaceShape3 bounding box: Maya (-2.7648, -7.79e-16, 3.4775, -2.6858, 2, 3.5388), ours (-1.0564, 3.294e-07, -4.4629, -1.0564, 2, -4.3629)
- polySurfaceShape4 bounding box: Maya (1.5471, 6.619e-16, -3.0045, 1.6353, 2, -2.9574), ours (-1.3427, -1.671e-07, 2.1138, -1.3427, 2, 2.2138)
- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)

- note: known limit: root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared; card orientation faces the current view's camera (none headless)

### 4041_ig_to_polygons_joints: TODO

Convert Interactive Groom to Polygons with its defaults: card mesh plus guide / strip joints bound to it.

- unsupported: xgmSplineGeometryConvert: createGuideJoints / createStripJoints
- query out_count: Maya 4, ours not reached
- query out_desc: Maya '|groom|groom_Shape', ours not reached
- query out_joints: Maya 20, ours not reached
- query out_skins: Maya (), ours not reached
- transforms missing in ours: groom_convert, joint1, joint2, joint3, joint4, joint5, joint6, joint7, joint8, joint9, joint10, joint11, joint12, joint13, joint14, joint15, joint16, joint17, joint18, joint19, joint20, polySurface1
- mesh polySurfaceShape1 missing in ours
- groom_Shape: 4 of 4 spline roots placed differently (max 5.923 cm)
- selection: Maya [], ours ['groom']

- note: todo: the joints and skin binding of Convert to Polygons

### 4042_ig_curves_to_splines: TODO

Interactive Groom Editor > Curve to Spline modifier (xgmCurveToSpline) fed by a cubic and a linear NURBS curve: the description's splines become the curves.

- groom_Shape: 1 of 2 spline roots placed differently (max 0.004773 cm)

- note: todo: root snapping of Curve to Spline (Maya moves a root 0.0034 cm towards the plane's centre)

### 4043_ig_curves_to_splines_replace: TODO

Curve to Spline on a description that already has splines: the curves replace them; alignToNormal off.

- groom_Shape: 1 of 2 spline roots placed differently (max 0.03601 cm)

- note: todo: root snapping of Curve to Spline

### 4044_ig_cache_to_curves: TODO

Generate > Cache > Export Cache (xgmSplineCache -export, Alembic) read back with AbcImport: the splines as NURBS curves (splines-to-curves export).

- unsupported: xgmSplineCache
- query out_curves: Maya 4, ours not reached
- transforms missing in ours: SplineGrp0
- groom shape: Maya None, ours 'groom_Shape'
- groom shape_type: Maya None, ours 'xgmSplineDescription'
- NURBS SplineGrp0 (SplineGrp0) missing in ours
- NURBS SplineGrp1 (SplineGrp0) missing in ours
- NURBS SplineGrp2 (SplineGrp0) missing in ours
- NURBS SplineGrp3 (SplineGrp0) missing in ours
- groom descriptions only in ours: groom_Shape
- selection: Maya [], ours ['groom']

- note: todo: xgmSplineCache -export / AbcImport of the spline groups

### 4050_xg_create_spline_random: PASS

Generate > Create Description: Splines, Random placement, Placing and shaping guides (xgenm.createDescription collection1 / description1 / Spline / Random / Renderman / Guides).


### 4051_xg_create_card_uniform: PASS

Create Description: Cards, Uniform placement.


### 4052_xg_create_sphere: PASS

Create Description: Spheres, Random placement.


### 4053_xg_create_archive: PASS

Create Description: Archives, Uniform placement.


### 4054_xg_set_attr: PASS

XGen Editor: Primitive length 2.5, Generator density 5 (xgenm.setAttr / getAttr).


### 4055_xg_fx_modules: PASS

XGen Editor > Modifiers: add Noise, Clumping, Cut and Coil modules (xgenm.addFXModule).


### 4056_xg_two_descriptions: PASS

Two descriptions in one collection (spline + card).


### 4057_xg_export_palette: PASS

Generate > Export Collections (xgenm.exportPalette): the .xgen file's sections and attributes (header, dates and paths left out).


### 4058_xg_delete_description: PASS

XGen Editor > Delete Description (xgenm.deleteDescription): the collection stays.


### 4080_bif_graph_create: UNVERIFIED

Create > Bifrost Graph: an empty bifrostGraphShape under bifrostGraph1.

- error in ours: RuntimeError: createNode: the kit can't make a 'bifrostGraphShape' node
- Maya run status error: RuntimeError: Plug-in, "bifrostGraph", was not found on MAYA_PLUG_IN_PATH.

- note: unverified: Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed

### 4081_bif_scatter_points: UNVERIFIED

Bifrost Graph: scatter_points on a mesh with a fixed seed (point count).

- error in ours: RuntimeError: createNode: the kit can't make a 'bifrostGraphShape' node
- Maya run status error: RuntimeError: Plug-in, "bifrostGraph", was not found on MAYA_PLUG_IN_PATH.
- transforms only in ours: pPlane1
- mesh pPlaneShape1 only in ours
- selection: Maya [], ours ['pPlane1']

- note: unverified: Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed

### 4082_bif_volume_to_mesh: UNVERIFIED

Bifrost Graph: mesh_to_volume then volume_to_mesh of a cube.

- error in ours: RuntimeError: createNode: the kit can't make a 'bifrostGraphShape' node
- Maya run status error: RuntimeError: Plug-in, "bifrostGraph", was not found on MAYA_PLUG_IN_PATH.
- transforms only in ours: pCube1
- mesh pCubeShape1 only in ours
- selection: Maya [], ours ['pCube1']

- note: unverified: Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed

### 4083_boss_ocean: UNVERIFIED

Bifrost > Boss > Create Boss Ocean (BOSS spectral wave on a plane).

- error in ours: RuntimeError: createNode: the kit can't make a 'BossSpectralWave' node
- Maya run status error: RuntimeError: Plug-in, "Boss", was not found on MAYA_PLUG_IN_PATH.
- transforms only in ours: pPlane1
- mesh pPlaneShape1 only in ours
- selection: Maya [], ours ['pPlane1']

- note: unverified: Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed
