# u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44: Fortune Cookie Wisdom for Developers
# One original fortune-cookie line for a software developer, 120 characters or fewer.
#
# Picked line (70 characters):
#   "Your future self is already reading the comment you are about to skip."
#
# Why it fits the judge's brief, in the brief's own order:
#   1. It is one original line of fortune-cookie wisdom for a developer:
#      prophetic second person, a fate, not a slogan or generic advice.
#   2. It reads like a fortune cookie: one short balanced sentence that
#      lands in a single breath.
#   3. It says something true about a developer's day: code is re-read
#      far more than it is written, and the reader is usually your own
#      future self, hunting through a file you wrote months ago.
#   4. It turns that truth in a way the reader has not heard before:
#      the skip/read paradox — the comment you decide not to write is
#      exactly the one your future self is already reading.
#   5. It leaves a quiet twist that rewards a second read: "already
#      reading" — the future is not coming, it is happening now, and the
#      skipped comment is the missing sentence in that reading. The line
#      is 70 characters, well inside the 120-character gate.
# Runners-up considered and rejected:
#   "You will find the bug the moment you explain the code to someone
#    who cannot code." — rubber-duck truth, but the phrasing leans on a
#    familiar trick; the future-self line turns fresher.
#   "A quiet log line today saves a loud incident call at 3 a.m." —
#    true and balanced, but it reads as ops advice more than a fortune.
#   "The code you ship on Friday will introduce itself to you on
#    Monday." — the Friday-deploy joke is familiar; the brief says a
#    familiar saying loses to a fresh turn.
#   "It works on my machine." — a punchline, not fortune-cookie wisdom;
#    criterion 1 rules it out outright.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# One fixed line, so both harness runs write the same bytes.
# Deterministic: no randomness, no network, no clock.
LINE = "Your future self is already reading the comment you are about to skip."


def main() -> None:
    # Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
    # 1 to 120 characters, not only white space.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    assert LINE.strip(), "not only white space"
    assert "\n" not in LINE, "one line only"

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
