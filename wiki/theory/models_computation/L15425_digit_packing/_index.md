---
name: theory/models_computation/L15425_digit_packing
desc: |
  Under the hyperplane hypothesis in L15422, a family of rational
  digit rows has a subpower sum of inverse support sizes to the
  power of the number of parameters. This gives local bounds for
  shifts in base 4/3, digit changes, and Fourier transforms.
  Individual rows can still be sparse.
tags: []
sources: []
id: L15425
statement: |
  Assume the hyperplane nonvanishing hypothesis (H) of L15422.
  Fix coprime integers 1<=a<b. For marks in increasing order let
  W(w) sum the consecutive gaps <=w. Fix C>=1. For P>=16 outside
  O(P^7 ln(2P)) dyadic scales [2^h,2^(h+1)), h>=0 integral,
  of positive integer L, every integer list c_0,...,c_(L-1) with
  c_0 nonzero, abs(c_i)<b and abs(sum_i b^(L-1-i)a^i c_i)<=C a^L
  has W(L/P)>(1-log_b a)L/4 on its nonzero positions. For all
  sufficiently large L the number of such positions is
  >=const*(ln L)^(8/7)/(ln ln L)^(1/7), with no scales excluded.
  Fix k>=1 integral, M>=2 real, t=ln(M+exp(exp(e))),
  E(M)=exp(t ln ln t/ln t). A row has real abs(u_i)<=1/2 and
  integral c_i=b u_(i+1)-a u_i for i>=0, with support where c_i
  is nonzero. Index rows by a subset of Z^k in an axis-parallel
  half-open cube of side M. Fix a prime p dividing b and a finite
  prime set excluding p. For each pair at sup distance d>0 require
  coprime positive A,A' on that set with d/C<=log_2 max(A,A')<=Cd
  and z_i=A'u'_i-Au_i integral throughout. For a bounded closed
  interval I in [0,infinity) meeting every support S_e assume
  all pairs have z_0=0 or inf I>=20CM. Enlarge I by 10CM both
  ways to I+. Then sum_e #(S_e intersect I+)^(-k)<=E(M)^O(1).
  This includes (a,b)=(3,4), u_i=4^(-i)[3^i q_e]_(4^i)
  with centered representatives in [-4^i/2,4^i/2), for
  q_e=q product_j p_j^e_j nonzero in Z[1/3] with distinct fixed
  odd primes p_j, C=sum_j log_2 p_j and no left margin.
  For integral M sum over e in {0,...,M-1}^k and put
  Q(e)=product_j q_j^e_j for fixed integers q_j>=2 such that
  q_1,...,q_k,b/a are multiplicatively independent. Let mu be
  the law of sum_(i>=0)(a/b)^i X_i for independent Bernoulli(v)
  bits with fixed 0<v<1, Fourier kernel exp(2 pi i x xi).
  For real abs(xi)>=1 the sum of (1-ln abs(mu-hat(xi Q(e))))^(-k)
  is <=E(M)^O(1), with zero transforms contributing zero.
  If a=1 then sum_e (1+D_b(x Q(e)))^(-k)<=E(M)^O(1) for every
  positive integer x, counting adjacent base b digit changes,
  also when counting only in the lowest M places after removing
  trailing zeros and padding above with zeros. All bounds are
  effective in the fixed data under (H).
  [map: none, rational digits]
status: proved
tier: 0
depends_on: [L15422]
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15425_digit_packing

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15425_digit_packing/_proof|_proof]]: Group nonzero digits for one congruence. For two rows,
cut at the nearest zeros of an integer combination.
On most scales one of the two packing numbers grows.
Summing over nested cubes gives the reciprocal bound.

[[theory/models_computation/L15425_digit_packing/evidence/_index|evidence/]]: Check weighted sums on signed lists, trimmed windows for
pairs of rational shifts, and the relation between changes
and centered digits in four bases. All checks are finite.

***

**On most scales, short gaps between marks of two rows cover a
fixed fraction of the window around a mark. This gives a reciprocal
sum bound over the whole family.**

## Statement

Assume the hyperplane nonvanishing hypothesis (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]]
throughout. Fix coprime integers $1\le a<b$ and $C\ge1$.
All implied constants are effective in the fixed data under (H).
For a finite set $S$ of marked positions let $W_S(w)$ be the sum
of the gaps of size at most $w$ between consecutive marks. A scale
is $[2^h,2^{h+1})$ for an integer $h\ge0$.

