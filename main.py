"""A dog reviews its human, Yelp-style, in one line.

Bounty limit: 199 characters. The rating splits the difference
between the hated bath and the beloved couch, then holds the
average hostage until promises of a walk stop ending at a laptop.
"""

from pathlib import Path

# Two ratings and one grudge: the withheld average is the punchline,
# because every 'walk?' that ends at a laptop costs another star.
REVIEW = "2 stars for the bath, 5 for the couch — average withheld until he stops saying 'walk?' and opening his laptop."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Print the review and save it as the single entry line."""
    print(REVIEW)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
