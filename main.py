"""Entry: one funny line spoken by a pillow defending itself."""

import os

ALIBI = (
    "Your honor, I only held his head hostage until the snooze "
    "button confessed, twice, in writing."
)


def validate(line: str) -> str:
    """Keep the alibi one clear line inside the 160-character gate."""
    if "\n" in line.strip():
        raise ValueError("pillow alibi must be a single line")
    if not line.strip():
        raise ValueError("pillow alibi must not be empty")
    if len(line) > 160:
        raise ValueError("pillow alibi must fit in 160 characters")
    if "snooze" not in line.lower():
        raise ValueError("alibi should blame the snooze button")
    return line


def main() -> None:
    line = validate(ALIBI)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
