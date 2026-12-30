#!/usr/bin/env python3
"""telegram.py POST.md: prints a post from state/ ready to paste into Telegram and checks its length.

Telegram allows 1024 characters under a picture (short post) and 4096 in a message (full post).
"""
import re
import sys

text = '\n'.join(line.rstrip().removesuffix('\\') for line in open(sys.argv[1], encoding='utf-8').read().splitlines()).strip()
shown = re.sub(r'\*\*', '', text)
# Telegram counts UTF-16 units, so most emoji count twice.
size, limit = len(shown.encode('utf-16-le')) // 2, 1024 if 'short' in sys.argv[1] else 4096
print(text)
print(f'{size} of {limit} characters', file=sys.stderr)
sys.exit(size > limit)
