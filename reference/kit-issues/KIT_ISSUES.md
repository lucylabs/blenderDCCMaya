# Maya Workflow Kit: every reported issue, sorted

Source: all 444 issues of github.com/5hyuns/maya-workflow-kit-for-blender (#1–#535), downloaded 2026-11-24, classified one by one from the issue text and comments. Raw data: `issues_full.json`; per-issue rows: `kit_issues.csv`.

Caveat: about 30 early closed issues have no maintainer comment explaining the fix; they are marked "presumed fixed" in the note and should be re-checked against real Maya.

## Totals

| | |
|---|---|
| fixed | 377 |
| partially-fixed | 41 |
| open | 9 |
| wontfix-other | 9 |
| unclear | 4 |
| duplicate | 3 |
| wontfix-blender-limit | 1 |

| Kind | Count |
|---|---|
| parity | 216 |
| bug | 149 |
| feature | 51 |
| question | 10 |
| install | 8 |
| meta | 6 |
| other | 4 |

## 1. Gaps still open or only partly fixed (64)

Sorted by status, then area. These are what our fork must close (or decide to leave).

### open (9)

| # | Area | Issue | Real Maya | Kit | Note | C++? |
|---|---|---|---|---|---|---|
| [123](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/123) | fx/sim | FX and Render: Maya menu places, Blender engines | FX and Rendering menus run nCloth, nHair, nCache, Fields, Fluids, Bifrost and Maya render settings. | Items open Blender systems from Maya menu places; many still greyed (FX 204, Rendering 25, Hypershade 109). | Still open; 75 items wired on master for 0.8.0; Maya engines (nCloth, nCache) not re-implemented. |  |
| [530](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/530) | hotkeys | Merge tools are missing from the hotkey editor | Hotkey Editor lists merge commands (Merge, Merge to Center, etc.). | No merge tools in the hotkey editor. | No reply yet. |  |
| [108](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/108) | menus/menu-sets | Maya menu coverage and roadmap |  | Roadmap tracker: five rig/anim chains end to end; 1,076 of 1,911 Maya menu items run as of 0.20.1. | Open tracker; still open: Bevel corner cases (#213), FX/Render families (#123), Transform Display, Merge Targets and others. |  |
| [213](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/213) | modeling | Bevel: n-gon caps, 3-edge corners, chain-end numbering like Maya | Maya bevel has specific widths at n-gon caps and 3-edge corners and specific vertex numbering. | Kit bevel differed in these edge cases. | Much improved by 0.10.0; some corner and UV cases still differ. |  |
| [532](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/532) | modeling | multiple differences between real maya and maya workflow kit bevel tool | Ctrl+B and bevel options work in object mode; bevel ignores object scale. | Bevel needs component mode and tapers on scaled objects unless frozen. | No reply yet. |  |
| [531](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/531) | rendering/materials | Assign Vertex Colors appears to do nothing but its just a chain of wrong UI/UX/missing Feedback | Apply Color shows vertex colour display and options in Tool Settings. | Assign Vertex Colors appeared to do nothing; Tool Settings window naming and docking differ. | No reply yet. |  |
| [504](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/504) | uv | UV Editor: Unfold options Prevent self border intersections, Map size and Room space are not available | Unfold has Prevent self border intersections, Map size and Room space. | These options are greyed and unused. | Still open after 0.22.0. |  |
| [521](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/521) | uv | UV Editor: Optimize relaxes strongly distorted shells differently from Maya in one iteration | One Optimize iteration gives Maya's shape even on strongly distorted shells. | Shape differs by about 0.05-0.1 of shell size. | Still open after 0.22.0. |  |
| [535](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/535) | uv | UV Editor: button placements | UV Toolkit buttons follow Maya's order, labels and U/V button layout. | Button order, placement and some labels differ. | No reply yet. |  |

### partially-fixed (41)

| # | Area | Issue | Real Maya | Kit | Note | C++? |
|---|---|---|---|---|---|---|
| [96](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/96) | animation | Graph Editor: visibility listed as 'Hide Viewport', all attribute rows highlighted, translate curves drawn in metres | Graph Editor lists Visibility, highlights only the object row, and draws translate curves in scene units. | Showed 'Hide Viewport', highlighted all rows, drew translate curves in metres. | Closed; curve height in Maya units needs a per-curve display scale Blender lacks. |  |
| [192](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/192) | animation | Graph Editor | Graph Editor shows selected objects immediately and behaves like Maya's. | Objects did not appear until keyed; tangent buttons hidden; many differences. | Main points fixed in 0.7.0; tangent shapes and key tools split to #210 and #211. |  |
| [212](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/212) | animation | Suggestion : Shift + W for keying translate only etc.. | Shift+W/E/R key translate/rotate/scale only; Graph Editor has a scale-keys box. | Shift+W/E/R already worked in 0.7.0; Graph Editor scale box was missing; AE did not show keyed colour. | Shift+W/E/R works in 0.7.0; Graph Editor scale-keys box and AE key colouring not confirmed. |  |
| [267](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/267) | animation | Non weighted tangent in graph editor | Non-weighted tangents have fixed handle length; dragging only rotates them. | Handles stretched like Blender's free-length handles. | Claimed fixed in 0.10.0; user reports handles still stretch after close (see #296). |  |
| [287](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/287) | animation | [Feature Request] Maya-style Animation Clips / Trax Editor using Blender NLA | Trax Editor clips: create, reuse, trim, scale, cycle, blend, with corner hotspot mouse editing and relative offset. | Kit had no clip workflow; 0.11.0 maps Trax onto Blender NLA. | Trax on NLA in 0.11.0; no relative clip offset; Maya-style mouse hotspots and clip colours requested, no reply. |  |
| [319](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/319) | animation | Rigging and Animation | Playblast opens the movie in a player; Time Slider shows exactly the Range Slider range; panels tear off and dock. | Playblast player hidden, header scrollbar between Time and Range Slider, layer right-click menu limited, no modular windows. | Most fixed by 0.14.0; Blender cannot drag editors between windows, floating windows are not saved. |  |
| [357](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/357) | animation | Viewport drawing: eraser, onion skin, frames on the timeline; drag the ViewCube (Discussion #278) | Blue Pencil has eraser, ghosting and frame marks on the Time Slider; the ViewCube can be dragged to tumble. | No eraser, ghosting or frame marks; ViewCube could not be dragged. | Fixed in 0.16.0 except Shift+drag retiming of drawn frames on the Time Slider. |  |
| [258](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/258) | attribute-editor | Type Tool - Missing Editable Text and Type Attributes in the Attribute Editor | Type node AE has Text, Generator, Geometry, Texturing, Animation sections with editable text. | Type tab only renamed the datablock; no text or geometry controls. | 0.10.0 adds Text and Geometry sections and Type Manipulator; Generator/Texturing/Animation not done. |  |
| [102](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/102) | channel-box | Channel Box and Time Slider look | Channel Box has row backgrounds and bold section headers; Time Slider current frame is a grey cell. | Flat Channel Box rows; Blender's blue frame bubble on the Time Slider. | Done in step 195 (586eda2); Blender's blue frame box is a C overlay and cannot be hidden. | yes |
| [204](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/204) | channel-box | Blender modifiers in the Inputs but not the Maya ones | Maya operations leave history nodes (polyBevel1, blendShape1) editable in INPUTS. | Kit's bevel, smooth, blendshape did not appear in INPUTS; Blender modifiers did. | 0.7.0 shows the last kit op as an editable node; no full construction history. |  |
| [230](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/230) | channel-box | Channel Box - Drag select, and mouse adjust attributes | Channel Box drag selects values; INPUTS scrubbable; bind keeps mesh still; grouping root joint moves skin. | Drag select highlighted names; INPUTS not scrubbable; bind moved mesh; Outliner multi-select failed. | Most fixed next version; mid-chain joint cannot get a group parent in Blender. |  |
| [481](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/481) | channel-box | Channel Box SHAPES rows of cameras, lights and locators differ from Maya | Camera, light and locator SHAPES show Maya's specific attribute rows. | SHAPES rows differed or were missing. | Partly done in 0.21.0; rows without Blender equivalents and locator rows still missing. |  |
| [254](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/254) | files/projects/import-export | [Feature Request] Maya-style Project Autosave and Optional Backup Management | Maya autosaves into the current project's autosave folder with interval and limit. | Blender autosave went to temp folder; kit added project autosave, then a Channel Box modal blocked it in 0.8.0. | Project autosave added in 0.8.0; user reported cb_wheel modal blocking it, no reply shown. |  |
| [309](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/309) | hotkeys | Feature Request: Keymap Toggle ("Maya", "Blender", "Custom") |  | No way to keep Blender hotkeys while using the Maya layout. | 0.11.0 adds Maya/Blender keyboard choice; Custom tracked in #226. |  |
| [4](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/4) | layout/docking/ui | Torn-off panels (::::: handle): floating window size feels wrong, always tall regardless of content | A torn-off panel or menu becomes a floating window sized to its content. | Torn-off windows were always tall because Blender copies the source area size. | Closed; Blender has no Python API to size windows, workaround splits the area first. |  |
| [203](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/203) | layout/docking/ui | Hypershade, Render settngs, etc window sizes are not remembered when re-opened | Maya windows reopen at their last size and place. | Hypershade, Render Settings and other windows reopened at a fixed size. | Fixed in 0.7.0; windows cannot reopen on another monitor (Blender limit). |  |
| [216](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/216) | layout/docking/ui | Maya Viewport background color | Maya has flat grey/gradient backgrounds toggled by Alt+B. | Maya layout views use a flat background, overriding the theme gradient. | Workaround: set Background to Theme; gradient pending in #224. |  |
| [458](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/458) | layout/docking/ui | Switching between blender and back to maya not saving viewport changes. | Panel layout and view settings persist in the scene and UI. | Viewport background, grid and panel layout reset when switching modes or reopening files. | Fixed in 0.21.0; dock sizes and Isolate Select not restored yet. |  |
| [28](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/28) | modeling | Tools have no options: Tool Settings are missing for Multi-Cut and most other tools | Every tool has Tool Settings with Maya fields and defaults. | Most tools (e.g. Multi-Cut) showed no options. | Closed; inventory plus missing settings, grey notes where Blender has no equivalent. |  |
| [89](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/89) | modeling | Quad Draw leftovers: overlay colour options, Tab+MMB strip resize, Ctrl+Shift+RMB options menu | Quad Draw has Tab+MMB strip resize, Ctrl+Shift+RMB options menu and overlay colour options. | These Quad Draw parts were greyed; some fill/plane/strip-width rules are kit guesses. | Done on master after 0.7.0 (0.8.0); three fill/plane/strip rules still follow the kit's own choice. |  |
| [238](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/238) | modeling | [Feature Request] Full Maya-Style Procedural Sweep Mesh with sweepMeshCreator Controls | Sweep Mesh keeps a live sweepMeshCreator node with profile, interpolation, taper, twist, alignment, UV options. | Sweep Mesh made a static mesh with no editable node. | Live sweepMeshCreator1 on master; no custom profiles, taper ramp, alignment/distribution, UVs, flow options. |  |
| [303](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/303) | modeling | Can you add Maya 2027's Smart Bevel feature? | Maya 2027 Smart Bevel places border lines at a surface distance, crossing edges, with filters and weld options. | Smart Bevel added on the kit's bevel core; width limited by neighbouring edges, no surface-following cut. | Smart Bevel added in 0.13.0; surface-following cut and Depth mapping still pending. |  |
| [418](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/418) | modeling | polyExtrudeFace has no Taper / Twist, and extrude-along-curve is undiscoverable | Extrude options have Curve None/Selected/Generated, Taper, Twist and a Taper Curve ramp. | No Curve rows; extrude along curve was hidden. | Curve rows, Taper, Twist added in 0.20.1; Taper Curve ramp not yet. |  |
| [465](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/465) | modeling | Circularize puts the circle at a different height and leaves inner vertices where they were | Circularize uses plane of all selected vertices and moves inner vertices onto it. | Circle at wrong height; inner vertices left in place. | Partly fixed in 0.21.0; inner spread on large blocks and loop start vertex still differ. |  |
| [223](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/223) | outliner | Outliner: Ctrl+H on a group hides the group but not its children, and Shift+H can't show it again | Ctrl+H on a group hides it and all children; Shift+H shows it again, also in the Outliner. | In the Outliner Ctrl+H only hid the group, not children; Shift+H did nothing. | Outliner keymap fixed via #235; Blender hide_set on a parent still not hiding children. |  |
| [232](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/232) | outliner | Hypergraph Hierarchy opens outliner | Hypergraph Hierarchy shows nodes in a graph with group nodes and layer colours. | Hypergraph menu item opened the Outliner. | Kit-drawn Hypergraph view on master; joints inside a skeleton not separate nodes yet. |  |
| [452](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/452) | performance | Interface freezing issue |  | Edit Mode lagged in Maya mode due to pre-selection highlight re-reading the mesh. | Pause fixed in 0.21.0; dense mesh drag still slightly slower (0.22.0). |  |
| [351](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/351) | pivot | Maya Gizmo transformation. | D in component mode shows pivot handles; the pivot moves with dragged components; Undo restores pivot edits. | Manipulator vanished on D; pivot did not follow components. | Fixed in 0.15.0, but Undo does not restore a pivot-only edit. |  |
| [201](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/201) | rendering/materials | Dome light | Dome light comes from the renderer (e.g. Arnold skydome) with attributes in the Attribute Editor. | Kit added Create > Lights > Dome Light using the World; properties only in the world node graph. | Added in 0.7.0; user still wants dome attributes in AE/Channel Box. |  |
| [252](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/252) | rendering/materials | [Feature Request] Improve Render Sequence to Match Maya's Rendering Workflow | Render Sequence offers All Render-Enabled Cameras, per-camera Renderable, Skip existing frames, render region. | Option was greyed; added in 0.8.0, removed in 0.9.0, restored in 0.15.0. | Back in 0.15.0; Batch Render still scene camera only; render region not addressed. |  |
| [127](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/127) | rigging | Future: Maya 2027 Skin Tools (ngSkinTools-based weight layers) | Maya 2027 Skin Tools: weight layers, masks, Paint/Set Weights/Mirror tabs. | No Skin Tools; a layer-stack look-alike was added. | Released in 0.8.0; Effect tab, interactive mirror, multiple skin clusters not yet. |  |
| [134](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/134) | rigging | Paint Skin Weights: numeric weights, several skin clusters, remaining Tool Settings | Paint Skin Weights shows numeric weights and supports several skin clusters. | No numeric display; Blender keeps one skin per mesh, so a warning is shown. | Closed; numbers added, second skin cluster gets only a question and warning. |  |
| [156](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/156) | rigging | Joints can't be moved after placement (Edit before skinning, Move Skinned Joints after) | Joints are transforms you can move with W any time; Move Skinned Joints works. | Placed joints could only be rotated. | Fixed for 0.6.0; moving a child still turns the parent bone (tracked in #160). |  |
| [329](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/329) | rigging | Can't set keys on parent constraints / Blend Parents | Constraint target weights are keyable channels; S keys them; Blend Parent mixes constraint with own animation. | Weights could not be keyed, then keys did not drive the constraint, then Auto Key missed them. | Weights keyable by 0.15.0; Blend Parent (pairBlend) not possible since Blender constraints apply after keys. |  |
| [173](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/173) | selection | Can't turn off Selection Highlighting | Turning off Selection Highlighting and hiding NURBS curves in Show menu work per view. | Kit's own selection wire ignored the toggle; curve custom shapes on bones still drew. | Fixed in next release; hiding bone custom shapes applies to all views, not per view (Blender limit). |  |
| [427](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/427) | selection | Isolate Select with faces selected isolates the whole object | Isolate Select with components selected shows only those components. | Isolate Select isolated the whole object. | Fixed in 0.20.1; faces hidden in all 3D views and Object Mode draws whole mesh (Blender limit). |  |
| [76](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/76) | transform/manipulator | Manipulator axis colours and dormant wireframe colour differ from Maya (look_compare viewport 7/12) | Manipulator axes are pure red/green/blue; dormant wireframe is dark blue. | Kit used Blender theme gizmo colours and grey wireframe; Rotate uses Blender's C gizmo. | Closed; Move/Scale can use Maya colours, Rotate stays Blender's C gizmo. |  |
| [261](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/261) | transform/manipulator | Another crappy blender thing to fix is the scaling manipulator. | Scaling components toward the pivot stops at zero, so they can collapse to a point or line. | Centre and plane scale handles went into negative scale. | 0.10.0 stops at zero in component mode; Object Mode still goes negative. |  |
| [327](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/327) | transform/manipulator | Viewport hit T in object mode or edit mode, return to last Input | T (Show Manipulator) shows the manipulator and In-View Editor of the selected/newest input node, in object mode. | T did nothing in object mode and errored in edit mode. | Fixed in 0.13.0-0.14.0; kit keeps only the last modeling node per mesh, not the full history chain. |  |
| [229](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/229) | units/scale/axis | Camera view, viewport and units | Maya uses cm units; persp camera is a real editable camera; View > Select Camera selects it; safe area overlays. | Unit mismatch when switching; wire showed through at metre scale; View > Select Camera did nothing. | Select Camera and startup cameras fixed; safe action/title buttons exist; no Field Chart; units not addressed. |  |
| [488](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/488) | uv | UV > Automatic with 3, 4, 5, 8 or 12 planes gives other shells than Maya | Automatic projection groups faces onto N planes identically. | Planes other than 6 gave different shells. | Partly done in 0.21.0; faces exactly between planes can still differ. |  |

### wontfix-blender-limit (1)

| # | Area | Issue | Real Maya | Kit | Note | C++? |
|---|---|---|---|---|---|---|
| [177](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/177) | navigation | Navigation Error | Alt+LMB tumble, Alt+MMB track, Alt+RMB dolly. | Alt+LMB did not tumble when Maya keys not enabled or Emulate 3 Button Mouse was on. | User fixed by disabling Emulate 3 Button Mouse; kit now shows a hint in 0.6.0. |  |

### wontfix-other (9)

| # | Area | Issue | Real Maya | Kit | Note | C++? |
|---|---|---|---|---|---|---|
| [534](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/534) | channel-box | Status Line Rename: a refused name shows no Help Line message | Rename cleans names; only names with no usable characters are refused with a message. | Already behaves this way since #477; test was outdated. | Not a bug; test updated. |  |
| [333](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/333) | hotkeys | Ctrl + G dont repeat the last action | G repeats the last command. | User error; G already repeats. | Reporter's mistake; it is G, not Ctrl+G. |  |
| [285](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/285) | modeling | The pop-up data panel for the chamfer modifier disappeared | Maya has no Adjust Last Operation panel; bevel attributes are in In-View Editor and INPUTS. | Kit hides Blender's redo panel for Bevel on purpose. | By design, matches Maya. |  |
| [470](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/470) | rendering/materials | A new Standard Surface starts with other Specular Roughness and Coat Roughness values than Maya's | New standardSurface starts with Specular Roughness 0.2 and Coat Roughness 0.1. | Started with other roughness values. | Not planned; since 0.21.0 new materials are plain Principled BSDF. |  |
| [474](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/474) | rendering/materials | A new scene's default material is lambert1, and the first new Standard Surface is standardSurface1 | New objects get the OpenPBR default; first created Standard Surface is standardSurface2. | New objects get lambert1; first Standard Surface is standardSurface1. | Not planned; kit keeps Principled BSDF materials. |  |
| [475](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/475) | rendering/materials | Ramp Shader's Specularity row changes the size of the highlight | Ramp Shader Specularity is highlight strength; size is Eccentricity. | Specularity row drives roughness, changing highlight size. | Not planned; kit builds materials on Principled BSDF. |  |
| [533](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/533) | rendering/materials | Film gate at 1920 x 1080: the drawn film gate is found the size of the resolution gate | Film gate is drawn taller than the 16:9 resolution gate, centred. | Film gate draws correctly; automated test was wrong. | Not a kit bug; test fixed. |  |
| [257](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/257) | rigging | Wrong bone weight when creating joints | Bind Skin closest-distance weights; a 2-joint chain gives 0.5/0.5 at the tip. | User expected full bend; kit matched Maya, the user had too few joints. | Not a bug: behaves like Maya; Blender bones vs Maya joints confusion. |  |
| [385](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/385) | rigging | Wront Bone/Joint stiffness when using IK | RP/SC solvers need a bend or preferred angle on a straight chain. | Matches Maya; straight chain only rotates the first joint. | Works as in Maya; use Set Preferred Angle (confirmed in 0.20.0). |  |

### unclear (4)

| # | Area | Issue | Real Maya | Kit | Note | C++? |
|---|---|---|---|---|---|---|
| [210](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/210) | animation | Graph Editor: Maya tangent shapes for Spline, Clamped, Plateau and Flat | Maya Spline/Clamped/Plateau/Flat tangents have specific slope rules; handles drawn at fixed screen length. | Kit mapped tangents to Blender Auto/Auto Clamped handles, giving different curves. | Closed without comment; planned for 0.8.0; fixed screen-length handles noted for later. |  |
| [224](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/224) | channel-box | Contribution by email (Tom Pilott): Channel Box number dragging + viewport / Outliner extras | Channel Box values can be dragged; Alt+B includes a blue gradient; ViewCube hover controls. | User contribution packages for Channel Box drag, gradient background, ViewCube, wire depth. | Tracked contribution; merge status not stated (Channel Box drag appears in #230 reply). |  |
| [218](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/218) | hotkeys | Override Other Plugin Shortcuts (Causing errors?) |  | With other add-ons enabled, Maya mode failed to start: no workspace change, QWERTY and Space dead. | Kit now rolls back on failed start and reports it; clashing add-on never identified; key priority planned for 0.8.0. |  |
| [314](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/314) | navigation | option to reverse zoom direction _ v2 | Alt+RMB drag dollies; direction is set by Maya preferences. | Alt+RMB zoom direction in Maya mode was opposite to the user's reversed Blender setting. | Closed without a reply in this thread. |  |

## 2. Needs Blender C++ (cannot be fixed from Python)

- [#102](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/102) Channel Box and Time Slider look: Done in step 195 (586eda2); Blender's blue frame box is a C overlay and cannot be hidden.
- [#177](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/177) Navigation Error: User fixed by disabling Emulate 3 Button Mouse; kit now shows a hint in 0.6.0.

## 3. Fixed in the kit (380): check these still work in our fork

<details><summary><b>animation</b> (30)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [37](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/37) | No Auto Key button: keyed channels are not keyed automatically when changed on another frame | parity | Auto Key button by the Range Slider keys changed, already-keyed channels. | Closed; bound to Blender auto keying with Only Insert Available. |
| [38](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/38) | Time Slider shows no key markers (ticks/diamonds) at keyed frames | bug | Time Slider shows red ticks at keyed frames of selected objects. | Closed without a comment; presumed fixed. |
| [105](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/105) | Graph Editor depth 2 | feature | Graph Editor has Retime Tool, buffer curves, weighted tangents, Pin Channel and no Blender sidebar. | Closed as roadmap work merged. |
| [110](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/110) | Graph Editor depth 3 | feature | Graph Editor has Pin channels, Load/Add Selected and Show > Attributes filters. | Closed as roadmap work merged. |
| [111](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/111) | Animation layers 4 | feature | Animation layers support extract, copy, delete empty, zero/full weight keys and multi-select. | Closed as roadmap work merged. |
| [128](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/128) | Anim chain fixes 1: Bake, joints, pick walk | parity | Bake keeps constraints, Joint Tool selects new root, skeleton shows root channels, pick walk follows controller tags. | Closed as roadmap work merged. |
| [135](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/135) | Animating a received rig: clips and motion trail | feature | Game Exporter clips, Motion Trail settings and Time Editor basics. | Closed as roadmap work merged. |
| [143](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/143) | Animation layers on joints: key, bake and export | parity | Joints key, bake and export on animation layers like Maya. | Fixed for 0.6.0 (changelog). |
| [146](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/146) | Rig and animation hand polish | parity | Enable IK Solver shows a check; Paint Skin Weights starts on the first influence; FBX import keeps the range. | Fixed for 0.6.0 (changelog). |
| [151](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/151) | Auto tangents with Maya 2026's ease | parity | New keys use Maya 2026 Auto tangent ease. | Fixed in 0.6.0. |
| [179](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/179) | Timeline frame numbers become oversized when resizing the editor | bug | Time Slider frame numbers keep a fixed size. | Fixed in 0.6.1 (PR #188). |
| [190](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/190) | Timeline and Timeslider | bug | Time Slider keeps fixed-size numbers. | Duplicate of #179; fixed in 0.6.1, Maya-like tall slider in 0.6.2. |
| [211](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/211) | Graph Editor: value lines, W/E/R key tools, unconstrained drag | parity | Graph Editor has value lines (L), W/E/R key tools, unconstrained drag, Shift drag constraint. | All five on master for next version (0.8.0). |
| [255](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/255) | Panel Tear Off Copy and Timeline Middle Mouse Button (MMB) Functionality Not Working | bug | Panels > Tear Off Copy opens a floating copy; MMB drag on Time Slider changes time without updating the scene. | Both fixed on master after 0.7.0 (MMB scrub without update). |
| [270](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/270) | graph editor | bug | Graph Editor key slides are one undo; W/E/R pick key tools; scale keys has a box manipulator. | All fixed in 0.10.0. |
| [271](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/271) | Keying blendshape | bug | blendShape target weights are keyable channels. | Fixed in 0.10.0. |
| [272](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/272) | adding keyframes with s on vertex | feature | S keys the XYZ of selected CVs/vertices/lattice points in component mode. | Added next version (0.10.0). |
| [276](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/276) | Undo button bug | bug | One action is one undo step. | Fixed in 0.9.0/0.10.0; user confirmed. |
| [277](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/277) | Some Issues  | parity | Auto Key button, Time Slider shows selected keys, IPR opens own window, Four View toggle, Outliner toggle. | Addressed across 0.9.0 and 0.10.0. |
| [292](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/292) | the timeline,the numbers goes crazilly big | bug | Time Slider ignores wheel/zoom; Range Slider sets shown frames. | Fixed in 0.18.0. |
| [296](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/296) | non weighted handles in graph editor | parity | Non-weighted tangent handles are drawn at fixed screen length and never stretch. | Fixed in 0.12.0 with kit-drawn fixed-length handles (pref Fixed-length Tangents). |
| [308](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/308) | [Question / Feature Request] Default FPS behavior for new scenes in Maya mode | feature | New Scene Options and Preferences set the default time unit (fps) for new scenes. | 0.11.0 adds a new-scene Time setting in New Scene options and Preferences. |
| [335](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/335) | Timeline | parity | Double-click on the Time Slider highlights the whole visible range. | Fixed in 0.13.0. |
| [339](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/339) | Non linear defromer non keyable | bug | Nonlinear deformer attributes (Curvature, bounds) are keyable from the Channel Box. | Fixed in 0.14.0. |
| [369](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/369) | Deleting history keeps keyframe on input that are not there anymore. | bug | Delete History removes deformer node, handle and its anim curves and bakes the current shape; deformer keys are not shown on the mesh's Time Slider. | Fixed in 0.18.0. |
| [467](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/467) | Paste Keys Insert with several Copies takes the later copy's key where two copies meet | parity | Paste Insert keeps the earlier copy's key where copies meet; Merge keeps the later. | Fixed in 0.21.0. |
| [469](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/469) | Bake Simulation keys are linear, so values between baked samples are straight lines | parity | Bake Simulation keys get default Auto tangents. | Fixed in 0.21.0. |
| [471](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/471) | A Linear tangent on one key straightens both neighbouring segments | parity | Linear tangent only affects that key's tangents; segment straight only between two linear keys. | Fixed in 0.21.0. |
| [472](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/472) | Linear Pre / Post Infinity keeps rising past keys whose end tangents are flat | parity | Linear infinity follows the end key's tangent; each side keeps its own type. | Fixed in 0.21.0. |
| [496](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/496) | Maya mode: Pose Breakdowner, Relax and Push to Breakdown have no hotkey or visible menu entry | feature |  | Added to Key menu in 0.22.0. |

</details>

<details><summary><b>attribute-editor</b> (5)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [119](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/119) | Component, Shape and Connection Editors | feature | Component Editor, Shape Editor and Connection Editor are dedicated Maya windows. | Closed as roadmap work merged. |
| [194](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/194) | Improve Attribute Editor collapsible section layout | parity | Attribute Editor sections indent controls in a framed area. | Improved in 0.6.2. |
| [433](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/433) | Light properties | feature | Light Attribute Editor shows renderer-specific light attributes; Show menu can hide light shapes. | Added in 0.20.1; hiding lights by type stops them lighting the view (Blender limit). |
| [436](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/436) | Image plane: no way to make the reference image semi-transparent | feature | Image plane has Alpha Gain / transparency in its attributes. | Alpha Gain added in 0.21.0. |
| [482](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/482) | Attribute Editor Film Aperture is shown in millimetres | parity | Film Aperture is shown in inches. | Fixed in 0.21.0. |

</details>

<details><summary><b>channel-box</b> (17)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [6](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/6) | Channel Box: drag over value fields to select several channels; one typed value goes into all of them | parity | Drag over Channel Box rows selects several channels; one typed value goes into all. | Closed without a comment; presumed fixed. |
| [11](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/11) | Primitives show no INPUTS in the Channel Box: polygon (sphere, cube, cylinder...) and NURBS (circle, square...) creation attributes are missing | parity | Primitives show an INPUTS creation node (polyCube1, makeNurbCircle1) with live editable attributes. | Closed without a comment; presumed fixed. |
| [83](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/83) | UI scale 1.5: Channel Box pane scrolls with about two rows of empty space above the Layer Editor | bug |  | Closed; pane height estimate fixed. |
| [87](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/87) | Channel Box: RMB on a channel name shows only Blender's button menu (Maya Channels items like Key Selected missing) | bug | RMB in the Channel Box opens the Channels menu (Key Selected, Lock, Mute...). | Closed; Maya Channels items restored. |
| [97](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/97) | Channel Box INPUTS shows 'Armature' after Bind Skin (Maya skinCluster1) | parity | After Bind Skin, INPUTS shows skinCluster1. | Closed; modifier renamed skinCluster<N>. |
| [109](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/109) | Audit 15 fix batch | parity |  | Closed as roadmap work merged. |
| [131](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/131) | Quaternion bones: Euler in the Channel Box, keys with S | parity | Channel Box shows Euler Rotate X/Y/Z for every joint; S keys rotation. | Closed; Euler shown, written back as quaternions. |
| [259](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/259) | Polygon Cylinder - Missing Subdivisions Caps and Other Attributes in Channel Box | parity | polyCylinder INPUTS has Height Baseline, Subdivisions Caps, Create UVs, Round Cap, Round Cap Height Compensation. | All attributes in Maya order in 0.10.0. |
| [273](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/273) | Channel box | bug | Selected channels drive MMB drag only until another tool is picked; Ctrl+click deselects. | Fixed in 0.10.0. |
| [315](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/315) | [UI Enhancement] Improve Channel Box Context Menu Placement | parity | Channel Box right-click menu does not cover the channel names and values. | 0.12.0 opens it left of the Channel Box by warping the mouse, a Blender popup limit. |
| [316](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/316) | [Bug] Channel Box Slow Responsiveness and Selection Highlight Not Updating Until Mouse Leaves the Row | bug | Clicking a channel highlights it instantly. | Highlight fixed in 0.12.0; redraw cost reduced in 0.13.0. |
| [355](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/355) | Display Layers hides the whole armature | parity | Display layers hold individual joints; hiding hides that joint and below. | Fixed in 0.16.0. |
| [375](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/375) | Multi-select values in channel box | parity | Drag over values, type once, Enter sets all selected channels. | Fixed in 0.18.0 (based on PR #376). |
| [454](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/454) | The creation node's Axis / Pivot / Center in Channel Box INPUTS use the Y-up reading | parity | Creation node shows the same Axis values the option window set. | Fixed in 0.21.0. |
| [476](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/476) | Locked channels are keyed | parity | Locked channels are never keyed. | Fixed in 0.21.0. |
| [477](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/477) | Channel Box rename refuses names Maya cleans up | parity | Rename cleans illegal names (drops leading digits, replaces symbols, # becomes number). | Fixed in 0.21.0. |
| [480](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/480) | Polygon primitives other than Cylinder lack Height Baseline and Create UVs | parity | All polygon primitive nodes show Height Baseline and Create UVs. | Fixed in 0.21.0. |

</details>

<details><summary><b>files/projects/import-export</b> (10)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [44](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/44) | Ctrl+N (Maya New Scene) opens Blender's default file instead of the Maya layout after the app template removal | bug | Ctrl+N (New Scene) opens a new scene with the Maya setup. | Closed; Ctrl+N mapped to allset.new_maya_scene. |
| [116](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/116) | Reference Editor | feature | Reference Editor lists references with Reload, Unload, Replace, Import Objects. | Closed as roadmap work merged. |
| [132](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/132) | Rig FBX export matches Maya (joint orient as PreRotation) | parity | FBX export puts joint orient in PreRotation with rest rotation 0 and segment scale compensate. | Closed as roadmap work merged. |
| [133](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/133) | Rig FBX import and IK/FK switch | parity | Maya FBX rigs import with Euler XYZ and same pose; IK Blend and IK/FK Keys work. | Closed as roadmap work merged. |
| [140](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/140) | Engine clips: Game Exporter FBX with Maya scale, mirrored joints and only the clip takes | parity | Game Exporter writes clips at Maya scale with one take per clip. | Fixed for 0.6.0 (changelog). |
| [144](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/144) | FBX round trip 3: kit files back into the kit, blend shapes next to deformers | parity | Kit FBX re-imports at the right size, range and keeps blend shapes next to deformers. | Fixed for 0.6.0 (changelog). |
| [145](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/145) | Received Rigify rigs to the engine | parity | Engine export has only deforming joints with Maya-safe names; pick walk follows controls. | Fixed for 0.6.0 (changelog). |
| [154](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/154) | Game Exporter as a window that stays open | parity | Game Exporter is a window that stays open. | Fixed in 0.6.0. |
| [189](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/189) | Maya FBX import: skinned mesh up to 0.03 cm off (weights 0.001) | parity | Maya FBX import rescales weights per vertex after dropped small weights. | Fixed in 0.7.0 by normalising weights per vertex like Maya import. |
| [349](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/349) | [Feature Request] Hypershade: Open sourceimages folder by default when loading textures | feature | Texture file browsers start in the project's sourceimages folder. | Fixed in 0.15.0. |

</details>

<details><summary><b>hotbox/marking-menu</b> (15)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [5](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/5) | Marking menu closes by itself while dragging down, and whenever the cursor moves over the Time Slider / key area below the viewport | bug | Marking menus stay open while the cursor is over any item, anywhere on screen. | Closed without a comment; presumed fixed. |
| [174](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/174) | Hotbox issue | bug | Holding Space keeps the hotbox up; tapping toggles four view; clicking a menu opens it. | Fixed in 0.6.0 (menu opens on release, repeat handling). |
| [227](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/227) | Lattice is not editable vetex | bug | Right-click on a lattice gives the marking menu with Lattice Point mode. | Fixed via #236 on master. |
| [294](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/294) | A few things | feature | RMB marking menu in sculpt mode; MMB drag a camera from Outliner into a view to look through it. | All fixed in 0.11.0, user confirmed. |
| [332](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/332) | Marking Menus | parity | Moving back toward the press point returns from a radial submenu to the parent menu. | Fixed in 0.13.0; drag back or Esc returns one level. |
| [350](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/350) | Problem with Tool Options | bug | Option boxes work in every menu, including the hotbox; Match Transformations has options. | Fixed in 0.15.0. |
| [387](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/387) | Some marking menus cannot be reached | parity | Radial submenus open only when the pointer rests; strokes pass over them. | Fixed in 0.20.0. |
| [406](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/406) | Marking menus: highlighted item off the boxes and quick marks differ from Maya | parity | Off the boxes, the item nearest the pointer direction highlights; a quick mark runs the radial item of its direction, never a list row. | Fixed in 0.20.0. |
| [411](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/411) | Marking menus: centre zone with no highlight is larger than Maya's | parity | Small dead zone at the marking menu centre. | Fixed in 0.20.0. |
| [412](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/412) | Marking menus: area where resting opens a radial submenu | parity | Resting opens a submenu when its box lies on the way from centre to pointer. | Fixed in 0.20.0. |
| [414](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/414) | Marking menus: a release right after the press runs a radial item | parity | A release right after the press runs nothing. | Fixed in 0.20.0. |
| [446](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/446) | Marking Menu Editor: a Shelf Button item always runs the first button with that label | bug | A shelf button in a marking menu keeps its own command. | Fixed in 0.21.0. |
| [495](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/495) | Shift and right-click/or right-click and drag feature | question | Shift+right-click shows component-specific marking menus with icons. | Menus already present; icons added in 0.22.0. |
| [516](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/516) | UV brush marking menu: Last Tool does not show the tool name | parity | Last Tool item names the tool. | Fixed in 0.22.0. |
| [525](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/525) | Marking menus: items have no icons | parity | Marking menu items show command icons. | Added in 0.22.0 with kit-drawn icons. |

</details>

<details><summary><b>hotkeys</b> (12)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [17](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/17) | Ctrl+D in component mode duplicates faces inside the mesh instead of duplicating the object | parity | Ctrl+D duplicates the object even in component mode. | Closed; Mesh keymap Ctrl+D mapped to object duplicate. |
| [50](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/50) | Step 130 master: dogfood session fails Alt+RMB dolly, then h / Ctrl+1 / . , / = / F11 after Delete + Ctrl+Z | bug | Alt+RMB dollies; h, Ctrl+1, . , = and F11 work on the selection. | Closed; regression from removing the prefs preset. |
| [121](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/121) | Maya Preferences window and Hotkey Editor | feature | Maya Preferences window by category and a Hotkey Editor. | Closed as roadmap work merged. |
| [219](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/219) | 新增需求 | feature | Maya Hotkey Editor exports hotkey sets as .mhk files. | Next version's Hotkey Editor imports .mhk; unmappable keys listed in console. |
| [226](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/226) | Bridge option: keep a few Blender keys (Tab = Edit Mode toggle) next to the Maya keys | feature |  | Keep Blender Keys preference added in 0.20.1, off by default. |
| [244](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/244) | F to frame doesn’t work with vertex/edge/face selection | bug | F frames the selection in every component mode. | Caused by F2 add-on; #237 keeps kit F ahead of other add-ons in Maya mode. |
| [275](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/275) | Saving hotkey, presets and preference settings | feature | Maya lets you export/import hotkeys, shelves, marking menus and prefs. | Export/Import Settings in 0.10.0. |
| [283](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/283) | various features missing | parity | +/- resize manipulator; numpad 1-7 display modes; rename in Channel Box; Assign Existing Material lists materials. | Done in 0.10.0; Rotate manipulator resize in 0.11.0. |
| [363](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/363) | Hotkeys are Hard-coded | bug | Custom hotkeys persist in user preferences. | Fixed in 0.18.0; kit keeps user key changes while Maya mode is off. |
| [381](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/381) | Cant rebind Undo to "Y" in hotkey editor | bug | Hotkey Editor warns on a used key and reassigns it on confirm. | Fixed in 0.18.0. |
| [386](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/386) | Cant bind "<" key in hotkey editor | bug | Any keyboard key can be assigned. | Fixed in 0.20.0. |
| [432](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/432) | macOS: Cmd copies of removed Ctrl keys remain, kit Ctrl keys have no Cmd pair | bug | Maya on macOS uses Cmd for many Ctrl hotkeys. | Fixed in 0.21.0. |

</details>

<details><summary><b>i18n</b> (7)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [197](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/197) | [feature request]i18n support | feature | Maya ships localized UIs (Japanese, Chinese). | ja_JP and zh_HANS added on master after 0.7.0 (shipped 0.8.0). |
| [249](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/249) | [Bug] Top Menu Labels Are Truncated When Japanese UI Translation Is Enabled | bug |  | Fixed next version using translated label width. |
| [286](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/286) | [Localization][ja_JP] Japanese Maya terminology corrections (v0.8.0) | other | Japanese Maya uses specific official terms. | 16 terms corrected in 0.11.0; further work in #317. |
| [293](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/293) | Can localization be added for other languages? | feature |  | English JSON template and per-language files in 0.11.0. |
| [317](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/317) | [Localization][0.11.0] Custom Japanese translations load but do not apply to some UI elements | bug |  | Fixed in 0.12.0; icon-button type titles cannot be changed by an add-on. |
| [408](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/408) | Copy / Mirror Skin Weights Options: window texts not translated | bug |  | Fixed in 0.20.0. |
| [508](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/508) | Japanese: the UV Toolkit's Drag selection mode is translated as resistance | bug |  | Fixed in 0.22.0. |

</details>

<details><summary><b>install/compat</b> (9)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [40](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/40) | Store review (extensions.blender.org): remove exec/eval, import hooks, theme, user_disabling and persistent changes; tags = User Interface only | meta |  | Closed; addressed in step 130 before 0.2.1. |
| [42](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/42) | ui/shelf.py store_path falls back to user_resource('CONFIG') (writes outside the extension) | meta |  | Closed; fallback dropped for store review (#40). |
| [79](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/79) | Cant get it to work in Blender 5.2.3 LTS | install |  | Fixed for 0.3.0; kit ignores non-list 'classes'; supports Blender 4.5 to 5.2 by 0.5.0. |
| [118](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/118) | Blender 5.x test pass 3 | install |  | Closed; kit kept working on 5.x. |
| [176](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/176) | Blender 5.2.3 post install error | install |  | Fixed for next release using annotationlib on 3.14. |
| [360](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/360) | Not compatible with Blender 5.3 | install |  | Blender 5.3 supported in 0.17.0. |
| [423](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/423) | Addon conflict | install |  | Kit-side fixes in 0.20.1; no shared switcher planned. |
| [431](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/431) | Blender 5.0: BufferError on every redraw in the Maya layout | install |  | Fixed in 0.20.1. |
| [528](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/528) | Blender 5.3: closed outlines miss one side (marking menu option boxes and other drawn outlines) | install |  | Fixed in 0.22.0. |

</details>

<details><summary><b>layout/docking/ui</b> (35)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [3](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/3) | Tool Box: double-clicking a tool icon does not open its Tool Settings | parity | Double-clicking a Tool Box icon opens that tool's Tool Settings. | Closed; worked around by detecting a repeat tool set within double-click time. |
| [7](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/7) | Layer Editor UX and icon sizes differ a lot from Maya (rows, V/P boxes, toolbar icons, tabs) | parity | Layer Editor has compact rows with small V/P boxes, colour swatch, slim tabs and Maya icons. | Closed without a comment; presumed fixed. |
| [10](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/10) | Viewport panel toolbar: several buttons can't be toggled off again, and some do nothing | bug | Every panel toolbar toggle shows its state and turns off on a second click. | Closed without a comment; presumed fixed. |
| [19](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/19) | Switching Maya -> Blender in the Maya Workflow Kit layout leaves empty Maya strips / dock, and File > New still opens the Maya template | bug |  | Closed; later app template removed (#40) and switch-back fixed again in #185. |
| [36](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/36) | Crash: closing an editor window opened from a Maya menu (Wireframe Color, Shape Editor, UV Set Editor...) within 2 s crashes Blender | bug |  | Closed; timers store window pointers and look them up each tick. |
| [52](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/52) | Panel toolbar is cut off at UI scale 1.25 (no Maya density preset since step 130): needs a Maya-style overflow | parity | Panel toolbar fits the header and overflows into a >> menu when narrow. | Closed; overflow fit to header width. |
| [81](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/81) | Maya UI reset | feature | A way to reset the UI to the default layout exists. | Closed; credited in 0.5.0 release notes. |
| [85](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/85) | Narrow Maya dock truncates labels and values: Channel Box "Chann...", AE Scale "1." for 1.5 (1600 x 900, UI 1.25) | bug | Narrow panels show full numbers and labels (fewer decimals, never cut digits). | Closed; numbers never cut, labels fit. |
| [86](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/86) | Create Joints from the shelf: Adjust Last Operation panel opens over the shelf icons and eats the next shelf click | bug | Tools started from the shelf show no redo panel; options live in Tool Settings. | Closed; no HUD over the shelf. |
| [100](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/100) | Blender report texts in the status bar (keying set, 'Blender has no effector', non-uniform scale, Anim Player) | parity | Help Line shows Maya tool help; results go to the Command Line in Maya wording. | Closed; Maya-worded or no reports. |
| [104](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/104) | Small Maya polish batch | parity | Hotbox covers in-view messages; Command Line result updates; tabs not cut; character sets work. | Closed as roadmap work merged. |
| [148](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/148) | Four View: four real panels, each with its own shading and display | parity | Four View is four independent panels with own shading, menus and camera. | Fixed for 0.6.0 (changelog). |
| [155](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/155) | Polish from the 0.6.0 fresh-eye session | parity | Snap toggles are not undo steps; F frames with margin; panel labels plain; no redo panel after drags. | Fixed in 0.6.0 (fresh-eye polish). |
| [185](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/185) | issues switching between blender and maya | bug |  | Fixed in 0.6.2; restores workspaces from user startup file. |
| [198](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/198) | Switch does not work | bug |  | Fixed in 0.7.0 with full rollback on startup failure. |
| [214](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/214) | Spacebar behavior | bug | Space tap over any panel maximises it, tap again restores four view. | Fixed on master for next release. |
| [248](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/248) | Toolbar missing until I widen the area | bug |  | Fixed next version by sizing for Retina. |
| [282](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/282) | Scuplting | bug |  | Fixed in 0.10.0 by renaming Maya workspaces. |
| [290](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/290) | Clicking on the outliner button creates a new outliner window instead of toggling the docked outliner | bug | Outliner button toggles the docked Outliner. | Fixed in 0.11.0; reconfirmed in 0.18.0. |
| [302](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/302) | 无限界面辛苦修正一下吧 | bug | Space tap toggles between the panel under the mouse and the four view. | Fixed in 0.11.0 for any UI scale. |
| [305](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/305) | [UI] Small empty gap between Status Line and Shelf in Maya mode | bug | Status Line and Shelf sit directly on top of each other. | Fixed in 0.11.0; Status Line and Shelf refit after load and resize. |
| [307](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/307) | [Bug] Blender workspace layout breaks after creating a new scene in Maya mode | bug |  | Fixed in 0.11.0. |
| [312](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/312) | Minor UI glitch with a blender theme | bug |  | Fixed in 0.12.0; they follow the Blender theme. |
| [334](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/334) | Moving graph editor to secondary screen not smooth | bug |  | Fixed in 0.18.0 and 0.19.0; Maya layout still redraws slower during drags. |
| [346](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/346) | panel menu item , & Tear Off Copy | parity | Panel toolbar has Bookmarks and 2D Pan/Zoom; Tear Off Copy keeps the panel menu bar. | Fixed in 0.15.0; persp view 2D zoom approximated since Blender has no film offset there. |
| [362](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/362) | Spacebar and 4 viewports | bug | Each panel keeps the camera it looks through when Space toggles four view and single view. | Fixed in 0.16.0. |
| [367](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/367) | quad view.... maya 0.16 on blender 5.2lts | bug | Double-clicking a tool opens Tool Settings as a floating window; four view stays intact. | Fixed in 0.18.0. |
| [417](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/417) | Floating panels cannot be brought back to the front (macOS, full-screen main window) | bug | Floating panels are child windows that stay above the main window. | Workaround in 0.20.1: reopen the panel as a new window; Python cannot raise windows. |
| [425](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/425) | Maya mode can replace another add-on's header draw function | bug |  | Fixed in 0.20.1; kit finds Blender's own draw by module. |
| [426](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/426) | One-time editor icon row error when Maya mode turns on next to another workflow add-on | bug |  | Fixed in 0.20.1. |
| [437](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/437) | Disabling the Tool Box doesn't work | bug | Turning off Tool Box hides it completely. | Fixed in 0.21.0; edge drag still behaves as before. |
| [447](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/447) | Windows > UI Elements > Status Line does nothing in the Maya layout | parity | Turning off Status Line hides its row; shelf stays. | Fixed in 0.21.0. |
| [448](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/448) | Turning off both Help Line and Command Line leaves Blender's status bar in their place | parity | Hiding Help Line and Command Line leaves nothing in their place. | Fixed in 0.21.0. |
| [449](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/449) | Switching to Blender removes another add-on's change to the timeline header or the toolbar | bug |  | Fixed in 0.21.0. |
| [450](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/450) | Kit editor windows asked for again stay behind other windows (Shelf Editor, Hotkey Editor, ...) | parity | Asking for an open editor brings its window to the front. | Fixed in 0.21.0. |

</details>

<details><summary><b>menus/menu-sets</b> (10)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [21](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/21) | Torn-off Display menu: Hide / Show do nothing in the floating window | bug | A torn-off menu runs its items exactly like the menu. | Closed; mapped to kit visibility operator or viewport override. |
| [43](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/43) | Maya menu items write Blender preferences (Graph Editor default tangents / key display, HUD frame rate) | bug |  | Closed; settings kept per scene/editor or shown as notices. |
| [82](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/82) | file menu option boxes don't work | parity | Clicking a menu item's option box opens its option window. | Fixed in 0.4.1; option box click opens the window, hold and Shift/Ctrl+click also work. |
| [103](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/103) | Maya option windows for primitives and character sets | parity | Primitive and Character Set option boxes open Maya option windows with factory defaults. | Closed as roadmap work merged. |
| [130](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/130) | Menus follow Maya 2026 | parity | Menus follow Maya 2026 items. | Closed; menus rebuilt from Maya 2026, items without action greyed with notes. |
| [199](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/199) | Maya menus don't work | bug |  | Fixed in 0.7.0 (same root cause as #198). |
| [221](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/221) | about blender installed add-ons | question |  | Explained; 0.10.0 adds add-on menus and tools after the Maya ones. |
| [299](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/299) | [Feature Request] Maya-style Create > Cameras menu with Camera and Aim support | feature | Create > Cameras has Camera, Camera and Aim, Camera Aim and Up, with a connector line drawn to the aim. | Camera rigs added in 0.11.0; aim connector line and Display Connector in 0.12.0. |
| [403](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/403) | Option boxes of some commands don't show their settings | bug | An option box always opens the command's settings. | Fixed in 0.20.0. |
| [409](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/409) | Image Plane: panel toolbar button menu and View > Image Plane menu missing | parity | Right-click on the Image Plane button and View > Image Plane offer Import Image and Display Mode. | Added in 0.20.0. |

</details>

<details><summary><b>modeling</b> (39)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [12](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/12) | Poly Cylinder (and other primitives) do not use Maya's topology: caps should be triangle fans around a centre vertex, with Subdivisions Caps | parity | Poly cylinder caps are triangle fans with Subdivisions Caps; counts match Maya defaults. | Closed; Maya vertex/face order also done in #149. |
| [16](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/16) | Ctrl+B Bevel starts a mouse-following modal; Esc leaves no bevel (Maya bevels at once) | parity | Ctrl+B bevels at once with the default offset; Esc keeps the bevel. | Fixed in aef175f (step 139), released in 0.3.0. |
| [18](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/18) | Delete History (Alt+Shift+D, Edit > Delete by Type > History) does nothing in component mode | parity | Delete History works in component mode. | Closed; poll extended to edit mesh. |
| [27](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/27) | Multi-Cut does not work like Maya's (click/drag points, Shift snap %, Ctrl edge-loop cut, Backspace, RMB to finish) | parity | Multi-Cut: click/drag points, Shift snap %, Ctrl loop cut, Backspace, RMB to finish. | Closed without a comment; presumed fixed. |
| [80](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/80) | After extruding the faces, I can't move them as usual. | bug | Extruded faces move normally; F9-F12 switch component modes. | Credited as fixed in 0.5.0. |
| [114](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/114) | Curves 3 | feature | Curves menu has Lock Length, Bend, Curl, Scale Curvature, Align, Edit Curve Tool, Duplicate Surface Curves. | Closed as roadmap work merged. |
| [149](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/149) | Bevel vertex order like Maya | parity | Bevel numbers new vertices like polyBevel3. | Fixed in 0.6.0. |
| [180](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/180) | Quad Draw: create a face by dragging from a corner vertex | feature | Quad Draw: Tab+drag a border vertex creates a new quad. | Added in 0.6.2. |
| [182](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/182) | Bevel part of a cylinder cap rim like Maya | parity | Bevelling part of a cylinder cap rim gives Maya's specific widths. | Fixed in 0.7.0; remaining cases moved to #213. |
| [184](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/184) | Repeat command G with Extrusion of faces does not work with new selected faces | bug | G repeats the last command (extrude) on the new selection. | Fixed in 0.6.2. |
| [208](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/208) | EP Curve Tool does not support snapping (C/V keys, MMB drag, or Blender's Ctrl-click do not work) | bug | EP/CV Curve tools snap with X/C/V holds; MMB drag moves the last point. | Fixed in 0.7.0. |
| [225](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/225) | Create > Polygon Primitives: notice says Blender has no interactive creation, but it has Add Cube / Cone / Cylinder / Sphere tools | parity | Create > Polygon Primitives has Interactive Creation (drag base, then height). | Interactive Creation added in next version. |
| [233](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/233) | Target Weld picks vertices/edges through the mesh in shaded mode | bug | Target Weld cannot pick hidden components in shaded mode. | Fixed in next version; X-ray still picks through. |
| [262](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/262) | Vertex slide missing | feature | Ctrl+Shift+MMB drag slides vertices along edges; Move tool Transform Constraint Edge/Surface. | Added in 0.10.0. |
| [274](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/274) | Lattice Edit mode | bug | Lattice points use the normal manipulator, can be keyed with S, and are picked where drawn. | All fixed in 0.10.0. |
| [284](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/284) | Mesh->Union does not work with more than 2 objects selected | bug | Booleans work with 3 or more objects selected. | Fixed in 0.10.0. |
| [321](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/321) | Extrude edge along normal, circularize , insert edgeloop, transform component, bevel vertex | parity | Maya has edge extrude with Keep Faces Together, Transform Component, exact Insert Knot, extrude along curve, Chamfer Vertices. | Fixed in 0.13.0-0.14.0; UV shell crash not reproduced; NURBS uneven knots become Bezier. |
| [322](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/322) | Outliner hide, suffixes, selection grow/shrink and connect tool issues | bug | H toggles hide on the selection; Search and Replace supports $ and ^; Shift+> grows selection; Connect Tool is interactive. | All four fixed in 0.13.0. |
| [324](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/324) | Is there any way to use the modifier-stack from Blender in Maya mode ? | parity | Booleans keep inputs as construction history until history is deleted. | 0.13.0 uses a live Boolean modifier shown as polyCBoolOp in INPUTS; Delete History bakes it. |
| [331](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/331) | some beveled edges dont work | bug | A 3-segment bevel shades evenly; edges at exactly the smoothing angle are soft. | Fixed in 0.13.0. |
| [337](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/337) | Fill Hole & Bridge Edge Loop | bug | Fill Hole closes any hole with one face; Bridge on one border loop fills it with one face. | Fixed in 0.14.0. |
| [340](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/340) | # [Bug] Mesh vertices and faces become distorted when using Constrain Edge or Preserve UVs | bug | Edge slide keeps UVs in place; Preserve UVs makes UVs follow moves and scales. | Fixed in 0.15.0. |
| [342](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/342) | Soften Edge feature is not working | bug | Soften/Harden Edge changes edge normals directly. | Fixed in 0.15.0; it replaces the Smooth by Angle modifier. |
| [347](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/347) | Duplicating an object it 0.13.0 | parity | Ctrl+D makes a plain copy with no history, inputs or keys; Duplicate Special offers input graph or connections. | Fixed in 0.15.0; input-graph copies still share the skeleton. |
| [358](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/358) | Modifiers in Maya mode: how to find and use them (Discussion #269) | question | Construction history nodes appear in Channel Box INPUTS and Attribute Editor tabs. | 0.16.0 adds a Blender Modifiers button in the Attribute Editor and a README FAQ. |
| [368](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/368) | Bevel chamfer-off not working properly | bug | Bevel with Chamfer off adds support edges without changing the shape; segments are even. | Fixed in 0.17.0 (PR #372). |
| [370](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/370) | Measure tool > Distance tool | parity | Distance Tool creates two locators and a distanceDimension node in the Outliner that update live. | Fixed in 0.18.0. |
| [377](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/377) | Extruding a plane surface leaves un-deletable edges and vertices | bug | Extruding all faces keeps originals flipped as a bottom, giving a closed slab. | Fixed in 0.18.0. |
| [378](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/378) | Extrude thickness breaks geometry | bug | Extrude Thickness on an open shell keeps originals flipped and adds rim faces, giving a two-sided wall. | Fixed in 0.18.0; same cause as #377. |
| [389](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/389) | Quad Draw smooth | bug | Quad Draw Shift-relax affects only visible vertices and keeps them on the live surface. | Fixed in 0.20.0. |
| [396](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/396) | Avarage Vertices | bug | Average Vertices runs at once (10 iterations) with an editable node. | Fixed in 0.20.0. |
| [420](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/420) | Multicut tool doesn't work with symmetry. | parity | Multi-Cut follows Symmetry and mirrors cuts. | Fixed in 0.20.1. |
| [421](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/421) | Number of segment in "Connect Tool" | parity | Modeling Toolkit Connect shows Slide, Segments, Pinch; typing Segments rebuilds the connection. | Fixed in 0.20.1. |
| [424](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/424) | Extrude along a curve ignores Offset | parity | Offset applies to extrusion along a curve too. | Fixed in 0.20.1; Taper Curve ramp and command flags still missing. |
| [444](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/444) | Extrude with edges and a curve selected ignores the curve | parity | Extruding edges with a curve selected follows the curve. | Fixed in 0.21.0. |
| [463](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/463) | Fill Hole does nothing when only some border edges of the hole are selected | parity | Fill Hole closes the whole hole from one selected border edge. | Fixed in 0.21.0. |
| [466](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/466) | Edit Edge Flow flattens edges that end on a mesh border | parity | Edit Edge Flow keeps a border-to-border loop on the surface. | Fixed in 0.21.0. |
| [490](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/490) | Extrude along a curve: faces turn wrongly on a curve that bends in more than one plane | parity | Each extrude step along a curve turns from the previous step's direction. | Fixed in 0.21.0. |
| [491](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/491) | Insert Edge Loop with edge flow: the new loop sits a little off the surface curve | parity | Insert Edge Loop with edge flow places loop on the surface curve. | Fixed in 0.21.0. |

</details>

<details><summary><b>navigation</b> (16)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [8](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/8) | Quick Layout: Single Perspective View shows the Top view, and the perspective camera is hard to get back from Four View | bug | Single Perspective View maximises the persp camera; Four View is top/persp/front/side. | Closed; later Four View rebuilt as four real panels (#148). |
| [9](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/9) | Looking through a created camera (Panels > Perspective > camera1), pressing F jumps back to the persp view instead of framing with that camera | parity | F while looking through a camera frames by moving that camera. | Closed without a comment; presumed fixed. |
| [193](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/193) | Add a New camera action to Panels > Perspective | feature | Panels > Perspective > New creates and looks through a new persp camera. | Added in 0.6.2. |
| [209](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/209) | Blender nav gizmo insted of View Cube | feature | Maya shows a ViewCube. | Viewport Navigation preference added in 0.7.0. |
| [242](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/242) | ALT+LMB not rotating viewport - Blender 5.2 | bug | Alt+LMB tumbles the camera. | Fixed in 0.8.0 (Windows: kit detects Alt held). |
| [288](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/288) | camera rotation/orbit breaking | bug | ViewCube click keeps persp perspective; Alt during tumble does not snap views. | Fixed in 0.11.0. |
| [295](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/295) | option to reverse zoom direction | parity | Maya Alt+RMB dolly direction can be inverted in preferences. | Fixed in 0.11.0. |
| [297](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/297) | View> Select camera doens't work if the scene was created in Blender mode | bug | Every scene has hidden persp/top/front/side cameras selectable from the panel View menu. | Fixed in 0.11.0; default cameras are created on first use. |
| [313](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/313) | Camera overscan missing – screen space wasted. | parity | Cameras have an Overscan attribute controlling space around the film frame when looking through. | Overscan added in 0.12.0. |
| [325](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/325) | Viewport zoom and camera selection | parity | Alt+LMB+MMB dollies; right-click on the panel camera icon lists scene cameras. | Viewport in 0.13.0; Graph Editor, Dope Sheet, Node, NLA and UV editors in 0.15.0. |
| [343](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/343) | Navigation - Pan, Rotate, Zoom with LMB anc MMB not going back to pan after releasing LMB. | parity | Releasing LMB during an Alt+LMB+MMB dolly goes back to tracking with MMB. | Fixed in 0.15.0. |
| [371](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/371) | Camera view and look through selected zoom not as in the viewport | parity | Alt+RMB dollies with left/right drag in camera and look-through views too. | Fixed in 0.18.0. |
| [374](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/374) | Selecting object in outliner then pressing F key doesn't frame the object | parity | F acts on the panel under the mouse; in a camera view it fills the whole view, not the gate. | User error for Outliner; camera-view framing fixed in 0.18.0. |
| [398](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/398) | Can't add reference image | bug | Panel Image Plane button opens a file browser and the plane faces the view or attaches to the camera. | Fixed in 0.20.0. |
| [399](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/399) | [F]ocus needed on paint weights verts | bug | F frames selected vertices while painting weights. | Fixed in 0.20.0; tumble issue not reproduced, went away for the user. |
| [473](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/473) | Frame Selected on several objects frames them from farther away than Maya | parity | Frame Selected on several objects fits their own bounding boxes tightly. | Fixed in 0.21.0. |

</details>

<details><summary><b>other</b> (8)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [47](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/47) | Step 130 master: GUI Hypershade window no longer opens (gui_step105_windows fails) | bug |  | Closed; new_maya_scene disarms the start hook. |
| [48](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/48) | Step 130 master: gui_step7_top_ui calls removed operator allset.layout_remove | bug |  | Closed; test updated. |
| [49](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/49) | tools/dogfood.py fails at the first step: dogfood_session still calls allset.layout_install / the removed app template | bug |  | Closed; script uses new_maya_scene. |
| [124](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/124) | First hour as a Maya user | meta |  | Closed in 0.6.0; e.g. bevel width and Delete History fixes. |
| [147](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/147) | Release prep 0.6.0 | meta |  | Closed with the 0.6.0 release. |
| [158](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/158) | PR #125 integration check: joint workflow script out of date | bug |  | Closed; all seven integration checks pass on 4.5.4 and 5.2.3. |
| [187](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/187) | Commands on a hidden active object: Python error instead of a warning | bug | Maya shows a short warning when a command cannot run. | Fixed in 0.7.0 with a Maya-style warning. |
| [529](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/529) | Wireframe and ref image bug | bug | Image planes stay visible in wireframe over the background. | Fixed in 0.22.0. |

</details>

<details><summary><b>outliner</b> (8)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [117](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/117) | Audit 16 fix batch | parity | Maya numbers new items one past the highest, prefixes pasted__, lists cameras first in the Outliner. | Closed as audit 16 batch merged. |
| [217](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/217) | This issue is related to #183 - Shift + Dragging move icon duplicates but after operation, objects cannot be selected. Outliner also exhibits toggling selection. | bug | Duplicates go last in the Outliner and stay put. | Fixed in 0.7.0. |
| [291](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/291) | Hair curves from Blender not visible in Maya | bug | Maya Hide/display layers hide the whole hierarchy. | Fixed in 0.11.0: Blender eye no longer hides children; Maya Hide still does. |
| [348](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/348) | Bones cannot be viewed in the outliner | parity | Outliner shows joints as a hierarchy of rows. | Fixed in 0.15.0; joints and meshes cannot be in the same selection mode. |
| [359](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/359) | Groups and Blender collections in the Maya interface (Discussion #157) | question | Ctrl+G makes a group transform with pivot at origin; Outliner shows the DAG. | 0.16.0 fixes group collection placement and adds Display > Blender Collections. |
| [365](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/365) | Outliner navigation stuck horizontally | parity | Alt+MMB pans the Outliner both ways; F reveals vertically. | Fixed in 0.17.0 (PR #372). |
| [464](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/464) | Ungroup's "Preserve position" off changes nothing | bug | Ungroup with Preserve position off keeps children's local values. | Fixed in 0.21.0. |
| [478](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/478) | Ungroup puts the children back in their old Outliner places | parity | Ungrouped children go last among their new siblings. | Fixed in 0.21.0. |

</details>

<details><summary><b>performance</b> (1)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [344](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/344) | Animation Playback Performance | bug |  | Improved over 0.15.0-0.22.0; closed in 0.22.0 with a small remaining overhead. |

</details>

<details><summary><b>pivot</b> (4)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [178](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/178) | Maya Pivot (Press D) | bug | Hold D and drag the manipulator to move the pivot at once. | Fixed in next release; kit keys now take priority over other add-ons in Maya mode. |
| [250](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/250) | 'D' key to edit the pivot | question | Hold D to edit the pivot. | Next version makes kit keys win over other add-ons (#218). |
| [263](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/263) | Vertex display and center pivot issue | bug | Center Pivot resets the pivot; vertex display size follows preferences. | Fixed in 0.10.0. |
| [356](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/356) | Edit Mode resets Vertex Size; Center Pivot after editing the pivot (Discussion #247) | parity | Center Pivot works in component mode too; component pivot is separate from object pivot. | Earlier parts fixed in 0.10.0; component Center Pivot in 0.16.0. |

</details>

<details><summary><b>rendering/materials</b> (9)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [14](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/14) | Material colour changes don't show in the viewport (shaded mode ignores the material colour) | parity | Material colour changes show at once in shaded viewport mode. | Closed without a comment; presumed fixed (use material colour in Solid). |
| [24](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/24) | Status Line IPR toggle: turning IPR off always returns Solid shading (Wireframe / other modes lost) | bug | Stopping IPR keeps the user's previous shading mode. | Closed; previous shading type remembered. |
| [25](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/25) | Hypershade window layout is completely different from Maya's (Browser, Create, Material Viewer, Graph work area, Property Editor) | parity | Hypershade is a floating window with Browser, Create, Material Viewer, Graph area and Property Editor. | Closed without a comment; presumed rebuilt with Blender areas. |
| [101](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/101) | Render and display basics: default light, render option windows, Test Resolution / Batch Render, Grid Options | parity | Default light renders a lit scene; render option windows, Test Resolution, Batch Render and Grid Options work. | Closed; tracked as step 152. |
| [120](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/120) | Render parity 2 | parity | Default lambert1 brightness, Ambient/Volume lights, default light in renders. | Closed as roadmap work merged. |
| [251](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/251) | [Bug] Hypershade "Delete Unused Nodes" can crash Blender and fails to remove unused materials | bug | Hypershade Delete Unused Nodes removes unused shading nodes safely; lambert1 stays. | Fixed next version (after 0.7.0). |
| [345](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/345) | Film Gate Rendered Resolution Error | bug | Film Gate is the film back; Fit Resolution Gate offers Fill, Horizontal, Vertical, Overscan. | Fixed in 0.15.0; old cameras keep Auto fit until changed. |
| [468](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/468) | A new camera starts with Blender's F Stop, Focus Distance and Orthographic Width | parity | New camera starts with F Stop 5.6, Focus Distance 5, Ortho Width 30. | Fixed in 0.21.0. |
| [479](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/479) | New cameras are renderable and new directional lights have a light angle, unlike Maya | parity | New camera is not renderable; new directional light angle is 0. | Fixed in 0.21.0. |

</details>

<details><summary><b>rigging</b> (43)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [20](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/20) | Paint Skin Weights does not normalize: painted / flooded weights sum to 2 (Maya default = Interactive normalization) | bug | Paint Skin Weights normalizes interactively by default; weights sum to 1. | Closed; Paint Skin Weights turns on auto normalize. |
| [94](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/94) | Bind Skin on a non-uniformly scaled mesh leaves a joint without influence (joint2 missing) | bug | Bind Skin binds every joint, whatever the mesh transform. | Closed; bind in world space and create a group per joint. |
| [106](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/106) | Skin and Constrain tools 2 | feature | Skin and Constrain menus include Move Weights, Bake Deformation, Normal/Tangent constraints, etc. | Closed as roadmap work merged; constraints noted in changelog. |
| [112](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/112) | Deform 2 | feature | Deform menu has Tension, Jiggle, Morph, Shrink Wrap, UV Pin and Proximity Pin. | Closed; UV Pin/Proximity Pin noted in changelog. |
| [126](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/126) | Paint Skin Weights: rest of Maya Tool Settings parity (influence menu, Flood opacity, numeric display) | parity | Paint Skin Weights has influence RMB menu, Flood with opacity, numeric weight display, several skin clusters. | Closed; finished in #129 and #134. |
| [129](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/129) | Anim chain fixes 2: paint shortcuts, Spline IK, curve clusters, deformer order | parity | Paint weight shortcuts, Spline IK with existing curve, clusters on curve CVs, deformer reorder. | Closed as roadmap work merged. |
| [136](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/136) | Controls from NURBS curves (bone custom shapes) | feature | NURBS curve shapes become controls with drawing overrides, offset group, constraints, Set Driven Key. | Closed; controls via bone custom shapes. |
| [137](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/137) | Blend shape in-betweens, combinations and corrective shapes | feature | Blend shape in-betweens, combination targets and Pose Editor correctives. | Closed; built on shape keys and simple drivers. |
| [138](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/138) | Curve rig leftovers: motion path, flow path, loft | feature | Attach to Motion Path options, Flow Path Object, Loft to mesh. | Closed as roadmap work merged. |
| [141](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/141) | Joint orientation the Maya way: Orient Joint click and jointOrient in FBX | parity | Orient Joint plain click runs with saved options; FBX jointOrient matches Maya. | Fixed for 0.6.0 (changelog). |
| [142](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/142) | Constraints on child joints | parity | Point/Parent constraints move child joints to the weighted target average. | Fixed for 0.6.0 (changelog). |
| [159](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/159) | Rig data fixture for Maya 2026 behaviour | parity | Maya joints have their own joint frame (X aims at child, jointOrient). | Done for 0.6.0 rigging upgrade. |
| [160](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/160) | #156 follow-up: moving a joint keeps the parent's Maya frame | parity | Moving a joint with W changes only its translate; parent jointOrient stays; children follow. | Fixed in 0.6.0 rigging upgrade. |
| [163](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/163) | Skeleton menu commands with Maya meaning | parity | Insert/Remove/Disconnect/Connect/Mirror Joint have specific Maya semantics (mirror plane XY default). | Reworked in 0.6.0. |
| [164](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/164) | Skin basics corrections | parity | Prune Small Weights uses 0.01 on all influences; Go to Bind Pose restores the whole skeleton; mirror weights use closest point. | Corrected in 0.6.0. |
| [165](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/165) | Pick walk order and joint display | parity | pickWalk follows child order, wraps siblings, does not skip hidden joints. | Fixed in 0.6.0 with stored child order and Radius/axes display. |
| [166](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/166) | Spline IK twist and roll | parity | Spline IK spreads twist over joints with selectable twist curves and has roll and advanced twist. | Twist via drivers in 0.6.0. |
| [167](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/167) | Weight Blended and DQ parity | parity | Maya skinning offers Dual Quaternion and Weight Blended (per-vertex LBS/DQ blend). | Added in 0.6.0 using two Armature modifiers and a blend group. |
| [168](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/168) | Constraints depth: interpType and aim up types | parity | Orient/parent constraints offer Average and Shortest interp; aim has object and object-rotation up types. | Added in 0.6.0. |
| [169](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/169) | Rig QA pass (scripted Maya-user session) | meta |  | QA pass done for 0.6.0. |
| [181](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/181) | IK RP on 3+ bone chains: split the bend like Maya | parity | IK RP on 3+ bone chains splits the bend with Maya's own solver. | Fixed in 0.7.0; joint limits and stiffness still use Blender IK. |
| [256](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/256) | Crash on Undo Create Joint | bug | Undo (z) while placing joints removes the last joint and the tool keeps running. | Fixed on master after 0.7.0. |
| [266](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/266) | Bones and middle joints aren't visible anymore | bug | Joints inside a mesh are hidden in shaded view but shown in wireframe and X-ray. | Fixed in 0.10.0. |
| [281](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/281) | [Bug] _joints.py TypeError when handling temporary screens (Blender 5.0.1) | bug |  | Fixed in 0.10.0. |
| [289](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/289) | Bones and middle joints still not visible | bug | Persp panel display mode (wireframe, X-ray joints) persists across layouts. | Fixed in 0.11.0 by keeping display mode across workspaces. |
| [311](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/311) | Joint Display Size | bug | Joint Radius is in centimetres regardless of scene unit. | Fixed in 0.12.0; radius always in cm. |
| [320](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/320) | Default joint size appearing much too big + Related issues | bug | Joint radius is in cm and is not affected by the joint's own scale; Channel Box edits apply to selected joints. | Unit fix in 0.12.0, display types and Radius to Hierarchy in 0.13.0, object scale fix in 0.19.0. |
| [328](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/328) | Default Joint & Bone size is too small | bug | Joint Radius 1 is 1 cm across. | 0.13.0 adds Joint Size in Metre Scenes preference (default 10). |
| [379](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/379) | Nonelinear Bend difficult to use and unpredictable | parity | Bend handle draws its direction and curve; Curvature in degrees (180 = full cylinder); handle sized along longest side. | Fixed in 0.18.0; older bends keep old settings. |
| [384](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/384) | Wrong joint/bone weighting when moving IKHandle | bug | A perfectly straight chain does not bend without a preferred angle. | Duplicate of #385, closed without comment. |
| [397](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/397) | Wireframe on Paint Weights? | parity | Skinned mesh keeps its pose in component mode; Paint Skin Weights can show wireframe. | Fixed in 0.20.0. |
| [401](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/401) | No Lasso Select in Paint Skin Weights mode | feature | Paint Skin Weights selection supports lasso. | Fixed in 0.20.0. |
| [402](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/402) | Mirror Skin Weights options? | bug | Mirror Skin Weights option box sets direction and runs only on Apply. | Fixed in 0.20.0. |
| [405](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/405) | Paint Skin Weights: opening it again after Select mode leaves the tool | bug | Paint Skin Weights reopens normally. | Fixed in 0.20.0. |
| [407](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/407) | Skin with Normalize Weights Disable / Enable: component colours can be drawn at the bind pose | bug | Components draw on the posed mesh for any normalize mode. | Fixed in 0.20.0. |
| [451](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/451) | Show > Joints off also hides rig controls drawn as curve shapes | parity | Show > Joints off hides joints only; curve controls follow Show > NURBS Curves. | Fixed in 0.21.0. |
| [457](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/457) | Twist, Squash and Flare deformers bend from the middle and ignore bounds beyond -1 / 1 | parity | Twist/Squash/Flare act from Low bound to High bound; bounds beyond 1 stretch the effect. | Fixed in 0.21.0. |
| [459](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/459) | Bind Skin to Selected joints weighs joints next to an unselected branch differently | parity | Unbound joints add no reach when binding to selected joints. | Fixed in 0.21.0. |
| [460](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/460) | Copy Skin Weights onto a skeleton with other joint names adds to the destination's weights | bug | Copy Skin Weights replaces destination weights. | Fixed in 0.21.0. |
| [461](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/461) | Sine and Wave deformers make a different shape from Maya's | parity | Sine moves points along a sine of handle length; Wave makes circular ripples to Max radius. | Fixed in 0.21.0. |
| [462](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/462) | Copy Skin Weights "Closest bone" pairs joints like "Closest joint" | parity | Closest bone association matches bones, not joints. | Fixed in 0.21.0. |
| [492](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/492) | Squash deformer: Start Smoothness and End Smoothness are missing | parity | Squash has Start/End Smoothness. | Added in 0.21.0. |
| [493](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/493) | Twist, Squash, Flare, Sine and Wave on a lattice or a NURBS surface still use Blender's own shapes | parity | Nonlinear deformers give same shape on lattices and NURBS surfaces. | Fixed in 0.21.0 via shape keys (no Geometry Nodes on lattices). |

</details>

<details><summary><b>scripting/command-line</b> (3)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [115](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/115) | maya.cmds look-alike 2 | feature | maya.cmds has parent, group, duplicate, setKeyframe, playbackOptions, spaceLocator, file. | Closed as roadmap work merged. |
| [122](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/122) | maya.cmds look-alike 3 | feature | maya.cmds has makeIdentity, constraints, joint, connectAttr, nodeType, sets, shadingNode and more; Script Editor History menu. | Closed as roadmap work merged. |
| [152](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/152) | Maya warnings instead of silence or Python errors on wrong selections | parity | Wrong selections print a short Maya warning in the Command Line. | Fixed in 0.6.0. |

</details>

<details><summary><b>selection</b> (25)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [1](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/1) | Soft Select (B): middle-mouse drag does not change the falloff radius; soft select seems on by default | parity | B toggles Soft Select, off by default; B+MMB drag resizes the falloff with an on-screen radius. | Closed after audit step 128; MMB accepted in tap/hold modal and one shared soft-select state. |
| [2](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/2) | Soft Select: vertices inside the falloff are not coloured by influence | parity | Soft Select colours affected vertices by influence (yellow to red to black). | Closed after step 128; fix is a GPU draw handler with Maya colour ramp. |
| [15](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/15) | Soft Select state is not shared between object and component mode (B in object mode, F11 -> off) | parity | Soft Select is one global setting shared by object and component mode. | Closed; one Maya state mirrored into both Blender flags. |
| [22](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/22) | Component selection: no Maya double-click loop select or 'pick two, select the run between' (edge / vertex / face) | parity | Double-click selects an edge/vertex/face loop; Shift+double-click selects the run between two picks. | Closed without a comment; presumed fixed (see #84 follow-up). |
| [84](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/84) | Double click select edge loop error | bug | Double-click selects an edge loop. | Credited as fixed in 0.5.0. |
| [91](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/91) | Selection wire stays at the rest shape while a skinned / simulated mesh plays (green lead wire doesn't follow deformation) | bug | The green selection wire follows the deformed mesh during and after playback. | Closed; cached wire batch dropped on frame change. |
| [171](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/171) | Animation rigs not staying in pose mode when animating | bug | Clicking a rig control in pose mode keeps you in pose mode; only empty click deselects. | Fixed in 0.6.0; performance on heavy rig not confirmed fixed. |
| [205](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/205) | Move / Rotate / Scale: a drag off the manipulator tweaks instead of marquee-selecting when the tool's Drag fallback is Tweak | bug | Dragging off the manipulator with Move/Rotate/Scale does a marquee select. | Fixed in 0.7.0 via marquee binding in tweak fallback keymaps. |
| [222](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/222) | Component selection discrepancy and double clicking on component does not select whole element and some feature parity request | parity | Double-click selects a shell (vertex/face) or edge loop; Shift+double-click face gives face loop; MMB virtual slider works on INPUTS. | Fixed for next version (after 0.7.0). |
| [243](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/243) | Selected wireframe shows backfaces when zoomed out (unit scale: cm) - Blender 5.2 | bug | Selected wireframe is occluded by the object's faces. | Fixed next version by scaling depth offset (from #224). |
| [323](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/323) | Auto Rig Pro multi-selection issue in Maya keyboard mode | bug | Box over a joint chain picks the root-most joint, but box over curve controls picks every control. | Fixed in 0.13.0. |
| [330](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/330) | Selected dont have selected highlight like in maya. | bug | Selection wireframe (green lead, white others) is drawn in every shading mode. | Fixed in 0.13.0. |
| [336](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/336) | Pressing H to hide unhides other objects | bug | H toggles visibility of the selection; hidden objects stay selected. | Fixed in 0.13.0. |
| [338](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/338) | Match Transformations ignores selection order when trying to match IK hand to Locator. | bug | Selection order is tracked for every pick method; the last picked is the source and the lead. | Click order fixed in 0.14.0; box, lasso and Outliner order in 0.15.0. |
| [373](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/373) | Create Set Create Quick Select | parity | Sets and Quick Select Sets can hold vertices, edges and faces. | Fixed in 0.18.0. |
| [380](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/380) | After Extrusion you enter a strange mode where only marquee selections work (might even lead to a crash) | bug | A click after an extrude selects the component under the mouse. | Fixed in 0.18.0; crash not reproduced. |
| [390](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/390) | It shows that it is None instead of a mesh object. | bug |  | Fixed in 0.20.0. |
| [395](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/395) | Isolate Selection Bug (Hollow objects) | bug | RMB marking menu targets the visible object in Isolate Select. | Fixed in 0.20.0. |
| [422](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/422) | Independent display issue | bug | Isolate Select is per panel; with faces selected it shows only those faces; marquee replaces the selection. | Fixed in 0.20.1. |
| [435](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/435) | Suggestion: Maya's "Selection Constraint \ Angle" | feature | Selection Constraint > Angle selects connected components within a normal angle. | Added in 0.21.0. |
| [438](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/438) | Edge marquee selection doesnt grab all the edges it touches. | parity | Edge marquee selects every edge the box touches. | Fixed in 0.21.0. |
| [445](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/445) | With Symmetry on, clicking a component selects only that side | parity | With Symmetry on, picking a component also selects its mirror partner. | Fixed in 0.21.0. |
| [455](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/455) | Select > Grow on edges takes in too much, and Shrink keeps the mesh border | parity | Grow on edges adds only edges sharing a vertex; Shrink treats open border as outside. | Fixed in 0.21.0. |
| [456](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/456) | Convert Selection > To Edge Loop on a border edge stops at the corners | parity | To Edge Loop on a border edge selects the whole border round corners. | Fixed in 0.21.0. |
| [524](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/524) | Selection Behaviour in UV editor is different from 3D viewport Shift click does not toggle. | parity | Shift+click/marquee toggles selection in UV Editor as in viewport. | Fixed in 0.22.0; no global toggle-vs-add switch. |

</details>

<details><summary><b>shelf</b> (2)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [352](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/352) | UV editor shelf button does not open window | bug | UV Editor shelf button opens the UV Editor window. | Fixed in 0.15.0. |
| [441](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/441) | Shelf Editor Command Type: Python shows commands/code from wrong shelf button. | bug | Shelf Editor shows the selected button's own command. | Fixed in 0.21.0. |

</details>

<details><summary><b>transform/manipulator</b> (18)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [98](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/98) | Blender tooltip 'Move selected items' on the Move manipulator | parity | Manipulators show no tooltips. | Closed; gizmo tooltip suppressed. |
| [139](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/139) | can't move using the snap feature | bug | Grid and point snapping work while moving. | Fixed in 0.5.0; Step Snap keeps its own state per tool. |
| [153](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/153) | Step Snap per tool (Move / Rotate / Scale keep their own Relative / Absolute) | parity | Move, Rotate and Scale each keep their own Step Snap mode. | Fixed in 0.6.0; per-tool mode applied when a transform starts. |
| [175](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/175) | Smart Extrude / Smart Duplicate: real Shift+drag on the manipulator does nothing (Blender 5.2.3) | bug | Shift+drag on the move manipulator extrudes components or duplicates objects. | Fixed for next release (0.6.0) by allowing Shift on gizmo_tweak. |
| [183](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/183) | Shift + dragging move icon command does not clone an object. | bug | Shift+drag the move manipulator duplicates objects or extrudes faces, edges, vertices. | Fixed in 0.6.0 (#175); vertex extrude added in 0.6.2. |
| [200](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/200) | Scale gizmo bad behavior | parity | Scale manipulator centre drag scales at a steady rate left/right, not by distance to pivot. | Fixed in 0.7.0 with Maya-style scale drag. |
| [215](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/215) | Holding [ctrl] before using move manipulator axis | parity | Ctrl+drag on a move axis handle moves in the perpendicular plane. | Maya default kept; optional snap preference added in 0.20.0. |
| [265](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/265) | smart extrude inconsistent | bug | Shift+drag on the manipulator always extrudes or duplicates. | Fixed next version (after 0.8.0). |
| [280](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/280) | Transform Constraints | feature | Move tool Transform Constraint Edge/Surface slides components. | 0.10.0 adds Edge, Surface, Along Normals. |
| [318](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/318) | Ctr+T hotkey Universal Manipulator | feature | Ctrl+T opens the Universal Manipulator: bounding box with scale corners, rotate arrows and typed lengths. | Object mode in 0.12.0; component mode added in 0.13.0 (beyond Maya). |
| [383](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/383) | Holding Ctrl while click dragging tool/gizmo/manipulator/handles should manipulate all the other axis | parity | Ctrl+drag on a manipulator axis moves/scales on the other two axes. | Fixed in 0.20.0; old snap behaviour kept as a preference. |
| [391](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/391) | Activate "Slide Tool" when using "Move Tool" | parity | Ctrl+Shift+drag on a Move handle slides components along edges and shows a slide label. | Fixed in 0.20.0 with slide label. |
| [394](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/394) | Move in the direction of Normal when using "Move Tool" | parity | Ctrl+MMB drag with the Move tool moves components along normals. | Fixed in 0.20.0. |
| [410](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/410) | Move tool slide label while dragging | parity | Slide cursor stays during the whole slide drag. | Fixed in 0.20.0. |
| [419](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/419) | No sliding vertices | parity | Ctrl+Shift+drag on the Move manipulator slides vertices along edges. | Already added in 0.20.0 via #391. |
| [428](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/428) | no sliding works when use shortcut | question | Ctrl+Shift+drag with Move tool slides components along edges. | Works in 0.20.0+; user likely on old version. |
| [429](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/429) | Ctrl+Shift+drag on the Rotate / Scale manipulator does not slide components | parity | Ctrl+Shift+drag on Rotate/Scale manipulator slides components along edges. | Fixed in 0.21.0. |
| [430](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/430) | Ctrl+middle-drag does nothing special with the Rotate / Scale tools | parity | Ctrl+middle-drag with Rotate/Scale works in component local space. | Fixed in 0.20.1. |

</details>

<details><summary><b>units/scale/axis</b> (4)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [95](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/95) | Deform > Lattice: ffd1Lattice Scale shows 0.02 in the cm scene (Maya 2) | bug | Lattice on a radius-1 sphere shows Scale 2 2 2. | Closed; lattice carries the Maya unit factor. |
| [416](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/416) | FBX Import (Maya Units and Axes) breaks the rest pose of 10 joints on a Mixamo character: joint heads rotated +90° about X, compensated by a garbage pose | bug | FBX import gives a rest pose equal to the bind pose with zero pose channels. | Fixed in 0.20.1, plus a small joint-orient precision fix. |
| [443](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/443) | Some option windows read X / Y / Z as Y-up axes, unlike the Channel Box | parity | Option window X/Y/Z values match the axes the Channel Box shows. | Fixed in 0.21.0; old saved option values keep old meaning. |
| [453](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/453) | Aim vector / Up vector and Motion Path Front / Up axis still read an object's axes the Y-up way | parity | Aim/Up vectors and motion path axes are the object's own axes as shown in Channel Box. | Fixed in 0.21.0. |

</details>

<details><summary><b>uv</b> (50)</summary>

| # | Issue | Kind | Real Maya | Note |
|---|---|---|---|---|
| [13](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/13) | UV Editor: checker toggle can be turned on but not off again | bug | UV Editor checker toggle turns the checker display on and off. | Closed without a comment; presumed fixed. |
| [113](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/113) | UV Editor depth 2 | feature | UV Editor has Auto Seams, Create Shell, Split, Cycle UVs, UV statistics. | Closed as roadmap work merged. |
| [150](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/150) | UV Automatic layout and history like Maya | parity | UV Automatic packs like Maya and leaves a polyAutoProj node in INPUTS. | Fixed in 0.6.0. |
| [170](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/170) | Blender 5.2.2 | bug |  | Fixed in 0.6.0; UV overlays moved to numpy; Quad Draw corner-drag split to #180. |
| [172](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/172) | UV editor lag, crash when moving a UV shell, UV shell selection in the 3D viewport | bug | Maya lets you select UV shells directly in the 3D viewport. | Fixed in 0.6.0: numpy overlays and UV Shell selection mode (Alt+F12). |
| [245](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/245) | UV Editor selection freezes when switching from face to UV shell mode | bug | Switching to UV shell mode shows the selected shells in the UV Editor. | Fixed next version. |
| [246](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/246) | [Feature Request] Color faces with flipped UVs (blue/red) | feature | UV Editor shaded mode colours front faces blue and flipped faces red. | Added next version. |
| [264](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/264) | The UV interaction features aren't quite like Maya yet. Are there any plans to make it more like Maya? I have some tools I've developed myself that could help get things started. | parity | Maya UV Editor has pre-selection highlight, UV edge/face selection separate from mesh, Maya UV manipulators. | 0.10.0 adds UV preselect, separate UV component selection, loops/rings, Maya-style handles. |
| [298](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/298) | Pie menu difference in UV window | parity | Shift+RMB in the UV Editor opens a component-aware UV marking menu (Unfold, Layout, Align...); cut edges highlight at once. | Fixed in 0.11.0 with a Maya-style UV marking menu and instant cut border display. |
| [354](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/354) | UV Editor issues | bug | Unfold is fast; Sew/Merge use the viewport selection. | Fixed in 0.15.0. |
| [361](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/361) | UV Editor edge selection | bug | Selected UV border edges are highlighted like other edges. | Fixed in 0.16.0. |
| [392](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/392) | UV Camera-based does not work | bug | Camera-based UV maps the selected object from the current view. | Fixed in 0.20.0. |
| [393](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/393) | "Straighten Shell" in "UV Toolkit" does not work | bug | Straighten Shell straightens the selected UV edge loop and unfolds the shell around it. | Fixed in 0.20.0. |
| [404](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/404) | UV Unfold / Layout lose the mesh and UV selection | bug | Unfold and Layout keep the mesh and UV selection. | Fixed in 0.20.0. |
| [413](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/413) | Straighten Shell: shell width with many rows differs from Maya | parity | Straightened ribbon keeps close to its old width. | Fixed in 0.20.0. |
| [434](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/434) | UV > 3D Grab UV Tool raises a Python traceback when picked from the 3D View | bug |  | Fixed in 0.21.0. |
| [439](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/439) | Planar UV Projection Z and Y Are Swapped | bug | Planar projection X/Y/Z follow scene axes. | Fixed in 0.21.0. |
| [440](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/440) | Planar Projected Uvs are not at the center of the 0to1 UV Space | parity | Planar projected UVs land centred in the 0-1 tile. | Fixed in 0.21.0. |
| [442](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/442) | UV > Cylindrical and Spherical depend on the view angle and don't fit the tile | parity | Cylindrical/Spherical projection centre on selection around up axis, independent of view, fit 0-1. | Fixed in 0.21.0. |
| [483](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/483) | Sew UV Edges moves the whole shell | parity | Sew UV Edges leaves shells in place; UVs meet half-way. | Fixed in 0.21.0. |
| [484](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/484) | Move and Sew does nothing on a border inside one shell | parity | Move and Sew on a border inside one shell sews it. | Fixed in 0.21.0. |
| [485](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/485) | Unfold closes a cut inside a UV shell | parity | Unfold keeps existing UV cuts open. | Fixed in 0.21.0. |
| [486](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/486) | Layout turns shells and keeps uneven texel density | parity | Layout keeps shell orientation and normalises texel density before packing. | Fixed in 0.21.0. |
| [487](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/487) | UV > Planar ignores the object's rotation, and the menu item projects differently from the option window | parity | Planar projects along scene axes fitting the scene bounding box; menu matches option defaults. | Fixed in 0.21.0. |
| [494](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/494) | Improvements to UV Editor | feature | UV Toolkit has Move/Rotate/Scale, pivot, snap grid and icon buttons. | Added in 0.22.0; Unfold options and Optimize detail split to #504/#521. |
| [497](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/497) | UV Editor: Unfold and Layout have no option window | parity | Unfold and Layout have option windows. | Added in 0.22.0. |
| [498](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/498) | UV Editor: Optimize gives Blender's Minimize Stretch result instead of Maya's Optimize | parity | Optimize evens UV distortion with Maya's algorithm and has options. | Fixed in 0.22.0; one-iteration difference tracked in #521. |
| [499](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/499) | UV Editor: Ctrl+right-click opens no selection conversion marking menu | parity | Ctrl+right-click in UV Editor opens selection conversion marking menu. | Fixed in 0.22.0. |
| [500](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/500) | UV Editor: Tools > Unfold, Optimize, Cut, Sew, Pin and the other UV brushes are not brush tools | parity | Unfold/Optimize/Cut/Sew/Pin etc. are brush tools with size and strength. | Fixed in 0.22.0. |
| [501](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/501) | UV Editor: Ctrl+Shift+right-click opens no tool options marking menu | parity | Ctrl+Shift+right-click in UV Editor opens tool options marking menu. | Fixed in 0.22.0. |
| [502](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/502) | UV Editor: most Cut/Sew and Modify option boxes open no window | parity | Cut/Sew and Modify items have option windows. | Fixed in 0.22.0. |
| [503](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/503) | UV Editor: Stitch Together runs Blender's interactive Stitch and ignores its order option | parity | Stitch Together stitches at once using its Order option. | Fixed in 0.22.0. |
| [505](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/505) | UV Editor: Layout cannot spread shells over several UDIM tiles (Shell Distribution, Tiles U / V) | parity | Layout can distribute shells over UDIM tiles. | Fixed in 0.22.0. |
| [506](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/506) | UV Editor: Flip options Coordinate and Cut UV perimeter are missing | parity | Flip uses Coordinate and Cut UV perimeter options. | Fixed in 0.22.0. |
| [507](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/507) | UV Editor: Select > Convert Selection > To Vertices / Edges / Faces / UVs only switch the component type | parity | Convert Selection items convert the selection and switch component type. | Fixed in 0.22.0. |
| [509](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/509) | UV Toolkit Transform: value presets, Step Snap rows, Retain Component Spacing and Distribute | parity | UV Toolkit Transform has presets, Step Snap, Retain Component Spacing, Distribute. | Added in 0.22.0. |
| [510](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/510) | UV Editor: Optimize should keep one UV of a free shell in place like Maya | parity | Optimize keeps one UV of a free shell fixed. | Fixed in 0.22.0. |
| [511](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/511) | UV Editor: Optimize option window has no Legacy (relax) method | parity | Optimize has a Legacy (relax) method. | Added in 0.22.0. |
| [512](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/512) | UV Editor brush tools: middle-mouse drag does not change brush size / strength | parity | Middle-mouse drag changes brush size and strength. | Fixed in 0.22.0. |
| [513](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/513) | UV Editor Cut / Sew tools: Steady Stroke, Cut Open Ratio and Display All Shell Borders are missing | parity | Cut/Sew tools have Steady Stroke, Cut Open Ratio, Display All Shell Borders. | Added in 0.22.0. |
| [514](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/514) | UV Editor Pin tool: Smooth paint method and Shift smoothing are missing | parity | Pin tool has Smooth paint method and Shift smoothing. | Added in 0.22.0. |
| [515](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/515) | UV Editor Lattice tool: Falloff, bounding rectangle, move manipulator and snap settings are missing | parity | UV Lattice tool has Falloff, bounding rectangle, move manipulator, snap. | Added in 0.22.0. |
| [517](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/517) | UV Editor: Tools > Grab and Pinch are Blender's UV sculpt brushes, not Maya's UV brushes | parity | Grab and Pinch are Maya UV brush tools. | Fixed in 0.22.0. |
| [518](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/518) | UV Editor Smudge tool: the Middle mouse initiates option is missing | parity | Smudge has 'Middle mouse initiates' option. | Added in 0.22.0. |
| [519](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/519) | UV brush marking menu: Falloff Type (Surface / Volume) does nothing | parity | Falloff Type Surface/Volume sets brush reach. | Fixed in 0.22.0 for Pin and Smear brushes. |
| [520](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/520) | UV Toolkit: Flip U / Flip V buttons and the Flip Along U / V marking menu items ignore the flip options | parity | Flip U/V buttons and marking items use flip options. | Fixed in 0.22.0. |
| [522](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/522) | UV Editor: Layout Distribute over several tiles splits shells of different sizes differently from Maya | parity | Layout distribute splits differently-sized shells across tiles like Maya. | Fixed in 0.22.0. |
| [523](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/523) | UV Editor: Stitch Together on a mirrored shell lines the edge up differently from Maya | parity | Stitch Together folds a mirrored shell correctly. | Fixed in 0.22.0. |
| [526](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/526) | UVs not properly split after unitize | parity | Unitize makes every face its own shell on 0-1. | Fixed in 0.22.0; Create new UV Set still greyed. |
| [527](https://github.com/5hyuns/maya-workflow-kit-for-blender/issues/527) | UV Editor Orange Selection Highlight is wrong when clicking on faces in 3D viewport | bug | Only picked faces' UV edges highlight. | Fixed in 0.22.0. |

</details>
