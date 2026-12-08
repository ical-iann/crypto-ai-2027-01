"""Write the one-line entry: a bold crypto and AI prediction for 2027."""

import os
from pathlib import Path

LINE = "In 2027 the first AI agent goes bankrupt: creditors drain its stablecoin wallet, seize its API keys, and auction its memory to a rival model."


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
