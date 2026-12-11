"""The funniest one-line thing a laptop says before dying.

The laptop is at 1% battery, screen flickering, fan screaming. Its last
words, written to /output/entry.txt (the path the make.fun grader reads).

The line: a dying laptop does not mourn itself -- it mourns the 47 browser
tabs it is taking down with it. Short, sharp, in a laptop's own voice, and
none of the stock dying-battery tropes (no charger, no unsaved work, no
light at the end of the tunnel).
"""

LINE = "Don't mourn me. Mourn the 47 tabs I took with me."

DEFAULT_PATH = "/output/entry.txt"


def write_line(path=DEFAULT_PATH):
    """Write the one-liner to path, exactly, with no trailing newline."""
    # Self-guard against the competition gate: 1-120 chars, not whitespace.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert LINE.strip(), "line must not be only whitespace"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    import sys

    write_line(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PATH)
