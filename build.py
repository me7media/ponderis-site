#!/usr/bin/env python3
"""Збирає статичний сайт: src/*.html (фрагменти) + site.config.json -> dist/<page>/index.html.
Використання: python3 build.py            (чернетка, лишає [ПЛЕЙСХОЛДЕРИ])
              python3 build.py --release  (відмовляється збирати, поки є [ПЛЕЙСХОЛДЕРИ])"""
import json, re, sys, shutil
from pathlib import Path
root = Path(__file__).parent
cfg = json.loads((root/"site.config.json").read_text(encoding="utf-8"))
pages = {  # slug -> (файл, заголовок, клас сторінки)
 "": ("index.html", "ponderis.app: digital products and solutions", "home"),
 "privacy": ("privacy.html", "Privacy Policy", "doc"),
 "terms": ("terms.html", "Terms of Use", "doc"),
 "support": ("support.html", "Support", "doc"),
 "ponderis": ("ponderis.html", "Ponderis: Decision Journal for iPhone", "app"),
 "uk/ponderis": ("ponderis.uk.html", "Ponderis: щоденник рішень для iPhone", "app"),
}
layout = (root/"src"/"_layout.html").read_text(encoding="utf-8")
cfg["APP_STORE_BADGE"] = (f'<p><a href="{cfg["APP_STORE_URL"]}">Download on the App Store</a></p>' if cfg.get("APP_STORE_URL")
                          else '<p class="muted">Coming soon to the App Store for iPhone.</p>')
cfg["APP_STORE_BADGE_EN"] = (f'<p><a class="btn primary" href="{cfg["APP_STORE_URL"]}">Download on the App Store</a></p>' if cfg.get("APP_STORE_URL") else '<p><span class="status">Coming soon to the App Store for iPhone</span></p>')
cfg["APP_STORE_BADGE_UK"] = (f'<p><a class="btn primary" href="{cfg["APP_STORE_URL"]}">Завантажити в App Store</a></p>' if cfg.get("APP_STORE_URL") else '<p><span class="status">Незабаром в App Store для iPhone</span></p>')
def fill(s): return re.sub(r"\{\{(\w+)\}\}", lambda m: str(cfg.get(m.group(1), m.group(0))), s)
dist = root/"dist"
if dist.exists(): shutil.rmtree(dist)
dist.mkdir()
left = set()
for slug,(file,title,cls) in pages.items():
    body = (root/"src"/file).read_text(encoding="utf-8")
    html = fill(layout.replace("{{LANG}}", "uk" if slug.startswith("uk/") else "en").replace("{{TITLE}}", title).replace("{{PAGECLASS}}", cls).replace("{{BODY}}", body))
    left |= set(re.findall(r"\[[A-Z][A-Z /,.\-]+\]", html))
    out = dist/slug/"index.html" if slug else dist/"index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html, encoding="utf-8")
shutil.copy(root/"src"/"style.css", dist/"style.css")
shutil.copytree(root/"src"/"assets", dist/"assets")
(dist/"CNAME").write_text(cfg["DOMAIN"]+"\n")
(dist/".nojekyll").write_text("")
(dist/"404.html").write_text(fill(layout.replace("{{LANG}}","en").replace("{{TITLE}}","Page not found").replace("{{PAGECLASS}}","doc").replace("{{BODY}}","<h1>Page not found</h1><p><a href=\"/\">Back to the home page</a></p>")), encoding="utf-8")
print("Зібрано в", dist)
if left:
    print("ЛИШИЛИСЬ плейсхолдери:", ", ".join(sorted(left)))
    if "--release" in sys.argv: sys.exit("Заповніть site.config.json перед публікацією")
