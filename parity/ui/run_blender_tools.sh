#!/bin/sh
# Kit side of the tools comparison: headless Blender + kit, each tool item run, its Tool Settings recorded -> out/kit_tools.json
HERE=$(cd "$(dirname "$0")" && pwd)
SANDBOX=${PARITY_SANDBOX:-/tmp/claude-1000/-DATA-lucylabs-experiments-BlenderDCC/bf4d9ce2-14ef-4f0e-9645-ac5c38a9b0b6/scratchpad/ui/bl}
EXT=$SANDBOX/userres/extensions/user_default
mkdir -p "$EXT" "$HERE/out"
[ -e "$EXT/allset" ] || ln -s "$HERE/../../kit/src/allset" "$EXT/allset"
BLENDER=${BLENDER:-$HOME/apps/blender-5.2.4-linux-x64/blender}
env BLENDER_USER_RESOURCES=$SANDBOX/userres __GLX_VENDOR_LIBRARY_NAME=mesa LIBGL_ALWAYS_SOFTWARE=1 CUDA_VISIBLE_DEVICES= \
  "$BLENDER" -b --factory-startup -noaudio --python-exit-code 1 --python "$HERE/blender_tool_record.py" -- \
  "${1:-$HERE/targets.json}" "${2:-$HERE/out/kit_tools.json}"
