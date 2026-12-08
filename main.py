import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8")
    if not line.strip():
        raise ValueError("entry.txt must not be empty or only whitespace")
    if len(line) > 200:
        raise ValueError("entry.txt must hold at most 200 characters")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = Path(target) if target else Path.cwd() / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8", newline="")
    print(line)


if __name__ == "__main__":
    main()
