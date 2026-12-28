---
name: theory/models_computation/L16223_two_block_heights_through_depth_86/_proof
desc: |
  Why the four-list search includes every admissible
  height, why it counts once, and how the cutoffs work.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16223_two_block_heights_through_depth_86/_proof

[[theory/models_computation/L16223_two_block_heights_through_depth_86/_index|..]]

***

Use [[theory/models_computation/L16223_two_block_heights_through_depth_86/_index|L16223]].
Iterating the recurrence gives
$$
          h\equiv-\sum_{i=0}^{k-1}8^i9^{-i-1}s_i\pmod{8^k}.
$$
Every partial congruence follows by reduction. Each step
has at most one legal digit, so different words give
different residues. The least possible positive height
for a nonempty word is seven. Through depth 16 enumerate
all words directly, interpreting residue zero as $8^k$.

## Truncating the sums

For a cutoff $2^b<8^k$, use the nonnegative representatives
of the weights in the display. Split the indices modulo four.
For each group form the list of all subset sums, retaining
the exact sum and its quotient on division by $2^b$.
Let $Q=2^{3k-b}$. If the final residue is below $2^b$ the
four quotients sum to $0,-1,-2$ or $-3$ modulo $Q$, since
the carry across the cutoff belongs to $\{0,1,2,3\}$.

Use the positive quotients of the first two lists and
the negated quotients of the last two, all modulo $Q$.
For each interval $[u,u+w)$ partitioning $[0,Q)$, take
the first pair sums there and the second pair sums in
$[u,u+w+3)$ cyclically. Keep a pair of pairs when the
second sum exceeds the first by zero through three in
these lifted intervals. The first sum picks a unique interval.
Since $Q>3$, a second sum can meet the test in at most
one lift. In each pair search, sort the second list,
repeat with offsets $Q$ and $2Q$, and scan in increasing
order of the required lower bound. Using $u+Q$ for the
lift of $u$ covers both ends. The tuple determines the
word. Reconstruct its exact residue, drop zero and any
residue outside the cutoff, and test the steps directly.

## Coverage

The triples (first depth $k$, cutoff exponent $b$, last
depth $l$) used by the checker are
$$
 \begin{gathered}
  (16,44,20),(20,56,26),(26,68,33),(33,84,40),\\
  (40,98,48),(48,114,55),(55,130,62),\\
  (62,146,73),(72,172,86).
 \end{gathered}
$$
Run all retained heights through depth $l$ or the first
failure. We have $4^l\le2^b$ and test the endpoint
separately in case of equality. A nonempty search gives
the global minimum. The last search supplies the minima
at 72 and 73, where the preceding search is empty.

All subset sums are below $72\cdot 8^{72}$. A tested
$h+1$ grows by at most $9/8$ per step through step 87.
Both fit in 256 bits. The pair lists have at most $2^{36}$
pairs per side. For $h<2^{172}$ the first 57 digits fix
$h$ modulo $2^{171}$, giving at most $2^{58}$ positive
survivors at depths at least 57. At smaller first depths
the distinct residue classes at that depth already bound
the count by $2^{56}$. Thus the counts fit in 64 bits.

## Final rows

Below $2^{146}$ the 4,192,895 positive survivors of 62
steps give six at 71 and none at 72. The endpoint fails
after 48 steps. Below $2^{172}$ the 268,446,094 positive
survivors of 72 steps give four at 85 and one at 86.
The endpoint reaches $2\cdot9^{57}$ after 57 steps and
fails. The only survivor at 86 has the value in the
statement and fails next. Hence $M_{87}>4^{86}$.
