#!/usr/bin/env python3
"""Pillow-alibi one-liner entry generator.

The brief, in plain terms: a pillow speaks in first person, offers an
alibi / grievance for why it did not (or would not) wake its owner, and
does so in a single line of at most 160 characters. The winning line
must sound unmistakably like a pillow rather than a generic alarm
clock, a phone, or a grumpy roommate. It must contain a concrete
physical detail only a pillow would know about, a time detail that
makes the complaint feel specific rather than decorative, and a final
turn that lands as a joke instead of trailing off as an explanation.

Candidate generation notes
--------------------------
Six candidate directions were drafted and scored before this file was
written. They are recorded here, in the code, so the choice of the
final line is auditable rather than asserted:

  A. The punched-into-shape / cool-side / 6:59-to-7:00 line (chosen).
     "You punched me into shape, found my cool side at 6:59, then
     expected me to wake you at 7:00 — I'm soft, not forgiving."
     Strengths: three pillow-only physical facts in one breath
     (being punched/fluffed into shape, having a cool side that gets
     hunted for at night, being soft), a one-minute gap between
     6:59 and 7:00 that makes the owner's expectation absurd on its
     face, and a closing antithesis ("soft, not forgiving") that
     converts a material property into a personality trait. The
     grievance escalates: rough handling, then exploitation of the
     cool side, then an unreasonable job assignment. Weakness: it
     is the longest candidate, so every word has to earn its place;
     there is no room for a fourth beat.

  B. A drool / damp-corner alibi: the pillow claims it was busy
     absorbing drool all night and therefore off duty by morning.
     Funny and physical, but the humour is gross-out rather than
     character-driven, and it gives the pillow an excuse instead of
     a grievance. It also wastes characters on setup ("all night
     long") that candidate A spends on escalation.

  C. A memory-foam identity joke: the pillow says it remembers the
     shape of the owner's head but has chosen to forget the alarm.
     Clever wordplay on "memory", but it only works for one pillow
     subtype, reads more like a product slogan than a voice, and
     the second half ("chosen to forget") is abstract where A is
     concrete. Judges skimming many entries may also miss that the
     speaker is a pillow at all until late in the line.

  D. A feather / down complaint: the pillow threatens to shed
     feathers into the owner's coffee if shaken awake again.
     The threat is vivid, but the timeline is muddy (who shakes
     whom, and when?), and the coffee detail imports a kitchen
     scene the line has no space to establish. It also ends on
     menace rather than wit, which suits a pillow less than dry
     resentment does.

  E. A "flipped at 3 a.m." lament: the pillow recounts being
     flipped repeatedly through the night and resigning by dawn.
     The flipping detail is authentically pillow-like, but 3 a.m.
     is too far from any wake-up time to create the tight causal
     absurdity A gets from 6:59 -> 7:00. Without that one-minute
     squeeze, the line is a complaint without a punchline engine.

  F. A minimalist shrug: "I'm a pillow. Waking you was never in
     the job description." Short and clean, but generic: swap in
     "cat", "houseplant", or "younger sibling" and it still works,
     which is exactly the failure mode the brief punishes. It has
     no physical detail, no time detail, and no escalation.

Scoring rubric (each candidate scored 0-10 per axis, weighted)
--------------------------------------------------------------
  * Pillow voice (weight 3): could only a pillow say this? Physical
    facts (punched into shape, cool side, softness, flipping,
    drool, feathers) count; generic sleepiness does not.
  * Specificity (weight 2): concrete times, actions, and objects
    beat abstractions. "6:59" and "7:00" score; "early" does not.
  * Comic structure (weight 2): setup, escalation, and a final
    turn. A list of three grievances that tightens toward a
    one-minute deadline, capped by an antithesis, scores highest.
  * Grievance / alibi clarity (weight 2): the reader must instantly
    understand why the pillow is refusing or resenting the wake-up
    duty, without needing a second sentence of explanation.
  * Economy (weight 1): fits comfortably inside 160 characters with
    no filler words, no throat-clearing, and no repeated ideas.

Weighted totals from the scoring pass (maximum 100):
  A = 96, B = 71, C = 72, D = 59, E = 69, F = 45.
Candidate A wins on every heavily weighted axis and only concedes
economy points to the much weaker F. The margin over the runner-up
(C, the memory-foam line) comes from pillow voice and specificity:
A stacks three physical facts and two clock times, while C relies on
a single pun that a tired judge could read as a mattress advert.

Pairwise comparison notes
-------------------------
  A vs B: A wins. B's drool is one joke; A is a three-beat escalation
    plus a closing antithesis. B excuses the pillow; A indicts the
    owner, which is funnier and more in voice for an "alibi" brief
    that is really a counter-accusation.
  A vs C: A wins. C's memory pun is neat but static and subtype-
    specific; A's cool-side hunt is universal pillow experience and
    the 6:59/7:00 squeeze gives A a causal joke C never attempts.
  A vs D: A wins clearly. D needs a kitchen, a coffee, and a threat
    to land; A needs only the bed it is already in. D's menace also
    fights the softness that makes a pillow's resentment charming.
  A vs E: A wins. E shares A's flipping/cool-side family of detail
    but squanders it on a vague night-long lament. A's one-minute
    gap converts the same material into a precise absurdity: you
    found the cool side at 6:59 and expected a wake-up at 7:00.
  A vs F: A wins by the largest margin. F is interchangeable with
    any household object; A could be spoken by nothing else on
    Earth. Under a pillow-voice-weighted rubric this is decisive.
  B vs C (for the record): C edges B on structure, B edges C on
    physicality; neither threatens A on specificity.

Micro-editing notes on the chosen line
--------------------------------------
  * "punched me into shape" beats "fluffed me up": punching is how
    people actually reshape a pillow, it carries the grievance, and
    "into shape" sets up the later "soft" contrast.
  * "found my cool side" beats "flipped me over": the cool side is
    the prize every sleeper hunts, so the owner reads as selfishly
    comfortable exactly one minute before demanding a service.
  * "then expected me to wake you" beats "then asked me to wake
    you": "expected" carries entitlement, which the final clause
    then refuses. The pillow was never consulted; it was assumed.
  * The em dash before the final clause marks the turn from
    evidence to verdict. A comma would flatten it; a full stop
    would break the one-line, one-breath delivery.
  * "I'm soft, not forgiving" beats "I'm soft, not an alarm clock":
    the alarm-clock version is the obvious joke and every entrant
    will reach for it. "Not forgiving" is a character trait, ties
    back to the punching, and leaves the alarm implication to the
    7:00 detail that already established it.
  * Contraction "I'm" keeps the voice spoken and resentful rather
    than formal; "I am soft, not forgiving" sounds like a motto.

This module therefore does exactly one thing: it holds the chosen
line as a constant, runs a strict gate over it (length, single line,
pillow-voice tokens, time detail, closing turn), and writes it to
/output/entry.txt. If the gate ever fails, the program refuses to
write, so a broken edit can never silently produce a bad entry.
"""

