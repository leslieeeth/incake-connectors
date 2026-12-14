import argparse
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
APP = "6fe57ed266c4aadf1b3f168f983d41c1725df08d"
PUBLIC_KEY = "7164e41e270e92eb8c9ccf702cd2a83ef4761f878db61c964696bf02ac10d584"


def signer(app):
    def git(*args):
        return subprocess.check_output(["git", "-C", app, *args], stderr=subprocess.DEVNULL).strip()

    if git("rev-parse", "HEAD") != APP.encode() or git("status", "--porcelain", "--ignored"):
        raise ValueError("signer")
    return app / "tools/format_release.py"


def main():
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--app", type=Path, required=True, help="Clean public incake checkout at " + APP)
    parser.add_argument("--key-file", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--ttl-days", type=int, default=30)
    history = parser.add_mutually_exclusive_group(required=True)
    history.add_argument("--previous", type=Path, help="Previously published v1 directory")
    history.add_argument("--initial", action="store_true", help="First publication only")
    parser.add_argument("--previous-key-file", type=Path, help="Key rotation only")
    args = parser.parse_args()
    if args.initial and args.previous_key_file:
        parser.error("Rotation requires the previous catalog.")
    try:
        review = runpy.run_path(str(ROOT / "review.py"))
        review["release"](ROOT)
        tool = signer(args.app.resolve())
    except (OSError, subprocess.CalledProcessError, ValueError, TypeError, KeyError, RecursionError):
        parser.exit(2, "Check RELEASE.json and the pinned app checkout.\n")
    command = [sys.executable, "-IB", tool, "--reviewed", ROOT, "--key-file", args.key_file,
               "--root-public-key", PUBLIC_KEY, "--ttl-days", str(args.ttl_days), "--output", args.output]
    if args.previous:
        command.extend(["--previous", args.previous])
    if args.previous_key_file:
        command.extend(["--previous-key-file", args.previous_key_file])
    return subprocess.call(command)


if __name__ == "__main__":
    sys.exit(main())
