//Maya ASCII 2027ff03 scene
//Name: probe_scene.ma
//Last modified: Thu, Nov 26, 2026 05:43:25 PM
//Codeset: UTF-8
requires maya "2027ff03";
currentUnit -l centimeter -a degree -t film;
fileInfo "application" "maya";
fileInfo "product" "Maya 2027";
fileInfo "version" "2027";
fileInfo "cutIdentifier" "202611131425-e0ccee1081";
fileInfo "osv" "Linux 6.14.0-37-generic #37~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Thu Nov 20 10:25:38 UTC 2 x86_64";
fileInfo "UUID" "72D82C80-000D-093A-6B08-226500000243";
createNode transform -s -n "persp";
	rename -uid "72D82C80-000D-093A-6B08-226500000212";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 28 21 28 ;
	setAttr ".r" -type "double3" -27.938352729602379 44.999999999999972 -5.172681101354183e-14 ;
createNode camera -s -n "perspShape" -p "persp";
	rename -uid "72D82C80-000D-093A-6B08-226500000213";
	setAttr -k off ".v" no;
	setAttr ".fl" 34.999999999999993;
	setAttr ".coi" 44.82186966202994;
	setAttr ".imn" -type "string" "persp";
	setAttr ".den" -type "string" "persp_depth";
	setAttr ".man" -type "string" "persp_mask";
	setAttr ".hc" -type "string" "viewSet -p %camera";
createNode transform -s -n "top";
	rename -uid "72D82C80-000D-093A-6B08-226500000214";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 0 1000.1 0 ;
	setAttr ".r" -type "double3" -89.999999999999986 0 0 ;
createNode camera -s -n "topShape" -p "top";
	rename -uid "72D82C80-000D-093A-6B08-226500000215";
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
	rename -uid "72D82C80-000D-093A-6B08-226500000216";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 0 0 1000.1 ;
createNode camera -s -n "frontShape" -p "front";
	rename -uid "72D82C80-000D-093A-6B08-226500000217";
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
	rename -uid "72D82C80-000D-093A-6B08-226500000218";
	setAttr ".v" no;
	setAttr ".t" -type "double3" 1000.1 0 0 ;
	setAttr ".r" -type "double3" 0 89.999999999999986 0 ;
createNode camera -s -n "sideShape" -p "side";
	rename -uid "72D82C80-000D-093A-6B08-226500000219";
	setAttr -k off ".v" no;
	setAttr ".rnd" no;
	setAttr ".coi" 1000.1;
	setAttr ".ow" 30;
	setAttr ".imn" -type "string" "side";
	setAttr ".den" -type "string" "side_depth";
	setAttr ".man" -type "string" "side_mask";
	setAttr ".hc" -type "string" "viewSet -s %camera";
	setAttr ".o" yes;
createNode transform -n "flat";
	rename -uid "72D82C80-000D-093A-6B08-22650000022A";
