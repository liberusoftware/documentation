#!/usr/bin/env python3
"""Validate local Markdown links, heading anchors, reference links and Ecommerce preservation."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FENCE = chr(96)
INLINE_LINK = re.compile(r'!?\[[^\]\n]*\]\((<[^>]+>|[^\s)]+)(?:\s+"[^"]*")?\)')
REFERENCE_USE = re.compile(r'!?\[([^\]\n]+)\]\[([^\]\n]*)\]')
REFERENCE_DEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s*(?:<([^>]+)>|(\S+))(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*$", re.M)
HTML_ANCHOR = re.compile(r'<(?:a\b[^>]*\bid=["\']([^"\']+)["\']|[^>]+\bid=["\']([^"\']+)["\'])', re.I)
HEADING = re.compile(r'^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$', re.M)


def strip_code(content):
    pattern = r'^(' + re.escape(FENCE) + r'{3,}|~{3,})[^\n]*\n.*?^\1\s*$'
    return re.sub(pattern, '', content, flags=re.M | re.S)


def heading_slug(text):
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = re.sub(re.escape(FENCE) + r'([^' + re.escape(FENCE) + r']+)' + re.escape(FENCE), r'\1', text)
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode().lower()
    text = re.sub(r'[^\w\- ]', '', text)
    return re.sub(r'\s+', '-', text).strip('-')


def anchors_for(content):
    anchors = set()
    for match in HTML_ANCHOR.finditer(content):
        anchors.add(match.group(1) or match.group(2))
    counts = Counter()
    for match in HEADING.finditer(content):
        slug = heading_slug(match.group(2))
        count = counts[slug]
        anchors.add(slug if count == 0 else f'{slug}-{count}')
        counts[slug] += 1
    return anchors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, help='Write validation results as JSON')
    args = parser.parse_args()
    missing, broken_anchors, broken_references = [], [], []
    checked = anchor_checked = reference_checked = 0
    pages = sorted(p for p in ROOT.rglob('*.md') if '.git' not in p.parts)
    content_by_page = {p: strip_code(p.read_text(encoding='utf-8')) for p in pages}
    anchors_by_page = {p: anchors_for(content) for p, content in content_by_page.items()}

    for page, content in content_by_page.items():
        refs = {m.group(1).strip().lower(): (m.group(2) or m.group(3)) for m in REFERENCE_DEF.finditer(content)}
        for match in INLINE_LINK.finditer(content):
            target = match.group(1).strip('<>')
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('//'):
                continue
            parsed = urlsplit(target)
            path, fragment = unquote(parsed.path), unquote(parsed.fragment)
            destination = (ROOT / path.lstrip('/')) if path.startswith('/') else (page.parent / path if path else page)
            checked += 1
            if not destination.exists():
                missing.append({'page': str(page.relative_to(ROOT)), 'target': target,
                                'line': content[:match.start()].count('\n') + 1})
                continue
            if fragment and destination.suffix.lower() == '.md':
                anchor_checked += 1
                target_page = destination.resolve()
                target_anchors = anchors_by_page.get(target_page)
                if target_anchors is None and target_page.is_file():
                    target_anchors = anchors_for(strip_code(target_page.read_text(encoding='utf-8')))
                if target_anchors is not None and fragment not in target_anchors:
                    broken_anchors.append({'page': str(page.relative_to(ROOT)), 'target': target,
                                           'line': content[:match.start()].count('\n') + 1})

        for definition in REFERENCE_DEF.finditer(content):
            target = (definition.group(2) or definition.group(3)).strip()
            reference_checked += 1
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('//'):
                continue
            parsed = urlsplit(target)
            path, fragment = unquote(parsed.path), unquote(parsed.fragment)
            destination = (ROOT / path.lstrip('/')) if path.startswith('/') else (page.parent / path if path else page)
            line = content[:definition.start()].count('\n') + 1
            if not destination.exists():
                missing.append({'page': str(page.relative_to(ROOT)), 'target': target, 'line': line})
                continue
            if fragment and destination.suffix.lower() == '.md':
                anchor_checked += 1
                target_page = destination.resolve()
                target_anchors = anchors_by_page.get(target_page)
                if target_anchors is None and target_page.is_file():
                    target_anchors = anchors_for(strip_code(target_page.read_text(encoding='utf-8')))
                if target_anchors is not None and fragment not in target_anchors:
                    broken_anchors.append({'page': str(page.relative_to(ROOT)), 'target': target, 'line': line})

        for match in REFERENCE_USE.finditer(content):
            label = (match.group(2) or match.group(1)).strip().lower()
            if label not in refs:
                broken_references.append({'page': str(page.relative_to(ROOT)), 'reference': label,
                                          'line': content[:match.start()].count('\n') + 1})
    baseline = subprocess.check_output(['git', '-C', str(ROOT), 'ls-tree', '-r', '--name-only', 'HEAD', '--',
                                        'projects/ecommerce', 'user-guides/projects/ecommerce'], text=True).splitlines()
    removed = [p for p in baseline if not (ROOT / p).is_file()]
    result = {'markdown_files': len(pages), 'local_links_checked': checked,
              'heading_anchors_checked': anchor_checked, 'reference_links_checked': reference_checked,
              'missing_targets': missing, 'broken_heading_anchors': broken_anchors,
              'broken_reference_links': broken_references, 'removed_ecommerce_files': removed,
              'scope': 'Local inline/reference file targets and Markdown/HTML heading anchors outside fenced code examples; external URL reachability and rendered browser layout are not checked.'}
    if args.report:
        args.report.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(f'Checked {len(pages)} Markdown files: {checked} local links, {anchor_checked} heading anchors, {reference_checked} reference links.')
    print(f'Failures: {len(missing)} missing targets, {len(broken_anchors)} broken anchors, {len(broken_references)} broken references, {len(removed)} removed Ecommerce files.')
    for label, items in [('missing', missing), ('anchors', broken_anchors), ('references', broken_references)]:
        for item in items[:20]:
            print(f'  {label}: {item}')
    if missing or broken_anchors or broken_references or removed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
