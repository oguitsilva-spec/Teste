#!/usr/bin/env bash
# instala no emulador, abre o jogo, toca em Jogar e fotografa
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p saida; ID=com.osineiro.jogo
adb install -r android/app/build/outputs/apk/debug/app-debug.apk
adb shell am start -W -n $ID/.MainActivity; sleep 15
adb exec-out screencap -p > saida/android-inicio.png
adb shell input keyevent 66; sleep 6
adb exec-out screencap -p > saida/android-jogo.png
adb shell input keyevent 4; sleep 3
P=$(adb shell pidof $ID | tr -d '\r'); echo "processo $P"
adb logcat -d --pid="$P" > saida/android.log
grep -E "sineiro-tela" saida/android.log || { echo "o jogo não respondeu"; tail -40 saida/android.log; exit 1; }
grep -qE "sineiro-tela (hist|walk)" saida/android.log || { echo "não saiu do menu"; exit 1; }
if grep -E "FATAL EXCEPTION|Uncaught (\w*Error|\()|JSError" saida/android.log; then echo "erro no aplicativo"; exit 1; fi
echo "android certo"
