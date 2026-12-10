#!/usr/bin/env bash
# Compila o APK só com o Android SDK (sem Gradle e sem baixar nada).
# Uso:  ANDROID_HOME=/caminho/do/Sdk ./compilar.sh
# Precisa de: JDK 17+, build-tools 35 e a plataforma android-35.
set -euo pipefail
cd "$(dirname "$0")"

SDK="${ANDROID_HOME:-$HOME/Android/Sdk}"
BT="$SDK/build-tools/${BUILD_TOOLS:-35.0.0}"
JAR="$SDK/platforms/android-35/android.jar"
CHAVE="${CHAVE:-assinatura.jks}"
SENHA="${SENHA_CHAVE:-controle-arduino}"
SAIDA="../controle-remoto-arduino.apk"

rm -rf build && mkdir -p build/res build/classes build/dex

echo "1/5 recursos"
"$BT/aapt2" compile --dir res -o build/res/
"$BT/aapt2" link -o build/base.apk -I "$JAR" --manifest AndroidManifest.xml \
    --java build/gen build/res/*.flat --min-sdk-version 21 --target-sdk-version 35

echo "2/5 Java"
javac -source 8 -target 8 -nowarn -encoding UTF-8 -bootclasspath "$JAR" -cp "$JAR" \
    -d build/classes $(find src build/gen -name '*.java') 2>&1 | grep -v 'warning: \[options\]' || true
test -f build/classes/br/uems/controleremoto/MainActivity.class

echo "3/5 dex"
"$BT/d8" --release --min-api 21 --lib "$JAR" --output build/dex $(find build/classes -name '*.class')

echo "4/5 empacotar"
cp build/base.apk build/sem_assinatura.apk
(cd build/dex && zip -q -X ../sem_assinatura.apk classes.dex)
"$BT/zipalign" -f -p 4 build/sem_assinatura.apk build/alinhado.apk

echo "5/5 assinar"
if [ ! -f "$CHAVE" ]; then
  keytool -genkeypair -keystore "$CHAVE" -alias controle -keyalg RSA -keysize 2048 \
    -validity 10000 -storepass "$SENHA" -keypass "$SENHA" \
    -dname "CN=Redes neurais do zero, O=UEMS, C=BR"
fi
"$BT/apksigner" sign --ks "$CHAVE" --ks-key-alias controle --ks-pass "pass:$SENHA" \
    --key-pass "pass:$SENHA" --v4-signing-enabled false --out "$SAIDA" build/alinhado.apk
"$BT/apksigner" verify "$SAIDA"
echo "Pronto: $(realpath "$SAIDA")"
