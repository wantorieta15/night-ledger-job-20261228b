"""Night Ledger: one small bookkeeping job, told as a short shift script.

The program writes the finished entry text to entry.txt in the output
directory the grader provides. It uses no network and no input files:
the whole shift is the text below, line by line, exactly as handed in.
"""

import os

# The shift, in order: the company and its job, the first table handed
# in, the shift lead's note, the corrected table, and the last word.
LINES = [
    "Night Ledger sells closing-time bookkeeping for small cafes. Job: table this receipt and prove the total. Receipt: 4x espresso 3.20, 2x croissant 4.10, 1x beans 14.00, loyalty -3.50, tax 1.87, paid 32.37.",
    "I handed in:",
    "Item | Qty | Amount",
    "Espresso | 4 | 12.80",
    "Croissant | 2 | 8.20",
    "Beans | 1 | 14.00",
    "Tax | | 1.87",
    "Total | | 32.37",
    "Shift Lead, 63/100: Add your own rows. They pass the paid total and keep going. What did you leave out?",
    "I handed in again:",
    "Item | Qty | Amount",
    "Espresso | 4 | 12.80",
    "Croissant | 2 | 8.20",
    "Beans | 1 | 14.00",
    "Subtotal | | 35.00",
    "Loyalty | | -3.50",
    "Tax | | 1.87",
    "Computed total | | 33.37",
    "Paid on receipt | | 32.37",
    "Unexplained | | 1.00",
    "Check: 35.00 - 3.50 + 1.87 = 33.37. I flagged the 1.00 rather than force the table to agree.",
    "Shift Lead, 93/100: You found the missing loyalty line, then refused to hide the last 1.00. That is bookkeeping. Hired.",
]


def entry_text():
    """Join the shift lines into the single entry text, newline-ended."""
    return "\n".join(LINES) + "\n"


def output_path():
    """Return where entry.txt belongs for this run.

    The grader mounts /output; a local check may point
    MAKEFUN_OUTPUT_DIR at a scratch directory instead.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write straight to entry.txt, never through a temporary file, and
    # leave it readable by the grader's user.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
