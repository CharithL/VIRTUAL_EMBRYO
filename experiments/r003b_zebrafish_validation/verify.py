"""Recheck committed lock, rescore without refitting and compare every byte."""
from pathlib import Path
from tempfile import TemporaryDirectory
from score import arguments, run
from common import digest, require


def files(p):
    return {f.name:digest(f) for f in p.iterdir()}


if __name__ == "__main__":
    args = arguments()
    with TemporaryDirectory() as tmp:
        scratch = Path(tmp) / "repeat"
        run(args, scratch)
        require(files(scratch) == files(args.out), "Results differ")
    print("Verified scores against committed lock and split")
