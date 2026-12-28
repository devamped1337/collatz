---
name: theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset
desc: |
  For the odd rule (3x+q)/2 the label law on the starts up to X
  is within an absolute constant times D(log_2(X/|q|)) of its
  limit in total variation, D the series of L14159, which is at
  most a constant times h^(-25/206). The same bound holds for the
  density of every invariant set and of the starts that reach a
  given site. No rate inside a class modulo |q|.
tags: []
sources: []
id: L14719
statement: |
  Let q be an odd integer prime to 3, of either sign, Q=|q|, T_q
  the shortcut x/2, (3x+q)/2 on the nonzero integers, and Lambda,
  invariant sets, w and d(B) as in L14710. Put theta=log_2 3,
  gamma=1-theta/2, ||u|| the distance from u to the nearest
  integer and
  D(h)=(sum_(k>=1) exp(-pi^2 h ||k theta||^2/gamma^3)/k^2)^(1/2),
  as in L14159. Call E a defect set of a function g on the
  nonzero integers if g(T_q x)=g(x) for every x outside E.
  (a) For K>=1 and 0<eps<=1 there is C(K,eps), not depending on
  q, as follows. Let S>=Q be real, g of countable range and E a
  defect set of g with #(E in [-N,N])<=K S^eps N^(1-eps) for all
  real N>=1. Then the law xi_h of g(x), x uniform on the integers
  1<=x<=S 2^h, converges in total variation to a probability
  xi_inf, and d_TV(xi_h,xi_inf)<=C(K,eps) D(h) for real h>=1.
  (b) The fixed points of Lambda form a defect set of Lambda with
  at most K_0 Q^(eps_0) N^(1-eps_0) members in [-N,N], with
  absolute K_0 and 0<eps_0<1. So for real X>=2Q the law of
  Lambda(x), x uniform on the integers 1<=x<=X, is within
  C_0 D(log_2(X/Q)) of w in total variation, C_0 absolute.
  (c) For every invariant B and real X>=2Q,
  |#(B in [1,X])/X-d(B)|<=C_1 D(log_2(X/Q)), C_1 absolute.
  (d) Let F be a finite set of nonzero integers and Lambda_F(x)
  the first site of the orbit of x in F, from time 0, or none.
  The law of Lambda_F(x), x uniform on the integers 1<=x<=X, has
  a limit w_F in total variation, and is within C_2 D(h) of it at
  X=S 2^h for real S>=max(Q,#F) and h>=1, C_2 absolute. The same
  holds for the joint law of (Lambda,Lambda_F). So for every
  nonzero y the set P+(y) of positive integers whose orbit
  contains y has a natural density d+(y), and
  |#(P+(y) in [1,X])/X-d+(y)|<=C_1 D(log_2(X/Q)) for real X>=2Q,
  uniformly in y.
  (e) c h^(-1/2)<=D(h)<=C h^(-25/206) for real h>=1.
  The errors in (b), (c), and the single-site estimate in (d)
  are O((log_2(X/Q))^(-25/206)). For the finite set and joint
  laws in (d) the bound is O((log_2(X/S))^(-25/206)).
  Uses the statement of L15322 (c), the renewal estimate derived
  in the proof of L14159, and the statement of L14159 for (e).
  The limits of L14710 for all positive starts are proved again.
  [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L15322, L14159, L14710]
created: 2026-12-26T08:42:58Z
updated: 2026-12-26T10:22:46Z
---

# theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_proof|_proof]]: Count the fixed points of the label above the offset by parity
words. Average the law of a function with few defects over one
step, on all positive starts at once, with the residue sum of
L15322 and every error in terms of X/|q|. The renewal estimate
from the proof of L14159 turns the averaging into a rate.

[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence/_index|evidence/]]: Exact tests of the constants, of the facts on steps, parity
words and offsets, of the label, of the starts with few odd
steps in an octave above the offset, of the image of the odd
branch, and of each step of the averaging at small heights.
A numerical table of the series D(h) and observed defects.

***

**For every odd offset $q$ prime to $3$, the label law of
$(3x+q)/2$ on the starts up to $X$ is within an absolute constant
times $D(\log_2(X/|q|))$ of its limit in total variation, and
$D(h)\ll h^{-25/206}$. The same bound holds for the density of
every invariant set and for the density of the starts that reach
a given site.**

## Statement

