#!/usr/bin/env python3
"""Update Homebrew formula source fields for a tagged GitHub release."""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path
from urllib.request import urlopen


def normalize_version(tag: str) -> str:
    """Convert release tag to Homebrew version string."""
    return tag[1:] if tag.startswith('v') else tag


def compute_sha256(url: str) -> str:
    """Download a URL and return its SHA256 checksum."""
    hasher = hashlib.sha256()
    with urlopen(url) as response:
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def replace_once(
    pattern: str, replacement: str, content: str, label: str
) -> str:
    """Replace one required formula line and fail if missing."""
    updated, count = re.subn(
        pattern, replacement, content, count=1, flags=re.MULTILINE
    )
    if count != 1:
        raise ValueError(f'Could not find {label} line to update')
    return updated


def update_formula(
    formula_path: Path, repo: str, tag: str
) -> tuple[str, str, str]:
    """Update formula with codeload tarball URL, checksum, and version."""
    if not formula_path.exists():
        raise FileNotFoundError(f'Formula not found: {formula_path}')

    tarball_url = f'https://codeload.github.com/{repo}/tar.gz/refs/tags/{tag}'
    checksum = compute_sha256(tarball_url)
    version = normalize_version(tag)

    content = formula_path.read_text(encoding='utf-8')
    content = replace_once(
        r'^\s*url\s+"[^"]+"\s*$', f'  url "{tarball_url}"', content, 'url'
    )
    content = replace_once(
        r'^\s*sha256\s+"[^"]+"\s*$',
        f'  sha256 "{checksum}"',
        content,
        'sha256',
    )
    content = replace_once(
        r'^\s*version\s+"[^"]+"\s*$',
        f'  version "{version}"',
        content,
        'version',
    )

    formula_path.write_text(content, encoding='utf-8')
    return tarball_url, checksum, version


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Update Homebrew formula for a release tag'
    )
    parser.add_argument(
        '--tag', required=True, help='Release tag, e.g. v0.1.0-beta.2'
    )
    parser.add_argument(
        '--repo',
        default='JRiggles/ogham-chat',
        help='GitHub repo in owner/name form',
    )
    parser.add_argument(
        '--formula',
        default='Formula/ogham-chat.rb',
        help='Path to formula file relative to workspace root',
    )
    return parser.parse_args()


def main() -> int:
    """Run the updater script."""
    args = parse_args()
    try:
        tarball_url, checksum, version = update_formula(
            Path(args.formula), args.repo, args.tag
        )
    except Exception as exc:  # noqa: BLE001 - Surface clear failure in task output
        print(f'Error: {exc}', file=sys.stderr)
        return 1

    print('Updated formula:')
    print(f'  tag: {args.tag}')
    print(f'  version: {version}')
    print(f'  url: {tarball_url}')
    print(f'  sha256: {checksum}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
