# ponderis.app

Static website: home, product page (English and Ukrainian), Privacy Policy, Terms of Use and Support.

## Build

```
python3 build.py            # draft build into dist/
python3 build.py --release  # refuses to build while placeholders remain
```

No dependencies besides Python 3. The site is published to GitHub Pages by `.github/workflows/pages.yml` on every push to `main`.

Site data (name, address, contact email) lives in `site.config.json`; page content in `src/`.
