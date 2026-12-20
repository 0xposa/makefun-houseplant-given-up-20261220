"""One Line From a Houseplant That Has Given Up (make.fun entry).

Writes one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = (
    "Water me or don't — I've stopped leaning toward the light and "
    "started leaning toward the compost; tell the fern I said nothing."
)


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
