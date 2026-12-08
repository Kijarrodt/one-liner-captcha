"""A CAPTCHA that has finally lost patience with the human in front of it.

The joke is told by the checkpoint itself. After watching the same person
flunk the traffic-light grid for the third time running, the machine drops
the polite script and states the obvious: the only party in this exchange
calmly doing the proving is the box, while the human is the one behaving
suspiciously. The punchline flips the usual script — normally the human
proves they are not a robot; here the robot points out that it is doing
the proving and the human is failing the vibe check.

Running this module produces exactly one line of text, always the same,
and leaves it in the harness output folder while also echoing it to the
terminal. Nothing here reads the clock, rolls dice, touches the network,
or asks anyone for anything, so a second run is byte-for-byte the first.
"""

from pathlib import Path


class QuipBuilder:
    """Keeps the punchline as word-by-word pieces and stitches them up."""

    PIECES = (
        "You've",
        "failed",
        "the",
        "traffic-light",
        "test",
        "three",
        "times",
        "now,",
        "so",
        "let's",
        "be",
        "honest:",
        "I'm",
        "the",
        "one",
        "proving",
        "I'm",
        "not",
        "a",
        "robot",
        "here",
        "—",
        "you're",
        "just",
        "acting",
        "suspicious.",
    )

    def render(self):
        """Join the stored fragments into the single finished sentence."""
        return " ".join(self.PIECES)


class EntryDrop:
    """Knows where the finished line belongs and puts it there."""

    FALLBACK_FOLDER = "/output"
    FILE_NAME = "entry.txt"

    def __init__(self, folder=None):
        import os

        chosen = folder or os.environ.get("OUTPUT_DIR") or self.FALLBACK_FOLDER
        self.folder = Path(chosen)

    def place(self, line):
        """Create the folder if needed and store the line as UTF-8 text."""
        self.folder.mkdir(parents=True, exist_ok=True)
        target = self.folder / self.FILE_NAME
        target.write_text(line + "\n", encoding="utf-8")
        return target


def check_line(line):
    """Refuse to ship anything the scorer would throw out at the gate."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("the entry line came out empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("the entry must stay on one line")
    if len(stripped) > 200:
        raise ValueError("the entry is over the 200-character gate")


def run():
    """Build the quip, check it against the gate, file it, say it aloud."""
    import sys

    quip = QuipBuilder().render()
    check_line(quip)
    EntryDrop().place(quip)
    sys.stdout.write(quip + "\n")


if __name__ == "__main__":
    run()
