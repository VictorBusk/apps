"""Moves the site from victorbusk.github.io/apps to nyfjord.com in one go (run on the day the domain points here):
rewrites every absolute URL (canonicals, sitemap, robots, JSON-LD, privacy texts), writes CNAME for GitHub Pages and
regenerates sitemap.xml. The old github.io addresses then redirect automatically, so the apps keep fetching their rates.
Usage: python3 scripts/switch_domain.py [--apply]   (without --apply it only reports what would change)
Company details, any time:  python3 scripts/switch_domain.py --cvr 12345678 --email hello@nyfjord.com
  (writes the CVR into build.py and site.js, swaps the contact address on every page, and rebuilds)"""
import os, sys, glob, re, subprocess
OLD, NEW = "https://victorbusk.github.io/apps/", "https://nyfjord.com/"
BARE_OLD, BARE_NEW = "victorbusk.github.io/apps/", "nyfjord.com/"  # addresses written out in privacy texts
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
apply = "--apply" in sys.argv
def arg(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None
cvr, email = arg("--cvr"), arg("--email")
if cvr or email:
    if cvr:
        b = f"{root}/scripts/build.py"; t = open(b).read()
        open(b, "w").write(re.sub(r'"cvr": [^}]+}', f'"cvr": "{cvr}"}}', t, count=1))
        j = f"{root}/assets/site.js"; t = open(j).read()
        open(j, "w").write(re.sub(r"const CVR = [^;]+;", f"const CVR = '{cvr}';", t, count=1))
    if email:
        user, domain = email.split("@")
        for path in glob.glob(f"{root}/**/*", recursive=True):
            if not path.endswith((".html", ".js", ".py", ".json")): continue
            t = open(path, encoding="utf-8").read()
            n = t.replace("contact.nyfjord+feedback@gmail.com", f"feedback@{domain}").replace("contact.nyfjord@gmail.com", email)
            if n != t: open(path, "w", encoding="utf-8").write(n)
    subprocess.run([sys.executable, f"{root}/scripts/build.py"], check=True)
    print("company details updated – check the feedback@ address exists before going live")
    sys.exit(0)
changed = 0
for path in glob.glob(f"{root}/**/*", recursive=True):
    if not path.endswith((".html", ".json", ".xml", ".txt", ".js", ".webmanifest")) or "/scripts/" in path: continue
    text = open(path, encoding="utf-8").read()
    if "victorbusk.github.io/apps" in text:
        changed += 1
        print(f"{text.count('victorbusk.github.io/apps'):3} × {os.path.relpath(path, root)}")
        if apply: open(path, "w", encoding="utf-8").write(text.replace(OLD, NEW).replace(BARE_OLD, BARE_NEW).replace("victorbusk.github.io/apps", "nyfjord.com"))
pages = ["", "da/", "beregnere/", "nettoloen/", "feriepenge/", "fribeloeb/", "barsel/", "packed/", "packed/pakkeliste.html",
         "packed/app.html", "trippilot/", "nettoloen/app.html", "barsel/info.html", "fribeloeb/info.html",
         "guide/", "guide/barsel-2027/", "guide/loen-efter-skat-2027/", "guide/su-fribeloeb-2027/", "guide/feriepenge/", "press/"]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
          "".join(f"<url><loc>{NEW}{p}</loc></url>\n" for p in pages) + "</urlset>\n"
if apply:
    open(f"{root}/sitemap.xml", "w").write(sitemap)
    open(f"{root}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {NEW}sitemap.xml\n")
    open(f"{root}/CNAME", "w").write("nyfjord.com\n")
print(f"{changed} files {'updated' if apply else 'would change'}; sitemap, robots.txt and CNAME {'written' if apply else 'would be written'}.")
