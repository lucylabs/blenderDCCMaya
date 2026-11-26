# Maya parity report

Generated 2026-11-24T21:24:49. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T15:57:11).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 313_io_camera | PASS | 0 |  |  |
| 313_io_camera@fbx | PASS | 0 |  |  |
| 313_io_camera@abc | PASS | 0 |  |  |
| 313_io_camera@re-fbx | PASS | 0 |  |  |
| 320_io_animated_camera | PASS | 0 |  |  |
| 320_io_animated_camera@fbx | PASS | 0 |  |  |
| 320_io_animated_camera@abc | PASS | 0 |  |  |
| 320_io_animated_camera@re-fbx | PASS | 0 |  |  |

## Details

### 313_io_camera: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


### 313_io_camera@fbx: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


- note: file interop row: not compared: history, outputs, selection

### 313_io_camera@abc: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


- note: file interop row: not compared: anim, history, outputs, selection

### 313_io_camera@re-fbx: PASS

File interop: a camera (focal length 50, near 0.5, far 5000) moved and aimed (rotate -20, 30, 0).


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own FBX round trip (format limits, not counted): cameraShape1.orthographicWidth: Maya 10, ours 30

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

### 320_io_animated_camera@re-fbx: PASS

File interop: a camera keyed along X with its focal length keyed 35 -> 85.


- note: Maya File > Import of the kit's fbx export; scene built by the kit's shim run of the scenario
- note: camera1.translateX tangents: Maya auto/auto, ours auto/auto
- note: animation only in ours (file keys every channel): camera1.translateY, camera1.translateZ, camera1.scaleX, camera1.scaleY, camera1.scaleZ, camera1.rotateX, camera1.rotateY, camera1.rotateZ
- note: file interop row: not compared: history, outputs, selection
- note: 1 difference(s) also in Maya's own FBX round trip (format limits, not counted): cameraShape1.orthographicWidth: Maya 10, ours 30
