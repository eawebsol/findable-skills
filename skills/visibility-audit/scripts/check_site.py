#!/usr/bin/env python3
"""Fetch-based visibility checks. Python standard library only.

Reports only what it can observe. It does not compute a composite score,
because any single number would be invented weighting.

Usage:
  python check_site.py https://example.com [more urls] [--json] [--allow-private]
"""
import argparse, ipaddress, json, re, socket, sys, urllib.error, urllib.parse, urllib.request
from html.parser import HTMLParser

UA = "findable-skills/0.1 (site audit)"
MAX_BYTES = 2_000_000

# (token, purpose). Verify against each vendor's current docs before advising.
AI_BOTS = [
    ("GPTBot", "OpenAI training"), ("OAI-SearchBot", "ChatGPT search"),
    ("ChatGPT-User", "ChatGPT user-triggered fetch"), ("ClaudeBot", "Anthropic training"),
    ("Claude-SearchBot", "Claude search"), ("Claude-User", "Claude user-triggered fetch"),
    ("PerplexityBot", "Perplexity search"), ("Perplexity-User", "Perplexity user-triggered fetch"),
    ("Google-Extended", "Gemini control token (not Google Search)"),
    ("Applebot-Extended", "Apple AI control token"), ("CCBot", "Common Crawl"),
    ("Bytespider", "ByteDance"), ("Amazonbot", "Amazon"), ("Meta-ExternalAgent", "Meta"),
    ("cohere-ai", "Cohere"),
]

PHONE_RE = re.compile(r"(?:\+?91[\s-]?)?[6-9]\d{2}[\s-]?\d{3}[\s-]?\d{4}|(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}")
CTA_RE = re.compile(r"\b(book|appointment|call now|call us|enquire|inquire|contact|get directions|whatsapp)\b", re.I)


class Redirect(urllib.request.HTTPRedirectHandler):
    def __init__(self, allow_private):
        self.allow_private = allow_private

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl, self.allow_private)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def check_url(url, allow_private):
    p = urllib.parse.urlparse(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        raise ValueError(f"Only http(s) URLs are allowed: {url}")
    if allow_private:
        return
    try:
        infos = socket.getaddrinfo(p.hostname, None)
    except OSError as e:
        raise ValueError(f"Could not resolve {p.hostname}: {e}")
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            raise ValueError(f"Blocked private address for {p.hostname}. Use --allow-private only for your own test server.")


def fetch(url, allow_private, timeout=15):
    check_url(url, allow_private)
    opener = urllib.request.build_opener(Redirect(allow_private))
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with opener.open(req, timeout=timeout) as r:
            body = r.read(MAX_BYTES).decode(r.headers.get_content_charset() or "utf-8", "replace")
            return {"status": r.status, "final_url": r.geturl(), "headers": dict(r.headers), "body": body}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "final_url": url, "headers": dict(e.headers or {}), "body": ""}
    except Exception as e:  # network errors are findings, not crashes
        return {"status": None, "final_url": url, "headers": {}, "body": "", "error": str(e)}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self.in_title = False
        self.meta = {}; self.canonical = None; self.lang = None
        self.h1 = []; self.h2 = 0; self.cur = None
        self.imgs = 0; self.imgs_no_alt = 0
        self.links = []; self.tel = []; self.forms = 0
        self.cur_a = None; self.dead_links = []
        self.jsonld = []; self.in_jsonld = False; self.skip = 0
        self.text = []; self.cta_hits = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        elif tag == "title": self.in_title = True
        elif tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k: self.meta[k] = a.get("content", "")
        elif tag == "link" and "canonical" in (a.get("rel") or "").lower(): self.canonical = a.get("href")
        elif tag in ("h1", "h2"):
            if tag == "h2": self.h2 += 1
            else: self.h1.append(""); self.cur = "h1"
        elif tag == "img":
            self.imgs += 1
            if not (a.get("alt") or "").strip(): self.imgs_no_alt += 1
        elif tag == "a":
            href = a.get("href") or ""
            self.links.append(href); self.cur_a = [href, ""]
            if href.lower().startswith("tel:"): self.tel.append(href[4:])
        elif tag == "form": self.forms += 1
        elif tag == "script":
            if (a.get("type") or "").lower() == "application/ld+json": self.in_jsonld = True; self.jsonld.append("")
            else: self.skip += 1
        elif tag == "style": self.skip += 1

    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        elif tag == "h1": self.cur = None
        elif tag == "a" and self.cur_a:
            if self.cur_a[0].strip() in ("#", "", "javascript:void(0)", "javascript:;") and CTA_RE.search(self.cur_a[1]) or (self.cur_a[0].strip() == "#" and self.cur_a[1].strip().lower() in ("learn more", "get started", "read more")):
                self.dead_links.append(self.cur_a[1].strip())
            self.cur_a = None
        elif tag == "script":
            if self.in_jsonld: self.in_jsonld = False
            elif self.skip: self.skip -= 1
        elif tag == "style" and self.skip: self.skip -= 1

    def handle_data(self, d):
        if self.in_title: self.title += d
        if self.in_jsonld and self.jsonld: self.jsonld[-1] += d; return
        if self.skip: return
        if self.cur_a is not None: self.cur_a[1] += d
        if self.cur == "h1" and self.h1: self.h1[-1] += d
        self.text.append(d)


