"""Build English HTML after generating the base pages.

Requires beautifulsoup4 and playwright. Use --chrome to select a local Chrome
installation, or use Playwright's installed Chromium.
"""

import argparse
import functools
import http.server
import json
import re
import threading
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit, urlunsplit

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://analyticsbuild.com"
SITEMAP = ROOT / "sitemap.xml"
XML = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "html": "http://www.w3.org/1999/xhtml",
}
LEGACY = '<script src="/language-url.js"></script>'
ALT = re.compile(r'<link\b[^>]+hreflang="(?:en|x-default)"[^>]*>', re.I)
META = """
meta[name=description],meta[property^="og:"],meta[name^="twitter:"]
"""
TRANSLATED = (
    ("data-i18n", "text"),
    ("data-copy", "text"),
    ("data-i18n-alt", "alt"),
    ("data-i18n-href", "href"),
    ("data-i18n-placeholder", "placeholder"),
    ("data-copy-aria", "aria-label"),
)


def language_paths():
    paths = {}
    for entry in ET.parse(SITEMAP).findall("sm:url", XML):
        page = urlsplit(entry.findtext("sm:loc", namespaces=XML))
        if page.netloc != "analyticsbuild.com" or page.query or not page.path.endswith("/"):
            continue
        for alternate in entry.findall("html:link", XML):
            if alternate.get("hreflang") != "en":
                continue
            if alternate.get("href") in {ORIGIN + page.path + "?lang=en", ORIGIN + page.path + "en.html"}:
                paths[page.path] = page.path + "en.html"
    if not paths:
        raise RuntimeError("The sitemap does not declare English page pairs.")
    return paths


def english_href(raw, path, pairs, *, explicit_only=False):
    if not raw or raw.startswith(("#", "mailto:", "tel:", "javascript:")):
        return raw
    target = urlsplit(urljoin(ORIGIN + path, raw))
    if target.netloc != "analyticsbuild.com" or target.path not in pairs:
        return raw
    parameters = parse_qsl(target.query, keep_blank_values=True)
    if any(key == "lang" and value != "en" for key, value in parameters):
        return raw
    explicit_english = ("lang", "en") in parameters
    if explicit_only and not explicit_english:
        return raw
    query = urlencode([(key, value) for key, value in parameters if key != "lang"])
    absolute = raw.startswith(("https://", "http://", "//"))
    return urlunsplit(("https" if absolute else "", target.netloc if absolute else "",
                       pairs[target.path], query, target.fragment))


def read_translations(page):
    return page.evaluate(
        """({translated, meta}) => {
            const read = (element, attribute) =>
                attribute === 'text' ? element.textContent : element.getAttribute(attribute);
            return {
                title: document.title,
                meta: Object.fromEntries([...document.querySelectorAll(meta)].map(element =>
                    [element.getAttribute('name') || element.getAttribute('property'), element.content])),
                values: translated.map(([marker, attribute]) => Object.fromEntries(
                    [...document.querySelectorAll('[' + marker + ']')].map(element =>
                        [element.getAttribute(marker), read(element, attribute)]))),
                schema: [...document.querySelectorAll('script[type="application/ld+json"]')]
                    .map(element => JSON.parse(element.textContent))
            };
        }""",
        {"translated": TRANSLATED, "meta": META},
    )


def schema_for_english(value, old, canonical, title, description, pairs):
    if isinstance(value, list):
        return [schema_for_english(item, old, canonical, title, description, pairs) for item in value]
    if not isinstance(value, dict):
        if isinstance(value, str) and value.startswith(ORIGIN + "/"):
            return english_href(value, "/", pairs, explicit_only=True)
        return value

    localized = {
        key: schema_for_english(item, old, canonical, title, description, pairs)
        for key, item in value.items()
    }
    if localized.get("url") in {old, old + "?lang=en", canonical}:
        localized["url"] = canonical
        if "name" in localized:
            localized["name"] = title
        if "headline" in localized:
            localized["headline"] = title
        if "description" in localized:
            localized["description"] = description
    if "inLanguage" in localized:
        localized["inLanguage"] = "en"
    return localized


