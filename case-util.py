#!/usr/bin/env python3
"""
case_util.py - A zero-dependency cross-platform CLI utility for text case conversion
and batch file renaming.

Copyright (c) 2026 [Your Name]
"""

import argparse
import platform
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

__version__ = "1.0.0"

# ---------------------------------------------------------------------------
# Cross-Platform Clipboard Helpers (Standard Library Only)
# ---------------------------------------------------------------------------

def copy_to_clipboard(text: str) -> None:
    """Copies text to the system clipboard on macOS, Windows, or Linux."""
    system = platform.system()
    try:
        if system == "Darwin":
            subprocess.run(["pbcopy"], input=text.encode("utf-8"), check=True)
        elif system == "Windows":
            subprocess.run(["clip"], input=text.encode("utf-16le"), check=True)
        else:
            if shutil.which("wl-copy"):
                subprocess.run(["wl-copy"], input=text.encode("utf-8"), check=True)
            elif shutil.which("xclip"):
                subprocess.run(["xclip", "-selection", "clipboard"], input=text.encode("utf-8"), check=True)
            elif shutil.which("xsel"):
                subprocess.run(["xsel", "--clipboard", "--input"], input=text.encode("utf-8"), check=True)
            else:
                raise RuntimeError("No clipboard utility found (install wl-clipboard, xclip, or xsel).")
    except Exception as exc:
        print(f"Clipboard copy failed: {exc}", file=sys.stderr)
        sys.exit(1)

def paste_from_clipboard() -> str:
    """Reads text from the system clipboard on macOS, Windows, or Linux."""
    system = platform.system()
    try:
        if system == "Darwin":
            return subprocess.check_output(["pbpaste"]).decode("utf-8")
        elif system == "Windows":
            output = subprocess.check_output(
                ["powershell", "-NoProfile", "-Command", "Get-Clipboard"]
            ).decode("utf-8")
            return output.rstrip("\r\n")
        else:
            if shutil.which("wl-paste"):
                return subprocess.check_output(["wl-paste", "--no-newline"]).decode("utf-8")
            elif shutil.which("xclip"):
                return subprocess.check_output(["xclip", "-selection", "clipboard", "-o"]).decode("utf-8")
            elif shutil.which("xsel"):
                return subprocess.check_output(["xsel", "--clipboard", "--output"]).decode("utf-8")
            else:
                raise RuntimeError("No clipboard utility found (install wl-clipboard, xclip, or xsel).")
    except Exception as exc:
        print(f"Clipboard paste failed: {exc}", file=sys.stderr)
        sys.exit(1)

# ---------------------------------------------------------------------------
# Text Splitting & Case Conversion Functions
# ---------------------------------------------------------------------------

def split_words(text: str) -> list[str]:
    """Splits camelCase, PascalCase, snake_case, kebab-case, and spaced text into words."""
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    text = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", text)
    text = re.sub(r"[^a-zA-Z0-9]+", " ", text)
    return [w for w in text.strip().split() if w]

def to_snake(text: str) -> str:
    return "_".join(w.lower() for w in split_words(text))

def to_constant(text: str) -> str:
    return "_".join(w.upper() for w in split_words(text))

def to_kebab(text: str) -> str:
    return "-".join(w.lower() for w in split_words(text))

def to_camel(text: str) -> str:
    words = split_words(text)
    if not words:
        return ""
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])

def to_pascal(text: str) -> str:
    return "".join(w.capitalize() for w in split_words(text))

