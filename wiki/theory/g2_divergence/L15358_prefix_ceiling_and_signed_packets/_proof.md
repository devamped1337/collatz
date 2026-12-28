---
name: theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/_proof
desc: |
  Average the last free octal frequency digit at each branch.
  In a packet, count the differences on the opposite side of
  zero by fixing successive blocks of three binary digits.
created: 2026-12-26T05:30:34Z
updated: 2026-12-26T05:30:34Z
---

# theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/_proof

***

For [[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/_index|L15358]] we use only
the binomial theorem, finite Fourier sums, and elementary inequalities.
Write $e(x)=\exp(2\pi i x)$.

## Logarithm increments

For $i\ge1$ write $9^{8^{i-1}}=1+8^i h_i$. Raising to the eighth
power gives $h_1=1$, $h_2\equiv5\bmod8$, and
$h_{i+1}\equiv h_i\bmod8$ for $i\ge2$. More generally
$v_2(9^b-1)=3+v_2(b)$ for positive $b$, by repeated squaring
and then taking an odd power. Thus 9 has order $N=8^{n-1}$
modulo $8^n$ and generates the entire group of residues 1 modulo 8.

At a first disagreement at index $i$, the two starting residues
differ by $8^i$ times an odd unit. Their logarithms therefore differ
by a number of exact valuation $3(i-1)$. This gives injectivity
and fixes the common low digits of the logarithms at every prefix.
For a change from 0 to 1 at index $n-1$ the ratio of the starting
residues is $1+8^{n-1}\bmod 8^n$, since both denominators and
the common leading numerator are 1 modulo 8. The log increment
is $5N/8\bmod N$ by $h_{n-1}^{-1}\equiv5\bmod8$.

## Averaging over the primitive class

Set $\zeta=e(1/8)$. For any complex $u,v$,
$$
 \frac18\sum_{j=0}^7 |u+\zeta^jv|\ \ge\ \gamma (|u|+|v|),
 \qquad \gamma=\frac18\cot(\pi/16).
$$
Indeed, at fixed $s=|u|+|v|$ and relative angle $\theta$ the
squared modulus is $s^2-4|uv|\sin^2(\theta/2)$. It is smallest
at equal magnitudes, simultaneously for all eight angles.
The resulting mean divided by $s>0$ is an average of absolute
cosines with arguments spaced by $\pi/8$. It is concave between
consecutive zeros of individual cosines. At any such zero it is
$\sum_{j=0}^7\sin(\pi j/8)/8=\gamma$ by the geometric sum.
The case $s=0$ is immediate.

Fix a prefix through index $m-1$. Put $k=n-m$. Subtract one
common logarithm and divide all differences by $8^{m-1}$,
leaving residues modulo $8^k$. This removes only a common phase
from the conditional Fourier average. Frequencies reduce uniformly
from the class $3\bmod8$ modulo $N$ to the same class modulo $8^k$.
For $k=1$ the last-bit shift gives magnitude
$|\cos(15\pi/8)|=\cos(\pi/8)$ throughout this class.

For $k\ge2$, fix $t\bmod 8^{k-1}$ and average its eight lifts.
Each child has a fixed residue modulo 8 in the reduced chart.
These two residues differ by an odd number. Thus each child sum
acquires a common phase under a lift, and their relative phase
runs through the eight rotations. For the two normalized child
sums $u,v$ the parent average magnitude over the lifts is at least
$\gamma(|u|+|v|)/2$. After subtracting the child residue and
dividing by 8, each child uses exactly the next smaller chart.
Induction gives the claimed class mean for every prefix.

Averaging over prefixes commutes with the frequency average, so
at least one frequency has $T_m(t)\ge\cos(\pi/8)\gamma^{k-1}$.
For $m=\lceil n/3\rceil$, $k=2n/3+O(1)$ and $\log N=(n-1)\log8$.
Taking logarithms gives the ceiling on $\sigma$. Its strict
comparison with $1/6$ is equivalent to $\gamma>8^{-1/4}$.
Indeed $\gamma>5/8$ follows from
$\cot(\pi/16)=\cot(\pi/8)+\csc(\pi/8)
=1+\sqrt2+\sqrt{4+2\sqrt2}>5$ by squaring.

