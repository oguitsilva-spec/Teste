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
adb shell pidof $ID
if adb logcat -d | grep -E "FATAL EXCEPTION|Uncaught"; then echo "erro no aplicativo"; exit 1; fi