def to_slug(text: str) -> str:
    """Creates a URL-safe ASCII slug (strips accents, punctuation, lowercases, hyphenates)."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", normalized).strip("-")
    return cleaned.lower()

def transform_text(text: str, args: argparse.Namespace) -> str:
    """Applies requested cleanup modifiers and case conversion."""
    if args.trim:
        text = " ".join(text.split())

    if args.upper:
        result = text.upper()
    elif args.lower:
        result = text.lower()
    elif args.title:
        result = text.title()
    elif args.sentence:
        result = text.capitalize()
    elif args.snake:
        result = to_snake(text)
    elif args.camel:
        result = to_camel(text)
    elif args.pascal:
        result = to_pascal(text)
    elif args.kebab:
        result = to_kebab(text)
    elif args.constant:
        result = to_constant(text)
    elif args.slug:
        result = to_slug(text)
    else:
        result = text

    if args.reverse:
        result = result[::-1]

    return result

# ---------------------------------------------------------------------------
# Batch File Renaming
# ---------------------------------------------------------------------------

def handle_rename(paths: list[str], args: argparse.Namespace) -> None:
    """Renames files on disk while keeping their original file extensions intact."""
    for raw_path in paths:
        path = Path(raw_path)
        if not path.exists():
            print(f"Error: File not found -> {raw_path}", file=sys.stderr)
            continue

        new_stem = transform_text(path.stem, args)
        if not new_stem:
            print(f"Skipped (empty resulting name): {path.name}", file=sys.stderr)
            continue

        new_path = path.with_name(f"{new_stem}{path.suffix}")

        if new_path == path:
            print(f"Unchanged: {path.name}")
            continue

        if new_path.exists():
            print(f"Skipped (target already exists): {new_path.name}", file=sys.stderr)
            continue

        path.rename(new_path)
        print(f"Renamed: {path.name} -> {new_path.name}")

# ---------------------------------------------------------------------------
# CLI Entry Point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        prog="case-util",
        description="Convert text cases from CLI arguments, clipboard, pipes, or rename files.",
    )
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")

    # Primary Case Flags
    case_group = parser.add_mutually_exclusive_group()
    case_group.add_argument("-u", "--upper", action="store_true", help="Convert to UPPERCASE")
    case_group.add_argument("-l", "--lower", action="store_true", help="Convert to lowercase")
    case_group.add_argument("-t", "--title", action="store_true", help="Convert to Title Case")
    case_group.add_argument("-s", "--sentence", action="store_true", help="Convert to Sentence case")
    case_group.add_argument("--snake", action="store_true", help="Convert to snake_case")
    case_group.add_argument("--camel", action="store_true", help="Convert to camelCase")
    case_group.add_argument("--pascal", action="store_true", help="Convert to PascalCase")
    case_group.add_argument("--kebab", action="store_true", help="Convert to kebab-case")
    case_group.add_argument("--constant", action="store_true", help="Convert to CONSTANT_CASE")
    case_group.add_argument("--slug", action="store_true", help="Convert to url-safe-slug")

    # Modifiers
    parser.add_argument("--trim", action="store_true", help="Collapse extra spaces/newlines")
    parser.add_argument("--reverse", action="store_true", help="Reverse the resulting string")

    # Input / Output Modes
    parser.add_argument("-p", "--paste", action="store_true", help="Read input from system clipboard")
    parser.add_argument("-c", "--copy", action="store_true", help="Copy output to system clipboard")
    parser.add_argument("-r", "--rename", action="store_true", help="Rename given file paths")
    parser.add_argument("text", nargs="*", help="Input text or file paths (when using --rename)")

    args = parser.parse_args()

    # Mode 1: File Renaming
    if args.rename:
        if not args.text:
            print("Error: Provide at least one file path to rename.", file=sys.stderr)
            sys.exit(1)
        handle_rename(args.text, args)
        return

    # Mode 2: Text Transformation (Priority: --paste -> Stdin Pipe -> CLI Text)
    if args.paste:
        input_text = paste_from_clipboard()
    elif not sys.stdin.isatty():
        input_text = sys.stdin.read().rstrip("\r\n")
    elif args.text:
        input_text = " ".join(args.text)
    else:
        parser.print_help()
        sys.exit(1)

    output_text = transform_text(input_text, args)

    if args.copy:
        copy_to_clipboard(output_text)

    print(output_text)

if __name__ == "__main__":
    main()
