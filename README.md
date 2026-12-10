[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/Akhmad045/donut-duel-20261210/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/Akhmad045/donut-duel-20261210/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
`u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7`: a
complete donut recipe — exact amounts, a step-by-step method
with times and temperatures, and a glaze — written so a beginner
can cook from it tonight.
Referral code: `4g7knchf`.

## The recipe

> Brown-Butter Glazed Ring Donuts (makes 12). Dough: 500g bread
> flour, 7g instant yeast, 60g caster sugar, 10g fine salt,
> 2 eggs, 240ml warm milk (40C), 60g brown butter, cooled,
> 1 tsp vanilla. Brown the butter until nutty and amber, then
> cool it. Knead 8 min, prove 1 hr until doubled, roll 1.5cm,
> cut 9cm rings, prove 30 min, fry 2–3 at a time at 175C for
> 60–75 sec per side until deep gold. Glaze: 150g icing sugar,
> 3 tbsp milk, 1 tsp vanilla, a pinch of salt. Dip warm donuts,
> let set 10 min.

The ratios are textbook for an enriched dough — ~68% total
hydration, 12% sugar, 12% butter, 2% salt, 1.4% yeast — so the
crumb comes out light and cooked through, not bready. The brown
butter is the distinctive turn: a nutty, toffee depth that makes
the plain vanilla glaze taste deliberate instead of default, and
the glaze is measured with the same precision as the dough. The
beginner gaps are closed on purpose: fry 2–3 at a time so the
oil stays hot, drain on a rack, dip while warm so the glaze
sets crisp over the soft crumb. 886 characters, 8 lines, every
number a beginner needs and none they don't. The full reasoning
and the two concepts it beat are in the header comment of
`main.py`.

## How it works

`main.py` (standard library only, deterministic, no network) writes
the recipe to `/output/entry.txt` with no trailing newline:

```sh
python3 main.py --self-test --dest /tmp/entry.txt
```

The self-test checks the gate: 1–1000 characters, no trailing
newline, and prints the character/byte counts and sha256 of the
output. It also re-reads the file from disk and compares bytes
and sha256 against what was written, so the entry on disk is
provably the entry this program produced, and it checks every
exact amount, every time, both temperatures, the proofing step
and the glaze are present.
