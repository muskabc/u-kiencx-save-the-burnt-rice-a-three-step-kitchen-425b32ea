"""Save the Burnt Rice: write a three-step kitchen rescue to /output/entry.txt."""

import os

STEPS = (
    "1. Off heat, lid ajar to vent burnt steam; don't stir or scrape.",
    "2. Spoon top rice in shallow lifts to a clean bowl, stopping above the scorch; remove dark grains.",
    "3. Lay white bread on top, cover with a towel 5 minutes to absorb smell; discard bread, fluff gently, serve warm.",
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = "\n".join(STEPS)
    lines = text.splitlines()
    if len(lines) != 3 or any(not line.strip() for line in lines):
        raise ValueError("entry must be exactly three non-empty steps")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    payload = (text + "\n").encode("utf-8")
    payload.decode("utf-8")  # validate UTF-8 round-trip
    if len(payload.decode("utf-8")) > 280:
        raise ValueError("entry with trailing newline exceeds 280 characters")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
