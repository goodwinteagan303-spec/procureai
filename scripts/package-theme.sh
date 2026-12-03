#!/usr/bin/env bash
# Builds dist/northbound-theme.zip, ready for Shopify admin > Online Store > Themes > Add theme > Upload zip file.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
rm -f dist/northbound-theme.zip
(cd theme && zip -qr ../dist/northbound-theme.zip assets config layout locales sections snippets templates)
echo "Created dist/northbound-theme.zip"
