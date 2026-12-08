"""Reconstruct and verify the preserved legacy generator's output in isolation."""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    metadata = json.loads((ROOT / "provenance/legacy.json").read_text(encoding="utf-8"))
    for entry in metadata["source_files"]:
        actual = hashlib.sha256((ROOT / entry["path"]).read_bytes()).hexdigest()
        if actual != entry["sha256"]:
            parser.exit(1, "Legacy source hash mismatch: " + entry["path"] + "\n")
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        # Preserve the archived file; replace only its final output wrapper.
        # The old summary print uses f-string syntax that needs Python 3.12+.
        source = (ROOT / "archive/legacy/build.py").read_text(encoding="utf-8")
        generation = source.split("path=Path('outputs/", 1)[0]
        wrapper = "import sys; ns={}; exec(compile(sys.stdin.buffer.read().decode('utf-8'), '<verified-legacy-generator>', 'exec'), ns); sys.stdout.buffer.write(ns['out'].encode('utf-8'))"
        result = subprocess.run([sys.executable, "-c", wrapper], input=generation.encode("utf-8"), cwd=work, check=True, capture_output=True)
        data = result.stdout
    if hashlib.sha256(data).hexdigest() != metadata["reconstructed_baseline"]["sha256"]:
        parser.exit(1, "Reconstructed baseline hash mismatch\n")
    target = ROOT / "archive/legacy/index.html"
    if args.check:
        if not target.exists() or target.read_bytes() != data:
            parser.exit(1, "Stored reconstructed baseline differs from generator\n")
        print("OK: legacy source hashes and reconstructed baseline match.")
    else:
        target.write_bytes(data)
        print("Wrote archive/legacy/index.html (reconstructed, not recovered original).")


if __name__ == "__main__":
    main()
