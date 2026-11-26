//Maya ASCII 2027ff03 scene
//Name: 3556_ma_nurbs_surfaces.ma
//Last modified: Thu, Nov 26, 2026 10:07:24 PM
//Codeset: UTF-8
requires maya "2027ff03";
currentUnit -l centimeter -a degree -t film;
fileInfo "application" "maya";
fileInfo "product" "Maya 2027";
fileInfo "version" "2027";
fileInfo "cutIdentifier" "202611131425-e0ccee1081";
fileInfo "osv" "Linux 6.14.0-37-generic #37~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Thu Nov 20 10:25:38 UTC 2 x86_64";
fileInfo "UUID" "52BD0C80-0021-34DB-6B08-604400000295";
createNode transform -s -n "persp";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000027A";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 28 21 28 ;
	setAttr ".r" -type "double3" -27.938352729602379 44.999999999999972 -5.172681101354183e-14 ;
createNode camera -s -n "perspShape" -p "persp";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000027B";
	setAttr -k off ".v" no;
	setAttr ".fl" 34.999999999999993;
	setAttr ".coi" 44.82186966202994;
	setAttr ".imn" -type "string" "persp";
	setAttr ".den" -type "string" "persp_depth";
	setAttr ".man" -type "string" "persp_mask";
	setAttr ".hc" -type "string" "viewSet -p %camera";
createNode transform -s -n "top";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000027C";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 0 1000.1 0 ;
	setAttr ".r" -type "double3" -89.999999999999986 0 0 ;
createNode camera -s -n "topShape" -p "top";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000027D";
	setAttr -k off ".v" no;
	setAttr ".rnd" no;
	setAttr ".coi" 1000.1;
	setAttr ".ow" 30;
	setAttr ".imn" -type "string" "top";
	setAttr ".den" -type "string" "top_depth";
	setAttr ".man" -type "string" "top_mask";
	setAttr ".hc" -type "string" "viewSet -t %camera";
	setAttr ".o" yes;
createNode transform -s -n "front";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000027E";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 0 0 1000.1 ;
createNode camera -s -n "frontShape" -p "front";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000027F";
	setAttr -k off ".v" no;
	setAttr ".rnd" no;
	setAttr ".coi" 1000.1;
	setAttr ".ow" 30;
	setAttr ".imn" -type "string" "front";
	setAttr ".den" -type "string" "front_depth";
	setAttr ".man" -type "string" "front_mask";
	setAttr ".hc" -type "string" "viewSet -f %camera";
	setAttr ".o" yes;
createNode transform -s -n "side";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000280";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 1000.1 0 0 ;
	setAttr ".r" -type "double3" 0 89.999999999999986 0 ;
createNode camera -s -n "sideShape" -p "side";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000281";
	setAttr -k off ".v" no;
	setAttr ".rnd" no;
	setAttr ".coi" 1000.1;
	setAttr ".ow" 30;
	setAttr ".imn" -type "string" "side";
	setAttr ".den" -type "string" "side_depth";
	setAttr ".man" -type "string" "side_mask";
	setAttr ".hc" -type "string" "viewSet -s %camera";
	setAttr ".o" yes;
createNode transform -n "np";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000028B";
createNode nurbsSurface -n "npShape" -p "np";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000028A";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".tw" yes;
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".dvu" 0;
	setAttr ".dvv" 0;
	setAttr ".cpr" 4;
	setAttr ".cps" 1;
	setAttr ".nufa" 4.5;
	setAttr ".nvfa" 4.5;
createNode transform -n "ns";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000028E";
	setAttr ".t" -type "double3" 4 0 0 ;
createNode nurbsSurface -n "nsShape" -p "ns";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000028D";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".tw" yes;
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".dvu" 0;
	setAttr ".dvv" 0;
	setAttr ".cpr" 4;
	setAttr ".cps" 1;
	setAttr ".nufa" 4.5;
	setAttr ".nvfa" 4.5;
createNode transform -n "npc";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000291";
	setAttr ".t" -type "double3" 0 3 0 ;
