"""Moves the site from victorbusk.github.io/apps to nyfjord.com in one go (run on the day the domain points here):
rewrites every absolute URL (canonicals, sitemap, robots, JSON-LD, privacy texts), writes CNAME for GitHub Pages and
regenerates sitemap.xml. The old github.io addresses then redirect automatically, so the apps keep fetching their rates.
Usage: python3 scripts/switch_domain.py [--apply]   (without --apply it only reports what would change)"""
import os, sys, glob
OLD, NEW = "https://victorbusk.github.io/apps/", "https://nyfjord.com/"
BARE_OLD, BARE_NEW = "victorbusk.github.io/apps/", "nyfjord.com/"  # addresses written out in privacy texts
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
apply = "--apply" in sys.argv
changed = 0
for path in glob.glob(f"{root}/**/*", recursive=True):
    if not path.endswith((".html", ".json", ".xml", ".txt", ".js", ".webmanifest")) or "/scripts/" in path: continue
    text = open(path, encoding="utf-8").read()
    if BARE_OLD in text:
        changed += 1
        print(f"{text.count(BARE_OLD):3} × {os.path.relpath(path, root)}")
        if apply: open(path, "w", encoding="utf-8").write(text.replace(OLD, NEW).replace(BARE_OLD, BARE_NEW))
pages = ["", "beregnere/", "nettoloen/", "feriepenge/", "fribeloeb/", "barsel/", "packed/", "packed/pakkeliste.html", "trippilot/",
         "fribeloeb/info.html", "barsel/info.html"]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
          "".join(f"<url><loc>{NEW}{p}</loc></url>\n" for p in pages) + "</urlset>\n"
if apply:
    open(f"{root}/sitemap.xml", "w").write(sitemap)
    open(f"{root}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {NEW}sitemap.xml\n")
    open(f"{root}/CNAME", "w").write("nyfjord.com\n")
print(f"{changed} files {'updated' if apply else 'would change'}; sitemap, robots.txt and CNAME {'written' if apply else 'would be written'}.")
