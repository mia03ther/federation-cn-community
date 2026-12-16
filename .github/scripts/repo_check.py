#!/usr/bin/env python3
"""Lightweight quality checks for the Federation CN community Markdown repository."""

from __future__ import annotations

import argparse
import concurrent.futures
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Iterable

MAX_FILE_SIZE_BYTES = 2 * 1024 * 1024
DISALLOWED_SUFFIXES = (".pdf", ".zip", ".tar.gz", ".tgz", ".docx", ".pptx")
CONTENT_DIRS = (
    Path("literature/notes"),
    Path("bittensor/101"),
    Path("bittensor/camp"),
    Path("bittensor/subnets"),
    Path("bittensor/reports"),
)
EXEMPT_FILENAMES = {"README.md", "TEMPLATE.md"}
LOWERCASE_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*\.md$")
H1_RE = re.compile(r"(?m)^#\s+\S")
FENCE_OPEN_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})")
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
BANNED_PLACEHOLDER_PATTERNS = (
    re.compile(r"arXiv:\s*(?:xxxx|\d{4}\.x+)", re.IGNORECASE),
    re.compile(r"待补原\s*PDF\s*链接"),
    re.compile(r"\bTODO:"),
    re.compile(r"\bTBD\b"),
)


def _strip_fenced_code(text: str) -> str:
    """Remove CommonMark/GFM fenced code blocks, including indented fences."""
    out_lines: list[str] = []
    fence_char: str | None = None
    fence_len = 0
    for line in text.splitlines(keepends=True):
        if fence_char is None:
            match = FENCE_OPEN_RE.match(line)
            if match:
                run = match.group(1)
                # Per CommonMark, backtick fence info strings cannot contain backticks.
                rest = line[match.end() :]
                if run[0] == "`" and "`" in rest:
                    out_lines.append(line)
                else:
                    fence_char = run[0]
                    fence_len = len(run)
                    out_lines.append("\n")
            else:
                out_lines.append(line)
        else:
            stripped = line.lstrip(" \t").rstrip("\r\n")
            if (
                stripped
                and all(ch == fence_char for ch in stripped.rstrip(" \t"))
                and len(stripped.rstrip(" \t")) >= fence_len
            ):
                fence_char = None
                fence_len = 0
            out_lines.append("\n")
    return "".join(out_lines)


