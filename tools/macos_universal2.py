#!/usr/bin/env python3
"""universal2 (Apple silicon + Intel) helpers for the unsigned Mac build.

  python tools/macos_universal2.py check-python
      Fail unless the running interpreter is a universal2 build
      (python.org installer). setup-python's macOS Python is arm64-only.

  python tools/macos_universal2.py fuse-deps
      pip installs the arm64 wheels of pillow and imageio-ffmpeg on an
      Apple silicon runner. Neither project publishes universal2 wheels, so
      this downloads the x86_64 wheel of the same installed version and
      lipo-merges every Mach-O file into a fat arm64 + x86_64 file in place.
      imageio-ffmpeg names its binary per architecture; the fat file keeps
      the arm64 name and tools/pyi_rth_imageio_ffmpeg_universal.py points
      the x86_64 lookup at it inside the packaged app.

  python tools/macos_universal2.py check-app dist/PowerTokensVideoStudio.app \
      --out dist/universal2-check.txt
      lipo-check every Mach-O file in the bundle. Fails if any file is
      missing arm64 or x86_64.

macOS only. No network access except pip download from PyPI in fuse-deps.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import os
import shutil
import subprocess
import sys
import sysconfig
import tempfile
import zipfile
from pathlib import Path

REQUIRED_ARCHS = ('arm64', 'x86_64')
# Distributions with compiled code in requirements.txt. Keep this in sync
# when a new compiled dependency is added; check-app catches anything missed.
FUSE_DISTS = ('pillow', 'imageio-ffmpeg')
X86_PLATFORM = 'macosx_10_13_x86_64'

MACHO_MAGICS = {
    b'\xfe\xed\xfa\xce', b'\xce\xfa\xed\xfe',  # 32-bit
    b'\xfe\xed\xfa\xcf', b'\xcf\xfa\xed\xfe',  # 64-bit
    b'\xca\xfe\xba\xbe', b'\xbe\xba\xfe\xca',  # fat
    b'\xca\xfe\xba\xbf', b'\xbf\xba\xfe\xca',  # fat64
}


def is_macho(path: Path) -> bool:
    if path.is_symlink() or not path.is_file():
        return False
    try:
        with open(path, 'rb') as fh:
            magic = fh.read(4)
    except OSError:
        return False
    if magic not in MACHO_MAGICS:
        return False
    if magic == b'\xca\xfe\xba\xbe':
        # Java class files share the fat magic; lipo decides.
        return lipo_archs(path) is not None
    return True


def lipo_archs(path: Path):
    proc = subprocess.run(['lipo', '-archs', str(path)], capture_output=True, text=True)
    if proc.returncode != 0:
        return None
    return proc.stdout.split()


def cmd_check_python(_args) -> int:
    plat = sysconfig.get_platform()
    exe = Path(os.path.realpath(sys.executable))
    archs = lipo_archs(exe) or []
    libdir = sysconfig.get_config_var('LIBDIR') or ''
    ldlib = sysconfig.get_config_var('LDLIBRARY') or ''
    framework = sysconfig.get_config_var('PYTHONFRAMEWORKPREFIX') or ''
    print('python=%s platform=%s executable_archs=%s' % (sys.version.split()[0], plat, ' '.join(archs)))
    print('framework_prefix=%s ldlibrary=%s libdir=%s' % (framework, ldlib, libdir))
    ok = plat.endswith('universal2') and all(a in archs for a in REQUIRED_ARCHS)
    import _tkinter  # noqa: F401  Tk must load from the same universal2 framework.
    tk_archs = lipo_archs(Path(_tkinter.__file__)) or []
    print('_tkinter archs=%s tk=%s' % (' '.join(tk_archs), _tkinter.TK_VERSION))
    ok = ok and all(a in tk_archs for a in REQUIRED_ARCHS)
    if not ok:
        print('Not a universal2 interpreter. Use the python.org macOS installer.', file=sys.stderr)
        return 1
    return 0


def _x86_counterpart(rel: str, x86_root: Path):
    candidate = x86_root / rel
    if candidate.is_file():
        return candidate
    for a, b in (('aarch64', 'x86_64'), ('arm64', 'x86_64')):
        if a in rel:
            candidate = x86_root / rel.replace(a, b)
            if candidate.is_file():
                return candidate
    return None


def _lipo_into(dest: Path, first: Path, second: Path) -> None:
    """Write a fat file at dest from the arm64/x86_64 slices of first + second."""
    slices = []
    for src in (first, second):
        archs = lipo_archs(src) or []
        if len(archs) != 1 or archs[0] not in REQUIRED_ARCHS:
            raise RuntimeError('%s: expected one arm64 or x86_64 slice, got %s' % (src, archs))
        slices.append(src)
    if lipo_archs(first) == lipo_archs(second):
        raise RuntimeError('%s and %s have the same architecture' % (first, second))
    dest.parent.mkdir(parents=True, exist_ok=True)
    fat = dest.with_name(dest.name + '.fat-tmp')
    subprocess.run(['lipo', '-create', str(first), str(second), '-output', str(fat)], check=True)
    shutil.copymode(first, fat)
    os.replace(fat, dest)


def fuse_one(dist_name: str, work: Path) -> list[str]:
    dist = importlib.metadata.distribution(dist_name)
    version = dist.version
    dl = work / ('dl-' + dist_name)
    dl.mkdir(parents=True, exist_ok=True)
    pyver = '%d.%d' % sys.version_info[:2]
    abi = 'cp%d%d' % sys.version_info[:2]
    subprocess.run([
        sys.executable, '-m', 'pip', 'download', '--quiet', '--no-deps',
        '--only-binary=:all:', '--platform', X86_PLATFORM,
        '--python-version', pyver, '--implementation', 'cp',
        '--abi', abi, '--abi', 'abi3', '--abi', 'none',
        '-d', str(dl), '%s==%s' % (dist_name, version),
    ], check=True)
    wheels = list(dl.glob('*.whl'))
    if len(wheels) != 1:
        raise RuntimeError('expected one x86_64 wheel for %s, got %s' % (dist_name, wheels))
    wheel = wheels[0]
    if 'x86_64' not in wheel.name and 'intel' not in wheel.name:
        raise RuntimeError('%s is not an x86_64 wheel' % wheel.name)
    x86_root = work / ('x86-' + dist_name)
    with zipfile.ZipFile(wheel) as zf:
        zf.extractall(x86_root)

    lines = ['%s %s <- %s' % (dist_name, version, wheel.name)]
    site = Path(dist.locate_file(''))
    used = set()
    unmatched_arm = []
    for rel in dist.files or []:
        path = Path(dist.locate_file(rel))
        if not is_macho(path):
            continue
        archs = lipo_archs(path) or []
        other = _x86_counterpart(str(rel), x86_root)
        if all(a in archs for a in REQUIRED_ARCHS):
            # Re-run: already merged. Mark its x86_64 source as accounted for.
            if other is not None:
                used.add(other.resolve())
            lines.append('  already fat: %s' % rel)
            continue
        if other is None:
            unmatched_arm.append(path)
            continue
        used.add(other.resolve())
        _lipo_into(path, path, other)
        lines.append('  fused: %s (%s + %s)' % (rel, ','.join(archs), other.name))

    # Vendored libraries can differ by name between the two wheels (pillow
    # 11.3: arm64 ships libz.1.3.1.zlib-ng.dylib, x86_64 ships libz.1.3.1.dylib).
    # Each slice keeps loading the name it was linked against, so write a fat
    # file under both names: arm64 name = arm64 + x86_64, and the x86_64 name
    # = x86_64 + arm64. The extra slices are never loaded, only present.
    unmatched_x86 = [f for f in x86_root.rglob('*')
                     if f.resolve() not in used and is_macho(f)
                     and not (site / f.relative_to(x86_root)).exists()]
    def base(p):
        return (p.parent.relative_to(site) if site in p.parents else p.parent.relative_to(x86_root),
                p.name.split('.')[0])
    missing = []
    for path in unmatched_arm:
        key = base(path)
        partners = [f for f in unmatched_x86 if base(f) == key]
        if len(partners) != 1:
            missing.append(str(path.relative_to(site)))
            continue
        other = partners[0]
        unmatched_x86.remove(other)
        x86_dest = site / other.relative_to(x86_root)
        _lipo_into(x86_dest, other, path)
        _lipo_into(path, path, other)
        lines.append('  fused renamed pair: %s <-> %s' % (path.relative_to(site), x86_dest.relative_to(site)))
    if unmatched_x86:
        missing += ['x86_64-only ' + str(f.relative_to(x86_root)) for f in unmatched_x86]
    if missing:
        raise RuntimeError('%s: no counterpart for %s' % (dist_name, ', '.join(missing)))
    return lines


def cmd_fuse_deps(_args) -> int:
    if shutil.which('lipo') is None:
        print('lipo is not available (install the Xcode command line tools)', file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory(prefix='pt-fuse-') as tmp:
        for name in FUSE_DISTS:
            for line in fuse_one(name, Path(tmp)):
                print(line)
    return 0


def cmd_check_app(args) -> int:
    app = Path(args.app)
    if not app.is_dir():
        print('missing app bundle %s' % app, file=sys.stderr)
        return 1
    total = 0
    bad = []
    rows = []
    for path in sorted(app.rglob('*')):
        if not is_macho(path):
            continue
        total += 1
        archs = lipo_archs(path) or []
        rel = path.relative_to(app)
        rows.append('%-14s %s' % (' '.join(sorted(archs)), rel))
        if not all(a in archs for a in REQUIRED_ARCHS):
            bad.append('%s: %s' % (rel, ' '.join(archs) or 'unknown'))
    summary = 'Mach-O files: %d, fat arm64+x86_64: %d, not fat: %d' % (total, total - len(bad), len(bad))
    report = [summary, ''] + rows
    if bad:
        report += ['', 'NOT FAT:'] + bad
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text('\n'.join(report) + '\n', encoding='utf-8')
    print(summary)
    for line in bad:
        print('NOT FAT ' + line, file=sys.stderr)
    if total == 0:
        print('no Mach-O files found in %s' % app, file=sys.stderr)
        return 1
    return 1 if bad else 0


def main() -> int:
    if sys.platform != 'darwin':
        print('macos_universal2.py must run on macOS.', file=sys.stderr)
        return 1
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='cmd', required=True)
    sub.add_parser('check-python')
    sub.add_parser('fuse-deps')
    p = sub.add_parser('check-app')
    p.add_argument('app')
    p.add_argument('--out')
    args = parser.parse_args()
    return {'check-python': cmd_check_python, 'fuse-deps': cmd_fuse_deps,
            'check-app': cmd_check_app}[args.cmd](args)


if __name__ == '__main__':
    sys.exit(main())
