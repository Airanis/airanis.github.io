"""Writes the install guides in German, Spanish and Italian (de/, es/, it/) from the English ones and tools/guides/<lang>.json.
Run after any change of an install-*.html:  python3 tools/guides.py   (--check: only says whether they are up to date).
Stops when a text has no translation. In the JSON, by English text: [1|words] is the first link of the text, {1} its first
code, **bold**, *italic*; "=" the same as in English. Commands and settings files are copied as they are."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
PAGES = {"install-app.html": "installer-app.html", "install-web.html": "installer-web.html",
         "install-server.html": "installer-serveur.html", "install-authelia.html": "installer-authelia.html"}
NAMES = {"en": "English", "fr": "Français", "de": "Deutsch", "es": "Español", "it": "Italiano"}
BLOCK = r"(?:p|li|h[1-6]|td|th|summary|title|dd|dt|div|nav|footer|header|main|ul|ol|table|tr|tbody|thead|details|html|body|head)"
SPLIT = re.compile(rf"(<pre\b.*?</pre>|<!--.*?-->|<!doctype[^>]*>|<(?:meta|link)\b[^>]*>|</?{BLOCK}\b[^>]*>)", re.S | re.I)
LANGS = re.compile(r'<p class="langs">.*?</p>\n', re.S)


def key(text):
    return re.sub(r"\s+", " ", text.strip())


def fill(text, english):
    """The marks of a translation, replaced by the links and the codes of the English text."""
    if text == "=":
        return english
    links, codes = re.findall(r"<a\b[^>]*>", english), re.findall(r"<code>.*?</code>", english)
    used = [int(n) for n in re.findall(r"\[(\d)\|", text)], [int(n) for n in re.findall(r"\{(\d)\}", text)]
    if sorted(used[0]) != list(range(1, len(links) + 1)) or sorted(used[1]) != list(range(1, len(codes) + 1)):
        sys.exit(f"not the links or the codes of the English text: {text}")
    text = text.replace("&", "&amp;")
    text = re.sub(r"\[(\d)\|([^\]]*)\]", lambda m: links[int(m[1]) - 1] + m[2] + "</a>", text)
    text = re.sub(r"\{(\d)\}", lambda m: codes[int(m[1]) - 1], text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)


def languages(page, lang):
    """The other languages of a guide, under its title."""
    up = "" if lang == "en" else "../"
    links = [f'<a href="{up}{"" if l == "en" else l + "/"}{PAGES[page] if l == "fr" else page}" hreflang="{l}" lang="{l}">{n}</a>'
             for l, n in NAMES.items() if l != lang]
    return f'<p class="langs">{" · ".join(links)}</p>\n'


def translate(page, lang, words):
    out, missing = [], []
    for part in SPLIT.split(LANGS.sub("", (HERE / page).read_text(encoding="utf-8"))):
        text = key(part)
        if part.startswith('<meta name="description"'):
            text = re.search(r'content="([^"]*)"', part)[1]
            part = part.replace(text, words.get(text) or missing.append(text) or text)
        elif part.startswith("<nav"):
            for label in re.findall(r'aria-label="([^"]*)"', part):
                part = part.replace(label, words.get(label) or missing.append(label) or label)
        elif 'class="go"' in part or part.lstrip().startswith("<a class=\"brand\""):
            part = re.sub(r">([^<>]*[A-Za-z][^<>]*)</a>", lambda m: ">" + (words.get(m[1]) or missing.append(m[1]) or m[1]) + "</a>", part)
        elif text and not text.startswith("<pre") and not re.match(rf"<(?:!|meta|link|/?{BLOCK}\b)", text, re.I) and re.search(r"[A-Za-z]", re.sub(r"<[^>]+>|&\w+;", "", text)):
            if text in words:
                part = part.replace(part.strip(), fill(words[text], part.strip()))
            else:
                missing.append(text)
        out.append(part)
    if missing:
        sys.exit(f"{page}, {lang}: no translation for\n  " + "\n  ".join(missing))
    s = "".join(out).replace('<html lang="en">', f'<html lang="{lang}">').replace("AIRANIS_LANG=fr", f"AIRANIS_LANG={lang}")
    # One folder deeper: what is not a guide is next to the English pages.
    s = re.sub(r'(href|src)="(?!https?:|#|mailto:|install-)(?:\./)?([^"]*)"', r'\1="../\2"', s)
    return s


def main():
    check, late = "--check" in sys.argv, []

    def put(path, text):
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            late.append(str(path.relative_to(HERE)))
            if not check:
                path.parent.mkdir(exist_ok=True)
                path.write_text(text, encoding="utf-8")

    def with_languages(s, page, lang):
        s = LANGS.sub("", s)
        return re.sub(r"(<p class=\"lead\">.*?</p>\n)", lambda m: m[1] + languages(page, lang), s, count=1, flags=re.S)

    for page, french in PAGES.items():
        put(HERE / page, with_languages((HERE / page).read_text(encoding="utf-8"), page, "en"))
        put(HERE / "fr" / french, with_languages((HERE / "fr" / french).read_text(encoding="utf-8"), page, "fr"))
    for lang in ("de", "es", "it"):
        words = json.loads((HERE / "tools" / "guides" / f"{lang}.json").read_text(encoding="utf-8"))
        for page in PAGES:
            put(HERE / lang / page, with_languages(translate(page, lang, words), page, lang))
    if check and late:
        sys.exit("not up to date (python3 tools/guides.py): " + ", ".join(late))
    print("up to date" if not late else "written: " + ", ".join(late))


main()
