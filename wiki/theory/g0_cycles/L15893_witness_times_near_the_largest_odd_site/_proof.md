---
name: theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/_proof
desc: |
  Group the ranks after the maximum into short arcs.
  Shorten the code by the diameter saving, count shapes
  across all groups, and stop each backward comparison
  by parity at the maximum.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/_proof

***

For [L15893](_index.md) we use the estimates in the
[[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_proof|proof of L15892]]
with a shorter code and a smaller selection on each arc.
The [[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|shape bound of L15883]]
uses the full interval even here.

## 1. Terminal groups

Let $x_i$ be the odd site at date $i$ relative to $x_0=X$.
Take the ranks in $[0,K)$ of the next
$T=\lfloor K^{1-\mu}\rfloor$ sites $x_1,\ldots,x_T$.
These are distinct. Partition $[0,K)$ into at most
$2K^\eta$ intervals of length at most $K^{1-\eta}$.
Put $w=1-\mu-\eta>0$. In each interval form disjoint
groups of $\lfloor K^w/8\rfloor$ ranks, dropping any
remainder. At most $K^{1-\mu}/4$ ranks are lost.
Hence there are $\asymp K^\eta$ groups. Count all
proper rectangles within each group, writing $F$ for
their total.

Use $t=\lceil\log_3(100mK^{-\eta})\rceil$ preceding
departures in each group. Here $\beta-\eta>1$.
The cuts at wraps keep at least a fraction $1/(t+2)$
in a cell. By the rank profile (2) of L15892 within
the terminal octave, the diameter there is at most
$$
        8m(\ln 2)K^{-\eta}+O(K)<10mK^{-\eta}.
$$
Thus the shortened ternary modulus still determines
the terminal difference. This is the positive $\eta$
case of Sections 1–2 there. It does not require that
the terminal group contain all ranks on its arc.

With $\theta=\log_2 3$, take the upper bounds of L15892,
Section 5, as follows.

| $S_0$ | $\xi$ | $D/\theta<$ | $E/\theta<$ | $C/\theta<$ |
| ---: | ---: | ---: | ---: | ---: |
| 4.20 | .80 | .306388512 | .659307570 | .863476843 |
| 4.22 | .90 | .311314531 | .660078169 | .868629124 |
| 4.24 | .80 | .311376934 | .663654483 | .871434357 |
| 4.26 | .80 | .313853524 | .665812585 | .875385007 |
| 4.264 | .792 | .314168394 | .666347649 | .876087512 |

The inequalities
$$
 w>(3-\eta)D/\theta,\qquad
 2w-(3-\eta)E/\theta>.0005
$$
hold in every row. Hence (6) there holds throughout
the height range. By the uniform lower bound (7) there,
summing the counts over the groups gives
$$
       F\ge K^{f-o(1)},\qquad
       f=4w+\eta-(\beta-\eta)C/\theta .
 \tag{1}
$$

## 2. Gaps with disjoint translates

The sorted offsets $(0,b,c,d)$ of every rectangle have
$d\le K^{1-\eta}$ and satisfy
$$
       |1-2^{b/K}-2^{c/K}+2^{d/K}|\ll K/m
$$
with a single constant by the uniform profile of L15892.
Apply L15883 at $\kappa=0$ with $d$ there equal to the
radius exponent $57/35$ on its uniform Bourgain input.
There are at most $K^{J+o(1)}$ shapes in total for
$J=\max(48/35,4-\beta)$. No factor counting the groups
is needed.

Use the first mismatch and the coloring of Sections 6–7
of L15892, keeping both orientations of the ratio.
A color records offsets, witness positions, and orientation
across all groups. Each window uses ranks from the same
lap. Distinct rectangles of one shape have distinct
translating ranks, and a translate meets at most sixteen
including itself. Thus colors with at most $K^a$ disjoint
translates account for $O(K^{J+a+o(1)})$ rectangles.

In each row [rational substitution](evidence/_index.md)
at $\beta=7/3,3$ gives
$$
 f>J+a,\qquad
 \min\{(f-1+\mu)/2,\ f-4+\mu+\beta\}>g.
$$
These are separate affine inequalities, so hold on the
whole interval. The discarded colors therefore cost $o(F)$.
Let $B$ be the set of positive rank gaps on the selected
witness edges of all remaining rectangles. Use (11)
of L15892 with the full $F$ in (1), indexing differences
by their groups as well as their values. The groups contain
at most $T$ ranks in total. Thus
$$
           K^{f-o(1)}\ll K^{1-\mu}|B|
                             \left(|B|+K^{3-\beta+o(1)}\right).
$$
The two strict comparisons with $g$ give $|B|>K^g$
eventually. For every such gap, some color supplies
more than $K^a$ disjoint translates.

## 3. Time and size of the witnesses

Take any counted rectangle. Let its smallest rank have
odd site $x_i$ at the terminal date, $1\le i\le T$.
Translate the four ranks by $-iA$. The smallest then
has odd part $X$. Multiply all four lifts by a common
power of two to make this smallest one equal $X$.
Each other lift is strictly larger than $X$ with odd
part at most $X$. Its dyadic multiplier must therefore
be an integer at least two. The equality of pair sums
fails by parity. The first mismatch is consequently
between one and $i$ steps back, inclusive. All four odd
sites there have dates in $[-T,T]$.

At the mismatch all label ratios are $1+O(K^{-\eta})$
by (2) of L15892 since the rank span is at most
$K^{1-\eta}$ and $K/m=o(K^{-\eta})$. On the witness
edge the mark ratio is four. Division by the marks
therefore gives larger to smaller odd site ratio
$4+O(K^{-\eta})$.

Finally the rank of $x_j$ modulo $K$ is the rank of
$X$ plus $jA$. Thus a positive witness gap $h$ and
the absolute time difference $d'$ of its endpoints
satisfy $h\equiv\pm A d'\pmod K$. Both $h$ and
$d'$ are positive and less than $K/2$ eventually,
since $d'\le2T$ and $h\le K^{1-\eta}$. Coprimality
in (1) of L15892 makes $d'$ unique for $h$, and the
same congruence makes $h$ unique for $d'$. This gives
the promised time differences, common within each
selected color even when the mismatch dates differ.
