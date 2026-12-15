#!/usr/bin/env python3
"""Download every Wikimedia Commons photo the site uses into images/photos/.

    python3 tools/fetch_photos.py            # fetch missing photos, refresh licences
    python3 tools/fetch_photos.py --force    # re-download everything
    python3 tools/fetch_photos.py --report   # only rewrite PHOTO-LICENSES.md (no network)

Finds the photos in tools/countries.py and tools/blog_posts.py (any dict with a "file") and in the
homepage hero slides in index.html. For each one it saves two web-sized JPEGs:

    images/photos/<name>.jpg         1920 px wide (heroes, full-screen slides)
    images/photos/<name>-1200.jpg    1200 px wide (cards, sample trips, stories)

and records the photographer and licence from Commons in tools/photos.json.
It also writes PHOTO-LICENSES.md, which says which photos can go in ads.
build_pages.py uses the local copy whenever it exists.

Commons rate-limits: licences come from one batched API query per 50 photos,
and downloads use upload.wikimedia.org thumbnails with a pause between them.
Needs Pillow (pip install pillow).
"""
import html
import io
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import countries  # noqa: E402
import blog_posts  # noqa: E402

PHOTO_DIR = os.path.join(ROOT, "images", "photos")
META = os.path.join(ROOT, "tools", "photos.json")
REPORT = os.path.join(ROOT, "PHOTO-LICENSES.md")
API = "https://commons.wikimedia.org/w/api.php"
# Wikimedia's robot policy wants a contact in the User-Agent; set COMMONS_CONTACT to an
# email or URL to add one. Without it, Commons may throttle hard (HTTP 429).
UA = "site-photo-fetch/1.0" + (f" ({os.environ['COMMONS_CONTACT']})" if os.environ.get("COMMONS_CONTACT") else "")
SIZES = ((1920, "", 82), (1200, "-1200", 80))  # width, suffix, JPEG quality
PAUSE = 8  # seconds between downloads


def local_name(file):
    """'Hvar grad.JPG' -> 'hvar-grad'. Used by build_pages.py too."""
    base = os.path.splitext(file)[0]
    base = unicodedata.normalize("NFKD", base.replace("ß", "ss")).encode("ascii", "ignore").decode()
    base = re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")
    return base[:80].rstrip("-")


def known_photos():
    """file -> the photo's dict in countries.py (author and licence were checked by hand)."""
    out = {}

    def walk(o):
        if isinstance(o, dict):
            if "file" in o:
                out.setdefault(o["file"], o)
            for v in o.values():
                walk(v)
        elif isinstance(o, (list, tuple)):
            for v in o:
                walk(v)

    for mod in (countries, blog_posts):
        for k in sorted(dir(mod)):
            if k.isupper():
                walk(getattr(mod, k))
    return out


def fallback_meta(f, known):
    """Licence info from countries.py, for when Commons can't be reached."""
    d = known.get(f, {})
    lic = d.get("license", "")
    return {"file": f, "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(f.replace(" ", "_")),
            "author": d.get("author", ""), "license": lic,
            "license_url": countries.LICENSES.get(lic, ""), "restrictions": "",
            "local": f"images/photos/{local_name(f)}.jpg"}


def site_files():
    """Every Commons file name used on the site, in a stable order."""
    found = []

    def walk(o):
        if isinstance(o, dict):
            if "file" in o and o["file"] not in found:
                found.append(o["file"])
            for v in o.values():
                walk(v)
        elif isinstance(o, (list, tuple)):
            for v in o:
                walk(v)

    for mod in (countries, blog_posts):
        for k in sorted(dir(mod)):
            if k.isupper():
                walk(getattr(mod, k))
    s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    for m in re.findall(r"Special:FilePath/([^?'\"&]+)", s):
        f = urllib.parse.unquote(m).replace("_", " ")
        if f not in found:
            found.append(f)
    return found


