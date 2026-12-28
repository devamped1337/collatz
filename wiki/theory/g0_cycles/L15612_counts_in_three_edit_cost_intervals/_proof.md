---
name: theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_proof
desc: |
  Separated changes in two schedules give many distinct primitive
  words. A coset bound supplies the matching upper estimates in three
  intervals.
tags: []
sources: []
created: 2026-12-26T19:33:26Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_proof

***

We prove
[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_index|L15612]].
Use
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]]
for the lower bounds and
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]]
for the upper bounds. First take two changes per schedule, then vary
the number in the second schedule.

Let $T(x)=x/2$ for even numerator and $T(x)=(3x+1)/2$ for odd
numerator, on rationals of odd denominator. A binary word W of
length n and weight k gives a periodic point
$$
x_W=\frac{\sum_{i:w_i=1} 2^i3^{\sum_{j>i} w_j}}{2^n-3^k},
\qquad b=b(W)=\operatorname{den}(x_W),
$$
where the first exponent index is zero and the denominator is taken
in lowest terms. The fixed point equation modulo two, followed by
rotation, gives the required parities. Distinct primitive words up
to rotation correspond to distinct cycles of least period n, and b
is constant around the cycle.

Fix a mixed binary word B. Let U be its primitive root, $l=|U|$,
$h=k(U)/l$, and
$$
\beta=\max(\log 2,h\log 3),\qquad \xi=\log3-1 .
$$
Use natural logarithms. Let $d=d_B(W)$ be the least number of
single-letter substitutions, deletions and insertions turning a
cyclic rotation into a power of B, including the empty power. Write
$C_B(W)=d\log b/n$. Take any $0<\alpha<1$ and $8\beta\le t<9\beta$.
Let $\nu=2$ if $t=8\beta$ and $\nu=1$ otherwise. Fix $0<s<\nu\xi$.
Put $H=(\log n)^\alpha$. Then for almost every multiple n of l the
number of cycles of least period n satisfying
$$
H/\log H\le\log d\le H,\qquad
|C_B(W)-t|\le H^{-s}   \tag{1}
$$
is $n^{3+o(1)}$.

## Four free positions give the matching lower bound

**Proof.** Let $n=lm$, and let m range over $(X/2,X]$. Put
$H_0=(\log X)^\alpha$, so $H/H_0\to1$ uniformly. Set
$G(z)=2\beta(2+e^z+e^{-z})$ and take $z\ge0$ with $G(z)=t$. Choose
$s/\nu<\sigma<\xi$. Apply
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]]
with scale $H_0/2$ and width parameter $(\log H_0)/4$. Apart from
$o(X)$ exceptions there are coprime $u>v>1$ with $uv\mid m$ and
$$
\frac{2H_0}{\log H_0}\le\log u,\log v\le\frac{H_0}{2},
\qquad |\log(u/v)-z|\le(H_0/2)^{-\sigma}.
$$
When $z=0$ we may interchange u and v. For each such m fix just one
pair. Put $g=m/(uv)$, $P=gv$, $Q=gu$. In particular $g=m^{1-o(1)}$.

Start with m copies of U numbered from zero. Fix a zero position and
a one position within U. Choose integers
$$
r_i\in[(2i-1)g/10,2ig/10],\qquad 1\le i\le4.
$$
In copies indexed $r_1\bmod P$ change the chosen zero to one, and in
copies indexed $r_2\bmod P$ change the chosen one to zero. Use the
same two changes at $r_3,r_4$ respectively modulo Q. Call the result
W. The changed letters are at least $g/10$ copies apart in index,
and their number is $2(u+v)$. The distance to powers of U is between
$2(u+v)-1$ and $2(u+v)$ for large X. Indeed use the disjoint
intervals of three copies centered at the changes. At most one is
split by a rotation, and an intact interval requires at least one
edit since a whole unchanged neighbor fixes the phase. Thus
$$
d_B(W)=2(u+v)+O_B(1).   \tag{2}
$$

A cyclic period must be a multiple of l, since an unaligned shift of
the baseline differs at least once per copy while $4(u+v)=o(m)$. In
copy units a period preserves the change sets and their types.
Modulo g the four occupied residues are distinguished by the changed
letter and the count, either u or v. Each is therefore fixed.
Preservation of the individual classes forces divisibility by P and
Q, hence by m. This proves primitivity. Distinct tuples $(r_i)$ give
different words, read from their changes to the fixed baseline.
There are $\gg g^4$ tuples and at most n rotations per cycle, giving
at least $n^{3-o(1)}$ cycles.

It remains to verify the cost. Write $D'_j=|2^{lj}-3^{k(U)j}|$. The
two changes of the first schedule lie in one interval of length at
most $lg$ in each P copies. Regard the entire interval between its
first and last changed letters as one replacement of fixed length
and weight. The same holds for the Q schedule. These intervals are
disjoint even where both schedules occur in the same g copies.
Therefore the two changes of fixed point from $x_U$ add exactly by
weight-preserving superposition, since each replacement preserves
the coefficients outside its own interval.

In a single P period the unreduced numerator difference is the
difference of the local numerators of the two interval words, times
powers of two and three. Indeed all letters outside the interval
have unchanged contributions. The local difference is nonzero, since
distinct words of the same length and weight have distinct fixed
points by parity. Its absolute value is at most $\exp(O_B(g))$ by
the length bound. As $D'_P$ is prime to six, the first change of
fixed point has denominator dividing $D'_P$ with logarithmic loss at
most $O_B(g)$. The other loses at most $O_B(g)$ in $D'_Q$. The
common gcd of these moduli is $D'_g$, also of logarithmic size
$O_B(g)$. For two rationals of denominators b and c their sum has
denominator at least $bc/\gcd(b,c)^2$, by retaining every unequal
valuation. Addition of $x_U$ costs at most its fixed denominator as
a factor. It follows that
$$
\log b(W)=l\beta(P+Q)+O_B(g),\qquad
C_B(W)=G(\log(u/v))+O_B(1/v)
$$
by (2). Since G has a quadratic minimum at zero and positive
derivative on the positive axis,
$|C_B(W)-t|\ll_{B,t} H_0^{-\nu\sigma}+1/v=o(H^{-s})$. The bounds on
the edit logarithm follow from (2). This proves the assertion on
each dyadic interval, hence in relative density by summation.

