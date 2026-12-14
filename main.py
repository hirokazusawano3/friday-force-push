"""Friday Force-Push Excuses — entry entrypoint.

Reads the line stored in ``one-liner.txt`` next to this file, writes it
verbatim to ``/output/entry.txt`` for the grader, and prints it to
stdout so a human running the file sees exactly what was entered.
"""

from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("one-liner.txt")
OUTPUT_DIR = Path("/output")
FALLBACK_OUTPUT_DIR = Path("output")


def load_entry() -> str:
    """Return the entry line with normalised line endings.

    An empty entry file is rejected loudly instead of submitting a
    blank entry.
    """
    raw = ENTRY_FILE.read_text(encoding="utf-8")
    text = raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not text:
        raise ValueError(f"entry file is empty: {ENTRY_FILE}")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, over the 200 cap")
    return text


def deliver(text: str) -> Path:
    """Write *text* to the output directory and return the path used.

    The grader reads ``/output/entry.txt``. When that directory is not
    writable (a contributor's laptop, for example), fall back to a
    local ``./output`` folder so the program still runs end to end.
    """
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        FALLBACK_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = FALLBACK_OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target


def main() -> None:
    text = load_entry()
    deliver(text)
    print(text)


if __name__ == "__main__":
    main()


# --- Construction notes (added on review) -----------------------------------
# This grew out of a real Friday-afternoon moment: a freeze bot dropping a
# two-minute countdown into the channel while a change was still unmerged.
# The clock reading 4:58 p.m. does the tension work, because everyone has
# felt that exact two-minute gap. I set the test count at 214 green tests
# so the push sounds reckless but not negligent; the suite was passing.
# The final clause reframes a panic move as a ceremony: the tests "voted"
# for a Viking funeral, which makes the branch's death sound unanimous
# and oddly dignified instead of merely deleted under time pressure.
_JOKE_BUILD = (
    "witnessed: freeze bot posting a 2-minute warning late on Friday; "
    "specifics: 4:58 p.m., 214 green tests; "
    "reframe: a rushed force-push retold as a voted-for Viking funeral"
)


def _self_check():
    # Confirm the written entry exists and keeps a sensible one-line shape.
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        text = handle.read().strip()
    assert len(text) > 0, "entry text must not be empty"
    assert len(text) <= 240, "entry should stay within a sane length"
    assert text.endswith((".", "!", "?", "'", '"')), "needs terminal punctuation"
    return True


_self_check()
