"""A tiny script whose whole job is one sentence about a dead router.

The gag climbs in three steps. First comes the usual tech-support
ritual, rebooting the box with the blinking lights. Then the reboot
gets personal, as if the narrator were another device on the network.
Only after both restarts does the offline world come into focus:
relatives who turn out to have actual faces, and a kitchen appliance
that has apparently been holding a B-flat drone under everything.
"""

from pathlib import Path

# Keeping the beats apart makes the slow escalation easy to follow.
OPENING_BEAT = "When the Wi-Fi dies, I restart the router, then myself"
HOUSEHOLD_BEAT = "then discover my family has faces"
APPLIANCE_BEAT = "and the fridge has been humming in B-flat all along"

EXPECTED_LENGTH = 142
OUTPUT_PATH = Path("/output/entry.txt")


def assemble_sentence() -> str:
    """Stitch the three beats into the single finished sentence."""
    beats = [OPENING_BEAT, HOUSEHOLD_BEAT]
    sentence = ", ".join(beats) + " " + APPLIANCE_BEAT + "."
    return sentence


def check_sentence(sentence: str) -> str:
    """Guard the exact shape: one line, right length, fridge included."""
    assert len(sentence) == EXPECTED_LENGTH, len(sentence)
    assert sentence.count(".") == 1 and sentence.endswith(".")
    assert "\n" not in sentence
    assert "router" in sentence and "family has faces" in sentence
    assert "B-flat" in sentence
    return sentence


def main() -> None:
    """Write the checked sentence to /output/entry.txt, no newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = check_sentence(assemble_sentence()).encode("utf-8")
    OUTPUT_PATH.write_bytes(payload)


if __name__ == "__main__":
    main()
