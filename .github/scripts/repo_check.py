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
    Path("bittensor/subnets"),
)
EXEMPT_FILENAMES = {"README.md", "TEMPLATE.md"}
LOWERCASE_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*\.md$")
H1_RE = re.compile(r"(?m)^#\s+\S")
FENCED_CODE_RE = re.compile(r"(?m)^([`~]{3,})[^\n]*\n.*?^\1\s*$", re.DOTALL)
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)+?\1", re.DOTALL)
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
BANNED_PLACEHOLDER_PATTERNS = (
    re.compile(r"arXiv:\s*(?:xxxx|\d{4}\.x+)", re.IGNORECASE),
    re.compile(r"待补原\s*PDF\s*链接"),
    re.compile(r"\bTODO:"),
    re.compile(r"\bTBD\b"),
)


def strip_code(text: str) -> str:
    """Remove fenced and inline code spans so examples do not trigger false positives."""
    without_fenced = FENCED_CODE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", without_fenced)


def iter_repo_files(root: Path) -> Iterable[Path]:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if ".git" in rel_parts:
            continue
        yield path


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


def check_content_naming_and_h1(root: Path) -> list[str]:
    errors: list[str] = []
    for content_dir in CONTENT_DIRS:
        abs_dir = root / content_dir
        if not abs_dir.exists():
            continue
        for path in sorted(abs_dir.rglob("*.md")):
            if not path.is_file():
                continue
            rel = path.relative_to(root).as_posix()
            if path.name in EXEMPT_FILENAMES:
                continue
            if not LOWERCASE_SLUG_RE.match(path.name):
                errors.append(
                    f"[naming] Content filename must be lowercase letters/digits/hyphens/underscores: {rel}"
                )
            text = path.read_text(encoding="utf-8")
            if not H1_RE.search(strip_code(text)):
                errors.append(f"[structure] Content file missing top-level '# ' H1 heading: {rel}")
    return errors


def check_relative_links(root: Path) -> list[str]:
    errors: list[str] = []
    for path in iter_repo_files(root):
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(root).as_posix()
        cleaned = strip_code(path.read_text(encoding="utf-8"))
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
            if not resolved.exists():
                errors.append(f"[link] Broken relative link in {rel}: {raw_target}")
    return errors


def is_placeholder_checked_file(rel_path: Path) -> bool:
    if rel_path.suffix.lower() != ".md":
        return False
    if ".github" in rel_path.parts:
        return False
    if rel_path.name == "TEMPLATE.md":
        return False
    if rel_path.as_posix() in {"README.md", "CONTRIBUTING.md"}:
        return True
    return rel_path.parts[0] in {"literature", "bittensor"}


def check_placeholders(root: Path) -> list[str]:
    errors: list[str] = []
    for path in iter_repo_files(root):
        rel_path = path.relative_to(root)
        if not is_placeholder_checked_file(rel_path):
            continue
        cleaned = strip_code(path.read_text(encoding="utf-8"))
        for pattern in BANNED_PLACEHOLDER_PATTERNS:
            for match in pattern.finditer(cleaned):
                errors.append(
                    f"[placeholder] Unverified placeholder '{match.group(0)}' in {rel_path.as_posix()}"
                )
    return errors


def check_repository(root: Path) -> list[str]:
    """Run all deterministic repository quality checks."""
    errors: list[str] = []
    errors.extend(check_binary_and_size(root))
    errors.extend(check_content_naming_and_h1(root))
    errors.extend(check_relative_links(root))
    errors.extend(check_placeholders(root))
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
    url_to_files: dict[str, list[str]] = {}
    for path in iter_repo_files(root):
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(root).as_posix()
        cleaned = strip_code(path.read_text(encoding="utf-8"))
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
