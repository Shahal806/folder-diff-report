import argparse
import os
import stat
import sys
from pathlib import Path


def index(root):
    if not root.is_dir():
        raise NotADirectoryError(root)
    files = {}
    dirs = [root]
    while dirs:
        with os.scandir(dirs.pop()) as entries:
            for entry in entries:
                p = Path(entry.path)
                info = entry.stat(follow_symlinks=False)
                if getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                    continue
                if stat.S_ISDIR(info.st_mode):
                    dirs.append(p)
                elif stat.S_ISREG(info.st_mode):
                    files[p.relative_to(root).as_posix()] = info.st_size
    return files


def compare(source, copy):
    for path in sorted(source.keys() | copy.keys()):
        if path not in copy:
            yield f'MISSING {path!r}'
        elif path not in source:
            yield f'EXTRA   {path!r}'
        elif source[path] != copy[path]:
            yield f'SIZE    {path!r}: {source[path]} -> {copy[path]} bytes'


def main():
    parser = argparse.ArgumentParser(description='Compare paths and file sizes without changing either folder.')
    parser.add_argument('source', type=Path)
    parser.add_argument('copy', type=Path)
    args = parser.parse_args()
    try:
        source = index(args.source)
        copy = index(args.copy)
    except OSError as exc:
        print(f'Could not complete the comparison ({exc.__class__.__name__}).', file=sys.stderr)
        return 2
    differences = False
    for line in compare(source, copy):
        differences = True
        print(line)
    if not differences:
        print('No differences in file paths or sizes.')
    return 1 if differences else 0


if __name__ == '__main__':
    raise SystemExit(main())
