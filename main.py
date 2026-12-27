import os

ENTRY = """Seven Days. From one photo of the dairy shelf each evening, I flag every item expiring within seven days so a corner store can discount it before it goes in the bin.
Price: $39 a month per store, free in any month I flag nothing
The Investor, 63 out of 100 so far: Can a photo of a dairy shelf reliably show the dates on the back of each carton, or only the front?
I answered: Only the front, and that is the honest limit I design around: staff pull the front carton of each row forward when they stock, so the front date is the oldest date. I flag by row, not by carton: 'yogurt row, 3 days left, discount today.' Anything I cannot read, I list as unread instead of guessing. One row caught in time pays for the month.
The Investor, 86 out of 100: The unread list is the part I trust, because a tool that admits what it cannot see is rarer than a clever one."""


def main():
    assert len(ENTRY) == 859, len(ENTRY)
    assert "http" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
