# UI parity: windows, option boxes and tools (GUI Maya 2027.3 vs the kit)

Second comparison layer for the menu items the scripted harness can't check (they open a window, an option box or a tool). GUI Maya on :0 (scratch MAYA_APP_DIR: factory option values) opens each item through its menu command (`menuItem -q -command`, option boxes included) and records every new window / workspace control structurally (visible Qt widgets in layout order; maya.cmds control tree; menu bar) with a screenshot; the current tool context and its Tool Settings for tools. The kit side (headless Blender, Maya mode) records what the same item's option box / action opens: its option window spec (title, command button, fields, defaults, choices, greyed 'Not in Blender' lines), the operator whose settings it shows, or the tool. Runner: `parity/ui/` (README in run order below).

## Summary

Targets: 1011 (609 option boxes, 402 window / editor / tool items).

| Option boxes | count |
|---|---|
| match | 409 |
| kit: unmapped | 103 |
| tool (kit operator): name differs | 45 |
| tool (kit operator): same name | 25 |
| tool: same name | 9 |
| kit: mapped | 9 |
| differs | 7 |
| tool: name differs | 2 |

Option windows compared field by field: 416; Maya fields 2801, found in the kit's window 1345 (48%), same default 1293.

| Difference kind (option windows) | occurrences |
|---|---|
| kit-only field | 8 |
| field order differs | 2 |
| choices | 1 |
| command button | 1 |

| Window / editor / tool items | count |
|---|---|
| kit: unmapped | 187 |
| kit: mapped | 125 |
| tool (kit operator): name differs | 45 |
| maya: modal / hang | 13 |
| maya: not in menus | 11 |
| tool (kit operator): same name | 10 |
| maya: no command | 5 |
| tool: same name | 4 |
| tool: name differs | 2 |

## Option windows that differ

### Deform/Blend Shape/Add: Add Blend Shape Target Options (3/10 fields)
- command button: Maya 'Use Selected', kit 'Apply and Close'

### Display/Grid: Grid Options (7/9 fields)
- kit-only field: 'Grid lines & numbers:'
- kit-only field: 'Display:'
- kit-only field: 'Subdivision lines'
- field order differs

### Mesh Display/Apply Color: Apply Color Options (2/3 fields)
- kit-only field: 'Color:'

### Mesh Display/Soften/Harden Edges: Soften/Harden Edges Options (2/3 fields)
- choices of 'Method:': Maya ['Angle'], kit ['Angle', 'Texture Borders']

### Modify/Snap Align Objects/Align Objects: Align Objects Options (4/4 fields)
- kit-only field: 'Align mode:'

### Skeleton/Orient Joint: Orient Joint Options (7/9 fields)
- field order differs

### Surfaces/Extrude: Extrude Options (3/8 fields)
- kit-only field: 'Extrude length:'
- kit-only field: 'Direction:'
- kit-only field: 'Direction vector:'

## Option windows that match

- Cache/Alembic Cache/Export All to Alembic...: Alembic Export (28 fields)
- Cache/Alembic Cache/Export Selection to Alembic...: Alembic Export (28 fields)
- Cache/Alembic Cache/Import Alembic...: Alembic Import (6 fields)
- Cache/Alembic Cache/Reference Alembic...: Reference Options (15 fields)
- Cache/GPU Cache/Export All...: GPU Cache Export Options (9 fields)
- Cache/GPU Cache/Export Selection...: GPU Cache Export Options (9 fields)
- Cache/GPU Cache/Import...: GPU Cache Import Options (2 fields)
- Cache/Geometry Cache/Append to Cache: Append to Geometry Cache Options (5 fields)
- Cache/Geometry Cache/Create New Cache: Create Geometry Cache Options (11 fields)
- Cache/Geometry Cache/Delete Cache: Delete Geometry Cache Options (1 fields)
- Cache/Geometry Cache/Delete Cache Frame: Delete Geometry Cache Frames Options (6 fields)
- Cache/Geometry Cache/Export Cache: Export Geometry Cache Options (12 fields)
- Cache/Geometry Cache/Merge Caches: Merge Geometry Cache Options (12 fields)
- Cache/Geometry Cache/Replace Cache: Replace Geometry Cache Options (12 fields)
- Cache/Geometry Cache/Replace Cache Frame: Replace Geometry Cache Frames Options (12 fields)
- Constrain/Aim: Aim Constraint Options (14 fields)
- Constrain/Closest Point: Closest Point On  Options (2 fields)
- Constrain/Geometry: Geometry Constraint Options (1 fields)
- Constrain/Modify Constrained Axis...: Modify Constrained Axis Options (4 fields)
- Constrain/Motion Paths/Attach to Motion Path: Attach to Motion Path Options (15 fields)
- Constrain/Motion Paths/Flow Path Object: Flow Path Object Options (8 fields)
- Constrain/Normal: Normal Constraint Options (6 fields)
- Constrain/Orient: Orient Constraint Options (9 fields)
- Constrain/Parent: Parent Constraint Options (13 fields)
- Constrain/Point: Point Constraint Options (9 fields)
- Constrain/Point On Poly: Point On Poly Constraint Options (9 fields)
- Constrain/Pole Vector: Pole Vector Constraint Options (1 fields)
- Constrain/Proximity Pin: Proximity Pin Options (8 fields)
- Constrain/Remove Target: Remove Target Options (12 fields)
- Constrain/Scale: Scale Constraint Options (9 fields)
- Constrain/Tangent: Tangent Constraint Options (6 fields)
- Constrain/UV Pin: UV Pin Options (7 fields)
- Control/Create Character Set: Create Character Set Options (10 fields)
- Control/Create Subcharacter Set: Create Subcharacter Set Options (7 fields)
- Create/Asset/Create Asset: Create Advanced Asset Options (8 fields)
- Create/Asset/Create Asset with Transform: Create Asset with Transform Options (9 fields)
- Create/Cameras/Camera: Create Camera Options (20 fields)
- Create/Cameras/Camera and Aim: Create Camera and Aim Options (20 fields)
- Create/Cameras/Camera, Aim and Up: Create Camera, Aim, and Up Options (20 fields)
- Create/Construction Plane: Construction Plane Options (2 fields)
- Create/Free Image Plane: Create Image Plane Options (3 fields)
- Create/Lights/Ambient Light: Create Ambient Light Options (4 fields)
- Create/Lights/Area Light: Create Area Light Options (4 fields)
- Create/Lights/Directional Light: Create Directional Light Options (3 fields)
- Create/Lights/Point Light: Create Point Light Options (3 fields)
- Create/Lights/Spot Light: Create Spot Light Options (7 fields)
- Create/Lights/Volume Light: Create Volume Light Options (2 fields)
- Create/NURBS Primitives/Circle: NURBS Circle Options (9 fields)
- Create/NURBS Primitives/Cone: NURBS Cone Options (14 fields)
- Create/NURBS Primitives/Cube: NURBS Cube Options (10 fields)
- Create/NURBS Primitives/Cylinder: NURBS Cylinder Options (14 fields)
- Create/NURBS Primitives/Plane: NURBS Plane Options (9 fields)
- Create/NURBS Primitives/Sphere: NURBS Sphere Options (11 fields)
- Create/NURBS Primitives/Square: NURBS Square Options (7 fields)
- Create/NURBS Primitives/Torus: NURBS Torus Options (13 fields)
- Create/Polygon Primitives/Cone: Polygon Cone Options (10 fields)
- Create/Polygon Primitives/Cube: Polygon Cube Options (11 fields)
- Create/Polygon Primitives/Cylinder: Polygon Cylinder Options (10 fields)
- Create/Polygon Primitives/Gear: Polygon Gear Options (11 fields)
- Create/Polygon Primitives/Helix: Polygon Helix Options (13 fields)
- Create/Polygon Primitives/Pipe: Polygon Pipe Options (9 fields)
- Create/Polygon Primitives/Plane: Polygon Plane Options (7 fields)
- Create/Polygon Primitives/Platonic Solid: Polygon Platonic Options (5 fields)
- Create/Polygon Primitives/Polygon Disc: Polygon Disc Options (4 fields)
- Create/Polygon Primitives/Prism: Polygon Prism Options (9 fields)
- Create/Polygon Primitives/Pyramid: Polygon Pyramid Options (8 fields)
- Create/Polygon Primitives/Soccer Ball: Polygon Soccer Ball Options (7 fields)
- Create/Polygon Primitives/Sphere: Polygon Sphere Options (6 fields)
- Create/Polygon Primitives/Spherical Harmonics: Polygon Super Shape Options (13 fields)
- Create/Polygon Primitives/Super Ellipse: Polygon Super Shape Options (8 fields)
- Create/Polygon Primitives/Torus: Polygon Torus Options (7 fields)
- Create/Polygon Primitives/Ultra Shape: Polygon Super Shape Options (22 fields)
- Create/Sets/Partition: Partition Options (1 fields)
- Create/Sets/Set: Create Set Options (4 fields)
- Create/Sweep Mesh: Sweep Mesh Options (1 fields)
- Curves/Align: Align Curves Options (11 fields)
- Curves/Attach: Attach Curves Options (6 fields)
- Curves/Bend: Bend Curves Options (2 fields)
- Curves/CV Hardness: CV Hardness Options (2 fields)
- Curves/Curl: Curl Curves Options (2 fields)
- Curves/Cut: Cut Curve Options (8 fields)
- Curves/Detach: Detach Curves Options (1 fields)
- Curves/Duplicate Surface Curves: Duplicate Surface Curves Options (2 fields)
- Curves/Extend/Extend Curve: Extend Curve Options (7 fields)
- Curves/Extend/Extend Curve On Surface: Extend Curve on Surface Options (7 fields)
- Curves/Fillet: Fillet Curve Options (9 fields)
- Curves/Fit B-spline: Fit B-Spline Options (1 fields)
- Curves/Insert Knot: Insert Knot Options (4 fields)
- Curves/Intersect: Intersect Curves Options (6 fields)
- Curves/Offset/Offset Curve: Offset Curve Options (9 fields)
- Curves/Offset/Offset Curve On Surface: Offset Curve On Surface Options (7 fields)
- Curves/Open/Close: Open/Close Curve Options (5 fields)
- Curves/Project Tangent: Project Tangent Options (6 fields)
- Curves/Rebuild: Rebuild Curve Options (9 fields)
- Curves/Reverse Direction: Reverse Curve Options (1 fields)
- Curves/Scale Curvature: Scale Curvature Options (2 fields)
- Curves/Smooth: Smooth Curves Options (1 fields)
- Curves/Straighten: Straighten Curves Options (2 fields)
- Deform/Blend Shape: Blend Shape Options (6 fields)
- Deform/Blend Shape/Remove: Remove Blend Shape Target Options (5 fields)
- Deform/Blend Shape/Swap: Swap Blend Shape Target Options (3 fields)
- Deform/Cluster: Cluster Options (2 fields)
- Deform/Delta Mush: Delta Mush Options (7 fields)
- Deform/Jiggle/Jiggle Deformer: Jiggle Deformer Options (5 fields)
- Deform/Jiggle/Jiggle Disk Cache: Disk Cache Options (4 fields)
- Deform/Lattice: Lattice Options (11 fields)
- Deform/Mirror Deformer Weights: Mirror Deformer Weights Options (4 fields)
- Deform/Morph: Morph Options (4 fields)
- Deform/Nonlinear/Bend: Bend Options (3 fields)
- Deform/Nonlinear/Flare: Flare Options (7 fields)
- Deform/Nonlinear/Sine: Sine Options (6 fields)
- Deform/Nonlinear/Squash: Squash Options (7 fields)
- Deform/Nonlinear/Twist: Twist Options (4 fields)
- Deform/Nonlinear/Wave: Wave Options (6 fields)
- Deform/Point On Curve: Point On Curve Options (2 fields)
- Deform/Pose Space Deformation/Create Pose Interpolator: Create Pose Interpolator Options (2 fields)
- Deform/Proximity Wrap: Proximity Wrap Options (5 fields)
- Deform/Sculpt: Sculpt Options (8 fields)
- Deform/ShrinkWrap: ShrinkWrap Options (12 fields)
- Deform/Soft Modification Tool: Soft Modification Options (9 fields)
- Deform/Solidify: Solidify Options (4 fields)
- Deform/Tension: Tension Options (10 fields)
- Deform/Texture: Texture Options (8 fields)
- Deform/Wire/Add: Add Wire Options (3 fields)
- Deform/Wire/Parent Base Wire: Parent Base Wire Options (3 fields)
- Deform/Wire/Remove: Remove Wire Options (3 fields)
- Deform/Wire/Reset: Reset Wire Options (3 fields)
- Deform/Wire/Wire Dropoff Locator: Wire Dropoff Locator Options (4 fields)
- Deform/Wrap: Wrap Options (7 fields)
- Display/Heads Up Display/Poly Count: Poly Count Options (1 fields)
- Display/NURBS/Custom Smoothness: NURBS Smoothness (Custom) Options (9 fields)
- Display/NURBS/Fine: NURBS Smoothness (Fine) Options (1 fields)
- Display/NURBS/Hull: NURBS Smoothness (Hull) Options (3 fields)
- Display/NURBS/Medium: NURBS Smoothness (Medium) Options (1 fields)
- Display/NURBS/Rough: NURBS Smoothness (Rough) Options (1 fields)
- Display/Polygons/Custom Polygon Display: Custom Polygon Display Options (38 fields)
- Display/Toggle Show/Hide: Toggle Visibility Options (1 fields)
- Edit Mesh/Add Divisions: Add Divisions to Edge Options (3 fields)
- Edit Mesh/Assign Invisible Faces: Assign Invisible Faces Options (1 fields)
- Edit Mesh/Average Vertices: Average Vertices Options (1 fields)
- Edit Mesh/Bevel: Bevel Options (14 fields)
- Edit Mesh/Bridge: Bridge Options (8 fields)
- Edit Mesh/Chamfer Vertices: Chamfer Vertex Options (2 fields)
- Edit Mesh/Circularize: Polygon Circularize Options (9 fields)
- Edit Mesh/Connect: Connect Components Options (2 fields)
- Edit Mesh/Duplicate: Duplicate Face Options (2 fields)
- Edit Mesh/Edit Edge Flow: Edit Edge Flow Options (1 fields)
- Edit Mesh/Extract: Extract Options (2 fields)
- Edit Mesh/Extrude: Extrude Face Options (7 fields)
- Edit Mesh/Merge: Merge Vertices Options (2 fields)
- Edit Mesh/Poke: Poke Face Options (2 fields)
- Edit Mesh/Project Curve on Mesh: Project Curve on Mesh Options (5 fields)
- Edit Mesh/Smart Bevel: Smart Bevel Options (12 fields)
- Edit Mesh/Split Mesh with Projected Curve: Split mesh with projected curve options (2 fields)
- Edit Mesh/Transform: Transform Component - Vertex Options (1 fields)
- Edit Mesh/Wedge: Wedge Face Options (2 fields)
- Edit/Delete by Type/Channels: Delete Channels Options (5 fields)
- Edit/Delete by Type/Non-Deformer History: Delete Non Deformer History Options (1 fields)
- Edit/Delete by Type/Non-particle Expressions: Delete Expressions Options (4 fields)
- Edit/Delete by Type/Static Channels: Delete Static Channels Options (5 fields)
- Edit/Duplicate Special: Duplicate Special Options (11 fields)
- Edit/Group: Group Options (3 fields)
- Edit/Keys/Bake Simulation: Bake Simulation Options (22 fields)
- Edit/Keys/Copy Keys: Copy Keys Options (9 fields)
- Edit/Keys/Cut Keys: Cut Keys Options (11 fields)
- Edit/Keys/Delete Keys: Delete Keys Options (12 fields)
- Edit/Keys/Paste Keys: Paste Keys Options (10 fields)
- Edit/Keys/Scale Keys: Scale Keys Options (14 fields)
- Edit/Keys/Snap Keys: Snap Keys Options (12 fields)
- Edit/LOD (Level of Detail)/Create LOD Group: Setup LOD Options (1 fields)
- Edit/LOD (Level of Detail)/Generate LOD Meshes: Generate LOD Meshes Options (22 fields)
- Edit/Parent: Parent Options (2 fields)
- Edit/Transfer Attribute Values: Transfer Attributes Values Options (7 fields)
- Edit/Ungroup: Ungroup Options (2 fields)
- Edit/Unparent: Unparent Options (2 fields)
- Effects/Fire: Create Fire Effect Options (14 fields)
- Effects/Fireworks: Create Fireworks Effect Options (16 fields)
- Effects/Flow/Create Curve Flow: Create Flow Effect Options (8 fields)
- Effects/Flow/Delete Selected Flow: Delete Surface Flow Effect Options (2 fields)
- Effects/Shatter: Create Shatter Effect Options (10 fields)
- Effects/Smoke: Create Smoke Effect Options (21 fields)
- Fields/Solvers/Air: Air Options (21 fields)
- Fields/Solvers/Create Active Rigid Body: Rigid Options (21 fields)
- Fields/Solvers/Create Barrier Constraint: Constraint Options (10 fields)
- Fields/Solvers/Create Hinge Constraint: Constraint Options (10 fields)
- Fields/Solvers/Create Nail Constraint: Constraint Options (10 fields)
- Fields/Solvers/Create Passive Rigid Body: Rigid Options (21 fields)
- Fields/Solvers/Create Pin Constraint: Constraint Options (10 fields)
- Fields/Solvers/Create Spring Constraint: Constraint Options (10 fields)
- Fields/Solvers/Drag: Drag Options (16 fields)
- Fields/Solvers/Gravity: Gravity Options (15 fields)
- Fields/Solvers/Initial State/Resolve Interpenetration: Resolve Interpenetration Options (5 fields)
- Fields/Solvers/Initial State/Set Initial State: Set Initial State Options (7 fields)
- Fields/Solvers/Newton: Newton Options (13 fields)
- Fields/Solvers/Radial: Radial Options (13 fields)
- Fields/Solvers/Turbulence: Turbulence Options (18 fields)
- Fields/Solvers/Uniform: Uniform Options (15 fields)
- Fields/Solvers/Vortex: Vortex Options (15 fields)
- File/Archive Scene: Archive Scene Options (1 fields)
- File/Assign Offline File...: Assign Offline File Options (8 fields)
- File/Create Reference...: Reference Options (15 fields)
- File/New Scene: New Scene Options (11 fields)
- File/Optimize Scene Size: Optimize Scene Size Options (26 fields)
- File/Save Scene: Save Scene Options (6 fields)
- File/Save Scene As...: Save Scene As Options (8 fields)
- Fluids/3D Container: Create 3D Container with Emitter Options (22 fields)
- Fluids/Add Dynamic Locator/Dynamic Boat: Create Dynamic Boat Locator (1 fields)
- Fluids/Add Dynamic Locator/Dynamic Simple: Add Dynamic Simple Locator (1 fields)
- Fluids/Add Dynamic Locator/Dynamic Surface: Create Dynamic Surface Locator (1 fields)
- Fluids/Add/Edit Contents/Emit from Object: Emit from Object Options (8 fields)
- Fluids/Add/Edit Contents/Emitter: Emitter Options (15 fields)
- Fluids/Add/Edit Contents/Gradients: Fluid Gradients Options (8 fields)
- Fluids/Add/Edit Contents/With Curve: Set Fluid Contents With Curve Options (16 fields)
- Fluids/Create Boat/Float Selected Object(s): Float Selected Objects (1 fields)
- Fluids/Create Boat/Make Boat: Make Boats (1 fields)
- Fluids/Create Boat/Make Motor Boat: Make Motor Boats (1 fields)
- Fluids/Create Wake: Create Wake (3 fields)
- Fluids/Edit Fluid Resolution: Edit Fluid Resolution Options (4 fields)
- Fluids/Extend Fluid: Extend Fluid Options (7 fields)
- Fluids/Make Collide: Make Collide Options (1 fields)
- Fluids/Ocean: Create Ocean (3 fields)
- Fluids/Pond: Create Pond (1 fields)
- Generate/Brush Animation/Bake Spring Animation: Bake Brush Spring Animations (2 fields)
- Generate/Brush Animation/Loop Brush Animation: Brush Animation Looping Options (3 fields)
- Generate/Brush Animation/Make Brush Spring: Make Brush Spring Options (4 fields)
- Generate/Curve Utilities/Make Pressure Curve: Make Pressure Curve Options (2 fields)
- Key/Bake Simulation: Bake Simulation Options (22 fields)
- Key/Copy Keys: Copy Keys Options (9 fields)
- Key/Create Character Set: Create Character Set Options (10 fields)
- Key/Create Subcharacter Set: Create Subcharacter Set Options (7 fields)
- Key/Cut Keys: Cut Keys Options (11 fields)
- Key/Delete Keys: Delete Keys Options (12 fields)
- Key/Paste Keys: Paste Keys Options (10 fields)
- Key/Scale Keys: Scale Keys Options (14 fields)
- Key/Set Breakdown Key: Set Breakdown Options (6 fields)
- Key/Set Key: Set Key Options (9 fields)
- Key/Snap Keys: Snap Keys Options (12 fields)
- Mesh Display/Average: Average Normals Options (4 fields)
- Mesh Display/Create Empty Set: Create Empty Color Set Options (3 fields)
- Mesh Display/Prelight (Maya): Prelight Options (17 fields)
- Mesh Display/Reverse: Reverse Normals Options (2 fields)
- Mesh Display/Set Vertex Normal: Set Vertex Normal Options (3 fields)
- Mesh Display/Set to Face: Set To Face Normal Options (1 fields)
- Mesh Tools/Offset Edge Loop: Offset Edge Loop Options (7 fields)
- Mesh/Booleans/Cut Out: Cut Out Operation Options (7 fields)
- Mesh/Booleans/Difference (A - B): Difference (A - B) Operation Options (7 fields)
- Mesh/Booleans/Difference (B - A): Difference (B - A) Operation Options (7 fields)
- Mesh/Booleans/Hole Punch: Hole Punch Operation Options (7 fields)
- Mesh/Booleans/Intersection: Intersection Operation Options (7 fields)
- Mesh/Booleans/Slice: Slice Operation Options (7 fields)
- Mesh/Booleans/Split Edges: Split Edges Operation Options (7 fields)
- Mesh/Booleans/Union: Union Operation Options (7 fields)
- Mesh/Cleanup...: Cleanup Options (18 fields)
- Mesh/Clipboard Actions/Clear Clipboard: Clear Clipboard Options (3 fields)
- Mesh/Clipboard Actions/Copy Attributes: Copy Attributes Options (3 fields)
- Mesh/Clipboard Actions/Paste Attributes: Paste Attributes Options (3 fields)
- Mesh/Combine: Combine Options (3 fields)
- Mesh/Conform: Conform Options (2 fields)
- Mesh/Mirror: Mirror Options (13 fields)
- Mesh/Quadrangulate: Quadrangulate Face Options (5 fields)
- Mesh/Reduce: Reduce Options (20 fields)
- Mesh/Remesh: Remesh Options (4 fields)
- Mesh/Retopologize: Retopologize Options (16 fields)
- Mesh/Smooth: Smooth Options (21 fields)
- Mesh/Smooth Proxy/Remove Subdiv Proxy Mirror: Remove Subdiv Proxy Mirror Options (1 fields)
- Mesh/Smooth Proxy/Subdiv Proxy: Subdiv Proxy Options (20 fields)
- Mesh/Transfer Attributes: Transfer Attributes Options (9 fields)
- Mesh/Transfer Shading Sets: Transfer Shading Sets Options (2 fields)
- Mesh/Unsmooth: Unsmooth Options (2 fields)
- Modify/Asset/Add to Asset: Add to Asset Options (4 fields)
- Modify/Asset/Advanced Assets/Node Publishing/Publish Child Anchor: Publish Node Options (1 fields)
- Modify/Asset/Advanced Assets/Node Publishing/Publish Parent Anchor: Publish Node Options (1 fields)
- Modify/Asset/Advanced Assets/Node Publishing/Publish as Selection Transform: Publish Selection Transform Options (1 fields)
- Modify/Asset/Publish Attributes: Publish Attribute Options (3 fields)
- Modify/Asset/Publish Connections: Publish Connections Options (1 fields)
- Modify/Asset/Remove from Asset: Remove from Asset Options (2 fields)
- Modify/Bake Pivot: Bake Pivot Options (1 fields)
- Modify/Convert/Geometry to Bounding Box: Convert Geometry to Bounding Box Options (10 fields)
- Modify/Convert/NURBS to Polygons: Convert NURBS to Polygons Options (9 fields)
- Modify/Convert/NURBS to Subdiv: Convert NURBS/Polygons to Subdiv Options (4 fields)
- Modify/Convert/Polygon Edges to Curve: Poly To Curve Options (3 fields)
- Modify/Convert/Polygons to Subdiv: Convert NURBS/Polygons to Subdiv Options (4 fields)
- Modify/Convert/Subdiv to Polygons: Convert Subdiv to Polygons Options (6 fields)
- Modify/Freeze Transformations: Freeze Transformations Options (6 fields)
- Modify/Match Transformations/Match All Transforms: Match All Transforms Options (4 fields)
- Modify/Match Transformations/Match Pivots: Match Pivots Options (3 fields)
- Modify/Match Transformations/Match Rotation: Match Rotation Options (4 fields)
- Modify/Match Transformations/Match Scaling: Match Scaling Options (5 fields)
- Modify/Match Transformations/Match Translation: Match Translation Options (4 fields)
- Modify/Replace Objects: Replace Objects Options (4 fields)
- Modify/Reset Transformations: Reset Transformations Options (3 fields)
- Modify/Snap Align Objects/2 Points to 2 Points: Snap 2 Points to 2 Points Options (2 fields)
- Modify/Snap Align Objects/3 Points to 3 Points: Snap 3 Point to 3 Point Options (1 fields)
- Modify/Snap Align Objects/Point to Point: Snap Point to Point Options (1 fields)
- Modify/Transformation Tools/Soft Modification Tool: Soft Modification Options (9 fields)
- Render/Set NURBS Tessellation: Set NURBS Tessellation Options (10 fields)
- Select/Contiguous Edges: Select Contiguous Edges Options (4 fields)
- Select/Similar: Select Similar Options (1 fields)
- Select/Surface Border: Select Surface Border Options (4 fields)
- Skeleton/Assume Preferred Angle: Assume Preferred Angle Options (1 fields)
- Skeleton/Connect Joint: Connect Joint Options (1 fields)
- Skeleton/Mirror Joints: Mirror Joint Options (4 fields)
- Skeleton/Set Preferred Angle: Set Preferred Angle Options (1 fields)
- Skin/Bind Skin: Bind Skin Options (14 fields)
- Skin/Copy Skin Weights: Copy Skin Weights Options (5 fields)
- Skin/Copy Vertex Weights: Copy Vertex Weights Options (0 fields)
- Skin/Delete Skin Layers: Delete Skin Layers Options (1 fields)
- Skin/Edit Influences/Add Influence: Add Influence Options (6 fields)
- Skin/Edit Influences/Remove Influence: Remove Influence Options (0 fields)
- Skin/Edit Influences/Remove Unused Influences: Remove Unused Influences Options (0 fields)
- Skin/Export Weight Maps...: Export Skin Weight Map Options (5 fields)
- Skin/Go to Bind Pose: Go To Bind Pose Options (0 fields)
- Skin/Hammer Skin Weights: Hammer Skin Weights Options (0 fields)
- Skin/Import Weights Maps...: Import Skin Weight Map Options (0 fields)
- Skin/Initialize Skin Layers: Initialize Skin Layers Options (1 fields)
- Skin/Interactive Bind Skin: Interactive Bind Skin Options (9 fields)
- Skin/Mirror Skin Weights: Mirror Skin Weights Options (6 fields)
- Skin/Normalize Weights/Disable Weight Normalization: Disable Weight Normalization Options (0 fields)
- Skin/Normalize Weights/Enable Weight Normalization: Enable Weight Normalization Options (0 fields)
- Skin/Normalize Weights/Enable Weight Post Normalization: Enable Weight Post Normalization Options (0 fields)
- Skin/Normalize Weights/Normalize Weights: Normalize Weights Options (0 fields)
- Skin/Paste Vertex Weights: Paste Vertex Weights Options (0 fields)
- Skin/Prune Small Weights: Prune Small Weights Options (1 fields)
- Skin/Reset Default Weights: Reset Default Weights Options (0 fields)
- Skin/Smooth Skin Weights: Smooth Skin Weights Options (7 fields)
- Skin/Substitute Geometry: Substitute Geometry Options (5 fields)
- Skin/Unbind Skin: Unbind Skin Options (3 fields)
- Surfaces/Align: Align Surfaces Options (11 fields)
- Surfaces/Attach: Attach Surfaces Options (6 fields)
- Surfaces/Bevel: Bevel Options (11 fields)
- Surfaces/Bevel Plus: Bevel Plus Options (12 fields)
- Surfaces/Birail/Birail 1 Tool: Birail 1 Options (8 fields)
- Surfaces/Birail/Birail 2 Tool: Birail 2 Options (11 fields)
- Surfaces/Boundary: Boundary Options (6 fields)
- Surfaces/Detach: Detach Surfaces Options (1 fields)
- Surfaces/Duplicate NURBS Patch: Duplicate NURBS Patches Options (1 fields)
- Surfaces/Extend: Extend Surface Options (6 fields)
- Surfaces/Insert Isoparms: Insert Isoparms Options (5 fields)
- Surfaces/Intersect: Intersect Surfaces Options (4 fields)
- Surfaces/Loft: Loft Options (7 fields)
- Surfaces/Offset: Offset Surface Options (2 fields)
- Surfaces/Open/Close: Open/Close Surface Options (6 fields)
- Surfaces/Planar: Planar Trim Surface Options (3 fields)
- Surfaces/Project Curve on Surface: Project Curve on Surface Options (4 fields)
- Surfaces/Rebuild: Rebuild Surface Options (13 fields)
- Surfaces/Reverse Direction: Reverse Surface Direction Options (2 fields)
- Surfaces/Revolve: Revolve Options (11 fields)
- Surfaces/Square: Square Surface Options (9 fields)
- Surfaces/Stitch/Global Stitch: Global Stitch Options (8 fields)
- Surfaces/Stitch/Stitch Surface Points: Stitch Surface Points Options (3 fields)
- Surfaces/Surface Fillet/Circular Fillet: Circular Fillet Options (7 fields)
- Surfaces/Surface Fillet/Freeform Fillet: Freeform Fillet Options (6 fields)
- Surfaces/Untrim: Untrim Options (2 fields)
- Toon/Convert Toon To Polygons: Convert Paint Effects to Polygons Options (4 fields)
- UV/Auto Seams: Auto Seams Options (5 fields)
- UV/Automatic: Polygon Automatic Mapping Options (13 fields)
- UV/Camera-based: Create UVs Based On Camera Options (2 fields)
- UV/Contour Stretch: Contour Stretch Mapping Options (13 fields)
- UV/Cylindrical: Cylindrical Mapping Options (3 fields)
- UV/Merge UVs: Merge UVs Options (1 fields)
- UV/Normal-Based: Normal Based Projection Options (4 fields)
- UV/Planar: Planar Mapping Options (6 fields)
- UV/Spherical: Spherical Mapping Options (3 fields)
- Visualize/Create Animated Sweep: Animation Sweep Options (8 fields)
- Visualize/Create Animation Snapshot: Animation Snapshot Options (5 fields)
- Visualize/Create Turntable...: Animation Turntable Options (2 fields)
- Windows/General Editors/Hypergraph: Connections: Hyper Graph Options (DG) (1 fields)
- Windows/General Editors/Hypergraph: Hierarchy: Hyper Graph Options (DAG) (1 fields)
- nCache/Create New Cache/Maya Fluid: Create Fluid nCache Options (17 fields)
- nCache/Create New Cache/nObject: Create nCache Options (10 fields)
- nCache/Create Particle Disk Cache: Create Particle Disk Cache Options (4 fields)
- nCache/Delete Cache: Delete nCache Options (1 fields)
- nCache/Delete Cache Frame: Delete nCache Frames Options (6 fields)
- nCache/Merge Caches/Maya Fluid: Merge Fluid nCache Options (18 fields)
- nCache/Merge Caches/nObject: Merge nCache Options (11 fields)
- nCache/Replace Caches/Maya Fluid: Replace Fluid nCache Options (18 fields)
- nCache/Replace Caches/nObject: Replace nCache Options (11 fields)
- nCloth/Create Passive Collider: Make Collide Options (1 fields)
- nCloth/Create nCloth: Create nCloth Options (2 fields)
- nCloth/Delete History: Delete nCloth History Options (1 fields)
- nConstraint/Attract to Matching Mesh: Create Attract to Matching Mesh Constraint Option Box (1 fields)
- nConstraint/Component: Create Component nConstraint Options (3 fields)
- nConstraint/Component to Component: Create Component to Component Constraint Option Box (1 fields)
- nConstraint/Disable Collision: Create Disable Collision Constraint Option Box (1 fields)
- nConstraint/Exclude Collide Pairs: Create Exclude Collision Pair Constraint Option Box (1 fields)
- nConstraint/Force Field: Create Force Field Constraint Option Box (1 fields)
- nConstraint/Point to Surface: Create Point to Surface Constraint Option Box (1 fields)
- nConstraint/Slide on Surface: Create Slide on Surface Constraint Option Box (1 fields)
- nConstraint/Tearable Surface: Create Tearable Surface Constraint Option Box (1 fields)
- nConstraint/Transform Constraint: Create Transform Constraint Option Box (1 fields)
- nConstraint/Weld Adjacent Borders: Create Weld Adjacent Borders Constraint Option Box (1 fields)
- nHair/Create Hair: Create Hair Options (15 fields)
- nHair/Make Selected Curves Dynamic: Make Curves Dynamic Options (5 fields)
- nHair/Modify Curves/Bend: Bend Curves Options (2 fields)
- nHair/Modify Curves/Curl: Curl Curves Options (2 fields)
- nHair/Modify Curves/Scale Curvature: Scale Curvature Options (2 fields)
- nHair/Modify Curves/Smooth: Smooth Curves Options (1 fields)
- nHair/Modify Curves/Straighten: Straighten Curves Options (2 fields)
- nHair/Paint Hair Follicles: Paint Hair Follicles Settings (8 fields)
- nHair/Randomize Follicles: Randomize Follicles Options (1 fields)
- nHair/Transplant Hair: Transplant Hair Options (3 fields)
- nParticles/Create Emitter: Emitter Options (Create) (26 fields)
- nParticles/Create Springs: Spring Options (16 fields)
- nParticles/Emit from Object: Emitter Options (Emit from Object) (26 fields)
- nParticles/Fill Object: Particle Fill Options (11 fields)
- nParticles/Goal: Goal Options (2 fields)
- nParticles/Instancer: Particle Instancer Options (9 fields)
- nParticles/Make Collide: Collision Options (3 fields)
- nParticles/Soft Body: Soft Options (5 fields)

