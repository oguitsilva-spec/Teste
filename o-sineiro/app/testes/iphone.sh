#!/usr/bin/env bash
# instala no simulador do iPhone, abre o jogo e fotografa
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p saida; ID=com.osineiro.jogo
S=$(xcrun simctl list devices available | grep -E "iPhone" | head -1 | grep -oE "[0-9A-F-]{36}")
xcrun simctl boot "$S"; xcrun simctl bootstatus "$S" -b
xcrun simctl install "$S" ios/saida/Build/Products/Debug-iphonesimulator/App.app
xcrun simctl launch "$S" $ID; sleep 20
xcrun simctl io "$S" screenshot saida/iphone-inicio.png
xcrun simctl spawn "$S" launchctl list | grep $ID && echo "iphone certo"
