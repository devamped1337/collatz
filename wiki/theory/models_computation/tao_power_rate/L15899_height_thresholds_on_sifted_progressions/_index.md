---
name: theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions
desc: |
  At every odd clock a height threshold has small
  discrepancy on odd progressions, summed over the
  full valuation data of several translates. Longer
  moduli are allowed on average when a member of the
  sifted set chooses the class.
tags: []
sources: []
id: L15899
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2, U(x)=(3x+2^v_2(x))/2,
  Q_m=(2/3)^m U^m, Q_infinity=lim Q_m and J_s counting
  odd departures before s. For integer X tending to infinity
  put V=ln X. Fix A>0, B>=0 and integer r>=1. There are
  delta,c,sigma>0 with the following uniform bounds. Take
  F(x)=[x=j mod 2][Q_m(x)<=y] for j=0,1, or
  F(x)=(-1)^(x+1)[Q_m(x)<=y], any y>0 and nonnegative
  integer m or infinity. Use x in [1,X], mu the full mean.
  Let W list v_p(x+h_i) for arbitrary integer shifts
  h_1,...,h_r and all odd primes p<=z=exp(c V ln ln V/ln V),
  using v_p(0)=infinity. For each odd 1<=d<=X^delta and
  class a mod d, sum over w the absolute sums of F-mu on
  x=a mod d with W=w. The result is O(X V^(-A)/d).
  For a set S determined by W with size >=X V^(-B), draw
  b uniformly among odd integers in [R,2R), 1<=R<=X
  integral. Choose a mod b by an independent uniform member
  of S. The expected absolute difference of the mean on
  that class in S from mu is O(V^(-A)+sqrt(R/|S|)).
  Put s=floor(sigma V), L_s=(2J_s-s)/s. For m>=s both
  estimates hold for F=L_s [Q_m<=y], with sqrt(R/|S|)
  replaced by sqrt(R/(s|S|)) in the class average.
  The full mean of ((-1)^(x+1)-L_s(x)) f(Q_m(x)) is O(V^(-A))
  for f(t)=[t<=y] at m>=s, and for every complex f of
  modulus <=1 at m>=V, including m=infinity.
  [map: shortcut T and odd clock U]
status: proved
tier: 0
depends_on: [L13897]
created: 2026-12-27T03:55:43Z
updated: 2026-12-27T03:55:43Z
---

# theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/_proof|_proof]]: Erase a small odd class by delaying a height test.
Sieve the exact valuations on that class, using
separate truncations on short ranges of primes.
Average over larger moduli by spacing reduced fractions.

[[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/evidence/_index|evidence/]]: Test the two clock regimes, reconstruct the exact
valuation classes from their next digits, and compare
the two ways of averaging a sampled class.

***

**The parity and height test tolerates an arbitrary
selection on small odd prime factors of several shifts.
The error is absolute, with a separate average bound
for short progressions.**

## Statement

On positive integers set $T(2v)=v$, $T(2v+1)=3v+2$,
let $J_s(x)$ count odd departures at dates $0,\ldots,s-1$,
and put
$$
 U(x)=(3x+2^{v_2(x)})/2,\qquad
 Q_m(x)=(2/3)^m U^m(x),\qquad Q_\infty(x)=\lim_m Q_m(x).
$$
Write $v_p$ for the exponent of $p$ in an integer, with
$v_p(0)=\infty$. Take integer $X$ tending to infinity,
$V=\ln X$, and positive integer starts $x\le X$ throughout.
Fix $A>0$, $B\ge0$, and an integer $r\ge1$. There are
$\delta,c,\sigma>0$ such that the following estimates
hold uniformly with constants depending only on $A,B,r$.

Take any nonnegative integer $m$ or $m=\infty$, and any
$y>0$. For $j=0,1$ use either
$$
 F(x)=[x\equiv j\bmod2][Q_m(x)\le y]
 \quad\text{or}\quad
 F(x)=(-1)^{x+1}[Q_m(x)\le y],\qquad
 \mu=\frac1X\sum_{x\le X} F(x).