createNode nurbsSurface -n "npcShape" -p "npc";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000290";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".dvu" 0;
	setAttr ".dvv" 0;
	setAttr ".cpr" 4;
	setAttr ".cps" 1;
	setAttr ".cc" -type "nurbsSurface" 
		3 3 0 0 no 
		6 0 0 0 1 1 1
		7 0 0 0 0.5 1 1 1
		
		20
		-1 -6.123233995736766e-17 1
		-1 -4.0821559971578444e-17 0.66666666666666674
		-1 -3.3990776836172276e-33 5.5511151231257827e-17
		-1 4.0821559971578438e-17 -0.66666666666666663
		-1 6.123233995736766e-17 -1
		-0.33333333333333337 -6.123233995736766e-17 1
		-0.33333333333333337 -4.0821559971578444e-17 0.66666666666666674
		-0.33333333333333337 -3.3990776836172276e-33 5.5511151231257827e-17
		-0.33333333333333337 4.0821559971578438e-17 -0.66666666666666663
		-0.33333333333333337 6.123233995736766e-17 -1
		0.33333333333333326 -6.123233995736766e-17 1
		0.33333333333333326 -4.0821559971578444e-17 0.66666666666666674
		0.33333333333333326 -3.3990776836172276e-33 5.5511151231257827e-17
		0.33333333333333326 4.0821559971578438e-17 -0.66666666666666663
		0.33333333333333326 6.123233995736766e-17 -1
		1 -6.123233995736766e-17 1
		1 -4.0821559971578444e-17 0.66666666666666674
		1 -3.3990776836172276e-33 5.5511151231257827e-17
		1 4.0821559971578438e-17 -0.66666666666666663
		1 6.123233995736766e-17 -1
		
		;
	setAttr ".nufa" 4.5;
	setAttr ".nvfa" 4.5;
createNode transform -n "nsc";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000294";
	setAttr ".t" -type "double3" -4 0 0 ;
createNode nurbsSurface -n "nscShape" -p "nsc";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000293";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".dvu" 0;
	setAttr ".dvv" 0;
	setAttr ".cpr" 4;
	setAttr ".cps" 1;
	setAttr ".cc" -type "nurbsSurface" 
		3 3 0 2 no 
		7 0 0 0 1 2 2 2
		9 -2 -1 0 1 2 3 4 5 6
		
		35
		-1 2.7554552980815448e-16 3.0616169978683873e-17
		-1 2.7554552980815448e-16 3.0616169978683873e-17
		-1 2.7554552980815448e-16 3.0616169978683873e-17
		-1 2.7554552980815448e-16 3.0616169978683873e-17
		-1 2.7554552980815448e-16 3.0616169978683873e-17
		-1 2.7554552980815448e-16 3.0616169978683873e-17
		-1 2.7554552980815448e-16 3.0616169978683873e-17
		-0.99999999999999989 0.70710678118654768 1.247014573017395e-16
		-0.99999999999999989 4.8550707124276795e-17 -0.70710678118654779
		-0.99999999999999989 -0.70710678118654768 -1.5296058969544826e-16
		-0.99999999999999989 -1.2705533005846555e-16 0.70710678118654757
		-0.99999999999999989 0.70710678118654768 1.247014573017395e-16
		-0.99999999999999989 4.8550707124276795e-17 -0.70710678118654779
		-0.99999999999999989 -0.70710678118654768 -1.5296058969544826e-16
		2.0462178050273451e-16 2.2928932188134521 3.050847807330485e-16
		3.4502099756306282e-16 -1.4039921706032834e-16 -2.2928932188134521
		2.0462178050273453e-16 -2.2928932188134521 3.8996061098136221e-19
		6.422256344240624e-17 -1.1416306739302983e-16 2.2928932188134521
		2.0462178050273451e-16 2.2928932188134521 3.050847807330485e-16
		3.4502099756306282e-16 -1.4039921706032834e-16 -2.2928932188134521
		2.0462178050273453e-16 -2.2928932188134521 3.8996061098136221e-19
		1 0.70710678118654746 6.3469117344371793e-17
		1 -1.3514631274782616e-16 -0.70710678118654735
		1 -0.70710678118654746 1.5320111009139001e-16
		1 5.6641689813637415e-17 0.70710678118654757
		1 0.70710678118654746 6.3469117344371793e-17
		1 -1.3514631274782616e-16 -0.70710678118654735
		1 -0.70710678118654746 1.5320111009139001e-16
		1 -9.1848509936051484e-17 -3.0616169978683836e-17
		1 -9.1848509936051484e-17 -3.0616169978683836e-17
		1 -9.1848509936051484e-17 -3.0616169978683836e-17
		1 -9.1848509936051484e-17 -3.0616169978683836e-17
		1 -9.1848509936051484e-17 -3.0616169978683836e-17
		1 -9.1848509936051484e-17 -3.0616169978683836e-17
		1 -9.1848509936051484e-17 -3.0616169978683836e-17
		
		;
	setAttr ".nufa" 4.5;
	setAttr ".nvfa" 4.5;