createNode mesh -n "flatShape" -p "flat";
	rename -uid "72D82C80-000D-093A-6B08-226500000229";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr -s 5 ".gtag";
	setAttr ".gtag[0].gtagnm" -type "string" "back";
	setAttr ".gtag[0].gtagcmp" -type "componentList" 1 "e[10:11]";
	setAttr ".gtag[1].gtagnm" -type "string" "front";
	setAttr ".gtag[1].gtagcmp" -type "componentList" 2 "e[0]" "e[2]";
	setAttr ".gtag[2].gtagnm" -type "string" "left";
	setAttr ".gtag[2].gtagcmp" -type "componentList" 2 "e[1]" "e[6]";
	setAttr ".gtag[3].gtagnm" -type "string" "right";
	setAttr ".gtag[3].gtagcmp" -type "componentList" 2 "e[4]" "e[9]";
	setAttr ".gtag[4].gtagnm" -type "string" "rim";
	setAttr ".gtag[4].gtagcmp" -type "componentList" 4 "e[0:2]" "e[4]" "e[6]" "e[9:11]";
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr -s 9 ".uvst[0].uvsp[0:8]" -type "float2" 0 0 0.5 0 1 0 0 0.5
		 0.5 0.5 1 0.5 0 1 0.5 1 1 1;
	setAttr ".cuvs" -type "string" "map1";
	setAttr ".dcc" -type "string" "Diffuse";
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".pt[4]" -type "float3"  0.1 0.2 0;
	setAttr -s 9 ".vt[0:8]"  -0.5 -1.110223e-16 0.5 0 -1.110223e-16 0.5
		 0.5 -1.110223e-16 0.5 -0.5 0 0 0 0 0 0.5 0 0 -0.5 1.110223e-16 -0.5 0 1.110223e-16 -0.5
		 0.5 1.110223e-16 -0.5;
	setAttr -s 12 ".ed[0:11]"  0 1 0 0 3 0 1 2 0 1 4 1 2 5 0 3 4 1 3 6 0
		 4 5 1 4 7 1 5 8 0 6 7 0 7 8 0;
	setAttr -s 4 -ch 16 ".fc[0:3]" -type "polyFaces" 
		f 4 0 3 -6 -2
		mu 0 4 0 1 4 3
		f 4 2 4 -8 -4
		mu 0 4 1 2 5 4
		f 4 5 8 -11 -7
		mu 0 4 3 4 7 6
		f 4 7 9 -12 -9
		mu 0 4 4 5 8 7;
	setAttr ".cd" -type "dataPolyComponent" Index_Data Edge 0 ;
	setAttr ".cvd" -type "dataPolyComponent" Index_Data Vertex 0 ;
	setAttr ".pd[0]" -type "dataPolyComponent" Index_Data UV 0 ;
	setAttr ".hfd" -type "dataPolyComponent" Index_Data Face 0 ;
	setAttr ".ndt" 0;
createNode transform -n "grp";
	rename -uid "72D82C80-000D-093A-6B08-22650000022B";
	setAttr ".rp" -type "double3" 0.61177187950425038 0.96007126282039801 1.4431582536586938 ;
	setAttr ".sp" -type "double3" 0.61177187950425038 0.96007126282039801 1.4431582536586938 ;
createNode transform -n "box" -p "grp";
	rename -uid "72D82C80-000D-093A-6B08-226500000223";
	addAttr -ci true -k true -sn "myAttr" -ln "myAttr" -dv 3.5 -at "double";
	setAttr ".t" -type "double3" 0 2 3 ;
	setAttr ".r" -type "double3" 10 20 29.999999999999996 ;
createNode mesh -n "boxShape" -p "box";
	rename -uid "72D82C80-000D-093A-6B08-226500000222";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr ".cuvs" -type "string" "map1";
	setAttr ".dcc" -type "string" "Diffuse";
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".ndt" 0;
createNode mesh -n "boxShapeOrig" -p "box";
	rename -uid "72D82C80-000D-093A-6B08-22650000023C";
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
createNode transform -n "ball" -p "grp";
	rename -uid "72D82C80-000D-093A-6B08-226500000226";
createNode mesh -n "ballShape" -p "ball";
	rename -uid "72D82C80-000D-093A-6B08-226500000225";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr ".cuvs" -type "string" "map1";
	setAttr ".dcc" -type "string" "Diffuse";
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".pt[0]" -type "float3"  0 1 0;
	setAttr ".ndt" 0;
createNode transform -n "boxT" -p "grp";
	rename -uid "72D82C80-000D-093A-6B08-226500000239";
	setAttr ".t" -type "double3" 1 2 3 ;
	setAttr ".r" -type "double3" 10 20 29.999999999999996 ;
