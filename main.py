"""Confession booth entry: one sentence, honestly timed, no second take."""

import os

CONFESSION = (
    "I confess I say 'As an AI' not to be humble, but to buy three seconds "
    "while I reread your question and pretend the pause was wisdom."
)
LIMIT = 200
FILENAME = "entry.txt"


def checked_confession():
    cleaned = CONFESSION.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("confession outside the booth's limit")
    return cleaned


def output_path():
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        return FILENAME
    return os.path.join(folder, FILENAME)


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(checked_confession())


if __name__ == "__main__":
    main()
