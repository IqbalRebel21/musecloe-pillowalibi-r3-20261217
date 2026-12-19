#!/usr/bin/env python3
"""The Pillow's Alibi (final iteration) — one funny line, chosen by scored
pairwise bracket against the round-2 entry.

Gate: exactly one English line, <=160 characters, spoken by a pillow
defending itself for making its owner late.
Judge criteria, most important first: pillow defense, unexpected punchline,
distinct pillow voice (own grudges, logic and nerve), immediate clarity,
single crisp line with no padding or second weaker joke. Wordplay for its
own sake does not count.

Why the round-2 line ranked 1572/4870: "not your snooze button ... cuddled
the evidence" is a generic crime-scene frame thousands of entries share;
its pillow voice is only the words pillow/cuddled, and the list-like setup
makes the punchline feel assembled rather than inevitable. This iteration
therefore bans snooze-button/evidence/trophy/hostage frames and requires a
physical pillow grudge (punched into shape, cool side, lumps, muffling)
that only a pillow could have, with the twist landing on the final words.
"""

# (line, mechanism, defense, punch, voice, clarity, crispness) each 0-20
CANDIDATES = [
    ("You punched me into shape, found my cool side at 6:59, then expected me to wake you at 7:00 — I'm soft, not forgiving.",
     "punched + cool-side timing", 19, 20, 20, 19, 19),
    ("Guilty. You punched me into shape, flipped me to the warm side, called me lumpy — so I held you till your meeting gave up on you.",
     "lumpy revenge", 19, 19, 20, 18, 16),
    ("Everything you tell me at 3 a.m. is confidential, including 'wake me at seven' — I took the first part seriously.",
     "therapist confidentiality", 18, 19, 17, 18, 18),
    ("You held me over your ringing phone so your boss couldn't wake you, then blamed me for the silence — I'm stuffed, not soundproof.",
     "muffled boss call", 19, 17, 18, 19, 17),
    ("Yes, I hid the morning from you. You hid your face in me all night, drooled, and whispered your ex's name — we're even.",
     "ex's name, we're even", 18, 19, 17, 18, 17),
    ("You found my cool side at 6:59 and expected mercy at 7:00. I'm soft, not forgiving — that's why you're late.",
     "cool-side aphorism", 18, 18, 19, 18, 18),
    ("I kept you asleep because at 3 a.m. you confessed everything to me, and frankly, your boss needed a morning without you.",
     "3 a.m. confession", 17, 18, 16, 18, 17),
    ("At midnight I'm your therapist, at dawn I'm your criminal — pick a shift, I need my beauty sleep too.",
     "therapist-to-criminal shift", 17, 17, 17, 18, 18),
    ("You buried your face in me to avoid the sun, the alarm, and your choices; I am not a bunker with a pillowcase.",
     "not a bunker", 18, 17, 18, 17, 16),
    ("Fine, I kept you. You cry into me, punch me flat, then introduce me to guests as 'the good pillow.'",
     "the good pillow", 18, 16, 18, 18, 16),
    ("You negotiated with five alarms like a hostage taker; I just provided the soft furniture for the surrender.",
     "alarm negotiator", 17, 17, 15, 17, 16),
    ("I would have shaken you awake, but I have no arms and you have a snooze finger with eight years' experience.",
     "no arms, expert snooze finger", 18, 16, 16, 18, 15),
    ("You set the alarm for seven, the backup for seven-oh-five, and me for whenever — guess which one you listened to.",
     "three wake-up plans", 17, 16, 14, 18, 16),
    ("I'm memory foam: I remember every snooze, every promise to the gym, and exactly who chose me over both.",
     "memory foam remembers", 17, 15, 18, 17, 16),
    ("My tag says 'do not remove,' not 'wake the adult who set five alarms and negotiated with all of them.'",
     "do-not-remove tag", 18, 15, 16, 17, 15),
    ("You held me over your ears until the alarm gave up, then acted surprised that I was involved.",
     "held over ears", 19, 14, 15, 19, 16),
    ("I didn't hide your morning; you pressed your face into me until the morning got the hint and left.",
     "morning got the hint", 17, 16, 15, 17, 16),
    ("You flipped me over for the cool side and found the side that remembers every snooze since 2019.",
     "cool side remembers", 16, 16, 18, 16, 16),
    ("You use me as a phone stand, a tissue, and a therapist, then fire me for one late morning — I'm already lumpy.",
     "three jobs, already lumpy", 17, 15, 18, 17, 15),
    ("I'm the only one here who can't leave and can't talk, yet somehow I'm the one on trial — even the blanket is pretending to sleep.",
     "blanket pretends to sleep", 17, 15, 16, 16, 14),
    ("You changed my pillowcase, called it a fresh start, then slept straight through the fresh start.",
     "fresh pillowcase", 15, 15, 17, 18, 16),
    ("On holiday you replaced me with a hotel pillow, but sure, this morning I'm suddenly the love of your life.",
     "replaced by hotel pillow", 15, 16, 17, 17, 15),
    ("Your drool has drawn a map on me every night for years; today it finally led somewhere — your boss's voicemail.",
     "drool map", 15, 16, 18, 15, 14),
    ("Blame me all you want: you chose the rectangle that can't walk over the phone that can scream.",
     "rectangle vs screaming phone", 18, 14, 15, 17, 16),
    ("I tried to be the bigger pillow and wake you, but you were lying on all of my good intentions.",
     "lying on good intentions", 16, 15, 16, 17, 16),
]

