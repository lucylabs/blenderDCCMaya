# Maya parity report

Generated 2026-11-25T07:04:41. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-25T06:34:16).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 2200_fi_create_reference | LIMIT | 2 |  |  |
| 2201_ref_unload | PASS | 0 |  |  |
| 2202_ref_reload | LIMIT | 2 |  |  |
| 2203_ref_remove | PASS | 0 |  |  |
| 2204_ref_import_objects | PASS | 0 |  |  |
| 2205_ref_duplicate | LIMIT | 4 |  |  |
| 2206_ref_replace | LIMIT | 3 |  |  |
| 2207_ref_lock | LIMIT | 2 |  |  |
| 2208_ref_unlock | LIMIT | 2 |  |  |
| 2209_ref_select_file_contents | LIMIT | 2 |  |  |
| 2210_ref_clean_up | LIMIT | 2 |  |  |
| 2211_ref_list_edits | LIMIT | 2 |  |  |
| 2212_ref_unload_related | PASS | 0 |  |  |
| 2213_ref_load_related | LIMIT | 2 |  |  |
| 2214_fi_export_all_import | PASS | 0 |  |  |
| 2215_fi_export_selection | PASS | 0 |  |  |
| 2216_fi_import_namespace | PASS | 0 |  |  |
| 2218_cr_create_asset | PASS | 0 |  |  |
| 2219_cr_create_asset_transform | PASS | 0 |  |  |
| 2220_mo_add_to_asset | PASS | 0 |  |  |
| 2221_mo_remove_from_asset | PASS | 0 |  |  |
| 2222_mo_publish_attributes | PASS | 0 |  |  |
| 2223_mo_unpublish_attributes | PASS | 0 |  |  |
| 2224_mo_select_asset_contents | PASS | 0 |  |  |
| 2225_ed_delete_all_assets | PASS | 0 |  |  |
| 2226_ed_delete_selected_assets | PASS | 0 |  |  |
| 2227_mo_set_current_asset_none | PASS | 0 |  |  |
| 2228_dp_poly_hard_edges | PASS | 0 |  |  |
| 2229_dp_poly_face_triangles | PASS | 0 |  |  |
| 2230_dp_poly_non_planar_faces | PASS | 0 |  |  |
| 2231_dp_poly_uv_size | PASS | 0 |  |  |
| 2232_dp_poly_uv_ids | PASS | 0 |  |  |
| 2233_dp_nurbs_custom_smoothness | PASS | 0 |  |  |
| 2234_dp_nurbs_custom | PASS | 0 |  |  |
| 2235_dp_nurbs_normals | PASS | 0 |  |  |
| 2236_dp_nurbs_patch_centers | PASS | 0 |  |  |
| 2237_dp_joint_size | PASS | 0 |  |  |
| 2239_dp_highlight_affected | PASS | 0 |  |  |
| 2240_dp_objdisplay_no_geometry | PASS | 0 |  |  |
| 2241_dp_objdisplay_geometry | PASS | 0 |  |  |
| 2242_dp_objdisplay_ignorehardwareshader | PASS | 0 |  |  |
| 2243_dp_objdisplay_usehardwareshader | PASS | 0 |  |  |
| 2245_dp_hide_sculptobjects | UNVERIFIED | 2 | unsupported |  |
| 2246_dp_show_sculptobjects | UNVERIFIED | 2 | unsupported |  |
| 2247_dp_hide_wrapinfluences | UNVERIFIED | 2 | adapter |  |
| 2248_dp_show_wrapinfluences | UNVERIFIED | 2 | adapter |  |
| 2249_dp_hide_smoothskininfluences | UNVERIFIED | 2 | unsupported |  |
| 2250_dp_show_smoothskininfluences | UNVERIFIED | 2 | unsupported |  |
| 2251_dp_hide_textureplacements | UNVERIFIED | 2 | unsupported |  |
| 2252_dp_show_textureplacements | UNVERIFIED | 2 | unsupported |  |
| 2253_dp_hide_planes | UNVERIFIED | 4 | unsupported |  |
| 2254_dp_show_planes | UNVERIFIED | 4 | unsupported |  |
| 2255_dp_hide_controllers | UNVERIFIED | 2 | unsupported |  |
| 2256_dp_show_controllers | UNVERIFIED | 2 | unsupported |  |
| 2257_ge_remove_key_before | PASS | 0 |  |  |
| 2258_ge_remove_key_after | PASS | 0 |  |  |
| 2259_ge_remove_key_outside | PASS | 0 |  |  |
| 2260_ge_remove_key_unsnapped | FAIL | 1 |  |  |
| 2261_ge_mute_key | PASS | 0 |  |  |
| 2262_ge_unmute_key | PASS | 0 |  |  |
| 2263_pb_select_next_key | UNVERIFIED | 15 | unsupported |  |
| 2264_pb_select_previous_key | UNVERIFIED | 15 | unsupported |  |
| 2265_pb_stepped_preview | PASS | 0 |  |  |
| 2268_hs_singleshadingswitch | PASS | 0 |  |  |
| 2269_hs_doubleshadingswitch | PASS | 0 |  |  |
| 2270_hs_tripleshadingswitch | PASS | 0 |  |  |
| 2271_hs_quadshadingswitch | PASS | 0 |  |  |
| 2272_hs_opticalfx | PASS | 0 |  |  |
| 2273_hs_renderpass | PASS | 0 |  |  |
| 2274_hs_rendertarget | PASS | 0 |  |  |
| 2275_hs_timefunction | PASS | 0 |  |  |
| 2276_hs_colorprofile | PASS | 0 |  |  |
| 2277_hs_delete_all_textures | PASS | 0 |  |  |
| 2278_hs_delete_all_lights | PASS | 0 |  |  |
| 2279_hs_delete_all_cameras | FAIL | 1 |  |  |
| 2280_hs_select_all_textures | PASS | 0 |  |  |
| 2281_hs_select_all_lights | PASS | 0 |  |  |
| 2282_hs_select_all_cameras | PASS | 0 |  |  |
| 2283_hs_select_all_materials | FAIL | 3 |  |  |
| 2284_sh_add_inbetween | PASS | 0 |  |  |
| 2285_sh_export_import_shapes | FAIL | 8 | unsupported |  |
| 2286_tx_select_texture_reference | PASS | 0 |  |  |
| 2287_tx_delete_texture_reference | PASS | 0 |  |  |
| 2289_ov14_dup_rename_children | FAIL | 6 |  |  |
| 2290_ov14_dup_instance | PASS | 0 |  |  |
| 2291_ov14_dup_upstream_keys | PASS | 0 |  |  |
| 2292_ov14_dup_child_rr | PASS | 0 |  |  |
| 2293_ov14_dup_three_copies | PASS | 0 |  |  |
| 2294_ov14_group_relative | PASS | 0 |  |  |
| 2295_ov14_group_parent_named | PASS | 0 |  |  |
| 2296_ov14_group_two_world_center | PASS | 0 |  |  |
| 2297_ov14_parent_absolute_rotated | PASS | 0 |  |  |
| 2298_ov14_parent_relative_rotated | PASS | 0 |  |  |
| 2299_ov14_unparent_relative | PASS | 0 |  |  |
| 2300_ov14_freeze_rotate_parent | FAIL | 5 |  |  |
| 2301_ov14_freeze_translate_scale | PASS | 0 |  |  |
| 2302_ov14_freeze_preserve_normals | PASS | 0 |  |  |
| 2303_ov14_reset_translate_only | PASS | 0 |  |  |
| 2304_ov14_reset_child_group | PASS | 0 |  |  |
| 2305_ov14_center_pivot_multi | PASS | 0 |  |  |
| 2306_ov14_center_pivot_curve | PASS | 0 |  |  |
| 2307_ov14_center_pivot_rotated | FAIL | 12 |  |  |
| 2308_ov14_match_all_child | FAIL | 16 |  |  |
| 2309_ov14_match_two_targets | PASS | 0 |  |  |
| 2310_ov14_add_attr_nonkeyable_cb | PASS | 0 |  |  |
| 2311_ov14_add_attr_nice_soft | PASS | 0 |  |  |
| 2312_ov14_add_attr_color | PASS | 0 |  |  |
| 2313_ov14_add_attr_shape | FAIL | 1 |  |  |
| 2314_ov14_search_replace_selected | PASS | 0 | adapter |  |
| 2315_ov14_search_replace_hierarchy | PASS | 0 | adapter |  |
| 2316_le_create_empty_layer | PASS | 0 |  |  |
| 2317_le_add_selected | PASS | 0 |  |  |
| 2318_le_remove_selected | PASS | 0 |  |  |
| 2319_le_select_objects | FAIL | 1 |  |  |
| 2320_le_delete_layer | PASS | 0 |  |  |
| 2321_le_layer_color | PASS | 0 |  |  |
| 2322_le_layer_reference | PASS | 0 |  |  |
| 2323_al_lock | PASS | 0 |  |  |
| 2324_al_solo | PASS | 0 |  |  |
| 2325_al_add_selected | PASS | 0 |  |  |
| 2326_al_remove_selected | PASS | 0 |  |  |
| 2327_al_create_empty | PASS | 0 |  |  |
| 2328_cb_lock_selected | PASS | 0 |  |  |
| 2329_cb_hide_selected | PASS | 0 |  |  |
| 2330_cb_make_nonkeyable | PASS | 0 |  |  |
| 2331_cb_break_connections | PASS | 0 |  |  |
| 2332_cb_mute_selected | PASS | 0 |  |  |
| 2333_rs_resolution_hd720 | PASS | 0 |  |  |
| 2334_rs_frame_range | PASS | 0 |  |  |
| 2335_rs_image_format_png | PASS | 0 |  |  |
| 2336_rl_create_from_selected | PASS | 0 |  |  |
| 2337_rl_remove_members | PASS | 0 |  |  |
| 2338_dp_hud_animation_details | UNVERIFIED | 3 | unsupported |  |
| 2339_dp_hud_caps_lock | UNVERIFIED | 3 | unsupported |  |
| 2340_dp_hud_evaluation | UNVERIFIED | 3 | unsupported |  |
| 2341_dp_hud_hik_details | UNVERIFIED | 3 | unsupported |  |
| 2342_dp_hud_material_loading_details | UNVERIFIED | 3 | unsupported |  |
| 2343_dp_hud_particle_count | UNVERIFIED | 3 | unsupported |  |
| 2344_dp_hud_symmetry | UNVERIFIED | 3 | unsupported |  |
| 2345_dp_hud_viewport_renderer | UNVERIFIED | 3 | unsupported |  |
| 2346_dp_hud_origin_axis | PASS | 0 |  |  |
| 2347_dp_hide_fluids | UNVERIFIED | 2 | unsupported |  |
| 2348_dp_show_fluids | UNVERIFIED | 2 | unsupported |  |
| 2349_dp_hide_follicles | UNVERIFIED | 2 | unsupported |  |
| 2350_dp_show_follicles | UNVERIFIED | 2 | unsupported |  |
| 2353_ky_enable_ik_solver | FAIL | 8 |  |  |
| 2354_hs_sampler | PASS | 0 |  |  |
| 2355_hs_projection | PASS | 0 |  |  |
| 2356_hs_stencil | PASS | 0 |  |  |
| 2357_ge_add_inbetween | PASS | 0 |  |  |
| 2358_ge_remove_inbetween | PASS | 0 |  |  |
| 2359_uv_convert_to_edge_loop | PASS | 0 | adapter |  |
| 2360_uv_convert_to_edge_ring | PASS | 0 | adapter |  |
| 2361_uv_convert_connected_faces | PASS | 0 |  |  |
| 2362_tx_create_pose | PASS | 0 |  |  |

