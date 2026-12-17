#!/usr/bin/env bash
# Render the plan and reconstruction pages referred to in docs/metapontion/ from the
# PDFs in Research/sources/ into Research/figures/. Run scripts/fetch_sources.sh first.
#
# Usage: scripts/render_figures.sh [project_root]
#
# The renders reproduce other people's drawings. Research/ is ignored by git: use them
# as reference only and do not commit or redistribute them. Needs pdftoppm (poppler).
set -u

ROOT="${1:-$(cd "$(dirname "$0")/.." && pwd)}"
SRC="$ROOT/Research/sources"
FIG="$ROOT/Research/figures"
mkdir -p "$FIG"

page() {  # page <pdf> <pdf page number> <dpi> <output name>
  if [ ! -s "$SRC/$1" ]; then
    echo "missing $1"
    return
  fi
  pdftoppm -f "$2" -l "$2" -r "$3" -png -singlefile "$SRC/$1" "$FIG/$4" && echo "rendered $4.png"
}

C=conte-iscrizioni-arcaiche-metaponto.pdf
page "$C" 31 130 conte-fig1-asty-late7th-carter2011
page "$C" 36 130 conte-fig2-plan-580-560-destefano
page "$C" 39 130 conte-fig3-chora-630-560
page "$C" 42 130 conte-fig4-street-grid-mertens2006
page "$C" 43 130 conte-fig5-plan-560-510-destefano
page "$C" 46 130 conte-fig6-chora-560-510
page "$C" 50 130 conte-fig7-plan-510-460-destefano
page "$C" 54 130 conte-fig8-city-3rd-c-carter2011

S=sassu-2013-thiasos-metaponto.pdf
page "$S" 6  130 sassu-fig1-sanctuary-plan-mertens2006
page "$S" 14 130 sassu-fig6-sanctuary-reconstruction-argoi-lithoi

G=desiena-gabellone-chnt17.pdf
for p in 5 6 7 8 9; do
  page "$G" "$p" 90 "desiena-gabellone-p$p-4thc-model"
done

page lasaponara-archcalc18.pdf 34 110 lasaponara-fig16-site-a-cropmarks
page quacma2-2023.pdf 195 110 quacma2-p195-tavole-palatine-sanctuary-excavation-areas
page quacma2-2023.pdf 198 110 quacma2-p198-tavole-palatine-trench
page npj-heritage-2025-ar-holograms.pdf 3 100 npj2025-p3-temple-a-hologram-and-park
page npj-heritage-2025-ar-holograms.pdf 5 100 npj2025-p5-temple-a-ruins-vs-reconstruction

# The two plans measured in docs/metapontion/PLAN-REGISTRATION.md, at their native
# resolution (200 ppi, stored rotated a quarter turn):
#   conte-native-000.jpg = fig. 4, whole-city street grid (PDF p. 42)
#   conte-native-001.jpg = fig. 5, sanctuary and agora 560-510 (PDF p. 43)
if [ -s "$SRC/$C" ]; then
  pdfimages -j -f 42 -l 43 "$SRC/$C" "$FIG/conte-native" && echo "extracted conte-native-000.jpg and conte-native-001.jpg"
fi

# Mertens 2006 is not open access and is not fetched. If a scan has been placed at
# Research/sources/mertens-2006-staedte-und-bauten-der-westgriechen.pdf, render the
# Metapontum drawings cited in the documents (PDF page = printed page + 1).
M=mertens-2006-staedte-und-bauten-der-westgriechen.pdf
if [ -s "$SRC/$M" ]; then
  page "$M" 48  100 mertens-p047-abb47-city-plan-foundation
  page "$M" 151 100 mertens-p150-abb258-259-roof-edge-b2-entablatures
  page "$M" 152 100 mertens-p151-abb260-plans-a2-b2
  page "$M" 153 100 mertens-p152-abb262-263-a2-elevations
  page "$M" 154 100 mertens-p153-abb265-b2-outer-order
  page "$M" 157 100 mertens-p156-abb270-sanctuary-agora-plan
  page "$M" 158 100 mertens-p157-abb271-phase-plan
  page "$M" 161 100 mertens-p160-abb276-277-city-plan
  page "$M" 162 100 mertens-p161-abb279-agora-plan
  page "$M" 164 100 mertens-p163-abb282-ekklesiasterion-1
  page "$M" 219 100 mertens-p218-abb362-365-tavole-palatine
  page "$M" 297 100 mertens-p296-abb530-temple-d-plan
  page "$M" 302 100 mertens-p301-abb543-544-temple-d-elevations
  page "$M" 304 100 mertens-p303-abb548-549-roofs-early-5th
  page "$M" 336 100 mertens-p335-abb598-ekklesiasterion-2
fi
