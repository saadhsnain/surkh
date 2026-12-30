#!/bin/sh
# Builds dist/. Needs the Blood toolchain on PATH or in ../.blood.
set -eu
cd "$(dirname "$0")"
PATH="$PWD/../.blood/bin:$PATH"
blood build site.main -o build-site
./build-site
