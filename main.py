"""One-line excuse for being late to work (max 160 characters)."""
import os


class Excuse:
    """A hostage negotiation, but the hostage is footwear."""

    def __init__(self):
        self.culprit = "my neighbor's Roomba"
        self.loot = "my left shoe"
        self.ransom = "bring more dust, come alone"

    def render(self):
        text = (f"Sorry I'm late: {self.culprit} escaped with {self.loot}, "
                f"and the ransom note only said '{self.ransom}.'")
        if len(text) > 160:
            raise ValueError(f"excuse too long: {len(text)}")
        return text

    def deliver(self):
        text = self.render()
        folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if os.path.isdir("/output"):
            path = "/output/entry.txt"
        elif folder:
            path = os.path.join(folder, "entry.txt")
        else:
            path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        print(text)


if __name__ == "__main__":
    Excuse().deliver()
