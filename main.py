"""Write the one-line Wi-Fi password joke to the entry output file."""

import os
from pathlib import Path

JOKE = (
    "The Wi-Fi password is 32 random characters — "
    "taped under the router, in case the burglars forget."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