def get(url, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                raise
            wait = int(e.headers.get("Retry-After") or 0) or 20 * (i + 1)
            print(f"  rate-limited, waiting {wait}s")
            time.sleep(wait)


def strip(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def thumb_urls(ii):
    """Where to get a ~1920 px copy, best first. Commons only serves standard thumbnail
    widths, and its own thumburl can point at thumb.wikimedia.org, which isn't reachable
    from everywhere, so also try the same thumbnail on upload.wikimedia.org."""
    url, out = ii["url"].split("?")[0], []
    if ii["width"] > 1920:
        name = url.rsplit("/", 1)[1]
        base = url.replace("/wikipedia/commons/", "/wikipedia/commons/thumb/", 1)
        if ii.get("thumburl"):
            out.append(ii["thumburl"].split("?")[0].replace("//thumb.wikimedia.org/", "//upload.wikimedia.org/"))
        out += [f"{base}/1920px-{name}", f"{base}/3840px-{name}"]
    out.append(url)
    return out


def commons_info(files):
    """Licence, author and a 1920 px thumbnail URL for each file, 50 per request."""
    out = {}
    for i in range(0, len(files), 50):
        chunk = files[i:i + 50]
        q = urllib.parse.urlencode({
            "action": "query", "format": "json", "formatversion": "2", "prop": "imageinfo",
            "iiprop": "url|size|extmetadata", "iiurlwidth": "1920",
            "titles": "|".join("File:" + f for f in chunk)})
        data = json.loads(get(API + "?" + q))
        norm = {n["to"]: n["from"] for n in data["query"].get("normalized", [])}
        for p in data["query"]["pages"]:
            name = norm.get(p["title"], p["title"])[5:]
            if "imageinfo" not in p:
                print("NOT ON COMMONS:", name)
                continue
            ii = p["imageinfo"][0]
            em = ii.get("extmetadata", {})
            v = lambda k: strip(em.get(k, {}).get("value", ""))  # noqa: E731
            out[name] = {
                "file": name,
                "page": ii["descriptionurl"].split("?")[0],
                "thumbs": thumb_urls(ii),
                "width": ii["width"], "height": ii["height"],
                "author": v("Artist"),
                "credit": v("Credit"),
                "license": v("LicenseShortName"),
                "license_url": v("LicenseUrl"),
                "attribution_required": v("AttributionRequired").lower() == "true",
                "restrictions": v("Restrictions"),
            }
        if i + 50 < len(files):
            time.sleep(PAUSE)
    return out


def ad_use(m):
    """Can this photo run in an ad with no credit next to it?"""
    lic = m["license"].lower()
    if lic in ("cc0", "public domain") or lic.startswith("pd") or "public domain" in lic:
        return "safe"
    if "by-sa" in lic or "free art" in lic or "lal" in lic:
        return "share-alike"
    if "by" in lic:
        return "attribution"
    return "check"


def save_sizes(data, name):
    from PIL import Image  # only needed when downloading

    im = Image.open(io.BytesIO(data))
    im = im.convert("RGB")
    for width, suffix, q in SIZES:
        out = im
        if im.width > width:
            out = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        out.save(os.path.join(PHOTO_DIR, name + suffix + ".jpg"), "JPEG",
                 quality=q, optimize=True, progressive=True)


def report(meta, files):
    groups = {"safe": [], "attribution": [], "share-alike": [], "check": []}
    for f in files:
        if f in meta:
            groups[ad_use(meta[f])].append(meta[f])
    lines = [
        "# Photo licences",
        "",
        "Generated by `tools/fetch_photos.py` from Wikimedia Commons. Every photo the site uses",
        f"({sum(len(g) for g in groups.values())} in all) is saved in `images/photos/` (1920 px, plus a `-1200` copy).",
        "The website credits all of them on `/credits/`, which satisfies every licence below.",
        "",
        "## Using them in ads (Google Ads and similar)",
        "",
        "Image ads have nowhere to put a photo credit, so only the first group is safe to use as-is.",
        "",
        "- **Safe for ads (public domain / CC0):** no credit needed. Use freely, edits and crops included.",
        "- **CC BY (credit required):** usable only if the ad itself shows the credit",
        "  (photographer, licence, link). In practice, don't use these in image ads.",
        "- **CC BY-SA / Free Art License (credit + share-alike):** same credit rule, and an edited",
        "  version (crop, text overlay, filter) would have to be released under the same licence.",
        "  Don't use these in ads.",
        "",
        "Even public-domain photos can show trademarks or recognisable people; check the",
        "\"Restrictions\" column. For ads, our own footage or licensed stock (or photos from our",
        "planners, with written permission) is the safer route.",
        "",
    ]
    titles = {"safe": "Safe for ads (public domain / CC0)",
              "attribution": "CC BY: credit required, not for image ads",
              "share-alike": "CC BY-SA / Free Art License: credit + share-alike, not for ads",
              "check": "Unclear licence: check the file page"}
    for k in ("safe", "attribution", "share-alike", "check"):
        g = groups[k]
        if not g:
            continue
        lines += [f"## {titles[k]} ({len(g)})", "",
                  "| Photo | Local file | Author | Licence | Restrictions |",
                  "|---|---|---|---|---|"]
        for m in g:
            cell = lambda s: (s or "").replace("|", "\\|")  # noqa: E731
            lic = f"[{cell(m['license'])}]({m['license_url']})" if m["license_url"] else cell(m["license"])
            lines.append(f"| [{cell(m['file'])}]({m['page']}) | `images/photos/{local_name(m['file'])}.jpg` "
                         f"| {cell(m['author'])[:80]} | {lic} | {cell(m['restrictions'])} |")
        lines.append("")
    open(REPORT, "w", encoding="utf-8").write("\n".join(lines))
    print("wrote PHOTO-LICENSES.md:", {k: len(v) for k, v in groups.items()})


def main():
    force = "--force" in sys.argv
    os.makedirs(PHOTO_DIR, exist_ok=True)
    files = site_files()
    names = [local_name(f) for f in files]
    assert len(set(names)) == len(names), "two photos map to the same local name"
    print(len(files), "photos on the site")
    old = json.load(open(META, encoding="utf-8")) if os.path.exists(META) else {}
    if "--report" in sys.argv:  # no network: rebuild PHOTO-LICENSES.md only
        known = known_photos()
        report({f: old.get(f) or fallback_meta(f, known) for f in files}, files)
        return
    info = commons_info(files)
    meta = {}
    first = True
    for f in files:
        if f not in info:
            continue
        m = dict(info[f])
        thumbs = m.pop("thumbs")
        name = local_name(f)
        m["local"] = f"images/photos/{name}.jpg"
        meta[f] = m
        have = all(os.path.exists(os.path.join(PHOTO_DIR, name + s + ".jpg")) for _, s, _ in SIZES)
        if have and not force:
            continue
        if not first:
            time.sleep(PAUSE)
        first = False
        print("downloading", f)
        for i, url in enumerate(thumbs):
            try:
                save_sizes(get(url), name)
                break
            except (urllib.error.URLError, OSError) as e:
                print("  ", url, "->", e)
                if i == len(thumbs) - 1:
                    raise
                time.sleep(PAUSE)
    meta.update({k: v for k, v in old.items() if k not in meta and k in files})
    with open(META, "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")
    report(meta, files)


if __name__ == "__main__":
    main()