$$
Choose arbitrary integer shifts $h_1,\ldots,h_r$ which
may vary with $X$. Observe the vector
$$
 W(x)=(v_p(x+h_i))_{1\le i\le r,\ 3\le p\le z},\qquad
 z=\exp(cV\ln\ln V/\ln V),
$$
where $p$ runs through primes.

**Prescribed class.** For every odd $1\le d\le X^\delta$
and every $a\bmod d$,
$$
 \sum_w\left|\frac dX
         \sum_{\substack{x\equiv a\bmod d\\ W(x)=w}}
                     (F(x)-\mu)\right|\ll V^{-A}.               \tag{1}
$$

**Class selected by a start.** Fix any set $S$ determined
by $W$ with $|S|\ge X V^{-B}$. For an integer $1\le R\le X$
draw $b$ uniformly among the odd integers in $[R,2R)$.
Independently draw a uniform member of $S$ and take $a$
to be its residue modulo $b$. Write $S_{b,a}$ for the
members of $S$ in this class. Then
$$
 \mathbb E_{b,a}
   \left|\frac1{|S_{b,a}|}\sum_{x\in S_{b,a}}F(x)-\mu\right|
          \ll V^{-A}+\sqrt{R/|S|}.                              \tag{2}
$$
One can condition the joint draw on $\gcd(a,b)=1$
when its probability is bounded below, allowing the
constant to depend on this lower bound.

**First sign and count.** Put $s=\lfloor\sigma V\rfloor$
and $L_s(x)=(2J_s(x)-s)/s$. For $m\ge s$ both (1) and
(2) also hold with $F(x)=L_s(x)[Q_m(x)\le y]$ and its
own mean, with the right side of (2) improved to
$$
                      V^{-A}+\sqrt{R/(s|S|)} .
$$
For $m\ge s$, take $f(t)=[t\le y]$. For $m\ge V$ one
may instead take any complex function of modulus at most
one on $(0,\infty]$. Both ranges allow infinity. Then
$$
 \left|\frac1X\sum_{x\le X}
       \left((-1)^{x+1}-\frac{2J_s(x)-s}{s}\right)
                         f(Q_m(x))\right|\ll V^{-A}.           \tag{3}
$$

## What it says

Equation (1) allows a different sign at every valuation
vector. For example, it controls a choice of smooth parts
for several translates. Dividing by the size of an event
costs the reciprocal of its proportion in the progression.

The coprime conditioning in (2) has probability bounded
below for $S=[1,X]$ and for starts with no odd prime
divisor through $z$. The latter set has size at least
$X V^{-B_0}$ for an absolute $B_0$ when the constants
are chosen with $B\ge B_0$.

## What it does not give

Equation (2) weights each class by its population in $S$.
There is no uniform estimate here for the short classes
or for every event after dividing by its size. The range
of the moduli and the sift depend on the requested saving.
These comparisons do not decide the sign of $\mu$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_index|L15404]]
gives moment bounds for a sieve given orbit records,
and a threshold for independence of valuations and
records including a quotient. Here the error for a height
test is summed over the valuations even within a prescribed
odd class. The shifts may vary freely and the bound covers
all clock values.
[[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_index|L15886]]
uses a count in a test of a single octave of completed
heights. Equation (3) includes finite clocks and arbitrary
bounded observations at the later clocks.

**Search scope.** The ledger, related theory and research
pages, and companion claims were checked for small prime
factors, valuation vectors, sifted starts, parity tests,
and odd progressions. The comparison concerns the corpus.

## Standing

Proved, tier 0. Working notes on sifted progressions
supplied the statements and the arguments by local
residues and reduced fractions. The card author (GPT-6)
derived the estimates with the order of parameter choices
shown in the [proof](_proof.md). The delayed comparison
was taken as an input. No independent verification
record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares a late site and count on an odd class with
the unrestricted law. We use steps two and one, choosing
the modulus exponent after the required saving.

## How to verify

Check the short strip at $J_t>m$, the factors from
the least common multiple, and the normalization when
the residue is drawn from $S$. The
[[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/evidence/_index|finite checks]]
test the clock split, the local residue sieve, and
the sampling identity.

## Roadmap

The estimates hold in the displayed ranges. Reaching
the primes by sifting through $\sqrt X$ would require
more than the stated bound.
