#!/bin/sh
# Download INPE PRODES Legal Amazon deforestation rates and the state names from
# the TerraBrasilis dashboard into archive/. The rates file is named after the
# latest year (rates2026.json): read the name from the dashboard's code.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
base=https://terrabrasilis.dpi.inpe.br/app/prodes/dashboard/deforestation/files
app=$(curl -fsSL -A "$ua" https://terrabrasilis.dpi.inpe.br/app/dashboard/deforestation/biomes/legal_amazon/rates | grep -o '/app/dashboard/deforestation/app\.[0-9a-f]*\.js' | head -1)
rates=$(curl -fsSL -A "$ua" "https://terrabrasilis.dpi.inpe.br$app" | grep -o 'rates[0-9]\{4\}\.json' | head -1)
curl -fsSL -A "$ua" "$base/$rates" -o "archive/$rates"
curl -fsSL -A "$ua" "$base/config/loinames/prodes_legal_amazon.json" -o archive/loinames-prodes_legal_amazon.json