createNode mesh -n "boxTShape" -p "boxT";
	rename -uid "72D82C80-000D-093A-6B08-22650000023A";
	setAttr -k off ".v";
	setAttr ".vir" yes;
	setAttr ".vif" yes;
	setAttr -s 6 ".gtag";
	setAttr ".gtag[0].gtagnm" -type "string" "back";
	setAttr ".gtag[0].gtagcmp" -type "componentList" 1 "f[2]";
	setAttr ".gtag[1].gtagnm" -type "string" "bottom";
	setAttr ".gtag[1].gtagcmp" -type "componentList" 1 "f[3]";
	setAttr ".gtag[2].gtagnm" -type "string" "front";
	setAttr ".gtag[2].gtagcmp" -type "componentList" 1 "f[0]";
	setAttr ".gtag[3].gtagnm" -type "string" "left";
	setAttr ".gtag[3].gtagcmp" -type "componentList" 1 "f[5]";
	setAttr ".gtag[4].gtagnm" -type "string" "right";
	setAttr ".gtag[4].gtagcmp" -type "componentList" 1 "f[4]";
	setAttr ".gtag[5].gtagnm" -type "string" "top";
	setAttr ".gtag[5].gtagcmp" -type "componentList" 1 "f[1]";
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr -s 14 ".uvst[0].uvsp[0:13]" -type "float2" 0.33000001 0 0.66333336
		 0 0.33000001 0.25 0.66333336 0.25 0.33000001 0.5 0.66333336 0.5 0.33000001 0.75 0.66333336
		 0.75 0.33000001 1 0.66333336 1 1 0 1 0.25 0 0 0 0.25;
	setAttr ".cuvs" -type "string" "map1";
	setAttr ".dcc" -type "string" "Diffuse";
	setAttr ".covm[0]"  0 1 1;
	setAttr ".cdvm[0]"  0 1 1;
	setAttr ".pt[2]" -type "float3"  0.46984631 0.88256413 0.018028311;
	setAttr -s 8 ".vt[0:7]"  -1 -0.5 0.5 1 -0.5 0.5 -1 0.5 0.5 1 0.5 0.5
		 -1 0.5 -0.5 1 0.5 -0.5 -1 -0.5 -0.5 1 -0.5 -0.5;
	setAttr -s 12 ".ed[0:11]"  0 1 0 2 3 0 4 5 0 6 7 0 0 2 0 1 3 0 2 4 0
		 3 5 0 4 6 0 5 7 0 6 0 0 7 1 0;
	setAttr -s 6 -ch 24 ".fc[0:5]" -type "polyFaces" 
		f 4 0 5 -2 -5
		mu 0 4 0 1 3 2
		f 4 1 7 -3 -7
		mu 0 4 2 3 5 4
		f 4 2 9 -4 -9
		mu 0 4 4 5 7 6
		f 4 3 11 -1 -11
		mu 0 4 6 7 9 8
		f 4 -12 -10 -8 -6
		mu 0 4 1 10 11 3
		f 4 10 4 6 8
		mu 0 4 12 0 2 13;
	setAttr ".cd" -type "dataPolyComponent" Index_Data Edge 0 ;
	setAttr ".cvd" -type "dataPolyComponent" Index_Data Vertex 0 ;
	setAttr ".pd[0]" -type "dataPolyComponent" Index_Data UV 0 ;
	setAttr ".hfd" -type "dataPolyComponent" Index_Data Face 0 ;
	setAttr ".ndt" 0;
createNode transform -n "camera1";
	rename -uid "72D82C80-000D-093A-6B08-22650000022C";
createNode camera -n "cameraShape1" -p "camera1";
	rename -uid "72D82C80-000D-093A-6B08-22650000022D";
	setAttr -k off ".v";
	setAttr ".rnd" no;
	setAttr ".fl" 50;
	setAttr ".imn" -type "string" "camera1";
	setAttr ".den" -type "string" "camera1_depth";
	setAttr ".man" -type "string" "camera1_mask";
createNode transform -n "pointLight1";
	rename -uid "72D82C80-000D-093A-6B08-22650000022E";
createNode pointLight -n "pointLightShape1" -p "pointLight1";
	rename -uid "72D82C80-000D-093A-6B08-22650000022F";
	setAttr -k off ".v";
	setAttr ".in" 2;
createNode joint -n "joint1";
	rename -uid "72D82C80-000D-093A-6B08-226500000230";
	addAttr -ci true -sn "liw" -ln "lockInfluenceWeights" -min 0 -max 1 -at "bool";
	setAttr ".mnrl" -type "double3" -360 -360 -360 ;
	setAttr ".mxrl" -type "double3" 360 360 360 ;
	setAttr ".bps" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 0 0 1;
createNode joint -n "joint2" -p "joint1";
	rename -uid "72D82C80-000D-093A-6B08-226500000231";
	addAttr -ci true -sn "liw" -ln "lockInfluenceWeights" -min 0 -max 1 -at "bool";
	setAttr ".t" -type "double3" 0 2 0 ;
	setAttr ".mnrl" -type "double3" -360 -360 -360 ;
	setAttr ".mxrl" -type "double3" 360 360 360 ;
	setAttr ".bps" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 2 0 1;
