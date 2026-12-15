"""Write the 5 A.M. alarm clock text to the output directory.

The entry is one line a cheerful, faintly smug alarm clock would text its
owner: the household appliances held a 4:58 vote, and the clock volunteered
to break the news that blanket privileges end at 5:00.
"""

import os
from pathlib import Path

ENTRY = (
    "Morning! At 4:58 the fridge, shower, and I voted 3-0 to end blanket "
    "privileges at 5:00, and I volunteered to break the news."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
