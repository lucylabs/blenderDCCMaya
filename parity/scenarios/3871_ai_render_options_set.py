"""Render Settings > Arnold Renderer values: AA / diffuse / specular / transmission / SSS / volume samples, ray depths, adaptive sampling, motion blur, texture options, lock sampling pattern; currentRenderer arnold."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.core

mtoa.core.createOptions()
cmds.setAttr("defaultRenderGlobals.currentRenderer", "arnold", type="string")
o = "defaultArnoldRenderOptions"
vals = {"AASamples": 5, "GIDiffuseSamples": 3, "GISpecularSamples": 3, "GITransmissionSamples": 4,
        "GISssSamples": 3, "GIVolumeSamples": 1, "GITotalDepth": 12, "GIDiffuseDepth": 2, "GISpecularDepth": 2,
        "GITransmissionDepth": 10, "GIVolumeDepth": 1, "autoTransparencyDepth": 15, "enableAdaptiveSampling": True,
        "AASamplesMax": 12, "AAAdaptiveThreshold": 0.02, "lock_sampling_noise": True, "indirectSpecularBlur": 0.5,
        "motion_blur_enable": True, "motion_frames": 0.75, "range_type": 1, "textureMaxMemoryMB": 4096.0,
        "autotx": False, "use_existing_tiled_textures": False, "renderDevice": 0, "threads_autodetect": False,
        "threads": 8, "bucketScanning": 2, "bucketSize": 32, "ignoreTextures": True, "ignoreDisplacement": True,
        "ignoreMotionBlur": True, "abortOnError": False, "log_verbosity": 2, "AASampleClamp": 10.0,
        "use_sample_clamp": True, "use_sample_clamp_AOVs": True}
for a, v in vals.items():
    cmds.setAttr(o + "." + a, v)
out_values = {a: cmds.getAttr(o + "." + a) for a in vals}
out_renderer = cmds.getAttr("defaultRenderGlobals.currentRenderer")
