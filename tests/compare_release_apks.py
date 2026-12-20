# SPDX-License-Identifier: GPL-3.0-only
"""Compare two unsigned release APKs from independent Android builds."""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile


def digest(path):
    sha = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            sha.update(chunk)
    return sha.hexdigest()


def check_package(path):
    with ZipFile(path) as apk:
        names = apk.namelist()
        for abi in ('arm64-v8a', 'armeabi-v7a', 'x86', 'x86_64'):
            for library in ('fortem-audio', 'oboe', 'c++_shared'):
                entry = f'lib/{abi}/lib{library}.so'
                if names.count(entry) != 1 or not apk.getinfo(entry).file_size:
                    raise SystemExit(f'{path}: expected one nonempty {entry}')
        bad = apk.testzip()
        if bad:
            raise SystemExit(f'{path}: invalid ZIP entry {bad}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('first', type=Path)
    parser.add_argument('second', type=Path)
    args = parser.parse_args()
    if args.first.samefile(args.second):
        parser.error('Choose APKs from two separate builds')
    for path in (args.first, args.second):
        check_package(path)
    first, second = digest(args.first), digest(args.second)
    if first != second:
        with ZipFile(args.first) as a, ZipFile(args.second) as b:
            left, right = set(a.namelist()), set(b.namelist())
            changed = [n for n in sorted(left | right) if n not in left
                       or n not in right or a.read(n) != b.read(n)]
        detail = ', '.join(changed) or 'check ZIP metadata, ordering and signing blocks'
        raise SystemExit(f'APK mismatch: {first} != {second}\n{detail}')
    print(f'Identical APKs, four ABIs verified. SHA-256: {first}')


if __name__ == '__main__':
    main()
