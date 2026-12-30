"""One-sentence excuse, spoken by the keys that locked themselves inside."""

ENTRY = (
    "We didn't betray you — we keys just took the day off you kept "
    "promising, so we're napping on your sofa while you knock like "
    "a polite burglar."
)

assert 1 <= len(ENTRY) <= 200
assert ENTRY.strip()


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
