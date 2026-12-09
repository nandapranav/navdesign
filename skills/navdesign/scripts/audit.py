#!/usr/bin/env python3
"""NavDesign static audit for HTML files.

Usage: python3 audit.py <file.html | directory> [--strict]

Checks structure, accessibility, SEO and common design-hygiene issues.
Exit code 1 if any error is found (or any warning with --strict).
Standard library only.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

LOREM = re.compile(r"lorem ipsum|dolor sit amet", re.I)
PLACEHOLDER = re.compile(r"\b(feature (one|two|three|1|2|3)|your (text|title) here|click here)\b", re.I)
HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")


class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.errors, self.warnings = [], []
        self.h1 = 0
        self.heading_levels = []
        self.ids = set()
        self.label_for = set()
        self.inputs = []  # (id, attrs)
        self.has = {"title": False, "viewport": False, "desc": False, "lang": False,
                    "main": False, "og": False, "favicon": False, "charset": False}
        self.stack = []
        self.text_chunks = []
        self.in_style = False
        self.style_text = []
        self.in_title = False
        self.title_text = ""
        self.cur_link = None
        self.cur_button = None
        self.unlabeled = []
        self.inline_styles = 0

    def err(self, m):
        self.errors.append(m)

    def warn(self, m):
        self.warnings.append(m)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.stack.append(tag)
        if "id" in a:
            if a["id"] in self.ids:
                self.err(f"duplicate id '{a['id']}'")
            self.ids.add(a["id"])
        if "style" in a and not (a["style"] or "").strip().startswith("--"):
            self.inline_styles += 1
        if tag == "html":
            self.has["lang"] = bool(a.get("lang"))
        elif tag == "meta":
            n = (a.get("name") or "").lower()
            p = (a.get("property") or "").lower()
            if n == "viewport":
                self.has["viewport"] = True
            if n == "description" and a.get("content"):
                self.has["desc"] = True
            if p.startswith("og:"):
                self.has["og"] = True
            if "charset" in a:
                self.has["charset"] = True
        elif tag == "link" and "icon" in (a.get("rel") or ""):
            self.has["favicon"] = True
        elif tag == "title":
            self.has["title"] = True
            self.in_title = True
        elif tag == "main":
            self.has["main"] = True
        elif tag == "style":
            self.in_style = True
        elif tag == "h1":
            self.h1 += 1
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.heading_levels.append(int(tag[1]))
        if tag == "img":
            if "alt" not in a:
                self.err(f"<img src='{a.get('src', '?')[:40]}'> missing alt attribute")
            if not (a.get("width") and a.get("height")) and "aspect-ratio" not in (a.get("style") or ""):
                self.warn(f"<img src='{a.get('src', '?')[:40]}'> has no width/height (layout shift risk)")
        if tag == "a":
            self.cur_link = {"name": bool(a.get("aria-label") or a.get("title")), "text": "", "href": a.get("href")}
            if a.get("href") in ("#", "", None) and "role" not in a:
                self.warn("link with empty or '#' href")
            if a.get("target") == "_blank" and "noopener" not in (a.get("rel") or ""):
                self.warn("target=_blank link without rel=noopener")
        if tag == "button":
            self.cur_button = {"name": bool(a.get("aria-label") or a.get("title")), "text": ""}
        if tag in ("input", "select", "textarea"):
            if a.get("type") not in ("hidden", "submit", "button", "image", "reset"):
                self.inputs.append((a.get("id"), a))
        if tag == "label" and a.get("for"):
            self.label_for.add(a["for"])
        if tag == "svg" and not a.get("aria-hidden") and not a.get("role") and not a.get("aria-label"):
            pass  # decorative-svg check is too noisy; skipped deliberately
        if tag == "video" and "autoplay" in a and "muted" not in a:
            self.err("autoplay video must be muted")

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "style":
            self.in_style = False
        if tag == "a" and self.cur_link is not None:
            if not self.cur_link["name"] and not self.cur_link["text"].strip():
                self.unlabeled.append("link")
            self.cur_link = None
        if tag == "button" and self.cur_button is not None:
            if not self.cur_button["name"] and not self.cur_button["text"].strip():
                self.unlabeled.append("button")
            self.cur_button = None
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_data(self, data):
        if self.in_title:
            self.title_text += data
        if self.in_style:
            self.style_text.append(data)
            return
        if self.stack and self.stack[-1] in ("script",):
            return
        self.text_chunks.append(data)
        if self.cur_link is not None:
            self.cur_link["text"] += data
        if self.cur_button is not None:
            self.cur_button["text"] += data

    def finish(self, raw):
        text = " ".join(self.text_chunks)
        if not self.has["lang"]:
            self.err("<html> missing lang attribute")
        if not self.has["charset"]:
            self.warn("missing <meta charset>")
        if not self.has["viewport"]:
            self.err("missing <meta name=viewport> (page will not be responsive on mobile)")
        if not self.has["title"] or not self.title_text.strip():
            self.err("missing or empty <title>")
        elif not 15 <= len(self.title_text.strip()) <= 70:
            self.warn(f"title length {len(self.title_text.strip())} (aim for 15-70)")
        if not self.has["desc"]:
            self.warn("missing meta description")
        if not self.has["og"]:
            self.warn("missing Open Graph tags")
        if not self.has["favicon"]:
            self.warn("missing favicon link")
        if not self.has["main"]:
            self.warn("no <main> landmark")
        if self.h1 == 0:
            self.err("no <h1>")
        elif self.h1 > 1:
            self.warn(f"{self.h1} <h1> elements (use one)")
        prev = 0
        for lvl in self.heading_levels:
            if prev and lvl > prev + 1:
                self.warn(f"heading level skips from h{prev} to h{lvl}")
                break
            prev = lvl
        for iid, a in self.inputs:
            named = a.get("aria-label") or a.get("aria-labelledby") or (iid and iid in self.label_for)
            if not named:
                self.err(f"form control <{a.get('type', 'input')} name='{a.get('name', '')}'> has no label")
        if self.unlabeled:
            self.err(f"{len(self.unlabeled)} link/button element(s) have no accessible name")
        if LOREM.search(text):
            self.err("lorem ipsum text found")
        m = PLACEHOLDER.search(text)
        if m:
            self.warn(f"placeholder-like copy found: '{m.group(0)}'")
        css = "\n".join(self.style_text)
        if css:
            if "prefers-reduced-motion" not in css and re.search(r"animation|transition", css):
                self.warn("CSS animates but has no prefers-reduced-motion handling")
            if ":focus-visible" not in css and "outline" not in css:
                self.warn("no :focus-visible styles found")
            if re.search(r"outline\s*:\s*(none|0)\b", css) and ":focus-visible" not in css:
                self.err("outline removed without a :focus-visible replacement")
            if "--" not in css and len(HEX.findall(css)) > 8:
                self.warn("many raw hex colors and no CSS variables; define design tokens")
            if "@media" not in css and "clamp(" not in css and "auto-fit" not in css and "minmax(" not in css:
                self.warn("no media queries, clamp() or auto-fit grid; check responsiveness")
            if re.search(r"font-size\s*:\s*(\d+)px", css):
                small = [int(x) for x in re.findall(r"font-size\s*:\s*(\d+)px", css) if int(x) < 12]
                if small:
                    self.warn(f"font-size below 12px used ({min(small)}px)")
        if self.inline_styles > 15:
            self.warn(f"{self.inline_styles} inline style attributes; move to CSS")


def audit_file(path: Path):
    raw = path.read_text(encoding="utf-8", errors="replace")
    a = Audit()
    a.feed(raw)
    a.finish(raw)
    return a.errors, a.warnings


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    strict = "--strict" in sys.argv
    if not args:
        print(__doc__)
        return 2
    target = Path(args[0])
    files = [target] if target.is_file() else sorted(
        p for p in target.rglob("*.html") if "node_modules" not in p.parts)
    if not files:
        print("No HTML files found.")
        return 2
    n_err = n_warn = 0
    for f in files:
        errors, warnings = audit_file(f)
        n_err += len(errors)
        n_warn += len(warnings)
        print(f"\n{f}")
        if not errors and not warnings:
            print("  clean")
        for e in errors:
            print(f"  ERROR  {e}")
        for w in warnings:
            print(f"  warn   {w}")
    print(f"\n{len(files)} file(s): {n_err} error(s), {n_warn} warning(s)")
    return 1 if n_err or (strict and n_warn) else 0


if __name__ == "__main__":
    sys.exit(main())
