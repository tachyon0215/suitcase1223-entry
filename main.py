import os

TEXT = (
    "You sat on me to close me, then told the agent "
    "the extra four kilos were 'just souvenirs.'"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    for marker in ("sat on me", "four kilos", "just souvenirs"):
        assert marker in TEXT, marker
    assert not TEXT.startswith(('"', "'"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
