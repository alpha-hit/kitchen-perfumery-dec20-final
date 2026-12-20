"""Kitchen perfumery entry: inspired-by Black Opium recipe (<=1000 chars).

Candidates drafted in-session:
1. Pyramid list (top/heart/base) for a 30 g batch. Clear, but reads like
   every other entry and never says how a beginner actually weighs it.
2. 20 g batch with pre-diluted strong materials. Safer on paper, but the
   dilution maths confuses a first-timer and the grams stop summing visibly.
3. CHOSEN: tare-and-pour 30 g batch. One bottle on the scale, tare between
   additions, grams in pour order, exact 4.5 g concentrate (15%) + 25.5 g
   alcohol = 30.0 g. Most specific, easiest to picture making, and the
   fix-it line gives the beginner a rescue instead of a failed bottle.
Rejected 1 for genericness, 2 for clarity; 3 wins on sensible grams,
safe beginner steps, and plain wording.
"""
import os

ENTRY = """Tare-and-Pour Coffee Vanilla (30 g, ~35 ml)
Black Opium-inspired, public notes only. Set a 50 ml spray bottle on a 0.1 g scale; weigh in, TARE after each:
vanilla absolute 1.2 g, coffee absolute 0.9 g, jasmine absolute 0.5 g, patchouli oil 0.5 g, orange blossom absolute 0.4 g, cedarwood oil 0.4 g, pear accord 0.4 g, pink pepper oil 0.2 g (=4.5 g scent). Add 25.5 g perfumer's alcohol (190-proof): 30.0 g total, 15% eau de parfum.
Thick vanilla/coffee? Warm the closed vial in warm, not hot, water 5 min to pour. Cap, shake 30 sec until clear.
Macerate 3 weeks cool/dark, shaking daily in week 1; sniff a paper strip days 7 and 14, never the bottle mouth. Cloudy? Rest 2 days, coffee-filter it, cure 1 more week.
One fix only: too bitter +0.2 g vanilla; too sweet +0.1 g patchouli; rest 5 days.
Safety: flammable, keep from flame/eyes, label date/ingredients. Patch-test 1 spray inside elbow, wait 24 h, stop if it itches/reddens, never on broken skin. Check supplier skin-safe limits first."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert abs((1.2 + 0.9 + 0.5 + 0.5 + 0.4 + 0.4 + 0.4 + 0.2) - 4.5) < 1e-9
    assert abs(4.5 + 25.5 - 30.0) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
