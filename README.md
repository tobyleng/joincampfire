# Campfire website

Live at https://joincampfire.co

- `index.html`: the home page (styles and script inline)
- `privacy/index.html`, `terms/index.html`: the Privacy Policy and Terms of Use
- `assets/`: logo, icons, photos, videos, plus `site.css` and `site.js` shared by every page
- `build.sh`: wraps each page into a full HTML document in `dist/`
- `deploy.sh`: builds and publishes `dist/` to the `gh-pages` branch, which GitHub Pages serves

To publish changes: commit to `main`, then run `./deploy.sh`.
To preview locally: `sh build.sh && python3 -m http.server 4317 --directory dist`

## Branches

- `main`: what's live. The one-screen home page (logo, Work with Us, founders, brands), plus `/privacy/` and `/terms/`,
  which stay up so apps published under Cracked Marketing LLC have a privacy policy URL.
- `apple-review`: the full company site (services, work, process, team, Cracked Marketing LLC company record) that was
  live from 2026-12-10 until Apple approved the developer enrollment. To bring it back:
  `git checkout apple-review -- index.html && ./deploy.sh`
- `one-screen-live`: the one-screen site as it was before the Apple review.
