"""The blog: blog/index.html and blog/<slug>/index.html, from tools/blog/*.md.

Called by build_pages.py (python3 tools/build_pages.py builds everything).
Which photos go where, internal links and related posts are set in tools/blog_posts.py.
"""
import datetime
import html
import json
import math
import os
import re

from blog_posts import BLOG_POSTS  # noqa: F401 (build_pages.py reads it from here too)

esc = html.escape
PLANNERS = {
    # country slug -> (planner name for the call to action, photo or None)
    "greece": ("Christos", "images/planners/chris-face.jpg"),
    "italy": ("Maria", "images/planners/Maria-Italy.jpg"),
    "croatia": ("Robi", "images/planners/Robi-Croatia.jpg"),
    "portugal": ("Nuno", "images/planners/Nuno-Portugal.jpeg"),
    "spain": ("Mariana", "images/planners/mariana-face.jpg"),
    "france": ("Emilie", "images/planners/Emilie-France.jpeg"),
    "austria": ("Clemens", "images/planners/Clemens-Austria-Hungary-Slovakia.jpg"),
    "hungary": ("Clemens", "images/planners/Clemens-Austria-Hungary-Slovakia.jpg"),
    "switzerland": ("Valentine", "images/planners/Valentine-Switzerland.jpeg"),
    "belgium": ("Mathilde", "images/planners/mathilde-face.jpg"),
    "turkey": ("Koray", "images/planners/Koray-Turkey.jpeg"),
}


def read_post(slug, root):
    text = open(os.path.join(root, "tools", "blog", slug + ".md"), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).split("\n"))
    return meta, text[m.end():].strip()


def inline(t):
    t = esc(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"(?<![\w*])\*(?!\s)(.+?)\*(?!\w)", r"<em>\1</em>", t)


def add_links(md, links):
    """The first time each phrase appears in body text (not a heading, table or existing link), link it."""
    lines = md.split("\n")
    # never inside an [[itinerary]]/[[months]] box, or in the closing paragraph (the CTA card
    # takes its button from the first link there)
    skip, inside = set(), False
    for i, line in enumerate(lines):
        if line.startswith("[[/"):
            inside = False
        if inside or line.startswith("[["):
            skip.add(i)
        if line.startswith("[[") and not line.startswith("[[/"):
            inside = True
    last = max((i for i, l in enumerate(lines) if l.strip()), default=-1)
    skip.add(last)
    for phrase, slug in links:
        for i, line in enumerate(lines):
            if i in skip or line.startswith(("#", "|")) or phrase not in line:
                continue
            # skip a phrase that's already inside [link text]
            pos = line.find(phrase)
            if line.rfind("[", 0, pos) > line.rfind("]", 0, pos):
                continue
            lines[i] = line[:pos] + f"[{phrase}](../{slug}/)" + line[pos + len(phrase):]
            break
        else:
            print("  blog: link text not found:", phrase)
    return "\n".join(lines)


