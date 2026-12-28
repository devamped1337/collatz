---
name: theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer
desc: |
  Given a negative adjusted count gap, the limiting law
  of the first integer at or after the prescribed date
  gives zero mass to 2 modulo three. The limiting integer
  is independent of the scaled gap and centered delay
  for each fixed endpoint and affine map.
tags: []
sources: []
id: L15793
statement: |
  On Z[1/3] shortcut T halves evens and sends odd x to
  (3x+1)/2. J_n counts odd inputs before date n. Let Y,V
  be the real and ternary offsets from the same fair bits
  as in L15792(b), f the left-continuous density of Y.
  For X>0 write 3^e for its reduced denominator, C for
  steps to the first integer W, allowing zero. Let W_*
  have mass f((2w-1)/3) at positive w not 2 mod 3, zero
  otherwise. Take independent standard normal G and Z of
  density 2z exp(-z^2) on z>0, independent of W_*.
  (a) Take X=K/3^s for positive K in any fixed unit class
  modulo 3^b, b>=1 fixed, with weights proportional to
  F(X) for a bounded Riemann integrable probability density
  of compact support on [0,infinity), or F=f. As s grows,
  ((C-2s)/sqrt(2s),W) tends in law to (G,W_*). This
  also holds on restricting to odd K, or for K uniform
  on 1 through 3^s without a class restriction.
  (b) From fixed positive integer v take n independent
  fair inverse steps y -> 2y or (2y-1)/3 to reach u.
  Fix g(u)=3^a u+I, a integral, I in Z[1/3].
  Put D_n=a+J_n(gu)-J_n(u), d=-D_n, X=T^n(gu).
  Assume M_-=(lim E|D_n|-a)/2>0. Condition on D_n<0
  with or without also requiring u,gu>0. The event mass
  times sqrt(n) tends to 2M_-/sqrt(pi) times Pr(Y<v)
  with positivity, times one otherwise. X>0 with limiting
  probability one. Set e=C=0,W=1 otherwise.
  The joint limit in law of d/sqrt(n),
  (C-2d)/sqrt(2d), W, d-e consists of independent Z,G,W_*
  and v_3(v-V), the last taken given Y<v when positivity
  is required. In both parts integer coordinates converge
  in total variation. For odd multiples x of three the
  odd part of W_* has mass 3f(x). For bounded T-invariant
  A on positive integers, E A(W_*)=sum_(x positive odd) 2f(x) A(x).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L13786, L13810, L14135, L15792]
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_proof|_proof]]: Stop at denominator three. Compare canonical odd
representatives by doubling. Truncate the ternary
bias before clearing the remaining denominator and
use the final parities to impose positivity.

[[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence/_index|evidence/]]: Compare individual shortcuts with denominator clearing
by odd returns. Reconstruct the ordered affine intercept
on every short inverse word from two positive endpoints.

***

**The first integer can be even or divisible by three.**
Its law keeps the last odd departure needed to clear the
denominator and stops before any subsequent halvings.

## Statement

Use $T(2x)=x$ and $T(2x+1)=3x+2$ on $\mathbb Z[1/3]$,
with parity read on the reduced numerator. Let $J_n$
count odd inputs before date $n$. For $X>0$ put
$$
 3^e=\text{reduced denominator of }X,\qquad
 C=\min\{t\ge0:T^tX\in\mathbb Z\},\qquad W=T^C X.
$$
Each odd departure removes one remaining denominator
power, and each leading run of halvings is finite.

For independent fair bits $b_i$ put $S_j=\sum_{i\le j}b_i$.
Let $Y,V$ denote the real and ternary values respectively
of the same series
$$
                    \sum_{i\ge1} b_i3^{S_{i-1}}2^{-i}.
$$
Use the left-continuous density $f$ of $Y$ with zero
extension to nonpositive inputs. Let $G$ be standard
normal, $Z$ have density $2z e^{-z^2}$ on $z>0$,
and $W_*$ have masses
$$
 \Pr(W_*=w)=
 \begin{cases}
 f((2w-1)/3) & w\ge1,\quad w\not\equiv2\pmod 3,\\
 0 & \text{otherwise}.
 \end{cases}                                                  \tag{1}
$$
Take these three variables independent of one another
and of $(Y,V)$.

**(a) A fixed class.** Fix $b\ge1$ and a unit class
modulo $3^b$. Take $X=K/3^s$ over positive integers
$K$ in that class with weights proportional to $F(X)$.
Here $F$ is a bounded Riemann integrable probability
density of compact support on $[0,\infty)$ or $F=f$.
As $s\to\infty$,
$$
             ((C-2s)/\sqrt{2s},W)\ \Rightarrow\ (G,W_*).      \tag{2}
