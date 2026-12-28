---
name: theory/models_computation/L15204_no_p1_certificate_of_any_size/evidence
desc: |
  Exact checks of the landings and forced pairs, an exhaustive
  refutation of every automaton with at most five states at small
  thresholds, exact decisions of the three clauses for many automata,
  and the construction of the strict order.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15204_no_p1_certificate_of_any_size/evidence

[[theory/models_computation/L15204_no_p1_certificate_of_any_size/_index|..]]

[[theory/models_computation/L15204_no_p1_certificate_of_any_size/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L15204_no_p1_certificate_of_any_size/evidence/main.py
```

The full run takes about half a minute of processor time, most of it for
the automata with five states. The option `--quick` leaves these out,
shortens the ranges and takes a few seconds. The program uses the
standard library and the repository checker. All arithmetic is on Python
integers, and the random samples have fixed seeds.

**What is checked.** The section numbers are those of the
[proof](../_proof.md).

- Section 2: for every $y\le25$ prime to 3 the start $x$ of Lemma 2 is
  built with the parameters of the proof. The path, the sizes and both
  kinds of forced pairs for the chain $y,x$ are confirmed by iterating
  $T$.
- Part (i) for at most five states at the thresholds 1, 2 and 3, and for
  at most four states at the thresholds 4 and 5. A search over all
  complete automata assigns a transition when a word needs it. It finds
  none that gives the forced verdicts on a finite list of orbit pairs and
  refuses the pairs $(v,v)$ with $v<64$, where each word is also read
  with one more zero column. A
  certificate at one threshold is one at every larger threshold, so the
  largest threshold covers the others. This search does not use the
  chain of the proof. As a control, the same search returns an automaton
  with three states for the integer part of $n/2$, and the exact test
  below confirms that it is a certificate.
- The two verdicts on $(8,2)$ and $(512,227)$ refute every automaton with
  two states, and some automaton with three states gives both.
- The clauses (a), (b) and (c) are decided exactly for a given automaton,
  map and threshold, by a search in the product automaton. It covers all
  positive integers. Each failure comes with integers that are put back
  into the clause. For $T$, random automata in bases 2, 3 and 10 and six
  named relations fail. For $3x-1$ and $5x+1$ random automata in base 2
  fail. Two maps with a certificate are the positive controls: $n/2$ with
  $n+2$ at threshold 1, and the integer part of $n/2$ at threshold 2.
- Sections 4 and 5: the subset construction of Lemma 4 is carried out.
  For a certificate that is not transitive it gives the comparison of
  lengths, whose reverse is again a certificate. For random automata in
  base 2 it agrees with the rows computed directly.
- Section 7: the images that leave $[1,B]$ are prime to 3 for $B\le3000$.
  The absorbing property (1) is tested for the map with $n/2$ and $n+2$,
  which has a synchronous strict order.

**What is not checked.** Automata with six or more states, and larger
thresholds, are covered by the proof only. The chain of the proof is
built for two members, since a third member is too large. Part (iv)
concerns a relation that does not exist for $T$, so its argument is not
tested beyond the two facts named. Parts (ii) and (iv) rest on the claims
they cite.