def table_html(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\|[\s|:-]+\|$", l)]
    head, body = rows[0], rows[1:]
    cmp = (" cmp" if head[0] == "" else "") + (" wide" if len(head) >= 4 else "")
    th = "".join(f'<th scope="col">{inline(c)}</th>' for c in head)
    trs = []
    for r in body:
        tds = "".join(f'<td data-label="{esc(head[j])}">{inline(c)}</td>' for j, c in enumerate(r))
        trs.append(f"      <tr>{tds}</tr>")
    return (f'<div class="post-table{cmp}"><table>\n  <thead><tr>{th}</tr></thead>\n  <tbody>\n'
            + "\n".join(trs) + "\n  </tbody>\n</table></div>")


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def facts(line):
    """':: High 23°C | Sea 18 to 19°C | Moderate' -> a row of small fact pills.
    The last pill is the crowd level, coloured calm / busy / peak, unless it has a label
    of its own (Best for ..., Pace ...)."""
    parts = [x.strip() for x in line[2:].split("|")]
    pills = []
    for i, x in enumerate(parts):
        if i == len(parts) - 1 and not x.startswith(("Best for ", "Pace ")):
            low = x.lower()
            level = "peak" if "peak" in low else "calm" if "quiet" in low else "busy"
            pills.append(f'<span class="pill crowd-{level}">{inline(x)}</span>')
        else:
            label, _, value = x.partition(" ")
            pills.append(f'<span class="pill"><small>{esc(label)}</small> {inline(value)}</span>')
    return '<p class="facts">' + "".join(pills) + "</p>"


def itinerary_box(block, photos, planner, prefix, img_src, n=0):
    """[[itinerary]] ... [[/itinerary]] -> the same tabbed itinerary card as the homepage's sample
    trip (css .doc, tabs handled by js/site.js). Lines: "title: ", "meta: ", then per tab
    "== tab label | place | heading", "- when | what | why" stops, optional "note: " and "planb: ".
    photos = one cover photo per tab (the cover swaps when a tab is picked). n = which box on
    the page (0 = first): the second box's tab ids get a "b2-" prefix so ids stay unique."""
    title = meta = ""
    tabs = []
    for line in block.strip().split("\n")[1:-1]:
        if line.startswith("title: "):
            title = line[7:]
        elif line.startswith("meta: "):
            meta = line[6:]
        elif line.startswith("== "):
            label, place, heading = (x.strip() for x in line[3:].split("|"))
            tabs.append({"label": label, "place": place, "heading": heading, "stops": [], "note": "", "planb": ""})
        elif line.startswith("- "):
            when, what, why = (x.strip() for x in (line[2:] + "|").split("|")[:3])
            tabs[-1]["stops"].append((when, what, why))
        elif line.startswith("note: "):
            tabs[-1]["note"] = line[6:]
        elif line.startswith("planb: "):
            tabs[-1]["planb"] = line[7:]
    name, photo = planner
    signer = name or "Your travel planner"
    face = f'<img src="{prefix}{photo}" alt=""/>' if photo else "TP"
    btns, panels = [], []
    pre = f"b{n + 1}-" if n else ""
    for i, t in enumerate(tabs, 1):
        on = i == 1
        im = photos[i - 1] if i <= len(photos) else None
        data = f' data-photo="{esc(img_src(im, 1200, prefix))}" data-alt="{esc(im["alt"])}"' if im else ""
        btns.append(f'<button class="tab" role="tab" aria-selected="{str(on).lower()}" aria-controls="{pre}d{i}" id="{pre}t{i}"'
                    f'{"" if on else " tabindex=\"-1\""}>{esc(t["label"])}</button>')
        lis = "\n".join(f'<li><span class="t-time">{esc(w)}</span><div><div class="t-what">{esc(what)}</div>'
                        + (f'<div class="t-why">{esc(why)}</div>' if why else "") + "</div></li>" for w, what, why in t["stops"])
        extra = (f'<div class="planb"><b>Plan B</b><span>{esc(t["planb"])}</span></div>' if t["planb"] else "")
        extra += (f'<div class="margin-note"><p>{esc(t["note"])}</p><span>— {esc(signer)}</span></div>' if t["note"] else "")
        # the heading may carry <em> for the terracotta word, like the homepage
        heading = esc(t["heading"]).replace("&lt;em&gt;", "<em>").replace("&lt;/em&gt;", "</em>")
        panels.append(f'<div class="day{" active" if on else ""}" role="tabpanel" id="{pre}d{i}" aria-labelledby="{pre}t{i}"{data}{"" if on else " hidden"}>'
                      f'<div class="day-head"><h3>{heading}</h3><span class="day-place">{esc(t["place"])}</span></div>'
                      f'<ol class="timeline">\n{lis}\n</ol>{extra}</div>')
    cover = next((im for im in photos if im), None)  # a tab may have no photo yet (None)
    cover_html = (f'<div class="doc-cover"><img src="{esc(img_src(cover, 1200, prefix))}" alt="{esc(cover["alt"])}" loading="lazy"/></div>'
                  if cover else "")
    return f'''<div class="doc post-doc">
{cover_html}
<div class="doc-top"><div><div class="doc-title">{esc(title)}</div><div class="doc-meta">{esc(meta)}</div></div>
<div class="doc-planner"><span class="face f1">{face}</span>Planned by {esc(signer)}</div></div>
<div class="tabs" role="tablist" aria-label="Itinerary days">{"".join(btns)}</div>
{chr(10).join(panels)}
</div>'''


ARRANGE = "**We can arrange this:**"


def arrange_box(text, ask):
    """A paragraph starting "**We can arrange this:**" -> a card naming what our planners book for
    you (private guides, boat days, drivers, tastings), with a link to the country's enquiry form.
    ask = (href, link text)."""
    href, label = ask
    body = text[len(ARRANGE):].strip()
    return (f'<aside class="arrange"><span class="arrange-label">We can arrange this</span>'
            f'<p>{inline(body[:1].upper() + body[1:])}</p>'
            f'<a class="arrange-link" href="{href}">{esc(label)} <span class="arrow">→</span></a></aside>')


def md_to_html(md, figure, itinerary=None, ask=None):
    """## / ### headings, paragraphs, - and 1. lists, pipe tables. figure(heading) returns
    the <figure> to put right under a heading, or "". [[months]] ... [[/months]] wraps the
    ### blocks between them in a grid of month cards; a ":: a | b | c" line is a row of fact pills.
    ask = (href, link text) for the "We can arrange this" cards."""
    out, in_grid = [], False
    boxes = []
    if itinerary:
        def stash(m):
            boxes.append(itinerary(m.group(0), len(boxes)))
            return f"[[box {len(boxes) - 1}]]"
        md = re.sub(r"\[\[itinerary\]\].*?\[\[/itinerary\]\]", stash, md, flags=re.S)
    for block in re.split(r"\n\s*\n", md.strip()):
        lines = block.split("\n")
        first = lines[0]
        if first.startswith("[[box "):
            out.append(boxes[int(first[6:-2])])
        elif first == "[[months]]":
            out.append('<div class="month-grid">')
            in_grid = True
        elif first == "[[/months]]":
            out.append("</div>")
            in_grid = False
        elif first.startswith("### ") or first.startswith("## "):
            level = 3 if first.startswith("### ") else 2
            text = first[level + 1:]
            rest = "".join(facts(l) if l.startswith(":: ") else f"<p>{inline(l)}</p>" for l in lines[1:])
            h = f'<h{level} id="{slugify(text)}">{inline(text)}</h{level}>'
            if in_grid:
                out.append(f'<section class="month">{h}{rest}</section>')
            else:
                out += [h, figure(text), rest]
        elif first.startswith("|"):
            out.append(table_html(lines))
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>\n" + "\n".join(f"  <li>{inline(l[2:])}</li>" for l in lines) + "\n</ul>")
        elif all(re.match(r"\d+\. ", l) or l.startswith("    ") for l in lines):
            items = [re.sub(r"^\d+\. ", "", l) for l in lines if re.match(r"\d+\. ", l)]
            out.append("<ol>\n" + "\n".join(f"  <li>{inline(i)}</li>" for i in items) + "\n</ol>")
        elif ask and first.startswith(ARRANGE):
            out.append(arrange_box(" ".join(lines), ask))
        else:
            cls = ' class="tip"' if first.startswith("**A local tip:**") else ""
            out.append(f"<p{cls}>" + inline(" ".join(lines)) + "</p>")
    return "\n".join(x for x in out if x)


def cta_card(last_p, country, planner, prefix):
    """Turn the closing paragraph ("Still deciding? [Tell Christos ...](form) and you'll get back ...")
    into the dark call-to-action card: a short question becomes its heading, the link its button."""
    m = re.match(r"(.*?)\[([^\]]+)\]\(https://travelpersonally\.com/([a-z]+/#start)\)(.*)", last_p, re.S)
    if not m:
        return None
    before, button, href, after = (x.strip() for x in m.groups())
    name, photo = planner
    if before.endswith("?") and len(before) < 60:
        heading, text = before, button + " " + after
    else:
        heading = f"Plan your {country.title()} trip" + (f" with {name}" if name else "")
        text = (before + " " + button + " " + after).strip()
    img = f'<img src="{prefix}{photo}" alt="{esc(name)}, our {country.title()} travel planner"/>' if photo else ""
    hand = f"Talk to {name}" if name else "Talk to a local travel planner"
    return f'''<aside class="post-cta{"" if photo else " no-photo"}">
  {img}
  <div>
    <span class="hand">{hand}</span>
    <h2>{inline(heading)}</h2>
    <p>{inline(text)}</p>
    <a href="{prefix}{href}" class="btn">{esc(button)} <span class="arrow">→</span></a>
  </div>
</aside>'''


def absolute(src, site):
    return src if src.startswith("http") else f"{site}/{src}"


def read_minutes(md):
    return max(3, math.ceil(len(re.findall(r"\w+", md)) / 230))


def nice_date(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.day} {dt:%B %Y}"


def card(p, meta, href_prefix, img_src, img_prefix):
    im = p["hero"]
    return f'''      <a class="blog-card" href="{href_prefix}{p["slug"]}/" data-country="{p["country"]}" data-search="{esc((meta["title"] + " " + meta["description"] + " " + p["country"]).lower())}">
        <img src="{img_src(im, 800, img_prefix)}" alt="{esc(im["alt"])}" loading="lazy"/>
        <div>
          <span class="eyebrow">{esc(p["country"].title())}</span>
          <h3>{esc(meta["title"])}</h3>
          <p>{esc(meta["description"])}</p>
        </div>
      </a>'''


PER_PAGE = 9  # cards per blog index page (per filter)


def byline(country, brand, prefix):
    """The visible author line. Must name the same author as post_jsonld."""
    name = PLANNERS.get(country, (None, None))[0]
    if name:
        return f'By <a href="{prefix}{country}/#planners"><strong>{esc(name)}</strong></a>, our {esc(country.title())} travel planner'
    return f"By the <strong>{brand}</strong> {esc(country.title())} team"


def iso(d):
    """YYYY-MM-DD -> a full ISO 8601 time with a zone (Google flags plain dates). Noon Toronto time."""
    return d + "T12:00:00-05:00"


def post_jsonld(p, meta, url, site, brand, img_src):
    """BlogPosting + BreadcrumbList for a post (Google Article and Breadcrumb rich results).
    The author matches the visible byline: the country's named planner, else the company.
    "updated" in blog_posts.py (YYYY-MM-DD) sets dateModified; it defaults to "date"."""
    org = {"@type": "Organization", "@id": site + "/#org", "name": brand, "url": site + "/",
           "logo": {"@type": "ImageObject", "url": site + "/images/logo-512.png", "width": 512, "height": 512}}
    name = PLANNERS.get(p["country"], (None, None))[0]
    author = ({"@type": "Person", "name": name, "url": f"{site}/{p['country']}/#planners",
               "jobTitle": f"{p['country'].title()} travel planner", "worksFor": {"@id": site + "/#org"}}
              if name else org)
    images = [absolute(img_src(p["hero"], 1920, ""), site)]
    images += [absolute(img_src(im, 1200, ""), site) for im in dict(p["figures"]).values()]
    post = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": meta["title"], "description": meta["description"],
        "image": list(dict.fromkeys(images)),
        "datePublished": iso(p["date"]), "dateModified": iso(p.get("updated", p["date"])),
        "author": author, "publisher": org,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "isPartOf": {"@type": "Blog", "@id": site + "/blog/#blog"},
        "articleSection": p["country"].title(), "inLanguage": "en",
    }
    crumbs = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": site + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": meta["title"], "item": url},
        ],
    }
    return [post, crumbs]