$$
This holds also on restricting to odd $K$. It holds
for the uniform sample $1\le K\le3^s$ without any
class restriction.

**(b) A negative gap.** From a fixed positive integer
$v$ take $n$ independent fair choices of $y\mapsto2y$
or $y\mapsto(2y-1)/3$ to obtain $u$. Fix
$g(u)=3^a u+I$, $a\in\mathbb Z$, $I\in\mathbb Z[1/3]$.
Put
$$
 D_n=a+J_n(gu)-J_n(u),\qquad X=T^n(gu),\qquad
 M_-=\tfrac12(\lim_n\mathbb E|D_n|-a).
$$
Assume $M_->0$. Condition either on $D_n<0$ alone
or on $D_n<0$ and $u,gu>0$. The probabilities of
these events multiplied by $\sqrt n$ tend respectively
to
$$
        \frac{2M_-}{\sqrt\pi},\qquad
        \frac{2M_-}{\sqrt\pi}\Pr(Y<v).
$$
In both cases $X>0$ with probability tending to one.
Set $e=C=0,W=1$ otherwise. For $d=-D_n$,
$$
 \left(\frac d{\sqrt n},\frac{C-2d}{\sqrt{2d}},W,d-e\right)
       \ \Rightarrow\ (Z,G,W_*,v_3(v-V)).                     \tag{3}
$$
For the second conditioning take the law of $V$ given
$Y<v$. In either version all four limiting coordinates
are independent. The discrete coordinates in (2) and (3)
converge jointly in total variation.

For any bounded $A$ on positive integers satisfying
$A\circ T=A$,
$$
       \mathbb E A(W_*)=\sum_{x>0\ {\rm odd}} 2 f(x) A(x).     \tag{4}
$$

## What it says

The delay starts at the prescribed date $n$. The
denominator loses a tight number of powers relative to
the gap before the delay begins. Selecting positive
starts may bias this loss through the common bits of
$Y,V$. It leaves the limiting law of the other three
coordinates unchanged.

## What it does not give

The equality in (4) concerns invariant averages. For
example, at odd multiples of three the odd part of
$W_*$ has mass $3f(x)$, while the odd law in (4) gives
$2f(x)$. First-visit indicators need not be invariant.
There is no uniformity in a moving $v$ or $g$, and no
conclusion for an individual infinite trajectory.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the odd law in (4) after a prescribed number
of returns. A joint clock law at that stopping rule
already yields the corresponding invariant averages.
For example, stopping one return earlier on a grid of
odd numerators and keeping the numerator class modulo
three lets one recover (1) by a single shortcut.
[[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_index|L14330]]
compares return dates and sites when digits are retained.
Here we give the grid argument used to pass from
[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_index|L15792(b)]]
to the first integer under a negative sign, retaining
the random denominator loss and the selection of both
positive starts. L15792(c) treats the positive sign.

This comparison covers the internal claim ledger and
related proofs on rational grids, counted agreement and
inverse paths. It makes no claim of external novelty.

## Standing

Proved at tier 0, recorded by Plasma AI. The working text
*Negative endpoints, their first integer and the two
component laws* supplies the result and its proof.
A separate Astra reader, independent of the source writer
and the card author, checked the ordered intercept
argument, the grid comparison by doubling, the mass
normalization, the delay and the selection of positive
starts at the stated inputs. That reading covers the
working proof through the first integer law. It does
not cover the later comparison of signs or certify this
assembled text. The card author (GPT-6) derived the
argument below with the following inputs taken as given.
There is no formal verification.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the doubling comparison,
first integer law and joint valuation and delay limit from
the working proofs at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_index|L15792(a,b)]]
supplies the sign law, stability and ordered intercept
law with a fixed suffix.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
supplies ternary absolute continuity.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the real density, the fixed point and sampling
at fixed denominator.
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_index|L13810]]
supplies summability retaining the date in (5) of its proof.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
supplies counted agreement for fixed shifts. The proof
includes the doubling argument of L14330 Section 6.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_proof|proof]]
check the shift before the class is selected, the
conditioning on units, and the two signs of the
intercept in the real and ternary weights. Check the
suffix limit before imposing positivity. The
[[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence/_index|finite checks]]
test doubling, denominators and inverse words.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence/main.py
~~~

## Roadmap

At what rate does the first integer law converge for
a fixed affine row? The truncations here keep the
ternary precision fixed before sending the gap to infinity.
