#!/usr/bin/env python3
"""Validate Ari Foundry portal-only site policy."""

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "index.md",
    "projects.md",
    "install.md",
    "releases.md",
    "compatibility.md",
    ".github/workflows/pages.yml",
]

FORBIDDEN_PATHS = [
    "docs/dev",
    "docs/language",
    "docs/stdlib",
    "docs/lint",
    "docs/lsp",
    "arix/spec",
    "CNAME",
]

FORBIDDEN_LINKS = [
    "https://github.com/ari-foundry/arix",
    "https://github.com/ari-foundry/ari-lint",
    "https://github.com/ari-foundry/ari-lsp",
    "https://github.com/ari-foundry/ari-vscode",
]


def read_text(path):
    return (ROOT / path).read_text(encoding="utf-8")


def fail(errors, message):
    errors.append(message)


def require_file(errors, path):
    full_path = ROOT / path
    if not full_path.is_file():
        fail(errors, f"required file missing: {path}")


def require_text(errors, path, needle):
    text = read_text(path)
    if needle not in text:
        fail(errors, f"{path} is missing required text: {needle}")


def check_required_files(errors):
    for path in REQUIRED_FILES:
        require_file(errors, path)


def check_required_text(errors):
    require_text(
        errors,
        "README.md",
        "This repository backs https://ari-foundry.github.io.",
    )
    require_text(
        errors,
        "AGENTS.md",
        "It is the top-level Ari\nFoundry ecosystem portal.",
    )
    require_text(
        errors,
        "AGENTS.md",
        "This repository is not the source of truth for detailed project documentation.",
    )

    projects_text = read_text("projects.md")
    for name in ["ari", "arix", "ari-lint", "ari-lsp", "ari-vscode"]:
        if name not in projects_text:
            fail(errors, f"projects.md is missing project name: {name}")

    for url in [
        "https://github.com/ari-foundry",
        "https://github.com/ari-foundry/ari",
        "https://github.com/ari-foundry/ari-foundry.github.io",
        "https://ari-foundry.github.io",
    ]:
        if url not in projects_text:
            fail(errors, f"projects.md is missing canonical URL: {url}")

    require_text(errors, "install.md", "https://github.com/ari-foundry/ari")
    require_text(errors, "releases.md", "https://github.com/ari-foundry/ari/releases")
    require_text(
        errors,
        "compatibility.md",
        "| Ari | arix | ari-lint | ari-lsp | ari-vscode |",
    )


def check_forbidden_paths(errors):
    for path in FORBIDDEN_PATHS:
        if (ROOT / path).exists():
            fail(errors, f"forbidden path exists: {path}")


def check_forbidden_links(errors):
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        relative = path.relative_to(ROOT)
        if relative == Path("scripts/check_site.py"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for link in FORBIDDEN_LINKS:
            if link in text:
                fail(errors, f"{relative} contains guessed future repository link: {link}")


def main():
    errors = []
    check_required_files(errors)
    if not errors:
        check_required_text(errors)
    check_forbidden_paths(errors)
    check_forbidden_links(errors)

    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    print("Ari Foundry portal site checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
