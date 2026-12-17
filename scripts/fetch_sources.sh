#!/usr/bin/env bash
# Download the open-access sources listed in docs/metapontion/SOURCES.md into
# Research/sources/ and extract plain text into Research/text/.
#
# Usage: scripts/fetch_sources.sh [project_root]
#
# The files are reading copies of other people's publications. Research/ is ignored
# by git: do not commit or redistribute what this script downloads.
# Needs curl; pdftotext (poppler) is optional and only used for the text extraction.
set -u

ROOT="${1:-$(cd "$(dirname "$0")/.." && pwd)}"
SRC="$ROOT/Research/sources"
TXT="$ROOT/Research/text"
mkdir -p "$SRC" "$TXT"

UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
failed=0

get() {  # get <file name> <url>
  local out="$SRC/$1"
  if [ -s "$out" ]; then
    echo "have    $1"
    return
  fi
  local code
  code=$(curl -sS -L --max-time 300 -A "$UA" -o "$out" -w "%{http_code}" "$2") || code="000"
  if [ "$code" = "200" ] && [ -s "$out" ]; then
    echo "fetched $1"
  else
    echo "FAILED  $1 (HTTP $code)  $2"
    rm -f "$out"
    failed=$((failed + 1))
  fi
}

get conte-iscrizioni-arcaiche-metaponto.pdf      "https://unitesi.unive.it/bitstream/20.500.14247/7407/1/860496-1247067.pdf"
get sassu-2013-thiasos-metaponto.pdf             "https://www.thiasos.eu/wp-content/uploads/2013/03/01-13-Sassu-Metaponto.pdf"
get lasaponara-archcalc18.pdf                    "https://www.archcalc.cnr.it/indice/PDF18/10_Lasaponara.pdf"
get desiena-gabellone-chnt17.pdf                 "https://archiv.chnt.at/wp-content/uploads/eBook_CHNT17_Gabellone.pdf"
get npj-heritage-2025-ar-holograms.pdf           "https://www.nature.com/articles/s40494-025-02189-6.pdf"
get quacma2-2023.pdf                             "https://acma-digitale.it/downloads/QuACMA2.pdf"
get quacma-terrecotte-2025.pdf                   "https://acma-digitale.it/pub/index.php/QuACMA/article/download/63/61/175"
get destefano-2020-thiasos-san-biagio.pdf        "https://www.thiasos.eu/wp-content/uploads/2020/04/09-2020-De-Stefano-1.pdf"
get gioia-2020-jom-geoarchaeology-metaponto.pdf  "https://iris.cnr.it/retrieve/e691b098-ad54-4bab-83b6-cf5f79e09b17/prod_412923-doc_197927.pdf"
get arcait-ekklesiasterion-phases.jpg            "https://www.arcait.it/wp-content/uploads/2014/05/Metaponto_17-mod2-1024x427.jpg"
get arcait-tavole-palatine-panel.jpg             "https://www.arcait.it/wp-content/uploads/2014/05/Metaponto_252-494x1024.jpg"
get arcait-gallery.html                          "https://www.arcait.it/gallery/metaponto/"
get man-metaponto-03.html                        "https://man-metaponto.cultura.gov.it/03.html"
get perseus-aa247-ekklesiasterion.html           "https://perseus-aa.github.io/items/aa_247.html"
get perseus-aa248-tavole-palatine.html           "https://perseus-aa.github.io/items/aa_248.html"
get perseus-aa249-temple-b.html                  "https://perseus-aa.github.io/items/aa_249.html"
get perseus-aa250-temple-c.html                  "https://perseus-aa.github.io/items/aa_250.html"
get perseus-aa251-temple-d.html                  "https://perseus-aa.github.io/items/aa_251.html"
get perseus-aa252-temple-a-apollo.html           "https://perseus-aa.github.io/items/aa_252.html"
get mendeley-dataset.json                        "https://data.mendeley.com/public-api/datasets/ydpn8xnx24"
# OpenStreetMap extract of the urban archaeological park (ODbL, (c) OpenStreetMap contributors)
get osm-park-extract.osm                         "https://api.openstreetmap.org/api/0.6/map?bbox=16.8170,40.3795,16.8320,40.3885"

if command -v pdftotext >/dev/null 2>&1; then
  for f in "$SRC"/*.pdf; do
    [ -e "$f" ] || continue
    name="$(basename "${f%.pdf}")"
    case "$name" in
      gioia-*) pdftotext "$f" "$TXT/$name.txt" ;;          # two-column: plain mode reads better
      *)       pdftotext -layout "$f" "$TXT/$name.txt" ;;
    esac
  done
  echo "text extracted to Research/text/"
else
  echo "pdftotext not found: skipped text extraction (install poppler)"
fi

echo "done; $failed download(s) failed"
[ "$failed" -eq 0 ]
