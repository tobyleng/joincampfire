#!/bin/sh
# Builds a standalone, deployable copy of the site into dist/ (adds the document skeleton the artifact host normally provides).
# Each page below is a fragment (title, meta, styles, body); this wraps it into a full HTML document at the same path in dist/.
cd "$(dirname "$0")"
mkdir -p dist
rm -rf dist/assets dist/privacy dist/terms && cp -R assets dist/assets
for page in index.html privacy/index.html terms/index.html; do
  mkdir -p "dist/$(dirname "$page")"
  {
    printf '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    cat "$page"
    printf '\n</html>\n'
  } > "dist/$page"
done
echo "joincampfire.co" > dist/CNAME
echo "built dist/"
