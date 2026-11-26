//Maya ASCII 2027ff03 scene
//Name: 3554_ma_deformer_stack.ma
//Last modified: Thu, Nov 26, 2026 10:07:24 PM
//Codeset: UTF-8
requires maya "2027ff03";
currentUnit -l centimeter -a degree -t film;
fileInfo "application" "maya";
fileInfo "product" "Maya 2027";
fileInfo "version" "2027";
fileInfo "cutIdentifier" "202611131425-e0ccee1081";
fileInfo "osv" "Linux 6.14.0-37-generic #37~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Thu Nov 20 10:25:38 UTC 2 x86_64";
fileInfo "UUID" "52BD0C80-0021-34DB-6B08-604400000252";
createNode transform -s -n "persp";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000238";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 28 21 28 ;
	setAttr ".r" -type "double3" -27.938352729602379 44.999999999999972 -5.172681101354183e-14 ;
createNode camera -s -n "perspShape" -p "persp";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000239";
	setAttr -k off ".v" no;
	setAttr ".fl" 34.999999999999993;
	setAttr ".coi" 44.82186966202994;
	setAttr ".imn" -type "string" "persp";
	setAttr ".den" -type "string" "persp_depth";
	setAttr ".man" -type "string" "persp_mask";
	setAttr ".hc" -type "string" "viewSet -p %camera";
createNode transform -s -n "top";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000023A";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 0 1000.1 0 ;
	setAttr ".r" -type "double3" -89.999999999999986 0 0 ;
createNode camera -s -n "topShape" -p "top";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000023B";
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
	rename -uid "52BD0C80-0021-34DB-6B08-60440000023C";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 0 0 1000.1 ;
createNode camera -s -n "frontShape" -p "front";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000023D";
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
	rename -uid "52BD0C80-0021-34DB-6B08-60440000023E";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 1000.1 0 0 ;
	setAttr ".r" -type "double3" 0 89.999999999999986 0 ;
createNode camera -s -n "sideShape" -p "side";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000023F";
	setAttr -k off ".v" no;
	setAttr ".rnd" no;
	setAttr ".coi" 1000.1;
	setAttr ".ow" 30;
	setAttr ".imn" -type "string" "side";
	setAttr ".den" -type "string" "side_depth";
	setAttr ".man" -type "string" "side_mask";
	setAttr ".hc" -type "string" "viewSet -s %camera";
	setAttr ".o" yes;
createNode transform -n "body";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000249";
	setAttr -l on ".tx";
	setAttr -l on ".ty";
	setAttr -l on ".tz";
	setAttr -l on ".rx";
	setAttr -l on ".ry";
	setAttr -l on ".rz";
	setAttr -l on ".sx";
	setAttr -l on ".sy";
	setAttr -l on ".sz";
createNode mesh -n "bodyShape" -p "body";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000248";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr ".cuvs" -type "string" "map1";
	setAttr ".dcc" -type "string" "Diffuse";
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".ndt" 0;
	setAttr ".vcs" 2;
createNode mesh -n "bodyShapeOrig" -p "body";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000024F";
	setAttr -k off ".v";
	setAttr ".io" yes;
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr ".cuvs" -type "string" "map1";
	setAttr ".dcc" -type "string" "Diffuse";
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".ndt" 0;
createNode joint -n "j1";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000024C";
	addAttr -ci true -sn "liw" -ln "lockInfluenceWeights" -min 0 -max 1 -at "bool";
	setAttr ".t" -type "double3" 0 -1 0 ;
	setAttr ".mnrl" -type "double3" -360 -360 -360 ;
	setAttr ".mxrl" -type "double3" 360 360 360 ;
	setAttr ".bps" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 -1 0 1;
createNode joint -n "j2" -p "j1";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000024D";
	addAttr -ci true -sn "liw" -ln "lockInfluenceWeights" -min 0 -max 1 -at "bool";
	setAttr ".t" -type "double3" 0 2 0 ;
	setAttr ".r" -type "double3" 0 0 29.999999999999996 ;
	setAttr ".mnrl" -type "double3" -360 -360 -360 ;
	setAttr ".mxrl" -type "double3" 360 360 360 ;
	setAttr ".bps" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 1 0 1;
createNode lightLinker -s -n "lightLinker1";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000240";
	setAttr -s 2 ".lnk";
	setAttr -s 2 ".slnk";
createNode displayLayerManager -n "layerManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000241";
createNode displayLayer -n "defaultLayer";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000242";
	setAttr ".ufem" -type "stringArray" 0  ;
createNode renderLayerManager -n "renderLayerManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000243";
createNode renderLayer -n "defaultRenderLayer";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000244";
	setAttr ".g" yes;
createNode shapeEditorManager -n "shapeEditorManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000245";
	setAttr ".bsdt[0].bscd" -type "Int32Array" 1 0 ;
createNode poseInterpolatorManager -n "poseInterpolatorManager";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000246";
createNode polyCube -n "polyCube1";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000247";
	setAttr ".sw" 2;
	setAttr ".sh" 2;
	setAttr ".sd" 2;
createNode blendShape -n "bs";
	rename -uid "52BD0C80-0021-34DB-6B08-60440000024E";
	addAttr -ci true -h true -sn "aal" -ln "attributeAliasList" -dt "attributeAlias";
	setAttr ".w[0]"  0.5;
	setAttr ".it[0].itg[0].iti[6000].ipt" -type "pointArray" 6 0 0.5 0
		 1 0 0.5 0 1 0 0.5 0 1 0 0.5 0
		 1 0 0.5 0 1 0 0.5 0 1 ;
	setAttr ".it[0].itg[0].iti[6000].ict" -type "componentList" 1 "vtx[0:5]";
	setAttr ".mlid" 0;
	setAttr ".mlpr" 0;
	setAttr ".pndr[0]"  0;
	setAttr ".tgdt[0].cid" -type "Int32Array" 1 0 ;
	setAttr ".aal" -type "attributeAlias" 2 "tgt" "weight[0]" ;
