#!/bin/bash
# Compila e assina o APK. Precisa de JDK 17+ e do Android SDK (BT = build-tools, PF = pasta da plataforma).
set -e
cd "$(dirname "$0")"
BT=${BT:-/opt/sdk/x/build-tools_r34-linux/android-14}; PF=${PF:-/opt/sdk/x/platform-34-ext7_r03/android-34}
rm -rf out; mkdir -p out/cls out/dex
$BT/aapt2 compile --dir res -o out/res.zip
$BT/aapt2 link -o out/u.apk -I $PF/android.jar --manifest AndroidManifest.xml -A assets out/res.zip --java out/gen
javac -parameters -nowarn -source 8 -target 8 -bootclasspath $PF/android.jar:$BT/core-lambda-stubs.jar -d out/cls $(find src out/gen -name '*.java') 2>&1 | grep -v 'warning\|Picked\|Note' || true
$BT/d8 --release --min-api 24 --lib $PF/android.jar --output out/dex $(find out/cls -name '*.class')
(cd out/dex && zip -q ../u.apk classes.dex)
$BT/zipalign -f 4 out/u.apk out/a.apk
[ -f chave.p12 ] || { head -c 18 /dev/urandom | base64 | tr -d '/+=\n' > chave.txt; keytool -genkeypair -keystore chave.p12 -storetype PKCS12 -storepass "$(cat chave.txt)" -alias rumo -keyalg RSA -keysize 2048 -validity 10000 -dname CN=Rumo; }
$BT/apksigner sign --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true --min-sdk-version 21 --ks chave.p12 --ks-key-alias rumo --ks-pass file:chave.txt --out rumo.apk out/a.apk
$BT/apksigner verify -v --min-sdk-version 21 rumo.apk | head -4; ls -la rumo.apk
