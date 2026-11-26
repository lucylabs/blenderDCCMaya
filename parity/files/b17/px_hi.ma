//Maya ASCII 2027 scene
//Name: px_hi.ma
//Codeset: UTF-8
requires maya "2027";
currentUnit -l centimeter -a degree -t film;
fileInfo "application" "maya";
fileInfo "exportedBy" "DCC Workflows for Blender";
createNode transform -n "box";
	setAttr ".t" -type "double3" 0.9999999776482583 0 0 ;
createNode mesh -n "boxShape" -p "box";
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr -s 14 ".uvst[0].uvsp[0:13]" -type "float2" 0.33000001311302185 0 0.6633332967758179 0 0.6633332967758179 0.25 0.33000001311302185 0.25 0.6633332967758179 0.5 0.33000001311302185 0.5
		 0.6633332967758179 0.75 0.33000001311302185 0.75 0.6633332967758179 1 0.33000001311302185 1 1 0 1 0.25
		 0 0 0 0.25;
	setAttr ".cuvs" -type "string" "map1";
	setAttr -s 8 ".vt[0:7]" -0.49999998882412916 -0.49999998882412916 0.49999998882412916 0.49999998882412916 -0.49999998882412916 0.49999998882412916 -0.49999998882412916 0.49999998882412916 0.49999998882412916 0.49999998882412916 0.49999998882412916 0.49999998882412916
		 -0.49999998882412916 0.49999998882412916 -0.49999998882412916 0.49999998882412916 0.49999998882412916 -0.49999998882412916 -0.49999998882412916 -0.49999998882412916 -0.49999998882412916 0.49999998882412916 -0.49999998882412916 -0.49999998882412916;
	setAttr -s 12 ".ed[0:11]" 0 1 0 2 3 0 4 5 0 6 7 0 0 2 0
		 1 3 0 2 4 0 3 5 0 4 6 0 5 7 0
		 6 0 0 7 1 0;
	setAttr -s 6 -ch 24 ".fc[0:5]" -type "polyFaces" 
		f 4 0 5 -2 -5
		mu 0 4 0 1 2 3
		f 4 1 7 -3 -7
		mu 0 4 3 2 4 5
		f 4 2 9 -4 -9
		mu 0 4 5 4 6 7
		f 4 3 11 -1 -11
		mu 0 4 7 6 8 9
		f 4 -12 -10 -8 -6
		mu 0 4 1 10 11 2
		f 4 10 4 6 8
		mu 0 4 12 0 3 13;
	setAttr ".vir" yes;
	setAttr ".vif" yes;
createNode displayLayerManager -n "layerManager";
	setAttr ".cdl" 0;
createNode displayLayer -n "defaultLayer";
createNode script -n "sceneConfigurationScriptNode";
	setAttr ".b" -type "string" "playbackOptions -min 1 -max 120 -ast 1 -aet 200 ";
	setAttr ".st" 6;
select -ne :time1;
	setAttr ".o" 1;
	setAttr ".unw" 1;
connectAttr "boxShape.iog" ":initialShadingGroup.dsm" -na;
connectAttr "layerManager.dli[0]" "defaultLayer.id";
// End of px_hi.ma
