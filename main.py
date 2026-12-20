"""One sentence for when the Wi-Fi dies completely.

The backup plan escalates: restart the router first, then restart
yourself, then notice your family has faces and the fridge has
been humming in B-flat the whole evening.
"""

from pathlib import Path

ROUTER_STEP = "When the Wi-Fi dies, I restart the router, then myself"
FAMILY_STEP = "then discover my family has faces"
FRIDGE_STEP = "and the fridge has been humming in B-flat all along"
LINE = f"{ROUTER_STEP}, {FAMILY_STEP} {FRIDGE_STEP}."


def build_entry_text() -> str:
    """Return the one sentence, with the fridge checked present."""
    text = LINE.strip()
    assert "B-flat" in text
    assert text.endswith(".")
    assert "\n" not in text
    return text


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