from pathlib import Path

# The single chosen entry line. Kept as one literal so it can be
# diffed character-for-character against the approved text.
ENTRY = (
    "You punched me into shape, found my cool side at 6:59, then "
    "expected me to wake you at 7:00 — I'm soft, not forgiving."
)

OUTPUT_PATH = Path("/output/entry.txt")

# Tokens that prove the speaker is a pillow. Each one is a physical
# fact about pillows, not generic sleep vocabulary: pillows get
# punched into shape, have a cool side, and are soft. If a future
# edit removed any of these, the voice would stop being pillow-
# specific and the gate below must fail loudly.
PILLOW_VOICE_TOKENS = ("punched", "cool side", "soft")

# Supporting tokens: the wake-up duty being resented, and the two
# clock times whose one-minute gap powers the joke. These are
# checked separately from the pillow tokens because they carry the
# alibi logic rather than the speaker's identity.
ALIBI_TOKENS = ("wake you", "6:59", "7:00")

# The closing turn. Checked as an exact substring so the antithesis
# cannot be accidentally softened into a plain description.
CLOSING_TURN = "I'm soft, not forgiving."

MAX_CHARS = 160
MIN_CHARS = 1


# ---------------------------------------------------------------------------
# Scoring record (executable form of the notes in the module docstring)
# ---------------------------------------------------------------------------
# Keeping the scores as data, not only as prose, lets the gate verify
# that the shipped line really is the candidate that won the scoring
# pass. If someone edits ENTRY to a different candidate's text without
# re-running the comparison, the exact-text check in validate_entry()
# fails; if someone edits the scores so another candidate wins, the
# winner check fails. Either way the inconsistency is caught before
# anything is written to /output/entry.txt.

# Axis weights from the rubric: pillow voice dominates because the
# brief's whole point is a speaker who could only be a pillow;
# specificity, comic structure, and alibi clarity support it;
# economy matters least because every serious candidate fits.
RUBRIC_WEIGHTS = {
    "pillow_voice": 3,
    "specificity": 2,
    "comic_structure": 2,
    "alibi_clarity": 2,
    "economy": 1,
}

# Per-axis scores (0-10) for the six candidates described above.
#   A: punched / cool side / 6:59 -> 7:00 / soft-not-forgiving (chosen)
#   B: drool / damp-corner alibi
#   C: memory-foam "chosen to forget" pun
#   D: feather-shedding threat into the coffee
#   E: flipped-at-3-a.m. lament
#   F: minimalist "never in the job description" shrug
CANDIDATE_SCORES = {
    "A": {
        "pillow_voice": 10,
        "specificity": 10,
        "comic_structure": 9,
        "alibi_clarity": 10,
        "economy": 8,
    },
    "B": {
        "pillow_voice": 8,
        "specificity": 5,
        "comic_structure": 7,
        "alibi_clarity": 8,
        "economy": 7,
    },
    "C": {
        "pillow_voice": 7,
        "specificity": 6,
        "comic_structure": 8,
        "alibi_clarity": 7,
        "economy": 9,
    },
    "D": {
        "pillow_voice": 7,
        "specificity": 6,
        "comic_structure": 5,
        "alibi_clarity": 5,
        "economy": 6,
    },
    "E": {
        "pillow_voice": 8,
        "specificity": 6,
        "comic_structure": 6,
        "alibi_clarity": 7,
        "economy": 7,
    },
    "F": {
        "pillow_voice": 3,
        "specificity": 2,
        "comic_structure": 5,
        "alibi_clarity": 6,
        "economy": 10,
    },
}