The same asymptotic ceiling holds after the stated deletion.
Write $T_m$ as the sum over prefixes of the moduli of the
unnormalized inner sums, divided by $2^{n-1}$. Deleting the
$2^{\lfloor n/2\rfloor}$ constant tails lowers this by at most
$2^{\lfloor n/2\rfloor-(n-1)}$. This is little-oh of
$\gamma^{k-1}$ at the third split by the strict comparison above.
Dividing instead by the smaller retained count only increases the
result.

## Real signed sums

For $d\equiv0\bmod J$ the geometric average is zero unless $d=0$,
when it is one. For $0<c<J$ and $d\equiv c\bmod J$,
$$
 e(-c/(2J))D_R(d)
 =\frac{\sin(\pi c/J)}{R}\bigl(\cot(\pi d/N)-i\bigr).
$$
This follows from $(1-e(c/J))/(R(1-e(d/N)))$ for either sign of
$d$. On $0<x\le\pi/2$, $1/x-\cot x$ increases from 0 to $2/\pi$,
since its derivative is $\csc^2 x-1/x^2\ge0$. Reflect by oddness
at negative arguments, including the possible endpoint $-N/2$ in
the centered difference interval. Replacing the cotangent by its
pole and dropping the imaginary part therefore costs at most
$(1+2/\pi)/R$ per pair. Summing these vector errors by the triangle
inequality gives the stated bound, with no orthogonality assumption
between parts of a class.

## A close difference

Suppose $d_0$ has multiplicity $L\ge1$. If $d_0=0$ then
$Z_0=W_0=L$. Otherwise put $\delta=|d_0|/J\le1/(25|B|)$.
After the phase rotation project onto the real axis with sign
$\operatorname{sgn}(d_0)$. Each central copy contributes
$$
 \frac{\sin(\pi\delta)}{\pi\delta}
 \frac{\pi\delta}{R}\cot(\pi\delta/R)
 \ \ge\ 1-\frac23\pi^2\delta^2.
$$
Use $\sin x/x\ge1-x^2/6$ and $x\cot x\ge\cos x\ge1-x^2/2$
in this small positive range. The pole version omits the second
factor and has the same lower bound.

Only a difference $d_0+qJ$ of opposite sign can lower this
projection. Here $q$ is a nonzero integer of one specified sign.
For either vector its cost is at most
$\delta/((1-\delta)|q|)$ by $|\cot x|\le1/|x|$ in the centered
range and $\sin(\pi\delta)\le\pi\delta$.

Fix a target $b\in B$. In the range
$8^r\le |q|<8^{r+1}$, $r\ge0$, at most $2^{r+1}$ pairs with
that target can have this sign of $q$. In fact, the logarithms
are fixed modulo $J$ by the class and $b$. Increasing the number
of prescribed low bits by $3(r+1)$ allows at most $r+1$ additional
binary choices. The possible first-disagreement valuations
$3(i-1)$ are spaced by three, with the lower endpoint of the
added range included and its upper endpoint excluded. The $q$ values
are distinct modulo $8^{r+1}$ in the indicated range of one sign,
so these choices distinguish all the pairs. If $J8^{r+1}>N$,
the remaining choices already distinguish the full logarithms.

Summing the adverse terms gives at most
$$
 \frac{|B|\delta}{1-\delta}
 \sum_{r\ge0}\frac{2^{r+1}}{8^r}
 =\frac{8|B|\delta}{3(1-\delta)}.
$$
Using $\pi^2<10$ and $L\ge1$, the projection divided by $L$ is
at least $1-20/(3\cdot25^2)-8/(3\cdot24)=988/1125>7/8$.
Two close pairs either have the same difference or occupy distinct
classes because the entire close interval has width less than J.
In the latter case $2(7/8)^2>1$. In the former $L\ge2$ suffices.
For a single difference with $|B|\delta=o(1)$ the projection
bound is at least $1-o(1)$.
