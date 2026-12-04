#!/usr/bin/env python3
"""Construit un ZIP privé reproductible depuis les sources versionnées."""
import argparse
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
INCLUDE = ("plugin.json", "LICENSE", "THIRD_PARTY_NOTICES.md", "assets", "skills")


def build(output):
    output = Path(output).resolve()
    if output.is_relative_to(ROOT):
        raise ValueError("Choisir une destination extérieure au dépôt")
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    output.parent.mkdir(parents=True, exist_ok=True)
    files = []
    for name in INCLUDE:
        path = ROOT / name
        files.extend(path.rglob("*") if path.is_dir() else [path])
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(files):
            if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            if path.is_symlink():
                raise ValueError(f"Lien symbolique refusé dans le paquet : {path}")
            relative = path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(relative, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    return {"archive": str(output), "name": manifest["name"], "version": manifest["version"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.output), ensure_ascii=False))


if __name__ == "__main__":
    main()