## Details

### 2200_fi_create_reference: LIMIT

File > Create Reference (file -reference -namespace prop) of a saved scene: namespaced nodes, reference node.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2201_ref_unload: PASS

Reference Editor > Reference > Unload Reference (file -unloadReference): the referenced nodes go.


### 2202_ref_reload: LIMIT

Reference Editor > Reference > Reload Reference (file -loadReference) after unloading, an edit made before kept.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2203_ref_remove: PASS

Reference Editor > Reference > Remove Reference (file -removeReference): nodes and namespace go.


### 2204_ref_import_objects: PASS

Reference Editor > File > Import Objects from Reference (file -importReference): the nodes become local.


### 2205_ref_duplicate: LIMIT

Reference Editor > Reference > Duplicate Reference (the same file referenced again): namespace prop1, propRN1.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1
- prop1:ballShape history: Maya prop1:polySphere1, ours polySphere1
- prop1:boxShape history: Maya prop1:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2206_ref_replace: LIMIT

Reference Editor > Reference > Replace Reference (file -loadReference rn <other file>): the edit applied again.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1
- prop:coneShape history: Maya prop:polyCone1, ours polyCone1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2207_ref_lock: LIMIT

Reference Editor > Reference > Lock Reference (unload, reference node .locked on, load): setAttr then fails.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2208_ref_unlock: LIMIT