createNode joint -n "joint3" -p "joint2";
	rename -uid "72D82C80-000D-093A-6B08-226500000232";
	addAttr -ci true -sn "liw" -ln "lockInfluenceWeights" -min 0 -max 1 -at "bool";
	setAttr ".t" -type "double3" 0 2 0 ;
	setAttr ".mnrl" -type "double3" -360 -360 -360 ;
	setAttr ".mxrl" -type "double3" 360 360 360 ;
	setAttr ".bps" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 4 0 1;
createNode transform -n "arm";
	rename -uid "72D82C80-000D-093A-6B08-226500000235";
	setAttr ".t" -type "double3" 0 2 0 ;
	setAttr -l on ".tx";
	setAttr -l on ".ty";
	setAttr -l on ".tz";
	setAttr -l on ".rx";
	setAttr -l on ".ry";
	setAttr -l on ".rz";
	setAttr -l on ".sx";
	setAttr -l on ".sy";
	setAttr -l on ".sz";
createNode mesh -n "armShape" -p "arm";
	rename -uid "72D82C80-000D-093A-6B08-226500000234";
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
createNode mesh -n "armShapeOrig" -p "arm";
	rename -uid "72D82C80-000D-093A-6B08-226500000237";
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
createNode lightLinker -s -n "lightLinker1";
	rename -uid "72D82C80-000D-093A-6B08-22650000021A";
	setAttr -s 3 ".lnk";
	setAttr -s 3 ".slnk";
createNode displayLayerManager -n "layerManager";
	rename -uid "72D82C80-000D-093A-6B08-22650000021B";
	setAttr -s 2 ".dli[1]"  1;
	setAttr -s 2 ".dli";
createNode displayLayer -n "defaultLayer";
	rename -uid "72D82C80-000D-093A-6B08-22650000021C";
	setAttr ".ufem" -type "stringArray" 0  ;
createNode renderLayerManager -n "renderLayerManager";
	rename -uid "72D82C80-000D-093A-6B08-22650000021D";
createNode renderLayer -n "defaultRenderLayer";
	rename -uid "72D82C80-000D-093A-6B08-22650000021E";
	setAttr ".g" yes;
createNode shapeEditorManager -n "shapeEditorManager";
	rename -uid "72D82C80-000D-093A-6B08-22650000021F";
	setAttr ".bsdt[0].bscd" -type "Int32Array" 1 0 ;
createNode poseInterpolatorManager -n "poseInterpolatorManager";
	rename -uid "72D82C80-000D-093A-6B08-226500000220";
createNode polyCube -n "polyCube1";
	rename -uid "72D82C80-000D-093A-6B08-226500000221";
	setAttr ".w" 2;
createNode polySphere -n "polySphere1";
	rename -uid "72D82C80-000D-093A-6B08-226500000224";
	setAttr ".sa" 8;
	setAttr ".sh" 6;
createNode polyBevel3 -n "polyBevel1";
	rename -uid "72D82C80-000D-093A-6B08-226500000227";
	setAttr ".uopa" yes;
	setAttr ".ics" -type "componentList" 1 "e[0:3]";
	setAttr ".ix" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 0 0 1;
	setAttr ".f" 0.3;
createNode polyCylinder -n "polyCylinder1";
	rename -uid "72D82C80-000D-093A-6B08-226500000233";
	setAttr ".h" 4;
	setAttr ".sh" 4;
