#!/usr/bin/env bash
# Usage: inventory.sh <src-dir>
# Prints a size/complexity table for every .vue file, then function names
# that are defined in more than one file (candidates for extraction).
set -euo pipefail
dir="${1:-client/src}"
[ -d "$dir" ] || { echo "not a directory: $dir" >&2; exit 1; }

printf "%-48s %6s %6s %6s %6s %5s %5s %5s %5s %5s\n" FILE LINES TMPL SCRIPT STYLE VFOR WATCH COMP REF LSTN
find "$dir" -name '*.vue' | sort | while read -r f; do
  # Block sizes: count lines between the opening and closing tag of each block.
  block() { awk -v tag="$1" '$0 ~ "^<"tag"([ >]|$)" {on=1; next} $0 ~ "^</"tag">" {on=0} on {n++} END {print n+0}' "$f"; }
  cnt() { grep -o "$1" "$f" | wc -l | tr -d ' '; }
  printf "%-48s %6s %6s %6s %6s %5s %5s %5s %5s %5s\n" "${f#$dir/}" \
    "$(wc -l < "$f" | tr -d ' ')" "$(block template)" "$(block script)" "$(block style)" \
    "$(cnt 'v-for')" "$(cnt 'watch(')" "$(cnt 'computed(')" "$(cnt 'ref(')" "$(cnt 'addEventListener')"
done | sort -k2 -rn | { read -r header; echo "$header"; cat; }

echo
echo "Names defined more than once (includes plain variables; look for functions like formatDate, translateCategory)"
# macOS sed has no \s, so use [[:space:]]; -o with a capture needs sed, not grep.
grep -rhE "^[[:space:]]*(const|function)[[:space:]]+[A-Za-z0-9_]+[[:space:]]*(=|\()" "$dir" --include='*.vue' --include='*.js' \
  | sed -E 's/^[[:space:]]*(const|function)[[:space:]]+([A-Za-z0-9_]+).*/\2/' | sort | uniq -c \
  | awk '$1>1 {print $2": "$1" definitions"}' | sort -t: -k2 -rn | head -20
