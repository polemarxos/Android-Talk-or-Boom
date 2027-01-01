#!/bin/bash
# Installs an old build (0.0.1) and checks that it becomes the released version by itself.
P=com.polemarxos.talkorboom; mkdir -p emu; s(){ adb exec-out screencap -p > emu/u$1.png; }
want=$(curl -s https://raw.githubusercontent.com/polemarxos/Android-Talk-or-Boom/main/hub/feed.json | grep -oP '"versionCode": \K[0-9]+')
have(){ adb shell dumpsys package $P | grep -oP 'versionCode=\K[0-9]+' | head -1; }
# taps the button with this text, wherever it is
press(){ adb shell uiautomator dump /sdcard/w.xml > /dev/null 2>&1; b=$(adb shell cat /sdcard/w.xml | grep -oiP "text=\"$1\"[^>]*bounds=\"\K[^\"]+" | head -1 | tr -c '0-9\n' ' '); [ -n "$b" ] || return 1; set -- $b; adb shell input tap $((($1+$3)/2)) $((($2+$4)/2)); }
adb shell settings put global hide_error_dialogs 1 # a slow launcher must not cover the game
adb uninstall $P > /dev/null; adb install old.apk || exit 1; adb shell appops set $P REQUEST_INSTALL_PACKAGES allow
sleep 5; echo "installed $(have), released $want"; adb logcat -c
# a fresh emulator updates Google Play services, and Android then closes the apps that use them: open it again
for i in 1 2 3; do adb shell am start -W -n $P/.Main; sleep 14; adb shell pidof $P > /dev/null && break; done; s 1; echo "running: $(adb shell pidof $P)"
press 'Ενημέρωση' || { read W H < <(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1 | tr x ' '); adb shell input tap $((W/2)) $((H*57/100)); }
sleep 12; s 2
for i in 1 2 3 4 5 6; do press '(update|install|continue|install anyway)' && break; sleep 4; done
sleep 12; s 3; echo "now $(have)"; adb logcat -d > emu/log-update.txt; grep -E "TalkOrBoomUpdate|FATAL EXCEPTION|am_kill|Force stopping $P|Killing .*$P" emu/log-update.txt | head
[ "$(have)" = "$want" ] && adb shell am start -W -n $P/.Main && sleep 8 && s 4
[ "$(have)" = "$want" ]
