#!/usr/bin/env python3
"""Translate a simplified-Chinese post (-cn.md) into its English twin (-en.md).

Step 3 of the post pipeline:

    docx_to_post.py  →  cn_to_tw.py  →  translate_to_en.py  →  auto_link.py

The translation itself is done by Claude (Anthropic API). What this script adds
is consistency with the rest of the site:

- A name glossary (Chinese → English) is built from the people/ and glossary/
  pages, pairing `xxx-cn.md` with `xxx.md` by slug, plus EXTRA_NAMES below. The
  model is told to use exactly these spellings, so auto_link.py can find and
  link them afterwards (e.g. 黎锦熙 → Li Jinxi, 崔骥 → Tsui Chi).
- Markdown/HTML/Liquid markup is preserved; existing links are stripped first
  because auto_link.py re-adds them for the English pages.
- Front matter is rewritten (title translated, lang: English, author in pinyin).

Usage
    pip install anthropic          # one-time
    export ANTHROPIC_API_KEY=...
    python3 scripts/translate_to_en.py _posts/2026-11-25-national_lang_uni_n_dialects-cn.md

    # Inspect the glossary / prompt without calling the API:
    python3 scripts/translate_to_en.py _posts/...-cn.md --dry-run

Always proofread the result; the model can still slip on obscure book titles.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from auto_link import parse_frontmatter, split_chinese_title, split_english_title  # noqa: E402

DEFAULT_MODEL = "claude-opus-5-5"

# People without their own page, spelled the way existing English posts do.
EXTRA_NAMES = {
    "王昀": "Yun Wang",
    "吴稚晖": "Wu Zhihui",
    "吴敬恒": "Wu Jingheng (Wu Zhihui)",
    "钱玄同": "Qian Xuantong",
    "刘半农": "Liu Bannong",
    "赵元任": "Zhao Yuanren",
    "胡适": "Hu Shi",
    "魏建功": "Wei Jiangong",
    "罗常培": "Luo Changpei",
    "劳乃宣": "Lao Naixuan",
    "王照": "Wang Zhao",
    "陈懋治": "Chen Maozhi",
    "何容": "He Rong",
    "国语运动": "Mandarin Language Movement",
    "国语罗马字": "Gwoyeu Romatzyh",
    "注音符号": "Zhuyin Fuhao (phonetic symbols)",
}

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(\{\{\s*site\.baseurl\s*\}\}\{%\s*link\s+[^%]+%\}\)")
HTML_LINK_RE = re.compile(r'<a href="\{\{\s*site\.baseurl\s*\}\}\{%\s*link\s+[^%]+%\}">([^<]+)</a>')

SYSTEM_PROMPT = """You translate Chinese historical essays about the Chinese National Language \
(Guoyu) Movement into fluent, faithful English for a Jekyll website.

Rules:
- Output only the translated markdown body, nothing else.
- Preserve all markdown, HTML tags, attributes, image paths and Liquid tags exactly; translate \
only human-readable text (including alt="" and caption text).
- Use the glossary spellings exactly for people, organizations and terms.
- Book and article titles: translate them; italicize books (*Title*), quote articles ("Title"); \
add pinyin in parentheses only when it helps identify a well-known work.
- Keep quotations as quotations; do not summarize or omit sentences.
- Dates: "2026年11月26日于北京" → "November 26, 2026 in Beijing". \
"参考文献：" → "**References:**".
"""


def build_glossary() -> dict[str, str]:
    glossary: dict[str, str] = {}
    for folder, is_people in ((ROOT / "people", True), (ROOT / "glossary", False)):
        for cn in sorted(folder.glob("*-cn.md")):
            en = cn.with_name(cn.name[: -len("-cn.md")] + ".md")
            if not en.exists():
                continue
            cn_title = parse_frontmatter(cn.read_text(encoding="utf-8"))[0].get("title", "").strip()
            en_title = parse_frontmatter(en.read_text(encoding="utf-8"))[0].get("title", "").strip()
            if not cn_title or not en_title:
                continue
            if is_people:
                cn_names = split_chinese_title(cn_title)
                en_names = split_english_title(en_title, en.stem)
                if cn_names and en_names:
                    glossary[cn_names[0]] = en_names[0]
            else:
                glossary[cn_title] = en_title
    glossary.update(EXTRA_NAMES)
    return glossary


def strip_links(body: str) -> str:
    body = MD_LINK_RE.sub(r"\1", body)
    return HTML_LINK_RE.sub(r"\1", body)


def relevant_glossary(body: str, glossary: dict[str, str]) -> dict[str, str]:
    return {k: v for k, v in glossary.items() if k in body}


def chunk_paragraphs(body: str, max_chars: int) -> list[str]:
    """Split on blank lines into chunks under max_chars, never splitting an HTML block."""
    chunks, cur = [], ""
    for para in re.split(r"\n{2,}", body.strip()):
        if cur and len(cur) + len(para) > max_chars:
            chunks.append(cur)
            cur = ""
        cur = f"{cur}\n\n{para}" if cur else para
    if cur:
        chunks.append(cur)
    return chunks


def translate(text: str, glossary: dict[str, str], model: str) -> str:
    import anthropic

    client = anthropic.Anthropic()
    gloss = "\n".join(f"{k} → {v}" for k, v in glossary.items())
    resp = client.messages.create(
        model=model,
        max_tokens=16000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Glossary:\n{gloss}\n\nTranslate:\n\n{text}"}],
    )
    return "".join(block.text for block in resp.content if block.type == "text").strip()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cn_post", type=Path)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--chunk-chars", type=int, default=6000, help="max Chinese characters per request")
    ap.add_argument("--dry-run", action="store_true", help="print glossary and chunks, don't call the API")
    ap.add_argument("--force", action="store_true", help="overwrite an existing -en.md")
    args = ap.parse_args()

    src = args.cn_post.resolve()
    if not src.name.endswith("-cn.md"):
        raise SystemExit(f"{src} is not a -cn.md file")
    dest = src.with_name(src.name[: -len("-cn.md")] + "-en.md")
    if dest.exists() and not args.force and not args.dry_run:
        print(f"{dest} exists; pass --force to overwrite", file=sys.stderr)
        return 1

    text = src.read_text(encoding="utf-8")
    fm, body_start = parse_frontmatter(text)
    body = strip_links(text[body_start:])
    glossary = relevant_glossary(body + fm.get("title", ""), build_glossary())
    chunks = chunk_paragraphs(body, args.chunk_chars)

    if args.dry_run:
        print("Glossary:")
        for k, v in glossary.items():
            print(f"  {k} → {v}")
        print(f"\n{len(chunks)} chunk(s): {[len(c) for c in chunks]} chars")
        return 0
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY is not set")

    title = translate(f"Translate this article title only: {fm.get('title', '').strip(chr(34))}",
                      glossary, args.model).strip('"')
    out_body = "\n\n".join(translate(c, glossary, args.model) for c in chunks)

    header = text[:body_start]
    header = re.sub(r"^title:.*$", f'title: "{title}"', header, count=1, flags=re.M)
    header = re.sub(r"^lang:.*$", "lang: English", header, count=1, flags=re.M)
    author = fm.get("author", "")
    if author:
        header = re.sub(r"^author:.*$", f"author: {glossary.get(author, author)}", header, count=1, flags=re.M)
    dest.write_text(header + "\n" + out_body + "\n", encoding="utf-8")
    print(dest.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
