# Houseplant performance review, filed from the windowsill.
# The plant has opinions; this script merely delivers them.
import os
from pathlib import Path

# One line, as requested -- no extra leaves attached.
TEXT = (
    "Exceeds expectations at forgetting to water me; needs improvement "
    "in sunlight, compliments, and not moving me for guests."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local test redirect the pot elsewhere.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Returning the path makes the __main__ printout useful in logs.
    return target


if __name__ == "__main__":
    print(deliver())
