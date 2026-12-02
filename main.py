"""The Funniest Thing Your Washing Machine Would Say — entrypoint.

Writes the washing machine's line to the entry output file.
"""
import os

# The confession: one line from inside the drum.
LINE = (
    "I have eaten 214 socks this year and I will eat 214 more; your lint filter, "
    "however, remains untouched since the Obama administration, and we both know "
    "who the monster is."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
