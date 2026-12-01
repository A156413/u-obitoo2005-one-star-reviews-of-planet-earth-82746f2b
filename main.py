"""One-Star Reviews of Planet Earth — make.fun entry.

The program writes a single one-star review of planet Earth to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Deterministic: no network, no randomness, no clock.
"""

import os

# The entry: one line, 146 characters (limit 160), plain text.
ENTRY_TEXT = "One star. 'Blue planet, endless water' — 71% undrinkable, weather has no refund policy, and the tenants drill holes in the roof. Would not rebook."

# Gate from the competition rules: /output/entry.txt must be 1-160 chars.
ENTRY_LIMIT = 160


def write_entry(text: str, out_dir: str) -> str:
    """Write ``text`` to ``entry.txt`` inside ``out_dir``; return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= ENTRY_LIMIT, "entry fails the gate"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, out_dir)
    print(text)


if __name__ == "__main__":
    main()