Let $q$ be an odd integer prime to $3$, of either sign, and
$Q=|q|$. On the nonzero integers put $T_q(x)=x/2$ for even $x$
and $T_q(x)=(3x+q)/2$ for odd $x$. Let $\Lambda$, the invariant
sets, the limiting label law $\varpi$ and the density $d(B)$ be
as in
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]].
Put $\theta=\log_23$, $\gamma=1-\theta/2$,
$\|u\|=\min_{m\in\mathbb Z}|u-m|$ and, as in
[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]],
$$
 D(h)=\Bigl(\sum_{k\ge1}
   \frac{\exp(-\pi^2h\|k\theta\|^2/\gamma^3)}{k^2}\Bigr)^{1/2}.
$$
A set $E$ of nonzero integers is a *defect set* of a function $g$
on the nonzero integers if $g(T_qx)=g(x)$ for every $x\notin E$.
Total variation distance is
$d_{\rm TV}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|$. A start is uniform
on the integers $1\le x\le X$, for real $X$.

**(a) Functions with few defects.** For $K\ge1$ and
$0<\epsilon\le1$ there is $C(K,\epsilon)$, not depending on $q$,
with the following property. Let $S\ge Q$ be real, let $g$ have
countable range, and let $E$ be a defect set of $g$ with
$$
 \#(E\cap[-N,N])\le K\,S^{\epsilon}N^{1-\epsilon}
 \qquad(\text{real }N\ge1).
$$
Let $\xi_h$ be the law of $g(x)$ for a start up to $X=S2^h$. Then
$\xi_h$ converges in total variation to a probability
$\xi_\infty$ as $h\to\infty$, and
$$
 d_{\rm TV}(\xi_h,\xi_\infty)\le C(K,\epsilon)\,D(h)
 \qquad(\text{real }h\ge1).
$$

**(b) The label law.** The fixed points of $\Lambda$ form a
defect set of $\Lambda$ with at most
$K_0Q^{\epsilon_0}N^{1-\epsilon_0}$ members in $[-N,N]$, for
every real $N\ge1$, with absolute $K_0$ and $0<\epsilon_0<1$.
Hence for every real $X\ge2Q$, with $\mathcal L_X$ the law of
$\Lambda(x)$ for a start up to $X$,
$$
 d_{\rm TV}(\mathcal L_X,\varpi)\le C_0\,D(\log_2(X/Q)),
$$
with an absolute $C_0$.

