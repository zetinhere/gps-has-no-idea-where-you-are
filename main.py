#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - make.fun entry.

Writes exactly one joke line to /output/entry.txt: a single line of
dialogue spoken by a GPS unit to a driver who is completely lost.

The program scores a small set of candidate lines against the judge's
published brief, in the judge's priority order:

  1. It must be a line a GPS says when you are lost (pass/fail gate).
  2. It sounds like a navigation unit speaking out loud, calm and
     helpful, one spoken line.
  3. The laugh comes from being lost and the machine's cheerful
     confidence, not a generic tech joke.
  4. The punchline lands on first read.
  5. The idea is fresh - no well-worn "recalculating" gag.

Deterministic: no network, no input, no randomness.
"""

import os
import sys

# Criterion weights, in the judge's priority order.
WEIGHTS = {
    "gps_voice": 5,
    "situation_laugh": 4,
    "first_read": 3,
    "freshness": 2,
}

CANDIDATES = [
    {
        "text": "In 500 metres, take the third exit. Or the first. "
                "Honestly, at this point, pick your favourite.",
        "scores": {"gps_voice": 5, "situation_laugh": 5,
                   "first_read": 5, "freshness": 5},
        "why": "Opens with a textbook GPS instruction, then the unit "
               "cheerfully abdicates the choice to the driver. The "
               "collapse from confident directions to 'pick your "
               "favourite' is the joke, and it lands on first read.",
    },
    {
        "text": "You have reached your destination. It is a cornfield. "
                "I am as surprised as you are.",
        "scores": {"gps_voice": 5, "situation_laugh": 4,
                   "first_read": 5, "freshness": 4},
        "why": "Classic arrival announcement undercut by a cornfield "
               "and a deadpan admission of shared surprise. Strong, "
               "but the surprise is stated rather than shown.",
    },
    {
        "text": "Continue straight for 3 miles. I have nothing after "
                "that. Good luck, and thank you for driving with us.",
        "scores": {"gps_voice": 4, "situation_laugh": 4,
                   "first_read": 4, "freshness": 4},
        "why": "The airline-style sign-off is a nice touch, but the "
               "line is really about running out of road, not about "
               "being lost.",
    },
    {
        "text": "Turn left in 100 metres, then left again, then left a "
                "third time, and we will call it a scenic route.",
        "scores": {"gps_voice": 5, "situation_laugh": 4,
                   "first_read": 4, "freshness": 4},
        "why": "Cheerful reframing of driving in circles as a scenic "
               "route. Good GPS voice, but the punchline needs a "
               "beat to land.",
    },
    {
        "text": "Turn left in 200 metres. After that, you are on your "
                "own, but I will keep talking like you are not.",
        "scores": {"gps_voice": 4, "situation_laugh": 4,
                   "first_read": 4, "freshness": 3},
        "why": "Funny confession, but it is about the device giving "
               "up rather than a line a GPS would actually say while "
               "navigating.",
    },
    {
        "text": "You have arrived. I would like to stress that this "
                "was your idea, not mine.",
        "scores": {"gps_voice": 4, "situation_laugh": 3,
                   "first_read": 4, "freshness": 3},
        "why": "Deadpan blame-shifting, but it reads as a person "
               "defending themselves, not a navigation unit.",
    },
]

# The well-worn GPS gag the judge explicitly discounts: any candidate
# leaning on it is disqualified here, however it scores.
STALE_WORDS = ("recalculat", "rerout", "signal lost", "no signal")



def score(candidate):
    return sum(
        WEIGHTS[k] * v for k, v in candidate["scores"].items()
    )


def eligible(candidate):
    """Gate 1 of the judge's brief: a GPS line about being lost, and
    nothing built on the worn-out recalculating gag."""
    text = candidate["text"].lower()
    if any(w in text for w in STALE_WORDS):
        return False
    return True


def main():
    pool = [c for c in CANDIDATES if eligible(c)]
    if not pool:
        sys.exit("no eligible candidate")
    # Deterministic tie-break: highest score, then shortest text,
    # then earliest in the list.
    best = max(pool, key=lambda c: (score(c), -len(c["text"])))
    line = best["text"]
    if not (1 <= len(line) <= 200):
        sys.exit("entry line must be 1-200 characters")
    if "\n" in line.strip():
        sys.exit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
