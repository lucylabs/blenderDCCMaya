"""Graph Editor > Curves > Smooth Filter (Butterworth) (filterCurve -filter butterworth) on 20 noisy keys."""
PARITY = {'limit': "Maya's Butterworth end handling / internal resampling is not identified: the kit's forward-backward 4th-order filter matches the dense-key cases (p17), but at samplingRate = fps none of odd / even reflection, linear or hold pads, 0.1-grid resampling, cutoff scans or a least-squares pad deconvolution reproduce Maya (probes a33-a43, a53-a55, a57, a60, a61: the deconvolved pads are unbounded noise, not a padding rule); differences up to 0.024 near the ends", 'tol': {'out': 0.001}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Smooth Filter (Butterworth)']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
vals = [0, 0.4, 1.1, 1.3, 2.2, 2.0, 3.1, 3.4, 4.6, 4.2, 5.0, 5.3, 6.4, 6.1, 7.0, 7.6, 8.2, 8.0, 9.1, 9.5]
for i, v in enumerate(vals):
    cmds.setKeyframe(c, attribute="translateX", t=i + 1, v=v)
cmds.filterCurve(c + ".translateX", filter="butterworth")
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
