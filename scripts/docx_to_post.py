#!/usr/bin/env python3
"""Convert a Word .docx into a simplified-Chinese Jekyll page (-cn.md).

Step 1 of the pipeline:

    docx_to_post.py  →  cn_to_tw.py  →  translate_to_en.py  →  auto_link.py

(scripts/issue_to_article.py runs all four from a GitHub issue submission.)

Only the standard library is used (a .docx is a zip of XML), so python-docx is
not required.

Destinations (--dest)
- _posts   → _posts/<date>-<slug>-cn.md (layout: post, with date/author/era);
             images in assets/imgs/<date>-<slug>/
- people   → people/<slug>-cn.md (layout: page, optional aka:);
             images in assets/imgs/<slug>/
- glossary → glossary/<slug>-cn.md (layout: page); images in assets/imgs/<slug>/

What it does
- Paragraphs become markdown paragraphs; bold runs become **bold**;
  superscript / subscript runs become <sup> / <sub> (e.g. inline notes like
  （空格抬升，表尊重）).
- Paragraphs styled as headings (Heading 1..3 / 标题 1..3) become ###-style headings.
- Tables become markdown pipe tables.
- Embedded images are copied to the image directory as imageN.<ext> and
  emitted in the site's flex <div> gallery markup. Consecutive images are
  grouped in one gallery; a short centred paragraph right after an image group
  is used as its caption.

Usage
    python3 scripts/docx_to_post.py SOURCE.docx --slug national_lang_uni_n_dialects \
        --date 2026-11-25 [--title "国语统一与方言"] [--author 王昀] [--era 4]
    python3 scripts/docx_to_post.py SOURCE.docx --dest people --slug tsuichi --aka 少溪

The script prints the output path; review the generated markdown afterwards
(titles, captions and the closing date line usually need a human look).
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "_posts"
IMGS_DIR = ROOT / "assets" / "imgs"

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "pic": "http://schemas.openxmlformats.org/drawingml/2006/picture",
    "v": "urn:schemas-microsoft-com:vml",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}
W = "{%s}" % NS["w"]
R = "{%s}" % NS["r"]

# A paragraph directly after images is treated as their caption if it is centred
# and short, or if it is not a full sentence (no sentence-final punctuation).
MAX_CAPTION_LEN = 60
MAX_UNPUNCTUATED_CAPTION_LEN = 150
SENTENCE_END = tuple("。！？：；…”")

REFERENCES_RE = re.compile(r"^\**\s*(参考文献|参考资料|參考文獻|參考資料)\s*[:：]?\s*\**$")
# Closing line like "2026年11月26日于北京" ends the references list.
SIGNOFF_RE = re.compile(r"^\d{4}年\d{1,2}月\d{1,2}日")


@dataclass
class Block:
    kind: str  # "para" | "heading" | "images" | "table"
    text: str = ""
    level: int = 0
    centered: bool = False
    images: list[str] = field(default_factory=list)  # relationship ids
    rows: list[list[str]] = field(default_factory=list)


def load_relationships(zf: zipfile.ZipFile) -> dict[str, str]:
    """Map relationship id → target path inside the zip (e.g. word/media/image1.jpeg)."""
    rels = ET.fromstring(zf.read("word/_rels/document.xml.rels"))
    out = {}
    for rel in rels.findall("rel:Relationship", NS):
        target = rel.get("Target", "")
        if rel.get("TargetMode") == "External":
            continue
        out[rel.get("Id")] = "word/" + target.lstrip("/").removeprefix("word/")
    return out


def load_heading_styles(zf: zipfile.ZipFile) -> dict[str, int]:
    """Map styleId → heading level for heading-like paragraph styles."""
    levels: dict[str, int] = {}
    try:
        styles = ET.fromstring(zf.read("word/styles.xml"))
    except KeyError:
        return levels
    for st in styles.findall("w:style", NS):
        sid = st.get(W + "styleId", "")
        name_el = st.find("w:name", NS)
        name = name_el.get(W + "val", "") if name_el is not None else ""
        m = re.match(r"^(?:heading|标题)\s*(\d)$", name.strip(), flags=re.I)
        if m:
            levels[sid] = int(m.group(1))
    return levels


def run_text(run: ET.Element) -> str:
    parts = []
    for child in run:
        tag = child.tag
        if tag == W + "t":
            parts.append(child.text or "")
        elif tag == W + "tab":
            parts.append("\t")
        elif tag in (W + "br", W + "cr"):
            parts.append("\n")
    return "".join(parts)


def run_is_bold(run: ET.Element) -> bool:
    rpr = run.find("w:rPr", NS)
    if rpr is None:
        return False
    b = rpr.find("w:b", NS)
    return b is not None and b.get(W + "val", "true") not in ("0", "false")


def run_vert_align(run: ET.Element) -> str | None:
    """Return 'sup' / 'sub' for superscript / subscript runs, else None."""
    va = run.find("w:rPr/w:vertAlign", NS)
    if va is None:
        return None
    return {"superscript": "sup", "subscript": "sub"}.get(va.get(W + "val", ""))


def paragraph_images(p: ET.Element) -> list[str]:
    ids = [blip.get(R + "embed") for blip in p.iter("{%s}blip" % NS["a"])]
    ids += [img.get(R + "id") for img in p.iter("{%s}imagedata" % NS["v"])]
    return [i for i in ids if i]


def paragraph_text(p: ET.Element) -> str:
    """Join run text, wrapping bold stretches in ** ** and superscript /
    subscript stretches in <sup> / <sub>."""
    pieces: list[tuple[str, bool, str | None]] = []
    for run in p.iter(W + "r"):
        t = run_text(run)
        if t:
            pieces.append((t, run_is_bold(run), run_vert_align(run)))
    # merge adjacent runs with the same formatting so we don't emit **** or </sup><sup>.
    merged: list[tuple[str, bool, str | None]] = []
    for t, b, v in pieces:
        if merged and merged[-1][1:] == (b, v):
            merged[-1] = (merged[-1][0] + t, b, v)
        else:
            merged.append((t, b, v))
    out = []
    for t, b, v in merged:
        if v and t.strip():
            t = f"<{v}>{t}</{v}>"
        if b and t.strip():
            lead = t[: len(t) - len(t.lstrip())]
            trail = t[len(t.rstrip()):]
            out.append(f"{lead}**{t.strip()}**{trail}")
        else:
            out.append(t)
    return "".join(out).strip()


def plain_text(el: ET.Element) -> str:
    return "".join(run_text(r) for r in el.iter(W + "r")).strip()


def parse_document(zf: zipfile.ZipFile) -> list[Block]:
    doc = ET.fromstring(zf.read("word/document.xml"))
    body = doc.find("w:body", NS)
    heading_styles = load_heading_styles(zf)
    blocks: list[Block] = []
    for el in body:
        if el.tag == W + "p":
            ppr = el.find("w:pPr", NS)
            style = ""
            centered = False
            if ppr is not None:
                ps = ppr.find("w:pStyle", NS)
                style = ps.get(W + "val", "") if ps is not None else ""
                jc = ppr.find("w:jc", NS)
                centered = jc is not None and jc.get(W + "val") == "center"
            imgs = paragraph_images(el)
            if imgs:
                blocks.append(Block("images", images=imgs))
            text = paragraph_text(el)
            if not text:
                continue
            if style in heading_styles:
                blocks.append(Block("heading", text=text.strip("*"), level=heading_styles[style]))
            else:
                blocks.append(Block("para", text=text, centered=centered))
        elif el.tag == W + "tbl":
            rows = []
            for tr in el.findall("w:tr", NS):
                rows.append([plain_text(tc).replace("|", "\\|").replace("\n", " ")
                             for tc in tr.findall("w:tc", NS)])
            if rows:
                blocks.append(Block("table", rows=rows))
    return merge_image_blocks(blocks)


def merge_image_blocks(blocks: list[Block]) -> list[Block]:
    """Group consecutive image paragraphs into one gallery block."""
    out: list[Block] = []
    for b in blocks:
        if b.kind == "images" and out and out[-1].kind == "images":
            out[-1].images.extend(b.images)
        else:
            out.append(b)
    return out


def gallery_html(srcs: list[str], caption: str, max_height: int) -> str:
    alt = caption.replace('"', "'") if caption else ""
    lines = ['<div style="display: flex; justify-content: center; gap: 20px; flex-wrap: wrap; margin: 20px 0;">']
    for src in srcs:
        lines.append('    <div style="text-align: center;">')
        lines.append(f'        <img src="{src}" alt="{alt}" style="max-height: {max_height}px; border: 1px solid #eee;">')
        lines.append("    </div>")
    lines.append("</div>")
    if caption:
        lines.append(f'<p style="text-align: center;"><em>{caption}</em></p>')
    return "\n".join(lines)


def table_markdown(rows: list[list[str]]) -> str:
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    lines = ["| " + " | ".join(rows[0]) + " |", "| " + " | ".join([":---"] * width) + " |"]
    lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(lines)


def is_caption(b: Block | None) -> bool:
    if b is None or b.kind != "para":
        return False
    text = b.text.strip("*").strip()
    if b.centered and len(text) <= MAX_CAPTION_LEN:
        return True
    return len(text) <= MAX_UNPUNCTUATED_CAPTION_LEN and not text.endswith(SENTENCE_END)


def render(blocks: list[Block], image_srcs: dict[str, str]) -> str:
    parts: list[str] = []
    in_refs = False
    i = 0
    while i < len(blocks):
        b = blocks[i]
        if b.kind == "images":
            caption = ""
            nxt = blocks[i + 1] if i + 1 < len(blocks) else None
            if is_caption(nxt):
                caption = nxt.text.strip("*").strip()
                i += 1
            srcs = [image_srcs[r] for r in b.images if r in image_srcs]
            parts.append(gallery_html(srcs, caption, 300 if len(srcs) <= 2 else 200))
        elif b.kind == "heading":
            parts.append("#" * min(b.level + 2, 6) + " " + b.text)
        elif b.kind == "table":
            parts.append(table_markdown(b.rows))
        elif REFERENCES_RE.match(b.text):
            parts.append(f"**{REFERENCES_RE.match(b.text).group(1)}：**")
            in_refs = True
        elif in_refs and not SIGNOFF_RE.match(b.text):
            # Collapse runs of spaces the author used for alignment.
            item = "* " + re.sub(r"[ 　]{2,}", " ", b.text)
            if parts and parts[-1].startswith("* "):
                parts[-1] += "\n" + item
            else:
                parts.append(item)
        else:
            in_refs = False
            parts.append(b.text)
        i += 1
    return "\n\n".join(parts) + "\n"


def copy_images(zf: zipfile.ZipFile, blocks: list[Block], rels: dict[str, str], asset_dir: Path) -> dict[str, str]:
    """Copy referenced media into asset_dir in document order; return rId → site URL."""
    asset_dir.mkdir(parents=True, exist_ok=True)
    srcs: dict[str, str] = {}
    n = 0
    for b in blocks:
        for rid in b.images:
            if rid in srcs or rid not in rels:
                continue
            n += 1
            ext = Path(rels[rid]).suffix.lower()
            dest = asset_dir / f"image{n}{ext}"
            with zf.open(rels[rid]) as src, open(dest, "wb") as out:
                shutil.copyfileobj(src, out)
            srcs[rid] = "/" + dest.relative_to(ROOT).as_posix()
    return srcs


DESTINATIONS = ("_posts", "people", "glossary")


def output_paths(dest: str, slug: str, date: str | None) -> tuple[Path, Path]:
    """Return (the -cn.md path, the image directory) for a destination.

    Posts:  _posts/<date>-<slug>-cn.md, images in assets/imgs/<date>-<slug>/
    Pages:  people|glossary/<slug>-cn.md, images in assets/imgs/<slug>/
    """
    if dest == "_posts":
        return POSTS_DIR / f"{date}-{slug}-cn.md", IMGS_DIR / f"{date}-{slug}"
    return ROOT / dest / f"{slug}-cn.md", IMGS_DIR / slug


def post_front_matter(title: str, date: str, ref: str, author: str, era: str | None) -> str:
    lines = [
        "---",
        "layout: post",
        f'title: "{title}"',
        f"date: {date} 14:00:00 -0000",
        "categories: history",
        "lang: 简体中文",
        f"ref: {ref}",
    ]
    if era:
        lines.append(f"timeline_era: {era}")
    lines += [f"author: {author}", "---", ""]
    return "\n".join(lines)


def page_front_matter(title: str, ref: str, aka: str | None) -> str:
    # People/glossary titles stay unquoted: auto_link.py reads them verbatim.
    lines = ["---", "layout: page", f"title: {title}"]
    if aka:
        lines.append(f"aka: {aka}")
    lines += [f"ref: {ref}", "lang: 简体中文", "---", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docx", type=Path)
    ap.add_argument("--dest", choices=DESTINATIONS, default="_posts", help="where the page goes")
    ap.add_argument("--slug", required=True, help="file name stem, also used as the `ref:` key")
    ap.add_argument("--date", help="YYYY-MM-DD (required for _posts)")
    ap.add_argument("--title", help="title (default: first paragraph of the document)")
    ap.add_argument("--author", default="王昀", help="_posts only")
    ap.add_argument("--era", help="timeline_era value, _posts only")
    ap.add_argument("--aka", help="people only: other names, e.g. 少溪、善恺")
    ap.add_argument("--force", action="store_true", help="overwrite an existing page")
    args = ap.parse_args(argv)

    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.slug):
        ap.error("--slug may only contain letters, digits, '-' and '_'")
    if args.dest == "_posts" and not (args.date and re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date)):
        ap.error("--date YYYY-MM-DD is required for _posts")

    out_path, asset_dir = output_paths(args.dest, args.slug, args.date)
    if out_path.exists() and not args.force:
        print(f"{out_path.relative_to(ROOT)} already exists; pass --force to overwrite", file=sys.stderr)
        return 1

    with zipfile.ZipFile(args.docx) as zf:
        rels = load_relationships(zf)
        blocks = parse_document(zf)
        title = args.title
        if not title:
            first = next(b for b in blocks if b.kind in ("para", "heading"))
            title = first.text.strip("*")
            blocks.remove(first)
        elif blocks and blocks[0].kind in ("para", "heading") and blocks[0].text.strip("*") == title:
            blocks.pop(0)  # the document repeats the title as its first line
        image_srcs = copy_images(zf, blocks, rels, asset_dir)

    body = render(blocks, image_srcs)
    if args.dest == "_posts":
        body = f"作者：{args.author}\n\n" + body
        fm = post_front_matter(title.replace('"', '\\"'), args.date, args.slug, args.author, args.era)
    else:
        fm = page_front_matter(title, args.slug, args.aka if args.dest == "people" else None)
    out_path.write_text(fm + "\n" + body, encoding="utf-8")
    print(out_path.relative_to(ROOT))
    print(f"{len(image_srcs)} image(s) → {asset_dir.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
