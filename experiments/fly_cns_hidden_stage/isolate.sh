#!/usr/bin/env bash
# isolate.sh TRACE_FILE HIDDEN_DIR[:HIDDEN_DIR...] -- COMMAND...
# Runs COMMAND in a private mount namespace in which every HIDDEN_DIR is an empty read-only folder, and records
# each file that the process tree tries to open. Linux with root (or CAP_SYS_ADMIN), util-linux and strace.
set -euo pipefail
trace=$1
hidden=$2
[ "$3" = "--" ]
shift 3
exec unshare --mount --propagation private bash -c '
  set -euo pipefail
  trace=$1; hidden=$2; shift 2
  IFS=: read -ra dirs <<< "$hidden"
  for d in "${dirs[@]}"; do
    [ -d "$d" ] || { echo "not present, nothing to hide: $d"; continue; }
    mount -t tmpfs -o ro,size=4k,mode=0555 hidden "$d"
    [ -z "$(ls -A "$d")" ] || { echo "could not hide $d" >&2; exit 97; }
    echo "hidden: $d"
  done
  exec strace -f -qq -e trace=open,openat,openat2 -o "$trace" -- "$@"
' isolate "$trace" "$hidden" "$@"