def types_in(node, out):
    if isinstance(node, list):
        for n in node: types_in(n, out)
    elif isinstance(node, dict):
        t = node.get("@type")
        if t: out.update([t] if isinstance(t, str) else t)
        for v in node.values(): types_in(v, out)


def norm_phone(s):
    d = re.sub(r"\D", "", s)
    return d[-10:] if len(d) >= 10 else d


def analyse_page(url, res, allow_private):
    f = []
    def add(id_, label, sev, msg): f.append({"id": id_, "label": label, "severity": sev, "message": msg})
    if res.get("error") or res["status"] != 200:
        add("fetch", "Confirmed", "high", f"Could not fetch {url} (status {res['status']}, {res.get('error', 'no error text')}).")
        return {"url": url, "findings": f}
    p = Page(); p.feed(res["body"])
    text = " ".join(" ".join(p.text).split())
    words = len(text.split())
    if not res["final_url"].startswith("https://"): add("https", "Confirmed", "high", "Page is not served over HTTPS.")
    t = p.title.strip()
    if not t: add("title", "Confirmed", "high", "Missing <title>.")
    elif len(t) > 65: add("title-len", "Confirmed", "low", f"Title is {len(t)} characters and may be cut off in results.")
    d = (p.meta.get("description") or "").strip()
    if not d: add("meta-desc", "Confirmed", "medium", "Missing meta description.")
    elif len(d) > 165: add("meta-desc-len", "Confirmed", "low", f"Meta description is {len(d)} characters.")
    if len(p.h1) != 1: add("h1", "Confirmed", "medium", f"Found {len(p.h1)} H1 headings; one is expected.")
    if not p.canonical: add("canonical", "Confirmed", "low", "No canonical link.")
    if "viewport" not in p.meta: add("viewport", "Confirmed", "high", "No viewport meta tag; mobile layout may break.")
    if not p.lang: add("lang", "Confirmed", "low", "No lang attribute on <html>.")
    if "noindex" in (p.meta.get("robots") or "").lower() or "noindex" in str(res["headers"].get("X-Robots-Tag", "")).lower():
        add("noindex", "Confirmed", "high", "Page is set to noindex.")
    if p.imgs and p.imgs_no_alt / p.imgs > 0.2:
        add("alt", "Confirmed", "medium", f"{p.imgs_no_alt} of {p.imgs} images have no alt text.")
    types, bad = set(), 0
    for block in p.jsonld:
        try: types_in(json.loads(block), types)
        except Exception: bad += 1
    if bad: add("jsonld-invalid", "Confirmed", "high", f"{bad} JSON-LD block(s) are not valid JSON.")
    if not p.jsonld: add("jsonld", "Confirmed", "medium", "No JSON-LD structured data.")
    else: add("jsonld-types", "Confirmed", "info", "Schema types found: " + (", ".join(sorted(types)) or "none"))
    phones = {norm_phone(m) for m in PHONE_RE.findall(text)} | {norm_phone(x) for x in p.tel}
    phones.discard("")
    if phones and not p.tel: add("tel-link", "Likely", "medium", "Phone number shown but no tap-to-call (tel:) link.")
    if re.search(r"<\?php|\$_(?:GET|POST|REQUEST|SERVER)\[|->prepare\(|->execute\(", res["body"]):
        add("code-leak", "Likely", "high", "Server-side code or SQL appears in the page source. Check View Source; if visible, a developer must fix it now (it can reveal database structure).")
    if p.dead_links:
        add("dead-links", "Likely", "medium", f"{len(p.dead_links)} button or link(s) go nowhere (href '#'): {', '.join(sorted(set(p.dead_links)))}.")
    if "Â©" in res["body"] or "â€" in res["body"]:
        add("encoding", "Likely", "medium", "Garbled characters (for example 'Â©') suggest a character encoding problem.")
    if words < 150: add("thin", "Likely", "low", f"Only {words} visible words; may be too thin to answer a query.")
    if not CTA_RE.search(text) and not p.tel: add("cta", "Hypothesis", "low", "No booking or call prompt detected in the text.")
    return {"url": url, "final_url": res["final_url"], "title": t, "words": words, "h1": [h.strip() for h in p.h1],
            "schema_types": sorted(types), "phones": sorted(phones), "tel_links": sorted({norm_phone(x) for x in p.tel}),
            "forms": p.forms, "findings": f}


