#!/usr/bin/env python3
"""Read-only repository hints. No network, external dependencies or certification."""
import argparse
import json
import os
import re
from pathlib import Path

SKIP = {'.git', 'node_modules', '.next', '.venv', 'venv', 'vendor', 'dist', 'build', 'coverage', 'secrets', '.ssh', 'agentic-web-ready', '.agents', '.claude'}
EXT = {'.html', '.htm', '.js', '.jsx', '.ts', '.tsx', '.vue', '.svelte', '.astro', '.py', '.rb', '.php', '.xml', '.txt', '.json', '.css'}
PATTERNS = {
    'D2 robots': r'(?i)robots\.txt|OAI-SearchBot|function\s+robots\s*\(',
    'D2 sitemap': r'(?i)sitemap\.xml|<urlset\b|function\s+sitemap\s*\(',
    'D3 metadata': r'(?i)<title\b|generateMetadata\b|rel=["\']canonical|export\s+const\s+metadata\b',
    'D5 structured data': r'(?i)application/ld\+json|schema\.org',
    'D6 accessible labels': r'(?i)aria-label|<label\b|htmlFor=',
    'A1 agent access': r'(?i)web.bot.auth|signature-input|OAI-SearchBot',
    'A2 MCP': r'(?i)@modelcontextprotocol/sdk|\bFastMCP\b|\bMcpServer\b|\bStreamableHTTP',
    'A3 WebMCP': r'(?i)document\.modelContext|navigator\.modelContext|toolname\s*=',
    'C1 catalog': r'(?i)product.feed|item_id|schema\.org/Product',
    'C2 checkout': r'(?i)checkout|idempotency|webhook',
}

def scan(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('Project path must be a directory')
    hints = {name: [] for name in PATTERNS}
    files, truncated, skipped = 0, False, 0
    for base, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith('.') and not (Path(base)/d).is_symlink())
        for name in sorted(names):
            p = Path(base)/name
            if p.is_symlink() or name.startswith('.') or p.suffix.lower() not in EXT or re.search(r'(?i)(secret|credential|password|token|lock\.json|private.key|service.account)', name):
                continue
            if files >= 10000:
                truncated = True
                break
            try:
                if not p.is_file() or p.stat().st_size > 256_000:
                    skipped += 1
                    continue
                data = p.read_text(encoding='utf-8', errors='replace')
            except OSError:
                skipped += 1
                continue
            files += 1
            rel = p.relative_to(root).as_posix()
            for key, pattern in PATTERNS.items():
                if len(hints[key]) < 8 and (re.search(pattern, data) or re.search(pattern, rel)):
                    hints[key].append(rel)
    return {'files_scanned':files,'scan_truncated':truncated,'skipped_unreadable_or_large':skipped,'hints':hints,'status':'unverified','limitations':'Heuristics only; missing hints do not prove absence. No source contents or matched values are emitted; paths may still be sensitive. No network or runtime tests. Manually verify every control.'}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', nargs='?', default='.')
    args = parser.parse_args()
    print(json.dumps(scan(args.project), indent=2, ensure_ascii=False))