def _strip_inline_code(text: str) -> str:
    """Remove CommonMark inline code spans with exact-length backtick matching."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] != "`":
            out.append(text[i])
            i += 1
            continue
        j = i
        while j < n and text[j] == "`":
            j += 1
        run_len = j - i
        # Scan forward for a closing backtick run of exact length run_len
        k = j
        found_end = -1
        while k < n:
            if text[k] != "`":
                k += 1
                continue
            m = k
            while m < n and text[m] == "`":
                m += 1
            if m - k == run_len:
                found_end = m
                break
            k = m
        if found_end != -1:
            out.append(" ")
            i = found_end
        else:
            out.append(text[i:j])
            i = j
    return "".join(out)


def strip_code(text: str) -> str:
    """Remove fenced and inline code spans so examples do not trigger false positives."""
    return _strip_inline_code(_strip_fenced_code(text))


def iter_repo_files(root: Path) -> Iterable[Path]:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if ".git" in rel_parts:
            continue
        yield path


def load_markdown_files(root: Path) -> tuple[dict[Path, str], list[str]]:
    """Read all Markdown files once using utf-8-sig; collect clean encoding errors."""
    contents: dict[Path, str] = {}
    errors: list[str] = []
    for path in iter_repo_files(root):
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(root).as_posix()
        try:
            contents[path] = path.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            errors.append(f"[encoding] Markdown file must be UTF-8 encoded: {rel}")
    return contents, errors


def extract_link_target(raw_target: str) -> str:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        return target[1 : target.index(">")].strip()
    # Strip optional title portion: ./file.md "Title"
    if " " in target:
        target = target.split(" ", 1)[0]
    return target


def check_binary_and_size(root: Path) -> list[str]:
    errors: list[str] = []
    for path in iter_repo_files(root):
        rel = path.relative_to(root).as_posix()
        lower_name = path.name.lower()
        if any(lower_name.endswith(suffix) for suffix in DISALLOWED_SUFFIXES):
            errors.append(f"[binary] Disallowed attachment type: {rel}")
        size = path.stat().st_size
        if size > MAX_FILE_SIZE_BYTES:
            size_mb = size / (1024 * 1024)
            errors.append(f"[size] File exceeds 2 MB ({size_mb:.2f} MB): {rel}")
    return errors


def check_content_naming_and_h1(root: Path, md_contents: dict[Path, str]) -> list[str]:
    errors: list[str] = []
    for content_dir in CONTENT_DIRS:
        abs_dir = root / content_dir
        if not abs_dir.exists():
            continue
        for path in sorted(abs_dir.rglob("*")):
            if not path.is_file() or path.suffix.lower() != ".md":
                continue
            rel = path.relative_to(root).as_posix()
            if path.name in EXEMPT_FILENAMES:
                continue
            if not LOWERCASE_SLUG_RE.match(path.name):
                errors.append(
                    f"[naming] Content filename must be lowercase letters/digits/hyphens/underscores: {rel}"
                )
            text = md_contents.get(path)
            if text is None:
                continue
            if not H1_RE.search(strip_code(text)):
                errors.append(f"[structure] Content file missing top-level '# ' H1 heading: {rel}")
    return errors


def check_relative_links(root: Path, md_contents: dict[Path, str]) -> list[str]:
    errors: list[str] = []
    root_resolved = root.resolve()
    for path, text in sorted(md_contents.items()):
        rel = path.relative_to(root).as_posix()
        cleaned = strip_code(text)
        for match in MARKDOWN_LINK_RE.finditer(cleaned):
            raw_target = extract_link_target(match.group(1))
            if not raw_target or raw_target.startswith("#"):
                continue
            lower = raw_target.lower()
            if lower.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            path_part = raw_target.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            decoded = urllib.parse.unquote(path_part)
            resolved = (root / decoded.lstrip("/")) if decoded.startswith("/") else (path.parent / decoded)
            resolved_target = resolved.resolve()
            if not resolved_target.is_relative_to(root_resolved) or not resolved_target.exists():
                errors.append(f"[link] Broken relative link in {rel}: {raw_target}")
    return errors


def is_placeholder_checked_file(rel_path: Path) -> bool:
    if rel_path.suffix.lower() != ".md":
        return False
    if ".github" in rel_path.parts:
        return False
    if rel_path.name == "TEMPLATE.md":
        return False
    if rel_path.as_posix() in {"README.md", "CONTRIBUTING.md", "BOUNTIES.md"}:
        return True
    return rel_path.parts[0] in {"literature", "bittensor"}


def check_placeholders(root: Path, md_contents: dict[Path, str]) -> list[str]:
    errors: list[str] = []
    for path, text in sorted(md_contents.items()):
        rel_path = path.relative_to(root)
        if not is_placeholder_checked_file(rel_path):
            continue
        cleaned = strip_code(text)
        for pattern in BANNED_PLACEHOLDER_PATTERNS:
            for match in pattern.finditer(cleaned):
                errors.append(
                    f"[placeholder] Unverified placeholder '{match.group(0)}' in {rel_path.as_posix()}"
                )
    return errors


def check_repository(root: Path) -> list[str]:
    """Run all deterministic repository quality checks."""
    md_contents, encoding_errors = load_markdown_files(root)
    errors: list[str] = list(encoding_errors)
    errors.extend(check_binary_and_size(root))
    errors.extend(check_content_naming_and_h1(root, md_contents))
    errors.extend(check_relative_links(root, md_contents))
    errors.extend(check_placeholders(root, md_contents))
    return errors


def _probe_url(url: str, timeout: float) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
        )
    }
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return f"HTTP {resp.status}"
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405, 429, 500, 501):
                continue
            return f"HTTP {exc.code}"
        except Exception as exc:  # noqa: BLE001
            if method == "HEAD":
                continue
            return f"ERROR: {exc}"
    return "ERROR: unknown"


def check_external_links(root: Path, timeout: float = 10.0) -> list[tuple[str, str, str]]:
    """Probe all external HTTP/HTTPS links in Markdown files and return (file, url, status)."""
    md_contents, _ = load_markdown_files(root)
    url_to_files: dict[str, list[str]] = {}
    for path, text in sorted(md_contents.items()):
        rel = path.relative_to(root).as_posix()
        cleaned = strip_code(text)
        for match in MARKDOWN_LINK_RE.finditer(cleaned):
            target = extract_link_target(match.group(1))
            if target.lower().startswith(("http://", "https://")):
                url_to_files.setdefault(target, [])
                if rel not in url_to_files[target]:
                    url_to_files[target].append(rel)

    results: list[tuple[str, str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        future_map = {
            executor.submit(_probe_url, url, timeout): url for url in sorted(url_to_files)
        }
        for future in concurrent.futures.as_completed(future_map):
            url = future_map[future]
            status = future.result()
            for rel in url_to_files[url]:
                results.append((rel, url, status))
    results.sort(key=lambda item: (item[0], item[1]))
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Federation CN community repo quality.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="Repository root directory (default: current working directory)",
    )
    parser.add_argument(
        "--check-external-links",
        action="store_true",
        help="Probe external HTTP/HTTPS URLs and print status report",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.check_external_links:
        results = check_external_links(root)
        bad = [r for r in results if not r[2].startswith(("HTTP 2", "HTTP 3"))]
        print(f"Checked {len(results)} external link occurrences ({len(bad)} non-2xx/3xx).")
        for rel, url, status in bad:
            print(f"  [{status}] {rel} -> {url}")
        return 1 if bad else 0

    errors = check_repository(root)
    if errors:
        print(f"Repository check failed with {len(errors)} issue(s):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("Repository check passed (0 issues).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
