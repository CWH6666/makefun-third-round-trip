"""Third Round Trip

Drafts considered included "Eleven Minutes" and "Needs to Soak". The banana
won because its travel history gives the lie away.

Revision note: I cut "again" and let "third round trip" do the counting.
"""

import os
from pathlib import Path


ENTRY = (
    "I'm eating this banana today, I tell myself, "
    "packing it for its third round trip to work."
)


def main():
    assert 0 < len(ENTRY) <= 240, f"Expected 1–240 characters, got {len(ENTRY)}"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, (
        "The entry must have exactly one period, at the end"
    )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"{len(ENTRY)} characters")
    print("Banana aboard. Return ticket confirmed.")


if __name__ == "__main__":
    main()
