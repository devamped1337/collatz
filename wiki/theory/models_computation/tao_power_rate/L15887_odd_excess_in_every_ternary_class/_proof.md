---
name: theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/_proof
desc: |
  Convolve the inverse counts from a short initial
  depth. Estimate even starts by deleting their first
  step, then sum at the unique upward crossings of
  the height cutoff.
tags: []
sources: []
created: 2026-12-27T03:55:43Z
updated: 2026-12-27T03:55:43Z
---

# theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/_proof

***

Use the notation and signed history assumption of
[[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/_index|L15887]].
The two inputs below concern the full inverse tree.
Its legal steps take $y$ to $2y$, or to $(2y-1)/3$
when $y\equiv2\bmod3$. Both keep positive integers
positive. Write $J_H(x)$ for the number of odd departures
before date $H$.

## 1. Counts in one class

Let $N_{H,k}(t;a,h)$ count $x\ge1$ in class $a\bmod3^h$
with $T^H x=t$ and $J_H(x)=k$. Omit $a,h$ if unrestricted.
Set $p=1/4$, $z=3/4$, and
$$
 A_{H,k}(t)=z^H N_{H,k}(t),\qquad
 b_H(k)=\binom Hk p^k z^{H-k}.
$$
Use zero for impossible counts. Write
$E(H)=\exp(-c_1\ln^2(H+2))$, reducing the absolute
constant $c_1>0$ in successive bounds as needed.

Project the history estimate of
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
onto its last total $k$. This gives
$$
 \sum_k |3^h z^H N_{H,k}(t;a,h)-A_{H,k}(t)|
                         \ll 4^h E(H).                       \tag{3}
$$
Every inverse path extends by an even step. Those whose
leaf is two modulo three also extend by an odd step.
Using (3) with one trit and $z/3=p$ gives
$$
 \sum_k|A_{H+1,k}(t)-zA_{H,k}(t)-pA_{H,k-1}(t)|\ll E(H).
$$
The mass $\sum_k A_{H,k}(t)$ equals $F_0(t)+O(E(H))$
uniformly by
[[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
in shortcut time with derivative zero. Each path with
$k$ odd steps there has weight $3^k p^k z^{H-k}=z^H$.
In particular all masses and $F_0$ are bounded uniformly.
On multiples of three only the all-even word is possible,
so $F_0$ vanishes there.

Fix $K>0$. Suppose $|H-n|,|k-m|\le K\ln^2 n$ in the
range of the statement. Starting at $H_0=\lfloor n^{1/4}\rfloor$,
iterate the recursion. Convolution by a probability
contracts the sum of absolute errors, and
$\sum_{i\ge H_0}E(i)\ll E(n)$ with a reduced exponent.
Hence
$$
 A_{H,k}(t)=\sum_{i=0}^{H_0}A_{H_0,i}(t)
                         b_{H-H_0}(k-i)+O(E(n)).
$$
Uniformly over $i$ in this sum,
$b_{H-H_0}(k-i)=(1+o(1))b_n(m)$. Indeed deleting a
success or failure at parameters $(l,j)$ multiplies
the probability by $j/(lp)$ or $(l-j)/(lz)$ respectively.
Adjust the two counts separately, using reciprocal factors
for additions. All intermediate counts differ from their
means by $O(\sqrt n\ln n)$ and the lengths are comparable
to $n$. The sum of absolute log changes is
$O((H_0+K\ln^2 n)\ln n/\sqrt n)=o(1)$.

Stirling's formula gives
$b_n(m)\gg n^{-1/2}\exp(-C c^2\ln^2 n)$ for an absolute
$C$, by the quadratic bound on relative entropy near $p$.
Choose $c$ small enough that $4^h E(n)=o(b_n(m))$.
By (3) we conclude
$$
 N_{H,k}(t;a,h)
       =3^{-h}z^{-H}b_n(m)(F_0(t)+o(1)).
$$
The error inside the parentheses is absolute and uniform
in $t$ and $a$. The same estimate holds with $H-1$.
Even starts are twice the starts counted one step
earlier in class $2^{-1}a$ at unchanged odd count.
Thus even minus odd at the specified pair is
$$
 \begin{aligned}
  &2N_{H-1,k}(t;2^{-1}a,h)-N_{H,k}(t;a,h)\\
  &\qquad=3^{-h}z^{-H}b_n(m)
                    \left(\tfrac12 F_0(t)+o(1)\right),        \tag{4}
 \end{aligned}
$$
since $2z-1=1/2$.

## 2. Crossing the cutoff

Write $Q_m(x)=(2/3)^m U^m(x)$. Since
$U(2^i w)=2^i T(w)$ for odd $w$, $Q_m(x)$ is $x$
times the product of $1+1/(3w)$ at the first $m$ odd
departure sites $w$, with repetitions. At shortcut
date $H$ the accumulated height is $2^H3^{-k}t$,
where $t=T^H x$ and $k=J_H(x)$. It stays fixed at even
sites and increases to $2^H3^{-k}(t+1/3)$ at odd sites.

The cutoff on $Q_m$ is $Y=\rho2^n/3^m$. Begin with all
$x\le Y$ in the chosen class. Their signed sum has
absolute value at most one by alternation since $3^h$
is odd. A deletion occurs at the unique crossing with
$k<m$ and odd $t$ satisfying
$$
 t\le\rho 2^r/3^d<t+1/3,\qquad r=n-H,\quad d=m-k.
$$
Necessarily $r\ge1$ since $\rho<2$ and $d\ge1$.
Conversely every start counted at this pair is deleted
there by monotonicity. Thus each deletion contributes
even minus odd to the change in the signed sum.

For each $r$ there are $O(r)$ possible $d$ since
$3^d\le\rho 2^r$. For $r\le K\ln^2 n$ and large $n$
all these pairs have $H\ge1$ and $0\le k\le H$.
Apply (4), increasing the fixed window constant if
needed. After dividing by $3^{-h}z^{-n}b_n(m)$, the
main terms give (1) through this cutoff and their
errors sum to $o(1)$ by $\sum_r r z^r<\infty$.

The remaining pairs, including possible crossings at
date zero, cost at most
$$
                O\left(z^{-n}\sum_{r>K\ln^2 n} r z^r\right)
$$
before division, by the unrestricted mass bound. Choose
$K$ sufficiently large that this is negligible after
division, using $h\le c\ln^2 n$ and the lower bound for
$b_n(m)$. The initial alternating sum is negligible too.
The series in (1) converges uniformly by the same summable
majorant, and $z^{-n}b_n(m)=3^{-m}\binom nm$. This proves
(2).

Finally, the pairs $(5,3),(3,2),(1,1)$ give $t=1$ on
$[1,9/8)$, $[9/8,3/2)$, and $[3/2,2)$ respectively,
including the left edges. Since $F_0$ is nonnegative
and $F_0(1)>0$ by L15076, (1) is at least
$z^5 F_0(1)/2$ throughout.