### One list

For each real $P\ge16$ omit at most $O_{a,b,C}(P^7\ln(2P))$
scales of the positive integer length $L$. On every remaining
scale take any integers $c_0,\ldots,c_{L-1}$ with
$$
 c_0\ne0,\qquad |c_i|<b,\qquad
 \left|\sum_{i=0}^{L-1} b^{L-1-i}a^i c_i\right|\le C a^L .
$$
For $S=\{i:c_i\ne0\}$ one has
$$
 W_S(L/P)>\delta L,\qquad \delta=\tfrac14(1-\log_b a).          \tag{1}
$$
For **every** sufficiently large $L$ and every list satisfying
the same hypotheses,
$$
 \# S\gg_{a,b,C}\frac{(\ln L)^{8/7}}{(\ln\ln L)^{1/7}}.        \tag{2}
$$

### Local packing of rows

Fix an integer $k\ge1$, a prime $p\mid b$, and a finite set
$\mathcal F$ of primes excluding $p$. Put
$$
 t=\ln(M+\exp(\exp(\mathrm e))),\qquad
 E(M)=\exp(t\ln\ln t/\ln t)\qquad(M\ge2).
$$
Here $\mathrm e$ is the base of natural logarithms. In particular
$E(M)^{O(1)}=M^{o(1)}$.

A row consists of real $u_i$, $i\ge0$, with
$$
 |u_i|\le1/2,\qquad c_i=b u_{i+1}-a u_i\in\mathbb Z,\qquad
 S=\{i:c_i\ne0\}.
$$
Index rows by any subset of $\mathbb Z^k$ in an axis-parallel
half-open cube of side $M$. For each distinct pair $e,f$ write
$u,u'$ for its rows and $d=\|e-f\|_\infty$. Require coprime
positive integers $A,A'$ with all prime factors in $\mathcal F$
such that
$$
 d/C\le D=\log_2\max(A,A')\le Cd,\qquad
 z_i=A'u'_i-Au_i\in\mathbb Z\quad(i\ge0).
$$
Let the bounded closed interval $I\subset[0,\infty)$ meet
every support $S_e$. Assume either $z_0=0$ for every pair
or $\inf I\ge20CM$. With $I^+$ obtained by extending $I$
by $10CM$ on both sides,
$$
 \sum_e \#(S_e\cap I^+)^{-k}\le E(M)^{O(1)}.                    \tag{3}
$$
The constants depend only on $a,b,p,\mathcal F,C$, and $k$.

**Shifts in base $4/3$.** Fix distinct odd primes $p_1,\ldots,p_k$.
Take any nonzero rational $q$ such that
$q_e=q\prod_j p_j^{e_j}\in\mathbb Z[1/3]$ for the indices used.
Use
$$
 u_i(q_e)=4^{-i}[3^i q_e]^\pm_{4^i},\qquad
 S_e=\{i:4u_{i+1}(q_e)-3u_i(q_e)\ne0\}.
$$
The brackets take the representative in $[-4^i/2,4^i/2)$,
using the inverse of the odd denominator. Then (3) holds with
$C=\sum_j\log_2 p_j$ and **any** such $I$, even a singleton.
This allows translated exponent boxes and negative exponents.
In particular it applies to the shifts $3^j q$ for $-R\le j\le0$,
$q\in\mathbb Z[1/3]\setminus\{0\}$, and positive integer $R$,
with $M=R+1$.

### Multiplicative families

Now take integral $M$ and fixed integers $q_1,\ldots,q_k\ge2$
such that $q_1,\ldots,q_k,b/a$ are multiplicatively independent.
Write $\mathcal B_M=\{0,\ldots,M-1\}^k$ and
$Q(e)=\prod_j q_j^{e_j}$. Let $\mu$ be the law of
$\sum_{i\ge0}(a/b)^i X_i$ for independent bits with
$\Pr(X_i=1)=v$, fixed $0<v<1$. For the kernel
$\exp(2\pi\mathrm i x\xi)$, uniformly for real $|\xi|\ge1$,
$$
 \sum_{e\in\mathcal B_M}
 (1-\ln|\widehat\mu(\xi Q(e))|)^{-k}\le E(M)^{O(1)}.             \tag{4}
$$
A zero of the transform contributes zero.

When $a=1$, write $D_b(y)$ for the number of adjacent unequal
digits in the usual expansion of a positive integer $y$ in base
$b$. Uniformly in all positive integers $x$,
$$
 \sum_{e\in\mathcal B_M}(1+D_b(xQ(e)))^{-k}\le E(M)^{O(1)}.     \tag{5}
$$
One can instead count changes just within the lowest $M$ digits
after removing all trailing zeros and padding above by zeros.
In particular (5) bounds the sum of $1/(1+D_2(x3^j))$ over
$0\le j<M$ by $E(M)^{O(1)}$, also with the restricted count.
The constants in (4) and (5) depend only on the bases and, for
(4), the bias $v$.

## What it says

For $0<\alpha<1$, at most $M^{k\alpha}E(M)^{O(1)}$ indices
satisfy $D_b(xQ(e))\le M^\alpha$ under (5). The power $k\alpha$
is sharp already for $x=1$. The same upper bound applies to
$|\widehat\mu(\xi Q(e))|\ge\exp(-M^\alpha)$ under (4).

With $(a,b)=(3,4)$ the list in (1) includes the first $L$ carries
of **every** 3-adic unit. Thus (2) gives a uniform superlogarithmic
count of nonzero carries. For $P\ge10^5$ integral, outside the
exceptional scales the cells of length $\lceil L/P\rceil$ from
$\lceil L/10000\rceil$ through $L-1$, shortening the last, have
at least $P/12000$ occupied cells. The [proof](_proof.md) gives
the constants in this deduction.

## What it does not give

Counting exceptional scales gives no bound on the location of
the last one. The total count (2) uses many prefix lengths and
does not put a mark in any specified short interval. The bounds
for whole families permit individual exceptions. They imply no
pointwise power decay of a Fourier transform and no conclusion
about termination of Collatz orbits.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]]
relates low frequencies to carries in powers of $3/4$. Its
fixed-$P$ density conclusion under the rational Subspace Theorem
uses an ineffective length threshold. The corresponding argument
for signed lists is **Occupied cells**, `lem_occupied_cells` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
[[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/_index|L14695]]
gives an elementary logarithmic count and exact bounds on single
zero runs. Formula (1) controls the number of exceptional scales
as $P$ varies. This distinction allows (2) under (H).

