---
name: theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth
desc: |
  The odd paths from all units in [X,3X/2) give computable
  profiles for distinct visits and weak components, with
  error O(X^(24/25)) from four returns to infinite time.
  For large X, more than X/12 units in [9X/128,X) are
  never visited. The density missed on the equality line
  gives the right derivative at the threshold.
tags: []
sources: []
id: L15337
statement: |
  For positive integers X take all positive units (prime to six)
  in [X,3X/2) as starts. Draw n odd-return arrows from each by
  Sx=(3x+1)/2^(v_2(3x+1)), including the endpoints, for integers
  n>=4 or n=infinity. Let I_n be the set of arrow tails and
  M_n(X,c) the number of units <=cX outside I_n. There are
  nondecreasing computable profiles d_n(c) such that for fixed
  C>0, uniformly in n and 0<=c<=C, M_n(X,c)=X(c/3-d_n(c))
  +O_C(X^(24/25)). At finite n the counting error is also
  O(n^2 3^n) for all c>=0. Finite profiles are rational
  piecewise linear with constant final pieces and converge
  uniformly on c>=0 to d_infinity with error O(rho^n), where
  rho=sqrt(3)/(2 sqrt(2)-1). For finite n set
  a_n=d_(n+1)(infinity)-d_n(infinity), using terminal values.
  Then 1/(6*2^n)<=a_n<<rho^n, a_4=276395/5308416, and
  a_5=337579/10616832. With a_infinity=0 the total number
  of weak components without a height cutoff is
  a_n X+O(X^(24/25)) uniformly in n, including infinity.
  For finite n the number with a sink <=cX equals
  M_n(X,c)-M_(n+1)(X,c).
  For (b,r,s)=(9/128,1/200,1/12),(9/32,17/100,5/64),
  (1/2,7/25,1/16), the units never visited in [bX,X) number
  >sX for all large X. In XJ their fraction among units is
  eventually >r for any intervals J in [b,1) of lengths l
  with l X^(1/25) tending to infinity.
  Put F(c)=c/3-d_infinity(c). On c>0 both one-sided derivatives
  exist. The right derivative is right continuous of bounded
  variation and its increments are sums of absolutely summable
  jumps. For the same rows, 3F'_+ has infimum >r on [b,1)
  and 3F'_- has infimum >r on (b,1]. Among positive y=7 mod 18
  the relative density delta missed at X=(128y-5)/9 exists,
  1/31<delta<=97/2187. At 9/128 the left derivative of F is
  zero and the right derivative is delta/18. For H>0, H=o(X),
  the missed count in (9X/128,9X/128+H] is delta H/18
  + O(H(H/X)^sigma + X^(24/25)), sigma=-log_3(rho)>0.
  The table below gives five exact progressions for I_7
  and the numbers of their lifts visited in I_9, together
  with bounds on the densities missed forever.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T05:11:55Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_proof|_proof]]: Count finite images by durations and terminal residues.
Split the images after one block of shortcut steps by size,
apply a second block to the small images, and shift along
disjoint paths to bound all later visits together. Ten
ternary digits and a first entry argument bound omissions.

[[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/evidence/_index|evidence/]]: Check the powers in the two blocks of shortcut steps.
Compute the first two class coefficients, the exceptional
progressions and the bounds on forty intervals. Use two
initial digits and up to ten terminal digits in base three.

***

**One profile counts both the sites missed by a band of starts and
the components of the paths they draw, uniformly in the depth.**

## Statement

A unit is a positive integer prime to six. For an integer $X\ge1$
start at every unit in $[X,3X/2)$. From each draw $n$ successive
arrows of $Sx=(3x+1)/2^{v_2(3x+1)}$, retaining their endpoints,
for integer $n\ge4$ or $n=\infty$. Write $I_n$ for all arrow
tails, including the starts. Identify repeated arrows and keep self-loops.
Write $M_n(X,c)$ for
the number of units through $cX$ outside $I_n$, including those
absent as vertices.

There are computable nondecreasing functions $d_n$ such that, for
each $C>0$, uniformly in $n$ and $0\le c\le C$,
$$
 M_n(X,c)=X(c/3-d_n(c))+O_C(X^{24/25}).
$$
At finite depth the error is also $O(n^2 3^n)$ for all $c\ge0$.
The finite profiles are piecewise linear with rational slopes and
breakpoints and constant final pieces. They converge uniformly on
$[0,\infty)$ to $d_\infty$ with error $O(\rho^n)$, where
$\rho=\sqrt3/(2\sqrt2-1)$.