def parse_robots(txt):
    groups, cur, sitemaps = [], None, []
    for line in txt.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line: continue
        k, v = [x.strip() for x in line.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            if cur is None or cur["rules"]: cur = {"agents": [], "rules": []}; groups.append(cur)
            cur["agents"].append(v.lower())
        elif k in ("allow", "disallow") and cur is not None: cur["rules"].append((k, v))
        elif k == "sitemap": sitemaps.append(v)
    return groups, sitemaps


def bot_status(groups, token):
    g = next((x for x in groups if token.lower() in x["agents"]), None) or next((x for x in groups if "*" in x["agents"]), None)
    if not g: return "no rule (allowed by default)"
    if ("disallow", "/") in g["rules"] and ("allow", "/") not in g["rules"]: return "blocked"
    return "allowed or partly restricted"


def analyse_site(origin, allow_private):
    f = []
    def add(id_, label, sev, msg): f.append({"id": id_, "label": label, "severity": sev, "message": msg})
    r = fetch(origin + "/robots.txt", allow_private)
    groups, sitemaps, bots = [], [], {}
    if r["status"] == 200:
        groups, sitemaps = parse_robots(r["body"])
        if bot_status(groups, "Googlebot") == "blocked" or bot_status(groups, "*") == "blocked":
            add("robots-block", "Confirmed", "high", "robots.txt blocks the whole site for some crawlers.")
        bots = {tok: {"purpose": why, "status": bot_status(groups, tok)} for tok, why in AI_BOTS}
        add("robots-ai", "Confirmed", "info", "AI crawler rules read from robots.txt (see 'ai_bots'). Decide per bot; see references/ai-crawlers.md.")
    else:
        add("robots-missing", "Confirmed", "low", f"robots.txt not found (status {r['status']}).")
    smap = sitemaps[0] if sitemaps else origin + "/sitemap.xml"
    s = fetch(smap, allow_private)
    if s["status"] == 200: add("sitemap", "Confirmed", "info", f"Sitemap found at {smap} with {len(re.findall(r'<loc>', s['body']))} URLs.")
    else: add("sitemap-missing", "Confirmed", "medium", f"No sitemap at {smap} (status {s['status']}) and none declared in robots.txt." if not sitemaps else f"Declared sitemap {smap} returned {s['status']}.")
    l = fetch(origin + "/llms.txt", allow_private)
    add("llms", "Confirmed", "info", "llms.txt " + ("exists." if l["status"] == 200 else "not found.") + " No confirmed ranking or citation effect; low priority.")
    return {"origin": origin, "ai_bots": bots, "findings": f}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--allow-private", action="store_true", help="only for your own local test server")
    a = ap.parse_args()
    pages = []
    for u in a.urls:
        try: pages.append(analyse_page(u, fetch(u, a.allow_private), a.allow_private))
        except ValueError as e: pages.append({"url": u, "findings": [{"id": "blocked", "label": "Confirmed", "severity": "high", "message": str(e)}]})
    p0 = urllib.parse.urlparse(a.urls[0])
    try: site = analyse_site(f"{p0.scheme}://{p0.netloc}", a.allow_private)
    except ValueError as e: site = {"origin": a.urls[0], "ai_bots": {}, "findings": [{"id": "blocked", "label": "Confirmed", "severity": "high", "message": str(e)}]}
    all_phones = {}
    for pg in pages:
        for ph in pg.get("phones", []): all_phones.setdefault(ph, []).append(pg["url"])
    cross = []
    if len(all_phones) > 1:
        cross.append({"id": "phones", "label": "Likely", "severity": "medium",
                      "message": f"{len(all_phones)} different phone numbers appear across these pages: {', '.join(sorted(all_phones))}. Pick one for ads and the profile."})
    out = {"site": site, "pages": pages, "cross_page": cross}
    if a.json: print(json.dumps(out, indent=2)); return
    order = {"high": 0, "medium": 1, "low": 2, "info": 3}
    print(f"SITE {site['origin']}")
    for x in sorted(site["findings"], key=lambda x: order[x["severity"]]): print(f"  [{x['severity']}] {x['label']}: {x['message']}")
    for tok, v in site["ai_bots"].items(): print(f"    {tok:20} {v['status']:32} {v['purpose']}")
    for pg in pages:
        print(f"\nPAGE {pg['url']}")
        for x in sorted(pg["findings"], key=lambda x: order[x["severity"]]): print(f"  [{x['severity']}] {x['label']}: {x['message']}")
    for x in cross: print(f"\nCROSS-PAGE [{x['severity']}] {x['label']}: {x['message']}")


if __name__ == "__main__":
    main()
