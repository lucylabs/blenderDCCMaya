# Batch 4 parity summary (scenarios 400-479)

Generated 2026-11-24. Maya 2027.3 goldens recorded with mayapy (public maya.cmds only). Blender: `run_blender.py -j 8 -k _wf_,_mn_` (adapters on; a `--no-adapters` run was done first). Full per-scenario diff: `report_batch4_detail.md` (`compare.py -k _wf_,_mn_ --report report_batch4_detail.md`).

**Result: 15 / 70 PASS.** About 21 more FAILs have the right geometry and differ only in history lists, vertex/face/edge ids or face start corners (407 409 412 413 414 421 425 427 429 441 442 443 450 452 454 455 456 457 460 462 463).

| Area | Scenarios | PASS |
|---|---|---|
| A. Workflow chains (`4xx_wf_*`) | 400-429 (30) | 404 bouncing ball, 415 rock, 418 retime, 420 turntable, 424 bend bake (5) |
| B. Menu items with options (`4xx_mn_*`) | 440-479 (40) | 446 harden, 448 conform, 449 reverse, 451 merge -am, 459 extrude divisions, 461 bridge blend curve, 465 smooth keepBorder off, 474/475/476 bake variants (10) |

## Top 10 differences
1. **Extrude localTranslateZ is multiplied by object scale** (400 table): legs extruded 2.5 on a cube scaled 0.3 in Y are 0.75 long in ours and 2.5 in Maya (bbox min Y 2.1 vs 0.35).
2. **Aim constraint on a camera** (405): rotateX is -107.29 in ours and -17.29 in Maya. That is 90 degrees off: aimVector (0,0,-1) is not mapped to Blender's camera axis. centerOfInterest is 16.83 in ours and 5 in Maya.
3. **pointConstraint -offset and orientConstraint -offset are ignored** (411): boxB is at (1.56, 0, 0) in ours and (1.56, 1, -2) in Maya; boxC's rx is 0 in ours and 10 in Maya.
4. **IK handles** (403, 417, 422): ours is a `transform` plus an `ikHandle1Pole` object, with no effector. poleVectorConstraint makes no constraint node. A single-chain (SC) leg skin deforms up to 0.41 cm differently.
5. **Instance to Object** (466): `object.duplicates_make_real` leaves the mesh shared. A later edit to the original moves the converted copy (vtx[0] y is +0.5 in ours, -0.5 in Maya), and the shape still has 2 parents.
6. **Soften/Harden at an angle of exactly 30** (447): on a 12-sided cylinder, whose edges are exactly 30 degrees, Maya makes the edges hard and ours makes them smooth (the boundary test is inclusive in one and exclusive in the other).
7. **Smooth Mesh Preview to Polygons** (467): same counts, but the shape is smaller (±0.420 in ours vs ±0.439 in Maya). Note that Maya's polySmooth dv=2 (463) does match ours.
8. **Merge with threshold 0** (453): ours removes one of the two coincident internal faces (11 faces, Maya 12).
9. **Triangulate of an n-gon** (479): Maya fans from the first vertex; ours uses a different triangulation (different topology).
10. **Rigging attributes** (410, 469, 419, 477): these runs stop with an error:
   - `setKeyframe face_bs.smile`: the blendShape weight alias cannot be found.
   - `setAttr skinCluster1.normalizeWeights`: no skinCluster node attributes.
   - setAttr on a driven-key attribute is refused (Maya allows it while setting up driven keys).
   - `bakeResults` cannot find joints (`joint1`).

## Missing shim commands and flags (scenario unsupported or error)
- **Commands:** `polyMirrorFace`, `pointPosition`, `displaySmoothness`, `polyEditEdgeFlow`, `polyClean`, `polyRemesh`, `polyRetopo`, `wire`, `sculpt`, `createDisplayLayer` (adapter exists).
- **MEL:** `CreateWrap`, `ConvertInstanceToObject`, `performSmoothMeshPreviewToPolygon`.
- **Flags:**
  - `polyExtrudeFacet -inputCurve`
  - `polySmooth -method 1` (linear)
  - `skinPercent -pruneWeights`
  - `copySkinWeights -mirrorMode`
  - `polyEvaluate -uvShell`
  - `polyPlanarProjection -projectionHorizontalSweep`
  - lattice point components `ffd1Lattice.pt[i][j][k]`
  - `xform -q` on components (faces and vertices)
- **Other:** the cluster handle has no `clusterHandle` shape.

## Adapters added (end of blender_adapters.py, "batch 4" section)
- `pointPosition`: the evaluated mesh's vertex, in Maya axes and units.
- `polyMirrorFace`: allset.mirror. Maya's behaviour was checked in mayapy:
  - axisDirection 1 puts the copy on the - side, and cutMesh keeps the + side.
  - mirrorAxis 0 and 2 both put the plane at mirrorPosition; 1 uses the pivot.
  - This also fixes 53_mirror_half, which is now down to edge ids and history.
- `displaySmoothness` -> allset.smooth_preview
- `polyEditEdgeFlow` -> allset.edge_flow
- `mel:ConvertInstanceToObject` and `mel:performSmoothMeshPreviewToPolygon` -> the kit's menu items

## Notes
- 440 polyClean: the cleanup did nothing in Maya either (before = after), so this run only compares counts.
- 444/445 remesh/retopo: counts and bounding box only (`skip points`).
- Other agents run run_blender.py on the shared `out/` at the same time. Once, a concurrent `--no-adapters` run overwrote one of my outputs. Re-run and compare straight away.

## File round trip (lead request): `run_blender -k _io_`, `mayapy run_maya.py --reimport -k _io_`, `compare.py -k _io_ --report report_io_reimport.md`
**All `_io_` rows: 75 / 94 PASS. `@re-` rows (Maya imports the kit's exports): 18 / 30 PASS.**

The `@re-` rows that FAIL:
- **301 hierarchy re-fbx / re-abc:** innerGrp translate and pivots are wrong; the shim row 301 has the same 29 differences.
- **303 bevel re-fbx / re-obj:** vertex and face order, and normals on 30 of 38 faces. In ours, corner normals are averaged.
- **305 extrude re-fbx / re-obj:** 16 vertices vs Maya's 17 (one shared vertex merged).
- **306 rotate orders re-abc:** rotateOrder is lost (written as xyz with the angles converted).
- **310 tangent angles re-fbx:** weighted tangents differ on 11 frames.
- **311 skin re-fbx:** baked every frame from 1 to 200 (this file came from the FBX round trip, because the shim run did not complete).
- **313 / 320 camera re-fbx:** focusDistance is 5000 in ours and 5 in Maya. In 320, the keys also come back fixed rather than auto (22 frames differ).
- **315 materials re-obj:** face ids differ.