def english_document(raw, rendered, path, pairs):
    soup = BeautifulSoup(raw.replace(LEGACY, ""), "html.parser")
    soup.html["lang"] = "en"
    force = soup.new_tag("script")
    force.string = "window.FORCE_LOCALE='en';"
    soup.head.find("meta", charset=True).insert_after(force)
    soup.title.string = rendered["title"]
    for tag in soup.select(META):
        key = tag.get("name") or tag.get("property")
        if key in rendered["meta"]:
            tag["content"] = rendered["meta"][key]
    canonical = ORIGIN + pairs[path]
    if soup.select_one('meta[property="og:url"]'):
        soup.select_one('meta[property="og:url"]')["content"] = canonical
    soup.select_one('link[rel="canonical"]')["href"] = canonical
    for link in soup.select('link[hreflang="en"],link[hreflang="x-default"]'):
        link["href"] = canonical

    for (marker, attribute), translations in zip(TRANSLATED, rendered["values"]):
        for element in soup.select(f"[{marker}]"):
            value = translations.get(element[marker])
            if value is None:
                continue
            if attribute == "text":
                element.string = value
            else:
                element[attribute] = value

    for script in soup.find_all("script"):
        if "geo-locale.js?" in script.get("src", ""):
            script["src"] = script["src"].split("?")[0] + "?v=5"
        code = script.string or ""
        if "document.getElementById('canonicalLink').href=" in code:
            script.decompose()
        elif "window.PAGE_LANG=/[?&]lang=en" in code:
            script.string = code.replace("window.PAGE_LANG=/[?&]lang=en",
                                         "window.PAGE_LANG=window.FORCE_LOCALE==='en'||/[?&]lang=en")

    translated_content = soup.find("template", id="blog-content-en")
    default_content = soup.find(id="blog-content")
    if translated_content and default_content:
        default_content.clear()
        for child in list(translated_content.contents):
            default_content.append(child.extract())
        translated_content.decompose()
        for script in soup.find_all("script", src=re.compile(r"/blog/locale\.js")):
            script.decompose()

    for link in soup.find_all("a", href=True):
        if link.get("hreflang") != "ru":
            link["href"] = english_href(link["href"], path, pairs)
    for frame in soup.find_all("iframe", src=True):
        frame["src"] = english_href(frame["src"], path, pairs)

    for tag, schema in zip(soup.select('script[type="application/ld+json"]'), rendered["schema"]):
        localized = schema_for_english(schema, ORIGIN + path, canonical, rendered["title"],
                                       rendered["meta"]["description"], pairs)
        tag.string = json.dumps(localized, ensure_ascii=False).replace("</", r"<\/")
    return str(soup)


class QuietServer(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def render_pages(pairs, chrome):
    handler = functools.partial(QuietServer, directory=ROOT)
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        local = f"http://127.0.0.1:{server.server_port}"
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=chrome, headless=True)
                context = browser.new_context(locale="en-US", reduced_motion="reduce")
                context.add_init_script("localStorage.setItem('geoLocale', 'en');")
                page = context.new_page()
                for path, translated in pairs.items():
                    index = ROOT / path.lstrip("/") / "index.html"
                    raw = index.read_bytes().decode("utf-8")
                    address = local + path + "?lang=en"

                    def route_request(route):
                        if route.request.url == address:
                            route.fulfill(body=raw.replace(LEGACY, ""), content_type="text/html; charset=utf-8")
                        elif route.request.url.startswith(local + "/"):
                            route.continue_()
                        else:
                            route.abort()

                    page.route("**/*", route_request)
                    page.goto(address, wait_until="domcontentloaded", timeout=20000)
                    page.wait_for_function("document.documentElement.lang === 'en'", timeout=4000)
                    rendered = read_translations(page)
                    page.unroute("**/*", route_request)
                    if re.search("[\u0400-\u04ff]", rendered["title"]) or not rendered["meta"].get("description"):
                        raise RuntimeError(f"English metadata did not render for {path}")
                    output = ROOT / translated.lstrip("/")
                    yield path, index, raw, output, english_document(raw, rendered, path, pairs)
                browser.close()
        finally:
            server.shutdown()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", help="Optional path to a locally installed Chromium or Chrome")
    parser.add_argument("--lastmod", type=date.fromisoformat,
                        help="Date of a substantive English update for the sitemap")
    args = parser.parse_args()
    pairs = language_paths()
    documents = list(render_pages(pairs, args.chrome))

    for path, original, raw, english, document in documents:
        old = ORIGIN + path + "?lang=en"
        new = ORIGIN + pairs[path]
        original_text = ALT.sub(lambda match: match[0].replace(old, new), raw)
        original_text = original_text.replace("geo-locale.js?v=4", "geo-locale.js?v=5")
        if LEGACY not in original_text:
            line_break = "\r\n" if "\r\n" in raw else "\n"
            original_text = original_text.replace("</head>", LEGACY + line_break + "</head>", 1)
        original.write_bytes(original_text.encode("utf-8"))
        english.write_text(document, encoding="utf-8", newline="\n")

    xml = SITEMAP.read_text(encoding="utf-8")
    for path, translated in pairs.items():
        xml = xml.replace('"' + ORIGIN + path + '?lang=en"', '"' + ORIGIN + translated + '"')
        xml = xml.replace("<loc>" + ORIGIN + path + "?lang=en</loc>", "<loc>" + ORIGIN + translated + "</loc>")
        if args.lastmod:
            prefix = "<loc>" + ORIGIN + translated + "</loc>"
            xml = re.sub(f"({re.escape(prefix)}\\s*)<lastmod>[^<]*</lastmod>",
                         lambda match: f"{match[1]}<lastmod>{args.lastmod}</lastmod>", xml)
    SITEMAP.write_text(xml, encoding="utf-8", newline="\n")
    print(f"Built {len(documents)} English pages.")


if __name__ == "__main__":
    main()