createNode skinCluster -n "sk";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000250";
	setAttr -s 26 ".wl";
	setAttr ".wl[0:25].w"
		2 0 0.9444926279271465 1 0.055507372072853445
		2 0 0.98133022170361728 1 0.018669778296382736
		2 0 0.9444926279271465 1 0.055507372072853445
		2 0 0.81869688385269113 1 0.18130311614730885
		2 0 0.91351351351351351 1 0.086486486486486505
		2 0 0.81869688385269113 1 0.18130311614730885
		2 0 0.69230769230769218 1 0.30769230769230782
		2 0 0.8 1 0.1999999999999999
		2 0 0.69230769230769218 1 0.30769230769230782
		2 0 0.8 1 0.1999999999999999
		1 0 1
		2 0 0.8 1 0.1999999999999999
		2 0 0.69230769230769218 1 0.30769230769230782
		2 0 0.8 1 0.1999999999999999
		2 0 0.69230769230769218 1 0.30769230769230782
		2 0 0.89999999999999991 1 0.10000000000000006
		2 0 0.96153846153846156 1 0.038461538461538443
		2 0 0.89999999999999991 1 0.10000000000000006
		2 0 0.96800000000000008 1 0.032000000000000021
		2 0 0.99009900990099009 1 0.0099009900990098959
		2 0 0.96800000000000008 1 0.032000000000000021
		2 0 0.99009900990099009 1 0.0099009900990098959
		1 0 1
		2 0 0.99009900990099009 1 0.0099009900990098959
		2 0 0.96153846153846156 1 0.038461538461538443
		2 0 0.96153846153846156 1 0.038461538461538443;
	setAttr -s 2 ".pm";
	setAttr ".pm[0]" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 1 0 1;
	setAttr ".pm[1]" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 -1 0 1;
	setAttr ".gm" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 0 0 1;
	setAttr -s 2 ".ma";
	setAttr -s 2 ".dpf[0:1]"  4 4;
	setAttr -s 2 ".lw";
	setAttr -s 2 ".lw";
	setAttr ".bm" 1;
	setAttr ".ucm" yes;
	setAttr -s 2 ".ifcl";
	setAttr -s 2 ".ifcl";
createNode dagPose -n "bindPose1";
	rename -uid "52BD0C80-0021-34DB-6B08-604400000251";
	setAttr -s 2 ".wm";
	setAttr -s 2 ".xm";
	setAttr ".xm[0]" -type "matrix" "xform" 1 1 1 0 0 0 0 0
		 -1 0 0 0 0 0 0 0 0 0 0 0
		 0 0 0 0 0 0 0 0 1 0 0 0 1 1
		 1 1 yes;
	setAttr ".xm[1]" -type "matrix" "xform" 1 1 1 0 0 0 0 0
		 2 0 0 0 0 0 0 0 0 0 0 0
		 0 0 0 0 0 0 0 0 1 0 0 0 1 1
		 1 1 yes;
	setAttr -s 2 ".m";
	setAttr -s 2 ".p";
	setAttr ".bp" yes;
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
connectAttr "sk.og[0]" "bodyShape.i";
connectAttr "polyCube1.out" "bodyShapeOrig.i";
connectAttr "j1.s" "j2.is";
relationship "link" ":lightLinker1" ":initialShadingGroup.message" ":defaultLightSet.message";
relationship "link" ":lightLinker1" ":initialParticleSE.message" ":defaultLightSet.message";
relationship "shadowLink" ":lightLinker1" ":initialShadingGroup.message" ":defaultLightSet.message";
relationship "shadowLink" ":lightLinker1" ":initialParticleSE.message" ":defaultLightSet.message";
connectAttr "layerManager.dli[0]" "defaultLayer.id";
connectAttr "renderLayerManager.rlmi[0]" "defaultRenderLayer.rlid";
connectAttr "bs.mlpr" "shapeEditorManager.bspr[0]";
connectAttr "bodyShapeOrig.w" "bs.ip[0].ig";
connectAttr "bodyShapeOrig.o" "bs.orggeom[0]";
connectAttr "shapeEditorManager.obsv[0]" "bs.tgdt[0].dpvs";
connectAttr "bs.og[0]" "sk.ip[0].ig";
connectAttr "bodyShapeOrig.o" "sk.orggeom[0]";
connectAttr "bindPose1.msg" "sk.bp";
connectAttr "j1.wm" "sk.ma[0]";
connectAttr "j2.wm" "sk.ma[1]";
connectAttr "j1.liw" "sk.lw[0]";
connectAttr "j2.liw" "sk.lw[1]";
connectAttr "j1.obcc" "sk.ifcl[0]";
connectAttr "j2.obcc" "sk.ifcl[1]";
connectAttr "j1.msg" "bindPose1.m[0]";
connectAttr "j2.msg" "bindPose1.m[1]";
connectAttr "bindPose1.w" "bindPose1.p[0]";
connectAttr "bindPose1.m[0]" "bindPose1.p[1]";
connectAttr "j1.bps" "bindPose1.wm[0]";
connectAttr "j2.bps" "bindPose1.wm[1]";
connectAttr "defaultRenderLayer.msg" ":defaultRenderingList1.r" -na;
connectAttr "bodyShape.iog" ":initialShadingGroup.dsm" -na;
// End of 3554_ma_deformer_stack.ma
