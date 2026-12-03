#!/usr/bin/env python3
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {'.git', '__pycache__'}

PRODUCT_JSONLD = ROOT / 'artefacts' / 'better-robots-txt.product.jsonld'
SCOPE_JSON = ROOT / 'artefacts' / 'better-robots-txt.scope.json'
CITATION_CFF = ROOT / 'CITATION.cff'

IMAGE_DIRS = ('evidence', 'assets')
IMAGE_SUFFIXES = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.avif', '.svg'}


def iter_json_files():
    for p in ROOT.rglob('*'):
        if any(part in SKIP_PARTS for part in p.parts):
            continue
        if p.is_file() and p.suffix in {'.json', '.jsonld'}:
            yield p


def validate_json_artifacts() -> list[str]:
    errors: list[str] = []
    for p in sorted(iter_json_files()):
        try:
            json.loads(p.read_text(encoding='utf-8'))
            print(f"OK  {p.relative_to(ROOT)}")
        except Exception as e:
            errors.append(f"JSON error: {p.relative_to(ROOT)}: {e}")
    return errors


def check_markdown_fences() -> list[str]:
    errors: list[str] = []
    for md in ROOT.rglob('*.md'):
        if any(part in SKIP_PARTS for part in md.parts):
            continue
        text = md.read_text(encoding='utf-8', errors='replace')
        fences = len(re.findall(r'^```', text, flags=re.MULTILINE))
        if fences % 2 != 0:
            errors.append(f"Unbalanced code fences: {md.relative_to(ROOT)} (count={fences})")
    return errors


def check_internal_links() -> list[str]:
    errors: list[str] = []
    link_re = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
    for md in ROOT.rglob('*.md'):
        if any(part in SKIP_PARTS for part in md.parts):
            continue
        text = md.read_text(encoding='utf-8', errors='replace')
        for target in link_re.findall(text):
            if target.startswith(('http', '#', 'mailto:')):
                continue
            t = target.split('#', 1)[0].split('?', 1)[0].strip()
            if not t:
                continue
            resolved = (md.parent / t).resolve()
            if not resolved.exists():
                errors.append(f"Broken link: {md.relative_to(ROOT)} -> {target}")
    return errors


def read_citation_version(path: Path) -> str | None:
    """Return the top-level `version` of CITATION.cff without a YAML library."""
    version_re = re.compile(r'''^version:\s*(?:"([^"]*)"|'([^']*)'|(\S+))\s*(?:#.*)?$''')
    for line in path.read_text(encoding='utf-8').splitlines():
        match = version_re.match(line)
        if match:
            return next(group for group in match.groups() if group is not None)
    return None


def check_version_consistency() -> list[str]:
    """softwareVersion (product JSON-LD) must equal version in scope.json and CITATION.cff."""
    errors: list[str] = []
    found: dict[str, str | None] = {}
    try:
        found[f'{PRODUCT_JSONLD.relative_to(ROOT).as_posix()} softwareVersion'] = json.loads(
            PRODUCT_JSONLD.read_text(encoding='utf-8')
        ).get('softwareVersion')
        found[f'{SCOPE_JSON.relative_to(ROOT).as_posix()} version'] = json.loads(
            SCOPE_JSON.read_text(encoding='utf-8')
        ).get('version')
        found[f'{CITATION_CFF.relative_to(ROOT).as_posix()} version'] = read_citation_version(CITATION_CFF)
    except (OSError, ValueError) as e:
        return [f"Version check could not read its sources: {e}"]

    missing = [name for name, value in found.items() if not value]
    for name in missing:
        errors.append(f"Version missing: {name}")
    values = {value for value in found.values() if value}
    if len(values) > 1:
        detail = ', '.join(f'{name} = {value}' for name, value in found.items())
        errors.append(f"Version mismatch: {detail}")
    if not errors:
        print(f"OK  versions agree ({values.pop()})")
    return errors


def check_duplicate_images() -> list[str]:
    """No two image files under evidence/ or assets/ may have the same SHA-256."""
    errors: list[str] = []
    by_hash: dict[str, list[str]] = {}
    count = 0
    for directory in IMAGE_DIRS:
        base = ROOT / directory
        if not base.is_dir():
            continue
        for p in sorted(base.rglob('*')):
            if any(part in SKIP_PARTS for part in p.parts):
                continue
            if not p.is_file() or p.suffix.lower() not in IMAGE_SUFFIXES:
                continue
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            by_hash.setdefault(digest, []).append(p.relative_to(ROOT).as_posix())
            count += 1
    for digest, paths in sorted(by_hash.items()):
        if len(paths) > 1:
            errors.append(f"Duplicate images (sha256 {digest[:12]}): {', '.join(paths)}")
    if not errors:
        print(f"OK  {count} images under {' and '.join(d + '/' for d in IMAGE_DIRS)} are distinct")
    return errors


def main() -> int:
    errors: list[str] = []
    errors.extend(validate_json_artifacts())
    errors.extend(check_markdown_fences())
    errors.extend(check_internal_links())
    errors.extend(check_version_consistency())
    errors.extend(check_duplicate_images())

    if errors:
        print('Validation failed:')
        for e in errors:
            print(f' - {e}')
        return 1

    print('All checks passed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
