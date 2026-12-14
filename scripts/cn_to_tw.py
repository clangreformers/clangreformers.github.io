#!/usr/bin/env python3
"""Convert a simplified-Chinese post (-cn.md) into its traditional-Chinese twin (-tw.md).

Step 2 of the post pipeline:

    docx_to_post.py  →  cn_to_tw.py  →  (translate to English)  →  auto_link.py

- Text is converted with OpenCC `s2tw` (Taiwan standard characters). Measured
  against the hand-reviewed -tw posts, s2tw is the closest of s2t/s2tw/s2twp.
- Chinese curly quotes become Taiwan-style corner brackets: “” → 「」, ‘’ → 『』.
- Front matter: `lang:` becomes 繁體中文 and title/author/aka are converted; other
  keys (date, ref, timeline_era, …) are kept so the language switcher pairs the pages.
  Works for _posts, people/ and glossary/ pages alike.
- Jekyll link targets `xxx-cn.md` are rewritten to `xxx-tw.md`. Only CJK text is
  touched by OpenCC, so URLs, liquid tags and HTML stay intact.
- PHRASE_FIXUPS lists s2tw outputs this site writes differently; extend it as
  reviewers find more.

Usage
    python3 scripts/cn_to_tw.py _posts/2026-11-25-national_lang_uni_n_dialects-cn.md [--force]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import opencc

ROOT = Path(__file__).resolve().parents[1]

QUOTE_MAP = str.maketrans({"“": "「", "”": "」", "‘": "『", "’": "』"})

# s2tw output → the form used on this site.
PHRASE_FIXUPS = {
    "註音": "注音",      # 注音符號 / 注音字母, never 註音
    "戇": "戆",
    "併發布": "並發布",  # 成立并发布 = 成立 + 並 + 發布, not 併發
    "迴歸熱": "回歸熱",  # relapsing fever
    "添制": "添製",
    "王東傑": "王東杰",  # author of 《声入心通》; personal names keep their own character
    "幹治士": "干治士",  # Georgius Candidius; transliterated name, not 幹
    "雲：「": "云：「",  # 云 = "says" before a quotation, not 雲 (cloud)
    "餘以為": "余以為",  # 余 = "I" in classical quotations
    "復母音": "複母音",  # compound vowel (复 = 複, not 復)
    "復主音": "複主音",
    "白話字併成書": "白話字並成書",  # 并 = 並 (and), not 併
    "羅馬化併入": "羅馬化並入",
    "國語週刊": "國語周刊",  # journal title, written 《國語周刊》 on this site
    "譭譽": "毀譽",
    "嶽麓書社": "岳麓書社",  # publisher's name
    "地方誌": "地方志",
}

_converter = opencc.OpenCC("s2tw")


def convert_text(text: str) -> str:
    out = _converter.convert(text).translate(QUOTE_MAP)
    for wrong, right in PHRASE_FIXUPS.items():
        out = out.replace(wrong, right)
    return re.sub(r"(\{%\s*link\s+[^%]*?)-cn\.md(\s*%\})", r"\1-tw.md\2", out)


def convert_front_matter(fm: str) -> str:
    lines = []
    for line in fm.splitlines():
        if line.startswith("lang:"):
            line = "lang: 繁體中文"
        elif line.startswith(("title:", "author:", "aka:")):
            line = convert_text(line)
        lines.append(line)
    return "\n".join(lines)


def tw_path_for(cn_path: Path) -> Path:
    if not cn_path.name.endswith("-cn.md"):
        raise SystemExit(f"{cn_path} is not a -cn.md file")
    return cn_path.with_name(cn_path.name[: -len("-cn.md")] + "-tw.md")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cn_post", type=Path)
    ap.add_argument("--force", action="store_true", help="overwrite an existing -tw.md")
    args = ap.parse_args()

    src = args.cn_post.resolve()
    dest = tw_path_for(src)
    if dest.exists() and not args.force:
        print(f"{dest} exists; pass --force to overwrite", file=sys.stderr)
        return 1

    text = src.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not m:
        raise SystemExit(f"{src} has no front matter")
    out = "---\n" + convert_front_matter(m.group(1)) + "\n---\n" + convert_text(text[m.end():])
    dest.write_text(out, encoding="utf-8")
    print(dest.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
