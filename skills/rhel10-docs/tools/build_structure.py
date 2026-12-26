#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the RHEL 10 documentation structure index for the rhel10-docs skill.

Fetches the docs.redhat.com product hub for RHEL 10 (plain curl, default
User-Agent - spoofed browser agents are refused by the CDN), parses the
embedded Nuxt payload that carries the full table of contents, and writes:

  references/toc.json      every doc page: category, title, slug, path
  references/structure.md  human-readable catalog grouped by category
  alt-index/keywords.md    term -> page locators (zero singletons)
  alt-index/ideas.md       theme -> pages, with mechanical hooks

Rerun whenever Red Hat revises the docs; output is regenerated from scratch.

GPL-3.0-or-later: this script, like planner/build.py, is licensed under
the GPL-3.0 text in skills/rhel10-docs/LICENSE.
"""

import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

HUB = "https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/"
SKILL_DIR = Path(__file__).resolve().parent.parent
REF_DIR = SKILL_DIR / "references"
ALT_DIR = SKILL_DIR.parent.parent / "alt-index"
STOP = {
    "a", "an", "and", "the", "for", "by", "with", "of", "in", "on", "to",
    "using", "use", "how", "at", "from", "into", "over", "between", "or",
    "about",
}


def fetch(url):
    r = subprocess.run(["curl", "-s", url], capture_output=True, text=True, check=True)
    if len(r.stdout) < 10000:
        sys.exit(f"fetch of {url} returned only {len(r.stdout)} bytes - blocked?")
    return r.stdout


def resolve(ref, arr):
    """Follow devalue integer references to their concrete value."""
    for _ in range(10):
        node = arr[ref]
        if isinstance(node, int):
            ref = node
            continue
        return node
    raise ValueError("reference chain too deep")


def walk(node, category, pages, arr, path=()):
    """Collect every leaf page in the toc tree under its category."""
    url = resolve(node["url"], arr) if isinstance(node.get("url"), int) else (node.get("url") or "")
    title = resolve(node["title"], arr) if isinstance(node.get("title"), int) else ""
    sec_val = node.get("sections", [])
    if isinstance(sec_val, int):
        sec_val = resolve(sec_val, arr)
    subs = [resolve(r, arr) for r in sec_val if isinstance(r, int)]
    child_pages = 0
    for s in subs:
        child_pages += walk(s, category, pages, arr, path + (title,))
    if url and child_pages == 0:
        slug = url.split("/10/", 1)[-1]
        pages.append({"category": category, "title": title, "slug": slug,
                      "path": " > ".join(path + (title,)) if path else title})
    return child_pages + (1 if url else 0)


def parse_toc(html):
    m = re.search(r'<script type="application/json"[^>]*id="__NUXT_DATA__">(.*?)</script>', html, re.S)
    if not m:
        sys.exit("no __NUXT_DATA__ payload found")
    arr = json.loads(m.group(1))
    hub = resolve(arr[3]["product-hub:red_hat_enterprise_linux:10:en"], arr)
    pages = []
    for cat_ref in resolve(hub["toc"], arr):
        cat = resolve(cat_ref, arr)
        cat_name = resolve(cat["title"], arr) if isinstance(cat.get("title"), int) else ""
        walk(cat, cat_name, pages, arr)
    return pages


def tokens(title):
    return [w for w in re.findall(r"[a-z][a-z0-9_-]{2,}", title.lower()) if w not in STOP]


def main():
    pages = parse_toc(fetch(HUB))
    print(f"{len(pages)} doc pages parsed")
    if not pages:
        sys.exit("no pages parsed - toc layout changed?")

    REF_DIR.mkdir(exist_ok=True)
    (REF_DIR / "toc.json").write_text(json.dumps(pages, indent=1))

    lines = ["# RHEL 10 documentation structure", "",
             f"Generated {date.today().isoformat()} from docs.redhat.com"
             f" ({len(pages)} pages). A locator is a page slug: resolve it as"
             " docs.redhat.com + the slug. See toc.json for the machine-readable"
             " copy and the alt-index/ keywords for the term view.", ""]
    by_cat = defaultdict(list)
    for p in pages:
        by_cat[p["category"]].append(p)
    for cat, ps in by_cat.items():
        lines += [f"## {cat} ({len(ps)} pages)", "", "| Title | Slug |", "|---|---|"]
        for p in ps:
            lines.append(f"| {p['title']} | {p['slug']} |")
        lines.append("")
    (REF_DIR / "structure.md").write_text("\n".join(lines))

    kw = defaultdict(set)
    for p in pages:
        for w in tokens(p["title"]):
            kw[w].add(p["slug"])
    kw = {k: sorted(v) for k, v in sorted(kw.items()) if len(v) >= 2}

    ALT_DIR.mkdir(exist_ok=True)
    klines = ["# Keyword index - RHEL 10 docs structure", "",
              "Alphabetical. A locator is a page slug, resolved against"
              " docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/.",
              f"Built from {len(pages)} page titles on {date.today().isoformat()}."
              " Zero singletons. Absence here never means absence in the docs;",
              " fall back to grepping structure.md or searching docs.redhat.com.",
              "", "| Term | Pages | Locators |", "|---|---|---|"]
    for k, slugs in kw.items():
        more = " ..." if len(slugs) > 6 else ""
        klines.append(f"| {k} | {len(slugs)} | {'; '.join(slugs[:6])}{more} |")
    klines.append("")
    (ALT_DIR / "keywords.md").write_text("\n".join(klines))

    title_of = {p["slug"]: p["title"] for p in pages}
    cat_of = {}
    for p in pages:
        for w in tokens(p["title"]):
            cat_of.setdefault(w, defaultdict(int))
        # map each keyword to its dominant category
    idea_terms = [k for k, slugs in kw.items() if len(slugs) >= 5]
    dom = {}
    cat_count = defaultdict(lambda: defaultdict(int))
    for p in pages:
        for w in set(tokens(p["title"])) & set(idea_terms):
            cat_count[w][p["category"]] += 1
    for w, cc in cat_count.items():
        dom[w] = max(cc, key=cc.get)
    ilines = ["# Key-idea index - RHEL 10 docs structure", "",
              "Mechanically mined from page titles; each row groups the pages"
              " about one topic. Hooks paraphrase titles. Rows are grouped",
              " under the docs category where the topic's pages mostly live.",
              ""]
    last = None
    ideas = [(dom.get(k, "General"), k, slugs) for k, slugs in kw.items()
             if len(slugs) >= 5]
    ideas.sort()
    for c, k, slugs in ideas:
        if c != last:
            ilines += [f"## {c}", "", "| Idea | Locators | Hook |", "|---|---|---|"]
            last = c
        sample = "; ".join(title_of[s] for s in slugs[:3])
        ilines.append(f"| managing {k} | {'; '.join(slugs[:5])} ... |"
                      f" Pages about {k}, e.g. {sample} |")
    ilines.append("")
    (ALT_DIR / "ideas.md").write_text("\n".join(ilines))

    print(f"keywords: {len(kw)} terms; wrote structure.md, toc.json,"
          f" keywords.md, ideas.md")


if __name__ == "__main__":
    main()
