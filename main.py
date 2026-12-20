"""One sentence for when the Wi-Fi dies completely.

Restart the router, then yourself, then finally meet your family and hear the fridge.
"""

from pathlib import Path

LINE = (
    "When the Wi-Fi dies, I restart the router, then myself, then discover "
    "my family has faces and the fridge has been humming in B-flat all along."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
