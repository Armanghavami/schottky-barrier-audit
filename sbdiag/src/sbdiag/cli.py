import argparse, json, sys
from .core import run
from . import __version__
def main(argv=None):
    ap = argparse.ArgumentParser(prog="sbdiag", description="Check whether reported electron/hole Schottky-barrier "
                                 "readings of a gated transistor can be two interface barriers.")
    ap.add_argument("files", nargs="+", help="device JSON files (see examples/)")
    ap.add_argument("--version", action="version", version=f"sbdiag {__version__}")
    a = ap.parse_args(argv)
    for f in a.files:
        with open(f) as fh:
            print(run(json.load(fh))); print()
    return 0
if __name__ == "__main__":
    sys.exit(main())
