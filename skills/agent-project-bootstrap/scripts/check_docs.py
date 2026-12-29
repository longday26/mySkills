#!/usr/bin/env python3
"""Read-only drift check for a repository's agent knowledge system.

Usage:
    python check_docs.py [REPO_ROOT] [--index PATH] [--entry FILE]
                         [--adapter FILE] [--entry-max-lines N]
                         [--style] [--lifecycle]

Default checks:
  error    a relative link target does not exist
  warning  a link resolves only from the repository root
  error    a repo path with a file extension, written in a code span, does not exist
  warning  a directory-style repo path in a code span does not exist
  warning  a page next to the index is not listed in the index (the index may list
           pages as links or as code spans)
  warning  the same long line appears in several files (copy drift)
  warning  the root entry file is longer than --entry-max-lines (a signal, not a target)
  warning  a declared adapter does not point at the canonical entry file
  warning  a credential-looking value appears in a doc

Not checked:
  paths that point at another repository or at a module name (the first segment
  is not a top-level entry of this repo), code spans containing spaces (usually
  commands), bare file names, and fenced code blocks.

Opt-in:
  --style also flags filler words.
  --lifecycle also requires an "Update when" line on every page an index lists,
  when that index promises lifecycle metadata ("Source of truth").

Add <!-- check-docs: ignore --> to the end of a line to skip that line.

The script never writes. Exit code is 1 when there are errors, otherwise 0.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

IGNORE = "<!-- check-docs: ignore -->"
INDEX_CANDIDATES = (Path("docs/development/README.md"), Path("docs/dev/README.md"))
SKIP_DIRS = {
    ".git", "node_modules", "target", "dist", "build", "out", "vendor",
    ".venv", "venv", "__pycache__", ".next", ".idea", ".vscode", "latestVer",
}
MAX_BYTES = 1_000_000
DUP_MIN_LEN = 24

LINK = re.compile(r"\[[^\]]*\]\(\s*([^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
CODE_SPAN = re.compile(r"`([^`]+)`")
EXT = re.compile(
    r"\.(ts|tsx|js|jsx|mjs|cjs|py|rs|go|java|kt|kts|rb|php|c|h|cc|cpp|hpp|cs|swift"
    r"|md|json|toml|yaml|yml|ini|lock|svg|png|jpg|jpeg|ico|css|scss|html|sh|ps1|bat|sql|txt)$",
    re.IGNORECASE,
)
SKIP_CHARS = set("<>*…~{}|$\\:")
SECRET = re.compile(
    r"(?i)\b(api[_-]?key|secret|password|passwd|token|cookie|authorization)\b"
    r"\s*[:=]\s*[\"']?([A-Za-z0-9_\-./+=]{16,})"
)
PRIVATE_KEY = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
PLACEHOLDER = re.compile(r"(\{\{|\$\{|<|…|\bYOUR_|\bxxx|\bTODO\b)", re.IGNORECASE)
FILLER_CN = ("值得注意的是", "赋能", "强大", "无缝", "优雅", "基本上", "事实上")
FILLER_EN = (
    "seamless", "seamlessly", "robust", "powerful", "leverage", "leveraging",
    "simply", "effectively", "comprehensive", "first-class", "under the hood",
    "in order to", "it's important to note",
)
FILLER_EN_RE = re.compile(
    r"\b(" + "|".join(re.escape(word) for word in FILLER_EN) + r")\b", re.IGNORECASE
)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, text: str) -> None:
        self.errors.append(text)

    def warn(self, text: str) -> None:
        self.warnings.append(text)


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.name


def collect_docs(root: Path) -> list[Path]:
    docs = [p for p in root.glob("*.md") if p.is_file()]
    for extra in (Path("docs"), Path(".codebuddy/rules")):
        base = root / extra
        if not base.is_dir():
            continue
        for path in base.rglob("*.md"):
            if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
                continue
            if path.is_file():
                docs.append(path)
    return sorted(set(docs))


def visible_lines(text: str) -> list[tuple[int, str]]:
    """Line numbers and content, skipping fenced blocks and ignored lines."""
    out: list[tuple[int, str]] = []
    fence = ""
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not fence:
                fence = marker
            elif stripped.startswith(fence):
                fence = ""
            continue
        if not fence and IGNORE not in line:
            out.append((number, line))
    return out


def skip_token(token: str) -> bool:
    if not token or token[0] in "-@":
        return True
    if "://" in token or any(ch in SKIP_CHARS for ch in token):
        return True
    return any(ch.isspace() for ch in token)


def check_links(path: Path, root: Path, lines: list[tuple[int, str]], report: Report) -> None:
    name = rel(path, root)
    for number, line in lines:
        for target in LINK.findall(line):
            if target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
                continue
            if any(ch in SKIP_CHARS for ch in target):
                continue
            clean = unquote(target.split("#", 1)[0])
            if not clean or (path.parent / clean).exists():
                continue
            if not clean.startswith(("./", "../")) and (root / clean).exists():
                report.warn(
                    f"{name}:{number} link resolves only from the repository root; "
                    f"write it relative to this file: {target}"
                )
            else:
                report.error(f"{name}:{number} link target does not exist: {target}")


def check_paths(path: Path, root: Path, lines: list[tuple[int, str]], report: Report) -> None:
    name = rel(path, root)
    top = {entry.name for entry in root.iterdir()}
    for number, line in lines:
        for token in CODE_SPAN.findall(line):
            token = token.strip()
            if skip_token(token) or "(" in token or ")" in token or "/" not in token:
                continue
            relative = token.startswith(("./", "../"))
            if not relative and token.split("/", 1)[0] not in top:
                continue  # another repository or a module name
            if (path.parent if relative else root).joinpath(token).exists():
                continue
            if EXT.search(token):
                report.error(f"{name}:{number} path does not exist: {token}")
            else:
                report.warn(f"{name}:{number} path does not exist, please confirm: {token}")


def check_secrets(path: Path, root: Path, lines: list[tuple[int, str]], report: Report) -> None:
    name = rel(path, root)
    for number, line in lines:
        plain = CODE_SPAN.sub("", line)
        if PRIVATE_KEY.search(plain):
            report.warn(f"{name}:{number} looks like a private key block")
        for _, value in SECRET.findall(plain):
            if not PLACEHOLDER.search(value):
                report.warn(f"{name}:{number} looks like a credential value; keep only a pointer")


def check_style(path: Path, root: Path, lines: list[tuple[int, str]], report: Report) -> None:
    name = rel(path, root)
    for number, line in lines:
        plain = CODE_SPAN.sub("", line)
        if "filler" in plain.lower() or "填充词" in plain:
            continue  # the line that lists filler words
        for word in FILLER_CN:
            if word in plain:
                report.warn(f"{name}:{number} filler word: {word}")
        for match in FILLER_EN_RE.findall(plain):
            report.warn(f"{name}:{number} filler word: {match.lower()}")


def check_duplicates(
    texts: dict[Path, list[tuple[int, str]]], root: Path, report: Report
) -> None:
    seen: dict[str, set[str]] = {}
    for path, lines in texts.items():
        name = rel(path, root)
        for _, line in lines:
            value = line.strip()
            if len(value) < DUP_MIN_LEN or value.startswith("#"):
                continue
            if not re.search(r"[\w一-鿿]", value):
                continue
            seen.setdefault(value, set()).add(name)
    for value, files in seen.items():
        if len(files) > 1:
            report.warn(f"same line in {', '.join(sorted(files))}: {value[:60]}")


def check_index(root: Path, index: Path, lifecycle: bool, report: Report) -> None:
    pages_dir = index.parent
    text = index.read_text(encoding="utf-8", errors="replace")
    promises_metadata = "source of truth" in text.lower() or "真相" in text
    listed: set[str] = set()
    for _, line in visible_lines(text):
        for target in LINK.findall(line):
            if target.endswith(".md"):
                listed.add(Path(unquote(target.split("#", 1)[0])).name)
        for token in CODE_SPAN.findall(line):
            token = token.strip()
            if token.endswith(".md") and "/" not in token and "\\" not in token:
                listed.add(token)
    for name in sorted({p.name for p in pages_dir.glob("*.md") if p != index} - listed):
        report.warn(f"{rel(pages_dir / name, root)} is not listed in {rel(index, root)}")
    if not (lifecycle and promises_metadata):
        return
    for name in sorted(listed):
        page = pages_dir / name
        if not page.is_file():
            continue
        body = page.read_text(encoding="utf-8", errors="replace").lower()
        if "update when" not in body and "更新时机" not in body:
            report.warn(f"{rel(page, root)} has no 'Update when' line, promised by the index")


def check_entry(root: Path, entry: str, max_lines: int, report: Report) -> None:
    path = root / entry
    if not path.is_file():
        return
    lines = len(path.read_text(encoding="utf-8", errors="replace").splitlines())
    if lines > max_lines:
        report.warn(
            f"{entry} has {lines} lines (signal threshold {max_lines}); "
            f"move detail into on-demand pages if agents rarely need it"
        )


def check_adapters(root: Path, adapters: list[str], entry: str, report: Report) -> None:
    for name in adapters:
        path = root / name
        if not path.is_file():
            report.warn(f"declared adapter {name} does not exist")
            continue
        body = [
            line.strip()
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines()
            if line.strip()
        ]
        if len(body) == 1 and re.fullmatch(r"@\S+", body[0]):
            continue
        text = "\n".join(body)
        if entry not in text and Path(entry).name not in text:
            report.warn(f"adapter {name} does not point at the canonical entry {entry}")
        if len(body) > 40:
            report.warn(f"adapter {name} has {len(body)} lines; it may be a second copy of the rules")


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only check of an agent knowledge system")
    parser.add_argument("root", nargs="?", default=".", help="repository root, default: current directory")
    parser.add_argument("--index", help="index file; default: docs/development/README.md or docs/dev/README.md")
    parser.add_argument("--entry", default="AGENTS.md", help="canonical root entry file")
    parser.add_argument("--adapter", action="append", default=[], help="client adapter file; repeatable")
    parser.add_argument("--entry-max-lines", type=int, default=160, help="signal threshold for the entry file")
    parser.add_argument("--style", action="store_true", help="also flag filler words")
    parser.add_argument(
        "--lifecycle",
        action="store_true",
        help="also require an 'Update when' line on pages listed in an index that promises lifecycle metadata",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"not a directory: {root}")
        return 2

    index: Path | None = None
    if args.index:
        index = Path(args.index)
        if not index.is_absolute():
            index = root / index
        if not index.is_file():
            print(f"index not found: {index}")
            return 2
    else:
        index = next((root / c for c in INDEX_CANDIDATES if (root / c).is_file()), None)

    docs = [p for p in collect_docs(root) if p.stat().st_size <= MAX_BYTES]
    report = Report()
    texts: dict[Path, list[tuple[int, str]]] = {}
    for path in docs:
        lines = visible_lines(path.read_text(encoding="utf-8", errors="replace"))
        texts[path] = lines
        check_links(path, root, lines, report)
        check_paths(path, root, lines, report)
        check_secrets(path, root, lines, report)
        if args.style:
            check_style(path, root, lines, report)
    check_duplicates(texts, root, report)
    if index is not None:
        check_index(root, index, args.lifecycle, report)
    check_entry(root, args.entry, args.entry_max_lines, report)
    check_adapters(root, args.adapter, args.entry, report)

    print(f"checked {root}")
    print(f"{len(docs)} docs: {', '.join(rel(p, root) for p in docs)}")
    if index is not None:
        print(f"index: {rel(index, root)}")
    for title, items in (("errors", report.errors), ("warnings", report.warnings)):
        if items:
            print(f"\n[{title}] {len(items)}")
            for item in items:
                print(f"  - {item}")
    print(f"\nresult: {len(report.errors)} errors, {len(report.warnings)} warnings")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
