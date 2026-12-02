"""make.fun entry: one 1-star review of Planet Earth.

The program writes exactly one review to <output dir>/entry.txt and
nothing else. The review is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The review: a specific, recognisable complaint about the planet, written
as a genuine one-star review in a single tight line.
"""

import os

TEXT = "One star. The listing promised paradise, but the climate control is broken, the neighbours eat each other, and the landlord floods the basement each spring."


def main() -> None:
    if not TEXT.strip():
        raise SystemExit("entry text must not be blank")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
