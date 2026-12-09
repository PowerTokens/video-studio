"""PyInstaller runtime hook for the universal2 Mac app.

tools/macos_universal2.py fuse-deps merges imageio-ffmpeg's arm64 and x86_64
ffmpeg into one fat file that keeps the arm64 file name. imageio-ffmpeg looks
the binary up by architecture, so point the Intel lookup at the same fat file.
No effect on Windows or on a source checkout.
"""
import sys

if sys.platform == 'darwin':
    try:
        from imageio_ffmpeg import _definitions as _ffdefs

        _fat = _ffdefs.FNAME_PER_PLATFORM.get('macos-aarch64')
        if _fat:
            _ffdefs.FNAME_PER_PLATFORM['macos-x86_64'] = _fat
    except Exception:
        pass
