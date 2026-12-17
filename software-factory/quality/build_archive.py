"""Build and verify the complete final handoff ZIP and per-file checksums."""
from pathlib import Path
import hashlib
import json
import zipfile

root = Path(__file__).resolve().parents[1]
files = sorted(p for p in root.rglob('*') if p.is_file()
               and p != root/'MANIFEST.json'
               and not any(part in {'__pycache__','node_modules','.git','dist'} for part in p.relative_to(root).parts))
# Only current active requirements/contracts are subject to excluded-client branding checks.
# Frozen design/history evidence may quote superseded wording and is labelled subordinate.
active = list(root.glob('[0-9][0-9]-*.md')) + list((root/'contracts').glob('*.json'))
for path in active:
    assert 'her' + 'mes' not in path.read_text(encoding='utf-8').lower(), path
manifest = {'package': 'Bullion Booking and Delivery complete developer handoff', 'version': '1.4',
            'date': '2026-11-07', 'entryPoint': 'START-HERE.md', 'files': [
                {'path': p.relative_to(root).as_posix(), 'bytes': p.stat().st_size,
                 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]}
manifest_path = root/'MANIFEST.json'
manifest_path.write_text(json.dumps(manifest, indent=2), encoding='utf-8')
archive_path = root.parent/'Bullion-Software-Factory-Package.zip'
with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as archive:
    for path in files + [manifest_path]:
        archive.write(path, Path('software-factory')/path.relative_to(root))
with zipfile.ZipFile(archive_path) as archive:
    assert archive.testzip() is None
    for entry in manifest['files']:
        assert hashlib.sha256(archive.read('software-factory/'+entry['path'])).hexdigest() == entry['sha256']
print(f'Version1.4 verified: {len(files)+1} files; {archive_path.stat().st_size:,} bytes; all archive checksums match')
