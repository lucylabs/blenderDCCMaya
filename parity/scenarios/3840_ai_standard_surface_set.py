"""aiStandardSurface: setAttr of every parameter group (base, specular, transmission, subsurface, coat, sheen, emission, thin film, geometry / opacity, AOV ids), read back with getAttr."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

n = cmds.shadingNode("aiStandardSurface", asShader=True)
vals = {"base": 0.6, "baseColor": (0.2, 0.4, 0.6), "diffuseRoughness": 0.3, "metalness": 0.9, "specular": 0.7,
        "specularColor": (1.0, 0.9, 0.8), "specularRoughness": 0.45, "specularIOR": 1.33, "specularAnisotropy": 0.5,
        "specularRotation": 0.25, "transmission": 0.4, "transmissionColor": (0.9, 1.0, 0.9),
        "transmissionDepth": 2.0, "transmissionScatter": (0.1, 0.2, 0.3), "transmissionScatterAnisotropy": -0.2,
        "transmissionDispersion": 20.0, "transmissionExtraRoughness": 0.1, "subsurface": 0.5,
        "subsurfaceColor": (1.0, 0.5, 0.4), "subsurfaceRadius": (1.0, 0.35, 0.2), "subsurfaceScale": 0.25,
        "subsurfaceAnisotropy": 0.3, "subsurfaceType": 2, "sheen": 0.3, "sheenColor": (0.8, 0.8, 1.0),
        "sheenRoughness": 0.6, "thinWalled": True, "coat": 1.0, "coatColor": (0.9, 0.9, 0.7), "coatRoughness": 0.05,
        "coatIOR": 1.6, "coatAnisotropy": 0.2, "coatRotation": 0.1, "coatAffectColor": 0.5,
        "coatAffectRoughness": 0.4, "thinFilmThickness": 350.0, "thinFilmIOR": 1.4, "emission": 0.8,
        "emissionColor": (1.0, 0.6, 0.2), "opacity": (0.5, 0.5, 0.5), "caustics": True,
        "internalReflections": False, "exitToBackground": True, "indirectDiffuse": 0.5, "indirectSpecular": 0.25,
        "dielectricPriority": 2, "transmitAovs": True, "aovId1": "id_one", "id1": (1.0, 0.0, 0.0),
        "aiEnableMatte": True, "aiMatteColor": (0.1, 0.2, 0.3, 0.4)}
for a, v in vals.items():
    if isinstance(v, str):
        cmds.setAttr(n + "." + a, v, type="string")
    elif isinstance(v, tuple):
        cmds.setAttr(n + "." + a, *v)
    else:
        cmds.setAttr(n + "." + a, v)
out_values = {a: cmds.getAttr(n + "." + a) for a in vals}
out_children = [cmds.getAttr(n + ".baseColorG"), cmds.getAttr(n + ".subsurfaceRadiusB"),
                cmds.getAttr(n + ".aiMatteColorA")]
cmds.setAttr(n + ".specularColorR", 0.25)
out_child_set = cmds.getAttr(n + ".specularColor")
