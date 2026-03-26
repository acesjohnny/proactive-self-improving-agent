#!/usr/bin/env python3
from pathlib import Path
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
learn = root / '.learnings'
files = [
    'inbox.md',
    'errors.md',
    'preferences.md',
    'decisions.md',
    'working-state.md',
    'review-candidates.md',
]

print('# Learning Summary')
print()
for name in files:
    path = learn / name
    print(f'## {name}')
    if path.exists():
        text = path.read_text(encoding='utf-8').strip()
        print(text if text else '(empty)')
    else:
        print('(missing)')
    print()
