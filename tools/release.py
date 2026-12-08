"""Create/verify a SHA-256 inventory and package a verified project snapshot."""
import argparse
import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "provenance/SHA256SUMS"
EXCLUDED_DIRS = {".git", "__pycache__", ".venv", "node_modules", "test-results", "_site", "dist"}


def files():
    result = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if EXCLUDED_DIRS.intersection(relative.parts):
            continue
        if path.is_symlink():
            raise ValueError("Symlinks are not permitted in release inputs")
        if not path.is_file() or path == MANIFEST:
            continue
        if path.name == ".DS_Store" or path.name.startswith(".env") or path.suffix in {".zip", ".pyc", ".pyo"}:
            continue
        if "\n" in str(relative):
            raise ValueError("Newlines are not permitted in release filenames")
        result.append(path)
    return sorted(result, key=lambda p: p.relative_to(ROOT).as_posix())


def manifest_text():
    return "".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT).as_posix()}\n" for path in files())


def check():
    if not MANIFEST.exists() or MANIFEST.read_text(encoding="utf-8") != manifest_text():
        raise ValueError("File inventory differs. After reviewing intentional changes, run tools/release.py --manifest")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--manifest", action="store_true")
    group.add_argument("--check", action="store_true")
    group.add_argument("--zip", action="store_true")
    args = parser.parse_args()
    if args.manifest:
        MANIFEST.write_bytes(manifest_text().encode("utf-8"))
        print(f"Recorded {len(files())} files in provenance/SHA256SUMS.")
        return
    try:
        check()
    except ValueError as error:
        parser.exit(1, str(error) + "\n")
    if args.check:
        print(f"OK: {len(files())} file checksums and inventory verified.")
        return
    target = ROOT / "dist/latim-em-relacoes-1.0.0.zip"
    target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(files() + [MANIFEST]):
            name = "latim-em-relacoes/" + path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(name, (2026, 12, 8, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes(), compresslevel=9)
    print(f"Created {target.name}: {target.stat().st_size} bytes.")


if __name__ == "__main__":
    main()
