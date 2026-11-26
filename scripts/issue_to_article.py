#!/usr/bin/env python3
"""Turn an "Submit article (.docx)" GitHub issue into -cn / -tw / English pages.

Run by .github/workflows/article-from-issue.yml. It:

1. Re-fetches the issue from the API (so re-running the job picks up edits)
   and refuses unless the author is exactly $ALLOWED_SUBMITTER.
2. Parses the issue-form fields (see .github/ISSUE_TEMPLATE/submit-article.yml;
   the ### headings below must match the template's labels).
3. Downloads the single attached .docx (GitHub attachment URLs only) into a
   temp directory outside the repo.
4. Runs docx_to_post.py → cn_to_tw.py → translate_to_en.py → auto_link.py
   (linking only the new files).
5. Writes step outputs (branch, title, paths) and a PR body for
   peter-evans/create-pull-request.

Local dry run (no GitHub, no API key needed):

    python3 scripts/issue_to_article.py --body-file issue.md --docx ~/x.docx \
        --no-translate --issue 0

Issue text is treated as data only: values are validated and passed to the
scripts as argv, never through a shell.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
from docx_to_post import DESTINATIONS, output_paths  # noqa: E402
from translate_to_en import english_path_for  # noqa: E402

# Issue-form labels (the "### ..." headings GitHub renders) → field keys.
FIELDS = {
    "Word document (.docx)": "docx",
    "Destination": "dest",
    "File name (slug)": "slug",
    "Title (简体中文)": "title",
    "Date (posts only)": "date",
    "Author (posts only)": "author",
    "Timeline era (posts only)": "era",
    "Other names / aka (people only)": "aka",
}
NO_RESPONSE = "_No response_"
MAX_DOCX_BYTES = 25 * 1024 * 1024


class SubmissionError(Exception):
    """A problem with the submission itself; reported back on the issue."""


def gh_api(path: str, token: str) -> dict:
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def parse_form(body: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for m in re.finditer(r"^### (.+?)\s*\n(.*?)(?=^### |\Z)", body, flags=re.M | re.S):
        key = FIELDS.get(m.group(1).strip())
        if key:
            value = m.group(2).strip()
            values[key] = "" if value == NO_RESPONSE else value
    return values


def attachment_url(text: str, repo: str) -> str:
    pattern = (r"https://github\.com/(?:user-attachments/files|" + re.escape(repo) +
               r"/files)/\d+/[^\s)\"'<>]+")
    urls = list(dict.fromkeys(re.findall(pattern, text)))
    docx = [u for u in urls if u.lower().endswith(".docx")]
    if len(docx) != 1:
        raise SubmissionError(
            f"Attach exactly one .docx file in “Word document (.docx)” (found {len(docx)}). "
            "Only .docx is supported for now.")
    return docx[0]


def download(url: str, dest: Path) -> None:
    # No Authorization header: attachments of a public repo are public, and the
    # URL redirects to a storage host that must not receive the workflow token.
    req = urllib.request.Request(url, headers={"User-Agent": "clangreformers-article-bot"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read(MAX_DOCX_BYTES + 1)
    if len(data) > MAX_DOCX_BYTES:
        raise SubmissionError("The .docx is larger than 25 MB.")
    if not data.startswith(b"PK"):
        raise SubmissionError("The attachment is not a valid .docx (zip) file.")
    dest.write_bytes(data)


def validate(form: dict[str, str], created_at: str) -> dict[str, str | None]:
    dest = form.get("dest", "")
    if dest not in DESTINATIONS:
        raise SubmissionError(f"Destination must be one of {', '.join(DESTINATIONS)}.")
    slug = form.get("slug", "")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", slug):
        raise SubmissionError("File name may only contain letters, digits, '-' and '_' (e.g. tsuichi).")
    if slug.endswith(("-cn", "-tw", "-en")):
        raise SubmissionError("Leave the -cn / -tw / -en suffix off the file name; it is added for you.")
    date = form.get("date") or created_at[:10]
    if dest == "_posts" and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise SubmissionError("Date must look like 2026-11-25.")
    era_m = re.match(r"\s*(\d)", form.get("era", ""))
    title = form.get("title", "").replace("\n", " ").strip()
    aka = form.get("aka", "").replace("\n", " ").strip()
    author = form.get("author", "").replace("\n", " ").strip() or "王昀"
    return {
        "dest": dest, "slug": slug, "date": date if dest == "_posts" else None,
        "title": title or None, "author": author, "era": era_m.group(1) if era_m else None,
        "aka": aka or None,
    }


def run(script: str, *args: str) -> None:
    print(f"$ {script} {' '.join(args)}", flush=True)
    proc = subprocess.run([sys.executable, str(SCRIPTS / script), *args], cwd=ROOT,
                          capture_output=True, text=True)
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        msg = (proc.stderr.strip().splitlines() or proc.stdout.strip().splitlines() or ["failed"])[-1]
        raise SubmissionError(f"`{script}` failed: {msg}")


def convert(docx: Path, sub: dict[str, str | None], translate: bool) -> list[Path]:
    cn_path, img_dir = output_paths(sub["dest"], sub["slug"], sub["date"])
    args = [str(docx), "--dest", sub["dest"], "--slug", sub["slug"]]
    for flag in ("date", "title", "era", "aka"):
        if sub[flag]:
            args += [f"--{flag}", sub[flag]]
    if sub["dest"] == "_posts":
        args += ["--author", sub["author"]]
    run("docx_to_post.py", *args)
    run("cn_to_tw.py", str(cn_path))
    pages = [cn_path, cn_path.with_name(cn_path.name[: -len("-cn.md")] + "-tw.md")]
    if translate:
        run("translate_to_en.py", str(cn_path))
        pages.append(english_path_for(cn_path))
    run("auto_link.py", *map(str, pages))
    return pages + ([img_dir] if img_dir.exists() else [])


def pr_body(issue: int, sub: dict, paths: list[Path], translated: bool) -> str:
    rel = [p.relative_to(ROOT).as_posix() for p in paths]
    lines = [
        f"Generated from #{issue} by `scripts/issue_to_article.py`.",
        "",
        "**Files**",
        *[f"- `{r}`" for r in rel],
        "",
        "**Review before merging**",
        "- [ ] Proofread the -cn page against the .docx (captions, references, sign-off line)",
        "- [ ] Spot-check the -tw conversion (OpenCC occasionally picks the wrong character; "
        "add recurring fixes to `PHRASE_FIXUPS` in `scripts/cn_to_tw.py`)",
        "- [ ] Proofread the English translation, especially names and book titles"
        if translated else "- [ ] English page was **not** generated; add it before merging",
    ]
    if sub["dest"] == "people":
        lines.append("- [ ] Add the person to `people/people.md`, `people-cn.md` and `people-tw.md`")
        lines.append("- [ ] Optionally run `python3 scripts/auto_link.py` to link existing mentions site-wide")
    elif sub["dest"] == "glossary":
        lines.append("- [ ] Add the term to `glossary/glossary.md`, `glossary-cn.md` and `glossary-tw.md`")
        lines.append("- [ ] Optionally run `python3 scripts/auto_link.py` to link existing mentions site-wide")
    lines += ["", f"Closes #{issue}"]
    return "\n".join(lines) + "\n"


def write_outputs(outputs: dict[str, str]) -> None:
    out_file = os.environ.get("GITHUB_OUTPUT")
    for k, v in outputs.items():
        print(f"{k}={v}")
    if not out_file:
        return
    with open(out_file, "a", encoding="utf-8") as fh:
        for k, v in outputs.items():
            delim = "EOF_" + os.urandom(8).hex()
            fh.write(f"{k}<<{delim}\n{v}\n{delim}\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--issue", type=int, default=int(os.environ.get("ISSUE_NUMBER", "0")))
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "clangreformers/clangreformers.github.io"))
    ap.add_argument("--body-file", type=Path, help="local test: read the issue body from a file")
    ap.add_argument("--docx", type=Path, help="local test: use this .docx instead of downloading")
    ap.add_argument("--no-translate", action="store_true", help="skip the English page")
    args = ap.parse_args()

    work = Path(os.environ.get("RUNNER_TEMP", tempfile.gettempdir())) / f"article-{args.issue}"
    work.mkdir(parents=True, exist_ok=True)
    error_file = work / "error.txt"
    error_file.unlink(missing_ok=True)

    try:
        if args.body_file:
            body, created_at = args.body_file.read_text(encoding="utf-8"), "1970-01-01T00:00:00Z"
        else:
            token = os.environ["GITHUB_TOKEN"]
            allowed = os.environ.get("ALLOWED_SUBMITTER", "").strip()
            issue = gh_api(f"/repos/{args.repo}/issues/{args.issue}", token)
            author = issue["user"]["login"]
            if not allowed or author.lower() != allowed.lower():
                # Not reported on the issue: strangers get no feedback loop.
                print(f"Refusing submission from {author!r}", file=sys.stderr)
                return 2
            body, created_at = issue.get("body") or "", issue["created_at"]

        form = parse_form(body)
        sub = validate(form, created_at)
        if args.docx:
            docx = args.docx.resolve()
        else:
            docx = work / "submission.docx"
            download(attachment_url(form.get("docx", ""), args.repo), docx)

        paths = convert(docx, sub, translate=not args.no_translate)
    except SubmissionError as e:
        error_file.write_text(str(e), encoding="utf-8")
        print(f"::error::{e}", file=sys.stderr)
        write_outputs({"error_file": str(error_file)})
        return 1

    body_path = work / "pr_body.md"
    body_path.write_text(pr_body(args.issue, sub, paths, not args.no_translate), encoding="utf-8")
    write_outputs({
        "branch": f"article/issue-{args.issue}",
        "title": f"Add {sub['dest']}/{sub['slug']} (cn/tw/en) from #{args.issue}",
        "add_paths": "\n".join(p.relative_to(ROOT).as_posix() for p in paths),
        "body_path": str(body_path),
        "error_file": str(error_file),
    })
    return 0


if __name__ == "__main__":
    sys.exit(main())
