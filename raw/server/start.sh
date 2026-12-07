#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
exec "${JAVA:-java}" -Xms1G -Xmx${MAX_MEMORY:-6G} @java9args.txt -jar lwjgl3ify-forgePatches.jar nogui "$@"
