#!/bin/bash
# Builds and signs Gravetoll for Android, into android/out/gravetoll.apk. Made for Ubuntu 24.04:
#   sudo apt install default-jdk aapt apksigner zipalign dalvik-exchange android-sdk-platform-23
set -e
H=$(cd "$(dirname "$0")"; pwd); O=$H/out; KEY=${KEY:-$H/key}; SDK=$H/out/android-all-14.jar
mkdir -p $O
[ -f $SDK ] || curl -fL -o $SDK https://repo1.maven.org/maven2/org/robolectric/android-all/14-robolectric-10818077/android-all-14-robolectric-10818077.jar
python3 $H/web.py
rm -rf $O/classes $O/dex; mkdir -p $O/classes $O/dex
javac -nowarn -source 8 -target 8 -bootclasspath $SDK:/usr/lib/android-sdk/platforms/android-23/android.jar -d $O/classes $(find $H/src -name '*.java')
dalvik-exchange --dex --min-sdk-version=26 --output=$O/dex/classes.dex $O/classes
aapt package -f -M $H/AndroidManifest.xml -S $H/res -A $O/assets -I /usr/lib/android-sdk/platforms/android-23/android.jar -0 arsc -0 webp -0 ogg -0 woff2 -0 png -F $O/raw.apk
(cd $O/dex && aapt add $O/raw.apk classes.dex >/dev/null)
zipalign -p -f 4 $O/raw.apk $O/aligned.apk
# The key proves that an update comes from the same maker. Keep android/key private and safe: git ignores it.
[ -f $KEY/gravetoll.p12 ] || { mkdir -p $KEY; head -c 24 /dev/urandom | base64 | tr -d '/+=\n' > $KEY/pass.txt; keytool -genkeypair -storetype PKCS12 -keystore $KEY/gravetoll.p12 -storepass "$(cat $KEY/pass.txt)" -alias gravetoll -keyalg RSA -keysize 3072 -validity 12000 -dname "CN=Gravetoll"; }
apksigner sign --ks $KEY/gravetoll.p12 --ks-key-alias gravetoll --ks-pass file:$KEY/pass.txt --min-sdk-version 26 --v3-signing-enabled true --out $O/gravetoll.apk $O/aligned.apk
apksigner verify --min-sdk-version 26 $O/gravetoll.apk && ls -la $O/gravetoll.apk
