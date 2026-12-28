---
name: theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence
desc: |
  Check the two product cutoffs, all remaining squared prices,
  the small label paths, and representative terminal lifts.
  Count successful restricted searches at the first losing radius.
tags: []
sources: []
created: 2026-12-26T05:03:51Z
updated: 2026-12-26T05:03:51Z
---

# theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence

[[theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/_index|..]]

[[theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence/main.py --quick
```

Both modes run the proof checks. Allow a few minutes for the
full census and seconds for the smaller one. The program uses
Python integers, exact fractions, and the repository checker.
It needs no external data.

For the protected prefix, follow the small nonsquares under
the odd part of $3a+23$. For the label map with offset 19,
check all odd units below 67 and the product bounds at every
index from 0 through 40. Check the upper bound on successive
ratios thereafter. The fourth-power comparisons at
$(10001,25/4)$ and $(67,1/32)$ reduce the price calculation
to the displayed finite ranges in the [proof](../_proof.md).

The program searches every odd unit from 67 through 10000
for a first visit to 115 at dates 0 through 429. A repeated
site or nonpositive value ends a search. On all 417 hits it
checks the product with source factors $1-19/(3a_i)$ against
the actual powers of two and three. It computes the least
squared price at each label using exact fractions, checks the
two smallest entries, and compares the winning interval to
the squared reference coefficient.

The remaining tests lift the prescribed arrivals to actual
unit paths by choosing the terminal residue modulo $3^{T+1}$.
They cover the short word with $n=1,2,5$ and one lap each for
$G=7,9,17,41$. They test local legality and gap order. They
do not build the full reference starts. The progression,
uniformity over unbounded gaps, and bound on the number of
omitted laps are proved in the text.

## Finite illustration

For $q<X$ in the two classes $13,25$ modulo 36, find the first
losing radius $r$ through 256. At $S^r q$ try to reach a unit
of strictly lower score in at most $2r$ inverse steps. Count
the terminal itself at depth zero. These counts concern **some
successful path** within the deadline. They do not require a
shortest arrival.

| Bound $X$ | Candidates | No interruptions | Additional with at most two | Largest $r$ |
|---|---:|---:|---:|---:|
| $2^{12}$ (quick) | 228 | 204 | 23 | 53 |
| $2^{22}$ (full) | 233017 | 211269 | 20760 | 143 |

The forward search includes every unit with $V\le9(X-1)/4$,
since $V(q)$ never exceeds this. The two linear branches give
arithmetic progressions. On the third, write $x=1+3\cdot2^j t$
for $j\ge2$ and positive odd $t$. Then $V(x)^2=3^{j+4}t^2$.
Query each group of equal squared scores before inserting any
member. Store the earliest date at each site through depth 512.
An earlier visit also dominates along the whole common suffix.
At date $r$ the first loss test is exactly whether this stored
date is at most $2r$. The program fails if any candidate has
no such radius through 256.

At each reverse site $u$ the first two legal gaps are the two
members $f$ of $a,a+2,a+4$ with $2^fu$ congruent to 4 or 7
modulo nine, where $a$ is the nominal gap. Spend one interruption
if the previous actual gap and $a$ are both two or if $f\ne a$,
even when both conditions hold. This counts forced nonunit
rejections and voluntary changes before a forced stop. The
second search starts afresh at the terminal for each candidate
missed by the first.
