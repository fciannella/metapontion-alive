#!/usr/bin/env bash
# Text-recognise a scanned PDF page by page with the macOS Vision framework
# (German, English and Italian), keeping the columns of each page apart.
#
# Usage: scripts/ocr_pdf.sh <pdf> <out_dir> [first_page] [last_page]
#
# Writes <out_dir>/p-NNN.txt, one file per PDF page. Page images go to a
# temporary folder and are deleted afterwards. Needs macOS with swiftc, and
# pdftoppm and pdfinfo (poppler). Used here for the scan of Mertens 2006,
# whose embedded text layer is too poor to search.
set -eu

PDF="$1"; OUT="$2"
FIRST="${3:-1}"
LAST="${4:-$(pdfinfo "$PDF" | awk '/^Pages:/ {print $2}')}"
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$OUT" "$WORK/pages"

swiftc -O "$HERE/ocr.swift" -o "$WORK/ocr"

for ((s = FIRST; s <= LAST; s += 20)); do
  e=$((s + 19)); [ "$e" -gt "$LAST" ] && e="$LAST"
  pdftoppm -f "$s" -l "$e" -r 200 -jpeg "$PDF" "$WORK/pages/p"
  "$WORK/ocr" "$OUT" "$WORK"/pages/p-*.jpg
  rm -f "$WORK"/pages/p-*.jpg
  echo "pages $s-$e done"
done