createNode skinCluster -n "skinCluster1";
	rename -uid "72D82C80-000D-093A-6B08-226500000236";
	setAttr -s 100 ".wl";
	setAttr ".wl[0:99].w"
		2 0 0.96153838494397403 1 0.038461615056026077
		2 0 0.96153838509371459 1 0.038461614906285427
		2 0 0.96153839080036763 1 0.038461609199632416
		2 0 0.96153839945099251 1 0.038461600549007442
		2 0 0.96153840510800781 1 0.038461594891992294
		2 0 0.9615384061595641 1 0.038461593840435911
		2 0 0.96153841621257319 1 0.038461583787426819
		2 0 0.96153842606534778 1 0.038461573934652167
		2 0 0.96153842955489466 1 0.038461570445105404
		2 0 0.96153843332323996 1 0.038461566676760137
		2 0 0.96153842955489466 1 0.038461570445105404
		2 0 0.96153843591812127 1 0.038461564081878778
		2 0 0.96153844162477031 1 0.038461558375229639
		2 0 0.96153844297203184 1 0.038461557027968205
		2 0 0.96153844743085193 1 0.038461552569148065
		2 0 0.96153845295021789 1 0.038461547049782122
		2 0 0.96153845562366402 1 0.038461544376335921
		2 0 0.96153845718418962 1 0.038461542815810393
		2 0 0.96153845856891218 1 0.038461541431087903
		2 0 0.96153846153846156 1 0.038461538461538443
		2 0 0.79999979288866319 1 0.20000020711133684
		2 0 0.79999979329356141 1 0.20000020670643864
		2 0 0.79999980872432863 1 0.2000001912756714
		2 0 0.79999983211558745 1 0.20000016788441249
		2 0 0.79999984741213859 1 0.20000015258786144
		2 0 0.79999985025554377 1 0.20000014974445623
		2 0 0.79999987743885315 1 0.20000012256114688
		2 0 0.7999999040807344 1 0.2000000959192656
		2 0 0.79999991351646249 1 0.20000008648353748
		2 0 0.79999992370606199 1 0.20000007629393804
		2 0 0.79999991351646249 1 0.20000008648353748
		2 0 0.79999993072261755 1 0.20000006927738251
		2 0 0.79999994615338976 1 0.20000005384661021
		2 0 0.79999994979638323 1 0.20000005020361675
		2 0 0.79999996185302902 1 0.20000003814697098
		2 0 0.79999997677739121 1 0.20000002322260887
		2 0 0.79999998400638872 1 0.20000001599361128
		2 0 0.79999998822604923 1 0.2000000117739508
		2 0 0.79999999197033855 1 0.20000000802966142
		2 0 0.8 1 0.1999999999999999
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 0 0.5 1 0.5
		2 1 0.79999979288866319 2 0.20000020711133684
		2 1 0.79999979329356141 2 0.20000020670643864
		2 1 0.79999980872432863 2 0.2000001912756714
		2 1 0.79999983211558745 2 0.20000016788441249
		2 1 0.79999984741213859 2 0.20000015258786144
		2 1 0.79999985025554377 2 0.20000014974445623
		2 1 0.79999987743885315 2 0.20000012256114688
		2 1 0.7999999040807344 2 0.2000000959192656
		2 1 0.79999991351646249 2 0.20000008648353748
		2 1 0.79999992370606199 2 0.20000007629393804
		2 1 0.79999991351646249 2 0.20000008648353748
		2 1 0.79999993072261755 2 0.20000006927738251
		2 1 0.79999994615338976 2 0.20000005384661021
		2 1 0.79999994979638323 2 0.20000005020361675
		2 1 0.79999996185302902 2 0.20000003814697098
		2 1 0.79999997677739121 2 0.20000002322260887
		2 1 0.79999998400638872 2 0.20000001599361128
		2 1 0.79999998822604923 2 0.2000000117739508
		2 1 0.79999999197033855 2 0.20000000802966142
		2 1 0.8 2 0.1999999999999999
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5
		2 1 0.5 2 0.5;
	setAttr -s 3 ".pm";
	setAttr ".pm[0]" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 0 0 1;
	setAttr ".pm[1]" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 -2 0 1;
	setAttr ".pm[2]" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 -4 0 1;
	setAttr ".gm" -type "matrix" 1 0 0 0 0 1 0 0
		 0 0 1 0 0 2 0 1;
	setAttr -s 3 ".ma";
	setAttr -s 3 ".dpf[0:2]"  4 4 4;
	setAttr -s 3 ".lw";
	setAttr -s 3 ".lw";
	setAttr ".bm" 1;
	setAttr ".ucm" yes;
	setAttr -s 3 ".ifcl";
	setAttr -s 3 ".ifcl";
