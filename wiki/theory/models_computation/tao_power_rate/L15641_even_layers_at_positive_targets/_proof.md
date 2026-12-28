---
name: theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/_proof
desc: |
  Change the sign of the inverse coordinate, stop the
  spacing argument at the last available depth, and
  charge all remaining thresholds at that depth. Split
  off the trailing odd departures of a general visit.
tags: []
sources: []
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/_proof

***

For [[theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/_index|L15641]]
use the spacing, lower table, and uniform score bound of the
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof|proof of L15640, Sections 2–5]].

## 1. Final even departure

Let $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
For a target $y\ge1$ and odd budget $j\in\{0,1,\ldots,\infty\}$
count first the histories with exactly $d$ even departures,
at most $j$ odd departures, and final departure even.
Write $B_y(d,j)$ for this count, using just the empty history
at $d=0$.

From a site $x$, undoing one even departure and then $i$ odd
departures gives
$$
               -1+(2/3)^i(2x+1).
$$
Indeed undoing an odd step multiplies the site plus one by
$2/3$. Every $i$ from zero through $\min(b,v_3(2x+1))$
works at remaining budget $b$, and no larger $i$ does.
The new site is positive since for $i\ge1$ the term before
subtracting one is at least $2^i$. At fixed $d\ge1$ the start
determines the date of the $d$th even departure, hence the whole
history. In particular, different paths at this depth stay distinct
even if some histories visit $y$ before the specified terminal date.

With $w=-(2x+1)$ the children are exactly (1) of L15640.
Thus (2) and (3) there apply whenever the distance $\ell$ is
available. The proof of (2) compares positive sums $P_r$ and
uses no sign restriction on $w$. Also $V_d(-(2y+1),j)\le0$
for all $d\ge24$ by the uniform bound at distance 24 and
the positive summation operator. It remains to check the
two payments in (7) there. The root can now be large.

## 2. The remaining thresholds

Assume
$$
 d\ge40,\qquad s=\lfloor(d-40)/25\rfloor,\qquad
 \log_3(2y+1)\le 6\cdot2804^s/(1+s).                        \tag{1}
$$
At each depth $n=d,d-2$ put $a=\lfloor(n-38)/25\rfloor$.
Then $a\ge s\ge0$. Use all the rows of the lower table and
the concatenated blocks through index $a$. All distances
are at most $n$. For the remaining thresholds $t\ge55+17a$
reuse the last distance $\ell=38+25a$ with
$G=437223\cdot2804^a$. The allowance $23+17a$ still leaves
positive budget. The numerator in the spacing bound is at
most $1+16\ell=609+400a$.

Each block at most doubles the site, so
$|w|\le 2^n(2y+1)$. Since $n\le62+25a$, one has
$n\log_3 2<40+16a$. Thus the number of remaining integer
thresholds with any contribution is at most $\log_3(2y+1)$.
Their total coefficient in front of $Z_n$ is bounded by
$$
 \frac{(609+400a)\log_3(2y+1)}{437223\cdot2804^a}
        \le\frac{3654}{437223}<\frac{9}{1000}.
$$
Here $2804^a/(1+a)$ increases with $a$. The two coefficients
in (5) of L15640 therefore stay below $1/8$ and $4/5$,
respectively. In particular the calculation of (7) there gives
$$
 40 B_y(d+1,j)-75 B_y(d,j)\le V_d(-(2y+1),j)\le0.           \tag{2}
$$

## 3. All terminal visits

Now let $C_y(d,j)$ count all histories, allowing different
durations from the same start. The trailing run of odd departures
has length between zero and $\min(j,v_3(y+1))$. Removing it gives
$$
 C_y(d,j)=\sum_{i=0}^{\min(j,v_3(y+1))}
            B_{-1+(2/3)^i(y+1)}(d,j-i).
$$
Every target on the right is in $[1,y]$. Each sum is finite
even at unlimited budget, by the finite branching at every site.
Use (2) with the original $d$ for each term. Condition (1)
holds at every resulting target. This proves
$8C_y(d+1,j)\le15C_y(d,j)$.

The depth restriction matters. At $y=1$ and budget three
the starts for $d=2$ are $1,2,4$ and for $d=3$ are
$1,2,3,4,5,8$, each at one duration. These lists can be
checked by forward iteration through $d+3$ steps on
$[1,2^d]$, the entire possible range since the odd forward
steps increase the site.
