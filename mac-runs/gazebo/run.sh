#!/bin/bash
# Gazebo Harmonic (gz-sim 8, conda-forge build): two diff-drive vehicles driven by cmd_vel, filmed by a fixed camera sensor.
set -u
cd "$(dirname "$0")"
E="$HOME/sim-inventory/env-gazebo"
export PATH="$E/bin:$PATH" GZ_PARTITION="siminv_$$" GZ_IP=127.0.0.1
# conda-forge build pads its baked-in OGRE-Next plugin path; point gz-rendering at it explicitly
export OGRE2_RESOURCE_PATH="$E/lib/OGRE-Next"
FFMPEG="$(cat "$HOME/sim-inventory/.ffmpeg_path")"
DUR=${DUR:-20}
rm -rf frames; mkdir frames
sed "s#FRAMES_DIR#$PWD/frames#" world.sdf > world_run.sdf
gz sim -s -r -v 2 world_run.sdf > gz_server.log 2>&1 &
SIM=$!
sleep 8
# camera sensors only render while something subscribes to their image topic
gz topic -e -t /world/diff_drive/model/recorder_camera/link/link/sensor/cam/image > /dev/null &
SUB=$!
sleep 2
gz topic -t /model/vehicle_blue/cmd_vel  -m gz.msgs.Twist -p "linear: {x: 0.5}, angular: {z: 0.15}"
gz topic -t /model/vehicle_green/cmd_vel -m gz.msgs.Twist -p "linear: {x: 0.8}, angular: {z: 0.0}"
sleep "$DUR"
BLUE=$(timeout 10 gz topic -e -n 1 -t /model/vehicle_blue/odometry)
GREEN=$(timeout 10 gz topic -e -n 1 -t /model/vehicle_green/odometry)
kill $SUB $SIM; wait $SIM 2>/dev/null
pos() { echo "$1" | awk '/position/{f=1} f&&/x:/{x=$2} f&&/y:/{y=$2; print x, y; exit}'; }
read BX BY <<< "$(pos "$BLUE")"; read GX GY <<< "$(pos "$GREEN")"
"$FFMPEG" -v error -y -framerate 30 -start_number 0 -i 'frames/recorder_camera::link::cam_%d.png' -c:v libx264 -pix_fmt yuv420p video.mp4
N=$(ls frames | wc -l | tr -d ' ')
python3 - "$BX" "$BY" "$GX" "$GY" "$N" "$DUR" <<'PY' | tee result.txt
import sys, math
bx, by, gx, gy = map(float, sys.argv[1:5]); n = int(sys.argv[5]); dur = sys.argv[6]
db, dg = math.hypot(bx, by), math.hypot(gx, gy)  # odometry starts at the origin
ok = db > 1.0 and dg > 1.0 and n > 0
print(f"robot=2x diff-drive vehicles (vehicle_blue, vehicle_green) | task=drive on cmd_vel (diff_drive example world) | "
      f"controller=DiffDrive system plugin, constant Twist commands | sim=Gazebo Harmonic gz-sim 8.10.0 (conda-forge, macOS arm64) | "
      f"success={ok} (odometry displacement after {dur}s: blue {db:.2f} m, green {dg:.2f} m; {n} camera frames)")
PY
rm -rf frames world_run.sdf
