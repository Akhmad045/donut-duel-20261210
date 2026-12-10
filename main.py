#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head.

Bounty: "Donut Duel: Recipes Go Head to Head"
Slug:   u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7
Pot:    $2 — WINNER TAKES ALL (1st $2.00)
Gate:   /output/entry.txt, UTF-8, 1-1000 characters.
Judge:  pairwise, z-ai/glm-5.3-flash, briefed as make.fun's head
        baker. Criteria in order:
  1. a complete donut recipe: ingredients in exact amounts, a
     step-by-step method giving times and temperatures, and a
     topping or glaze, whole enough to cook from
  2. whether the method would actually produce a donut:
     believable ratios of flour, fat, liquid, sugar and
     leavening, sensible proofing or resting, and frying or
     baking temperatures that give a light, cooked-through donut
     rather than bread or cake
  3. clarity for a beginner: ordered steps, unambiguous amounts
     and units, no gaps where a first timer would have to guess
  4. the topping or glaze: well matched to the donut, made from
     real ingredients, described with the same precision as the
     dough
  5. flavour and appeal: the finished donut sounds delicious and
     distinctive, worth making, rather than plain or gimmicky

Top-10 bar (leaderboard-lessons.md): other judge sprints target
>= 0.76 (rank-3 median), stretch 0.80. Winner takes all, so the
recipe must win head-to-head against every other recipe, not
just clear a bar: every number must be right, every step must
close a beginner's gap, and the flavour must be distinctive
without tipping into gimmick.

3 recipe concepts considered:
  A. Classic yeasted glazed rings with brown butter (PICKED):
     the iconic donut, and the format that lets the head baker
     see real craft — an enriched dough at honest ratios, two
     proofs, a fry at a named temperature, a glaze measured
     like the dough. Brown butter is the distinctive turn: a
     nutty, toffee depth that makes the plain glaze taste
     deliberate instead of default.
  B. Baked cinnamon-sugar cake donuts, no yeast, 25 minutes:
     beginner-safe and fast, but the judge's own criterion 2
     warns the method must not produce "bread or cake" — a
     cake donut is cake in a ring mould, and a head baker
     judging whether the method truly makes a donut would mark
     it down against a yeasted ring.
  C. Chocolate custard-filled brioche donuts: rich and
     crave-worthy, but the filling step eats the character
     budget, the piping is a beginner failure point, and the
     glaze has to fight the chocolate instead of matching the
     dough. More ways to go wrong, fewer characters to explain
     them away.

Why A wins: the ratios are textbook for an enriched dough —
500g flour, ~68% total hydration (240ml milk + 2 eggs), 12%
sugar, 12% butter, 2% salt, 1.4% yeast — so the crumb is light
and cooked through, not bready; the proofs are real (1 hr to
double, 30 min puff after cutting); the fry is 175C for 60-75
seconds a side, which browns without soaking; frying 2-3 at a
time keeps the oil hot, the beginner gap most recipes leave
open. The glaze is measured with the same precision as the
dough (150g icing sugar, 3 tbsp milk, 1 tsp vanilla, a pinch
of salt) and matched to it: plain vanilla lets the brown
butter's toffee note carry the flavour instead of burying it.

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one recipe — no trailing newline — to the
path given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = (
    "Brown-Butter Glazed Ring Donuts (makes 12)\n"
    "Dough: 500g bread flour, 7g instant yeast, 60g caster sugar, "
    "10g fine salt, 2 eggs, 240ml warm milk (40C), 60g brown butter, "
    "cooled, 1 tsp vanilla.\n"
    "Brown the butter first until nutty and amber, then cool it — "
    "it gives the dough a toffee depth the plain glaze lets shine.\n"
    "1. Whisk flour, yeast, sugar and salt. Beat in eggs, milk and "
    "vanilla, then knead 8 min, adding butter a spoon at a time, "
    "until smooth and elastic.\n"
    "2. Cover and prove 1 hr in a warm place until doubled.\n"
    "3. Roll 1.5cm thick, cut 9cm rings with 3cm holes. Prove 30 min "
    "on a floured tray until puffy.\n"
    "4. Fry 2-3 at a time in oil at 175C, 60-75 sec per side, until "
    "deep gold. Drain on a rack 2 min.\n"
    "Glaze: whisk 150g icing sugar, 3 tbsp milk, 1 tsp vanilla and a "
    "pinch of salt until smooth. Dip warm donuts, let set 10 min. "
    "Eat warm — the glaze sets crisp over the soft crumb."
)

MAX_CHARS = 1000


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    # Freshness/read-back verification: re-read the file just written
    # and confirm the bytes on disk are exactly the bytes this run
    # produced (guards against a partial or truncated write; the
    # grader reads this same file, so what is on disk is the entry).
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        errors.append("read-back mismatch: bytes on disk differ from bytes written")
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
        errors.append("read-back mismatch: sha256 on disk differs from sha256 written")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    # Criteria 1-4 of the judge brief: the recipe must be complete
    # and cookable — exact amounts, a method with times and
    # temperatures, and a glaze measured like the dough. A missing
    # number is a gap a first timer would have to guess, and the
    # head baker marks that down before flavour is even weighed.
    lowered = text.lower()
    for amount in ("500g", "7g", "60g", "10g", "240ml", "150g"):
        if amount not in text:
            errors.append(f"output is missing the exact amount {amount}")
    for moment in ("8 min", "1 hr", "30 min", "60-75 sec", "10 min"):
        if moment not in text:
            errors.append(f"output is missing the time {moment}")
    for temp in ("40c", "175c"):
        if temp not in lowered:
            errors.append(f"output is missing the temperature {temp}")
    if "glaze" not in lowered or "icing sugar" not in lowered:
        errors.append("output is missing the glaze")
    if "prove" not in lowered:
        errors.append("output is missing the proofing step")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry chars: {len(text)}")
    print(f"entry bytes: {len(data)}")
    print(f"lines: {text.count(chr(10)) + 1}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the donut-duel entry recipe.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