## Option boxes without a kit option window

- Generate/Create Interactive Groom Splines []: kit: mapped
- Mesh Tools/Paint Reduce Weights [Tool Settings]: kit: mapped
- Mesh Tools/Sculpting Tools/Pinch Tool [Tool Settings]: kit: mapped
- Render/Render Current Frame []: kit: mapped
- nCloth/Paint Texture Properties/Bend []: kit: mapped
- nCloth/Paint Texture Properties/Compression []: kit: mapped
- nCloth/Paint Texture Properties/Input Attract []: kit: mapped
- nCloth/Paint Texture Properties/Rest Length Scale []: kit: mapped
- nCloth/Paint Texture Properties/Stretch []: kit: mapped
- Cache/Geometry Cache/Paint Cache Weights Tool [Tool Settings]: kit: unmapped (Maya tool: Paint Cache Weights Tool)
- Control/Redirect [Character Redirection Options]: kit: unmapped
- Create/Adobe(R) Illustrator(R) Object... [Adobe(R) Illustrator(R) Object Options]: kit: unmapped
- Create/Scene Assembly/Assembly Definition... [Assembly Definition Options]: kit: unmapped
- Deform/ML Deformer [ML Deformer Options]: kit: unmapped
- Deform/Wire/Add Holder [Add Wire Holder Options]: kit: unmapped
- Deform/Wrinkle [Tool Settings]: kit: unmapped (Maya tool: Wrinkle Tool)
- Display/NURBS/Custom [Custom NURBS Display Options]: kit: unmapped
- Display/Polygons/Metadata/Visualize Metadata [Metadata Visualization Options]: kit: unmapped
- Effects/Flow/Create Surface Flow [Create Surface Flow Effect Options]: kit: unmapped
- Effects/Lightning [Create Lightning Effect Options]: kit: unmapped
- Fields/Solvers/Initial State/Relax Initial State [Relax Initial State Options]: kit: unmapped
- Fields/Solvers/Volume Axis [Volume Axis Options]: kit: unmapped
- Fluids/2D Container [Create 2D Container with Emitter Options]: kit: unmapped
- Fluids/Add/Edit Contents/Initial States... [Initial States Options]: kit: unmapped
- Fluids/Add/Edit Contents/Paint Fluids Tool [Tool Settings]: kit: unmapped (Maya tool: Paint Fluids Tool)
- Generate/Auto Paint/Paint Grid [Auto Paint Grid]: kit: unmapped
- Generate/Auto Paint/Paint Random [Auto Paint Random]: kit: unmapped
- Generate/Cache/Create New Cache [Create Cache Options]: kit: unmapped
- Generate/Cache/Delete Cache [Delete Cache Options]: kit: unmapped
- Generate/Cache/Export Cache [Export Cache Options]: kit: unmapped
- Generate/Cache/Import Cache [Import Cache Options]: kit: unmapped
- Generate/Cache/Replace Cache [Replace Cache Options]: kit: unmapped
- Generate/Interactive Grooming Tools/Freeze Brush [Tool Settings]: kit: unmapped (Maya tool: Freeze brush tool)
- Generate/Interactive Grooming Tools/Noise Brush [Tool Settings]: kit: unmapped (Maya tool: Noise brush tool)
- Generate/Interactive Grooming Tools/Part Brush [Tool Settings]: kit: unmapped (Maya tool: Part brush tool)
- Generate/Interactive Grooming Tools/Twist Brush [Tool Settings]: kit: unmapped (Maya tool: Twist brush tool)
- Generate/Interactive Grooming Tools/Width Brush [Tool Settings]: kit: unmapped (Maya tool: Width brush tool)
- Generate/Paint Effects Tool [Tool Settings]: kit: unmapped (Maya tool: Paint Effects Tool)
- Generate/Preset Blending [Brush Preset Blend]: kit: unmapped
- Key/Redirect [Character Redirection Options]: kit: unmapped
- Lighting/Shading/Assign Existing Material/Hypershade/lambert1 [Attribute Editor]: kit: unmapped
- Lighting/Shading/Assign Existing Material/Hypershade/openPBR_shader1 [Attribute Editor]: kit: unmapped
- Lighting/Shading/Assign Existing Material/Hypershade/particleCloud1 [Attribute Editor]: kit: unmapped
- Lighting/Shading/Assign Existing Material/Hypershade/standardSurface1 [Attribute Editor]: kit: unmapped
- Mesh Tools/Sculpting Tools/Clone Target Tool [Tool Settings]: kit: unmapped (Maya tool: Clone Target Tool)
- Mesh Tools/Sculpting Tools/Erase Target Tool [Tool Settings]: kit: unmapped (Maya tool: Erase Target Tool)
- Mesh Tools/Sculpting Tools/Imprint Tool [Tool Settings]: kit: unmapped (Maya tool: Imprint Tool)
- Mesh Tools/Sculpting Tools/Mask Target Tool [Tool Settings]: kit: unmapped (Maya tool: Mask Target Tool)
- Mesh Tools/Sculpting Tools/Smooth Target Tool [Tool Settings]: kit: unmapped (Maya tool: Smooth Target Tool)
- Modify/Asset/Assign Template... [Assign Template Options]: kit: unmapped
- Modify/Asset/Export Proxy Asset... [Export Asset Proxy Options]: kit: unmapped
- Modify/Convert/Paint Effects to Curves [Convert Paint Effects to Curve Options]: kit: unmapped
- Modify/Convert/Paint Effects to NURBS [Convert Paint Effects to NURBS Options]: kit: unmapped
- Modify/Convert/Paint Effects to Polygons [Convert Paint Effects to Polygons Options]: kit: unmapped
- Modify/Convert/Subdiv to NURBS [Convert Subdiv to NURBS Options]: kit: unmapped
- Modify/Convert/Texture to Geometry [Texture to Geometry Options]: kit: unmapped
- Modify/Paint Scripts Tool [Tool Settings]: kit: unmapped (Maya tool: Paint Scripts Tool)
- Render/Export Pre-Compositing [Export Pre-Compositing]: kit: unmapped
- Skin/Interactive Bind Skin Tool [Tool Settings]: kit: unmapped (Maya tool: Interactive Skin Binding Tool)
- Surfaces/Birail/Birail 3+ Tool [Birail 3+ Options]: kit: unmapped
- Surfaces/Booleans/Difference Tool [NURBS Boolean Difference Options]: kit: unmapped
- Surfaces/Booleans/Intersection Tool [NURBS Boolean Intersection Options]: kit: unmapped
- Surfaces/Booleans/Union Tool [NURBS Boolean Union Options]: kit: unmapped
- Surfaces/Round Tool [Tool Settings]: kit: unmapped (Maya tool: Round Tool)
- Surfaces/Stitch/Stitch Edges Tool [Tool Settings]: kit: unmapped (Maya tool: Stitch Tool)
- Surfaces/Surface Editing/Surface Editing Tool [Tool Settings]: kit: unmapped (Maya tool: Surface Editing Tool)
- Surfaces/Surface Fillet/Fillet Blend Tool [Fillet Blend Options]: kit: unmapped
- Surfaces/Trim Tool [Tool Settings]: kit: unmapped (Maya tool: Trim Tool)
- Texturing/NURBS Texture Placement Tool [Tool Settings]: kit: unmapped (Maya tool: Texture Placement Tool)
- nCache/Append to Cache []: kit: unmapped
- nCache/Paint Cache Weights Tool [Tool Settings]: kit: unmapped (Maya tool: Paint Cache Weights Tool)
- nCache/Replace Cache Frame []: kit: unmapped
- nCloth/Paint Texture Properties/Bend Angle Dropoff []: kit: unmapped
- nCloth/Paint Texture Properties/Bounce []: kit: unmapped
- nCloth/Paint Texture Properties/Collide Strength []: kit: unmapped
- nCloth/Paint Texture Properties/Damp []: kit: unmapped
- nCloth/Paint Texture Properties/Deformability []: kit: unmapped
- nCloth/Paint Texture Properties/Drag []: kit: unmapped
- nCloth/Paint Texture Properties/Field Magnitude []: kit: unmapped
- nCloth/Paint Texture Properties/Friction []: kit: unmapped
- nCloth/Paint Texture Properties/Lift []: kit: unmapped
- nCloth/Paint Texture Properties/Mass []: kit: unmapped
- nCloth/Paint Texture Properties/Restitution Angle []: kit: unmapped
- nCloth/Paint Texture Properties/Rigidity []: kit: unmapped
- nCloth/Paint Texture Properties/Stickiness []: kit: unmapped
- nCloth/Paint Texture Properties/Tangential Drag []: kit: unmapped
- nCloth/Paint Texture Properties/Thickness []: kit: unmapped
- nCloth/Paint Texture Properties/Wrinkle []: kit: unmapped
- nCloth/Paint Vertex Properties/Bend Angle Dropoff [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Bounce [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Collide Strength [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Damp [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Deformability [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Drag [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Field Magnitude [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Friction [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Lift [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Mass [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Restitution Angle [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Rigidity [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Stickiness [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Tangential Drag [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Thickness [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Wrinkle [Tool Settings]: kit: unmapped (Maya tool: Paint nCloth Attributes Tool)
- nConstraint/Paint Properties by Texture Map/Glue Strength []: kit: unmapped
- nConstraint/Paint Properties by Texture Map/Strength []: kit: unmapped
- nConstraint/Paint Properties by Texture Map/Weight []: kit: unmapped
- nConstraint/Paint Properties by Vertex Map/Glue Strength []: kit: unmapped
- nConstraint/Paint Properties by Vertex Map/Strength []: kit: unmapped
- nConstraint/Paint Properties by Vertex Map/Weight []: kit: unmapped
- nParticles/Particle Tool [Tool Settings]: kit: unmapped (Maya tool: Particle Tool)
- nParticles/nParticle Tool [Tool Settings]: kit: unmapped (Maya tool: Particle Tool)
- Create/Curve Tools/Bezier Curve Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Bezier Tool)
- Create/Curve Tools/Pencil Curve Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Pencil Curve Tool)
- Create/Curve Tools/Three Point Circular Arc [Tool Settings]: tool (kit operator): name differs (Maya tool: Three Point Arc Tool)
- Create/Curve Tools/Two Point Circular Arc [Tool Settings]: tool (kit operator): name differs (Maya tool: Two Point Arc Tool)
- Deform/Paint Membership [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint Set Membership Tool)
- Generate/Interactive Grooming Tools/Clump Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Clump brush tool)
- Generate/Interactive Grooming Tools/Comb Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Comb brush tool)
- Generate/Interactive Grooming Tools/Cut Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Cut brush tool)
- Generate/Interactive Grooming Tools/Density Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Density brush tool)
- Generate/Interactive Grooming Tools/Grab Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Grab brush tool)
- Generate/Interactive Grooming Tools/Length Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Length brush tool)
- Generate/Interactive Grooming Tools/Place Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Place brush tool)
- Generate/Interactive Grooming Tools/Select Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Select brush tool)
- Generate/Interactive Grooming Tools/Smooth Brush [Tool Settings]: tool (kit operator): name differs (Maya tool: Smooth brush tool)
- Mesh Display/Paint Vertex Color Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint Vertex Color Tool)
- Mesh Display/Vertex Normal Edit Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Vertex Normal Edit Tool)
- Mesh Tools/Sculpting Tools/Amplify Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Amplify Tool)
- Mesh Tools/Sculpting Tools/Bulge Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Bulge Tool)
- Mesh Tools/Sculpting Tools/Fill Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Fill Tool)
- Mesh Tools/Sculpting Tools/Flatten Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Flatten Tool)
- Mesh Tools/Sculpting Tools/Foamy Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Foamy Tool)
- Mesh Tools/Sculpting Tools/Freeze Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Freeze Tool)
- Mesh Tools/Sculpting Tools/Grab Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Grab Tool)
- Mesh Tools/Sculpting Tools/Knife Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Knife Tool)
- Mesh Tools/Sculpting Tools/Relax Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Relax Tool)
- Mesh Tools/Sculpting Tools/Repeat Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Repeat Tool)
- Mesh Tools/Sculpting Tools/Scrape Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Scrape Tool)
- Mesh Tools/Sculpting Tools/Sculpt Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Sculpt Tool)
- Mesh Tools/Sculpting Tools/Smear Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Smear Tool)
- Mesh Tools/Sculpting Tools/Smooth Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Smooth Tool)
- Mesh Tools/Sculpting Tools/Spray Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Spray Tool)
- Mesh Tools/Sculpting Tools/Wax Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Wax Tool)
- Modify/Paint Attributes Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint Attributes Tool)
- Modify/Transformation Tools/Move Normal Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Move Normal Tool)
- Modify/Transformation Tools/Proportional Modification Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Proportional Modification Tool)
- Skin/Move Skinned Joints [Tool Settings]: tool (kit operator): name differs (Maya tool: Move Tool)
- Skin/Paint Skin Weights [Skin Tools]: tool (kit operator): name differs (Maya tool: Skin Tools Paint Weights)
- Surfaces/Sculpt Geometry Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Sculpt Geometry Tool)
- Texturing/3D Paint Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: 3D Paint Tool)
- UV/3D Cut and Sew UV Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: 3D Cut and Sew UV Tool)
- nCloth/Paint Vertex Properties/Bend [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Compression [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Input Attract [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Rest Length Scale [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint nCloth Attributes Tool)
- nCloth/Paint Vertex Properties/Stretch [Tool Settings]: tool (kit operator): name differs (Maya tool: Paint nCloth Attributes Tool)
- Create/Curve Tools/CV Curve Tool [Tool Settings]: tool (kit operator): same name (Maya tool: CV Curve Tool)
- Create/Curve Tools/EP Curve Tool [Tool Settings]: tool (kit operator): same name (Maya tool: EP Curve Tool)
- Deform/Paint Weights/Blend Shape [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Blend Shape Weights Tool)
- Deform/Paint Weights/Cluster [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Delta Mush [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Jiggle [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Lattice [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Nonlinear [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Proximity Wrap [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/ShrinkWrap [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Tension [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Texture Deformer [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Paint Weights/Wire [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Deform/Wire [Tool Settings]: tool (kit operator): same name (Maya tool: Wire Tool)
- Mesh Tools/Append to Polygon [Tool Settings]: tool (kit operator): same name (Maya tool: Append To Polygon Tool)
- Mesh Tools/Connect [Tool Settings]: tool (kit operator): same name (Maya tool: Connect)
- Mesh Tools/Create Polygon [Tool Settings]: tool (kit operator): same name (Maya tool: Create Polygon Tool)
- Mesh Tools/Make Hole [Tool Settings]: tool (kit operator): same name (Maya tool: Make Hole Tool)
- Mesh Tools/Paint Transfer Attributes [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Mesh Tools/Quad Draw [Tool Settings]: tool (kit operator): same name (Maya tool: Quad Draw)
- Modify/Snap Together Tool [Tool Settings]: tool (kit operator): same name (Maya tool: Snap Together Tool)
- Skeleton/Create IK Handle [Tool Settings]: tool (kit operator): same name (Maya tool: IK Handle Tool)
- Skeleton/Create IK Spline Handle [Tool Settings]: tool (kit operator): same name (Maya tool: IK Spline Handle Tool)
- Skeleton/Create Joints [Tool Settings]: tool (kit operator): same name (Maya tool: Joint Tool)
- nParticles/Paint Soft Body Weights Tool [Tool Settings]: tool (kit operator): same name (Maya tool: Paint Attributes Tool)
- Mesh Tools/Slide Edge [Tool Settings]: tool: name differs
- UV/3D Grab UV Tool [Tool Settings]: tool: name differs (Maya tool: 3D UV Grab Tool)
- Mesh Tools/Crease Tool [Tool Settings]: tool: same name (Maya tool: Crease Tool)
- Mesh Tools/Insert Edge Loop [Tool Settings]: tool: same name (Maya tool: Insert Edge Loop Tool.)
- Mesh Tools/Multi-Cut [Tool Settings]: tool: same name (Maya tool: Multi-Cut)
- Mesh Tools/Target Weld [Tool Settings]: tool: same name (Maya tool: Target Weld Tool)
- Mesh/Smooth Proxy/Crease Tool [Tool Settings]: tool: same name (Maya tool: Crease Tool)
- Modify/Transformation Tools/Move Tool [Tool Settings]: tool: same name (Maya tool: Move Tool)
- Modify/Transformation Tools/Rotate Tool [Tool Settings]: tool: same name (Maya tool: Rotate Tool)
- Modify/Transformation Tools/Scale Tool [Tool Settings]: tool: same name (Maya tool: Scale Tool)
- Modify/Transformation Tools/Universal Manipulator [Tool Settings]: tool: same name (Maya tool: Universal Manipulator)

## Window / editor / tool items

- Audio/Adjust Volume: Maya nothing visible; kit: mapped -> kit op allset.open_editor
- Audio/Import Audio Clip to Time Editor...: Maya nothing visible; kit: mapped -> kit op allset.import_audio
- Audio/Import Audio...: Maya nothing visible; kit: mapped -> kit op allset.import_audio
- Audio/Mute: Maya nothing visible; kit: mapped -> kit op wm.context_toggle
- Cache/Alembic Cache/About Alembic...: Maya nothing visible; kit: mapped -> kit op wm.url_open
- Cache/GPU Cache/Refresh All...: Maya nothing visible; kit: mapped -> kit op allset.uirest_c_gpu_cache_refresh
- Cache/Geometry Cache/Import Cache...: Maya nothing visible; kit: mapped -> kit op wm.alembic_import
- Control/Attribute Editor: Maya nothing visible; kit: mapped -> kit op allset.character_attributes
- Create/Polygon Primitives/Exit On Completion: Maya nothing visible; kit: mapped -> kit prop addon_prefs.exit_on_completion
- Create/Polygon Primitives/Interactive Creation: Maya nothing visible; kit: mapped -> kit prop addon_prefs.interactive_creation
- Deform/Dynamic Geometry Attributes...: Maya nothing visible; kit: mapped -> kit op allset.open_editor
- Deform/Pose Space Deformation/Pose Editor: Maya Pose Editor; kit: mapped -> kit op allset.pose_editor
- Display/Animation/IK Handle Size...: Maya IK Handle Display Scale; kit: mapped -> kit op allset.uirest_c_ik_handle_size
- Display/Frame All in All Views: Maya nothing visible; kit: mapped -> kit op allset.frame_all_views
- Display/Frame Selection in All Views: Maya nothing visible; kit: mapped -> kit op allset.frame_all_views
- Display/Frame Selection with Children in All Views: Maya nothing visible; kit: mapped -> kit op allset.frame_all_views
- Display/Hide/Camera Manipulators: Maya nothing visible; kit: mapped -> kit op allset.manipulators_display
- Display/Hide/Light Manipulators: Maya nothing visible; kit: mapped -> kit op allset.manipulators_display
- Display/Show/Camera Manipulators: Maya nothing visible; kit: mapped -> kit op allset.manipulators_display
- Display/Show/Light Manipulators: Maya nothing visible; kit: mapped -> kit op allset.manipulators_display
- Edit/Copy: Maya nothing visible; kit: mapped -> kit v3d view3d.copybuffer
- Edit/Cut: Maya nothing visible; kit: mapped -> kit op allset.cut
- Edit/Paste: Maya nothing visible; kit: mapped -> kit v3d allset.paste
- Edit/Recent Commands List: Maya Recent Commands; kit: mapped -> kit menu ALLSET_MT_recent_commands
- Edit/Repeat: Maya nothing visible; kit: mapped -> kit op allset.repeat_last
- File/Reference Editor: Maya Reference Editor; kit: mapped -> kit op allset.reference_editor
- Key/Attribute Editor: Maya nothing visible; kit: mapped -> kit op allset.character_attributes
- Mesh Display/Color Set Editor: Maya Color Set Editor; kit: mapped -> kit op allset.open_editor
- Mesh Display/Edit Assigned Set: Maya nothing visible; kit: mapped -> kit op allset.bake_set_edit
- Mesh Display/Modify Current Set: Maya nothing visible; kit: mapped -> kit op allset.color_set_modify
- Mesh Tools/Paint Reduce Weights: Maya nothing visible; kit: mapped -> kit op allset.uirest_c_paint_reduce_weights
- Mesh Tools/Sculpting Tools/Smooth Tool: Maya nothing visible; kit: mapped -> kit op allset.sculpt_tool
- Modify/Transformation Tools/Default Object Manipulator/Move: Maya nothing visible; kit: mapped -> kit op allset.default_manip
- Modify/Transformation Tools/Default Object Manipulator/None: Maya nothing visible; kit: mapped -> kit op allset.default_manip
- Modify/Transformation Tools/Default Object Manipulator/Rotate: Maya nothing visible; kit: mapped -> kit op allset.default_manip
- Modify/Transformation Tools/Default Object Manipulator/Scale: Maya nothing visible; kit: mapped -> kit op allset.default_manip
- Modify/Transformation Tools/Default Object Manipulator/Transform: Maya nothing visible; kit: mapped -> kit op allset.default_manip
- Playback/Render Current Frame: Maya Render View; kit: mapped -> kit op allset.render
- Playback/Render Settings: Maya Render Settings; kit: mapped -> kit op allset.render_settings
- Playback/Set Range to/Preferences: Maya nothing visible; kit: mapped -> kit op allset.maya_preferences
- Render/Redo Previous IPR Render: Maya Render View; kit: mapped -> kit op allset.ipr_toggle
- Render/Redo Previous Render: Maya Render View; kit: mapped -> kit op allset.render
- Render/Render Current Frame: Maya Render View; kit: mapped -> kit op allset.render
- Render/Show Batch Render: Maya nothing visible; kit: mapped -> kit op render.view_show
- Select/Use Constraints...: Maya Polygon Selection Constraints; kit: mapped -> kit op allset.uirest_c_selection_constraints
- Skeleton/Enable IK/FK Control: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_ik_fk_control
- Skin/Bake Deformation to Skin Weights...: Maya Bake Deformer Tool; kit: mapped -> kit op allset.bake_deformation
- Skin/Skin Tools...: Maya Skin Tools; kit: mapped -> kit op allset.skin_tools
- UV/Best Plane: Maya nothing visible; kit: mapped -> kit op allset.uv_planar
- UV/UV Editor: Maya UV Toolkit, UV Editor; kit: mapped -> kit op allset.open_editor
- UV/UV Set Editor: Maya UV Set Editor; kit: mapped -> kit op allset.open_editor
- Visualize/Create Turntable...: Maya nothing visible; kit: mapped -> kit op allset.create_turntable
- Visualize/Ghosting Editor: Maya Ghosting Editor; kit: mapped -> kit op allset.opt_ghosting_editor
- Visualize/Motion Trail Editor: Maya Motion Trail Editor; kit: mapped -> kit op allset.motion_trail_editor
- Visualize/Time Slider Bookmarks/Bookmark Manager: Maya Bookmark Manager; kit: mapped -> kit op allset.bookmark_manager
- Visualize/Time Slider Bookmarks/Edit: Maya nothing visible; kit: mapped -> kit op allset.bookmark_edit
- Visualize/Time Slider Bookmarks/Show Bookmarks: Maya nothing visible; kit: mapped -> kit prop addon_prefs.show_time_slider_bookmarks
- Visualize/Time Slider Bookmarks/Unframe: Maya nothing visible; kit: mapped -> kit op allset.playback_range_anim
- Windows/Animation Editors/Dope Sheet: Maya Dope Sheet; kit: mapped -> kit op allset.open_editor
- Windows/Animation Editors/Expression Editor: Maya Expression Editor; kit: mapped -> kit op allset.open_editor
- Windows/Animation Editors/Ghosting Editor: Maya Ghosting Editor; kit: mapped -> kit op allset.opt_ghosting_editor
- Windows/Animation Editors/Graph Editor: Maya Graph Editor; kit: mapped -> kit op allset.open_editor
- Windows/Animation Editors/HumanIK: Maya Human IK; kit: mapped -> kit menu ALLSET_MT_rigify
- Windows/Animation Editors/Motion Trail Editor: Maya Motion Trail Editor; kit: mapped -> kit op allset.motion_trail_editor
- Windows/Animation Editors/Pose Editor: Maya Pose Editor; kit: mapped -> kit op allset.pose_editor
- Windows/Animation Editors/Quick Rig: Maya Quick Rig, MotionMaker Editor, Human IK; kit: mapped -> kit op allset.quick_rig
- Windows/Animation Editors/Sequencer: Maya Sequencer; kit: mapped -> kit op allset.open_editor
- Windows/Animation Editors/Shape Editor: Maya Shape Editor; kit: mapped -> kit op allset.shape_editor
- Windows/Animation Editors/Time Editor: Maya Time Editor; kit: mapped -> kit op allset.open_editor
- Windows/Animation Editors/Trax Editor: Maya Trax Editor; kit: mapped -> kit op allset.open_editor
- Windows/Content Browser: Maya Content Browser; kit: mapped -> kit op allset.open_editor
- Windows/General Editors/Attribute Editor: Maya Attribute Editor; kit: mapped -> kit v3d allset.dock_show
- Windows/General Editors/Attribute Spread Sheet: Maya Attribute Spread Sheet; kit: mapped -> kit op allset.open_editor
- Windows/General Editors/Channel Box / Layer Editor: Maya Channel Box / Layer Editor; kit: mapped -> kit v3d allset.dock_show
- Windows/General Editors/Channel Control: Maya Channel Control; kit: mapped -> kit op allset.uirest_c_channel_control
- Windows/General Editors/Command Shell: Maya Command Shell; kit: mapped -> kit op allset.open_editor
- Windows/General Editors/Component Editor: Maya Component Editor; kit: mapped -> kit op allset.component_editor
- Windows/General Editors/Connection Editor: Maya Connection Editor ; kit: mapped -> kit op allset.connection_editor
- Windows/General Editors/Display Layer Editor: Maya Channel Box / Layer Editor; kit: mapped -> kit v3d allset.dock_show
- Windows/General Editors/File Path Editor: Maya File Path Editor; kit: mapped -> kit op allset.open_editor
- Windows/General Editors/Namespace Editor: Maya Namespace Editor; kit: mapped -> kit op allset.uirest_c_namespace_editor
- Windows/General Editors/Script Editor: Maya Script Editor; kit: mapped -> kit op allset.script_editor
- Windows/General Editors/Tool Settings: Maya Tool Settings; kit: mapped -> kit op allset.editor_toggle
- Windows/General Editors/Viewport: Maya nothing visible; kit: mapped -> kit op allset.viewport_window
- Windows/Home: Maya nothing visible; kit: mapped -> kit op wm.splash
- Windows/Modeling Editors/Modeling Toolkit: Maya Modeling Toolkit; kit: mapped -> kit v3d allset.dock_show
- Windows/Modeling Editors/UV Editor: Maya UV Toolkit, UV Editor; kit: mapped -> kit op allset.open_editor
- Windows/Node Editor: Maya Node Editor; kit: mapped -> kit op allset.open_editor
- Windows/Outliner: Maya Outliner; kit: mapped -> kit op allset.panel_show
- Windows/Relationship Editors/Animation Layers: Maya Relationship Editor; kit: mapped -> kit v3d allset.dock_show
- Windows/Relationship Editors/Character Sets: Maya Relationship Editor; kit: mapped -> kit v3d allset.character_editor
- Windows/Relationship Editors/Deformer Sets: Maya Relationship Editor; kit: mapped -> kit op allset.open_editor
- Windows/Relationship Editors/Display Layers: Maya Relationship Editor; kit: mapped -> kit v3d allset.dock_show
- Windows/Relationship Editors/Dynamic Relationships: Maya Dynamic Relationships Editor; kit: mapped -> kit op allset.open_editor
- Windows/Relationship Editors/Light Linking/Light-Centric: Maya Relationship Editor; kit: mapped -> kit op allset.open_editor
- Windows/Relationship Editors/Light Linking/Object-Centric: Maya Relationship Editor; kit: mapped -> kit op allset.open_editor
- Windows/Relationship Editors/Sets: Maya Relationship Editor; kit: mapped -> kit op allset.open_editor
- Windows/Rendering Editors/Hypershade: Maya Hypershade; kit: mapped -> kit op allset.hypershade
- Windows/Rendering Editors/Light Editor: Maya Light Editor, Property Editor - Light Editor; kit: mapped -> kit op allset.light_editor
- Windows/Rendering Editors/Render Settings: Maya Render Settings; kit: mapped -> kit op allset.render_settings
- Windows/Rendering Editors/Render Setup: Maya Property Editor - Render Setup, Render Setup; kit: mapped -> kit op allset.open_editor
- Windows/Rendering Editors/Render View: Maya Render View; kit: mapped -> kit op render.view_show
- Windows/Rendering Editors/Rendering Flags: Maya Rendering Flags; kit: mapped -> kit op allset.open_editor
- Windows/Rendering Editors/Shading Group Attributes: Maya nothing visible; kit: mapped -> kit v3d allset.material_attributes
- Windows/Settings/Preferences/Color Settings: Maya Colors; kit: mapped -> kit op allset.color_settings
- Windows/Settings/Preferences/Hotkey Editor: Maya Hotkey Editor; kit: mapped -> kit op allset.hotkey_editor
- Windows/Settings/Preferences/Marking Menu Editor: Maya Marking Menus; kit: mapped -> kit op allset.marking_menu_editor
- Windows/Settings/Preferences/Plug-in Manager: Maya Plug-in Manager; kit: mapped -> kit op screen.userpref_show
- Windows/Settings/Preferences/Preferences: Maya Preferences; kit: mapped -> kit op allset.maya_preferences
- Windows/Settings/Preferences/Shelf Editor: Maya Shelf Editor; kit: mapped -> kit op allset.shelf_editor_open
- Windows/UI Elements/Command Line: Maya nothing visible; kit: mapped -> kit prop addon_prefs.show_command_line
- Windows/UI Elements/Help Line: Maya nothing visible; kit: mapped -> kit prop addon_prefs.show_help_line
- Windows/UI Elements/Hide All UI Elements: Maya nothing visible; kit: mapped -> kit v3d screen.screen_full_area
- Windows/UI Elements/Range Slider: Maya nothing visible; kit: mapped -> kit op allset.range_slider_toggle
- Windows/UI Elements/Restore UI Elements: Maya nothing visible; kit: mapped -> kit op allset.ui_elements
- Windows/UI Elements/Shelf: Maya nothing visible; kit: mapped -> kit op allset.shelf_strip_toggle
- Windows/UI Elements/Show All UI Elements: Maya Command Line, Help Line, Range Slider, Shelf, Status Line, Time Slider, Tool Box; kit: mapped -> kit op allset.ui_elements
- Windows/UI Elements/Status Line: Maya nothing visible; kit: mapped -> kit prop addon_prefs.show_status_line
- Windows/UI Elements/Tool Box: Maya nothing visible; kit: mapped -> kit op allset.toolbox_toggle
- nCache/Edit Oversampling or Cache Settings...: Maya Attribute Editor; kit: mapped -> kit op allset.open_editor
- nCloth/Paint Texture Properties/Bend: Maya nothing visible; kit: mapped -> kit op allset.uirest_c_ncloth_paint_texture
- nCloth/Paint Texture Properties/Compression: Maya nothing visible; kit: mapped -> kit op allset.uirest_c_ncloth_paint_texture
- nCloth/Paint Texture Properties/Input Attract: Maya nothing visible; kit: mapped -> kit op allset.uirest_c_ncloth_paint_texture
- nCloth/Paint Texture Properties/Rest Length Scale: Maya nothing visible; kit: mapped -> kit op allset.uirest_c_ncloth_paint_texture
- nCloth/Paint Texture Properties/Stretch: Maya nothing visible; kit: mapped -> kit op allset.uirest_c_ncloth_paint_texture
- Audio/Waveform Display/Bottom: Maya nothing visible; kit: unmapped
- Audio/Waveform Display/Centered: Maya nothing visible; kit: unmapped
- Audio/Waveform Display/Top: Maya nothing visible; kit: unmapped
- Cache/Geometry Cache/Paint Cache Weights Tool: Maya tool tool Paint Cache Weights Tool; kit: unmapped
- Control/Set Current Character Set/Character Set Editor: Maya Relationship Editor; kit: unmapped
- Control/Set Current Character Set/None: Maya nothing visible; kit: unmapped
- Create/Cameras/Multi Stereo Rig: Maya nothing visible; kit: unmapped
- Create/Measure Tools/Arc Length Tool: Maya tool tool Arc Length Tool; kit: unmapped
- Create/Measure Tools/Parameter Tool: Maya tool tool Parameter Tool; kit: unmapped
- Create/NURBS Primitives/Exit On Completion: Maya nothing visible; kit: unmapped
- Create/NURBS Primitives/Interactive Creation: Maya nothing visible; kit: unmapped
- Curves/Edit Curve Tool: Maya tool tool Edit Curve Tool; kit: unmapped
- Deform/Blend Shape/Edit Normalization Groups: Maya nothing visible; kit: unmapped
- Deform/Edit Membership Tool: Maya tool tool Edit Membership Tool; kit: unmapped
- Deform/Jiggle/Jiggle Disk Cache Attributes: Maya Attribute Editor; kit: unmapped
- Deform/Wrinkle: Maya tool tool Wrinkle Tool; kit: unmapped
- Display/Heads Up Display/Cache: Maya nothing visible; kit: unmapped
- Display/Heads Up Display/Current Asset: Maya nothing visible; kit: unmapped
- Display/Object Display/Fast Interaction: Maya nothing visible; kit: unmapped
- Display/Polygons/Limit to Selected: Maya nothing visible; kit: unmapped
- Display/Polygons/Metadata/Visualize Metadata: Maya nothing visible; kit: unmapped
- Display/Rendering/Paint Effects Mesh Display: Maya nothing visible; kit: unmapped
- Display/Rendering/Stroke Display Quality/0%: Maya nothing visible; kit: unmapped
- Display/Rendering/Stroke Display Quality/100%: Maya nothing visible; kit: unmapped
- Display/Rendering/Stroke Display Quality/25%: Maya nothing visible; kit: unmapped
- Display/Rendering/Stroke Display Quality/50%: Maya nothing visible; kit: unmapped
- Display/Rendering/Stroke Display Quality/75%: Maya nothing visible; kit: unmapped
- Display/Rendering/Stroke Display Quality/Custom...: Maya Stroke Display Quality; kit: unmapped
- Effects/Get Effects Asset...: Maya Content Browser; kit: unmapped
- File/ATOM/Create ATOM Template...: Maya Maya Atom Template Options; kit: unmapped
- File/ATOM/Export Animation...: Maya Maya Atom Exporter Options; kit: unmapped
- File/ATOM/Import Animation...: Maya Maya Atom Importer Options; kit: unmapped
- Fluids/Add/Edit Contents/Initial States...: Maya Content Browser; kit: unmapped
- Fluids/Add/Edit Contents/Paint Fluids Tool: Maya tool tool Paint Fluids Tool; kit: unmapped
- Fluids/Get Example.../Fluid: Maya Content Browser; kit: unmapped
- Fluids/Get Example.../Ocean/Pond: Maya Content Browser; kit: unmapped
- Generate/Auto Paint/Paint Grid: Maya nothing visible; kit: unmapped
- Generate/Auto Paint/Paint Random: Maya nothing visible; kit: unmapped
- Generate/Get Brush...: Maya Content Browser; kit: unmapped
- Generate/Get Settings from Selected Stroke: Maya nothing visible; kit: unmapped
- Generate/Make Paintable: Maya nothing visible; kit: unmapped
- Generate/Mesh Quality Attributes: Maya Paint Effects Mesh Quality; kit: unmapped
- Generate/Paint Effects Globals: Maya Paint Effects Globals; kit: unmapped
- Generate/Paint Effects Tool: Maya tool tool Paint Effects Tool; kit: unmapped
- Generate/Paint on Paintable Objects: Maya nothing visible; kit: unmapped
- Generate/Paint on View Plane: Maya nothing visible; kit: unmapped
- Generate/Preset Blending: Maya nothing visible; kit: unmapped
- Generate/Reset Template Brush: Maya nothing visible; kit: unmapped
- Generate/Save Brush Preset...: Maya Save Brush Preset; kit: unmapped
- Generate/Select Brush/Stroke Names Containing...: Maya Select Brush/Stroke Names Containing...; kit: unmapped
- Generate/Share One Brush: Maya nothing visible; kit: unmapped
- Generate/Template Brush Settings...: Maya Paint Effects Brush Settings; kit: unmapped
- Key/Set Current Character Set/Character Set Editor: Maya Relationship Editor; kit: unmapped
- Key/Set Current Character Set/None: Maya nothing visible; kit: unmapped
- Mesh Tools/Sculpting Tools/Clone Target Tool: Maya tool tool Clone Target Tool; kit: unmapped
- Mesh Tools/Sculpting Tools/Erase Target Tool: Maya tool tool Erase Target Tool; kit: unmapped
- Mesh Tools/Sculpting Tools/Imprint Tool: Maya tool tool Imprint Tool; kit: unmapped
- Mesh Tools/Sculpting Tools/Mask Target Tool: Maya tool tool Mask Target Tool; kit: unmapped
- Mesh Tools/Sculpting Tools/Smooth Target Tool: Maya tool tool Smooth Target Tool; kit: unmapped
- Modify/Asset/Export Proxy Asset...: Maya nothing visible; kit: unmapped
- Modify/Convert/Paint Effects to Curves: Maya nothing visible; kit: unmapped
- Modify/Convert/Paint Effects to NURBS: Maya nothing visible; kit: unmapped
- Modify/Convert/Paint Effects to Polygons: Maya nothing visible; kit: unmapped
- Modify/Paint Scripts Tool: Maya tool tool Paint Scripts Tool; kit: unmapped
- Playback/Cached Playback/Cached Playback: Maya nothing visible; kit: unmapped
- Playback/Cached Playback/Cached Playback preferences: Maya nothing visible; kit: unmapped
- Playback/Cached Playback/Color preferences: Maya nothing visible; kit: unmapped
- Playback/Cached Playback/Evaluation Cache: Maya nothing visible; kit: unmapped
- Playback/Cached Playback/Flush cache: Maya nothing visible; kit: unmapped
- Playback/Cached Playback/Viewport Hardware Cache: Maya nothing visible; kit: unmapped
- Playback/Cached Playback/Viewport Software Cache: Maya nothing visible; kit: unmapped
- Render/Cancel Batch Render: Maya nothing visible; kit: unmapped
- Render/Create Backburner Job...: Maya BackBurner for Maya; kit: unmapped
- Render/Export Pre-Compositing: Maya nothing visible; kit: unmapped
- Render/Run Render Diagnostics: Maya nothing visible; kit: unmapped
- Render/Test Resolution/10% Settings (96x54): Maya nothing visible; kit: unmapped
- Render/Test Resolution/110% Settings (1056x594): Maya nothing visible; kit: unmapped
- Render/Test Resolution/125% Settings (1200x675): Maya nothing visible; kit: unmapped
- Render/Test Resolution/150% Settings (1440x810): Maya nothing visible; kit: unmapped
- Render/Test Resolution/25% Settings (240x135): Maya nothing visible; kit: unmapped
- Render/Test Resolution/50% Settings (480x270): Maya nothing visible; kit: unmapped
- Render/Test Resolution/75% Settings (720x405): Maya nothing visible; kit: unmapped
- Render/Test Resolution/Camera Panel: Maya nothing visible; kit: unmapped
- Render/Test Resolution/Render Settings (960x540): Maya nothing visible; kit: unmapped
- Skin/Interactive Bind Skin Tool: Maya tool tool Interactive Skin Binding Tool; kit: unmapped
- Stereo/Editors/Custom Multi Rig...: Maya nothing visible; kit: unmapped
- Stereo/Editors/Custom Stereo Rig...: Maya nothing visible; kit: unmapped
- Surfaces/Birail/Birail 3+ Tool: Maya tool tool Birail 3+ Tool; kit: unmapped
- Surfaces/Booleans/Difference Tool: Maya tool tool NURBS Boolean Difference Tool; kit: unmapped
- Surfaces/Booleans/Intersection Tool: Maya tool tool NURBS Boolean Intersection Tool; kit: unmapped
- Surfaces/Booleans/Union Tool: Maya tool tool NURBS Boolean Union Tool; kit: unmapped
- Surfaces/Round Tool: Maya tool tool Round Tool; kit: unmapped
- Surfaces/Stitch/Stitch Edges Tool: Maya tool tool Stitch Tool; kit: unmapped
- Surfaces/Surface Editing/Surface Editing Tool: Maya tool tool Surface Editing Tool; kit: unmapped
- Surfaces/Surface Fillet/Fillet Blend Tool: Maya tool tool Fillet Blend Tool; kit: unmapped
- Surfaces/Trim Tool: Maya tool tool Trim Tool; kit: unmapped
- Texturing/Create PSD Network...: Maya nothing visible; kit: unmapped
- Texturing/Edit PSD Network...: Maya nothing visible; kit: unmapped
- Texturing/NURBS Texture Placement Tool: Maya tool tool Texture Placement Tool; kit: unmapped
- Toon/Assign Paint Effects Brush to Toon Lines: Maya nothing visible; kit: unmapped
- Toon/Get Toon Example...: Maya Content Browser; kit: unmapped
- Toon/Paint Line Attributes/Border Color: Maya nothing visible; kit: unmapped
- Toon/Paint Line Attributes/Crease Color: Maya nothing visible; kit: unmapped
- Toon/Paint Line Attributes/Line Offset: Maya nothing visible; kit: unmapped
- Toon/Paint Line Attributes/Line Opacity: Maya nothing visible; kit: unmapped
- Toon/Paint Line Attributes/Line Width: Maya nothing visible; kit: unmapped
- Toon/Paint Line Attributes/Profile Color: Maya nothing visible; kit: unmapped
- Windows/Animation Editors/MotionMaker Editor: Maya nothing visible; kit: unmapped
- Windows/Autodesk Assistant: Maya nothing visible; kit: unmapped
- Windows/General Editors/Adobe(R) After Effects(R) Live Link: Maya AE Live Link; kit: unmapped
- Windows/General Editors/Asset Editor: Maya Asset Editor; kit: unmapped
- Windows/General Editors/Evaluation Toolkit: Maya Evaluation Toolkit; kit: unmapped
- Windows/General Editors/Profiler: Maya Profiler; kit: unmapped
- Windows/Minimize Application: Maya nothing visible; kit: unmapped
- Windows/Modeling Editors/Crease Sets: Maya nothing visible; kit: unmapped
- Windows/Modeling Editors/Paint Effects: Maya Paint Effects tool Paint Effects Tool; kit: unmapped
- Windows/Raise Application Windows: Maya nothing visible; kit: unmapped
- Windows/Raise Main Window: Maya nothing visible; kit: unmapped
- Windows/Relationship Editors/Camera Sets: Maya Relationship Editor; kit: unmapped
- Windows/Relationship Editors/Partitions: Maya Relationship Editor; kit: unmapped
- Windows/Relationship Editors/Render Pass Sets: Maya Relationship Editor; kit: unmapped
- Windows/Relationship Editors/UV Linking/Hair/UV: Maya Relationship Editor; kit: unmapped
- Windows/Relationship Editors/UV Linking/Paint Effects/UV: Maya Relationship Editor; kit: unmapped
- Windows/Relationship Editors/UV Linking/Texture-Centric: Maya Relationship Editor; kit: unmapped
- Windows/Relationship Editors/UV Linking/UV-Centric: Maya Relationship Editor; kit: unmapped
- Windows/Rendering Editors/Custom Stereo Rig Editor: Maya Custom Stereo Rig Editor; kit: unmapped
- Windows/Settings/Preferences/Panel Editor: Maya Panels; kit: unmapped
- Windows/UI Elements/Cut Slider: Maya Cut Slider; kit: unmapped
- Windows/UI Elements/Time Slider: Maya nothing visible; kit: unmapped
- nCache/Attach Cache...: Maya nothing visible; kit: unmapped
- nCache/Paint Cache Weights Tool: Maya tool tool Paint Cache Weights Tool; kit: unmapped
- nCloth/Get nCloth Example...: Maya Content Browser; kit: unmapped
- nCloth/Paint Texture Properties/Bend Angle Dropoff: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Bounce: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Collide Strength: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Damp: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Deformability: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Drag: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Field Magnitude: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Friction: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Lift: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Mass: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Restitution Angle: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Rigidity: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Stickiness: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Tangential Drag: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Thickness: Maya nothing visible; kit: unmapped
- nCloth/Paint Texture Properties/Wrinkle: Maya nothing visible; kit: unmapped
- nCloth/Paint Vertex Properties/Bend Angle Dropoff: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Bounce: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Collide Strength: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Damp: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Deformability: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Drag: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Field Magnitude: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Friction: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Lift: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Mass: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Restitution Angle: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Rigidity: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Stickiness: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Tangential Drag: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Thickness: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nCloth/Paint Vertex Properties/Wrinkle: Maya tool tool Paint nCloth Attributes Tool; kit: unmapped
- nConstraint/Paint Properties by Texture Map/Glue Strength: Maya nothing visible; kit: unmapped
- nConstraint/Paint Properties by Texture Map/Strength: Maya nothing visible; kit: unmapped
- nConstraint/Paint Properties by Texture Map/Weight: Maya nothing visible; kit: unmapped
- nConstraint/Paint Properties by Vertex Map/Glue Strength: Maya nothing visible; kit: unmapped
- nConstraint/Paint Properties by Vertex Map/Strength: Maya nothing visible; kit: unmapped
- nConstraint/Paint Properties by Vertex Map/Weight: Maya nothing visible; kit: unmapped
- nConstraint/nConstraint Membership Tool: Maya tool tool nConstraint Membership Tool; kit: unmapped
- nHair/Add Paint Effects Output to Hair: Maya nothing visible; kit: unmapped
- nHair/Assign Paint Effects Brush to Hair: Maya nothing visible; kit: unmapped
- nHair/Get Hair Example...: Maya Content Browser; kit: unmapped
- nHair/Paint Hair Textures/Baldness: Maya nothing visible; kit: unmapped
- nHair/Paint Hair Textures/Hair Color: Maya nothing visible; kit: unmapped
- nHair/Paint Hair Textures/Specular Color: Maya nothing visible; kit: unmapped
- nParticles/Create Options/Balls: Maya nothing visible; kit: unmapped
- nParticles/Create Options/Cloud: Maya nothing visible; kit: unmapped
- nParticles/Create Options/Point: Maya nothing visible; kit: unmapped
- nParticles/Create Options/Thick Cloud: Maya nothing visible; kit: unmapped
- nParticles/Create Options/Water: Maya nothing visible; kit: unmapped
- nParticles/Get nParticle Example...: Maya Content Browser; kit: unmapped
- nParticles/Particle Collision Event Editor: Maya Particle Collision Event Editor; kit: unmapped
- nParticles/Particle Tool: Maya tool tool Particle Tool; kit: unmapped
- nParticles/Sprite Wizard...: Maya nothing visible; kit: unmapped
- nParticles/nParticle Tool: Maya tool tool Particle Tool; kit: unmapped
- Cache/Alembic Cache/Reference Alembic...: Maya ; maya: modal / hang
- Cache/Alembic Cache/Replace Alembic...: Maya ; maya: modal / hang
- Cache/GPU Cache/Export All...: Maya ; maya: modal / hang
- Cache/GPU Cache/Export Selection...: Maya ; maya: modal / hang
- Cache/GPU Cache/Import...: Maya ; maya: modal / hang
- Create/Scene Assembly/Assembly Definition...: Maya ; maya: modal / hang
- Create/Scene Assembly/Assembly Reference...: Maya ; maya: modal / hang
- File/Assign Offline File...: Maya ; maya: modal / hang
- Modify/Asset/Assign Template...: Maya ; maya: modal / hang
- Modify/Prefix Hierarchy Names...: Maya ; maya: modal / hang
- Skin/Export Weight Maps...: Maya ; maya: modal / hang
- Skin/Import Weights Maps...: Maya ; maya: modal / hang
- Windows/Settings/Preferences/ML Toolkit: Maya ; maya: modal / hang
- Audio/Delete Sounds/No sounds available: Maya ; maya: no command
- Audio/No sounds available: Maya ; maya: no command
- Display/Rendering/Camera/Light Manipulator/Select Camera or Light: Maya ; maya: no command
- Edit/Delete by Type/Sounds/No sounds available: Maya ; maya: no command
- Mesh Display/Assign Existing Set/No bakesets defined: Maya ; maya: no command
- Control/Set Current Character Set: Maya ; maya: not in menus
- Key/Set Current Character Set: Maya ; maya: not in menus
- Mesh Tools/Hide Modeling Toolkit: Maya ; maya: not in menus
- Render/Render Using: Maya ; maya: not in menus
- Render/Test Resolution: Maya ; maya: not in menus
- Stereo/Create/Multi Stereo Rig: Maya ; maya: not in menus
- Windows/General Editors/Hypergraph: Maya ; maya: not in menus
- Windows/LookdevX Graph Editor: Maya ; maya: not in menus
- Windows/Output Window: Maya ; maya: not in menus
- Windows/USD Layer Editor: Maya ; maya: not in menus
- Windows/Workspaces: Maya ; maya: not in menus
- Deform/Paint Membership: Maya tool tool Paint Set Membership Tool; tool (kit operator): name differs -> kit op paint.weight_paint_toggle
- Deform/Paint Weights/Blend Shape: Maya tool tool Paint Blend Shape Weights Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Cluster: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Delta Mush: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Jiggle: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Lattice: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Nonlinear: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Proximity Wrap: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/ShrinkWrap: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Tension: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Texture Deformer: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Deform/Paint Weights/Wire: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op allset.paint_deformer_weights
- Mesh Display/Paint Vertex Color Tool: Maya tool tool Paint Vertex Color Tool; tool (kit operator): name differs -> kit op paint.vertex_paint_toggle
- Mesh Display/Vertex Normal Edit Tool: Maya tool tool Vertex Normal Edit Tool; tool (kit operator): name differs -> kit v3d transform.rotate_normal
- Mesh Tools/Sculpting Tools/Amplify Tool: Maya tool tool Amplify Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Bulge Tool: Maya tool tool Bulge Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Fill Tool: Maya tool tool Fill Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Flatten Tool: Maya tool tool Flatten Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Foamy Tool: Maya tool tool Foamy Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Freeze Tool: Maya tool tool Freeze Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Grab Tool: Maya tool tool Grab Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Knife Tool: Maya tool tool Knife Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Pinch Tool: Maya tool tool Pinch Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Relax Tool: Maya tool tool Relax Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Repeat Tool: Maya tool tool Repeat Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Scrape Tool: Maya tool tool Scrape Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Sculpt Tool: Maya tool tool Sculpt Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Smear Tool: Maya tool tool Smear Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Spray Tool: Maya tool tool Spray Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Mesh Tools/Sculpting Tools/Wax Tool: Maya tool tool Wax Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Modify/Paint Attributes Tool: Maya tool tool Paint Attributes Tool; tool (kit operator): name differs -> kit op paint.weight_paint_toggle
- Modify/Transformation Tools/Move Normal Tool: Maya tool tool Move Normal Tool; tool (kit operator): name differs -> kit v3d transform.shrink_fatten
- Modify/Transformation Tools/Proportional Modification Tool: Maya tool tool Proportional Modification Tool; tool (kit operator): name differs -> kit op wm.context_toggle
- Select/Shortest Edge Path Tool: Maya tool tool Select Shortest Edge Path Tool; tool (kit operator): name differs -> kit op mesh.shortest_path_select
- Skin/Paint Skin Weights: Maya Skin Tools tool Skin Tools Paint Weights; tool (kit operator): name differs -> kit op allset.paint_skin_weights
- Surfaces/Sculpt Geometry Tool: Maya tool tool Sculpt Geometry Tool; tool (kit operator): name differs -> kit op allset.sculpt_tool
- Texturing/3D Paint Tool: Maya tool tool 3D Paint Tool; tool (kit operator): name differs -> kit op paint.texture_paint_toggle
- Visualize/Blue Pencil: Maya Blue Pencil tool Blue Pencil; tool (kit operator): name differs -> kit v3d wm.tool_set_by_id
- nCloth/Paint Vertex Properties/Bend: Maya tool tool Paint nCloth Attributes Tool; tool (kit operator): name differs -> kit op allset.ncloth_paint_vertex
- nCloth/Paint Vertex Properties/Compression: Maya tool tool Paint nCloth Attributes Tool; tool (kit operator): name differs -> kit op allset.ncloth_paint_vertex
- nCloth/Paint Vertex Properties/Input Attract: Maya tool tool Paint nCloth Attributes Tool; tool (kit operator): name differs -> kit op allset.ncloth_paint_vertex
- nCloth/Paint Vertex Properties/Rest Length Scale: Maya tool tool Paint nCloth Attributes Tool; tool (kit operator): name differs -> kit op allset.ncloth_paint_vertex
- nCloth/Paint Vertex Properties/Stretch: Maya tool tool Paint nCloth Attributes Tool; tool (kit operator): name differs -> kit op allset.ncloth_paint_vertex
- nHair/Paint Hair Follicles: Maya Paint Hair Follicles Settings tool Paint Scripts Tool; tool (kit operator): name differs -> kit op allset.paint_hair_follicles
- nHair/Scale Hair Tool: Maya tool; tool (kit operator): name differs -> kit op allset.groom_brush
- Create/Curve Tools/Pencil Curve Tool: Maya tool tool Pencil Curve Tool; tool (kit operator): same name -> kit op allset.pencil_curve
- Curves/Add Points Tool: Maya tool tool Add Points Tool; tool (kit operator): same name -> kit v3d allset.add_points
- Mesh Tools/Paint Transfer Attributes: Maya tool tool Paint Attributes Tool; tool (kit operator): same name -> kit op allset.uirest_c_paint_transfer_weights
- Mesh Tools/Quad Draw: Maya tool tool Quad Draw; tool (kit operator): same name -> kit op allset.quad_draw_start
- Modify/Align Tool: Maya tool tool Align Tool; tool (kit operator): same name -> kit op allset.align_tool
- Modify/Snap Together Tool: Maya tool tool Snap Together Tool; tool (kit operator): same name -> kit op allset.snap_together
- Modify/Transformation Tools/Show Manipulator Tool: Maya tool tool Show Manipulator Tool; tool (kit operator): same name -> kit v3d allset.show_manipulator
- Modify/Transformation Tools/Type Manipulator: Maya tool tool Type Manipulator; tool (kit operator): same name -> kit v3d allset.type_manipulator
- UV/3D Cut and Sew UV Tool: Maya tool tool 3D Cut and Sew UV Tool; tool (kit operator): same name -> kit op allset.cut_sew_tool_set
- nParticles/Paint Soft Body Weights Tool: Maya tool tool Paint Attributes Tool; tool (kit operator): same name -> kit op allset.uirest_c_paint_soft_body_weights
- Modify/Transformation Tools/Move/Rotate/Scale Tool: Maya tool tool Move/Rotate/Scale Tool; tool: name differs -> kit tool builtin.transform
- UV/3D Grab UV Tool: Maya tool tool 3D UV Grab Tool; tool: name differs -> kit op wm.tool_set_by_id
- Modify/Transformation Tools/Move Tool: Maya tool tool Move Tool; tool: same name -> kit tool builtin.move
- Modify/Transformation Tools/Rotate Tool: Maya tool tool Rotate Tool; tool: same name -> kit tool builtin.rotate
- Modify/Transformation Tools/Scale Tool: Maya tool tool Scale Tool; tool: same name -> kit tool builtin.scale
- Modify/Transformation Tools/Universal Manipulator: Maya tool tool Universal Manipulator; tool: same name -> kit tool allset.universal_manip

## Tools field by field

GUI Maya's Tool Settings of every tool a menu item / option box starts (all frames open; `tool_settings_record.py`, plus the context command's query flags) against the kit's Tool Settings after the same item (`blender_tool_record.py`: the kit dock and Tool panels drawn into a recording layout, the operator a modal tool runs). Rows of the frames every tool shares (selection, soft selection, symmetry) are counted too.

Tools: 102; Maya fields 1826, found in the kit 736 (40%), same default 674.

### 3D Cut and Sew UV Tool (polyCutUV): 1/7 fields, kit 3D Cut and Sew UV Tool
- items: UV/3D Cut and Sew UV Tool [box]; UV/3D Cut and Sew UV Tool
- missing in kit: Distance:, Symmetry:, Loop Speed:, Show checker map, Show texture borders, Show UV shell coloring

### 3D Paint Tool (art3dPaint): 2/36 fields, kit Brush Tool
- items: Texturing/3D Paint Tool [box]; Texturing/3D Paint Tool
- missing in kit: Rotate to stroke, Opacity:, Opacity:, Flood:, Artisan:, Paint Effects:, Blend mode:, Clone brush mode:, Blur intensity:, Attribute to paint:, Update on stroke, Save texture on stroke, Extend seam color, Solo as diffuse, Screen projection, Reflection, Reflection axis:, Stamp spacing:, Stamp depth:, Stylus pressure, Artisan pressure:, Pressure map 1:, Pressure min 1:, Pressure max 1:, Pressure map 2:, Pressure min 2:, Pressure max 2:, Pressure map 3:, Pressure min 3:, Pressure max 3:, Draw outline, Draw outline while painting, Draw brush feedback, Show wireframe
- default differs: Radius (U): (Maya ['1.0000'], kit 75); Radius (L): (Maya ['0.0010'], kit 75)

### 3D UV Grab Tool (sculptMeshCache): 2/16 fields, kit Select Tool
- items: UV/3D Grab UV Tool [box]; UV/3D Grab UV Tool
- missing in kit: Size:, Size Units:, Strength:, Lock Shell Border, Spacing, Steady Stroke, Distance:, Snap to grid, Min Brush Size:, Min Brush Strength:, Orient brush to surface, Show frozen/masked, Show, Alpha
- default differs: Type: (Maya ['Surface/Volume'], kit Empty)

### Add Points Tool (defaultTool): 0/0 fields, kit Select Tool
- items: Curves/Add Points Tool

### Align Tool (defaultTool): 8/8 fields, kit Select Tool
- items: Modify/Align Tool
- default differs: Camera-based selection (Maya [True], kit False)

### Amplify Tool (sculptMeshCache): 33/33 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Amplify Tool [box]; Mesh Tools/Sculpting Tools/Amplify Tool
- default differs: Invert (Maya [False], kit True); Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Append To Polygon Tool (polyAppend): 6/6 fields, kit Append To Polygon Tool
- items: Mesh Tools/Append to Polygon [box]

### Arc Length Tool (defaultTool): 0/0 fields, kit unmapped
- items: Create/Measure Tools/Arc Length Tool

### Bezier Tool (curveBezier): 0/0 fields, kit Select Tool
- items: Create/Curve Tools/Bezier Curve Tool [box]

### Birail 3+ Tool (birail3): 0/0 fields, kit unmapped
- items: Surfaces/Birail/Birail 3+ Tool

### Blue Pencil (bpDraw): 2/14 fields, kit Annotate Tool
- items: Visualize/Blue Pencil
- missing in kit: Size:, Opacity:, Enable tablet pressure for size, Interpolation:, Enable tablet pressure for opacity, Interpolation:, Interpolation:, Pre frames:, Post frames:, Enable Color Override, Offset frames by:, Move to next frame

### Bulge Tool (sculptMeshCache): 30/30 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Bulge Tool [box]; Mesh Tools/Sculpting Tools/Bulge Tool
- default differs: Invert (Maya [False], kit True); Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Clone Target Tool (sculptMeshCache): 0/34 fields, kit unmapped
- items: Mesh Tools/Sculpting Tools/Clone Target Tool [box]; Mesh Tools/Sculpting Tools/Clone Target Tool
- missing in kit: Size:, Size Units:, Strength:, Invert, Symmetry:, Blend Shape Source:, Target Source:, Clone Method:, Hide Source, Spacing, Buildup:, Steady Stroke, Distance:, Type:, Snap to grid, Min Brush Size:, Min Brush Strength:, Use Stamp, Orient to stroke, Flip horizontally, Flip vertically, Draw Method:, Randomize, Rotation:, Scale:, X Position:, Y Position:, Strength:, Horizontal Flip, Vertical Flip, Orient brush to surface, Show frozen/masked, Show, Alpha

### Clump brush tool (xgmIGBrush): 0/23 fields, kit Brush Tool
- items: Generate/Interactive Grooming Tools/Clump Brush [box]
- missing in kit: Size:, Strength:, Collide with Meshes:, Collision Distance:, Invert Frozen Effect:, Selection Mode:, Clump Intensity:, Preserve Length:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Comb brush tool (xgmIGBrush): 0/22 fields, kit Brush Tool
- items: Generate/Interactive Grooming Tools/Comb Brush [box]
- missing in kit: Size:, Strength:, Collide with Meshes:, Collision Distance:, Invert Frozen Effect:, Lock Selection:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Connect (modelingToolkit): 0/1 fields, kit Connect Tool
- items: Mesh Tools/Connect [box]
- missing in kit: Connect

### Crease Tool (polyCrease): 2/2 fields, kit Crease Tool
- items: Mesh/Smooth Proxy/Crease Tool [box]; Mesh Tools/Crease Tool [box]

### Create Polygon Tool (polyCreateFacet): 5/5 fields, kit Create Polygon Tool
- items: Mesh Tools/Create Polygon [box]

### Cut brush tool (xgmIGBrush): 0/11 fields, kit Brush Tool
- items: Generate/Interactive Grooming Tools/Cut Brush [box]
- missing in kit: Size:, Invert Frozen Effect:, Cut Mode:, Min Remaining Length:, Filter Back Faces:, Back Face Cutoff Angle:, Overall Color Intensity:, Preselection Highlight:, Show Frozen:, Symmetry:, Tolerance:

### Density brush tool (xgmIGBrush): 0/14 fields, kit Density Tool
- items: Generate/Interactive Grooming Tools/Density Brush [box]
- missing in kit: Size:, Strength:, Paint Operation:, Value:, Max Density:, Interpolate:, Interpolate From:, Smoothness, Initial Length:, Falloff Type:, Snap to grid, Flood:, Symmetry:, Tolerance:

### EP Curve Tool (curveEP): 2/2 fields, kit Select Tool
- items: Create/Curve Tools/EP Curve Tool [box]

### Edit Curve Tool (surfaceEditor): 0/1 fields, kit unmapped
- items: Curves/Edit Curve Tool
- missing in kit: Tangent manip. size:

### Edit Membership Tool (defaultTool): 0/0 fields, kit unmapped
- items: Deform/Edit Membership Tool

### Erase Target Tool (sculptMeshCache): 0/29 fields, kit unmapped
- items: Mesh Tools/Sculpting Tools/Erase Target Tool [box]; Mesh Tools/Sculpting Tools/Erase Target Tool
- missing in kit: Size:, Size Units:, Strength:, Symmetry:, Spacing, Buildup:, Steady Stroke, Distance:, Type:, Snap to grid, Min Brush Size:, Min Brush Strength:, Use Stamp, Orient to stroke, Flip horizontally, Flip vertically, Draw Method:, Randomize, Rotation:, Scale:, X Position:, Y Position:, Strength:, Horizontal Flip, Vertical Flip, Orient brush to surface, Show frozen/masked, Show, Alpha

### Fill Tool (sculptMeshCache): 32/32 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Fill Tool [box]; Mesh Tools/Sculpting Tools/Fill Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Fillet Blend Tool (blend): 0/0 fields, kit unmapped
- items: Surfaces/Surface Fillet/Fillet Blend Tool

### Flatten Tool (sculptMeshCache): 32/32 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Flatten Tool [box]; Mesh Tools/Sculpting Tools/Flatten Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Foamy Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Foamy Tool [box]; Mesh Tools/Sculpting Tools/Foamy Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Freeze Tool (sculptMeshCache): 31/31 fields, kit Mask Tool
- items: Mesh Tools/Sculpting Tools/Freeze Tool [box]; Mesh Tools/Sculpting Tools/Freeze Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 100.0)

### Freeze brush tool (xgmIGBrush): 0/18 fields, kit unmapped
- items: Generate/Interactive Grooming Tools/Freeze Brush [box]
- missing in kit: Size:, Strength:, Unfreeze:, Brush Mode:, Operation:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Preselection Highlight:, Show Frozen:, Symmetry:, Tolerance:

### Grab Tool (sculptMeshCache): 15/15 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Grab Tool [box]; Mesh Tools/Sculpting Tools/Grab Tool

### Grab brush tool (xgmIGBrush): 0/22 fields, kit Brush Tool
- items: Generate/Interactive Grooming Tools/Grab Brush [box]
- missing in kit: Size:, Strength:, Collide with Meshes:, Collision Distance:, Invert Frozen Effect:, Preserve Length:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### IK Handle Tool (ikHandle): 8/8 fields, kit Select Tool
- items: Skeleton/Create IK Handle [box]

### IK Spline Handle Tool (ikSplineHandle): 9/9 fields, kit Select Tool
- items: Skeleton/Create IK Spline Handle [box]

### Imprint Tool (sculptMeshCache): 0/30 fields, kit unmapped
- items: Mesh Tools/Sculpting Tools/Imprint Tool [box]; Mesh Tools/Sculpting Tools/Imprint Tool
- missing in kit: Size:, Size Units:, Strength:, Invert, Direction:, Symmetry:, Spacing, Steady Stroke, Distance:, Type:, Snap to grid, Min Brush Size:, Min Brush Strength:, Use Stamp, Orient to stroke, Flip horizontally, Flip vertically, Draw Method:, Randomize, Rotation:, Scale:, X Position:, Y Position:, Strength:, Horizontal Flip, Vertical Flip, Orient brush to surface, Show frozen/masked, Show, Alpha

### Insert Edge Loop Tool. (polySelectEdit): 8/8 fields, kit Insert Edge Loop Tool
- items: Mesh Tools/Insert Edge Loop [box]

### Interactive Skin Binding Tool (skinBind): 0/7 fields, kit unmapped
- items: Skin/Interactive Bind Skin Tool [box]; Skin/Interactive Bind Skin Tool
- missing in kit: Sort:, Reflection:, Reflection space:, Reflection axis:, Tolerance:, Display:, Display Weights:

### Joint Tool (jointTool): 26/26 fields, kit Select Tool
- items: Skeleton/Create Joints [box]

### Knife Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Knife Tool [box]; Mesh Tools/Sculpting Tools/Knife Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Length brush tool (xgmIGBrush): 0/24 fields, kit Brush Tool
- items: Generate/Interactive Grooming Tools/Length Brush [box]
- missing in kit: Size:, Strength:, Invert Frozen Effect:, Operation:, Selection Mode:, Increment:, Min Length:, Max Length:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Make Hole Tool (polyMergeFacet): 1/1 fields, kit Select Tool
- items: Mesh Tools/Make Hole [box]

### Mask Target Tool (sculptMeshCache): 0/31 fields, kit unmapped
- items: Mesh Tools/Sculpting Tools/Mask Target Tool [box]; Mesh Tools/Sculpting Tools/Mask Target Tool
- missing in kit: Size:, Size Units:, Strength:, Invert, Paint Method:, Symmetry:, Spacing, Buildup:, Steady Stroke, Distance:, Type:, Snap to grid, Min Brush Size:, Min Brush Strength:, Use Stamp, Orient to stroke, Flip horizontally, Flip vertically, Draw Method:, Randomize, Rotation:, Scale:, X Position:, Y Position:, Strength:, Horizontal Flip, Vertical Flip, Orient brush to surface, Show frozen/masked, Show, Alpha

### Move Normal Tool (manipMove): 13/43 fields, kit Select Tool
- items: Modify/Transformation Tools/Move Normal Tool [box]; Modify/Transformation Tools/Move Normal Tool
- missing in kit: Axis Orientation:, Orientation, Pin Component Pivot, Bake Pivot Orientation, Show Orientation Handle, Pivot Reset:, Transform Constraint:, Step Snap:, Preserve Children:, Preserve UVs:, Tweak Mode:, Update [UVN] triad:, Automatically Orient Joints, Orient Joint to World:, Primary Axis:, Secondary Axis:, Secondary Axis World Orientation:, Auto orient secondary axis, Retain component spacing, Face center, Vertex, Interpolation:, Viewport color:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:, Shift+Drag to Extrude Components, Shift+Drag to Duplicate Objects, Geometry Type:
- default differs: Camera-based selection (Maya [True], kit False); Falloff radius: (Maya ['5.00'], kit 1.0)

### Move Tool (manipMove): 29/42 fields, kit Move Tool
- items: Modify/Transformation Tools/Move Tool [box]; Skin/Move Skinned Joints [box]; Modify/Transformation Tools/Move Tool
- missing in kit: Pivot Reset:, Orient Joint to World:, Primary Axis:, Secondary Axis:, Secondary Axis World Orientation:, Auto orient secondary axis, Vertex, Interpolation:, Viewport color:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:
- default differs: Camera-based selection (Maya [True], kit False); Falloff radius: (Maya ['5.00'], kit 1.0)

### Move/Rotate/Scale Tool (defaultTool): 0/0 fields, kit Transform Tool
- items: Modify/Transformation Tools/Move/Rotate/Scale Tool

### Multi-Cut (modelingToolkit): 7/13 fields, kit Multi-Cut Tool
- items: Mesh Tools/Multi-Cut [box]
- missing in kit: Force Cage + Smooth, Wireframe Overlay:, Mesh Color:, Mesh Alpha:, Surface Offset:, Snap to Backfaces:

### NURBS Boolean Difference Tool (nurbsBooleanSubtract): 0/0 fields, kit unmapped
- items: Surfaces/Booleans/Difference Tool

### NURBS Boolean Intersection Tool (nurbsBooleanIntersect): 0/0 fields, kit unmapped
- items: Surfaces/Booleans/Intersection Tool

### NURBS Boolean Union Tool (nurbsBooleanUnion): 0/0 fields, kit unmapped
- items: Surfaces/Booleans/Union Tool

### Noise brush tool (xgmIGBrush): 0/26 fields, kit unmapped
- items: Generate/Interactive Grooming Tools/Noise Brush [box]
- missing in kit: Size:, Strength:, Collide with Meshes:, Collision Distance:, Invert Frozen Effect:, Brush Mode:, Frequency:, Magnitude:, Correlation:, Preserve Length:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Paint Attributes Tool (artAttr): 7/41 fields, kit Brush Tool
- items: Modify/Paint Attributes Tool [box]; Mesh Tools/Paint Transfer Attributes [box]; Deform/Paint Weights/Delta Mush [box]; Deform/Paint Weights/Tension [box]; Deform/Paint Weights/Proximity Wrap [box]; Deform/Paint Weights/Lattice [box] ...
- missing in kit: Accumulate opacity, Paint operation:, Lower, Upper, Clamp values:, Vector index:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Update continuously, Pressure mapping:, Reassign attribute maps, Import value:, Export value:, Image format:, Keep aspect ratio, Map size X:, Map size Y:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Color feedback, Min color:, Max color:
- default differs: Radius(U): (Maya ['1.0000'], kit 100); Radius(L): (Maya ['0.0010'], kit 100); Stylus pressure (Maya [True], kit False)

### Paint Blend Shape Weights Tool (artAttrBlendShape): 0/40 fields, kit Select Tool
- items: Deform/Paint Weights/Blend Shape [box]; Deform/Paint Weights/Blend Shape
- missing in kit: Radius(U):, Radius(L):, Opacity:, Accumulate opacity, Rotate to stroke, Paint operation:, Value:, Min/Max value:, Lower, Upper, Clamp values:, Color Ramp:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Stylus pressure, Pressure mapping:, Reassign attribute maps, Import value:, Export value:, Image format:, Keep aspect ratio, Map size X:, Map size Y:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Color feedback, Min color:, Max color:

### Paint Cache Weights Tool (artAttrCache): 0/34 fields, kit unmapped
- items: nCache/Paint Cache Weights Tool [box]; Cache/Geometry Cache/Paint Cache Weights Tool [box]; nCache/Paint Cache Weights Tool; Cache/Geometry Cache/Paint Cache Weights Tool
- missing in kit: Radius(U):, Radius(L):, Opacity:, Rotate to stroke, Paint operation:, Value:, Min/Max value:, Lower, Upper, Clamp values:, Color Ramp:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Stylus pressure, Pressure mapping:, Reassign attribute maps, Import value:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Color feedback, Min color:, Max color:

### Paint Effects Tool (paintEffects): 0/13 fields, kit unmapped
- items: Generate/Paint Effects Tool [box]; Windows/Modeling Editors/Paint Effects; Generate/Paint Effects Tool
- missing in kit: Draw as mesh, Paint at depth, Display quality:, Surface offset:, Pressure map 1:, Pressure min 1:, Pressure max 1:, Pressure map 2:, Pressure min 2:, Pressure max 2:, Pressure map 3:, Pressure min 3:, Pressure max 3:

### Paint Fluids Tool (artFluidAttr): 0/34 fields, kit unmapped
- items: Fluids/Add/Edit Contents/Paint Fluids Tool [box]; Fluids/Add/Edit Contents/Paint Fluids Tool
- missing in kit: Radius(U):, Radius(L):, Opacity:, Rotate to stroke, Auto set initial state, Paintable attributes:, Velocity direction:, Specified:, Paint operation:, Value:, Min/Max value:, Lower, Upper, Clamp values:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth (3D):, Stylus pressure, Pressure mapping:, Reassign attribute maps, Import value:, Export value:, Image format:, Keep aspect ratio, Map size X:, Map size Y:, Shaded display:, Draw velocity, Draw outline, Draw outline while painting, Draw brush feedback

### Paint Scripts Tool (artUserPaint): 0/48 fields, kit Selection Paint Tool
- items: Modify/Paint Scripts Tool [box]; nHair/Paint Hair Follicles [box]; Modify/Paint Scripts Tool; nHair/Paint Hair Follicles
- missing in kit: Radius(U):, Radius(L):, Opacity:, Accumulate opacity, Rotate to stroke, Paint operation:, Value:, Min/Max value:, Lower, Upper, Clamp values:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Stylus pressure, Pressure mapping:, Reassign attribute maps, Import value:, Export value:, Image format:, Keep aspect ratio, Map size X:, Map size Y:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Color feedback, Min color:, Max color:, Tool setup cmd: ...

### Paint Set Membership Tool (artSetPaint): 5/25 fields, kit Brush Tool
- items: Deform/Paint Membership [box]; Deform/Paint Membership
- missing in kit: Set to modify:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Pressure mapping:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Color feedback, Display active vertices
- default differs: Radius(U): (Maya ['1.0000'], kit 2.0); Radius(L): (Maya ['0.0010'], kit 2.0); Stylus pressure (Maya [True], kit False)

### Paint Vertex Color Tool (artAttrColorPerVertex): 2/45 fields, kit Brush Tool
- items: Mesh Display/Paint Vertex Color Tool [box]; Mesh Display/Paint Vertex Color Tool
- missing in kit: Opacity:, Accumulate opacity, Rotate to stroke, Operation:, Paint:, Channels:, Alpha value:, Lower, Upper, Clamp values:, Alpha min/max value:, Lower, Upper, Alpha clamp values:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Stylus pressure, Pressure mapping:, Reassign attribute maps, Import value:, Export value:, Image format:, Keep aspect ratio, Map size X:, Map size Y:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Automatic vertex color display ...
- default differs: Radius(U): (Maya ['1.0000'], kit 75); Radius(L): (Maya ['0.0010'], kit 75)

### Paint nCloth Attributes Tool (artAttrNCloth): 0/35 fields, kit Select Tool
- items: nCloth/Paint Vertex Properties/Bounce [box]; nCloth/Paint Vertex Properties/Collide Strength [box]; nCloth/Paint Vertex Properties/Field Magnitude [box]; nCloth/Paint Vertex Properties/Friction [box]; nCloth/Paint Vertex Properties/Stickiness [box]; nCloth/Paint Vertex Properties/Thickness [box] ...
- missing in kit: Radius(U):, Radius(L):, Opacity:, Rotate to stroke, Paint Attribute, Paint operation:, Value:, Min/Max value:, Lower, Upper, Clamp values:, Color Ramp:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Stylus pressure, Pressure mapping:, Reassign attribute maps, Import value:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Color feedback, Min color:, Max color:

### Paint nComponent Attributes Tool (artAttrNComponent): 0/35 fields, kit unmapped
- items: nConstraint/Paint Properties by Vertex Map/Strength [box]; nConstraint/Paint Properties by Vertex Map/Glue Strength [box]; nConstraint/Paint Properties by Vertex Map/Weight [box]
- missing in kit: Radius(U):, Radius(L):, Opacity:, Rotate to stroke, Paint Attribute, Paint operation:, Value:, Min/Max value:, Lower, Upper, Clamp values:, Color Ramp:, Screen projection, Reflection, Reflection about origin, Reflection axis:, Stamp spacing:, Stamp depth:, Stylus pressure, Pressure mapping:, Reassign attribute maps, Import value:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale, Color feedback, Min color:, Max color:

### Parameter Tool (defaultTool): 0/0 fields, kit unmapped
- items: Create/Measure Tools/Parameter Tool

### Part brush tool (xgmIGBrush): 0/22 fields, kit unmapped
- items: Generate/Interactive Grooming Tools/Part Brush [box]
- missing in kit: Size:, Strength:, Collide with Meshes:, Collision Distance:, Invert Frozen Effect:, Axis:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Particle Tool (dynParticle): 0/16 fields, kit unmapped
- items: nParticles/nParticle Tool [box]; nParticles/Particle Tool [box]; nParticles/nParticle Tool; nParticles/Particle Tool
- missing in kit: Particle name:, Solver, Conserve:, Number of particles:, Maximum radius:, Sketch particles, Sketch interval:, Create particle grid, Particle spacing:, Placement:, X, Y, Z, X, Y, Z

### Pencil Curve Tool (curveSketch): 0/1 fields, kit ok
- items: Create/Curve Tools/Pencil Curve Tool [box]; Create/Curve Tools/Pencil Curve Tool
- missing in kit: Curve degree:

### Pinch Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Pinch Tool
- default differs: Invert (Maya [False], kit True); Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Place brush tool (xgmIGBrush): 0/8 fields, kit Add Tool
- items: Generate/Interactive Grooming Tools/Place Brush [box]
- missing in kit: Size:, Remove:, Interpolate:, Interpolate From:, Smoothness, Initial Length:, Symmetry:, Tolerance:

### Proportional Modification Tool (propMod): 0/6 fields, kit Select Tool
- items: Modify/Transformation Tools/Proportional Modification Tool [box]; Modify/Transformation Tools/Proportional Modification Tool
- missing in kit: Modification type:, Modification falloff:, Distance cutoff:, X, Y, Z

### Quad Draw (modelingToolkit): 9/9 fields, kit Quad Draw Tool
- items: Mesh Tools/Quad Draw [box]; Mesh Tools/Quad Draw

### Relax Tool (sculptMeshCache): 30/30 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Relax Tool [box]; Mesh Tools/Sculpting Tools/Relax Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 100.0)

### Repeat Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Repeat Tool [box]; Mesh Tools/Sculpting Tools/Repeat Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Rotate Tool (manipRotate): 0/36 fields, kit ok
- items: Create/Curve Tools/CV Curve Tool [box]; Modify/Transformation Tools/Rotate Tool [box]; Deform/Wire [box]; Modify/Transformation Tools/Rotate Tool
- missing in kit: Axis Orientation:, Position, Orientation, Pin Component Pivot, Bake Pivot Orientation, Show Orientation Handle, Pivot Reset:, Rotate Center:, Modify Translation, Transform Constraint:, Step Snap:, Preserve Children:, Preserve UVs:, Tweak Mode:, Free Rotate:, Selection Style:, Camera-based selection, Camera-based selection, Automatic camera-based selection, Highlight backfaces, Highlight nearest component, Highlight affected, Selection Constraint:, Soft Select:, Falloff mode:, Falloff radius:, Interpolation:, Viewport color:, Symmetry:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:, Shift+Drag to Extrude Components, Shift+Drag to Duplicate Objects, Geometry Type:

### Scale Tool (manipScale): 28/35 fields, kit Scale Tool
- items: Modify/Transformation Tools/Scale Tool [box]; Modify/Transformation Tools/Scale Tool
- missing in kit: Pivot Reset:, Interpolation:, Viewport color:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:
- default differs: Camera-based selection (Maya [True], kit False); Falloff radius: (Maya ['5.00'], kit 1.0)

### Scrape Tool (sculptMeshCache): 32/32 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Scrape Tool [box]; Mesh Tools/Sculpting Tools/Scrape Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Sculpt Geometry Tool (artPutty): 1/34 fields, kit Brush Tool
- items: Surfaces/Sculpt Geometry Tool [box]; Surfaces/Sculpt Geometry Tool
- missing in kit: Radius(U):, Radius(L):, Opacity:, Accumulate opacity, Rotate to stroke, Auto smooth, Smooth strength:, Reference vector:, Max. displacement:, Seam/Pole tolerance:, Update on each stroke, Update on each stroke, Screen projection, Reflection, Reflection about origin, Reflection axis:, Invert reference vector, Stamp spacing:, Stamp depth:, Pressure mapping:, Reassign attribute maps, Import value:, Draw brush, Draw brush while painting, Draw brush tangent outline, Draw brush affected vertices, Draw brush feedback, Show wireframe, R, G, B, Display color as greyscale, Display alpha as greyscale

### Sculpt Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Sculpt Tool [box]; Mesh Tools/Sculpting Tools/Sculpt Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Select Shortest Edge Path Tool (polyShortestPath): 0/0 fields, kit Select Tool
- items: Select/Shortest Edge Path Tool

### Select brush tool (xgmIGBrush): 0/14 fields, kit Selection Paint Tool
- items: Generate/Interactive Grooming Tools/Select Brush [box]
- missing in kit: Size:, Deselect:, Selection Type:, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Overall Color Intensity:, Selection Highlight:, Preselection Highlight:, Show Frozen:, Symmetry:, Tolerance:

### Show Manipulator Tool (showManip): 0/0 fields, kit Select Tool
- items: Surfaces/Stitch/Stitch Edges Tool [box]; Deform/Paint Weights/Cluster [box]; Modify/Transformation Tools/Show Manipulator Tool

### Skin Tools Paint Weights (ngst2PaintContext): 0/0 fields, kit Select Tool
- items: Skin/Paint Skin Weights [box]; Skin/Paint Skin Weights

### Smear Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Smear Tool [box]; Mesh Tools/Sculpting Tools/Smear Tool
- default differs: Invert (Maya [False], kit True); Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Smooth Target Tool (sculptMeshCache): 0/29 fields, kit unmapped
- items: Mesh Tools/Sculpting Tools/Smooth Target Tool [box]; Mesh Tools/Sculpting Tools/Smooth Target Tool
- missing in kit: Size:, Size Units:, Strength:, Symmetry:, Spacing, Buildup:, Steady Stroke, Distance:, Type:, Snap to grid, Min Brush Size:, Min Brush Strength:, Use Stamp, Orient to stroke, Flip horizontally, Flip vertically, Draw Method:, Randomize, Rotation:, Scale:, X Position:, Y Position:, Strength:, Horizontal Flip, Vertical Flip, Orient brush to surface, Show frozen/masked, Show, Alpha

### Smooth Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Smooth Tool [box]
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 100.0)

### Smooth brush tool (xgmIGBrush): 0/24 fields, kit Brush Tool
- items: Generate/Interactive Grooming Tools/Smooth Brush [box]
- missing in kit: Size:, Strength:, Collide with Meshes:, Collision Distance:, Invert Frozen Effect:, Brush Mode:, Smooth Curvature:, Preserve Length:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Snap Together Tool (snapTogetherTool): 12/18 fields, kit Select Tool
- items: Modify/Snap Together Tool [box]; Modify/Snap Together Tool
- missing in kit: Interpolation:, Viewport color:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:
- default differs: Camera-based selection (Maya [True], kit False); Soft Select: (Maya [False], kit True); Falloff radius: (Maya ['5.00'], kit 1.0)

### Spray Tool (sculptMeshCache): 31/31 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Spray Tool [box]; Mesh Tools/Sculpting Tools/Spray Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Stitch Tool (stitchSrf): 0/10 fields, kit unmapped
- items: Surfaces/Stitch/Stitch Edges Tool
- missing in kit: Position, Tangent, Weighting on edge1:, Weighting on edge2:, Samples along edge:, Cascade stitch nodes, Keep original, Curve range:, Rebuild, Output geometry:

### Surface Editing Tool (surfaceEditor): 0/36 fields, kit unmapped
- items: Surfaces/Surface Editing/Surface Editing Tool [box]; Surfaces/Surface Editing/Surface Editing Tool
- missing in kit: Axis Orientation:, Position, Orientation, Pin Component Pivot, Bake Pivot Orientation, Show Orientation Handle, Pivot Reset:, Rotate Center:, Modify Translation, Transform Constraint:, Step Snap:, Preserve Children:, Preserve UVs:, Tweak Mode:, Free Rotate:, Selection Style:, Camera-based selection, Camera-based selection, Automatic camera-based selection, Highlight backfaces, Highlight nearest component, Highlight affected, Selection Constraint:, Soft Select:, Falloff mode:, Falloff radius:, Interpolation:, Viewport color:, Symmetry:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:, Shift+Drag to Extrude Components, Shift+Drag to Duplicate Objects, Geometry Type:

### Target Weld Tool (targetWeldContext): 2/2 fields, kit Target Weld Tool
- items: Mesh Tools/Target Weld [box]

### Texture Placement Tool (texturePlacement): 0/1 fields, kit unmapped
- items: Texturing/NURBS Texture Placement Tool [box]; Texturing/NURBS Texture Placement Tool
- missing in kit: Modify texture

### Three Point Arc Tool (threePointArc): 2/2 fields, kit Select Tool
- items: Create/Curve Tools/Three Point Circular Arc [box]

### Trim Tool (trim): 0/18 fields, kit unmapped
- items: Surfaces/Trim Tool [box]; Surfaces/Trim Tool
- missing in kit: Selection Style:, Camera-based selection, Camera-based selection, Automatic camera-based selection, Highlight backfaces, Highlight nearest component, Highlight affected, Selection Constraint:, Soft Select:, Falloff mode:, Falloff radius:, Interpolation:, Viewport color:, Symmetry:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:

### Twist brush tool (xgmIGBrush): 0/26 fields, kit unmapped
- items: Generate/Interactive Grooming Tools/Twist Brush [box]
- missing in kit: Size:, Strength:, Invert Frozen Effect:, Brush Mode:, Selection Mode:, Align to Surface:, Degrees per Stroke:, Min Angle:, Max Angle:, Flood Mode:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Two Point Arc Tool (twoPointArc): 2/2 fields, kit Select Tool
- items: Create/Curve Tools/Two Point Circular Arc [box]

### Type Manipulator (typeTRSTool): 13/35 fields, kit Select Tool
- items: Modify/Transformation Tools/Type Manipulator
- missing in kit: Axis Orientation:, Orientation, Pin Component Pivot, Bake Pivot Orientation, Show Orientation Handle, Pivot Reset:, Scale Center:, Transform Constraint:, Step Snap:, Preserve Children:, Preserve UVs:, Tweak Mode:, Prevent Negative Scale:, Interpolation:, Viewport color:, Tolerance:, Preserve seam:, Seam Tolerance:, Allow partial symmetry:, Shift+Drag to Extrude Components, Shift+Drag to Duplicate Objects, Geometry Type:
- default differs: Camera-based selection (Maya [True], kit False); Soft Select: (Maya [False], kit True); Falloff radius: (Maya ['5.00'], kit 1.0)

### Universal Manipulator (xformManipulator): 2/2 fields, kit Universal Manipulator Tool
- items: Modify/Transformation Tools/Universal Manipulator [box]; Modify/Transformation Tools/Universal Manipulator
- default differs: Transform space: (Maya ['Local'], kit World); Rotate around: (Maya ['Center'], kit Pivot)

### Vertex Normal Edit Tool (polyVertexNormalEdit): 0/1 fields, kit Select Tool
- items: Mesh Display/Vertex Normal Edit Tool [box]; Mesh Display/Vertex Normal Edit Tool
- missing in kit: Rotate axis:

### Wax Tool (sculptMeshCache): 33/33 fields, kit Brush Tool
- items: Mesh Tools/Sculpting Tools/Wax Tool [box]; Mesh Tools/Sculpting Tools/Wax Tool
- default differs: Distance: (Maya ['4.0000'], kit 75); Strength: (Maya ['0.000'], kit 15.0)

### Width brush tool (xgmIGBrush): 0/23 fields, kit unmapped
- items: Generate/Interactive Grooming Tools/Width Brush [box]
- missing in kit: Size:, Strength:, Invert Frozen Effect:, Brush Mode:, Increment:, Min Width:, Max Width:, Falloff Type:, Snap to grid, Volume Search Radius:, Volume Center Offset:, Offset Hotkey Interval:, Filter Back Faces:, Back Face Cutoff Angle:, Falloff Start Angle:, Overall Color Intensity:, Brush Falloff Color:, Preselection Highlight:, Enable:, Snap to grid, Show Frozen:, Symmetry:, Tolerance:

### Wrinkle Tool (wrinkle): 0/0 fields, kit unmapped
- items: Deform/Wrinkle [box]; Deform/Wrinkle

### nConstraint Membership Tool (scriptTool): 0/7 fields, kit unmapped
- items: nConstraint/nConstraint Membership Tool
- missing in kit: Title:, Final command script:, Keep active, Expand selection, Hierarchy selection, Show manipulators, Exit upon completion

### polySlideEdgeContext (polySlideEdge): 4/4 fields, kit Slide Edge Tool
- items: Mesh Tools/Slide Edge [box]

### scaleHairContext (defaultTool): 0/0 fields, kit Brush Tool
- items: nHair/Scale Hair Tool

## Editor menus

Targets: 1339 (189 option boxes, 1150 window / editor / tool items).

| Option boxes | count |
|---|---|
| match | 89 |
| kit: unmapped | 55 |
| tool (kit operator): name differs | 13 |
| differs | 10 |
| tool: name differs | 10 |
| tool: same name | 5 |
| kit: mapped | 3 |
| kit: operator dialog | 2 |
| maya: maya exited | 2 |

Option windows compared field by field: 99; Maya fields 452, found in the kit's window 296 (65%), same default 280.

| Difference kind (option windows) | occurrences |
|---|---|
| kit-only field | 6 |
| command button | 4 |
| choices | 3 |
| field missing in kit | 1 |
| field order differs | 1 |

| Window / editor / tool items | count |
|---|---|
| kit: unmapped | 586 |
| kit: mapped | 511 |
| tool (kit operator): name differs | 18 |
| maya: no command | 14 |
| tool: name differs | 10 |
| tool: same name | 5 |
| tool (kit operator): same name | 4 |
| maya: maya exited | 2 |

### Option windows that differ

#### Shape Editor/Create/Add Combination Target: Add Combination Target Options (1/3 fields)
- command button: Maya 'Use Selected', kit 'Apply and Close'

#### Shape Editor/Create/Add Selection as Combination Target: Add Selection as Combination Target Options (1/3 fields)
- command button: Maya 'Use Selected', kit 'Apply and Close'

#### Shape Editor/Create/Add Selection as Target: Add Selection as Blend Shape Target Options (0/3 fields)
- command button: Maya 'Use Selected', kit 'Apply and Close'

#### Shape Editor/Create/Add Target: Add Blend Shape Target Options (0/2 fields)
- command button: Maya 'Use Selected', kit 'Apply and Close'

#### Shape Editor/Shapes/Flip Target: Flip Target Options (1/2 fields)
- choices of 'Symmetry Axis:': Maya ['Object X', 'Object Y', 'Object Z', 'Topology'], kit ['Object X', 'Object Y', 'Object Z']

#### Shape Editor/Shapes/Mirror Target: Mirror Target Options (2/3 fields)
- choices of 'Symmetry Axis:': Maya ['Object X', 'Object Y', 'Object Z', 'Topology'], kit ['Object X', 'Object Y', 'Object Z']

#### UV Editor/Modify/Distribute Shells: Distribute Shells Options (2/2 fields)
- choices of 'Direction:': Maya ['Right', 'Left', 'Up', 'Down', 'Towards Target'], kit ['Right', 'Left', 'Up', 'Down']

#### UV Editor/Modify/Layout: Layout UVs Options (17/24 fields)
- kit-only field: 'Custom Map Size:'

#### UV Editor/Modify/Optimize: Optimize UVs Options (5/9 fields)
- kit-only field: 'Pin UV border'
- kit-only field: 'Pin UVs:'
- kit-only field: ''
- kit-only field: 'Edge weights:'
- kit-only field: 'Maximum iterations:'

#### UV Editor/View/Grid: UV Editor Grid Options (4/9 fields)
- field missing in kit: 'Tile Lines'
- field order differs

### Option windows that match

- Dope Sheet/Channels/Bake Channel: Bake Channel Options (7 fields)
- Dope Sheet/Channels/Offset Keys: Offset Curve Options (5 fields)
- Dope Sheet/Edit/Copy: Copy Keys Options (4 fields)
- Dope Sheet/Edit/Cut: Cut Keys Options (6 fields)
- Dope Sheet/Edit/Delete: Delete Keys Options (6 fields)
- Dope Sheet/Edit/Paste: Paste Keys Options (11 fields)
- Dope Sheet/Edit/Scale: Scale Keys Options (8 fields)
- Dope Sheet/Edit/Snap: Snap Keys Options (6 fields)
- Dope Sheet/Keys/Remove Key/After Current Frame: After Current Frame Options (1 fields)
- Dope Sheet/Keys/Remove Key/Before Current Frame: Before Current Frame Options (1 fields)
- Dope Sheet/Keys/Remove Key/Outside Selected Range: Outside Selected Range Options (1 fields)
- Dope Sheet/Keys/Remove Key/Redundant Keys: Remove Redundant Keys Options (3 fields)
- Dope Sheet/Keys/Remove Key/Ripple Delete: Ripple Delete Options (1 fields)
- Dope Sheet/Keys/Remove Key/Unsnapped: Remove Unsnapped Keys Options (3 fields)
- Graph Editor/Curves/Bake Channel: Bake Channel Options (7 fields)
- Graph Editor/Curves/Clamp Curves: Clamp Curve Options (5 fields)
- Graph Editor/Curves/Key Reducer Filter: Key Reducer Filter Options (16 fields)
- Graph Editor/Curves/Key Sync Filter: Key Sync Filter Options (3 fields)
- Graph Editor/Curves/Offset Curves: Offset Curve Options (5 fields)
- Graph Editor/Curves/Peak Removal Filter: Peak Removal Filter Options (4 fields)
- Graph Editor/Curves/Resample Curve: Resample Curve Options (5 fields)
- Graph Editor/Curves/Simplify Curve: Simplify Curve Options (6 fields)
- Graph Editor/Curves/Smooth Filter (Butterworth): Smooth Filter (Butterworth) Options (16 fields)
- Graph Editor/Curves/Smooth Filter (Gaussian): Smooth (Gaussian) Curve Filter (7 fields)
- Graph Editor/Edit/Change Curve Color: Change Curve Color Options (0 fields)
- Graph Editor/Edit/Copy: Copy Keys Options (4 fields)
- Graph Editor/Edit/Cut: Cut Keys Options (6 fields)
- Graph Editor/Edit/Delete: Delete Keys Options (6 fields)
- Graph Editor/Edit/Paste: Paste Keys Options (11 fields)
- Graph Editor/Edit/Scale: Scale Keys Options (8 fields)
- Graph Editor/Edit/Snap: Snap Keys Options (6 fields)
- Graph Editor/Keys/Remove Key/After Current Frame: After Current Frame Options (1 fields)
- Graph Editor/Keys/Remove Key/Before Current Frame: Before Current Frame Options (1 fields)
- Graph Editor/Keys/Remove Key/Outside Selected Range: Outside Selected Range Options (1 fields)
- Graph Editor/Keys/Remove Key/Redundant Keys: Remove Redundant Keys Options (3 fields)
- Graph Editor/Keys/Remove Key/Ripple Delete: Ripple Delete Options (1 fields)
- Graph Editor/Keys/Remove Key/Unsnapped: Remove Unsnapped Keys Options (3 fields)
- Graph Editor/Tangents/Auto/Auto Custom: Auto Custom Tangent Options (1 fields)
- Graph Editor/Tangents/In Tangent/Auto/Auto Custom: Auto Custom Tangent Options (1 fields)
- Graph Editor/Tangents/Out Tangent/Auto/Auto Custom: Auto Custom Tangent Options (1 fields)
- Graph Editor/View/Show Buffer Curves: Show Buffer Curve Options (1 fields)
- Reference Editor/File/Assign Offline File...: Assign Offline File Options (7 fields)
- Reference Editor/File/Create Reference...: Reference Options (15 fields)
- Shape Editor/Create/Add In-Between Target: Add Blend Shape In-Between Target Options (4 fields)
- Shape Editor/Create/Add Selection as In-Between Target: Add Blend Shape In-Between Target Options (4 fields)
- Shape Editor/Create/Blend Shape Deformer: Blend Shape Options (6 fields)
- Shape Editor/Shapes/Set as Combination Target: Set as Combination Target Options (1 fields)
- Trax Editor/Create/Animation Clip: Create Clip Options (10 fields)
- Trax Editor/Create/Blend: Blend Clip Options (2 fields)
- Trax Editor/Create/Character Set: Create Character Set Options (10 fields)
- Trax Editor/Edit/Duplicate: Duplicate Clip Options (3 fields)
- Trax Editor/Edit/Split: Split Clip Options (3 fields)
- UV Editor/Create/Automatic: Polygon Automatic Mapping Options (13 fields)
- UV Editor/Create/Camera-based: Create UVs Based On Camera Options (2 fields)
- UV Editor/Create/Contour Stretch: Contour Stretch Mapping Options (13 fields)
- UV Editor/Create/Cylindrical: Cylindrical Mapping Options (3 fields)
- UV Editor/Create/Normal-based: Normal Based Projection Options (4 fields)
- UV Editor/Create/Planar: Planar Mapping Options (6 fields)
- UV Editor/Create/Spherical: Spherical Mapping Options (3 fields)
- UV Editor/Cut/Sew/Auto Seams: Auto Seams Options (5 fields)
- UV Editor/Cut/Sew/Merge: Merge UVs Options (1 fields)
- UV Editor/Cut/Sew/Move and Sew: Move and Sew UVs Options (2 fields)
- UV Editor/Cut/Sew/Stitch Together: Stitch Together Options (1 fields)
- UV Editor/Edit/Pin Selection: Pin Selection Options (1 fields)
- UV Editor/Modify/Align: Align UVs Options (1 fields)
- UV Editor/Modify/Distribute UVs: Distribute UVs Options (3 fields)
- UV Editor/Modify/Flip: Flip UVs Options (3 fields)
- UV Editor/Modify/Layout Along: Layout Along Options (1 fields)
- UV Editor/Modify/Map Border: Map UV Border Options (3 fields)
- UV Editor/Modify/Match Grid: Match Grid Options (4 fields)
- UV Editor/Modify/Match UVs: Match UVs Options (1 fields)
- UV Editor/Modify/Normalize: Normalize UVs Options (4 fields)
- UV Editor/Modify/Randomize Shells: Randomize Shells Options (9 fields)
- UV Editor/Modify/Rotate: Rotate UVs Options (1 fields)
- UV Editor/Modify/Snap Together: Snap Together Options (1 fields)
- UV Editor/Modify/Stack Similar Shells: Stack Similar Options (2 fields)
- UV Editor/Modify/Straighten Border: Straighten UV Border Options (5 fields)
- UV Editor/Modify/Straighten UVs: Straighten UVs Options (2 fields)
- UV Editor/Modify/Unfold: Unfold UVs Options (8 fields)
- UV Editor/Modify/Unitize: Unitize UVs Options (2 fields)
- UV Editor/Modify/Unstack Shells: Unstack Options (1 fields)
- UV Editor/Textures/Checker Map: Checker Map Options (6 fields)
- UV Editor/UV Sets/Copy UVs to UV Set/Copy into New UV Set: Copy Current UV Set Options (1 fields)
- UV Editor/UV Sets/Create Empty UV Set: Create UV Set Options (2 fields)
- UV Editor/View/Heads-Up Display/UV Statistics: UV Statistics HUD Options (6 fields)
- UV Editor/View/Shaded: UV Map Shading Options (7 fields)
- UV Editor/View/Texture Borders: Texture Borders Options (3 fields)
- UV Editor/View/UV Distortion: UV Distortion Options (3 fields)
- UV Editor/View/Wireframe: Wireframe Options (2 fields)

### Option boxes without a kit option window

- Graph Editor/List/Bookmarks/Bookmark Current Objects []: kit: mapped
- Graph Editor/List/Bookmarks/Bookmark Selected Curves []: kit: mapped
- UV Editor/Tools/Select [Tool Settings]: kit: mapped
- Reference Editor/File/Export Selection ... [Export Selection Options]: kit: operator dialog (Maya 17 fields, 0 found among the operator's 8 settings)
- Reference Editor/File/Export to Offline File... [Export to Offline File Options]: kit: operator dialog (Maya 10 fields, 0 found among the operator's 3 settings)
- Camera Sequencer/Create/Shot [Create Shot Options]: kit: unmapped
- Camera Sequencer/Edit/Split Clip []: kit: unmapped
- Camera Sequencer/File/Export Editorial... [Export Editorial Options]: kit: unmapped
- Camera Sequencer/File/Import Editorial... [Import Editorial Options]: kit: unmapped
- Camera Sequencer/Playblast/Playblast All Shots []: kit: unmapped
- Camera Sequencer/Playblast/Playblast Selected Shots []: kit: unmapped
- Camera Sequencer/Playblast/Playblast Sequence [Playblast Sequence Options]: kit: unmapped
- Camera Sequencer/Playblast/Re-Playblast Selected Shot []: kit: unmapped
- Channel Box/Edit/Publish to Asset [Publish Attribute Options]: kit: unmapped
- Channel Box/Layers/Add Selected Objects [Add Objects To Animation Layers Options]: kit: unmapped
- Channel Box/Layers/Merge Layers [Merge Layers Options]: kit: unmapped
- Channel Box/Layers/Remove Selected Objects [Remove Objects from Animation Layers Options]: kit: unmapped
- Channel Box/Object/probeSphere [Attribute Editor]: kit: unmapped
- Dope Sheet/Edit/Transformation Tools/Move Nearest Picked Key [Tool Settings]: kit: unmapped (Maya tool: Move Nearest Picked Key Tool)
- Graph Editor/Edit/Transformation Tools/Lattice Deform Keys Tool [Tool Settings]: kit: unmapped (Maya tool: Lattice Deform Keys)
- Graph Editor/View/Show Results [Show Results Options]: kit: unmapped
- Hypergraph/Bookmarks/Create Bookmark []: kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Create [Create Advanced Asset Options]: kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Publish Child Anchor [Publish Node Options]: kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Publish Parent Anchor [Publish Node Options]: kit: unmapped
- Hypergraph/Edit/Asset/Create Asset with Transform [Create Asset with Transform Options]: kit: unmapped
- Hypergraph/Edit/Asset/Transfer Attribute Values [Transfer Attributes Values Options]: kit: unmapped
- Hypergraph/Options/Heat Map Display []: kit: unmapped
- Hypershade/Edit/Convert to File Texture (Maya Software) [Convert to File Texture Options]: kit: unmapped
- Hypershade/Edit/Render Texture Range [Render Texture Range Options]: kit: unmapped
- Hypershade/Edit/Test Texture [Test Texture Options]: kit: unmapped
- Reference Editor/Proxy/Add Proxy []: kit: unmapped
- Reference Editor/Proxy/Export Proxy Asset... [Export Asset Proxy Options]: kit: unmapped
- Reference Editor/Shading/Hardware Fog [Hardware Renderer 2.0 Settings]: kit: unmapped
- Reference Editor/Show/Isolate Select/Bookmarks/Bookmark Current Objects []: kit: unmapped
- Reference Editor/Show/Viewport/Grid [Grid Options]: kit: unmapped
- Render View/File/Save Image... [Save Image Options]: kit: unmapped
- Render View/Render/Render Sequence [Render Sequence (Current Frame)]: kit: unmapped
- Time Editor/File/Add Animation from Scene Selection [Add Animation to Time Editor]: kit: unmapped
- Time Editor/File/Add Pose from Scene Selection [Add Pose to Time Editor]: kit: unmapped
- Time Editor/File/Export Selected... [Export Selection Options]: kit: unmapped
- Time Editor/Relocate/Create Relocator []: kit: unmapped
- Trax Editor/Create/Constraint Clip [Create Constraint Clip Options]: kit: unmapped
- Trax Editor/Create/Expression Clip [Create Expression Clip Options]: kit: unmapped
- Trax Editor/Create/Geometry Cache [Create Geometry Cache Options]: kit: unmapped
- Trax Editor/Create/Pose [Create Pose Options]: kit: unmapped
- Trax Editor/Create/Time Warp [Clip Time Warp Options]: kit: unmapped
- Trax Editor/Edit/Merge [Merge Clip Options]: kit: unmapped
- Trax Editor/Edit/Merge Cache Clips [Merge Cache Clip Options]: kit: unmapped
- Trax Editor/Edit/Paste [Paste Clip Options]: kit: unmapped
- Trax Editor/File/Export Character Map... [Export Character Map Options]: kit: unmapped
- Trax Editor/File/Import Animation Clip to Characters... [Import Clip To Character Options]: kit: unmapped
- Trax Editor/File/Import Audio... [Import Options]: kit: unmapped
- Trax Editor/List/Bookmarks/Bookmark Current Characters []: kit: unmapped
- Trax Editor/Modify/Match Clips [Match Clip Options]: kit: unmapped
- UV Editor/Image/Dim [Dim Image Options]: kit: unmapped
- UV Editor/Image/UV Editor Baking [UV Texture Editor Baking]: kit: unmapped
- UV Editor/Modify/Symmetrize [Symmetrize UV Options]: kit: unmapped
- UV Editor/Modify/Warp Image [Warp Image Options]: kit: unmapped
- UV Editor/Tools/Symmetrize [Tool Settings]: kit: unmapped
- UV Editor/Image/Image Range []: maya: maya exited (Maya crashed / hung on this item; restarted)
- UV Editor/Image/Pixel Snap []: maya: maya exited (Maya crashed / hung on this item; restarted)
- Dope Sheet/Edit/Transformation Tools/Insert Keys [Tool Settings]: tool (kit operator): name differs (Maya tool: Insert Keys Tool)
- Dope Sheet/Edit/Transformation Tools/Move Keys Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Move Tool)
- Dope Sheet/Edit/Transformation Tools/Scale Keys Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Scale Tool)
- Graph Editor/Edit/Transformation Tools/Move Keys Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Move Tool)
- Graph Editor/Edit/Transformation Tools/Retime Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Retime)
- Graph Editor/Edit/Transformation Tools/Scale Keys Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Scale Tool)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Grab Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Grab Tool)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Key Reducer Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Key Reducer Tool)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Smear Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Smear Tool)
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Smooth Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Smooth Tool)
- Graph Editor/Keys/Add Key Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Add Keys Tool)
- Graph Editor/Keys/Insert Key Tool [Tool Settings]: tool (kit operator): name differs (Maya tool: Insert Keys Tool)
- UV Editor/Tools/Move UV Shell [Tool Settings]: tool (kit operator): name differs (Maya tool: Move UV Shell Tool)
- UV Editor/Tools/Cut [Tool Settings]: tool: name differs (Maya tool: Cut UV Tool)
- UV Editor/Tools/Lattice [Tool Settings]: tool: name differs (Maya tool: UV Lattice Tool)
- UV Editor/Tools/Optimize [Tool Settings]: tool: name differs
- UV Editor/Tools/Pin [Tool Settings]: tool: name differs (Maya tool: Pin UV Tool)
- UV Editor/Tools/Sew [Tool Settings]: tool: name differs (Maya tool: Sew UV Tool)
- UV Editor/Tools/Smear [Tool Settings]: tool: name differs (Maya tool: Smear UV Tool)
- UV Editor/Tools/Smooth [Tool Settings]: tool: name differs (Maya tool: Smooth UV Tool)
- UV Editor/Tools/Smudge [Tool Settings]: tool: name differs (Maya tool: UV Smudge Tool)
- UV Editor/Tools/Tweak [Tool Settings]: tool: name differs (Maya tool: Tweak UV Tool)
- UV Editor/Tools/Unfold [Tool Settings]: tool: name differs
- UV Editor/Tools/Grab [Tool Settings]: tool: same name (Maya tool: Grab UV Tool)
- UV Editor/Tools/Move [Tool Settings]: tool: same name (Maya tool: Move Tool)
- UV Editor/Tools/Pinch [Tool Settings]: tool: same name (Maya tool: Pinch UV Tool)
- UV Editor/Tools/Rotate [Tool Settings]: tool: same name (Maya tool: Rotate Tool)
- UV Editor/Tools/Scale [Tool Settings]: tool: same name (Maya tool: Scale Tool)

### Window / editor / tool items

- Component Editor/Layout/Load Selected Components: Maya nothing visible; kit: mapped -> kit op allset.ce_load
- Component Editor/Layout/Show All Columns: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_ce_hide_zero
- Dope Sheet/Channels/Bake Channel: Maya nothing visible; kit: mapped -> kit op action.bake_keys
- Dope Sheet/Channels/Lock Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_enable
- Dope Sheet/Channels/Mute Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_enable
- Dope Sheet/Channels/Offset Keys: Maya nothing visible; kit: mapped -> kit op allset.offset_curves
- Dope Sheet/Channels/Unlock Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_disable
- Dope Sheet/Channels/Unmute Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_disable
- Dope Sheet/Edit/Copy: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Dope Sheet/Edit/Cut: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Dope Sheet/Edit/Delete: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Dope Sheet/Edit/Paste: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Dope Sheet/Edit/Redo: Maya nothing visible; kit: mapped -> kit op ed.redo
- Dope Sheet/Edit/Scale: Maya nothing visible; kit: mapped -> kit op transform.transform
- Dope Sheet/Edit/Select Unsnapped: Maya nothing visible; kit: mapped -> kit op allset.select_unsnapped
- Dope Sheet/Edit/Snap: Maya nothing visible; kit: mapped -> kit op action.snap
- Dope Sheet/Edit/Undo: Maya nothing visible; kit: mapped -> kit op ed.undo
- Dope Sheet/Keys/Add Inbetween: Maya nothing visible; kit: mapped -> kit op allset.graph_inbetween
- Dope Sheet/Keys/Convert to Breakdown: Maya nothing visible; kit: mapped -> kit op action.keyframe_type
- Dope Sheet/Keys/Convert to Key: Maya nothing visible; kit: mapped -> kit op action.keyframe_type
- Dope Sheet/Keys/Mute Key: Maya nothing visible; kit: mapped -> kit op allset.mute_key
- Dope Sheet/Keys/Remove Inbetween: Maya nothing visible; kit: mapped -> kit op allset.graph_inbetween
- Dope Sheet/Keys/Remove Key/After Current Frame: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Dope Sheet/Keys/Remove Key/Before Current Frame: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Dope Sheet/Keys/Remove Key/Outside Selected Range: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Dope Sheet/Keys/Remove Key/Redundant Keys: Maya nothing visible; kit: mapped -> kit op action.clean
- Dope Sheet/Keys/Remove Key/Ripple Delete: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Dope Sheet/Keys/Remove Key/Unsnapped: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Dope Sheet/Keys/Unmute Key: Maya nothing visible; kit: mapped -> kit op allset.mute_key
- Dope Sheet/List/Add Selected Objects: Maya nothing visible; kit: mapped -> kit op allset.graph_list
- Dope Sheet/List/Load Selected Objects: Maya nothing visible; kit: mapped -> kit op allset.graph_list
- Dope Sheet/Show/Attributes/Clear Below: Maya nothing visible; kit: mapped -> kit op allset.graph_attr_clear
- Dope Sheet/Show/Objects/Clear Below: Maya nothing visible; kit: mapped -> kit op allset.graph_show_clear
- Dope Sheet/Show/Show All: Maya nothing visible; kit: mapped -> kit op allset.graph_attr_clear
- Dope Sheet/View/Center Current Time: Maya nothing visible; kit: mapped -> kit op action.view_frame
- Dope Sheet/View/Frame All: Maya nothing visible; kit: mapped -> kit op action.view_all
- Dope Sheet/View/Frame Playback Range: Maya nothing visible; kit: mapped -> kit op anim.scene_range_frame
- Dope Sheet/View/Frame Selection: Maya nothing visible; kit: mapped -> kit op action.view_selected
- Graph Editor/Curves/Bake Channel: Maya nothing visible; kit: mapped -> kit op graph.bake_keys
- Graph Editor/Curves/Buffer Curve/Snapshot: Maya nothing visible; kit: mapped -> kit op allset.buffer_snapshot
- Graph Editor/Curves/Change Rotation Interp/Independent Euler: Maya nothing visible; kit: mapped -> kit op allset.rotation_interp
- Graph Editor/Curves/Change Rotation Interp/Quaternion Cubic: Maya nothing visible; kit: mapped -> kit op allset.rotation_interp
- Graph Editor/Curves/Change Rotation Interp/Quaternion Slerp: Maya nothing visible; kit: mapped -> kit op allset.rotation_interp
- Graph Editor/Curves/Change Rotation Interp/Quaternion Tangent Dependent: Maya nothing visible; kit: mapped -> kit op allset.rotation_interp
- Graph Editor/Curves/Change Rotation Interp/Synchronized Euler: Maya nothing visible; kit: mapped -> kit op allset.rotation_interp
- Graph Editor/Curves/Clamp Curves: Maya nothing visible; kit: mapped -> kit op allset.clamp_curves
- Graph Editor/Curves/Euler Filter: Maya nothing visible; kit: mapped -> kit op graph.euler_filter
- Graph Editor/Curves/Key Reducer Filter: Maya nothing visible; kit: mapped -> kit op graph.decimate
- Graph Editor/Curves/Key Sync Filter: Maya nothing visible; kit: mapped -> kit op allset.key_sync_filter
- Graph Editor/Curves/Lock Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_enable
- Graph Editor/Curves/Mute Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_enable
- Graph Editor/Curves/Non-weighted Tangents: Maya nothing visible; kit: mapped -> kit op allset.curve_weights
- Graph Editor/Curves/Offset Curves: Maya nothing visible; kit: mapped -> kit op allset.offset_curves
- Graph Editor/Curves/Peak Removal Filter: Maya nothing visible; kit: mapped -> kit op allset.peak_removal_filter
- Graph Editor/Curves/Pin Channel: Maya nothing visible; kit: mapped -> kit op allset.graph_pin
- Graph Editor/Curves/Post Infinity/Constant: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Post Infinity/Cycle: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Post Infinity/Cycle with Offset: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Post Infinity/Linear: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Post Infinity/Oscillate: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Pre Infinity/Constant: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Pre Infinity/Cycle: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Pre Infinity/Cycle with Offset: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Pre Infinity/Linear: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Pre Infinity/Oscillate: Maya nothing visible; kit: mapped -> kit op allset.curve_infinity
- Graph Editor/Curves/Reorder Rotation...: Maya Reorder Rotation Options; kit: mapped -> kit op allset.reorder_rotation
- Graph Editor/Curves/Resample Curve: Maya nothing visible; kit: mapped -> kit op graph.bake_keys
- Graph Editor/Curves/Simplify Curve: Maya nothing visible; kit: mapped -> kit op graph.clean
- Graph Editor/Curves/Smooth Filter (Butterworth): Maya nothing visible; kit: mapped -> kit op graph.butterworth_smooth
- Graph Editor/Curves/Smooth Filter (Gaussian): Maya nothing visible; kit: mapped -> kit op graph.gaussian_smooth
- Graph Editor/Curves/Swap Buffer Curve: Maya nothing visible; kit: mapped -> kit op allset.buffer_swap
- Graph Editor/Curves/Unlock Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_disable
- Graph Editor/Curves/Unmute Channel: Maya nothing visible; kit: mapped -> kit op anim.channels_setting_disable
- Graph Editor/Curves/Unpin Channel: Maya nothing visible; kit: mapped -> kit op allset.graph_pin
- Graph Editor/Curves/Weighted Tangents: Maya nothing visible; kit: mapped -> kit op allset.curve_weights
- Graph Editor/Edit/Change Curve Color: Maya nothing visible; kit: mapped -> kit op allset.curve_color
- Graph Editor/Edit/Copy: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Graph Editor/Edit/Cut: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Graph Editor/Edit/Paste: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Graph Editor/Edit/Preferences: Maya Preferences; kit: mapped -> kit op screen.userpref_show
- Graph Editor/Edit/Redo: Maya nothing visible; kit: mapped -> kit op ed.redo
- Graph Editor/Edit/Remove Curve Color: Maya nothing visible; kit: mapped -> kit op allset.curve_color
- Graph Editor/Edit/Scale: Maya nothing visible; kit: mapped -> kit op transform.resize
- Graph Editor/Edit/Select Curve Nodes: Maya nothing visible; kit: mapped -> kit op allset.select_curve_nodes
- Graph Editor/Edit/Select Unsnapped: Maya nothing visible; kit: mapped -> kit op allset.select_unsnapped
- Graph Editor/Edit/Set Curve Colors...: Maya Curve Colors; kit: mapped -> kit op allset.curve_colors
- Graph Editor/Edit/Snap: Maya nothing visible; kit: mapped -> kit op graph.snap
- Graph Editor/Edit/Undo: Maya nothing visible; kit: mapped -> kit op ed.undo
- Graph Editor/Keys/Add Inbetween: Maya nothing visible; kit: mapped -> kit op allset.graph_inbetween
- Graph Editor/Keys/Convert to Breakdown: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Graph Editor/Keys/Convert to Key: Maya nothing visible; kit: mapped -> kit op allset.key_edit
- Graph Editor/Keys/Mute Key: Maya nothing visible; kit: mapped -> kit op allset.mute_key
- Graph Editor/Keys/Remove Inbetween: Maya nothing visible; kit: mapped -> kit op allset.graph_inbetween
- Graph Editor/Keys/Remove Key/After Current Frame: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Graph Editor/Keys/Remove Key/Before Current Frame: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Graph Editor/Keys/Remove Key/Outside Selected Range: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Graph Editor/Keys/Remove Key/Redundant Keys: Maya nothing visible; kit: mapped -> kit op graph.clean
- Graph Editor/Keys/Remove Key/Ripple Delete: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Graph Editor/Keys/Remove Key/Unsnapped: Maya nothing visible; kit: mapped -> kit op allset.remove_keys
- Graph Editor/Keys/Unmute Key: Maya nothing visible; kit: mapped -> kit op allset.mute_key
- Graph Editor/List/Add Selected Objects: Maya nothing visible; kit: mapped -> kit op allset.graph_list
- Graph Editor/List/Auto Load Selected Objects: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_auto_load
- Graph Editor/List/Bookmarks/Bookmark Current Objects: Maya nothing visible; kit: mapped -> kit op allset.uirest_e_bookmark
- Graph Editor/List/Bookmarks/Bookmark Selected Curves: Maya nothing visible; kit: mapped -> kit op allset.uirest_e_bookmark
- Graph Editor/List/Load Selected Objects: Maya nothing visible; kit: mapped -> kit op allset.graph_list
- Graph Editor/List/Show Animated Shapes/All: Maya nothing visible; kit: mapped -> kit prop space_data.dopesheet.show_shapekeys
- Graph Editor/List/Show Upstream Curves: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_show_upstream
- Graph Editor/Select/All: Maya nothing visible; kit: mapped -> kit op allset.graph_select_type
- Graph Editor/Select/Only Curve: Maya nothing visible; kit: mapped -> kit op allset.graph_select_type
- Graph Editor/Show/Attributes/Clear Below: Maya nothing visible; kit: mapped -> kit op allset.graph_attr_clear
- Graph Editor/Show/Objects/Clear Below: Maya nothing visible; kit: mapped -> kit op allset.graph_show_clear
- Graph Editor/Show/Show All: Maya nothing visible; kit: mapped -> kit op allset.graph_attr_clear
- Graph Editor/Tangents/Auto/Auto Custom: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Auto/Auto Ease: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Auto/Auto Mix: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Auto/Auto Span: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Break Tangents: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Clamped: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Fixed: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Flat: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Free Tangent Length: Maya nothing visible; kit: mapped -> kit op allset.tangent_weight_lock
- Graph Editor/Tangents/In Tangent/Auto/Auto Custom: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Auto/Auto Ease: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Auto/Auto Mix: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Auto/Auto Span: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Clamped: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Fixed: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Flat: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Linear: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Plateau: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/In Tangent/Spline: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Linear: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Lock Tangent Length: Maya nothing visible; kit: mapped -> kit op allset.tangent_weight_lock
- Graph Editor/Tangents/Out Tangent/Auto/Auto Custom: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Auto/Auto Ease: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Auto/Auto Mix: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Auto/Auto Span: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Clamped: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Fixed: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Flat: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Linear: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Plateau: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Out Tangent/Spline: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Plateau: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Spline: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/Tangents/Unify Tangents: Maya nothing visible; kit: mapped -> kit op allset.set_tangent
- Graph Editor/View/Center Current Time: Maya nothing visible; kit: mapped -> kit op allset.graph_center_time
- Graph Editor/View/Frame/Frame All: Maya nothing visible; kit: mapped -> kit op allset.graph_frame
- Graph Editor/View/Frame/Frame Playback Range: Maya nothing visible; kit: mapped -> kit op anim.scene_range_frame
- Graph Editor/View/Frame/Frame Selection: Maya nothing visible; kit: mapped -> kit op allset.graph_frame
- Graph Editor/View/Renormalize: Maya nothing visible; kit: mapped -> kit prop space_data.use_auto_normalization
- Graph Editor/View/Show Buffer Curves: Maya nothing visible; kit: mapped -> kit prop addon_prefs.graph_show_buffers
- Graph Editor/View/Theme/Color Preferences: Maya Colors; kit: mapped -> kit op screen.userpref_show
- Hypershade/Create/2D Textures/Checker: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/File: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Fractal: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Grid: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Mountain: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Movie: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Noise: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/PSD File: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Ramp: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Simplex Noise: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/2D Textures/Water: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Brownian: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Cloud: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Granite: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Leather: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Marble: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Rock: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Solid Fractal: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Stucco: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Volume Noise: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/3D Textures/Wood: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Camera: Maya nothing visible; kit: mapped -> kit op allset.create
- Hypershade/Create/Color Utilities/Blend Colors: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Channels: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Clamp: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Color Composite: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Color Constant: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Color Correct: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Color Math: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Contrast: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Gamma Correct: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Hsv To Rgb: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Luminance: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Remap Color: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Remap Hsv: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Remap Value: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Color Utilities/Rgb To Hsv: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Create Render Node...: Maya Create Render Node; kit: mapped -> kit op wm.call_menu
- Hypershade/Create/Environment Textures/Env Ball: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Environment Textures/Env Cube: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Environment Textures/Env Sky: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Environment Textures/Env Sphere: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/2d Placement: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/3d Placement: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/Bump 2d: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/Bump 3d: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/Condition: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/Reverse: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/Sampler Info: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/Set Range: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/General Utilities/Uv Chooser: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Image Plane: Maya nothing visible; kit: mapped -> kit op allset.create
- Hypershade/Create/Layered Texture: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Lights/Area Light: Maya nothing visible; kit: mapped -> kit op allset.create
- Hypershade/Create/Lights/Directional Light: Maya nothing visible; kit: mapped -> kit op allset.create
- Hypershade/Create/Lights/Point Light: Maya nothing visible; kit: mapped -> kit op allset.create
- Hypershade/Create/Lights/Spot Light: Maya nothing visible; kit: mapped -> kit op allset.create
- Hypershade/Create/Materials/Anisotropic: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Blinn: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Hair Physical Shader: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Materials/Hair Tube Shader: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Materials/Lambert: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Layered Shader: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Ocean Shader: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Materials/OpenPBR Surface: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Phong: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Phong E: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Ramp Shader: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Shading Map: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Materials/Standard Surface: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Surface Shader: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Materials/Use Background: Maya nothing visible; kit: mapped -> kit op allset.hs_create
- Hypershade/Create/Math Linear Utilities/Comparison/Equal Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Comparison/Greater Than Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Comparison/Less Than Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Comparison/Max Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Comparison/Min Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Absolute Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Add Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Average Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Divide Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Inverse Lerp Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Lerp Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Log Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Modulo Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Mult Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Multiply Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Power Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Subtract Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Operation/Sum Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Rounding/Ceil Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Rounding/Clamp Range Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Rounding/Floor Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Rounding/Round Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Rounding/Smooth Step Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Rounding/Truncate Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Transformation/Cross Product Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Transformation/Dot Product Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Transformation/Length Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Transformation/Normalize Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Transformation/Rotate Vector Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Trigonometry/Acos Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Trigonometry/Asin Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Trigonometry/Atan 2 Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Trigonometry/Atan Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Trigonometry/Cos Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Trigonometry/Sin Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Linear Utilities/Trigonometry/Tan Double Linear: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Comparison/Equal: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Comparison/Greater Than: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Comparison/Less Than: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Comparison/Max: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Comparison/Min: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Absolute: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Average: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Divide: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Inverse Lerp: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Lerp: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Log: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Modulo: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Multiply: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Multiply Divide: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Plus Minus Average: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Power: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Subtract: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Operation/Sum: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Rounding/Ceil: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Rounding/Clamp Range: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Rounding/Floor: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Rounding/Round: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Rounding/Smooth Step: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Rounding/Truncate: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Transformation/Cross Product: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Transformation/Distance Between: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Transformation/Dot Product: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Transformation/Length: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Transformation/Normalize: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Transformation/Rotate Vector: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Transformation/Vector Product: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Acos: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Asin: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Atan: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Atan 2: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Cos: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Pi: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Sin: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Math Utilities/Trigonometry/Tan: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Particle Utilities/Particle Sampler: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Rendering/Render Layer: Maya nothing visible; kit: mapped -> kit op scene.view_layer_add
- Hypershade/Create/Scalar Utilities/Blend Two Attr: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Scalar Utilities/Float Composite: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Scalar Utilities/Float Constant: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Scalar Utilities/Float Correct: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Scalar Utilities/Float Math: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Scalar Utilities/Unit Conversion: Maya nothing visible; kit: mapped -> kit op allset.hs_node
- Hypershade/Create/Volumetric Materials/Env Fog: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Volumetric Materials/Light Fog: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Volumetric Materials/Particle Cloud: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Volumetric Materials/Volume Fog: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Create/Volumetric Materials/Volume Shader: Maya nothing visible; kit: mapped -> kit op allset.hs_create_extra
- Hypershade/Edit/Delete: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Edit/Delete All by Type/Cameras and Image Planes: Maya nothing visible; kit: mapped -> kit op allset.delete_by_type
- Hypershade/Edit/Delete All by Type/Lights: Maya nothing visible; kit: mapped -> kit op allset.delete_by_type
- Hypershade/Edit/Delete All by Type/Shading Groups and Materials: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Edit/Delete Unused Nodes: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Edit/Duplicate/Shading Network: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Edit/Duplicate/With Connections to Network: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Edit/Duplicate/Without Network: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Edit/Select All by Type/Lights: Maya nothing visible; kit: mapped -> kit op allset.select_all_by_type
- Hypershade/Edit/Select Materials from Objects: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Edit/Select Objects with Materials: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/File/Export Selected Network: Maya modal dialog; kit: mapped -> kit op allset.hs_export_network
- Hypershade/File/Import...: Maya modal dialog; kit: mapped -> kit op allset.file_import
- Hypershade/Graph/Graph Materials on Selected Objects: Maya nothing visible; kit: mapped -> kit op allset.hs_edit
- Hypershade/Graph/Input Connections: Maya nothing visible; kit: mapped -> kit op allset.hs_graph
- Hypershade/Graph/Input and Output Connections: Maya nothing visible; kit: mapped -> kit op allset.hs_graph
- Hypershade/Graph/Output Connections: Maya nothing visible; kit: mapped -> kit op allset.hs_graph
- Hypershade/View/Frame All: Maya nothing visible; kit: mapped -> kit op allset.hs_graph
- Hypershade/View/Frame Selected: Maya nothing visible; kit: mapped -> kit op allset.hs_graph
- Hypershade/Window/Attribute Spread Sheet...: Maya Attribute Spread Sheet; kit: mapped -> kit op allset.open_editor
- Hypershade/Window/Browser...: Maya nothing visible; kit: mapped -> kit op allset.hypershade
- Hypershade/Window/Connect Selected...: Maya Connection Editor ; kit: mapped -> kit op allset.connection_editor
- Hypershade/Window/Connection Editor...: Maya Connection Editor ; kit: mapped -> kit op allset.connection_editor
- Hypershade/Window/Create...: Maya nothing visible; kit: mapped -> kit op allset.hypershade
- Hypershade/Window/Graph Editor...: Maya nothing visible; kit: mapped -> kit op allset.open_editor
- Hypershade/Window/Material Viewer...: Maya nothing visible; kit: mapped -> kit op allset.hypershade
- Hypershade/Window/Outliner...: Maya nothing visible; kit: mapped -> kit op allset.open_editor
- Hypershade/Window/Property Editor...: Maya nothing visible; kit: mapped -> kit op allset.hypershade
- Hypershade/Window/Render View...: Maya nothing visible; kit: mapped -> kit op render.view_show
- Hypershade/Window/UV Editor...: Maya nothing visible; kit: mapped -> kit op allset.open_editor
- Reference Editor/File/Assign Offline File...: Maya modal dialog; kit: mapped -> kit op allset.reference_offline
- Reference Editor/File/Create Reference...: Maya modal dialog; kit: mapped -> kit op allset.create_reference
- Reference Editor/File/Export Selection ...: Maya modal dialog; kit: mapped -> kit op allset.file_export_selection
- Reference Editor/File/Export to Offline File...: Maya modal dialog; kit: mapped -> kit op allset.reference_offline
- Reference Editor/File/List Reference Edits...: Maya nothing visible; kit: mapped -> kit op allset.reference_cmd
- Reference Editor/File/Select File Contents: Maya nothing visible; kit: mapped -> kit op allset.reference_cmd
- Reference Editor/Reference/Load Related References: Maya nothing visible; kit: mapped -> kit op allset.reference_cmd
- Reference Editor/Reference/Unload Related References: Maya nothing visible; kit: mapped -> kit op allset.reference_cmd
- Script Editor/Command/Execute: Maya nothing visible; kit: mapped -> kit op allset.script_run
- Script Editor/Edit/Clear All: Maya nothing visible; kit: mapped -> kit op allset.script_clear
- Script Editor/Edit/Clear History: Maya nothing visible; kit: mapped -> kit op allset.script_clear
- Script Editor/Edit/Clear Input: Maya nothing visible; kit: mapped -> kit op allset.script_clear
- Script Editor/Edit/Copy: Maya nothing visible; kit: mapped -> kit op text.copy
- Script Editor/Edit/Cut: Maya nothing visible; kit: mapped -> kit op text.cut
- Script Editor/Edit/Goto line...: Maya modal dialog; kit: mapped -> kit op text.jump
- Script Editor/Edit/Indent Selection: Maya nothing visible; kit: mapped -> kit op text.indent
- Script Editor/Edit/Paste: Maya nothing visible; kit: mapped -> kit op text.paste
- Script Editor/Edit/Redo: Maya nothing visible; kit: mapped -> kit op ed.redo
- Script Editor/Edit/Select All: Maya nothing visible; kit: mapped -> kit op text.select_all
- Script Editor/Edit/Undo: Maya nothing visible; kit: mapped -> kit op ed.undo
- Script Editor/Edit/Unindent Selection: Maya nothing visible; kit: mapped -> kit op text.unindent
- Script Editor/File/Open Script...: Maya modal dialog; kit: mapped -> kit op text.open
- Script Editor/File/Save Script to Shelf...: Maya modal dialog; kit: mapped -> kit op allset.shelf_add_button
- Script Editor/File/Save Script...: Maya modal dialog; kit: mapped -> kit op text.save_as
- Script Editor/File/Source Script...: Maya modal dialog; kit: mapped -> kit op allset.mel_source_file
- Script Editor/Tabs/Delete Tab: Maya nothing visible; kit: mapped -> kit op text.unlink
- Script Editor/Tabs/New Tab...: Maya modal dialog; kit: mapped -> kit op allset.script_tab
- Script Editor/Tabs/Rename Tab...: Maya modal dialog; kit: mapped -> kit op allset.uirest_e_rename_tab
- Shape Editor/Create/Add Combination Target: Maya nothing visible; kit: mapped -> kit op allset.shape_add_combination
- Shape Editor/Create/Add In-Between Target: Maya nothing visible; kit: mapped -> kit op allset.shape_add_inbetween
- Shape Editor/Create/Add Selection as Combination Target: Maya nothing visible; kit: mapped -> kit op allset.shape_add_combination
- Shape Editor/Create/Add Selection as In-Between Target: Maya nothing visible; kit: mapped -> kit op allset.shape_add_inbetween
- Shape Editor/Create/Add Selection as Target: Maya nothing visible; kit: mapped -> kit op allset.shape_add_selection
- Shape Editor/Create/Add Target: Maya nothing visible; kit: mapped -> kit op allset.shape_add_target
- Shape Editor/Create/Blend Shape Deformer: Maya nothing visible; kit: mapped -> kit op allset.shape_create
- Shape Editor/Edit/Deselect All: Maya nothing visible; kit: mapped -> kit op allset.shape_pick
- Shape Editor/Shapes/Duplicate Target: Maya nothing visible; kit: mapped -> kit op allset.shape_duplicate
- Shape Editor/Shapes/Flip Target: Maya nothing visible; kit: mapped -> kit op allset.shape_flip
- Shape Editor/Shapes/Key: Maya nothing visible; kit: mapped -> kit op allset.shape_key
- Shape Editor/Shapes/Mirror Target: Maya nothing visible; kit: mapped -> kit op allset.shape_mirror
- Shape Editor/Shapes/Rebuild Target: Maya nothing visible; kit: mapped -> kit op allset.shape_rebuild
- Shape Editor/Shapes/Reset: Maya nothing visible; kit: mapped -> kit op allset.shape_reset
- Shape Editor/Shapes/Set as Combination Target: Maya nothing visible; kit: mapped -> kit op allset.shape_add_combination
- Trax Editor/Create/Animation Clip: Maya nothing visible; kit: mapped -> kit op allset.trax_create_clip
- Trax Editor/Create/Blend: Maya nothing visible; kit: mapped -> kit op allset.trax_clip_edit
- Trax Editor/Create/Character Set: Maya nothing visible; kit: mapped -> kit op allset.character_create
- Trax Editor/Create/Quick Select Set...: Maya modal dialog; kit: mapped -> kit op allset.create_quick_select_set
- Trax Editor/Edit/Duplicate: Maya nothing visible; kit: mapped -> kit op allset.trax_clip_edit
- Trax Editor/Edit/Redo: Maya nothing visible; kit: mapped -> kit op ed.redo
- Trax Editor/Edit/Split: Maya nothing visible; kit: mapped -> kit op allset.trax_clip_edit
- Trax Editor/Edit/Trim After: Maya nothing visible; kit: mapped -> kit op allset.trax_clip_edit
- Trax Editor/Edit/Trim Before: Maya nothing visible; kit: mapped -> kit op allset.trax_clip_edit
- Trax Editor/Edit/Undo: Maya nothing visible; kit: mapped -> kit op ed.undo
- Trax Editor/File/Visor...: Maya Visor; kit: mapped -> kit op wm.context_toggle
- Trax Editor/Modify/Activate/Deactivate Keys: Maya nothing visible; kit: mapped -> kit op allset.trax_activate_keys
- Trax Editor/Modify/Attribute Editor...: Maya Attribute Editor; kit: mapped -> kit op wm.context_toggle
- Trax Editor/Modify/Enable/Disable: Maya nothing visible; kit: mapped -> kit op allset.trax_clip_edit
- Trax Editor/Modify/Remove Empty Tracks: Maya nothing visible; kit: mapped -> kit op allset.trax_tracks
- Trax Editor/View/Center Current Time: Maya nothing visible; kit: mapped -> kit op nla.view_frame
- Trax Editor/View/Frame All: Maya nothing visible; kit: mapped -> kit op nla.view_all
- Trax Editor/View/Frame All Scene Clips: Maya nothing visible; kit: mapped -> kit op nla.view_all
- Trax Editor/View/Frame Playback Range: Maya nothing visible; kit: mapped -> kit op anim.scene_range_frame
- Trax Editor/View/Frame Selection: Maya nothing visible; kit: mapped -> kit op nla.view_selected
- Trax Editor/View/Graph Anim Curves...: Maya Graph Editor; kit: mapped -> kit op allset.open_editor
- UV Editor/Create/Camera-based: Maya nothing visible; kit: mapped -> kit v3d uv.project_from_view
- UV Editor/Create/Normal-based: Maya nothing visible; kit: mapped -> kit op allset.uv_planar
- UV Editor/Cut/Sew/Auto Seams: Maya nothing visible; kit: mapped -> kit op allset.uv_auto_seams
- UV Editor/Cut/Sew/Create Shell (Grid): Maya nothing visible; kit: mapped -> kit op allset.uv_grid_shell
- UV Editor/Cut/Sew/Create UV Shell: Maya nothing visible; kit: mapped -> kit op allset.uv_create_shell
- UV Editor/Cut/Sew/Cut: Maya nothing visible; kit: mapped -> kit op allset.uv_cut
- UV Editor/Cut/Sew/Merge: Maya nothing visible; kit: mapped -> kit op allset.uv_merge
- UV Editor/Cut/Sew/Move and Sew: Maya nothing visible; kit: mapped -> kit op allset.uv_move_sew
- UV Editor/Cut/Sew/Sew: Maya nothing visible; kit: mapped -> kit op allset.uv_sew
- UV Editor/Cut/Sew/Split: Maya nothing visible; kit: mapped -> kit op allset.uv_split
- UV Editor/Cut/Sew/Stitch Together: Maya nothing visible; kit: mapped -> kit op allset.uv_stitch_together
- UV Editor/Edit/Copy: Maya nothing visible; kit: mapped -> kit op allset.uv_copy_uvs
- UV Editor/Edit/Delete: Maya nothing visible; kit: mapped -> kit op allset.uv_delete
- UV Editor/Edit/Invert Pinning: Maya nothing visible; kit: mapped -> kit op uv.pin
- UV Editor/Edit/Paste: Maya nothing visible; kit: mapped -> kit op allset.uv_paste_uvs
- UV Editor/Edit/Pin Selection: Maya nothing visible; kit: mapped -> kit op uv.pin
- UV Editor/Edit/Unpin All: Maya nothing visible; kit: mapped -> kit op allset.uv_unpin_all
- UV Editor/Edit/Unpin Selection: Maya nothing visible; kit: mapped -> kit op uv.pin
- UV Editor/Image/UV Snapshot...: Maya UV Snapshot Options; kit: mapped -> kit op uv.export_layout
- UV Editor/Modify/Align: Maya nothing visible; kit: mapped -> kit op allset.uv_align_to
- UV Editor/Modify/Cycle: Maya nothing visible; kit: mapped -> kit op allset.uv_cycle
- UV Editor/Modify/Distribute Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_distribute
- UV Editor/Modify/Distribute UVs: Maya nothing visible; kit: mapped -> kit op allset.uv_distribute_uvs
- UV Editor/Modify/Flip: Maya nothing visible; kit: mapped -> kit op allset.uv_flip
- UV Editor/Modify/Gather Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_gather_shells
- UV Editor/Modify/Layout: Maya nothing visible; kit: mapped -> kit op allset.uv_layout
- UV Editor/Modify/Layout Along: Maya nothing visible; kit: mapped -> kit op allset.uv_layout_along
- UV Editor/Modify/Linear Align: Maya nothing visible; kit: mapped -> kit op allset.uv_linear_align
- UV Editor/Modify/Map Border: Maya nothing visible; kit: mapped -> kit op allset.uv_map_border
- UV Editor/Modify/Match Grid: Maya nothing visible; kit: mapped -> kit op allset.uv_match_grid
- UV Editor/Modify/Match UVs: Maya nothing visible; kit: mapped -> kit op uv.remove_doubles
- UV Editor/Modify/Normalize: Maya nothing visible; kit: mapped -> kit op allset.uv_normalize
- UV Editor/Modify/Optimize: Maya nothing visible; kit: mapped -> kit op allset.uv_optimize
- UV Editor/Modify/Orient Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_orient_shells
- UV Editor/Modify/Orient Shells to Edges: Maya nothing visible; kit: mapped -> kit op allset.uv_orient_edges
- UV Editor/Modify/Randomize Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_randomize
- UV Editor/Modify/Rotate: Maya nothing visible; kit: mapped -> kit op transform.rotate
- UV Editor/Modify/Snap Together: Maya nothing visible; kit: mapped -> kit op allset.uv_snap_together
- UV Editor/Modify/Snap and Stack: Maya nothing visible; kit: mapped -> kit op allset.uv_snap_stack
- UV Editor/Modify/Stack Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_stack
- UV Editor/Modify/Stack Similar Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_stack_similar
- UV Editor/Modify/Stack and Orient Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_stack
- UV Editor/Modify/Straighten Border: Maya nothing visible; kit: mapped -> kit op allset.uv_straighten_border
- UV Editor/Modify/Straighten Shell: Maya nothing visible; kit: mapped -> kit op allset.uv_straighten_shell
- UV Editor/Modify/Straighten UVs: Maya nothing visible; kit: mapped -> kit op allset.uv_straighten_uvs
- UV Editor/Modify/Unfold: Maya nothing visible; kit: mapped -> kit op allset.uv_unfold
- UV Editor/Modify/Unitize: Maya nothing visible; kit: mapped -> kit op allset.uv_unitize
- UV Editor/Modify/Unstack Shells: Maya nothing visible; kit: mapped -> kit op allset.uv_unstack
- UV Editor/Select/All: Maya nothing visible; kit: mapped -> kit op uv.select_all
- UV Editor/Select/Back-Facing: Maya nothing visible; kit: mapped -> kit op allset.uv_select_facing
- UV Editor/Select/Clear: Maya nothing visible; kit: mapped -> kit op uv.select_all
- UV Editor/Select/Components/Edge: Maya nothing visible; kit: mapped -> kit op allset.uv_component
- UV Editor/Select/Components/Face: Maya nothing visible; kit: mapped -> kit op allset.uv_component
- UV Editor/Select/Components/UV: Maya nothing visible; kit: mapped -> kit op allset.uv_component
- UV Editor/Select/Components/UV Shell: Maya nothing visible; kit: mapped -> kit op allset.uv_component
- UV Editor/Select/Components/Vertex: Maya nothing visible; kit: mapped -> kit op allset.uv_component
- UV Editor/Select/Convert Selection/To Connected Faces: Maya nothing visible; kit: mapped -> kit op allset.uv_to_connected_faces
- UV Editor/Select/Convert Selection/To Contained Edges: Maya nothing visible; kit: mapped -> kit op mesh.select_mode
- UV Editor/Select/Convert Selection/To Contained Faces: Maya nothing visible; kit: mapped -> kit op mesh.select_mode
- UV Editor/Select/Convert Selection/To Edge Loop: Maya nothing visible; kit: mapped -> kit op allset.select_loops
- UV Editor/Select/Convert Selection/To Edge Perimeter: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Convert Selection/To Edge Ring: Maya nothing visible; kit: mapped -> kit op allset.select_loops
- UV Editor/Select/Convert Selection/To Edges: Maya nothing visible; kit: mapped -> kit op allset.uv_convert
- UV Editor/Select/Convert Selection/To Face Path: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Convert Selection/To Face Perimeter: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Convert Selection/To Faces: Maya nothing visible; kit: mapped -> kit op allset.uv_convert
- UV Editor/Select/Convert Selection/To UV Edge Loop: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Convert Selection/To UV Perimeter: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Convert Selection/To UV Shell: Maya nothing visible; kit: mapped -> kit op allset.uv_component
- UV Editor/Select/Convert Selection/To UV Shell Border: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Convert Selection/To UVs: Maya nothing visible; kit: mapped -> kit op allset.uv_convert
- UV Editor/Select/Convert Selection/To Vertex Perimeter: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Convert Selection/To Vertices: Maya nothing visible; kit: mapped -> kit op allset.uv_convert
- UV Editor/Select/Front-Facing: Maya nothing visible; kit: mapped -> kit op allset.uv_select_facing
- UV Editor/Select/Grow: Maya nothing visible; kit: mapped -> kit op uv.select_more
- UV Editor/Select/Grow Along Loop: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Inverse: Maya nothing visible; kit: mapped -> kit op uv.select_all
- UV Editor/Select/Non-Overlapping: Maya nothing visible; kit: mapped -> kit op allset.uv_select_non_overlapping
- UV Editor/Select/Overlapping: Maya nothing visible; kit: mapped -> kit op uv.select_overlap
- UV Editor/Select/Shrink: Maya nothing visible; kit: mapped -> kit op uv.select_less
- UV Editor/Select/Shrink Along Loop: Maya nothing visible; kit: mapped -> kit op allset.select_convert
- UV Editor/Select/Texture Borders: Maya nothing visible; kit: mapped -> kit op allset.uv_select_texture_borders
- UV Editor/Select/Unmapped Faces: Maya nothing visible; kit: mapped -> kit op allset.uv_select_unmapped
- UV Editor/Textures/Checker Map: Maya nothing visible; kit: mapped -> kit op allset.checker_toggle
- UV Editor/Tools/Hide UV Toolkit: Maya nothing visible; kit: mapped -> kit prop space_data.show_region_ui
- UV Editor/Tools/Select: Maya nothing visible; kit: mapped -> kit op wm.tool_set_by_id
- UV Editor/UV Sets/Copy UVs to UV Set/Copy into New UV Set: Maya nothing visible; kit: mapped -> kit op mesh.uv_texture_add
- UV Editor/UV Sets/Copy UVs to UV Set/map1: Maya nothing visible; kit: mapped -> kit op allset.uv_set_copy_to
- UV Editor/UV Sets/Create Empty UV Set: Maya nothing visible; kit: mapped -> kit op mesh.uv_texture_add
- UV Editor/UV Sets/Delete Current UV Set: Maya nothing visible; kit: mapped -> kit op mesh.uv_texture_remove
- UV Editor/UV Sets/Rename Current UV Set...: Maya Rename Current UV Set Options; kit: mapped -> kit op allset.uv_set_rename
- UV Editor/UV Sets/UV Set Editor: Maya UV Set Editor; kit: mapped -> kit op allset.open_editor
- UV Editor/View/Frame All: Maya nothing visible; kit: mapped -> kit op image.view_all
- UV Editor/View/Frame Selection: Maya nothing visible; kit: mapped -> kit op image.view_selected
- UV Editor/View/Grid: Maya nothing visible; kit: mapped -> kit prop space_data.overlay.show_grid_background
- UV Editor/View/Heads-Up Display/UV Statistics: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_uv_hud_statistics
- UV Editor/View/Isolate Select/Add Selected: Maya nothing visible; kit: mapped -> kit op allset.uv_isolate_edit
- UV Editor/View/Isolate Select/Remove All: Maya nothing visible; kit: mapped -> kit op allset.uv_isolate_edit
- UV Editor/View/Isolate Select/Remove Selected: Maya nothing visible; kit: mapped -> kit op allset.uv_isolate_edit
- UV Editor/View/Shaded: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_uv_face_colors
- UV Editor/View/Texture Borders: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_uv_texture_borders
- UV Editor/View/Toggle Shell Borders: Maya nothing visible; kit: mapped -> kit op allset.uv_display
- UV Editor/View/UV Distortion: Maya nothing visible; kit: mapped -> kit prop space_data.uv_editor.show_stretch
- UV Editor/View/Wireframe: Maya nothing visible; kit: mapped -> kit prop window_manager.allset_uv_face_colors
- Attribute Editor/Attributes/Add Attributes...: Maya Add Attribute: |probeSphere; kit: unmapped
- Attribute Editor/Attributes/Delete Attributes...: Maya Delete Attribute: |probeSphere; kit: unmapped
- Attribute Editor/Attributes/Edit Attributes...: Maya Edit Attribute: |probeSphere; kit: unmapped
- Attribute Editor/Focus/|probeSphere: Maya nothing visible; kit: unmapped
- Attribute Editor/List/Load Selected Attributes: Maya nothing visible; kit: unmapped
- Attribute Editor/Selected/probeSphere: Maya nothing visible; kit: unmapped
- Attribute Editor/Show/Add Filter Types for Related: Maya nothing visible; kit: unmapped
- Attribute Editor/Show/Add Filter Types for Selected: Maya modal dialog; kit: unmapped
- Attribute Editor/Show/Add New Filter Type...: Maya modal dialog; kit: unmapped
- Attribute Editor/Show/By Node Type/Disable All: Maya nothing visible; kit: unmapped
- Attribute Editor/Show/By Node Type/Enable All: Maya nothing visible; kit: unmapped
- Attribute Editor/Show/By Node Type/Toggle All: Maya nothing visible; kit: unmapped
- Attribute Editor/Show/Remove Filter Type/All: Maya modal dialog; kit: unmapped
- Attribute Editor/Show/Remove Filter Type/typeAdjust: Maya nothing visible; kit: unmapped
- Attribute Editor/Show/Save Show Preset: Maya modal dialog; kit: unmapped
- Camera Sequencer/Create/Shot: Maya nothing visible; kit: unmapped
- Camera Sequencer/Create/Shot from Time Slider: Maya nothing visible; kit: unmapped
- Camera Sequencer/Create/Ubercam: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Copy: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Paste: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Redo: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Remove Shot Gaps and Overlaps/All Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Remove Shot Gaps and Overlaps/Selected Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Remove Shot Gaps/All Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Remove Shot Gaps/Selected Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Remove Shot Overlaps/All Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Remove Shot Overlaps/Selected Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Snap to Next: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Snap to Next (Current Track): Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Snap to Previous: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Snap to Previous (Current Track): Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Split Clip: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Swap Shot After: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Swap Shot Before: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Trim After: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Trim Before: Maya nothing visible; kit: unmapped
- Camera Sequencer/Edit/Undo: Maya nothing visible; kit: unmapped
- Camera Sequencer/File/Export Editorial...: Maya modal dialog; kit: unmapped
- Camera Sequencer/File/Import Editorial...: Maya modal dialog; kit: unmapped
- Camera Sequencer/File/Import Sequencer Audio...: Maya modal dialog; kit: unmapped
- Camera Sequencer/File/Import Shot Audio...: Maya modal dialog; kit: unmapped
- Camera Sequencer/Group/Create Group: Maya nothing visible; kit: unmapped
- Camera Sequencer/Group/Delete Group and Contents: Maya nothing visible; kit: unmapped
- Camera Sequencer/Group/Ungroup: Maya nothing visible; kit: unmapped
- Camera Sequencer/Modify/Attribute Editor...: Maya nothing visible; kit: unmapped
- Camera Sequencer/Modify/Image Plane Attribute Editor...: Maya nothing visible; kit: unmapped
- Camera Sequencer/Playblast/Playblast All Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Playblast/Playblast Selected Shots: Maya nothing visible; kit: unmapped
- Camera Sequencer/Playblast/Playblast Sequence: Maya nothing visible; kit: unmapped
- Camera Sequencer/Playblast/Re-Playblast Selected Shot: Maya nothing visible; kit: unmapped
- Camera Sequencer/View/Center Current Time: Maya nothing visible; kit: unmapped
- Camera Sequencer/View/Frame All: Maya nothing visible; kit: unmapped
- Camera Sequencer/View/Frame Playback Range: Maya nothing visible; kit: unmapped
- Camera Sequencer/View/Frame Selection: Maya nothing visible; kit: unmapped
- Camera Sequencer/View/Playback Range/Range from Selection: Maya nothing visible; kit: unmapped
- Camera Sequencer/View/Playback Range/Range from View: Maya nothing visible; kit: unmapped
- Camera Sequencer/View/Playlist...: Maya Shot Playlist; kit: unmapped
- Channel Box/Channels/Add to Selected Layers: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Break Connections: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Breakdown All: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Breakdown Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Copy Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Copy Selected Attribute Values: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Cut Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Delete Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Duplicate Values: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Freeze/All: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Freeze/Rotate: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Freeze/Scale: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Freeze/Translate: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Hide Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Key All Keyable: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Key Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Lock Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Lock and Hide Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Make Selected Keyable: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Make Selected Nonkeyable: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Mute All: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Mute Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Paste Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Paste Selected Attribute Values: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Remove From Selected Layers: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Select Connection: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Unlock Selected: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Unmute All: Maya nothing visible; kit: unmapped
- Channel Box/Channels/Unmute Selected: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Add Attribute: Maya Add Attribute: |probeSphere; kit: unmapped
- Channel Box/Edit/Attribute Editor: Maya Attribute Editor; kit: unmapped
- Channel Box/Edit/Channel Control: Maya Channel Control - probeSphere; kit: unmapped
- Channel Box/Edit/Connection Editor: Maya Connection Editor ; kit: unmapped
- Channel Box/Edit/Delete Attributes: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Delete History: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Delete Node: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Duplicate Attribute: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Edit Attribute: Maya Edit Attribute: |probeSphere; kit: unmapped
- Channel Box/Edit/Expressions...: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Graph Editor: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Lock Unpublished Attributes: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Material Attributes: Maya Attribute Editor; kit: unmapped
- Channel Box/Edit/Publish to Asset: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Select Node: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Set Driven Key...: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Settings/Change Precision...: Maya modal dialog; kit: unmapped
- Channel Box/Edit/Settings/Reset to Default: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Unlock Unpublished Attributes: Maya nothing visible; kit: unmapped
- Channel Box/Edit/Unpublish from Asset: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Add Selected Objects: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Attribute Editor: Maya Attribute Editor; kit: unmapped
- Channel Box/Layers/Attributes: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Create Empty Layer: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Create Layer from Selected: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Create Override Layer: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Create Override Layer from Selected: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Delete: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Delete Empty Layers: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Delete Selected Layers: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Delete Unused Layers: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Duplicate Layer: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Duplicate Layer (No Animation): Maya nothing visible; kit: unmapped
- Channel Box/Layers/Empty: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Export Branch...: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Export Layer...: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Extract Non-Layered Animation for All Objects: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Extract Non-Layered Animation for Selected Objects: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Extract Selected Objects: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Membership: Maya Relationship Editor; kit: unmapped
- Channel Box/Layers/Merge Layers: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Package into Assets: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Remove Selected Objects: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Remove Selected Objects from Selected Layers: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Select All: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Select Branch: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Select Layer Node: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Select Objects: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Select Objects in Selected Layers: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Bounding Box: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Full Detail: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Invisible: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Invisible Playback: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Normal: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Shaded: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Template: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Textured: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Unshaded: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Untextured: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Visible: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set All Layers/Visible Playback: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Bounding Box: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Full Detail: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Invisible: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Invisible Playback: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Normal: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Shaded: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Template: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Textured: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Unshaded: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Untextured: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Visible: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Only Selected Layers/Visible Playback: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Bounding Box: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Full Detail: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Invisible: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Invisible Playback: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Normal: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Shaded: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Template: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Textured: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Unshaded: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Untextured: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Visible: Maya nothing visible; kit: unmapped
- Channel Box/Layers/Set Selected Layers/Visible Playback: Maya nothing visible; kit: unmapped
- Channel Box/Object/probeSphere: Maya nothing visible; kit: unmapped
- Channel Box/Show/Attributes/Clear Below: Maya nothing visible; kit: unmapped
- Channel Box/Show/Create Entry...: Maya Create Entry; kit: unmapped
- Channel Box/Show/Delete Entry...: Maya Delete Entry; kit: unmapped
- Channel Box/Show/Floating Window...: Maya Animation Layer Editor; kit: unmapped
- Channel Box/Show/Select Attributes...: Maya Select Attributes; kit: unmapped
- Channel Box/Show/Show All: Maya nothing visible; kit: unmapped
- Channel Box/Show/Show Selected Type(s): Maya nothing visible; kit: unmapped
- Component Editor/Layout/Show Selected Columns: Maya nothing visible; kit: unmapped
- Component Editor/Layout/Show Selected Objects: Maya nothing visible; kit: unmapped
- Component Editor/Options/Change Precision...: Maya modal dialog; kit: unmapped
- Component Editor/Options/Delete Current Layout: Maya nothing visible; kit: unmapped
- Component Editor/Options/Remember This Layout...: Maya modal dialog; kit: unmapped
- Dope Sheet/Channels/Spreadsheet...: Maya nothing visible; kit: unmapped
- Dope Sheet/Edit/Transformation Tools/Move Nearest Picked Key: Maya tool tool Move Nearest Picked Key Tool; kit: unmapped
- Dope Sheet/Edit/Transformation Tools/Select Keys: Maya tool tool Select keys; kit: unmapped
- Dope Sheet/Edit/Transformation Tools/Select Tool: Maya nothing visible; kit: unmapped
- Dope Sheet/Show/Auxiliary Nodes...: Maya Auxiliary Nodes; kit: unmapped
- Dope Sheet/Show/Create Entry...: Maya Create Entry; kit: unmapped
- Dope Sheet/Show/Delete Entry...: Maya Delete Entry; kit: unmapped
- Dope Sheet/Show/Select Attributes...: Maya Select Attributes; kit: unmapped
- Dope Sheet/Show/Show Selected Type(s): Maya nothing visible; kit: unmapped
- Graph Editor/Curves/Spreadsheet...: Maya nothing visible; kit: unmapped
- Graph Editor/Edit/Scene Time Warp/Add Scene Time Warp: Maya nothing visible; kit: unmapped
- Graph Editor/Edit/Scene Time Warp/Delete Scene Time Warp: Maya nothing visible; kit: unmapped
- Graph Editor/Edit/Scene Time Warp/Select Scene Time Warp: Maya nothing visible; kit: unmapped
- Graph Editor/Edit/Transformation Tools/Lattice Deform Keys Tool: Maya tool tool Lattice Deform Keys; kit: unmapped
- Graph Editor/List/Bookmarks/Remove All Bookmarks: Maya nothing visible; kit: unmapped
- Graph Editor/List/Show Animated Shapes/None: Maya nothing visible; kit: unmapped
- Graph Editor/List/Show Animated Shapes/One: Maya nothing visible; kit: unmapped
- Graph Editor/Show/Auxiliary Nodes...: Maya Auxiliary Nodes; kit: unmapped
- Graph Editor/Show/Create Entry...: Maya Create Entry; kit: unmapped
- Graph Editor/Show/Delete Entry...: Maya Delete Entry; kit: unmapped
- Graph Editor/Show/Select Attributes...: Maya Select Attributes; kit: unmapped
- Graph Editor/Show/Show Selected Type(s): Maya nothing visible; kit: unmapped
- Graph Editor/View/Redo View Change: Maya nothing visible; kit: unmapped
- Graph Editor/View/Show Results: Maya nothing visible; kit: unmapped
- Graph Editor/View/Theme/Classic: Maya nothing visible; kit: unmapped
- Graph Editor/View/Theme/Colorblind Compatible: Maya nothing visible; kit: unmapped
- Graph Editor/View/Theme/Dark: Maya nothing visible; kit: unmapped
- Graph Editor/View/Theme/Export Current Theme: Maya nothing visible; kit: unmapped
- Graph Editor/View/Theme/Light: Maya nothing visible; kit: unmapped
- Graph Editor/View/Theme/TRS Distinct: Maya nothing visible; kit: unmapped
- Graph Editor/View/Undo View Change: Maya nothing visible; kit: unmapped
- Hypergraph/Bookmarks/Bookmark Editor...: Maya Bookmarks; kit: unmapped
- Hypergraph/Bookmarks/Create Bookmark: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Create: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Publish Child Anchor: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Publish Parent Anchor: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Unpublish Child Anchor: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Advanced Assets/Unpublish Parent Anchor: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Collapse Asset: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Create Asset with Transform: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Expand Asset: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Publish Connections: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Remove Asset: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Asset/Transfer Attribute Values: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Attributes...: Maya Attribute Editor; kit: unmapped
- Hypergraph/Edit/Clear View: Maya modal dialog; kit: unmapped
- Hypergraph/Edit/Collapse: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Expand: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Expand All: Maya nothing visible; kit: unmapped
- Hypergraph/Edit/Rename: Maya modal dialog; kit: unmapped
- Hypergraph/Edit/Reset Freeform Layout: Maya modal dialog; kit: unmapped
- Hypergraph/Edit/Show Selected: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Decrease Depth Traversal: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Increase Depth Traversal: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Input Connections: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Input and Output Connections: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Layout: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Output Connections: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Rebuild: Maya nothing visible; kit: unmapped
- Hypergraph/Graph/Scene Hierarchy: Maya nothing visible; kit: unmapped
- Hypergraph/Options/Heat Map Display: Maya nothing visible; kit: unmapped
- Hypergraph/Rendering/Create Render Node...: Maya Create Render Node; kit: unmapped
- Hypergraph/Rendering/Show Lights: Maya nothing visible; kit: unmapped
- Hypergraph/Rendering/Show Materials: Maya nothing visible; kit: unmapped
- Hypergraph/Rendering/Show Shading Groups: Maya nothing visible; kit: unmapped
- Hypergraph/Rendering/Show Textures: Maya nothing visible; kit: unmapped
- Hypergraph/Show/Auxiliary Nodes...: Maya Auxiliary Nodes; kit: unmapped
- Hypergraph/Show/Create Entry...: Maya Create Entry; kit: unmapped
- Hypergraph/Show/Delete Entry...: Maya Delete Entry; kit: unmapped
- Hypergraph/Show/Objects/Clear Below: Maya nothing visible; kit: unmapped
- Hypergraph/Show/Select Attributes...: Maya Select Attributes; kit: unmapped
- Hypergraph/Show/Show All: Maya nothing visible; kit: unmapped
- Hypergraph/Show/Show Selected Type(s): Maya nothing visible; kit: unmapped
- Hypergraph/View/Frame All: Maya nothing visible; kit: unmapped
- Hypergraph/View/Frame Branch: Maya nothing visible; kit: unmapped
- Hypergraph/View/Frame Hierarchy: Maya nothing visible; kit: unmapped
- Hypergraph/View/Frame Selection: Maya nothing visible; kit: unmapped
- Hypergraph/View/Next View: Maya nothing visible; kit: unmapped
- Hypergraph/View/Previous View: Maya nothing visible; kit: unmapped
- Hypergraph/View/Set Background Image...: Maya Adjust Image; kit: unmapped
- Hypershade/Create/2D Textures/Bulge: Maya nothing visible; kit: unmapped
- Hypershade/Create/2D Textures/Cloth: Maya nothing visible; kit: unmapped
- Hypershade/Create/2D Textures/Fluid Texture 2D: Maya nothing visible; kit: unmapped
- Hypershade/Create/2D Textures/Mandelbrot: Maya nothing visible; kit: unmapped
- Hypershade/Create/2D Textures/Ocean: Maya nothing visible; kit: unmapped
- Hypershade/Create/2D Textures/Point Values: Maya nothing visible; kit: unmapped
- Hypershade/Create/3D Textures/Crater: Maya nothing visible; kit: unmapped
- Hypershade/Create/3D Textures/Fluid Texture 3D: Maya nothing visible; kit: unmapped
- Hypershade/Create/3D Textures/Mandelbrot 3D: Maya nothing visible; kit: unmapped
- Hypershade/Create/3D Textures/Snow: Maya nothing visible; kit: unmapped
- Hypershade/Create/Color Utilities/Color Condition: Maya nothing visible; kit: unmapped
- Hypershade/Create/Color Utilities/Color Mask: Maya nothing visible; kit: unmapped
- Hypershade/Create/Color Utilities/Color Profile: Maya nothing visible; kit: unmapped
- Hypershade/Create/Color Utilities/Float Logic: Maya nothing visible; kit: unmapped
- Hypershade/Create/Color Utilities/Premultiply: Maya nothing visible; kit: unmapped
- Hypershade/Create/Color Utilities/Surf. Luminance: Maya nothing visible; kit: unmapped
- Hypershade/Create/Color Utilities/Unpremultiply: Maya nothing visible; kit: unmapped
- Hypershade/Create/Environment Textures/Env Chrome: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Array Mapper: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Blend Device: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Height Field: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Light Info: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Projection: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Stencil: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Xgm Hair Mapping: Maya nothing visible; kit: unmapped
- Hypershade/Create/General Utilities/Xgm Se Expr: Maya nothing visible; kit: unmapped
- Hypershade/Create/Glow/Optical FX: Maya nothing visible; kit: unmapped
- Hypershade/Create/Lights/Ambient Light: Maya nothing visible; kit: unmapped
- Hypershade/Create/Lights/Volume Light: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Operation/Angle Between Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Operation/Negate Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Axis From Matrix Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Column From Matrix Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Determinant Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Distance Between Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Multiply Point By Matrix Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Multiply Vector By Matrix Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Point Matrix Multiply Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Row From Matrix Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Scale From Matrix Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Linear Utilities/Transformation/Translation From Matrix Double Linear: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Comparison/And: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Comparison/Not: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Comparison/Or: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Conversion/Axis Angle To Quat: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Conversion/Euler To Quat: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Conversion/Quat To Axis Angle: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Conversion/Quat To Euler: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Conversion/Time Function: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Conversion/Time To Unit Conversion: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Conversion/Unit To Time Conversion: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Angle Between: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Blend Weighted: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Negate: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Add: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Conjugate: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Invert: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Negate: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Normalize: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Prod: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Slerp: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Operation/Quat Sub: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Rounding/Sampler: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Add Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Axis From Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Column From Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Determinant: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Four By Four Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Hold Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Inverse Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Mult Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Multiply Point By Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Multiply Vector By Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Rotation From Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Row From Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Scale From Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Translation From Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Transpose Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Math Utilities/Transformation/Weighted Add Matrix: Maya nothing visible; kit: unmapped
- Hypershade/Create/Rendering/Render Pass: Maya nothing visible; kit: unmapped
- Hypershade/Create/Rendering/Render Target: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Choice: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Chooser: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Color Logic: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Curve Info: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Float Condition: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Float Mask: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Frame Cache: Maya nothing visible; kit: unmapped
- Hypershade/Create/Scalar Utilities/Surface Info: Maya nothing visible; kit: unmapped
- Hypershade/Create/Switch Utilities/Double Switch: Maya nothing visible; kit: unmapped
- Hypershade/Create/Switch Utilities/Quad Switch: Maya nothing visible; kit: unmapped
- Hypershade/Create/Switch Utilities/Single Switch: Maya nothing visible; kit: unmapped
- Hypershade/Create/Switch Utilities/Triple Switch: Maya nothing visible; kit: unmapped
- Hypershade/Create/Volumetric Materials/Fluid Shape: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Convert PSD to File Texture: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Convert PSD to Layered Texture: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Convert to File Texture (Maya Software): Maya nothing visible; kit: unmapped
- Hypershade/Edit/Create PSD Network...: Maya Create PSD Network Options; kit: unmapped
- Hypershade/Edit/Delete All by Type/Bake Sets: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Delete All by Type/Textures: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Delete All by Type/Utilities: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Delete Duplicate Shading Networks: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Edit PSD Network...: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Edit Texture: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Render Texture Range: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Revert Selected Swatches: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Select All by Type/Bake Sets: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Select All by Type/Cameras and Image Planes: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Select All by Type/Shading Groups and Materials: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Select All by Type/Textures: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Select All by Type/Utilities: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Test Texture: Maya nothing visible; kit: unmapped
- Hypershade/Edit/Update PSD Networks: Maya nothing visible; kit: unmapped
- Hypershade/Graph/Add Selected to Graph: Maya nothing visible; kit: unmapped
- Hypershade/Graph/Clear Graph: Maya nothing visible; kit: unmapped
- Hypershade/Graph/Rearrange Graph: Maya nothing visible; kit: unmapped
- Hypershade/Graph/Remove Selected from Graph: Maya nothing visible; kit: unmapped
- Hypershade/Tabs/Create New Tab...: Maya Create New Tab; kit: unmapped
- Hypershade/Tabs/Move Tab Left: Maya nothing visible; kit: unmapped
- Hypershade/Tabs/Move Tab Right: Maya nothing visible; kit: unmapped
- Hypershade/Tabs/Remove Tab: Maya modal dialog; kit: unmapped
- Hypershade/Tabs/Rename Tab...: Maya Rename Tab; kit: unmapped
- Hypershade/Window/Bins...: Maya nothing visible; kit: unmapped
- Hypershade/Window/Viewport...: Maya nothing visible; kit: unmapped
- Node Editor/Bookmarks/Bookmark Editor...: Maya Bookmarks; kit: unmapped
- Node Editor/Bookmarks/Create Bookmark: Maya modal dialog; kit: unmapped
- Node Editor/Edit/Connected Mode: Maya nothing visible; kit: unmapped
- Node Editor/Edit/Custom Mode: Maya nothing visible; kit: unmapped
- Node Editor/Edit/Full Mode: Maya nothing visible; kit: unmapped
- Node Editor/Edit/Pin: Maya nothing visible; kit: unmapped
- Node Editor/Edit/Simple Mode: Maya nothing visible; kit: unmapped
- Node Editor/Edit/Unpin: Maya nothing visible; kit: unmapped
- Node Editor/Show/Auxiliary Nodes...: Maya Auxiliary Nodes; kit: unmapped
- Node Editor/Show/Create Entry...: Maya Create Entry; kit: unmapped
- Node Editor/Show/Delete Entry...: Maya Delete Entry; kit: unmapped
- Node Editor/Show/Objects/Clear Below: Maya nothing visible; kit: unmapped
- Node Editor/Show/Select Attributes...: Maya Select Attributes; kit: unmapped
- Node Editor/Show/Show All: Maya nothing visible; kit: unmapped
- Node Editor/Show/Show Selected Type(s): Maya nothing visible; kit: unmapped
- Node Editor/Tabs/Close Active Tab: Maya nothing visible; kit: unmapped
- Node Editor/Tabs/Close All Tabs: Maya nothing visible; kit: unmapped
- Node Editor/Tabs/Create Tab: Maya nothing visible; kit: unmapped
- Node Editor/Tabs/Re-dock this tab: Maya nothing visible; kit: unmapped
- Node Editor/Tabs/Rename Active Tab: Maya nothing visible; kit: unmapped
- Node Editor/Tabs/Restore last closed tab: Maya nothing visible; kit: unmapped
- Node Editor/View/Frame All: Maya nothing visible; kit: unmapped
- Node Editor/View/Frame Selection: Maya nothing visible; kit: unmapped
- Node Editor/View/Zoom In: Maya nothing visible; kit: unmapped
- Node Editor/View/Zoom Out: Maya nothing visible; kit: unmapped
- Outliner/Show/Attributes/Clear Below: Maya nothing visible; kit: unmapped
- Outliner/Show/Auxiliary Nodes...: Maya Auxiliary Nodes; kit: unmapped
- Outliner/Show/Create Entry...: Maya Create Entry; kit: unmapped
- Outliner/Show/Delete Entry...: Maya Delete Entry; kit: unmapped
- Outliner/Show/Objects/Clear Below: Maya nothing visible; kit: unmapped
- Outliner/Show/Select Attributes...: Maya Select Attributes; kit: unmapped
- Outliner/Show/Show All: Maya nothing visible; kit: unmapped
- Outliner/Show/Show Selected Type(s): Maya nothing visible; kit: unmapped
- Reference Editor/Cameras/New Perspective: Maya nothing visible; kit: unmapped
- Reference Editor/Cameras/persp: Maya nothing visible; kit: unmapped
- Reference Editor/File/List Unknown Edits...: Maya nothing visible; kit: unmapped
- Reference Editor/File/Save Reference Edits: Maya nothing visible; kit: unmapped
- Reference Editor/Proxy/Add Proxy: Maya nothing visible; kit: unmapped
- Reference Editor/Proxy/Export Proxy Asset...: Maya nothing visible; kit: unmapped
- Reference Editor/Shading/Apply Current to All: Maya nothing visible; kit: unmapped
- Reference Editor/Shading/Cycle rig display mode: Maya nothing visible; kit: unmapped
- Reference Editor/Shading/Hardware Fog: Maya nothing visible; kit: unmapped
- Reference Editor/Show/Delete Current Preset: Maya nothing visible; kit: unmapped
- Reference Editor/Show/Isolate Select/Add Selected Objects: Maya nothing visible; kit: unmapped
- Reference Editor/Show/Isolate Select/Bookmarks/Bookmark Current Objects: Maya nothing visible; kit: unmapped
- Reference Editor/Show/Isolate Select/Load Selected Objects: Maya nothing visible; kit: unmapped
- Reference Editor/Show/Isolate Select/Remove Selected Objects: Maya nothing visible; kit: unmapped
- Reference Editor/Show/Reset Current Preset: Maya nothing visible; kit: unmapped
- Reference Editor/Show/Save Current Selection...: Maya modal dialog; kit: unmapped
- Reference Editor/Show/Viewport/Grid: Maya nothing visible; kit: unmapped
- Reference Editor/View/View All References: Maya nothing visible; kit: unmapped
- Reference Editor/View/View Selected References: Maya nothing visible; kit: unmapped
- Render View/Display/Render Info/Custom Comment...: Maya modal dialog; kit: unmapped
- Render View/File/Close IPR File...: Maya nothing visible; kit: unmapped
- Render View/File/Keep Image in Render View: Maya nothing visible; kit: unmapped
- Render View/File/Open IPR File...: Maya modal dialog; kit: unmapped
- Render View/File/Open Image...: Maya modal dialog; kit: unmapped
- Render View/File/Remove All Images from Render View: Maya nothing visible; kit: unmapped
- Render View/File/Remove Image from Render View: Maya nothing visible; kit: unmapped
- Render View/File/Render Diagnostics...: Maya nothing visible; kit: unmapped
- Render View/File/Save IPR File...: Maya modal dialog; kit: unmapped
- Render View/File/Save Image...: Maya modal dialog; kit: unmapped
- Render View/IPR/Redo Previous IPR Render: Maya nothing visible; kit: unmapped
- Render View/IPR/Refresh IPR Image: Maya nothing visible; kit: unmapped
- Render View/IPR/Update Image Planes/Background: Maya nothing visible; kit: unmapped
- Render View/IPR/Update Shadow Maps: Maya nothing visible; kit: unmapped
- Render View/Options/Render Settings ...: Maya Render Settings; kit: unmapped
- Render View/Render/Redo Previous Render: Maya nothing visible; kit: unmapped
- Render View/Render/Render Region: Maya nothing visible; kit: unmapped
- Render View/Render/Render Sequence: Maya nothing visible; kit: unmapped
- Render View/Render/Render/Current (perspShape): Maya nothing visible; kit: unmapped
- Render View/Render/Render/front: Maya nothing visible; kit: unmapped
- Render View/Render/Render/persp: Maya nothing visible; kit: unmapped
- Render View/Render/Render/side: Maya nothing visible; kit: unmapped
- Render View/Render/Render/top: Maya nothing visible; kit: unmapped
- Render View/Render/Snapshot/Current (perspShape): Maya nothing visible; kit: unmapped
- Render View/Render/Snapshot/front: Maya nothing visible; kit: unmapped
- Render View/Render/Snapshot/persp: Maya nothing visible; kit: unmapped
- Render View/Render/Snapshot/side: Maya nothing visible; kit: unmapped
- Render View/Render/Snapshot/top: Maya nothing visible; kit: unmapped
- Render View/View/Frame Image: Maya nothing visible; kit: unmapped
- Render View/View/Frame Region: Maya nothing visible; kit: unmapped
- Render View/View/Grab swatch to Hypershade: Maya nothing visible; kit: unmapped
- Render View/View/Real Size: Maya nothing visible; kit: unmapped
- Render View/View/Reset Region Marquee: Maya nothing visible; kit: unmapped
- Render View/View/Show Region Marquee: Maya nothing visible; kit: unmapped
- Script Editor/File/Save All Script Tabs: Maya nothing visible; kit: unmapped
- Script Editor/Tabs/Delete All Other Tabs: Maya nothing visible; kit: unmapped
- Script Editor/Tabs/Go to Next Tab: Maya nothing visible; kit: unmapped
- Script Editor/Tabs/Go to Previous Tab: Maya nothing visible; kit: unmapped
- Shape Editor/Edit/Group: Maya nothing visible; kit: unmapped
- Shape Editor/File/Export Shapes: Maya nothing visible; kit: unmapped
- Shape Editor/File/Import Shapes: Maya nothing visible; kit: unmapped
- Shape Editor/Shapes/Merge Targets: Maya nothing visible; kit: unmapped
- Time Editor/Bake/Bake to New Clip: Maya nothing visible; kit: unmapped
- Time Editor/Bake/Bake to New Clip and Delete: Maya nothing visible; kit: unmapped
- Time Editor/Bake/Bake to Scene: Maya nothing visible; kit: unmapped
- Time Editor/Bake/Bake to Scene and Delete: Maya nothing visible; kit: unmapped
- Time Editor/Bake/Flatten Layers: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Create Additive: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Create Override: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Create Transition: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Graph Weight Curve: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Group: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Make Animation Source Unique: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Remove Transition: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Rename Clip...: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Select Driven Objects: Maya nothing visible; kit: unmapped
- Time Editor/Clip/Ungroup: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Copy: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Cut: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Delete: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Paste: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Redo: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Reset Timing: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Scale End to Current Frame: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Scale Start to Current Frame: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Split Clip at Current Frame: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Trim After: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Trim Before: Maya nothing visible; kit: unmapped
- Time Editor/Edit/Undo: Maya nothing visible; kit: unmapped
- Time Editor/File/Add Animation from Scene Selection: Maya nothing visible; kit: unmapped
- Time Editor/File/Add Pose from Scene Selection: Maya nothing visible; kit: unmapped
- Time Editor/File/All Clips to FBX...: Maya modal dialog; kit: unmapped
- Time Editor/File/Export Selected...: Maya nothing visible; kit: unmapped
- Time Editor/File/Import Animation Clip...: Maya modal dialog; kit: unmapped
- Time Editor/File/Import Animation Source Only...: Maya modal dialog; kit: unmapped
- Time Editor/File/Import Audio Clip...: Maya modal dialog; kit: unmapped
- Time Editor/File/Open Content Browser...: Maya Content Browser; kit: unmapped
- Time Editor/File/Time Editor Hotkeys...: Maya Hotkey Editor; kit: unmapped
- Time Editor/File/Time Editor Preferences...: Maya Preferences; kit: unmapped
- Time Editor/Relocate/Create Relocator: Maya nothing visible; kit: unmapped
- Time Editor/Relocate/Edit Relocator: Maya nothing visible; kit: unmapped
- Time Editor/Relocate/Match Relocators...: Maya nothing visible; kit: unmapped
- Time Editor/Relocate/Remove Relocator: Maya nothing visible; kit: unmapped
- Time Editor/Relocate/Reset Relocator: Maya nothing visible; kit: unmapped
- Time Editor/Relocate/Select Relocator: Maya nothing visible; kit: unmapped
- Time Editor/Retime/Convert to Speed Curve: Maya nothing visible; kit: unmapped
- Time Editor/Retime/Create and Edit Speed Curve: Maya nothing visible; kit: unmapped
- Time Editor/Retime/Create and Edit Time Warp: Maya nothing visible; kit: unmapped
- Time Editor/Retime/Delete: Maya nothing visible; kit: unmapped
- Time Editor/Retime/Edit: Maya nothing visible; kit: unmapped
- Time Editor/Retime/Reset: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Add to Soloed Tracks: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Animation Track: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Audio Track: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Delete Tracks: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Mute Tracks: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Solo Tracks: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Undo Soloing: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Unmute All Tracks: Maya nothing visible; kit: unmapped
- Time Editor/Tracks/Unmute Tracks: Maya nothing visible; kit: unmapped
- Time Editor/View/Center Current Time: Maya nothing visible; kit: unmapped
- Time Editor/View/Frame All: Maya nothing visible; kit: unmapped
- Time Editor/View/Frame Playback Range: Maya nothing visible; kit: unmapped
- Time Editor/View/Frame Selection: Maya nothing visible; kit: unmapped
- Time Editor/View/Open in Local Time Tab: Maya nothing visible; kit: unmapped
- Trax Editor/Create/Constraint Clip: Maya nothing visible; kit: unmapped
- Trax Editor/Create/Expression Clip: Maya nothing visible; kit: unmapped
- Trax Editor/Create/Geometry Cache: Maya nothing visible; kit: unmapped
- Trax Editor/Create/Pose: Maya nothing visible; kit: unmapped
- Trax Editor/Create/Time Warp: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Copy: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Copy Channel Offsets: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Cut: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Group: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Merge: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Merge Cache Clips: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Paste: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Set Clip Ghost Root: Maya nothing visible; kit: unmapped
- Trax Editor/Edit/Ungroup: Maya nothing visible; kit: unmapped
- Trax Editor/File/Character Mapper...: Maya Character Mapper; kit: unmapped
- Trax Editor/File/Export Animation Clip...: Maya nothing visible; kit: unmapped
- Trax Editor/File/Export Character Map...: Maya modal dialog; kit: unmapped
- Trax Editor/File/Import Animation Clip to Characters...: Maya nothing visible; kit: unmapped
- Trax Editor/File/Import Animation Clip...: Maya modal dialog; kit: unmapped
- Trax Editor/File/Import Audio...: Maya modal dialog; kit: unmapped
- Trax Editor/File/Import Cache...: Maya modal dialog; kit: unmapped
- Trax Editor/List/Add Selected Characters: Maya nothing visible; kit: unmapped
- Trax Editor/List/Bookmarks/Bookmark Current Characters: Maya nothing visible; kit: unmapped
- Trax Editor/List/Bookmarks/Remove All Bookmarks: Maya nothing visible; kit: unmapped
- Trax Editor/List/Load Selected Characters: Maya nothing visible; kit: unmapped
- Trax Editor/Modify/Match Clips: Maya nothing visible; kit: unmapped
- UV Editor/Edit/Reset UV Editor UI: Maya nothing visible; kit: unmapped
- UV Editor/Image/Create PSD Network...: Maya Create PSD Network Options; kit: unmapped
- UV Editor/Image/Dim: Maya nothing visible; kit: unmapped
- UV Editor/Image/Image Range: Maya nothing visible; kit: unmapped
- UV Editor/Image/Measure Pixel Distance: Maya Pixel Distance; kit: unmapped
- UV Editor/Image/Update PSD Networks: Maya nothing visible; kit: unmapped
- UV Editor/Modify/Symmetrize: Maya nothing visible; kit: unmapped
- UV Editor/Modify/Warp Image: Maya Warp Image Options; kit: unmapped
- UV Editor/Tools/Symmetrize: Maya tool; kit: unmapped
- UV Editor/UV Sets/Per Instance Sharing/Make Selected Instance Current: Maya nothing visible; kit: unmapped
- UV Editor/UV Sets/Per Instance Sharing/Select Shared Instances: Maya nothing visible; kit: unmapped
- UV Editor/UV Sets/Per Instance Sharing/Share Instances: Maya nothing visible; kit: unmapped
- UV Editor/View/Isolate Select/Load Set: Maya nothing visible; kit: unmapped
- UV Editor/View/Redo View Change: Maya nothing visible; kit: unmapped
- UV Editor/View/Undo View Change: Maya nothing visible; kit: unmapped
- UV Editor/Image/Pixel Snap: Maya ; maya: maya exited
- UV Editor/Image/UV Editor Baking: Maya ; maya: maya exited
- Camera Sequencer/Edit/Select All Shots with Label/No labels found: Maya ; maya: no command
- Hypershade/Options/Swatch Camera: Maya ; maya: no command
- Hypershade/Tabs/Current Tab/No options available: Maya ; maya: no command
- Outliner/Display/UFE end: Maya ; maya: no command
- Outliner/Display/UFE start: Maya ; maya: no command
- Time Editor/Clip/Ghost/No Clip Selected: Maya ; maya: no command
- Time Editor/Clip/Remap and Create Clip from Namespace/No Clip Selected: Maya ; maya: no command
- Time Editor/Sources/Apply to Scene/No Animation Sources: Maya ; maya: no command
- Time Editor/Sources/Create Clip/No Animation Sources: Maya ; maya: no command
- Time Editor/Sources/Export.../No Animation Sources: Maya ; maya: no command
- Time Editor/Sources/Remap and Create Clip from Namespace/No Animation Sources: Maya ; maya: no command
- Trax Editor/Edit/Quick Select Sets/No Quick Select Sets Defined: Maya ; maya: no command
- Trax Editor/Library/Insert Clip/No clips on characters loaded in Trax: Maya ; maya: no command
- Trax Editor/Library/Insert Pose/No poses on characters loaded in Trax: Maya ; maya: no command
- Dope Sheet/Edit/Transformation Tools/Insert Keys: Maya tool tool Insert Keys Tool; tool (kit operator): name differs -> kit op action.keyframe_insert
- Dope Sheet/Edit/Transformation Tools/Move Keys Tool: Maya tool tool Move Tool; tool (kit operator): name differs -> kit op transform.transform
- Dope Sheet/Edit/Transformation Tools/Scale Keys Tool: Maya tool tool Scale Tool; tool (kit operator): name differs -> kit op transform.transform
- Graph Editor/Edit/Delete: Maya tool tool Rotate Tool; tool (kit operator): name differs -> kit op allset.key_edit
- Graph Editor/Edit/Transformation Tools/Move Keys Tool: Maya tool tool Move Tool; tool (kit operator): name differs -> kit prop window_manager.allset_graph_key_tool
- Graph Editor/Edit/Transformation Tools/Region Keys Tool: Maya tool tool Scale keys; tool (kit operator): name differs -> kit prop window_manager.allset_graph_key_tool
- Graph Editor/Edit/Transformation Tools/Scale Keys Tool: Maya tool tool Scale Tool; tool (kit operator): name differs -> kit prop window_manager.allset_graph_key_tool
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Grab Tool: Maya tool tool Grab Tool; tool (kit operator): name differs -> kit op allset.graph_sculpt
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Key Reducer Tool: Maya tool tool Key Reducer Tool; tool (kit operator): name differs -> kit op allset.graph_sculpt
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Smear Tool: Maya tool tool Smear Tool; tool (kit operator): name differs -> kit op allset.graph_sculpt
- Graph Editor/Edit/Transformation Tools/Sculpting Tools/Smooth Tool: Maya tool tool Smooth Tool; tool (kit operator): name differs -> kit op allset.graph_sculpt
- UV Editor/Create/Automatic: Maya tool tool Show Manipulator Tool; tool (kit operator): name differs -> kit op allset.uv_automatic
- UV Editor/Create/Best Plane: Maya tool tool Best Plane; tool (kit operator): name differs -> kit op allset.uv_planar
- UV Editor/Create/Contour Stretch: Maya tool tool Show Manipulator Tool; tool (kit operator): name differs -> kit op allset.uv_contour
- UV Editor/Create/Cylindrical: Maya tool tool Show Manipulator Tool; tool (kit operator): name differs -> kit op allset.uv_cylindrical
- UV Editor/Create/Planar: Maya tool tool Show Manipulator Tool; tool (kit operator): name differs -> kit op allset.uv_planar
- UV Editor/Create/Spherical: Maya tool tool Show Manipulator Tool; tool (kit operator): name differs -> kit op allset.uv_spherical
- UV Editor/Select/Shortest Edge Path Tool: Maya tool tool Select Shortest Edge Path Tool; tool (kit operator): name differs -> kit op uv.shortest_path_select
- Graph Editor/Edit/Transformation Tools/Retime Tool: Maya tool tool Retime; tool (kit operator): same name -> kit op allset.retime_tool
- Graph Editor/Keys/Add Key Tool: Maya tool tool Add Keys Tool; tool (kit operator): same name -> kit op allset.add_key_tool
- Graph Editor/Keys/Insert Key Tool: Maya tool tool Insert Keys Tool; tool (kit operator): same name -> kit op allset.insert_key_tool
- UV Editor/Tools/Move UV Shell: Maya tool tool Move UV Shell Tool; tool (kit operator): same name -> kit op allset.uv_move_shell
- UV Editor/Tools/Cut: Maya tool tool Cut UV Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Lattice: Maya tool tool UV Lattice Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Optimize: Maya tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Pin: Maya tool tool Pin UV Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Sew: Maya tool tool Sew UV Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Smear: Maya tool tool Smear UV Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Smooth: Maya tool tool Smooth UV Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Smudge: Maya tool tool UV Smudge Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Tweak: Maya tool tool Tweak UV Tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Unfold: Maya tool; tool: name differs -> kit op wm.tool_set_by_id
- UV Editor/Tools/Grab: Maya tool tool Grab UV Tool; tool: same name -> kit op wm.tool_set_by_id
- UV Editor/Tools/Move: Maya tool tool Move Tool; tool: same name -> kit op wm.tool_set_by_id
- UV Editor/Tools/Pinch: Maya tool tool Pinch UV Tool; tool: same name -> kit op wm.tool_set_by_id
- UV Editor/Tools/Rotate: Maya tool tool Rotate Tool; tool: same name -> kit op wm.tool_set_by_id
- UV Editor/Tools/Scale: Maya tool tool Scale Tool; tool: same name -> kit op wm.tool_set_by_id

## Arnold menu (MtoA 5.6.4)

Targets: 67 (4 option boxes, 63 window / editor / tool items).

| Option boxes | count |
|---|---|
| kit: unmapped | 4 |

Option windows compared field by field: 0; Maya fields 0, found in the kit's window 0 (0%), same default 0.

| Difference kind (option windows) | occurrences |
|---|---|

| Window / editor / tool items | count |
|---|---|
| kit: unmapped | 31 |
| kit: mapped | 18 |
| not recorded | 14 |

### Option windows that differ

### Option windows that match


### Option boxes without a kit option window

- Arnold/Gaussian Splat []: kit: unmapped
- Arnold/Scene Export/Export All to .ASS.. []: kit: unmapped
- Arnold/Scene Export/Export Selection to .ASS.. []: kit: unmapped
- Arnold/StandIn []: kit: unmapped

### Window / editor / tool items

- Arnold/Flush Caches/All: Maya nothing visible; kit: mapped -> kit op allset.arnold_flush_caches
- Arnold/Flush Caches/Quad Lights: Maya nothing visible; kit: mapped -> kit op allset.arnold_flush_caches
- Arnold/Flush Caches/Selected Textures: Maya nothing visible; kit: mapped -> kit op allset.arnold_flush_caches
- Arnold/Flush Caches/Skydome Lights: Maya nothing visible; kit: mapped -> kit op allset.arnold_flush_caches
- Arnold/Flush Caches/Textures: Maya nothing visible; kit: mapped -> kit op allset.arnold_flush_caches
- Arnold/Lights/Area Light: Maya nothing visible; kit: mapped -> kit op allset.arnold_create_node
- Arnold/Lights/Light Portal: Maya modal dialog; kit: mapped -> kit op allset.arnold_create_node
- Arnold/Lights/Mesh Light: Maya modal dialog; kit: mapped -> kit op allset.arnold_create_node
- Arnold/Lights/Photometric Light: Maya nothing visible; kit: mapped -> kit op allset.arnold_create_node
- Arnold/Lights/Physical Sky: Maya nothing visible; kit: mapped -> kit op allset.arnold_create_node
- Arnold/Lights/Skydome Light: Maya nothing visible; kit: mapped -> kit op allset.arnold_create_node
- Arnold/Open Arnold RenderView: Maya Arnold RenderView; kit: mapped -> kit op render.view_show
- Arnold/Render: Maya Arnold RenderView; kit: mapped -> kit op allset.arnold_render
- Arnold/Scene Export/Export All to Alembic ..: Maya modal dialog; kit: mapped -> kit op wm.alembic_export
- Arnold/Scene Export/Export All to USD ..: Maya modal dialog; kit: mapped -> kit op wm.usd_export
- Arnold/Scene Export/Export Selection to Alembic ..: Maya modal dialog; kit: mapped -> kit op allset.file_export_selection
- Arnold/Scene Export/Export Selection to USD ..: Maya modal dialog; kit: mapped -> kit op wm.usd_export
- Arnold/Utilities/Light Editor: Maya nothing visible; kit: mapped -> kit op allset.light_editor
- Arnold/Curve Collector: Maya nothing visible; kit: unmapped
- Arnold/Gaussian Splat: Maya nothing visible; kit: unmapped
- Arnold/Open RenderView Logs: Maya nothing visible; kit: unmapped
- Arnold/Operators/Export Operator Graph: Maya Export Operator Graph; kit: unmapped
- Arnold/Operators/Import Operator Graph: Maya modal dialog; kit: unmapped
- Arnold/Operators/aiCollection: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiDisable: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiIncludeGraph: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiLookSwitch: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiMaterialx: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiMerge: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiSetParameter: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiSetTransform: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiStringReplace: Maya nothing visible; kit: unmapped
- Arnold/Operators/aiSwitchOperator: Maya nothing visible; kit: unmapped
- Arnold/Scene Export/Export All to .ASS..: Maya modal dialog; kit: unmapped
- Arnold/Scene Export/Export Selection to .ASS..: Maya modal dialog; kit: unmapped
- Arnold/Shaders/Convert All Standard Surface to OpenPBR Surface: Maya nothing visible; kit: unmapped
- Arnold/Shaders/Convert Legacy Shaders to Arnold: Maya nothing visible; kit: unmapped
- Arnold/Shaders/Convert Selected Standard Surface to OpenPBR Surface: Maya nothing visible; kit: unmapped
- Arnold/Shaders/Export Selected Shaders: Maya nothing visible; kit: unmapped
- Arnold/Shaders/Import Arnold Shaders: Maya modal dialog; kit: unmapped
- Arnold/Shaders/Reload Shaders: Maya nothing visible; kit: unmapped
- Arnold/StandIn: Maya nothing visible; kit: unmapped
- Arnold/Utilities/Arnold Denoiser (noice): Maya Arnold Denoiser (noice); kit: unmapped
- Arnold/Utilities/Bake Selected Geometry: Maya modal dialog; kit: unmapped
- Arnold/Utilities/Export Selection to MaterialX: Maya modal dialog; kit: unmapped
- Arnold/Utilities/Generate VDB LODs...: Maya Generate VDB LODs; kit: unmapped
- Arnold/Utilities/Render Selection To Texture: Maya modal dialog; kit: unmapped
- Arnold/Utilities/TX Manager: Maya Tx Manager; kit: unmapped
- Arnold/Volume: Maya nothing visible; kit: unmapped
- Arnold/About: Maya ; not recorded
- Arnold/Help/Arnold Community: Maya ; not recorded
- Arnold/Help/Arnold Renderer Website: Maya ; not recorded
- Arnold/Help/Arnold for Maya Forum: Maya ; not recorded
- Arnold/Help/Developer Guide: Maya ; not recorded
- Arnold/Help/Learning Scenes: Maya ; not recorded
- Arnold/Help/Release Notes: Maya ; not recorded
- Arnold/Help/Support Blog: Maya ; not recorded
- Arnold/Help/Tutorials: Maya ; not recorded
- Arnold/Help/User Guide: Maya ; not recorded
- Arnold/Licensing/License Manager: Maya ; not recorded
- Arnold/Licensing/Licensing Help: Maya ; not recorded
- Arnold/Licensing/Purchase Subscription: Maya ; not recorded
- Arnold/Utilities/Update TX Files: Maya ; not recorded