## Two further intervals with exact exponents

We can use more positions in one schedule without increasing its
period. This gives two further ranges where the exponent is
determined, and bounds close to one another at large costs.

**General construction.** For an integer $j\ge2$ put
$$
T_j=\beta(\sqrt{j}+\sqrt2)^2,\qquad
U_j=\beta(\sqrt{j+2}+1)^2 .
$$
For every fixed $t\ge T_j$, take $\nu=2$ at $T_j$ and $\nu=1$ above
it. For $0<\alpha<1$ and $0<s<\nu\xi$ the number of cycles
satisfying (1) is at least $n^{j+1-o(1)}$ for almost all multiples
of l. For $T_j\le t<U_j$ it is $n^{j+1+o(1)}$. The latter intervals
are nonempty exactly for $j=2,3,4$.

**Proof.** Use the notation of the preceding proof. Take the
two-edit schedule in the u copies of the P period and use j edits in
the v copies of the Q period. We describe the construction in the
source word $U^m$, in copy units. Within the first g copies choose
$j+2$ positions $r_i$ in increasing order in $(g/8,3g/8)$. Require
each to belong to its own fixed subinterval after division by g, the
closed subintervals of positive length being disjoint and in
increasing order. Each choice thus has $\gg_j g$ options
independently. Use the first two positions for the P schedule and
the rest for the Q schedule, repeated as before.

In the first schedule change a zero to a one and a one to a zero. In
the other schedule use such pairs if j is even. If j is odd start
instead with three edits in three separate copies. Insert a zero at
the start of the first copy, change a zero to one in the second and
delete a one in the third. Use pairs of opposite substitutions for
any remaining edits. The locations within U are fixed. Each schedule
preserves the length and weight of its entire replacement interval.
For odd j intermediate letters are displaced by one place, and after
the third edit the displacement is zero. Since both whole intervals
are disjoint within g copies, the same superposition and denominator
bounds hold as in the four-position construction above. A local
replacement must be nontrivial, as also follows from the next
argument.

## Detecting the edits intrinsically

Form the cyclic set
$$
\mathcal D(W)=\{i:w_i\ne w_{i+l}\}.
$$
Each edit produces a nonempty group of such indices within $2l+2$
letters of its position in the source word. Outside these
neighborhoods the word is locally l-periodic, since the displacement
is constant between edits. A substitution causes a disagreement with
the letter one period earlier. At an insertion or deletion, the two
sufficiently long unchanged sides have phases differing by one. If
every comparison across the edit agreed, the two sides would have
the same phase by primitivity of U. More explicitly, with p the
first affected letter in output coordinates, compare the length-l
blocks starting at $p-2l$ and $p+l$. They are distinct rotations of
U, since $l\ge2$. Equality in all comparisons at distance l between
them would make the blocks equal.

Group consecutive indices of $\mathcal D(W)$ separated by at most
$5l+5$ letters. For large g this gives exactly one group per edit,
the different edit positions being separated by $\gg_j g$ copies.
Take the first index of each group in cyclic order, meaning the
member following the long gap. Its residue modulo $lg$ has the form
$lr_i+O_B(1)$, the same on each repetition of that edit, because the
local letter pattern and accumulated displacement there are
identical on all repetitions. The $j+2$ residues are distinct and
lie in an arc shorter than half the circle.

Any period preserves this residue set. A nonempty finite set in an
arc shorter than half the circle cannot be invariant under a nonzero
translation, since it would contain a full equally spaced orbit of
size at least two. Thus every period is divisible by $lg$. Within
each residue the first indices form a single class modulo $lP$ or
$lQ$, as appropriate. Every period is therefore a multiple of both,
proving primitivity. The residue list recovers the $r_i$ up to
$O_{B,j}(1)$ possibilities for the tuple, since the subintervals are
separated. Consequently the number of different cycles is bounded
below by a positive constant times $g^{j+2}/n=n^{j+1-o(1)}$.

From each group take one disagreement interval $[i,i+l]$. These
intervals are disjoint and at most one is split by a rotation cut.
Each intact interval requires at least one edit internally to become
part of a power of U. Together with the reverse edit sequence this
gives $d_B(W)=2u+jv+O_B(1)$.

## Choosing the ratio

The denominator bound now gives, for $z'=\log(u/v)$,
$$
C_B(W)=G_j(z')+O_{B,j}(1/v),\qquad
G_j(z')=\beta(2+j+2e^{z'}+j e^{-z'}).
$$
This function has a quadratic minimum $T_j$ at
$z_j=\tfrac12\log(j/2)\ge0$. Choose $z\ge z_j$ such that $G_j(z)=t$
and apply the same factor-pair argument as before. The cost error is
$o(H^{-s})$ and the edit distance satisfies the required bounds. For
$t<U_j$ take $t<A<U_j$ in
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]],
giving $J\le j+2$. Dyadic summation over the distances in (1), which
are $n^{o(1)}$, gives the matching upper exponent $j+1$. Finally
$T_j<U_j$ is equivalent to $\sqrt2-1<\sqrt{j+2}-\sqrt j$, true
precisely for $2\le j\le4$ among the indices considered.
