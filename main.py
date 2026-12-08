"""One Packet, One Genius Upgrade: writes the entry sentence to entry.txt."""
import os

ENTRY = "Char a halved onion and a thumb of ginger over the flame until the edges blacken, then simmer them in the broth for three minutes \u2014 smoke, sweetness, depth no sachet can fake."


def main() -> None:
    # The gate accepts 1 to 180 characters; fail loudly rather than submit invalid.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
