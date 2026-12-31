#!/bin/bash
# Builds the APK without Gradle. Needs the Android SDK (platform 36, build-tools 36.0.0) in ANDROID_HOME.
# Signing: KEYSTORE (file) and KEYSTORE_PASSWORD. Without them it signs with a throwaway key.
set -e; cd "$(dirname "$0")"; SDK=${ANDROID_HOME:-$HOME/sdk}; T=$SDK/build-tools/36.0.0; J=$SDK/platforms/android-36/android.jar
python3 build.py; mkdir -p out/c android/assets
cp -r web/index.html web/snd.js web/img android/assets/
$T/aapt2 compile --dir android/res -o out/r.zip
$T/aapt2 link -I "$J" --manifest android/AndroidManifest.xml -A android/assets -o out/u.apk out/r.zip
javac -nowarn -source 11 -target 11 -classpath "$J" -d out/c android/src/Main.java
$T/d8 --release --min-api 26 --lib "$J" --output out $(find out/c -name '*.class')
(cd out && zip -q u.apk classes.dex); $T/zipalign -f 4 out/u.apk out/a.apk
if [ -z "$KEYSTORE" ]; then
  export KEYSTORE=out/test.p12 KEYSTORE_PASSWORD=throwaway
  [ -f $KEYSTORE ] || keytool -genkeypair -storetype PKCS12 -keystore $KEYSTORE -alias talkorboom -storepass $KEYSTORE_PASSWORD -keyalg RSA -keysize 2048 -validity 365 -dname CN=test
fi
$T/apksigner sign --ks "$KEYSTORE" --ks-key-alias talkorboom --ks-pass env:KEYSTORE_PASSWORD --out Talk-or-Boom.apk out/a.apk
$T/apksigner verify --print-certs Talk-or-Boom.apk | grep SHA-256 | head -1
$T/aapt2 dump badging Talk-or-Boom.apk | head -1
