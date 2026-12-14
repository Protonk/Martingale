#!/bin/sh
# Fetch only the Mathlib modules used by the dial and check every local theorem.
set -eu
cd "$(dirname "$0")/../formal"
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-3}"
soft=$(ulimit -Sn)
hard=$(ulimit -Hn)
if [ "$soft" != unlimited ] && [ "$soft" -lt 16384 ]; then
    if [ "$hard" = unlimited ] || [ "$hard" -ge 16384 ]; then ulimit -Sn 16384; fi
fi
if [ "${1:-}" != "--offline" ]; then
    imports=$(awk '$1 == "import" && $2 ~ /^Mathlib[.]/ {print $2}' Widdershins/*.lean Communication.lean | sort -u)
    lake exe cache get $imports
fi
lake --wfail build Communication
lake env leanchecker -v Communication
if types=$(lake env lean -DwarningAsError=true Statements.lean); then
    echo "Checked the names in Statements.lean against the compiled module."
else
    printf '%s\n' "$types" >&2
    exit 1
fi
