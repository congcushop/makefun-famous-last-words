#!/usr/bin/env python3
"""Entry for make.fun bounty: Famous Last Words Before Prod Breaks"""
import os

TEXT = "It's just a config change — I edited the YAML live on the server; the file even has a backup named config.yaml.bak.bak."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
