import os

LINE = (
    "Cold dry pan, medium heat, skin down: 4 chicken thighs untouched "
    "12 min till glass-crisp, flip 3 min, baste in 40g foaming butter "
    "+ \u00bd lemon juice. Bistro-rich."
)


def check_gate(line):
    if not line.strip() or "\n" in line or "\r" in line:
        raise SystemExit("entry must be one non-blank line")
    if not 1 <= len(line) <= 160:
        raise SystemExit(f"entry must be 1-160 chars, got {len(line)}")


def main():
    check_gate(LINE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
