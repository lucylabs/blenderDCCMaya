"""MEL: setKeyframe -t -v -at in a loop, keyframe -q -tc / -vc, currentTime"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -n "bouncer";
for ($f = 1; $f <= 25; $f += 6) {
    float $y = abs(sin(deg_to_rad($f * 15.0))) * 4;
    setKeyframe -t $f -v $y -at "translateY" bouncer;
    setKeyframe -t $f -v ($f * 0.5) -at "translateX" bouncer;
}
setKeyframe -t 10 -v 45 -at "rotateZ" bouncer;
setKeyframe -t 20 -v 90 -at "rotateZ" bouncer;
currentTime 13;
select -cl;
}""")
out_times = mel.eval("keyframe -q -tc bouncer.translateY")
out_values = mel.eval("keyframe -q -vc bouncer.translateY")
out_count = mel.eval("keyframe -q -kc bouncer.rotateZ")