Reference Editor > Reference > Unlock Reference (unload, .locked off, load) of a locked reference: setAttr works.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2209_ref_select_file_contents: LIMIT

Reference Editor > File > Select File Contents (select referenceQuery -nodes): the referenced transforms.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2210_ref_clean_up: LIMIT

Reference Editor > File > Clean Up Reference (file -cleanReference on the unloaded reference): the edit goes.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2211_ref_list_edits: LIMIT

Reference Editor > File > List Reference Edits (referenceQuery -editNodes / -editAttrs, setAttr edits).

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2212_ref_unload_related: PASS

Reference Editor > Reference > Unload Related References (the reference of the selected object).


### 2213_ref_load_related: LIMIT

Reference Editor > Reference > Load Related References after unloading: the nodes are back.

- prop:ballShape history: Maya prop:polySphere1, ours polySphere1
- prop:boxShape history: Maya prop:polyCube1, ours polyCube1

- note: known limit: the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's name (polyCube1), Maya's is prop:polyCube1

### 2214_fi_export_all_import: PASS

File > Export All (file -exportAll mayaAscii), then File > Import (file -import) into a new scene with a cone.


### 2215_fi_export_selection: PASS

File > Export Selection (file -exportSelected mayaAscii) of the sphere, imported into a new scene.


### 2216_fi_import_namespace: PASS

File > Import (file -import -namespace imp) of an exported cube next to a cube of the same name.


### 2218_cr_create_asset: PASS

Create > Asset > Create Asset (container -addNode, the selected objects).


### 2219_cr_create_asset_transform: PASS

Create > Asset > Create Asset with Transform (container -type dagContainer -addNode).


### 2220_mo_add_to_asset: PASS

Modify > Asset > Add to Asset (container -edit -addNode) of the sphere.


### 2221_mo_remove_from_asset: PASS

Modify > Asset > Remove from Asset (container -edit -removeNode) of the cube.


### 2222_mo_publish_attributes: PASS

Modify > Asset > Publish Attributes (container -publishAndBind box.translateX boxTx).


### 2223_mo_unpublish_attributes: PASS

Modify > Asset > Unpublish Attributes (container -unbindAndUnpublish) of a published attribute.


### 2224_mo_select_asset_contents: PASS