createNode lightLinker -s -n "lightLinker1";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000282";
	setAttr -s 2 ".lnk";
	setAttr -s 2 ".slnk";
createNode displayLayerManager -n "layerManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000283";
createNode displayLayer -n "defaultLayer";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000284";
	setAttr ".ufem" -type "stringArray" 0  ;
createNode renderLayerManager -n "renderLayerManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000285";
createNode renderLayer -n "defaultRenderLayer";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000286";
	setAttr ".g" yes;
createNode shapeEditorManager -n "shapeEditorManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000287";
createNode poseInterpolatorManager -n "poseInterpolatorManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000288";
createNode makeNurbPlane -n "makeNurbPlane1";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000289";
	setAttr ".w" 2;
	setAttr ".lr" 1.5;
	setAttr ".u" 2;
	setAttr ".v" 3;
createNode makeNurbSphere -n "makeNurbSphere1";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000028C";
	setAttr ".r" 2;
	setAttr ".s" 6;
select -ne :time1;
	setAttr ".o" 1;
	setAttr ".unw" 1;
select -ne :hardwareRenderingGlobals;
	setAttr ".otfna" -type "stringArray" 22 "NURBS Curves" "NURBS Surfaces" "Polygons" "Subdiv Surface" "Particles" "Particle Instance" "Fluids" "Strokes" "Image Planes" "UI" "Lights" "Cameras" "Locators" "Joints" "IK Handles" "Deformers" "Motion Trails" "Components" "Hair Systems" "Follicles" "Misc. UI" "Ornaments"  ;
	setAttr ".otfva" -type "Int32Array" 22 0 1 1 1 1 1
		 1 1 1 0 0 0 0 0 0 0 0 0
		 0 0 0 0 ;
	setAttr ".fprt" yes;
	setAttr ".rtfm" 1;
select -ne :renderPartition;
	setAttr -s 2 ".st";
select -ne :renderGlobalsList1;
select -ne :defaultShaderList1;
	setAttr -s 6 ".s";
select -ne :postProcessList1;
	setAttr -s 2 ".p";
select -ne :defaultRenderingList1;
select -ne :standardSurface1;
	setAttr ".bc" -type "float3" 0.40000001 0.40000001 0.40000001 ;
	setAttr ".sr" 0.5;
select -ne :openPBR_shader1;
	setAttr ".bc" -type "float3" 0.40000001 0.40000001 0.40000001 ;
	setAttr ".sr" 0.5;
select -ne :initialShadingGroup;
	setAttr -s 4 ".dsm";
	setAttr ".ro" yes;
select -ne :initialParticleSE;
	setAttr ".ro" yes;
select -ne :defaultResolution;
	setAttr ".pa" 1;
select -ne :defaultColorMgtGlobals;
	setAttr ".cfe" yes;
	setAttr ".cfp" -type "string" "<MAYA_RESOURCES>/OCIO-configs/Maya2022-default/config.ocio";
	setAttr ".vtn" -type "string" "ACES 1.0 SDR-video (sRGB)";
	setAttr ".vn" -type "string" "ACES 1.0 SDR-video";
	setAttr ".dn" -type "string" "sRGB";
	setAttr ".wsn" -type "string" "ACEScg";
	setAttr ".otn" -type "string" "ACES 1.0 SDR-video (sRGB)";
	setAttr ".potn" -type "string" "ACES 1.0 SDR-video (sRGB)";
select -ne :hardwareRenderGlobals;
	setAttr ".ctrs" 256;
	setAttr ".btrs" 512;
connectAttr "makeNurbPlane1.os" "npShape.cr";
connectAttr "makeNurbSphere1.os" "nsShape.cr";
relationship "link" ":lightLinker1" ":initialShadingGroup.message" ":defaultLightSet.message";
relationship "link" ":lightLinker1" ":initialParticleSE.message" ":defaultLightSet.message";
relationship "shadowLink" ":lightLinker1" ":initialShadingGroup.message" ":defaultLightSet.message";
relationship "shadowLink" ":lightLinker1" ":initialParticleSE.message" ":defaultLightSet.message";
connectAttr "layerManager.dli[0]" "defaultLayer.id";
connectAttr "renderLayerManager.rlmi[0]" "defaultRenderLayer.rlid";
connectAttr "defaultRenderLayer.msg" ":defaultRenderingList1.r" -na;
connectAttr "npShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "nsShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "npcShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "nscShape.iog" ":initialShadingGroup.dsm" -na;
// End of 3556_ma_nurbs_surfaces.ma
