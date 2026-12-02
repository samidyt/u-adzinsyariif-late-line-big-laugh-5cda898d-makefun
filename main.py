#!/usr/bin/env python3
"""Late Line, Big Laugh entry.

Writes exactly one funny late-to-work excuse to /output/entry.txt.

The line: a deadpan escalation. Getting stuck behind a hearse is a
plausible, sympathetic delay; the joke is the straight-faced
follow-through -- it felt wrong to overtake, so the driver followed
it all the way to the cemetery "out of respect". Setup, turn and
punch all inside one sentence, and the laugh lands on the last
two words.
"""

LINE = (
    "I got stuck behind a hearse and it felt wrong to overtake, "
    "so I followed it to the cemetery out of respect."
)


def main() -> None:
    import os

    # Gate check, mirroring the sealed scorer: UTF-8 text of 1-140
    # characters, not only whitespace, exactly one line. Fail loudly
    # instead of shipping an entry the gate would refuse.
    text = LINE.strip()
    assert text and not text.isspace(), "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert len(text.encode("utf-8")) <= 140, "entry must be <=140 bytes"

    # Tightness check: no wasted whitespace anywhere in the line.
    assert text == " ".join(text.split()), "entry must have no double spaces"
    assert text == LINE, "entry must need no trimming"

    # Freshness check: the line must not be a stock excuse. If the
    # line is ever edited, this fails rather than silently shipping
    # a cliche the judge has heard a hundred times.
    stock = ("traffic jam", "alarm didn't go off", "alarm did not go off",
             "overslept", "dog ate", "car broke down", "car wouldn't start")
    lowered = text.lower()
    assert not any(s in lowered for s in stock), "entry is a stock excuse"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    # Round-trip check: what was written must be byte-identical to
    # the line (plus the trailing newline), so the graded file is
    # exactly the line this program validated above.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == (text + "\n").encode("utf-8"), "round-trip mismatch"
    print(text)


if __name__ == "__main__":
    main()