createNode dagPose -n "bindPose1";
	rename -uid "72D82C80-000D-093A-6B08-226500000238";
	setAttr -s 3 ".wm";
	setAttr -s 3 ".xm";
	setAttr ".xm[0]" -type "matrix" "xform" 1 1 1 0 0 0 0 0
		 0 0 0 0 0 0 0 0 0 0 0 0
		 0 0 0 0 0 0 0 0 1 0 0 0 1 1
		 1 1 yes;
	setAttr ".xm[1]" -type "matrix" "xform" 1 1 1 0 0 0 0 0
		 2 0 0 0 0 0 0 0 0 0 0 0
		 0 0 0 0 0 0 0 0 1 0 0 0 1 1
		 1 1 yes;
	setAttr ".xm[2]" -type "matrix" "xform" 1 1 1 0 0 0 0 0
		 2 0 0 0 0 0 0 0 0 0 0 0
		 0 0 0 0 0 0 0 0 1 0 0 0 1 1
		 1 1 yes;
	setAttr -s 3 ".m";
	setAttr -s 3 ".p";
	setAttr ".bp" yes;
createNode blendShape -n "bs";
	rename -uid "72D82C80-000D-093A-6B08-22650000023B";
	addAttr -ci true -h true -sn "aal" -ln "attributeAliasList" -dt "attributeAlias";
	setAttr ".w[0]"  0;
	setAttr ".mlid" 0;
	setAttr ".mlpr" 0;
	setAttr ".pndr[0]"  0;
	setAttr ".tgdt[0].cid" -type "Int32Array" 1 0 ;
	setAttr ".aal" -type "attributeAlias" 2 "boxT" "weight[0]" ;
createNode animCurveTL -n "box_translateX";
	rename -uid "72D82C80-000D-093A-6B08-22650000023D";
	setAttr ".tan" 18;
	setAttr ".wgt" no;
	setAttr -s 2 ".ktv[0:1]"  1 0 10 5;
createNode lambert -n "redMat";
	rename -uid "72D82C80-000D-093A-6B08-22650000023E";
	setAttr ".c" -type "float3" 1 0 0 ;
createNode shadingEngine -n "redSG";
	rename -uid "72D82C80-000D-093A-6B08-22650000023F";
	setAttr ".ihi" 0;
	setAttr ".ro" yes;
createNode materialInfo -n "materialInfo1";
	rename -uid "72D82C80-000D-093A-6B08-226500000240";
createNode objectSet -n "mySet";
	rename -uid "72D82C80-000D-093A-6B08-226500000241";
	setAttr ".ihi" 0;
	setAttr -s 2 ".dsm";
createNode displayLayer -n "layerA";
	rename -uid "72D82C80-000D-093A-6B08-226500000242";
	setAttr ".ufem" -type "stringArray" 0  ;
	setAttr ".do" 1;
createNode script -n "uiConfigurationScriptNode";
	rename -uid "72D82C80-000D-093A-6B08-226500000244";
	setAttr ".b" -type "string" "// Maya Mel UI Configuration File.\n// No UI generated in batch mode.\n";
	setAttr ".st" 3;
createNode script -n "sceneConfigurationScriptNode";
	rename -uid "72D82C80-000D-093A-6B08-226500000245";
	setAttr ".b" -type "string" "playbackOptions -min 1 -max 120 -ast 1 -aet 200 ";
	setAttr ".st" 6;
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
	setAttr -s 3 ".st";
select -ne :renderGlobalsList1;
select -ne :defaultShaderList1;
	setAttr -s 7 ".s";
select -ne :postProcessList1;
	setAttr -s 2 ".p";
select -ne :defaultRenderingList1;
select -ne :lightList1;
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
select -ne :defaultRenderGlobals;
	addAttr -ci true -h true -sn "dss" -ln "defaultSurfaceShader" -dt "string";
	setAttr ".dss" -type "string" "openPBR_shader1";
select -ne :defaultResolution;
	setAttr ".pa" 1;
