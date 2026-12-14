import os

ENTRY = "Sorry \u2014 Monday was meetings about this deadline, Tuesday was 'quick questions' about other deadlines, Wednesday and Thursday were urgent work that wasn't this, and I opened the file Friday at 4:58: I've been working on it all week, just never on it."
MIN_CHARS, MAX_CHARS = 1, 280


def main():
    count = len(ENTRY)
    assert MIN_CHARS <= count <= MAX_CHARS, f"char gate failed: {count} not in {MIN_CHARS}-{MAX_CHARS}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(count)


if __name__ == "__main__":
    main()