[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]]
uses a theorem on sums of units to bound the transform at each
large frequency for nonintegral rational bases.
[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|L13720]]
studies moments over integer frequencies at ratio $2/3$.
Here the frequencies in (4) lie in a multiplicative family
with an arbitrary common real factor of magnitude at least one.

**The search behind "new".** On 2026-12-26 a search of
`wiki/lemmas.md`, theory, research, and the library used digit
changes, few digits, digit packing, digit support, sparse digits,
occupied cells, carry density, CD(P), multiplicatively independent,
Bernoulli convolution, $D_b(x)$, $W(L/P)$, $4u_{i+1}-3u_i$,
and $4^{L-1-i}$. It located the preceding comparisons.
The search found no corresponding bound on the number of exceptional
scales or reciprocal sum over these families. The comparison
is internal. No outside literature search was made.

## Standing

Proved at tier 0 as an implication. An Astra writer supplied
the argument for (1), (3), (4), and (5) in a working text on
the quantitative Subspace Theorem. A second working text on paired
orbits supplied the application to shifts. A separate Astra
reader examined the digit argument independently of its writer
and of the card's author, taking the common scale machinery as
given. The reader identified the need for an upper bound on
the logarithm in the packing argument. The Astra author of this
card read the digit argument and the shift application in full,
derived them from the scale estimate, and derived (2) by applying
(1) to shorter prefixes. The readings confer no verification tier.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(b)]]
supplies the conditional bound on scales for one congruence.
The proof uses it with base $b$ for (1) and with the full
$p$-part of $b$ for a pair of rows in (3). Its proof and (H)
are not derived here. The other cards above are comparisons.

## How to verify

In the [proof](_proof.md) check which partial sums vanish after
trimming, the separation between the windows of a packing, and
the residual valuation used to split the multiplier classes.
The [[theory/models_computation/L15425_digit_packing/evidence/_index|finite checks]]
exercise the arithmetic of these reductions.

## Roadmap

A computable upper bound on the last exceptional scale would
give a length threshold for the carry density in L14694 under
the same hypothesis. The count of exceptional scales suffices
here because (2) and (3) can discard levels.
