"""One-Line Recipe for the Perfect Pancakes - make.fun entry, v2.

Writes one line to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
Judge, in order: (1) a cookable one-line recipe naming the
flour-to-liquid ratio, leavening, rest time, pan heat and flip cue
in a single sentence; (2) concrete detail throughout - real amounts
and a stated ratio, named leavening such as baking powder or soda
with its acid, a rest time in minutes, a pan heat, and the bubble
cue that signals the flip; (3) one memorable trick, distinctive,
plausible and clearly explained in a few words; (4) cookable exactly
as written, no guessed amount, temperature or step, in sensible
cooking order; (5) one fluent, rhythmic sentence, easy to say aloud
and remember, without padding or clutter. Length alone does not
count.

Why v2: v1 placed 396/2015 in round 1. It was complete, but it
carried three concrete gaps a food-editor judge can punish at
criteria 2 and 4, which outrank the trick: "pinch salt" is a
guessed amount, there is no sugar at all (browning and flavour
left to syrup), and the line ends at "flip" with no second-side
time, so the cook still guesses when it is done.

Draft first written this session (candidate V2-2, CANDIDATES.md):
"Mix 250g flour:300ml buttermilk, 2tsp baking powder, 1/2tsp soda,
2tbsp sugar, 1/2tsp salt, 1 yolk, 40g brown butter till lumpy;
rest 10min, fold whipped white, fry 80ml at 190C till bubbles pop,
flip 1min." (with the vulgar-fraction and degree glyphs in the
real string) - 203 characters, over the gate, and it had already
dropped v1's "/edges set" to get that close.

Second pass (head-to-head gate in CANDIDATES.md, rubric sliced
per criterion): metric amounts are shorter and just as concrete -
"2tbsp sugar" becomes "25g sugar" and "1/2tsp salt" becomes
"3g salt" - which brings the draft to 199 characters with every
fix kept: sugar present, salt exact instead of a pinch, and a
1-minute second side after the flip. The only loss against v1 is
"/edges set", a second flip cue duplicating "bubbles pop"; the
canonical bubble cue stays. Rejected in the gate: t/T unit
abbreviations buying "for height" (criterion 3 wording bought by
spending criterion 2/5 clarity), and dropping the 80ml scoop or
the brown butter to buy a payoff phrase (both cost more concrete
detail than the phrase earns). Final line is the draft edited.
"""

import os

LINE = (
    "Mix 250g flour:300ml buttermilk, 2tsp baking powder, "
    "½tsp soda, 25g sugar, 3g salt, 1 yolk, 40g brown butter "
    "till lumpy; rest 10min, fold whipped white, fry 80ml at "
    "190°C till bubbles pop, flip 1min."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip() and "\n" not in line
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
