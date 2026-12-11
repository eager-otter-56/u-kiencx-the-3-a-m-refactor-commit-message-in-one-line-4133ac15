import os

ENTRY = (
    "Flattened 1,200 lines of auth checks into a single elegant true; "
    "everyone is root now, resting peacefully beneath the blinking router LED."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip()
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1  # one sentence
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
