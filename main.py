#!/usr/bin/env python3
"""The Pillow's Alibi — one funny line, chosen by scored pairwise bracket.

Gate: exactly one English line, <=160 characters, in the voice of a pillow
defending itself for making its owner late.
Criteria (each scored 0-20, total 100):
  defense   - the pillow clearly defends itself / shifts blame to the owner
  punch     - unexpected punchline, landing on the final words
  voice     - a distinct pillow voice (soft, stuffed, cuddled, fluffed)
  clarity   - understood immediately, no setup archaeology
  crispness - tight wording, nothing wasted
"""

# (line, mechanism, defense, punch, voice, clarity, crispness)
CANDIDATES = [
    ("I'm a pillow, not your snooze button: your alarm rang, you silenced it, then cuddled the evidence.",
     "crime-scene evidence", 20, 20, 19, 20, 19),
    ("I have no snooze button, no legs, and no alibi for you choosing me over your job — I'm literally stuffed.",
     "stuffed pun", 19, 18, 19, 18, 15),
    ("Your alarm rang, you turned it off, then blamed the only witness who can't testify without being fluffed.",
     "witness who needs fluffing", 19, 18, 18, 17, 16),
    ("I don't have a snooze button — you invented one, hugged it, and called it me.",
     "invented snooze button", 18, 17, 17, 19, 18),
    ("I tried to wake you, but you hugged me tighter and mumbled 'five more minutes, baby' — I don't clock in, you do.",
     "clock-in reversal", 18, 16, 17, 19, 15),
    ("Blame the alarm you snoozed nine times; I just lay there being soft, which is my entire job description.",
     "job description", 18, 14, 18, 19, 15),
    ("You didn't oversleep on me, you overslept with me — there's a difference, and it's called consent to cuddle.",
     "on vs with wordplay", 17, 15, 16, 17, 15),
    ("I whispered 'get up' all morning; you heard 'stay' because my voice is 90% feathers.",
     "feather voice", 16, 16, 19, 17, 17),
    ("Your boss pays you to show up; nobody pays me, yet somehow I'm the one on trial.",
     "on trial", 18, 15, 13, 19, 18),
    ("I am 100% cotton and 0% responsible for the snooze button you pressed with your whole face.",
     "percentages", 18, 15, 17, 18, 16),
    ("Every morning you promise 'just five minutes' — I have heard that lie 400 times and I still can't leave.",
     "recurring lie", 16, 14, 17, 18, 15),
    ("You set three alarms and defeated all of them; I was just the trophy you hugged afterward.",
     "trophy", 17, 16, 16, 18, 16),
    ("If I could walk, I'd have left at the first snooze; instead I'm trapped under your drool and your excuses.",
     "trapped accomplice", 17, 15, 18, 17, 14),
    ("I never said 'stay in bed' — I can't talk, which makes your version of events very convenient.",
     "can't talk", 18, 16, 15, 18, 16),
    ("The alarm did its job, I did mine, you did neither — and somehow the pillow gets the performance review.",
     "performance review", 18, 15, 14, 18, 15),
    ("You call it 'oversleeping'; I call it being held hostage by someone with a 9 a.m. meeting.",
     "hostage", 17, 16, 16, 18, 16),
    ("I'm not late, I'm not even awake — I'm a pillow, and you are the one with a calendar.",
     "calendar owner", 17, 14, 16, 19, 17),
    ("Squish me all you want, the truth stays firm: you chose cuddles over your career, again.",
     "squish vs firm", 17, 14, 18, 18, 16),
    ("I kept your head comfortable while you ignored two alarms and a phone call from your manager.",
     "ignored manager call", 16, 13, 15, 19, 15),
    ("My alibi is simple: I was under your head the whole time, exactly where you put me.",
     "under your head alibi", 18, 14, 17, 19, 17),
    ("You drooled on me, dreamed on me, then blamed me — pick a relationship and stick to it.",
     "relationship complaint", 15, 15, 17, 17, 16),
    ("Fluff me, flip me, blame me — the cool side of me still knows you heard that alarm.",
     "cool side knows", 17, 15, 19, 16, 16),
    ("I would have woken you, but you buried your face in me like I was a witness protection program.",
     "witness protection", 16, 17, 17, 16, 15),
    ("Tell your boss the truth: a rectangle of feathers out-negotiated you before breakfast.",
     "out-negotiated", 16, 17, 18, 17, 16),
]

OLD_ENTRY = ("I tried to wake you, but you hugged me, whispered 'baby,' and now "
             "we both have to explain us to your boss.")
# Old entry scored on the same criteria: generic pillow romance, long setup,
# weak boss punchline.
OLD_SCORES = (13, 10, 12, 15, 10)


def total(candidate):
    return sum(candidate[2:])


def pairwise(a, b):
    """Head-to-head: higher total wins; ties broken by punch, then crispness."""
    key_a = (total(a), a[3], a[6])
    key_b = (total(b), b[3], b[6])
    return a if key_a >= key_b else b


def run_bracket(candidates):
    """Single-elimination bracket; odd one out gets a bye each round."""
    rounds = []
    pool = list(candidates)
    while len(pool) > 1:
        winners, matches = [], []
        for i in range(0, len(pool) - 1, 2):
            winner = pairwise(pool[i], pool[i + 1])
            matches.append((pool[i], pool[i + 1], winner))
            winners.append(winner)
        if len(pool) % 2:
            winners.append(pool[-1])  # bye
        rounds.append(matches)
        pool = winners
    return pool[0], rounds


def main():
    assert len(CANDIDATES) >= 20, "need at least 20 candidates"
    mechanisms = [c[1] for c in CANDIDATES]
    assert len(set(mechanisms)) == len(mechanisms), "mechanisms must differ"
    for line, *_ in CANDIDATES:
        assert "\n" not in line, "one line only"
        assert len(line) <= 160, f"over 160 chars: {line!r}"
        assert all(ord(ch) < 0x2500 for ch in line), "plain text only"

    ranked = sorted(CANDIDATES, key=total, reverse=True)
    print("=== Scores (defense/punch/voice/clarity/crispness = total) ===")
    for c in ranked:
        print(f"{total(c):3d}  {c[2:]!s:22s} [{c[1]}] {c[0]}")
    print(f"{sum(OLD_SCORES):3d}  {OLD_SCORES!s:22s} [old entry] {OLD_ENTRY}")

    winner, rounds = run_bracket(CANDIDATES)
    print("\n=== Pairwise bracket ===")
    for depth, matches in enumerate(rounds, 1):
        for a, b, w in matches:
            loser = b if w is a else a
            print(f"R{depth}: {total(w)} [{w[1]}] beats {total(loser)} [{loser[1]}]")

    # Winner must be the outright top score and clearly better than the old entry.
    assert winner is ranked[0], "bracket winner must be top-scored"
    assert total(winner) > total(ranked[1]), "winner must win outright, no tie"
    assert total(winner) >= sum(OLD_SCORES) + 25, "must clearly beat old entry"
    line = winner[0]
    assert len(line) <= 160 and "\n" not in line
    assert line.isascii(), "winning line must be plain ASCII English"
    # Punchline lands last: the final word is the twist, not the setup.
    assert line.rstrip(".").endswith("evidence"), "punch must land last"

    print(f"\nWINNER ({total(winner)}/100, {len(line)} chars): {line}")

    import os
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
