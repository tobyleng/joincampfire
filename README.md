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

- `apple-review`: the full company site (services, work, process, team, company details for Cracked Marketing LLC,
  privacy and terms), built for Apple Developer Program enrollment review.
- `one-screen-live`: the one-screen site that was live before (logo, Work with Us, founders, brands).
  To go back to it after Apple approves: `git checkout main && git checkout one-screen-live -- index.html && ./deploy.sh`
  (the legal pages can stay; link them from the footer).
