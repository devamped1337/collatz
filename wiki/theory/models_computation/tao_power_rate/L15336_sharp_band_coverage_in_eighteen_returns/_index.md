---
name: theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns
desc: |
  From the units in [X,3X/2), twelve odd returns miss a linear
  number of units through 9X/128. Thirteen miss at most one.
  Eighteen reach every such unit. The exceptions at each
  intermediate depth have an exact periodic description.
tags: []
sources: []
id: L15336
statement: |
  For positive integers X and y with gcd(y,6)=1 let H_X(y) be
  the first k>=0 with y=S^k(x) for some positive x prime to six
  in [X,3X/2), or infinity if none, for the odd return S.
  If 9X>128y-5 then H_X(y)<=18, with equality exactly for
  y=r+2*3^18*t and 2187X=Ay-17950+2187j, where t>=0 is an
  integer, j=0,1,2, and (r,A)=(206023669,65536) or
  (24626849,32768). If 9X=128y-5 with y=223+2*3^19*t for
  integer t>=0, then H_X(y)>18, and H_3171(223)=infinity.
  Let E_k count the units y with 128y<9X+5 and H_X(y)>k.
  E_12=(6487/990677827584)X+O(1). For k=13 through 18
  E_k is zero or one, with common period 23219011584 and
  sums per period 3789,1581,261,93,9,0 respectively. All
  these misses already satisfy 128y<=9X. The sharp test
  BX>Ay-C implies H_X(y)<=k. The optimal (A,B,C) are
  (1024,27,40) at k=12,13, (8192,243,968) at k=14,15,
  (65536,2187,13576) at k=16,17 and (128,9,5) at k=18.
  Each ratio B/A and its strict margin C are sharp even
  for guarantees at all sufficiently large X.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T05:32:13Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_proof|_proof]]: Enumerate inverse paths by duration and subtract their
cutoff intervals on each residue progression. Six intervals
widen at twelve returns. From thirteen through seventeen the
remaining intervals have width three and disjoint cutoffs.

[[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/evidence/_index|evidence/]]: Enumerate inverse paths and verify exact cutoff intervals,
all periodic exceptional classes, the linear loss coefficient,
sharp margins and the equality example.

***

**From the units in $[X,3X/2)$, thirteen odd returns reach all
but at most one unit through $9X/128$. Eighteen reach them all.
Both return counts are sharp.**

## Statement

A unit is a positive integer prime to six. For an integer $X\ge1$
put $B_X=\{x:X\le x<3X/2,\ (x,6)=1\}$ and
$Sx=(3x+1)/2^{v_2(3x+1)}$. For a unit $y$ let
$$
 H_X(y)=\min\{k\ge0:y\in S^k B_X\},
$$
with value infinity for the empty set. Count the misses in
the slightly larger range by
$$
 E_k(X)=\#\{y:(y,6)=1,\ y>0,\ 128y<9X+5,\ H_X(y)>k\}.
$$

**The change at thirteen.** As $X$ tends to infinity,
$$
 E_{12}(X)=\frac{6487}{990677827584}X+O(1).
$$
For every $X$, $E_{13}(X)\le1$ and $E_{18}(X)=0$.
For $13\le k\le18$ the function $E_k$ is periodic from
$X=1$ with common period $23219011584$. Its sum over a
period is in the last column below. All its misses satisfy
$128y\le9X$, so the same conclusions hold on that range.
At depth 12 changing the endpoint costs at most one target.

**The sharp cutoffs.** In each row $BX>Ay-C$ guarantees
$H_X(y)\le k$. The largest $c$ guaranteeing this return bound
for every unit $y\le cX$ is $B/A$. Neither that ratio nor
the strict margin $C$ at this ratio can be increased, even
for a guarantee required only for all sufficiently large $X$.

| Returns $k$ | $A$ | $B$ | $C$ | Cutoffs with a miss per period |
|---|---|---|---|---|
| 12 | 1024 | 27 | 40 | Linear loss |
| 13 | 1024 | 27 | 40 | 3789 |
| 14 | 8192 | 243 | 968 | 1581 |
| 15 | 8192 | 243 | 968 | 261 |
| 16 | 65536 | 2187 | 13576 | 93 |
| 17 | 65536 | 2187 | 13576 | 9 |
| 18 | 128 | 9 | 5 | 0 |

**The last return.** Within $9X>128y-5$, exactly the
following pairs have $H_X(y)=18$.
$$
 y=r+2\cdot3^{18}t,\qquad
 2187X=Ay-17950+2187j
$$
for integers $t\ge0$, $j\in\{0,1,2\}$ and a row of the table.

| $r$ | $A$ | First $X$ at $t=j=0$ |
|---|---|---|
| $206023669$ | $65536$ | $6173738982$ |
| $24626849$ | $32768$ | $368986086$ |

For example, at $X=368986086$ the unit $24626849$ first
appears after eighteen returns from $546029461$.
The [proof](_proof.md) gives every missing pair at each
depth from thirteen to seventeen.

On the boundary $9X=128y-5$ all targets
$y=223+2\cdot3^{19}t$ with integer $t\ge0$ satisfy
$H_X(y)>18$. In particular $H_{3171}(223)=\infty$.
All 528 starts in that band reach one without visiting 223.
At $X=3172$ the new start 4757 reaches 223 in one return.

## What it says

If one draws a path from every band start, eighteen arrows
per start suffice to include all the indicated units as
vertices. To include their outgoing arrows, nineteen arrows
per start suffice and are sometimes necessary. At thirteen
returns a single missing unit is the worst possible loss,
whereas at twelve the number missed grows linearly.

## What it does not give

An arrival bound on the union gives no bound on when two
specified starts meet. The progression on the boundary concerns
the first eighteen returns. Only the individual example at
$X=3171$ is followed through the whole orbit here.

## Related results

[[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_index|L15337 counts sites missed even at infinite depth]].
Its positive loss above $9/128$ shows why allowing arbitrarily
many returns cannot increase the guaranteed slope.

## Standing

Recorded at tier 0. Astra authors derived the interval recursion
and the tests on arithmetic progressions. Separate Astra readers
recomputed the exceptions by enumerating all inverse paths.
The proof below uses that direct enumeration. These checks
carry no separate verification grade.

**Dependency roles.** The proof is self-contained. The
[finite checks](evidence/_index.md) certify the interval
comparisons, the exceptional progressions and the small cases.

## How to verify

Read the [proof](_proof.md). From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/evidence/main.py
```

## Roadmap

No mathematical obligation remains for this statement.