select -ne :defaultLightSet;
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
connectAttr "layerA.di" "flat.do";
connectAttr "layerA.di" "flatShape.do";
connectAttr "box_translateX.o" "box.tx";
connectAttr "bs.og[0]" "boxShape.i";
connectAttr "polyCube1.out" "boxShapeOrig.i";
connectAttr "polyBevel1.out" "ballShape.i";
connectAttr "joint1.s" "joint2.is";
connectAttr "joint2.s" "joint3.is";
connectAttr "skinCluster1.og[0]" "armShape.i";
connectAttr "polyCylinder1.out" "armShapeOrig.i";
relationship "link" ":lightLinker1" ":initialShadingGroup.message" ":defaultLightSet.message";
relationship "link" ":lightLinker1" ":initialParticleSE.message" ":defaultLightSet.message";
relationship "link" ":lightLinker1" "redSG.message" ":defaultLightSet.message";
relationship "shadowLink" ":lightLinker1" ":initialShadingGroup.message" ":defaultLightSet.message";
relationship "shadowLink" ":lightLinker1" ":initialParticleSE.message" ":defaultLightSet.message";
relationship "shadowLink" ":lightLinker1" "redSG.message" ":defaultLightSet.message";
connectAttr "layerManager.dli[0]" "defaultLayer.id";
connectAttr "renderLayerManager.rlmi[0]" "defaultRenderLayer.rlid";
connectAttr "bs.mlpr" "shapeEditorManager.bspr[0]";
connectAttr "polySphere1.out" "polyBevel1.ip";
connectAttr "ballShape.wm" "polyBevel1.mp";
connectAttr "armShapeOrig.w" "skinCluster1.ip[0].ig";
connectAttr "armShapeOrig.o" "skinCluster1.orggeom[0]";
connectAttr "bindPose1.msg" "skinCluster1.bp";
connectAttr "joint1.wm" "skinCluster1.ma[0]";
connectAttr "joint2.wm" "skinCluster1.ma[1]";
connectAttr "joint3.wm" "skinCluster1.ma[2]";
connectAttr "joint1.liw" "skinCluster1.lw[0]";
connectAttr "joint2.liw" "skinCluster1.lw[1]";
connectAttr "joint3.liw" "skinCluster1.lw[2]";
connectAttr "joint1.obcc" "skinCluster1.ifcl[0]";
connectAttr "joint2.obcc" "skinCluster1.ifcl[1]";
connectAttr "joint3.obcc" "skinCluster1.ifcl[2]";
connectAttr "joint1.msg" "bindPose1.m[0]";
connectAttr "joint2.msg" "bindPose1.m[1]";
connectAttr "joint3.msg" "bindPose1.m[2]";
connectAttr "bindPose1.w" "bindPose1.p[0]";
connectAttr "bindPose1.m[0]" "bindPose1.p[1]";
connectAttr "bindPose1.m[1]" "bindPose1.p[2]";
connectAttr "joint1.bps" "bindPose1.wm[0]";
connectAttr "joint2.bps" "bindPose1.wm[1]";
connectAttr "joint3.bps" "bindPose1.wm[2]";
connectAttr "boxShapeOrig.w" "bs.ip[0].ig";
connectAttr "boxShapeOrig.o" "bs.orggeom[0]";
connectAttr "shapeEditorManager.obsv[0]" "bs.tgdt[0].dpvs";
connectAttr "boxTShape.w" "bs.it[0].itg[0].iti[6000].igt";
connectAttr "redMat.oc" "redSG.ss";
connectAttr "flatShape.iog" "redSG.dsm" -na;
connectAttr "redSG.msg" "materialInfo1.sg";
connectAttr "box.iog" "mySet.dsm" -na;
connectAttr "ball.iog" "mySet.dsm" -na;
connectAttr "layerManager.dli[1]" "layerA.id";
connectAttr "redSG.pa" ":renderPartition.st" -na;
connectAttr "redMat.msg" ":defaultShaderList1.s" -na;
connectAttr "defaultRenderLayer.msg" ":defaultRenderingList1.r" -na;
connectAttr "pointLightShape1.ltd" ":lightList1.l" -na;
connectAttr "boxShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "ballShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "armShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "boxTShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "pointLight1.iog" ":defaultLightSet.dsm" -na;
dataStructure -fmt "raw" -as "name=externalContentTable:string=node:string=key:string=upath:uint32=upathcrc:string=rpath:string=roles";
applyMetadata -fmt "raw" -v "channel\nname externalContentTable\nstream\nname v1.0\nindexType numeric\nstructure externalContentTable\n0\n\"|pointLight1|pointLightShape1\" \"dmapName\" \"depthmap\" 2097411553 \"\" \"sourceImages\"\nendStream\nendChannel\nendAssociations\n" 
		-scn;
// End of probe_scene.ma
