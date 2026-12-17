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