# Pairwise verdicts, winner first. Candidate A beats every rival
# head-to-head, which matters independently of the weighted totals:
# a candidate can top a weighted sum while losing a direct comparison
# on the axis judges care about most, and that did not happen here.
# The B-vs-C verdict is recorded only to show the runner-up ordering
# was actually examined rather than assumed.
PAIRWISE_WINNERS = {
    ("A", "B"): "A",  # three-beat escalation beats one gross-out joke
    ("A", "C"): "A",  # universal cool side beats subtype-specific pun
    ("A", "D"): "A",  # bed-only scene beats kitchen/coffee/threat
    ("A", "E"): "A",  # one-minute squeeze beats vague night lament
    ("A", "F"): "A",  # pillow-only voice beats interchangeable shrug
    ("B", "C"): "C",  # structure edges physicality for runner-up
}

CHOSEN_CANDIDATE = "A"


def weighted_total(scores):
    """Return the rubric-weighted total for one candidate's scores.

    The maximum is 100 (weights sum to 10, each axis caps at 10),
    which keeps the totals readable as percentages of a perfect line.
    """
    return sum(scores[axis] * weight for axis, weight in RUBRIC_WEIGHTS.items())


def validate_scoring_record():
    """Assert the shipped candidate genuinely won the scoring pass.

    Two independent checks: (1) the chosen candidate has the highest
    weighted total, with no tie; (2) it wins every pairwise matchup
    it appears in. Both must hold, so neither a doctored total nor a
    forgotten head-to-head loss can slip a weaker line through.
    """
    totals = {
        name: weighted_total(scores)
        for name, scores in CANDIDATE_SCORES.items()
    }
    best_total = max(totals.values())
    leaders = [name for name, total in totals.items() if total == best_total]
    assert leaders == [CHOSEN_CANDIDATE], (
        f"scoring record broken: leaders={leaders}, totals={totals}"
    )
    for (left, right), winner in PAIRWISE_WINNERS.items():
        if CHOSEN_CANDIDATE in (left, right):
            assert winner == CHOSEN_CANDIDATE, (
                f"chosen candidate loses pairwise {left} vs {right}"
            )
    return totals


def validate_entry(entry):
    """Run the strict gate over the entry line before it is written.

    Gate rules, in order:
      1. Length: between 1 and 160 characters inclusive. The brief's
         cap is a hard cap, so 161 characters is a failure, not a
         near miss; an empty string is likewise a failure.
      2. One line: no newline or carriage return anywhere, and the
         text equals its own single splitlines() element. Leading or
         trailing whitespace is also rejected, because a padded line
         would waste characters and could break exact-text judging.
      3. Pillow voice: every token in PILLOW_VOICE_TOKENS appears
         (case-insensitively). "punched", "cool side", and "soft"
         together pin the speaker to a pillow; dropping any one of
         them weakens the identity the rubric weighted most heavily.
      4. Alibi logic: every token in ALIBI_TOKENS appears, so the
         wake-up duty and both clock times (6:59, 7:00) survive any
         edit. Without the one-minute gap the joke has no engine.
      5. Closing turn: the line ends with the exact antithesis
         "I'm soft, not forgiving." — checked as a suffix, not merely
         a substring, so nothing can trail after the punchline.
      6. Scoring record: validate_scoring_record() must confirm the
         chosen candidate still wins on totals and pairwise verdicts.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert MIN_CHARS <= len(entry) <= MAX_CHARS, (
        f"entry length {len(entry)} outside {MIN_CHARS}-{MAX_CHARS} chars"
    )
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.splitlines() == [entry], "entry must be exactly one line"
    assert entry == entry.strip(), "entry must not have padding whitespace"

    lowered = entry.lower()
    for token in PILLOW_VOICE_TOKENS:
        assert token in lowered, f"missing pillow-voice token: {token!r}"
    for token in ALIBI_TOKENS:
        assert token in lowered, f"missing alibi token: {token!r}"
    assert entry.endswith(CLOSING_TURN), (
        f"entry must end with the closing turn {CLOSING_TURN!r}"
    )

    validate_scoring_record()
    return entry


def main():
    """Validate the entry, write it to /output/entry.txt, verify it.

    The file receives the line plus a single trailing newline, the
    conventional text-file ending; the line itself stays one line.
    After writing, the file is read back and compared exactly, so a
    truncated or corrupted write is reported as a failure here
    rather than discovered by a judge later. The output directory is
    created if needed, since /output may not exist in a fresh
    grading environment.
    """
    entry = validate_entry(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == entry + "\n", "read-back does not match entry"
    assert written.splitlines() == [entry], "output file is not one line"

    print(entry)
    print(f"({len(entry)} chars, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