def index_jsonld(order, site, brand):
    """Blog + BreadcrumbList for blog/index.html."""
    blog = {
        "@context": "https://schema.org", "@type": "Blog", "@id": site + "/blog/#blog",
        "name": f"{brand} travel guides", "url": site + "/blog/", "inLanguage": "en",
        "publisher": {"@id": site + "/#org"},
        "blogPost": [{"@type": "BlogPosting", "headline": meta["title"], "url": f"{site}/blog/{p['slug']}/",
                      "datePublished": iso(p["date"])} for p, meta, _ in order],
    }
    crumbs = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": site + "/blog/"},
        ],
    }
    return "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (blog, crumbs))


def build(root, site, brand, head_extra, nav_html, footer, img_src, credit, asset_v):
    """Write blog/<slug>/index.html for every post and blog/index.html. Returns the URLs for the sitemap."""
    posts = {p["slug"]: (p, *read_post(p["slug"], root)) for p in BLOG_POSTS}
    listed = [t for t in posts.values() if not t[0].get("preview")]
    deep_nav = nav_html.replace('href="../', 'href="../../')
    deep_footer = footer.replace('href="../', 'href="../../')
    fonts = ('<link rel="preconnect" href="https://fonts.googleapis.com"/>\n'
             '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>\n'
             '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700'
             '&family=DM+Sans:opsz,wght@9..40,300..700&family=Caveat:wght@500;600&display=swap" rel="stylesheet"/>')
    urls = [f"{site}/blog/"]
    for slug, (p, meta, md) in posts.items():
        prefix = "../../"
        md = add_links(md, p["links"])
        paras = re.split(r"\n\s*\n", md)
        cta = cta_card(paras[-1], p["country"], PLANNERS.get(p["country"], (None, None)), prefix)
        if cta:
            md = "\n\n".join(paras[:-1])
        figs = dict(p["figures"])

        def figure(heading):
            for start, im in figs.items():
                if heading.startswith(start):
                    figs.pop(start)
                    return (f'<figure class="post-fig"><img src="{img_src(im, 1200, prefix)}" alt="{esc(im["alt"])}" loading="lazy"/>'
                            f'<figcaption>{esc(im["caption"])}. {credit(im, short=True)}</figcaption></figure>')
            return ""
        planner = PLANNERS.get(p["country"], (None, None))
        # "itinerary" lists the cover photos of every box on the page, in order: each box
        # takes as many as it has tabs
        it_photos, used = p.get("itinerary", []), [0]
        def box(b, n):
            start = used[0]
            used[0] += sum(1 for l in b.split("\n") if l.startswith("== "))
            return itinerary_box(b, it_photos[start:used[0]], planner, prefix, img_src, n)
        ask = (f"https://travelpersonally.com/{p['country']}/#start",
               f"Ask {planner[0]} about it" if planner[0] else "Ask our travel planner about it")
        body = md_to_html(md, figure, box, ask).replace('href="https://travelpersonally.com/', f'href="{prefix}')
        hero = p["hero"]
        url = f"{site}/blog/{slug}/"
        if p.get("preview"):
            # a design alternative to compare with p["preview"]: not listed, not indexed,
            # and its canonical points at the real post
            url = f"{site}/blog/{p['preview']}/"
        else:
            urls.append(url)
        country = p["country"].title()
        related = "\n".join(card(posts[r][0], posts[r][1], "../", img_src, prefix) for r in p["related"])
        ld = post_jsonld(p, meta, url, site, brand, img_src)
        page = f'''<!DOCTYPE html>
<html lang="en">
<head>
{head_extra}
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{esc(meta["meta_title"])} | {brand}</title>
<meta name="description" content="{esc(meta["description"])}"/>
<link rel="canonical" href="{url}"/>{chr(10) + '<meta name="robots" content="noindex, follow"/>' if p.get("preview") else ""}
<meta property="og:type" content="article"/>
<meta property="og:title" content="{esc(meta["meta_title"])}"/>
<meta property="og:description" content="{esc(meta["description"])}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:image" content="{esc(ld[0]["image"][0])}"/>
<link rel="icon" href="{prefix}images/favicon.png"/>
<link rel="apple-touch-icon" href="{prefix}images/apple-touch-icon.png"/>
{fonts}
<link rel="stylesheet" href="{prefix}css/site.css?v={asset_v}"/>
{"".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' + chr(10) for d in ld).rstrip()}
</head>
<body>
<!-- Generated by tools/build_pages.py from tools/blog/{slug}.md and tools/blog_posts.py. Edit those, not this file. -->

{deep_nav}

<main>
<header class="post-head">
  <div class="wrap">
    <p class="post-crumbs"><a href="../">Blog</a> · <a href="{prefix}{p["country"]}/">{country}</a></p>
    <span class="eyebrow">{country} travel guide</span>
    <h1>{esc(meta["title"])}</h1>
    <p class="post-meta"><span>{byline(p["country"], brand, prefix)}</span><span>{nice_date(p["date"])}</span><span>{read_minutes(md)} min read</span></p>
  </div>
</header>
<figure class="post-hero">
  <img src="{img_src(hero, 1920, prefix)}" alt="{esc(hero["alt"])}"/>
  <figcaption>{esc(hero["caption"])}. {credit(hero, short=True)}</figcaption>
</figure>
<article class="post-body">
{body}
{cta or ""}
</article>
<section class="post-foot">
  <div class="wrap">
    <h2>Keep reading</h2>
    <div class="blog-grid">
{related}
    </div>
  </div>
</section>
</main>

{deep_footer}

<script src="{prefix}js/site.js?v={asset_v}"></script>
</body>
</html>
'''
        d = os.path.join(root, "blog", slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
        print("wrote blog/" + slug + "/index.html")
        if figs:
            print("  blog: no heading for figures", list(figs))

    # newest first (ties keep blog_posts.py order); the country chips stay Greece first, then A-Z
    order = sorted(listed, key=lambda t: t[0]["date"], reverse=True)
    cards = "\n".join(card(p, meta, "", img_src, "../") for p, meta, _ in order)
    counts = {}
    for p, _, _ in sorted(order, key=lambda t: (t[0]["country"] != "greece", t[0]["country"])):
        counts[p["country"]] = counts.get(p["country"], 0) + 1
    chips = "\n".join(
        [f'      <button type="button" class="chip is-on" data-filter="all" aria-pressed="true">All <span>{len(order)}</span></button>']
        + [f'      <button type="button" class="chip" data-filter="{c}" aria-pressed="false">{esc(c.title())} <span>{n}</span></button>'
           for c, n in counts.items()])
    index = f'''<!DOCTYPE html>
<html lang="en">
<head>
{head_extra}
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Travel guides and itineraries | {brand}</title>
<meta name="description" content="Itineraries, comparisons and when-to-go guides for Greece, Italy, Croatia, Spain, Portugal, Turkey and more, written by our local travel planners."/>
<link rel="canonical" href="{site}/blog/"/>
<link rel="icon" href="../images/favicon.png"/>
<link rel="apple-touch-icon" href="../images/apple-touch-icon.png"/>
{fonts}
<link rel="stylesheet" href="../css/site.css?v={asset_v}"/>
{index_jsonld(order, site, brand)}
</head>
<body>
<!-- Generated by tools/build_pages.py from tools/blog/*.md. Edit those, not this file. -->

{nav_html}

<main class="blog-index">
  <div class="wrap">
    <h1 class="h2">Travel guides from <em>our local travel planners</em></h1>
    <p class="lede">Itineraries, island comparisons and when-to-go advice, written by the people who plan these trips every day.</p>
    <div class="blog-tools">
      <div class="blog-filter" role="group" aria-label="Filter guides by country">
{chips}
      </div>
      <div class="blog-search" role="search">
        <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
        <input type="search" id="blogSearch" placeholder="Search guides, e.g. Crete" aria-label="Search the travel guides" autocomplete="off"/>
      </div>
    </div>
    <p class="blog-status" id="blogStatus" aria-live="polite"></p>
    <div class="blog-grid" id="blogGrid" data-per-page="{PER_PAGE}">
{cards}
    </div>
    <div class="blog-empty" id="blogEmpty" hidden>
      <p>No guides match <strong id="blogEmptyQ"></strong> yet.</p>
      <p>Try another place or a shorter word, or <a href="../#start">ask our travel planners</a> directly.</p>
      <button type="button" class="blog-clear" id="blogClear">Clear search</button>
    </div>
    <div class="blog-pages" id="blogPages" role="navigation" aria-label="Blog pages" hidden></div>
  </div>
</main>
<script>
/* Country filter + search + pagination. All cards are in the HTML (crawlable); this only hides some.
   State lives in the URL (?country=greece&q=crete&page=2) so a filtered page can be linked and shared.
   Search matches every word typed against each card's title, description and country, ignoring accents. */
(function () {{
  var grid = document.getElementById("blogGrid"), pager = document.getElementById("blogPages");
  var cards = [].slice.call(grid.querySelectorAll(".blog-card"));
  var chips = [].slice.call(document.querySelectorAll(".blog-filter .chip"));
  var per = +grid.dataset.perPage || 9;
  var search = document.getElementById("blogSearch"), empty = document.getElementById("blogEmpty");
  var status = document.getElementById("blogStatus");
  function fold(t) {{ return t.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, ""); }}
  cards.forEach(function (c, i) {{
    c._text = fold(c.dataset.search || c.textContent); c._title = fold(c.querySelector("h3").textContent); c._i = i;
  }});
  var q = new URLSearchParams(location.search);
  var country = q.get("country") || "all", page = Math.max(1, +q.get("page") || 1);
  var query = q.get("q") || "";
  search.value = query;
  function matches(c) {{
    var words = fold(query).split(/\\s+/).filter(Boolean);
    return words.every(function (w) {{ return c._text.indexOf(w) > -1; }});
  }}
  if (!chips.some(function (c) {{ return c.dataset.filter === country; }})) country = "all";
  function render(scroll) {{
    var words = fold(query).split(/\\s+/).filter(Boolean);
    // guides with the search words in their title come first, otherwise the usual order
    var found = cards.filter(matches).sort(function (a, b) {{
      var ta = words.every(function (w) {{ return a._title.indexOf(w) > -1; }}) ? 0 : 1;
      var tb = words.every(function (w) {{ return b._title.indexOf(w) > -1; }}) ? 0 : 1;
      return ta - tb || a._i - b._i;
    }});
    found.concat(cards.filter(function (c) {{ return found.indexOf(c) < 0; }})).forEach(function (c) {{ grid.appendChild(c); }});
    var shown = found.filter(function (c) {{ return country === "all" || c.dataset.country === country; }});
    chips.forEach(function (c) {{
      var n = found.filter(function (x) {{ return c.dataset.filter === "all" || x.dataset.country === c.dataset.filter; }}).length;
      c.querySelector("span").textContent = n;
    }});
    empty.hidden = shown.length > 0;
    document.getElementById("blogEmptyQ").textContent = "\\u201c" + query.trim() + "\\u201d";
    status.textContent = query.trim() ? shown.length + (shown.length === 1 ? " guide" : " guides") + " found" : "";
    var pages = Math.max(1, Math.ceil(shown.length / per));
    if (page > pages) page = pages;
    cards.forEach(function (c) {{ c.hidden = true; }});
    shown.slice((page - 1) * per, page * per).forEach(function (c) {{ c.hidden = false; }});
    chips.forEach(function (c) {{
      var on = c.dataset.filter === country;
      c.classList.toggle("is-on", on); c.setAttribute("aria-pressed", on);
    }});
    pager.innerHTML = "";
    pager.hidden = pages < 2;
    function btn(label, n, extra) {{
      var b = document.createElement("button");
      b.type = "button"; b.innerHTML = label; b.className = extra || "";
      if (n === page && !extra) {{ b.className = "is-on"; b.setAttribute("aria-current", "page"); }}
      if (n < 1 || n > pages) b.disabled = true;
      b.addEventListener("click", function () {{ page = n; render(true); }});
      pager.appendChild(b);
    }}
    if (pages > 1) {{
      btn("&larr;<span> Newer</span>", page - 1, "step");
      for (var i = 1; i <= pages; i++) btn(String(i), i);
      btn("<span>Older </span>&rarr;", page + 1, "step");
    }}
    var u = new URLSearchParams();
    if (country !== "all") u.set("country", country);
    if (query.trim()) u.set("q", query.trim());
    if (page > 1) u.set("page", page);
    var qs = u.toString();
    history.replaceState(null, "", location.pathname + (qs ? "?" + qs : ""));
    if (scroll) document.querySelector(".blog-tools").scrollIntoView({{ behavior: "smooth", block: "start" }});
  }}
  chips.forEach(function (c) {{
    c.addEventListener("click", function () {{ country = c.dataset.filter; page = 1; render(false); }});
  }});
  search.addEventListener("input", function () {{ query = search.value; page = 1; render(false); }});
  document.getElementById("blogClear").addEventListener("click", function () {{
    query = search.value = ""; page = 1; render(false); search.focus();
  }});
  render(false);
}})();
</script>

{footer}

<script src="../js/site.js?v={asset_v}"></script>
</body>
</html>
'''
    os.makedirs(os.path.join(root, "blog"), exist_ok=True)
    open(os.path.join(root, "blog", "index.html"), "w", encoding="utf-8").write(index)
    print("wrote blog/index.html")
    return urls


# Blog teasers on the homepage and the country pages, just above the "Let's start your trip"
# form (after the reviews on the homepage, after "Or combine X with..." on country pages).
# Homepage: the 3 newest posts. Country pages: COUNTRY_PICKS, else that country's newest
# posts (up to 3); no section at all for a country with no posts yet.
COUNTRY_PICKS = {
    "greece": ["10-day-greece-trip", "best-time-to-visit-greece", "santorini-vs-mykonos"],
    "italy": ["2-week-italy-itinerary", "best-time-to-visit-italy", "rome-vs-florence"],
    "croatia": ["croatia-itinerary", "best-time-to-visit-croatia", "split-vs-dubrovnik"],
    "turkey": ["10-day-turkey-trip", "things-to-do-in-turkey", "things-to-do-in-istanbul"],
    "spain": ["spain-itinerary", "best-time-to-visit-spain", "madrid-vs-barcelona"],
    "france": ["france-itinerary", "best-time-to-visit-france", "provence-vs-french-riviera"],
    "portugal": ["portugal-itinerary", "best-time-to-visit-portugal", "lisbon-vs-porto"],
    "switzerland": ["switzerland-itinerary", "best-time-to-visit-switzerland", "interlaken-vs-lucerne"],
    "austria": ["austria-itinerary", "best-time-to-visit-austria", "3-days-in-vienna"],
    "belgium": ["belgium-itinerary", "best-time-to-visit-belgium", "bruges-vs-ghent"],
    "hungary": ["hungary-itinerary", "3-days-in-budapest", "best-thermal-baths-in-budapest"],
}
TEASER_COUNT = 3


def _listed():
    return sorted((p for p in BLOG_POSTS if not p.get("preview")), key=lambda p: p["date"], reverse=True)


def teaser_html(posts, root, img_src, prefix, heading, all_href, all_label):
    if not posts:
        return ""
    cards = "\n".join(card(p, read_post(p["slug"], root)[0], prefix + "blog/", img_src, prefix) for p in posts)
    return f'''<section class="guides" id="guides">
  <div class="wrap">
    <div class="guides-head reveal">
      <h2 class="h2">{heading}</h2>
      <a href="{all_href}" class="link-arrow">{all_label} <span>→</span></a>
    </div>
    <div class="blog-grid guides-{min(len(posts), TEASER_COUNT)}">
{cards}
    </div>
  </div>
</section>
'''


def home_teaser(root, img_src):
    return teaser_html(_listed()[:TEASER_COUNT], root, img_src, "",
                       "Travel guides from <em>our local travel planners</em>", "blog/", "See all articles")


def country_teaser(slug, name, root, img_src):
    by_slug = {p["slug"]: p for p in _listed()}
    picks = [by_slug[s] for s in COUNTRY_PICKS.get(slug, []) if s in by_slug]
    for p in _listed():
        if len(picks) >= TEASER_COUNT:
            break
        if p["country"] == slug and p not in picks:
            picks.append(p)
    n = sum(1 for p in by_slug.values() if p["country"] == slug)
    label = f"See all {n} {esc(name)} guides" if n > 1 else "See all travel guides"
    href = f"../blog/?country={slug}" if n > 1 else "../blog/"
    return teaser_html(picks, root, img_src, "../", f"{esc(name)} travel <em>guides</em>", href, label)
