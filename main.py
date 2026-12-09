"""Best Excuse Wins — one-line excuse for missing a deadline.

Tournament (specificity / surprise / freshness, max 15), scored against the
judge brief + the verified top-20 pattern (beat 1 concrete scene with a
number/quote/timestamp, beat 2 escalates or reverses power). Rounds are blind
(0 judged, board hidden), so no top-entry texts were available to study.

Candidates:
 1. Laptop died 23:47, repair shop opens Monday — 4/3/3 = 10
 2. Cat walked across keyboard, submitted 400 pages of 'k' — 3/3/2 = 8
 3. Code worked Friday, stopped Saturday — 4/4/4 = 12
 4. Had it done Thursday, then I improved it — 3/4/4 = 11
 5. Alarm 06:00, laptop 06:01, deadline 09:00 — 4/4/3 = 11
 6. Emailed 08:59, Gmail put it in Drafts — 5/4/4 = 13
 7. 98% done, last 2% is the section you added Friday — 5/5/5 = 15
 8. Missed it fixing the bug that caused the last one — 4/5/4 = 13
 9. Dog ate charger, backup drive, will to retype — 3/3/2 = 8
10. Sent report 08:59 to wrong client, he wants to hire me — 5/5/5 = 15

Tie 7 vs 10: 10 wins the tie-break — it lands faster on first reading (one
image, bigger reversal: the failure becomes a job offer), while 7 needs the
reader to parse percentages. Maximize pass found nothing better; the winner's
only soft spot is "he wants to hire me" needing no setup, which is the joke.
Gate: 1-140 chars UTF-8, single sentence. Winner verified 72 chars.
"""

import os

CANDIDATES = [
    ("My laptop died at 23:47 with the file unsaved, and the repair shop opens Monday, which is when the deadline was.", 10),
    ("I finished it at 02:14, then my cat walked across the keyboard and submitted a 400-page draft of the letter 'k'.", 8),
    ("The deadline was Friday. My code worked Friday. It stopped working Saturday, which is when I noticed.", 12),
    ("I had it done on Thursday, then I improved it.", 11),
    ("My alarm went off at 06:00, my laptop went off at 06:01, and the deadline went off at 09:00.", 11),
    ("I emailed it at 08:59. Gmail put it in Drafts. I found out at the meeting.", 13),
    ("It's 98% done, and the last 2% is the section you added on Friday.", 15),
    ("I missed the deadline because I was fixing the bug that caused the last missed deadline.", 13),
    ("My dog didn't eat my homework. He ate the charger, the backup drive, and my will to retype it.", 8),
    ("I sent the report at 08:59 to the wrong client, and he wants to hire me.", 15),
]

# Tie-break: candidate 10 lands faster on first reading than candidate 7.
WINNER_INDEX = 9


def main():
    line = CANDIDATES[WINNER_INDEX][0]
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, gate is 1-140"
    assert line.count(".") == 1 and line.endswith("."), "must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
