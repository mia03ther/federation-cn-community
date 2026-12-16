from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import repo_check  # noqa: E402


def write_text(root: Path, rel: str, content: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def write_bytes(root: Path, rel: str, data: bytes) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


class RepoCheckTests(unittest.TestCase):
    def test_valid_minimal_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(
                root,
                "README.md",
                "# Federation\n\n- [Lit](./literature/README.md)\n- [BT](./bittensor/README.md)\n",
            )
            write_text(root, "CONTRIBUTING.md", "# Contributing\n\nWelcome.\n")
            write_text(
                root,
                "literature/README.md",
                "# Literature\n\nSee [template](./TEMPLATE.md) and [note](./notes/2025-lui-bittensor.md).\n",
            )
            write_text(root, "literature/TEMPLATE.md", "# Paper Template\n\nTODO: fill title\n")
            write_text(root, "literature/notes/.gitkeep", "")
            write_text(root, "literature/notes/2025-lui-bittensor.md", "# Lui 2025\n\nSummary.\n")
            write_text(root, "bittensor/README.md", "# Bittensor\n\n[Subnets](./subnets/README.md)\n")
            write_text(root, "bittensor/subnets/README.md", "# Subnets\n\n[SN64](./sn64-chutes.md)\n")
            write_text(root, "bittensor/subnets/TEMPLATE.md", "# Subnet Template\n\nTBD\n")
            write_text(root, "bittensor/subnets/sn64-chutes.md", "# SN64 Chutes\n\nAnalysis.\n")
            write_bytes(root, "bittensor/assets/diagram.png", b"\x89PNG\r\n\x1a\n" + b"0" * 1024)

            errors = repo_check.check_repository(root)
            self.assertEqual(errors, [])

    def test_broken_relative_link_detected_and_valid_variants_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(root, "README.md", "# Root\n\n[OK](./sub/a%20b.md#sec)\n[Local](#root)\n")
            write_text(root, "sub/a b.md", "# Space File\n")
            write_text(
                root,
                "literature/README.md",
                (
                    "# Lit\n\n"
                    "[Valid Anchor](../README.md#intro)\n"
                    "[External](https://arxiv.org/abs/2507.02951)\n"
                    "[Mail](mailto:test@example.com)\n"
                    "[Missing](./missing.md)\n"
                    "[Missing Parent](../nope.md#sec)\n"
                ),
            )

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("./missing.md" in e for e in errors))
            self.assertTrue(any("../nope.md#sec" in e for e in errors))

    def test_fenced_and_inline_code_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(
                root,
                "README.md",
                (
                    "# Root\n\n"
                    "Inline example: `[bad](./nonexistent.md)` and `TODO: sample` and `arXiv:2502.xxxxx`.\n\n"
                    "```markdown\n"
                    "[fenced-bad](./does-not-exist.md)\n"
                    "TODO: fenced placeholder\n"
                    "待补原 PDF 链接\n"
                    "```\n\n"
                    "~~~markdown\n"
                    "[tilde-bad](./also-missing.md)\n"
                    "TBD\n"
                    "~~~\n"
                ),
            )

            errors = repo_check.check_repository(root)
            self.assertEqual(errors, [])

    def test_content_naming_and_h1_header(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(root, "literature/notes/.gitkeep", "")
            write_text(root, "literature/notes/Bad Name.md", "# Bad\n")
            write_text(root, "bittensor/subnets/UpperCase.md", "# Upper\n")
            write_text(root, "bittensor/subnets/sn1-apex.md", "## Missing H1\n\nBody.\n")
            write_text(root, "bittensor/101/README.md", "# 101\n")
            write_text(root, "bittensor/subnets/TEMPLATE.md", "# Template\n")

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 3)
            self.assertTrue(any("Bad Name.md" in e for e in errors))
            self.assertTrue(any("UpperCase.md" in e for e in errors))
            self.assertTrue(any("sn1-apex.md" in e and "H1" in e for e in errors))

    def test_binary_extension_and_size_limit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(root, "README.md", "# Root\n")
            write_bytes(root, "literature/paper.pdf", b"%PDF-1.7")
            write_bytes(root, "literature/archive.zip", b"PK\x03\x04")
            write_bytes(root, "literature/bundle.tar.gz", b"\x1f\x8b")
            write_bytes(root, "bittensor/slides.pptx", b"PK")
            write_bytes(root, "bittensor/doc.docx", b"PK")
            write_bytes(root, "bittensor/assets/huge.png", b"x" * (2 * 1024 * 1024 + 1))
            write_bytes(root, "bittensor/assets/ok.png", b"x" * 512)

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 6)
            for forbidden in ("paper.pdf", "archive.zip", "bundle.tar.gz", "slides.pptx", "doc.docx", "huge.png"):
                self.assertTrue(any(forbidden in e for e in errors), f"Expected error for {forbidden}, got {errors}")

    def test_banned_placeholders_and_template_exemption(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(root, "README.md", "# Root\n\nTBD\n")
            write_text(root, "BOUNTIES.md", "# Bounties\n\nTODO: fill bounty\n")
            write_text(
                root,
                "literature/README.md",
                "# Lit\n\nRef arXiv:2502.xxxxx and arXiv:xxxx and 待补原 PDF 链接 and TODO: fix.\n",
            )
            write_text(
                root,
                "literature/TEMPLATE.md",
                "# Template\n\nTODO: fill\nTBD\narXiv:xxxx\n",
            )
            write_text(
                root,
                ".github/pull_request_template.md",
                "## PR\n\nTODO: checklist\n",
            )

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 6)
            self.assertTrue(any("README.md" in e and "TBD" in e for e in errors))
            self.assertTrue(any("BOUNTIES.md" in e and "TODO:" in e for e in errors))
            self.assertTrue(any("literature/README.md" in e and "arXiv:2502.xxxxx" in e for e in errors))
            self.assertTrue(any("literature/README.md" in e and "待补原 PDF 链接" in e for e in errors))
            self.assertFalse(any("TEMPLATE.md" in e for e in errors))
            self.assertFalse(any(".github" in e for e in errors))

    def test_uppercase_md_extension_checked_for_naming_and_h1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(root, "bittensor/subnets/SN64.MD", "## Missing H1\n\nBody.\n")

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("[naming]" in e and "SN64.MD" in e for e in errors))
            self.assertTrue(any("[structure]" in e and "SN64.MD" in e for e in errors))

    def test_nested_backtick_inline_and_indented_fences_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(
                root,
                "README.md",
                (
                    "# Root\n\n"
                    "Use `` ``` `` for code blocks and `[bad](./missing.md)` inline.\n\n"
                    "1. Example inside list:\n\n"
                    "   ~~~markdown\n"
                    "   [indented-bad](./missing-fence.md)\n"
                    "   TODO: indented example\n"
                    "   ~~~\n"
                ),
            )

            errors = repo_check.check_repository(root)
            self.assertEqual(errors, [])

    def test_relative_link_escaping_repo_root_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            outer = Path(tmp)
            root = outer / "repo"
            root.mkdir()
            write_text(outer, "outside.md", "# Outside\n")
            write_text(
                root,
                "README.md",
                "# Root\n\n[EscapeDir](../)\n[EscapeFile](../outside.md)\n",
            )

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("../" in e for e in errors))
            self.assertTrue(any("../outside.md" in e for e in errors))

    def test_utf8_bom_h1_passes_and_non_utf8_reports_clean_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_bytes(
                root,
                "bittensor/subnets/sn1-bom.md",
                "\ufeff# SN1 BOM Heading\n\nValid UTF-8 with BOM.\n".encode("utf-8"),
            )
            write_bytes(
                root,
                "literature/notes/2026-gbk.md",
                "# 中文标题\n\n正文".encode("gbk"),
            )

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 1)
            self.assertTrue(any("[encoding]" in e and "2026-gbk.md" in e for e in errors))
            self.assertFalse(any("sn1-bom.md" in e for e in errors))

    def test_bittensor_reports_naming_and_h1_enforced(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(root, "bittensor/reports/README.md", "# Reports\n")
            write_text(root, "bittensor/reports/Bad Report.md", "## No H1\n")

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("[naming]" in e and "Bad Report.md" in e for e in errors))
            self.assertTrue(any("[structure]" in e and "Bad Report.md" in e for e in errors))

    def test_bittensor_camp_naming_and_h1_enforced(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_text(root, "bittensor/camp/README.md", "# Camp\n")
            write_text(root, "bittensor/camp/14-day-guide.md", "# Guide\n\nBody.\n")
            write_text(root, "bittensor/camp/Bad Camp Doc.md", "## Missing H1\n")

            errors = repo_check.check_repository(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("[naming]" in e and "Bad Camp Doc.md" in e for e in errors))
            self.assertTrue(any("[structure]" in e and "Bad Camp Doc.md" in e for e in errors))
            self.assertFalse(any("14-day-guide.md" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
