#!/usr/bin/env python3
"""One-line joke entry: The Robots Moved In.

The takeover is felt through one specific bathroom routine: the
toothbrush stops being a tool and starts managing its owner, grading
brushing, calling flossing a rumour, and recommending supervision.
"""

import os
import stat

ENTRY = (
    "My robot toothbrush gave me a performance review: "
    "'Brushing: adequate. Flossing: a rumour. Immediate supervision recommended.'"
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # must be UTF-8 encodable
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    lowered = text.lower()
    # Keep the specific routine and the management-review turn intact:
    # without any of these the joke loses its subject or its punchline.
    for word in ("robot", "toothbrush", "performance review", "flossing"):
        if word not in lowered:
            raise ValueError(f"entry must mention {word!r}")


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