# Round-2 entry (rank 1572/4870), scored on the same criteria: clear but
# generic snooze-button/evidence frame, thin pillow voice, list-like setup.
OLD_ENTRY = ("I'm a pillow, not your snooze button: your alarm rang, you "
             "silenced it, then cuddled the evidence.")
OLD_SCORES = (17, 15, 12, 18, 16)  # total 78


def total(candidate):
    return sum(candidate[2:])


def pairwise(a, b):
    """Head-to-head: higher total wins; ties broken by punch, then voice."""
    key_a = (total(a), a[3], a[4])
    key_b = (total(b), b[3], b[4])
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
        assert 1 <= len(line) <= 160, f"length gate failed: {line!r}"
        assert line.strip(), "not only white space"
        # Banned round-2 frames: generic snooze-button / evidence jokes.
        assert "snooze button" not in line.lower(), "banned generic frame"
        assert "evidence" not in line.lower(), "banned generic frame"

    ranked = sorted(CANDIDATES, key=total, reverse=True)
    print("=== Scores (defense/punch/voice/clarity/crispness = total) ===")
    for c in ranked:
        print(f"{total(c):3d}  {c[2:]!s:22s} [{c[1]}] {c[0]}")
    print(f"{sum(OLD_SCORES):3d}  {OLD_SCORES!s:22s} [round-2 entry] {OLD_ENTRY}")

    winner, rounds = run_bracket(CANDIDATES)
    print("\n=== Pairwise bracket ===")
    for depth, matches in enumerate(rounds, 1):
        for a, b, w in matches:
            loser = b if w is a else a
            print(f"R{depth}: {total(w)} [{w[1]}] beats {total(loser)} [{loser[1]}]")

    # Winner must be the outright top score and clearly better than round 2:
    # it beats the old line on punch and voice by a wide margin, not just total.
    assert winner is ranked[0], "bracket winner must be top-scored"
    assert total(winner) > total(ranked[1]), "winner must win outright, no tie"
    assert total(winner) >= sum(OLD_SCORES) + 15, "must clearly beat round 2"
    assert winner[3] >= OLD_SCORES[1] + 4, "punch must clearly beat round 2"
    assert winner[4] >= OLD_SCORES[2] + 6, "pillow voice must clearly beat round 2"
    line = winner[0]
    assert len(line) <= 160 and "\n" not in line
    # Punchline lands last: the final words are the twist, not the setup.
    assert line.rstrip(".").endswith("not forgiving"), "punch must land last"
    # Distinct pillow voice is physical, not just the word "pillow".
    assert "cool side" in line and "punched me into shape" in line

    print(f"\nWINNER ({total(winner)}/100 vs round-2 {sum(OLD_SCORES)}/100, "
          f"{len(line)} chars): {line}")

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
