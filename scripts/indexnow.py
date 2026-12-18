"""Tell Bing, Yandex and other IndexNow search engines which pages changed (free, no account). The key file at the site root
proves we own nyfjord.com. Usage after publishing: python3 scripts/indexnow.py [all | <path> ...]  (default: pages changed in the last commit)."""
import glob, json, os, re, subprocess, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = os.path.basename(next(f for f in glob.glob(os.path.join(ROOT, "*.txt")) if re.fullmatch(r"[0-9a-f]{32}\.txt", os.path.basename(f))))[:-4]
SITE = "https://nyfjord.com/"
def to_url(p): return SITE + (p[:-len("index.html")] if p.endswith("index.html") else p)
args = sys.argv[1:]
if args == ["all"]:
    urls = re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(ROOT, "sitemap.xml")).read())
elif args:
    urls = [to_url(a) for a in args]
else:
    changed = subprocess.run(["git", "-C", ROOT, "diff", "--name-only", "HEAD~1", "HEAD"], capture_output=True, text=True).stdout.split()
    urls = [to_url(p) for p in changed if p.endswith(".html") and "privacy" not in p]
if not urls: sys.exit("nothing to submit")
body = json.dumps({"host": "nyfjord.com", "key": KEY, "keyLocation": f"{SITE}{KEY}.txt", "urlList": urls[:10000]}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(f"IndexNow: {len(urls)} URLs → HTTP {r.status}")
