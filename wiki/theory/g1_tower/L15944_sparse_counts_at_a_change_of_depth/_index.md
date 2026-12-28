---
name: theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth
desc: |
  After three blocks at the preceding depth, approximate
  counts at widely spaced boundaries force a large entry
  even with exceptions and arbitrary interiors.
tags: []
sources: []
id: L15944
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers, binary
  logs, alpha=log 3, a_d=floor(alpha d)-2, M=2^(d-6).
  A depth d block is the departure word 1^d 0^(a_d-d+b)
  with b in {0,1}. Suppose three blocks at depth d-1
  immediately precede N blocks at depth d, d>=7, 1<=N<=M.
  Let B_i be the sum of the first i new bits b, H=log(X_0+2)
  for the first new head X_0. All estimates are uniform as
  d tends to infinity.
  (a) Fix 0<=e<2-alpha. Suppose 0<=rho<=1, 1<=q<=N integral
  and |B_j-rho j|<=ed at all but E positive multiples j of q
  through N. Then H+N+d >>_e N d^2/(d+q(E+1)).
  If H<=KM for fixed K>0 then
  N <<_{K,e} (M/d)(1+q(E+1)/d).
  (b) If 2d divides N and each successive disjoint piece of
  2d bits has d ones then H>=0.04305625 dN-O(N+d).
  One fixed seed following M blocks at each successive depth
  from six has N=O(M/d) in (b) at every large depth, and
  cannot have N=M in (a) with q(E+1)=o(d^2).
  (c) More generally take nonempty S in {0,...,N}, integers
  f_i on S of range F. Assume either gaps in S at least
  three or nondecreasing f_i. Fix u,v>=0 and b>0 with
  u+b<2-alpha, v+b<2(alpha-1). For every l in S let
  e_li=B_(i-l)+f_l-f_i for i in S, i>=l. If min_i e_li>=-ud
  and sum_i 4^e_li<=4^(vd) for every l, then
  H>=bd|S|-F-3N-O_b(|S|+d).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_proof|_proof]]: Shift an equality of weighted heads to the first
differing digit. Divisibility resets the carry.
Three preceding blocks then force a nonzero term.

[[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence/_index|evidence/]]: Realize short parity words and check the three preceding
steps, the shifted sums and the balanced-piece margins.

***

**A fixed seed cannot keep the extra bit counts near a
line throughout a large plateau even when tested only at
sparse boundaries.** For example, one may test every
$\lfloor d^{3/2}\rfloor$ blocks, allow $\lfloor d^{1/3}\rfloor$
exceptions and ignore all arrangements between tests.

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Use binary logarithms and put
$$
 \alpha=\log 3,\qquad a_d=\lfloor\alpha d\rfloor-2,
 \qquad M=M_d=2^{d-6}.
$$
At depth $d$ a bit $b_i$ prescribes the block of departure
parities $1^d0^{a_d-d+b_i}$. A plateau has $M$ such blocks.

Assume **three blocks at depth $d-1$ immediately followed
by $N$ blocks at depth $d$**, where $d\ge7$ and $1\le N\le M$.
Write $X_i$ for the integer after $i$ new blocks, so
$X_0$ starts the first. Put
$$
 H=\log(X_0+2),\qquad B_i=\sum_{0\le j<i} b_j .
$$
The three preceding bits are arbitrary. All estimates
are uniform as $d\to\infty$ for the stated fixed parameters.

**(a) Sparse tests.** Fix $0\le e<2-\alpha$. For some
$0\le\rho\le1$ and integer $1\le q\le N$ suppose
$$
                 |B_j-\rho j|\le ed
$$
at all but $E$ of the positive multiples of $q$ through
$N$. No divisibility of $N$ by $q$ is required. Then
$$
 H+N+d\gg_e\frac{Nd^2}{d+q(E+1)} .
$$
In particular, for fixed $K>0$ and $H\le KM$,
$$
                 N\ll_{K,e}\frac M d
                    \left(1+\frac{q(E+1)}d\right).
$$

**(b) Equal counts.** If $2d$ divides $N$ and each of
the $N/(2d)$ consecutive disjoint pieces has exactly $d$
ones among its $2d$ extra bits, then
$$
              H\ge0.04305625\,dN-O(N+d).
$$
There is no limit on the number of different pieces.

If one fixed seed follows successive plateaus starting at
depth six, every prefix satisfying (b) has length $O(M/d)$
at all large depths. A full plateau satisfying (a) with
$q(E+1)=o(d^2)$ is impossible along any sequence of
depths tending to infinity. No earlier counts are prescribed.

**(c) Selected indices.** Let $S$ be a nonempty subset of
$\{0,\ldots,N\}$. Give its indices integer weights $f_i$
of range $F=\max f_i-\min f_i$. Require either that successive
indices differ by at least three or that the weights are
nondecreasing. Fix
$$
 u,v\ge0,\qquad b>0,\qquad u+b<2-\alpha,\qquad
 v+b<\gamma=2(\alpha-1).
$$
For each $l\in S$ use only $i\in S$ with $i\ge l$. Assume
$$
 e_{li}=B_{i-l}+f_l-f_i,\qquad
 \min_i e_{li}\ge-ud,\qquad
 \sum_i 4^{e_{li}}\le4^{vd}.
$$
Then
$$
            H\ge bd|S|-F-3N-O_b(|S|+d).
$$
The threshold on $d$ may depend on all three fixed
parameters. The second condition on the row permits some
large entries if their squares fit the sum.

## What it does not give

The test uses the change of depth. It gives no such bound
for an isolated word with an arbitrary starting value.
It leaves unrestricted plateaus open. The
[[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_proof|proof, Section 5]]
shows why a formal word with quadratic cumulative counts
limits the size of a set satisfying (c). There is no
assertion that a small integer realizes that word.

## What was on file and what is new

[[theory/g1_tower/L14347_entry_height_for_equal_weight_pieces/_index|L14347]]
controls equal counts at one depth when the number of
different pieces is at most $\lfloor d/4\rfloor$.
It does not require the three preceding blocks.
Here those blocks allow arbitrary interiors and give a
bound proportional to $d$ times the prefix length in (b).
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507]]
uses exact linear relations on successive translates.
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]]
gives a rank estimate on unrestricted words. Our argument
tests counts only at differences of selected indices and
permits nonzero intermediate carries.

**The search behind "new".** The comparison covered
the ledger and nearby arguments on equal counts, plateau
discrepancy, linear relations and ranks at fixed depth.
No external priority claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. Astra working
notes supplied the three preceding steps, the carry
identity and the thinning argument for exceptional counts.
A separate GPT-6 Astra reader independent of the source
writers and the card author checked the argument for
spaced indices and the equal-count estimate with coefficient
$0.0132$. The GPT-6 card author reconstructed the proof, treated
neighboring indices with nondecreasing weights, retained
the entry height in (a) and derived the coefficient in (b).
The source reading does not cover these extensions. No
verification record or formal proof is claimed.

**Dependency roles.** The block identity, concentration
estimate and divisibility argument are proved here. The
other claims are comparisons only.

## How to verify

In the
[[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_proof|proof]]
check the integrality up to the first differing index, then
the two possible neighboring terms in the three steps back.
The [[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence/_index|finite checks]]
test these identities and the numerical margins.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence/main.py
~~~

## Roadmap

Can one replace the single choice of weights in (c) by
several choices that together control a full plateau?
