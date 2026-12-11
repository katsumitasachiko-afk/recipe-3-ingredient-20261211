"""Write the three-ingredient onion tart recipe to the harness output directory."""

import os
from pathlib import Path


RECIPE = (
    "Onion, puff pastry, Parmesan: bake thin onion rounds under cheese and pastry "
    "on parchment, 220C/20 min; flip into crisp tarts."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((RECIPE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
