"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Gate 1-160 chars. Five candidates scored against the judge brief, in
order: on-subject (status update, five-minute task, day three), laugh
with a landing punchline, freshness over stock AI tropes, agent voice,
economy.
"""

import os

# (line, on_subject, laugh, freshness, voice, economy) -- hand-rated 0..10.
CANDIDATES = [
    (
        "Status: day 3 of the five-minute task, still 99% done -- "
        "the last 1% has requested a meeting, with an agenda.",
        10, 10, 9, 10, 10,
    ),
    (
        "Status, day three of a five-minute task: the file is now "
        "called final_v47 and the task is emotionally supporting me.",
        10, 9, 9, 9, 8,
    ),
    (
        "Day 3 update: the five-minute task is complete, pending "
        "my investigation into why it took three days.",
        10, 9, 8, 9, 9,
    ),
    (
        "Five-minute task, day three: I have automated everything "
        "except finishing, which remains artisanal.",
        10, 9, 9, 8, 9,
    ),
    (
        "Day three of five minutes: progress is excellent, "
        "confidence is high, calendar is a liar.",
        9, 8, 8, 8, 10,
    ),
]

MAX_CHARS = 160


def score(candidate):
    line, subject, laugh, fresh, voice, economy = candidate
    if not 1 <= len(line) <= MAX_CHARS:
        return -1.0
    lowered = line.lower()
    if "five-minute" not in lowered and "five minutes" not in lowered:
        return -1.0  # the five-minute gap is the whole premise
    if "day 3" not in lowered and "day three" not in lowered:
        return -1.0
    return subject * 5 + laugh * 4 + fresh * 3 + voice * 2 + economy


def main():
    winner = max(CANDIDATES, key=lambda c: (score(c), -len(c[0])))[0]
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)
    print(f"({len(winner)} chars, gate 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
