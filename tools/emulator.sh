#!/bin/bash
# Runs the real app on an Android emulator and takes pictures. Used by .github/workflows/emulator.yml
P=com.polemarxos.talkorboom; mkdir -p emu; s(){ adb exec-out screencap -p > emu/$1.png; }
adb install -r Talk-or-Boom.apk || exit 1
adb logcat -c; adb shell settings put global window_animation_scale 0
adb shell am start -W -n $P/.Main; sleep 12; s 1-home
read W H < <(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1 | tr x ' ')
t(){ adb shell input tap $((W*$1/100)) $((H*$2/100)); sleep 2; }
t 50 80; s 2-levels; t 50 63; s 3-code; t 50 64; s 4-bomb
t 28 24; s 5-puzzle; adb shell input keyevent 4; sleep 1; s 6-back; adb shell input keyevent 4; sleep 1; s 7-ask
adb shell dumpsys package $P | grep -E 'versionName|versionCode' | head -2
adb logcat -d > emu/log.txt; grep -E "FATAL EXCEPTION|chromium.*(Uncaught|Error)|net::ERR" emu/log.txt | head
adb shell pidof $P || { echo "the app died"; exit 1; }
! grep -q "FATAL EXCEPTION" emu/log.txt