**(c) Invariant sets.** For every invariant $B$ and every real
$X\ge2Q$,
$$
 \Bigl|\frac{\#(B\cap[1,X])}X-d(B)\Bigr|
 \le C_1\,D(\log_2(X/Q)),
$$
with an absolute $C_1$.

**(d) First sites.** Let $F$ be a finite set of nonzero integers
and let $\Lambda_F(x)$ be the first site of the orbit of $x$ in
$F$, counting from time $0$, or $\text{none}$ if the orbit
misses $F$. The law of $\Lambda_F(x)$ for a start up to $X$
converges in total variation as $X\to\infty$ to a probability
$\varpi_F$ on $F\cup\{\text{none}\}$. For real
$S\ge\max(Q,\#F)$ and $h\ge1$ the law at $X=S2^h$ is within
$C_2D(h)$ of $\varpi_F$, with an absolute $C_2$, and the joint
law of $(\Lambda(x),\Lambda_F(x))$ is within $C_2D(h)$ of its
limit. In particular, for every nonzero integer $y$ the set
$P^+(y)$ of positive integers whose orbit contains $y$ has a
natural density $d^+(y)$, and for every real $X\ge2Q$
$$
 \Bigl|\frac{\#(P^+(y)\cap[1,X])}X-d^+(y)\Bigr|
 \le C_1\,D(\log_2(X/Q)),
$$
uniformly in $y$.

**(e) The size of the bound.** There are absolute $c,C>0$ with
$c\,h^{-1/2}\le D(h)\le C\,h^{-25/206}$ for real $h\ge1$.
The errors in (b), (c), and the single-site estimate in (d)
are $O((\log_2(X/Q))^{-25/206})$. For the first site in a finite
set and the joint law in (d), the error is
$O((\log_2(X/S))^{-25/206})$ for $X\ge 2S$.

## What it says

For the label, any invariant set, and any single target $y$, the
error bound at $X$ for offset $q$ has the same form as for the
ordinary shortcut at $X/|q|$. It is $\rho(X/|q|)$ with
$\rho(Y)=C\,D(\log_2Y)$, independent of the set or site. At
$X=q^2$ with $|q|>1$ it is $O((\log_2|q|)^{-25/206})$.
For the first site in a finite target set $F$ and the joint law,
use $\rho(X/\max(|q|,\#F))$, wherever the targets lie.

Clause (a) is the general statement. A function that one step of
the map changes only on a sparse set has a limiting law, and the
law at $X$ is close to it once $X$ is large against the scale
$S$ of the defects. The label, the indicator of an invariant set
and the first site in a finite set are such functions. For the
label the defects are its fixed points, which are sparse above
$|q|$ by (b). For an invariant set there are none.

The proof gives the limits again. It shows that the label law on
all positive starts converges, and that every invariant set has
a density, without the rotation lemma and the classes modulo
$|q|$ used for L14710. It also gives the density of $P^+(y)$ for
every $q$ and every $y$ from statements and the renewal estimate.

By $T_{-q}(-x)=-T_q(x)$ the same bounds hold for negative starts,
with $\varpi$ of the offset $-q$ reflected.

The series $D$ measures how well multiples of $\log_23$
approximate integers. For each real $\tau\ge1$, by the statement
of L14159, $D(h)\ll_\tau h^{-1/(2\tau)}$ exactly when
$\inf_{k\ge1}k^\tau\|k\theta\|>0$. The exponent $25/206$ is the
case $\tau=103/25$. On the grid $h=2^j$, $0\le j\le20$, the
evidence program finds $D(h)\sqrt h$ between $0.07$ and $0.46$.

## What it does not give

**Classes modulo $|q|$.** L14710 also gives a limit $\varpi_O$
for the label law of the starts in one class modulo $|q|$, and a
density in every progression whose modulus $q$ divides. No rate
is proved for these. The averaging over one step sends the class
$s$ to the classes $s/2$ and $3s/2$, so inside a class it
couples the law at one height with laws of other classes. The
renewal estimate used here is for one function of the height.
After an expansion in characters $\chi$ of the group generated
by $2$ and $3$ modulo $|q|$, the averaging operator carries the
factors $\overline\chi(2)$ and $\chi(3)$, and the frequencies
$k\theta$ are replaced by $(k-\beta)\theta+\beta'$ with
$\chi(2)=e^{2\pi i\beta}$, $\chi(3)=e^{2\pi i\beta'}$, including
$k=0$. A rate would need lower bounds for the distance of these
numbers to the integers. With the bound for $|j-h\log_32|$
behind (e), such a rate would be small only for heights above a
power of the order of $\chi$. None of this is carried out. The
class of $0$ is an exception. There
$T_q(|q|y)=|q|\,T_{\pm1}(y)$ with the sign of $q$, the label of
$|q|y$ is $|q|$ times the label of $y$ under $T_{\pm1}$, and
clause (b) at the offset $\pm1$ gives the bound
$C_0D(\log_2(X/|q|))$ for the starts up to $X$ in that class.

**Lower bounds.** The dependence on $\#F$ in (d) matters even at
$q=1$. Take $F=\{1,\ldots,R\}$ and $X=2R$. The lower limit of
the first-site error as $R\to\infty$ is at least $cD(1)>0$ by
L14159. Projection gives the same lower bound for the joint law.
For the label alone, the order of the error and the necessity
of the scale $X/|q|$ remain open. The estimates require $X\ge2|q|$.

**Small masses.** The bounds are absolute errors of order at
least $(\log_2(X/|q|))^{-1/2}$, since $D(h)\gg h^{-1/2}$. They
give no relative error for a head of small mass, no time by
which a start reaches a target, and no decision whether
$d^+(y)>0$.

**Constants.** None of $C(K,\epsilon)$, $C_0$, $C_1$, $C_2$ is
computed. They depend on the implied constant of L15322 (c) at
the exponent $4$ and on the constant of the renewal estimate.
Their effectivity is not examined. The exponent $25/206$ is that
of L14159.

## What was on file and what is new

For $q=1$ the accompanying paper has the whole result. In
`paper/parts/p01_one_random_start/entrance_rates.tex`,
Proposition `entrance_upper` is clause (a) for the ordinary
shortcut, and Corollary `entrance_densities` gives
$|\#(B\cap[1,X])/X-d(B)|\ll D(\log_2X)$ for invariant $B$ and
the same for $P(y)$, with absolute constants. Remark
`landing_law_uses` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
states the rate $D(h)\ll h^{-25/206}$ for the stopped label law.
In the ledger, L14159 states the bound for the first site in a
finite set, and its proof page derives the renewal estimate. The
card of
[[theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/_index|L14674]]
quotes `entrance_densities`. The statement of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the label law for $q=1$ with no rate, and its proof page
passes to the limit through the rotation lemma, which gives
none. L13806 gives, for $q=1$, the exact condition on the number
of defects in each octave under which every such function has a
limiting law, with no rate.

For offsets $q\ge-1$ the proof of `entrance_level_mass` in the
same paper source, filed as
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]],
obtains the density of a first-entry label with an error
$O(D(h))$ whose constant depends on the offset and on the
largest target. It notes that the argument applies to every set
whose indicator the map leaves unchanged off a finite interval.
For invariant sets and $q\ge-1$ this is the bound of (c) with a
constant that depends on $q$. The statement of L14183 gives the
densities only. L14710 gives the label law and the densities for every
$q$ with no rate, and lists a rate on its roadmap. Its Lemma 3.1
averages over one step inside a class with constants that depend
on $q$.
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]]
(d) records the density of $P^+(y)$ for all $q$ and $y$ relative
to the proof of L14710. L15322 (c) gives the residue sum with
the error $|q|2^t$.

New here are: clause (a) for every offset, with the scale $S$
bounded below by $|q|$ and a constant that does not depend on
$q$; the count of the fixed points of the label with its
dependence on $|q|$; the rate for the label law for $q\ne1$; the
rate for invariant sets for $q<-1$, and for every $q\ne1$ its
uniformity in $q$ through $X/|q|$; the limit and the rate for
first sites in finite sets for every $q$; and the density of
$P^+(y)$ for every $q$ and $y$ on the inputs named below.

**The search behind "new".** On 2026-12-26 the ledger was
searched for 25/206, D(h), D(log_2, rate of convergence,
renewal, total variation, label law, defect set, sparse defect,
X/Q, and for the rows that contain rate together with 3x+q,
T_q, T_c or offset. The rows of L13806, L14130, L14131, L14159,
L14183, L14401, L14674, L14710, L15071, L15322 and L15327 were
read. The theory, research and problem pages and the paper
sources under `paper/parts` were searched for entrance_upper,
entrance_densities, entrance_renewal, landing_law_uses,
one_step_averaging, rate of convergence and 25/206, and the
paper source `entrance_rates.tex` was read through its
corollary on densities and in its section on first entries by
residue class. The library was searched for the same strings.
Its files that contain "rate of convergence" concern other
subjects. No search of the external literature was made.

## Standing

Proved at tier 0 relative to its inputs. Claude Fable wrote the
argument. No independent review is filed, and no Lean
declaration covers the claim. L15322, L14159 and L14710 are at
tier 0.

Every bound in (a) to (d) rests on the renewal estimate, which
is taken from the proof of L14159 and not from a statement. A
gap in that derivation would reach every rate here. The
convergence without a rate would then remain only where it is on
file: in L14710 for (b) and (c), and relative to the proof of
L14710 for $P^+(y)$. The exponent in (e) and the lower bound
$D(h)\gg h^{-1/2}$, which the proof uses to absorb rounding
errors, rest on the statement of L14159. That statement takes
the exponent from the bound for $|j-h\log_32|$ in
`lem_irrationality_log3_2` of the paper.

**Dependency roles.**
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]]
supplies, by the statement of its clause (c), the residue sum:
over consecutive integers, the state of $T_q$ after $d$ steps is
almost independent of the class of the start modulo $3$, with
the error $|q|2^d$.
[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]]
supplies, in the section "Renewal in logarithmic height" of its
proof, the renewal estimate, and by its statement the two-sided
bound for $D(h)$.
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]]
supplies the definitions of $\Lambda$, $\varpi$ and $d(B)$. Its
limits for all positive starts are proved again, and no step of
its proof is used.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_proof|proof]].
Check Lemma 2.3, where an octave is compared with the offset
after $m-e$ steps; the ends of the image of the odd branch in
Step 3 of Proposition 3.1; the count of starts with a defect
before the delay in Step 4; the use of L15322 (c) in Step 5 with
all $N'$ consecutive integers and the error $Q2^d$; and the
arithmetic of 5.3 and 5.4. Check the derivation of the renewal
estimate in the proof of L14159: the cut-off identity, the
Gaussian weight and the constant in the exponential after
Poisson summation. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence/_index|finite tests]]
check the integer inequalities of Section 1, the facts 1.1 to
1.3, the label, the octave step of Lemma 2.3 on starts with
prescribed parity words, the image of the odd branch, and Steps
1 to 4 of Proposition 3.1 at small heights. They do not test the
residue sum, the renewal estimate, any limit or any rate.

## Roadmap

- [ ] A rate for the class laws $\varpi_O$ and for the densities
  in progressions of L14710 (b), with the dependence on $|q|$.
  The route named above needs a renewal estimate with characters
  of the group generated by $2$ and $3$ modulo $|q|$.
- [ ] A lower bound for the error of the label law at one
  offset, or for the supremum over invariant sets.
- [ ] Decide whether the error at $X$ depends on $q$ only
  through $X/|q|$, as the upper bound does.
- [ ] A relative error for the mass of a single head.
