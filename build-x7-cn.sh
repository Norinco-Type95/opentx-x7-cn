#!/usr/bin/env bash
# Modified by Norinco-Type95 on 2026-12-17 for the Q X7 Simplified Chinese UI (GPL-2.0-only).
# Linux / WSL, in a source tree extracted to a path without spaces.
set -euo pipefail
cd "$(dirname "$0")"
build="${1:-build-x7-cn}"
python3 radio/util/x7cn/generate.py
# Match the build timestamp recorded with this release for reproducible binaries.
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1797502872}"
opts=()
if [[ -n "${GTEST_ROOT:-}" ]]; then
  opts+=("-DGTEST_SRCDIR=$GTEST_ROOT/src/googletest/googletest" "-DGTEST_INCDIR=$GTEST_ROOT/include")
fi
cmake -S . -B "$build" -DPCB=X7 -DX7_CN=ON -DTRANSLATIONS=EN \
  -DDISABLE_COMPANION=YES -DHELI=YES -DPPM_UNIT=PERCENT_PREC1 \
  -DLUA=NO_MODEL_SCRIPTS -DGVARS=YES -DOVERRIDE_CHANNEL_FUNCTION=YES \
  -DMODULE_PROTOCOL_D8=YES -DAFHDS3=NO -DPYTHON_EXECUTABLE="$(command -v python3)" \
  -DCMAKE_EXPORT_COMPILE_COMMANDS=YES "${opts[@]}"
cmake --build "$build" --target firmware --parallel "${JOBS:-8}"
arm-none-eabi-size "$build/firmware.elf"
sha256sum "$build/firmware.bin"