Put $a_\infty=0$ and $a_n=d_{n+1}(\infty)-d_n(\infty)$ at finite
depth, using the final values. At both finite and infinite depth
we count weak components of the entire graph of drawn arrows,
with no height cutoff. Their total is $a_nX+O(X^{24/25})$
uniformly in $n$, including components with cycles. At finite depth
$$
 \frac1{6\cdot2^n}\le a_n\ll\rho^n,\qquad
 a_4=\frac{276395}{5308416},\qquad a_5=\frac{337579}{10616832}.
$$
Exactly $M_n(X,c)-M_{n+1}(X,c)$ components have a sink through
$cX$ at finite depth.

For each row, more than $sX$ units in $[bX,X)$ are never visited
for all sufficiently large $X$. In $XJ$ the fraction missed among
units eventually exceeds $r$ for any intervals $J=J(X)\subseteq
[b,1)$ with $|J|X^{1/25}\to\infty$.

| $b$ | Local fraction $r$ | Count divided by $X$, lower bound $s$ |
|---|---|---|
| $9/128$ | $1/200$ | $1/12$ |
| $9/32$ | $17/100$ | $5/64$ |
| $1/2$ | $7/25$ | $1/16$ |

Put $F(c)=c/3-d_\infty(c)$, the limiting missed count divided by
$X$. On $c>0$ both one-sided derivatives exist. The right
derivative is right-continuous with bounded variation, and
its increments are the sums of its jumps, absolutely convergent.
For the same three rows,
$$
 \inf_{b\le c<1}3F'_+(c)>r,\qquad
 \inf_{b<c\le1}3F'_-(c)>r .
$$

For positive $y\equiv7\pmod{18}$ use the integer $X=(128y-5)/9$
for each target. The relative natural density $\delta$ of $y$
outside $I_\infty$ on this progression exists, and
$$
 \frac1{31}<\delta\le\frac{97}{2187},\qquad
 F'_-(9/128)=0,\qquad F'_+(9/128)=\delta/18 .
$$
For $H>0$, $H=o(X)$, the number of units in
$(9X/128,9X/128+H]$ missed forever is
$$
 \delta H/18+O\bigl(H(H/X)^\sigma+X^{24/25}\bigr),
 \qquad \sigma=-\log_3\rho>0.
$$

On this equality progression, exactly the following five classes
miss $I_7$. Of the 27 lifts of each class modulo 39366, exactly
$j$ lie in $I_9$. The relative natural density within the class
of $y$ outside $I_\infty$ exists and lies in $(l,1-j/27]$.

| $y\bmod1458$ | $j$ | $l$ |
|---|---|---|
| 223 | 2 | $3/4$ |
| 709 | 10 | $4/9$ |
| 871 | 16 | $2/9$ |
| 1033 | 8 | $4/9$ |
| 1195 | 2 | $7/10$ |

## What it says

For every fixed $c>9/128$, even the complete orbits leave
linearly many units through $cX$ unvisited. Even the equality
$9X=128y-5$ admits infinitely many failures. The proof bounds
distinct sites in any fixed range $[uX,vX]$, $0<u<v$, reached
at any shortcut time from $\lfloor\log_2X\rfloor$ onwards,
including returns from arbitrarily high values.

## What it does not give

A missed site may belong to the same full component as every
band start. These asymptotic estimates do not settle convergence or give
a general test for whether an arbitrary site is visited.

## Related results

[[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]]
gives finite coverage under $9X>128y-5$. Here the equality case
controls the rate at which missed sites appear to the right.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 bounds visits of one divergent orbit]],
and [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072 counts images at a fixed multiple of the binary length]]
using the Subspace Theorem. The present argument splits the
images according to their size after the first block of shortcut
steps, then bounds distinct sites over all later times together.

## Standing

Proved at tier 0. No independent verification is filed.

**Dependency roles.** The argument is self-contained. Exact
integer enumeration supplies the two class coefficients, the
bounds in the table, and the estimate on the equality line.

## How to verify

Read the [proof](_proof.md), especially the two blocks of shortcut
steps, the injection on disjoint path segments, the first inverse
entry into the band, and the treatment of both endpoints. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/evidence/main.py
```

The [evidence page](evidence/_index.md) gives the finite scope.

## Roadmap

No mathematical obligation remains for this statement.