Modify > Asset > Select Asset Contents (select the asset's members).


### 2225_ed_delete_all_assets: PASS

Edit > Delete All by Type > Assets (DeleteAllContainers): the assets go, their members stay.


### 2226_ed_delete_selected_assets: PASS

Edit > Delete by Type > Assets (DeleteSelectedContainers) of one selected asset.


### 2227_mo_set_current_asset_none: PASS

Modify > Asset > Advanced Assets > Set Current Asset > None (container -edit -current 0).


### 2228_dp_poly_hard_edges: PASS

Display > Polygons > Hard Edges (polyOptions -hardEdge) on a selected cube: the mesh display attributes.


### 2229_dp_poly_face_triangles: PASS

Display > Polygons > Face Triangles (polyOptions -displayTriangle) on a selected cube: the mesh display attributes.


### 2230_dp_poly_non_planar_faces: PASS

Display > Polygons > Non-planar Faces (polyOptions -displayWarp) on a selected cube: the mesh display attributes.


### 2231_dp_poly_uv_size: PASS

Display > Polygons > UV Size (polyOptions -sizeUV 6) on a selected cube.


### 2232_dp_poly_uv_ids: PASS

Display > Polygons > Component IDs > UVs (polyOptions -displayItemNumbers 0 0 0 1) on a selected cube.


### 2233_dp_nurbs_custom_smoothness: PASS

Display > NURBS > Custom Smoothness (CustomNURBSSmoothness, defaults) on a selected NURBS sphere.


### 2234_dp_nurbs_custom: PASS

Display > NURBS > Custom (displaySmoothness -divisionsU 2 -divisionsV 2 -pointsWire 8 -pointsShaded 2).


### 2235_dp_nurbs_normals: PASS

Display > NURBS > Normals (Shaded Mode) (toggle -normal -state on) on a selected NURBS sphere.


### 2236_dp_nurbs_patch_centers: PASS

Display > NURBS > Patch Centers (toggle -surfaceFace -state on) on a selected NURBS sphere.


### 2237_dp_joint_size: PASS

Display > Animation > IK/FK Joint Size (jointDisplayScale 2.5).


### 2239_dp_highlight_affected: PASS

Display > Animation > Highlight Affected (displayPref -displayAffected off, then on).


### 2240_dp_objdisplay_no_geometry: PASS

Display > Object Display > No Geometry (toggle -state off -geometry) on a selected cube.


### 2241_dp_objdisplay_geometry: PASS

Display > Object Display > Geometry (toggle -state on -geometry) on a selected cube.


### 2242_dp_objdisplay_ignorehardwareshader: PASS

Display > Object Display > Ignore Hardware Shader (the shape's ignoreHwShader 1) on a cube.


### 2243_dp_objdisplay_usehardwareshader: PASS

Display > Object Display > Use Hardware Shader (the shape's ignoreHwShader 0) on a cube.


### 2245_dp_hide_sculptobjects: UNVERIFIED

Display > Hide > Hide Deformers/Sculpt Objects (HideSculptObjects): the visibility of those objects.

- unsupported: mel HideSculptObjects
- query out_v: Maya (True, True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2246_dp_show_sculptobjects: UNVERIFIED

Display > Show > Show Deformers/Sculpt Objects (ShowSculptObjects): the visibility of those objects.

- unsupported: mel HideSculptObjects
- query out_v: Maya (True, True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2247_dp_hide_wrapinfluences: UNVERIFIED

Display > Hide > Hide Deformers/Wrap Influences (HideWrapInfluences): the visibility of those objects.

- unsupported: mel HideWrapInfluences
- query out_v: Maya (True), ours not reached

- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)
- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2248_dp_show_wrapinfluences: UNVERIFIED

Display > Show > Show Deformers/Wrap Influences (ShowWrapInfluences): the visibility of those objects.

- unsupported: mel HideWrapInfluences
- query out_v: Maya (True), ours not reached

- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)
- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2249_dp_hide_smoothskininfluences: UNVERIFIED

Display > Hide > Hide Deformers/Smooth Skin Influences (HideSmoothSkinInfluences): the visibility of those objects.

- unsupported: mel HideSmoothSkinInfluences
- query out_v: Maya (True, True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2250_dp_show_smoothskininfluences: UNVERIFIED

Display > Show > Show Deformers/Smooth Skin Influences (ShowSmoothSkinInfluences): the visibility of those objects.

- unsupported: mel HideSmoothSkinInfluences
- query out_v: Maya (True, True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2251_dp_hide_textureplacements: UNVERIFIED

Display > Hide > Texture Placements (HideTexturePlacements): the visibility of those objects.

- unsupported: mel HideTexturePlacements
- query out_v: Maya (True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2252_dp_show_textureplacements: UNVERIFIED

Display > Show > Texture Placements (ShowTexturePlacements): the visibility of those objects.

- unsupported: mel HideTexturePlacements
- query out_v: Maya (True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2253_dp_hide_planes: UNVERIFIED

Display > Hide > Construction Planes (HidePlanes): the visibility of those objects.

- unsupported: plane
- query out_v: Maya (True), ours not reached
- transforms missing in ours: cpl
- selection: Maya ['cpl'], ours []

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2254_dp_show_planes: UNVERIFIED

Display > Show > Construction Planes (ShowPlanes): the visibility of those objects.

- unsupported: plane
- query out_v: Maya (True), ours not reached
- transforms missing in ours: cpl
- selection: Maya ['cpl'], ours []

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2255_dp_hide_controllers: UNVERIFIED

Display > Hide > Hide Controllers (HideControllers): the visibility of those objects.

- unsupported: mel HideControllers
- query out_v: Maya (True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2256_dp_show_controllers: UNVERIFIED

Display > Show > Show Controllers (ShowControllers): the visibility of those objects.

- unsupported: mel HideControllers
- query out_v: Maya (True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2257_ge_remove_key_before: PASS

Graph Editor / Dope Sheet > Keys > Remove Key > Before Current Frame (cutKey -clear, keys before frame 10).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2258_ge_remove_key_after: PASS

Graph Editor / Dope Sheet > Keys > Remove Key > After Current Frame (cutKey -clear, keys after frame 10).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2259_ge_remove_key_outside: PASS

Graph Editor / Dope Sheet > Keys > Remove Key > Outside Selected Range (keys outside 5-15 removed).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2260_ge_remove_key_unsnapped: FAIL

Graph Editor / Dope Sheet > Keys > Remove Key > Unsnapped (selectKey -unsnappedKeys, cutKey -clear).

- box.translateX in-between values differ on 16 frames (worst frame 17: Maya 5.064, ours 5.184)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2261_ge_mute_key: PASS

Graph Editor / Dope Sheet > Keys > Mute Key (mute box.translateX): the channel holds its value at frame 10.


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2262_ge_unmute_key: PASS

Graph Editor / Dope Sheet > Keys > Unmute Key (mute -disable) after Mute Key: the curve plays again.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2263_pb_select_next_key: UNVERIFIED

Playback > Select Next Key (SelectNextKey) from frame 7: time and selected keys.

- unsupported: mel SelectNextKey
- query out_time: Maya 0, ours not reached
- box translateX: Maya 0, ours 2.296; translateY: Maya 0, ours 4.592
- box rotate_pivot_wsX: Maya 0, ours 2.296; rotate_pivot_wsY: Maya 0, ours 4.592
- box world position: Maya (0, 0, 0), ours (2.296, 4.592, 3.467e-07)
- boxShape: 8 of 8 vertices differ (max 5.134 cm)
-   vertex 6: Maya (-0.5, -0.5, -0.5), ours (1.796, 4.092, -0.5)
-   vertex 0: Maya (-0.5, -0.5, 0.5), ours (1.796, 4.092, 0.5)
-   vertex 7: Maya (0.5, -0.5, -0.5), ours (2.796, 4.092, -0.5)
-   vertex 1: Maya (0.5, -0.5, 0.5), ours (2.796, 4.092, 0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.5), ours (1.796, 5.092, -0.5)
-   vertex 2: Maya (-0.5, 0.5, 0.5), ours (1.796, 5.092, 0.5)
-   vertex 5: Maya (0.5, 0.5, -0.5), ours (2.796, 5.092, -0.5)
-   vertex 3: Maya (0.5, 0.5, 0.5), ours (2.796, 5.092, 0.5)
- current time: Maya 0.0, ours 7.0

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: unverified: the runtime command acts on UI state (the time slider keys; headless mayapy goes to frame 0): record in GUI Maya (gui_record.py)

### 2264_pb_select_previous_key: UNVERIFIED

Playback > Select Previous Key (SelectPreviousKey) from frame 7.

- unsupported: mel SelectPreviousKey
- query out_time: Maya 0, ours not reached
- box translateX: Maya 0, ours 2.296; translateY: Maya 0, ours 4.592
- box rotate_pivot_wsX: Maya 0, ours 2.296; rotate_pivot_wsY: Maya 0, ours 4.592
- box world position: Maya (0, 0, 0), ours (2.296, 4.592, 3.467e-07)
- boxShape: 8 of 8 vertices differ (max 5.134 cm)
-   vertex 6: Maya (-0.5, -0.5, -0.5), ours (1.796, 4.092, -0.5)
-   vertex 0: Maya (-0.5, -0.5, 0.5), ours (1.796, 4.092, 0.5)
-   vertex 7: Maya (0.5, -0.5, -0.5), ours (2.796, 4.092, -0.5)
-   vertex 1: Maya (0.5, -0.5, 0.5), ours (2.796, 4.092, 0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.5), ours (1.796, 5.092, -0.5)
-   vertex 2: Maya (-0.5, 0.5, 0.5), ours (1.796, 5.092, 0.5)
-   vertex 5: Maya (0.5, 0.5, -0.5), ours (2.796, 5.092, -0.5)
-   vertex 3: Maya (0.5, 0.5, 0.5), ours (2.796, 5.092, 0.5)
- current time: Maya 0.0, ours 7.0

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: unverified: the runtime command acts on UI state (the time slider keys; headless mayapy goes to frame 0): record in GUI Maya (gui_record.py)

### 2265_pb_stepped_preview: PASS

Playback > Enable Stepped Preview (PlaybackSteppedPreview), twice: playbackOptions -blockingAnim.


### 2268_hs_singleshadingswitch: PASS

Hypershade > Create > Switch Utilities > Single Switch (shadingNode singleShadingSwitch -asUtility).


### 2269_hs_doubleshadingswitch: PASS

Hypershade > Create > Switch Utilities > Double Switch (shadingNode doubleShadingSwitch -asUtility).


### 2270_hs_tripleshadingswitch: PASS

Hypershade > Create > Switch Utilities > Triple Switch (shadingNode tripleShadingSwitch -asUtility).


### 2271_hs_quadshadingswitch: PASS

Hypershade > Create > Switch Utilities > Quad Switch (shadingNode quadShadingSwitch -asUtility).


### 2272_hs_opticalfx: PASS

Hypershade > Create > Glow/Optical FX (shadingNode opticalFX -asUtility).


### 2273_hs_renderpass: PASS

Hypershade > Create > Rendering/Render Pass (shadingNode renderPass -asRendering).


### 2274_hs_rendertarget: PASS

Hypershade > Create > Rendering/Render Target (shadingNode renderTarget -asRendering).


### 2275_hs_timefunction: PASS

Hypershade > Create > Math Utilities/Conversion/Time Function (shadingNode timeFunction -asUtility).


### 2276_hs_colorprofile: PASS

Hypershade > Create > Color Utilities/Color Profile (shadingNode colorProfile -asUtility).


### 2277_hs_delete_all_textures: PASS

Hypershade > Edit > Delete All by Type > Textures (delete ls -textures).


### 2278_hs_delete_all_lights: PASS

Hypershade > Edit > Delete All by Type > Lights (delete the light transforms).


### 2279_hs_delete_all_cameras: FAIL

Hypershade > Edit > Delete All by Type > Cameras and Image Planes (the non-startup cameras).

- selection: Maya [], ours ['tex2']

### 2280_hs_select_all_textures: PASS

Hypershade > Edit > Select All by Type > Textures.


### 2281_hs_select_all_lights: PASS

Hypershade > Edit > Select All by Type > Lights.


### 2282_hs_select_all_cameras: PASS

Hypershade > Edit > Select All by Type > Cameras and Image Planes.


### 2283_hs_select_all_materials: FAIL

Hypershade > Edit > Select All by Type > Shading Groups and Materials.

- error in ours: ValueError: No object matches name: particleCloud1
- query out_sel: Maya ('boxShape', 'lambert1', 'mat', 'openPBR_shader1', 'particleCloud1', 'standardSurface1'), ours not reached
- selection: Maya ['lambert1', 'standardSurface1', 'openPBR_shader1', 'particleCloud1', 'mat', 'box'], ours []

### 2284_sh_add_inbetween: PASS

Shape Editor > Create > Add In-Between Target (blendShape -inBetween at 0.5) of target 0, weight 0.5.


### 2285_sh_export_import_shapes: FAIL

Shape Editor > File > Export Shapes / Import Shapes (blendShape -export, -ip) after removing the target.

- unsupported: blendShape: Invalid flag 'export'
- query out_alias: Maya ('tgt', 'weight[0]'), ours not reached
- query out_p: Maya (-0.5, 1.5, 0.5), ours not reached
- baseShape: 2 of 8 vertices differ (max 1 cm)
-   vertex 2: Maya (-0.5, 1.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (0.5, 1.5, 0.5), ours (0.5, 0.5, 0.5)
- baseShape blend shape weights: Maya (('tgt', 1)), ours (('tgt', 0))
- baseShape history: Maya bs2, polyCube1, ours bs1, polyCube1

### 2286_tx_select_texture_reference: PASS

Texturing > Select Texture Reference Object (SelectTextureReferenceObject) of a selected cube.


### 2287_tx_delete_texture_reference: PASS

Texturing > Delete Texture Reference Object (DeleteTextureReferenceObject) of a selected cube.


### 2289_ov14_dup_rename_children: FAIL

Edit > Duplicate Special (duplicate -renameChildren) of a group: the children get new names.

- query out_d: Maya ('grp1', 'box1', 'ball1'), ours ('grp1', 'ball1', 'box1')
- ball1 shape: Maya 'ballShape1', ours 'ball1Shape'
- box1 shape: Maya 'boxShape1', ours 'box1Shape'
- Maya names the shape ballShape1, ours ball1Shape
- Maya names the shape boxShape1, ours box1Shape
- selection: Maya ['box', 'ball'], ours ['box', 'ball1', 'box1', 'ball']

### 2290_ov14_dup_instance: PASS

Edit > Duplicate Special (Geometry type Instance: instance) of a cube, moved: the shapes are shared.


### 2291_ov14_dup_upstream_keys: PASS

Edit > Duplicate Special (duplicate -upstreamNodes) of a keyed cube: its own animation curves.


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box1.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2292_ov14_dup_child_rr: PASS

Edit > Duplicate (duplicate -returnRootsOnly) of a child cube: the copy stays under the parent.


### 2293_ov14_dup_three_copies: PASS

Edit > Duplicate Special (Number of copies 3, Translate 2 0 0: duplicate + move -r three times).


### 2294_ov14_group_relative: PASS

Edit > Group (group -relative) of a moved child: it keeps its local values.


### 2295_ov14_group_parent_named: PASS

Edit > Group (group -parent grp -name sub) of the sphere.


### 2296_ov14_group_two_world_center: PASS

Edit > Group (group -world) of two children, pivot then centred (xform -cp).


### 2297_ov14_parent_absolute_rotated: PASS

Edit > Parent (parent, keep world transform) of a cube under a rotated, scaled group.


### 2298_ov14_parent_relative_rotated: PASS

Edit > Parent (parent -relative) of a moved cube under a rotated group: local values kept.


### 2299_ov14_unparent_relative: PASS

Edit > Unparent (parent -world -relative) of a child of a moved group.


### 2300_ov14_freeze_rotate_parent: FAIL

Modify > Freeze Transformations (makeIdentity -apply -rotate) of a rotated group: the children compensated.

- query out_ws: Maya (1, 0, 0), ours (0.866, 0, -0.5)
- box translateX: Maya 1, ours 0.866; translateZ: Maya 0, ours -0.5
- box world position: Maya (1, 0, 0), ours (0.866, 3.775e-08, -0.5)
- ballShape history: Maya transformGeometry2, polySphere1, ours transformGeometry1, polySphere1
- boxShape history: Maya transformGeometry1, polyCube1, ours transformGeometry2, polyCube1

### 2301_ov14_freeze_translate_scale: PASS

Modify > Freeze Transformations (makeIdentity -apply -translate -scale, rotate kept).


### 2302_ov14_freeze_preserve_normals: PASS

Modify > Freeze Transformations (makeIdentity -apply -scale -preserveNormals) of a mirrored cube.


### 2303_ov14_reset_translate_only: PASS

Modify > Reset Transformations (makeIdentity -translate, no apply): rotation and scale stay.


### 2304_ov14_reset_child_group: PASS

Modify > Reset Transformations (makeIdentity, no apply) of a moved, rotated group with children.


### 2305_ov14_center_pivot_multi: PASS

Modify > Center Pivot (xform -centerPivots) of two selected objects with moved pivots: each its own centre.


### 2306_ov14_center_pivot_curve: PASS

Modify > Center Pivot (xform -cp) of a NURBS curve whose CVs sit off the origin.


### 2307_ov14_center_pivot_rotated: FAIL

Modify > Center Pivot (xform -cp) of a rotated cube whose vertices were moved.

- query out_lrp: Maya (2, 0, 0), ours (1.4142, -1.4142, -0)
- query out_rp: Maya (1.4142, 1.4142, 0), ours (2, 0, -0)
- box rotate_pivot_wsX: Maya 1.4142, ours 2; rotate_pivot_wsY: Maya 1.4142, ours 0
- boxShape: 8 of 8 vertices differ (max 1.531 cm)
-   vertex 1: Maya (2.1213, 1.4142, 0.5), ours (2.7071, -3.775e-08, 0.5)
-   vertex 3: Maya (1.4142, 2.1213, 0.5), ours (2, 0.7071, 0.5)
-   vertex 7: Maya (2.1213, 1.4142, -0.5), ours (2.7071, 3.775e-08, -0.5)
-   vertex 0: Maya (1.4142, 0.7071, 0.5), ours (2, -0.7071, 0.5)
-   vertex 2: Maya (0.7071, 1.4142, 0.5), ours (1.2929, -3.775e-08, 0.5)
-   vertex 5: Maya (1.4142, 2.1213, -0.5), ours (2, 0.7071, -0.5)
-   vertex 4: Maya (0.7071, 1.4142, -0.5), ours (1.2929, 3.775e-08, -0.5)
-   vertex 6: Maya (1.4142, 0.7071, -0.5), ours (2, -0.7071, -0.5)

### 2308_ov14_match_all_child: FAIL

Modify > Match Transformations > Match All Transforms (matchTransform) of a cube to a child locator of a rotated group.

- query out_ws: Maya (3, 1, 0), ours (2, 1, -0)
- box translateX: Maya 3, ours 2
- box rotate_pivot_wsX: Maya 3, ours 2
- box world position: Maya (3, 1, 0), ours (2, 1, 7.55e-08)
- loc translateX: Maya 1.4142, ours 0.7071; translateZ: Maya 1.4142, ours 0.7071
- loc rotate_pivot_wsX: Maya 3, ours 2
- loc world position: Maya (3, 1, 0), ours (2, 1, 7.55e-08)
- boxShape: 8 of 8 vertices differ (max 1 cm)
-   vertex 5: Maya (3.5, 2, -0.5), ours (2.5, 2, -0.5)
-   vertex 3: Maya (3.5, 2, 0.5), ours (2.5, 2, 0.5)
-   vertex 1: Maya (3.5, 0, 0.5), ours (2.5, -3.775e-08, 0.5)
-   vertex 7: Maya (3.5, 0, -0.5), ours (2.5, 3.775e-08, -0.5)
-   vertex 4: Maya (2.5, 2, -0.5), ours (1.5, 2, -0.5)
-   vertex 2: Maya (2.5, 2, 0.5), ours (1.5, 2, 0.5)
-   vertex 0: Maya (2.5, 0, 0.5), ours (1.5, -3.775e-08, 0.5)
-   vertex 6: Maya (2.5, 0, -0.5), ours (1.5, 3.775e-08, -0.5)

### 2309_ov14_match_two_targets: PASS

Modify > Match Transformations > Match Translation (matchTransform -position) to two locators: their average.


### 2310_ov14_add_attr_nonkeyable_cb: PASS

Modify > Add Attribute (addAttr float, Displayable: channelBox on, not keyable).


### 2311_ov14_add_attr_nice_soft: PASS

Modify > Add Attribute (addAttr -niceName -softMinValue -softMaxValue, keyable).


### 2312_ov14_add_attr_color: PASS

Modify > Add Attribute (addAttr float3 -usedAsColor with three children).


### 2313_ov14_add_attr_shape: FAIL

Modify > Add Attribute (addAttr long on the shape node, keyable).

- query out_tr: Maya None, ours ('level')

### 2314_ov14_search_replace_selected: PASS

Modify > Search and Replace Names (searchReplaceNames pCube box selected) of two selected cubes.


- note: mel:searchReplaceNames is not in the kit's cmds shim: run through the harness stand-in allset.search_replace_names (Modify > Search and Replace Names)

### 2315_ov14_search_replace_hierarchy: PASS

Modify > Search and Replace Names (searchReplaceNames _L _R hierarchy) of a selected group.


- note: mel:searchReplaceNames is not in the kit's cmds shim: run through the harness stand-in allset.search_replace_names (Modify > Search and Replace Names)

### 2316_le_create_empty_layer: PASS

Layer Editor > Layers > Create Empty Layer (createDisplayLayer -empty -name L1).


### 2317_le_add_selected: PASS

Layer Editor > Layers > Add Selected Objects (editDisplayLayerMembers L1 <selection>).


### 2318_le_remove_selected: PASS

Layer Editor > Layers > Remove Selected Objects (editDisplayLayerMembers defaultLayer <selection>).


### 2319_le_select_objects: FAIL

Layer Editor > Layers > Select Objects in Layer (select the layer's members).

- selection: Maya ['cone', 'box'], ours ['box', 'cone']

### 2320_le_delete_layer: PASS

Layer Editor > Layers > Delete Selected Layers (delete L1): members back on the default layer, visible.


### 2321_le_layer_color: PASS

Layer Editor > layer Color (setAttr L1.color 13): the members' drawing override colour index.


### 2322_le_layer_reference: PASS

Layer Editor > layer Reference (L1.displayType 2) and then visibility off.


### 2323_al_lock: PASS

Layer Editor > Animation layer Lock (animLayer -edit -lock on).


### 2324_al_solo: PASS

Layer Editor > Animation layer Solo (animLayer -edit -solo on).


### 2325_al_add_selected: PASS

Layer Editor > Animation Layers > Add Selected Objects (animLayer -edit -addSelectedObjects) of the sphere.


### 2326_al_remove_selected: PASS

Layer Editor > Animation Layers > Remove Selected Objects (animLayer -edit -removeAttribute of the cube's channels).


### 2327_al_create_empty: PASS

Layer Editor > Animation Layers > Create Empty Layer (animLayer) twice: names and parents.


### 2328_cb_lock_selected: PASS

Channel Box > Edit > Lock Selected (setAttr -lock on translateX / Y): setAttr then fails.


### 2329_cb_hide_selected: PASS

Channel Box > Edit > Hide Selected (setAttr -keyable off -channelBox off on rotateX).


### 2330_cb_make_nonkeyable: PASS

Channel Box > Edit > Make Selected Nonkeyable (setAttr -keyable off -channelBox on scaleZ).


### 2331_cb_break_connections: PASS

Channel Box > Edit > Break Connections (the keyed translateX's anim curve deleted).


### 2332_cb_mute_selected: PASS

Channel Box > Edit > Mute Selected (mute box.ty) of a keyed channel.


### 2333_rs_resolution_hd720: PASS

Render Settings > Image Size preset HD 720 (defaultResolution width 1280, height 720, aspect).


### 2334_rs_frame_range: PASS

Render Settings > Frame Range (defaultRenderGlobals animation on, start 5, end 50, by frame 2).


### 2335_rs_image_format_png: PASS

Render Settings > Image format PNG (defaultRenderGlobals.imageFormat 32) and frame padding 4.


### 2336_rl_create_from_selected: PASS

Render Setup (legacy) > Create Layer from Selected (createRenderLayer -makeCurrent) of two objects.


### 2337_rl_remove_members: PASS

Render Layer Editor > Remove Selected Objects (editRenderLayerMembers -remove) of the sphere.


### 2338_dp_hud_animation_details: UNVERIFIED

Display > Heads Up Display > Animation Details (ToggleAnimationDetails), twice: the HUD option variables that change.

- unsupported: mel ToggleAnimationDetails
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2339_dp_hud_caps_lock: UNVERIFIED

Display > Heads Up Display > Caps Lock (ToggleCapsLockDisplay), twice: the HUD option variables that change.

- unsupported: mel ToggleCapsLockDisplay
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2340_dp_hud_evaluation: UNVERIFIED

Display > Heads Up Display > Evaluation (ToggleEvaluationManagerVisibility), twice: the HUD option variables that change.

- unsupported: mel ToggleEvaluationManagerVisibility
- query out_back: Maya (), ours not reached
- query out_on: Maya ('evaluationVisibility'), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2341_dp_hud_hik_details: UNVERIFIED

Display > Heads Up Display > HIK Details (ToggleHikDetails), twice: the HUD option variables that change.

- unsupported: mel ToggleHikDetails
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2342_dp_hud_material_loading_details: UNVERIFIED

Display > Heads Up Display > Material Loading Details (ToggleMaterialLoadingDetailsVisibility), twice: the HUD option variables that change.

- unsupported: mel ToggleMaterialLoadingDetailsVisibility
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2343_dp_hud_particle_count: UNVERIFIED

Display > Heads Up Display > Particle Count (ToggleParticleCount), twice: the HUD option variables that change.

- unsupported: mel ToggleParticleCount
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2344_dp_hud_symmetry: UNVERIFIED

Display > Heads Up Display > Symmetry (ToggleSymmetryDisplay), twice: the HUD option variables that change.

- unsupported: mel ToggleSymmetryDisplay
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2345_dp_hud_viewport_renderer: UNVERIFIED

Display > Heads Up Display > Viewport Renderer (ToggleViewportRenderer), twice: the HUD option variables that change.

- unsupported: mel ToggleViewportRenderer
- query out_back: Maya (), ours not reached
- query out_on: Maya (), ours not reached

- note: unverified: the runtime command acts on UI state (heads-up display): record in GUI Maya (gui_record.py)

### 2346_dp_hud_origin_axis: PASS

Display > Heads Up Display > Origin Axis (ToggleOriginAxis: toggleAxis -origin), twice.


### 2347_dp_hide_fluids: UNVERIFIED

Display > Hide > Fluids (HideFluids): the visibility of those objects.

- unsupported: mel HideFluids
- query out_v: Maya (True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2348_dp_show_fluids: UNVERIFIED

Display > Show > Fluids (ShowFluids): the visibility of those objects.

- unsupported: mel HideFluids
- query out_v: Maya (True), ours not reached

- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2349_dp_hide_follicles: UNVERIFIED

Display > Hide > Follicles (HideFollicles): the visibility of those objects.

- unsupported: mel HideFollicles
- query out_v: Maya (True), ours not reached

- note: ls -sl: Maya ['follicleShape1'], ours ['follicle1']
- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2350_dp_show_follicles: UNVERIFIED

Display > Show > Follicles (ShowFollicles): the visibility of those objects.

- unsupported: mel HideFollicles
- query out_v: Maya (True), ours not reached

- note: ls -sl: Maya ['follicleShape1'], ours ['follicle1']
- note: unverified: the runtime command acts on UI state (hideShow, a no-op in headless mayapy): record in GUI Maya (gui_record.py)

### 2353_ky_enable_ik_solver: FAIL

Key > IK/FK Keys > Enable IK Solver (ikSystem -solve off, then on) with an IK chain.

- effector1 world matrix axes: Maya (1, 1.477e-09, 0, 0, -1.477e-09, 1, 0, 0, 0, 0, 1), ours (0.9999, 5.447e-05, 0.0152, 0, 6.143e-05, 1, -0.0076, 0, -0.0152, 0.0076, 0.9999)
- j1 rotateX: Maya 0, ours 0.4359; rotateY: Maya 0, ours -0.8718; rotateZ: Maya -53.1301, ours -53.1331
- j1 world matrix axes: Maya (0.6, -0.8, 0, 0, 0.8, 0.6, 0, 0, 0, 0, 1), ours (0.5999, -0.7999, 0.0152, 0, 0.7999, 0.6, 0.0076, 0, -0.0152, 0.0076, 0.9999)
- j2 rotate_pivot_wsX: Maya 3, ours 2.9997; rotate_pivot_wsY: Maya 1, ours 1.0002; rotate_pivot_wsZ: Maya 0, ours 0.038
- j2 world matrix axes: Maya (1, 1.477e-09, 0, 0, -1.477e-09, 1, 0, 0, 0, 0, 1), ours (0.9999, 5.444e-05, 0.0152, 0, 6.141e-05, 1, -0.0076, 0, -0.0152, 0.0076, 0.9999)
- j2 world position: Maya (3, 1, 0), ours (2.9997, 1.0002, 0.038)
- j2 joint world position: Maya (3, 1, 0), ours (2.9997, 1.0002, 0.038)
- j3 world matrix axes: Maya (1, 1.477e-09, 0, 0, -1.477e-09, 1, 0, 0, 0, 0, 1), ours (0.9999, 5.431e-05, 0.0152, 0, 6.144e-05, 1, -0.0076, 0, -0.0152, 0.0076, 0.9999)

### 2354_hs_sampler: PASS

Hypershade > Create > Math Utilities/Rounding/Sampler (shadingNode sampler -asUtility).


### 2355_hs_projection: PASS

Hypershade > Create > 2D Textures/2D Projection (shadingNode projection -asTexture).


### 2356_hs_stencil: PASS

Hypershade > Create > 2D Textures/2D Stencil (shadingNode stencil -asTexture).


### 2357_ge_add_inbetween: PASS

Graph Editor / Dope Sheet > Keys > Add Inbetween at frame 7 (keyframe -relative -timeChange 1 of the keys after).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2358_ge_remove_inbetween: PASS

Graph Editor / Dope Sheet > Keys > Remove Inbetween at frame 7 (keyframe -relative -timeChange -1 of the keys after).


- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 2359_uv_convert_to_edge_loop: PASS

UV Editor > Select > Convert Selection > To Edge Loop (SelectEdgeLoopSp) of one edge of a grid.


- note: mel:SelectEdgeLoopSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Loop menu operator (runtime command SelectEdgeLoopSp)

### 2360_uv_convert_to_edge_ring: PASS

UV Editor > Select > Convert Selection > To Edge Ring (SelectEdgeRingSp) of one edge of a grid.


- note: mel:SelectEdgeRingSp is not in the kit's cmds shim: run through the harness stand-in the kit's Select > Convert Selection > To Edge Ring menu operator (runtime command SelectEdgeRingSp)

### 2361_uv_convert_connected_faces: PASS

UV Editor > Select > Convert Selection > To Connected Faces (polySelect -extendToShell) of one face.


### 2362_tx_create_pose: PASS

Trax Editor > Create > Pose (pose -name pose1) of a character, then the cube moved and the pose applied.

