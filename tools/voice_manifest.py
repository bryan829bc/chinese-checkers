#!/usr/bin/env python3
"""Rebuild voice/manifest.json after adding or replacing clips in voice/yue/ and voice/en/.
The game plays a recorded clip for every line listed here and uses the iPad voice for the rest.
Run from the repo root: python3 tools/voice_manifest.py"""
import hashlib, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / 'voice'
man = {}
for lang in ('yue', 'en'):
    man[lang] = {f.stem: hashlib.md5(f.read_bytes()).hexdigest()[:8] for f in sorted((root / lang).glob('*.mp3'))}
(root / 'manifest.json').write_text(json.dumps(man, indent=0) + '\n')
print({k: len(v) for k, v in man.items()}, 'clips listed')
