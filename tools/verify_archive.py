import csv
import hashlib
from pathlib import Path, PurePosixPath
import sys


def verify(root):
    count = 0
    issues = []
    seen = set()
    with (root / 'SHA256.tsv').open(encoding='utf-8', newline='') as manifest:
        for row in csv.DictReader(manifest, delimiter='\t'):
            relative = PurePosixPath(row['path'])
            target = root.joinpath(*relative.parts)
            if (relative in seen or relative.is_absolute() or '..' in relative.parts
                    or not target.resolve().is_relative_to(root)):
                issues.append(f'Invalid manifest path: {relative}')
                continue
            seen.add(relative)
            try:
                with target.open('rb') as stream:
                    actual = hashlib.file_digest(stream, 'sha256').hexdigest()
                if actual != row['sha256'] or target.stat().st_size != int(row['bytes']):
                    issues.append(f'File differs: {relative}')
                else:
                    count += 1
            except OSError:
                issues.append(f'Unable to read: {relative}')
    for issue in issues:
        print(issue, file=sys.stderr)
    print(f'{count} files verified, {len(issues)} issues')
    return bool(issues) or count == 0


if __name__ == '__main__':
    sys.exit(verify(Path(__file__).resolve().parents[1]))
