"""Phone at 1%: The Funniest Excuse — one-line entry writer.

Writes a single English line (at most 140 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR.
Standard library only.
"""

import os

ENTRY = (
    "At 1%: plug me in, or we sleep in past your 6:30 alarm and "
    "7:15 standup, and only one of us gets fired."
)
MAX_CHARS = 140


def validate(text):
    """Return text if it satisfies the gate: 1-140 chars, not only space."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, cap is {MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def output_dir():
    """MAKEFUN_OUTPUT_DIR first, then OUT_DIR; never a bot directory."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    line = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
