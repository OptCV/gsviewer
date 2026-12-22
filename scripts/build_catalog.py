#!/usr/bin/env python3
"""Generate a static model catalog and optionally stage GitHub Pages."""
import argparse
import json
import shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS = {'.ply', '.splat', '.ksplat', '.spz', '.sog', '.rad'}

def build_catalog(models_dir):
    entries = []
    for path in sorted(models_dir.iterdir(), key=lambda p: (p.name.casefold(), p.name)):
        if path.is_symlink() or not path.is_file() or path.name.startswith('.') or path.suffix.lower() not in EXTENSIONS:
            continue
        if '\\' in path.name:
            raise ValueError(f'Unsupported filename: {path.name}')
        size = path.stat().st_size
        if size == 0:
            continue
        with path.open('rb') as f:
            if f.read(128).startswith(b'version https://git-lfs.github.com/spec/v1'):
                raise ValueError(f'{path.name} is a Git LFS pointer, not a model. Use a regular compressed file or external hosting.')
        entries.append({'file': path.name, 'bytes': size})
    return {'models': entries}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', action='store_true', help='Create a clean _site folder for Pages.')
    args = parser.parse_args()
    models_dir = ROOT / 'models'
    catalog = build_catalog(models_dir)
    destination = models_dir / 'index.json'
    if args.site:
        site = ROOT / '_site'
        if site.exists():
            shutil.rmtree(site)
        (site / 'models').mkdir(parents=True)
        shutil.copy2(ROOT / 'index.html', site / 'index.html')
        (site / '.nojekyll').touch()
        for entry in catalog['models']:
            shutil.copy2(models_dir / entry['file'], site / 'models' / entry['file'])
        destination = site / 'models' / 'index.json'
    destination.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Catalog: {len(catalog["models"])} model(s) → {destination.relative_to(ROOT)}')

if __name__ == '__main__':
    main()
