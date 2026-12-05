"""Site checks. Run: python check.py  (exit 0 = OK)."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent


def read(name):
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def keys(lang):
    m = re.search(r"\b%s\s*:\s*\{(.*?)\n  \}" % lang, read("i18n.js"), re.S)
    return set(re.findall(r'^\s*"([^"]+)"\s*:', m.group(1), re.M)) if m else set()


def used_keys(html):
    return set(re.findall(r'data-i18n(?:-alt)?="([^"]+)"', html))


def main():
    fails = []
    html, i18n = read("index.html"), read("i18n.js")
    if not html:
        fails.append("index.html missing")
    fr, en = keys("fr"), keys("en")
    if fr != en:
        fails.append("fr/en keys differ: %s" % sorted(fr ^ en))
    missing = used_keys(html) - fr
    if missing:
        fails.append("keys used in HTML but not in i18n: %s" % sorted(missing))
    ids = set(re.findall(r'\bid="([^"]+)"', html))
    for a in re.findall(r'href="#([^"]*)"', html):
        if a and a not in ids:
            fails.append("anchor #%s has no id" % a)
    for ref in re.findall(r'(?:href|src)="([^"#][^"]*)"', html):
        if not re.match(r"(https?:|mailto:|tel:)", ref) and not (ROOT / ref).exists():
            fails.append("missing local file: %s" % ref)
    for tag in re.findall(r"<img\b[^>]*>", html):
        if not re.search(r'\balt="[^"]+"', tag):
            fails.append("img without alt: %s" % tag[:60])
    for tag in re.findall(r"<a\b[^>]*>", html):
        if 'target="_blank"' in tag and 'rel="noopener"' not in tag:
            fails.append("target=_blank without rel=noopener: %s" % tag[:60])
    for bad in ("8 000", "8000", "Group 17"):
        if bad in html or bad in i18n:
            fails.append("forbidden claim present: %s" % bad)
    for f in fails:
        print("FAIL:", f)
    if not fails:
        print("OK")
    sys.exit(1 if fails else 0)


main()
