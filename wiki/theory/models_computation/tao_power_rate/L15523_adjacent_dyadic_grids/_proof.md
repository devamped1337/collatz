---
name: theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof
desc: |
  Fold the signed weights over one period, split the first
  parity, and telescope the resulting count tests with
  uniform control near both endpoints.
tags: []
sources: []
created: 2026-12-26T11:19:58Z
updated: 2026-12-26T11:19:58Z
---

# theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_index|the adjacent grid comparison]].
We use the count bound and invariant mean of L15521 at
offset one, and the support and density assertions of L13778.

## 1. Two operations on the kernel

At an integer $K$ is zero. Center a nonintegral argument
so $0<|t|\le1/2$. Pairing opposite indices gives
$$
 K(t)=\frac1{|t|}+\sum_{h\ge1}
       \left(\frac1{h+t}+\frac1{h-t}-\frac2h\right).
$$
The unmatched endpoint at radius $R$ costs $O(1/R)$.
Each paired term and its derivative are $O(h^{-3})$ uniformly
on $[-1/2,1/2]$. The paired sum is zero at $t=0$. By the
Taylor expansion of sine, $P(t)-1/|t|$ tends to zero with
bounded one-sided derivatives. Hence $P-K$ is Lipschitz on
the whole circle. Its average over any translate of a grid
of mesh $2^{-i}$ differs from its integral by $O(2^{-i})$.
In particular
$$
 n(G_n(i)-F_n(i))=\int_0^1(P-K)(t)\,dt+O(2^{-i}).               \tag{6}
$$

For any integer $D\ge1$, grouping the defining sums using
$Dh-a$ for $0\le a<D$ gives
$$
 \frac1D\sum_{a=0}^{D-1} K(t-a/D)=K(Dt)+2\ln D.                 \tag{7}
$$
The radius increases from $R$ to $DR$. The harmonic
subtractions differ by $2\sum_{R<h\le DR}1/h\to2\ln D$,
and the same zero denominator is omitted on both sides.

For (5), cut the sum in the class $r$ at $|y|\le3BR$.
In the first term change variables to $x=(2y-1)/3$. The
permitted $x$ are precisely the integers in $u\bmod 2B$ with
$|x|\le2BR$. Indeed $x$ is odd, so the shift by $1/3$ in
the bound on $x$ changes neither endpoint. The weight is
$2/|x|$. Write $K_R$ for the finite expression defining $K$,
and $h_R=\sum_{l=1}^R1/l$. The sum at this cutoff is
$$
 \frac{K_R(u/(2B))-K_{3R}(r/B)-2(h_{3R}-h_R)}{B}.              \tag{8}
$$
This includes $r=0$, where only the zero denominator is
removed from the subtracted sum. The gap between consecutive
cutoffs costs $O_B(1/R)$, so the full limit is (5).

## 2. Prefixes and the first parity

Two starts differing by $2^t v$ have the same first $t$
parities and their endpoints differ by $3^{J_t}v$. This
follows at once by induction. For $v=1$ the next parity
changes. Thus parity words of length $t$ correspond bijectively
to residues modulo $2^t$, starting with the empty word.

Put $m=n-i$. The number of balanced extensions of the prefix
at $s\bmod2^m$ is $2^i p_i(k-J_m(s))$. By (7),
$$
 n F_n(i)=2i\ln2+
    \frac1{2^m p}\sum_{s\bmod2^m} K(s/2^m)p_i(k-J_m(s)).      \tag{9}
$$
In particular $F_n(n)=2\ln2$. A pole requires $s=0$, hence
$m$ initial zeros. This is impossible for $i<k$.

For $m\ge1$ set $j=m-1$, $B=2^j$. The even and odd residues
above $r\bmod B$ after the first step are $2r$ and the $u$
of (5). Their counts are $J_j(r)$ and $1+J_j(r)$.
Subtract (9) at $i+1$, using
$2p_{i+1}(a)=p_i(a)+p_i(a-1)$. The even coefficient cancels,
leaving
$$
 2p\big(n(F_n(i)-F_n(i+1))+2\ln2\big)
 =\frac1B\sum_{r\bmod B}
   \big(K(u/(2B))-K(r/B)\big)p_i(k-1-J_j(r)).
$$
The mean of the binomial factor over $r$ equals
$p_{i+j}(k-1)=p_{n-1}(k-1)=p$ by balance. Substitute (5) to
obtain (4). Equivalently, summing to the endpoint gives
$$
 F_n(i)=\ln3+\lambda\,\frac in+
 \frac1{2np}\sum_{j=0}^{n-1-i}\sum_{y\ne0}
              w(y)p_{n-1-j}(k-1-J_j(y)).                      \tag{10}
$$
At $i=n$ the double sum is empty.

## 3. The two limits

For any $j\ge0$ and $|g|\le1$,
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (2)]]
at offset one, summed over octaves with exponent $A+2$,
gives
$$
 \left|\sum_{|y|>2^b} w(y)g(J_j(y))\right|
                         \ll_A (1+b)^{-A}\qquad(b\ge1).       \tag{11}
$$
This is uniform in $j$ and $g$. For short dates the test
uses only the count. In particular the full sum is bounded.
The invariant mean in L15521 (3) gives
$$
 \sum_{y\ne0} w(y)[y\text{ reaches one}]=\lambda d_1,\qquad
 \sum_{y\ne0} w(y)=2\lambda .                                  \tag{12}
$$
The negative inputs stay negative. The constant function
has mean two with the symmetric sum divided by $X$.

Divide the right side of (4) by $b_i$. The doubled displacement
of the atom is
$$
 2(k-1-J_j(y))-i=-(2J_j(y)-j+1).
$$
On a path reaching one, $2J_j-j$ stays bounded since the
cycle alternates. On a positive path missing one each odd
departure uses a site at least three. Its ratio is at most
$(10/3)/2$. For negative inputs the absolute ratio is at most
$3/2$. In either case
$$
 1\le |T^j y|\le |y|\,2^{-j}(10/3)^{J_j(y)}
$$
so $2J_j-j\ge c j-O_y(1)$ for $c=2/\log_2(10/3)-1>0$.

By Stirling, the ratio of an atom to $b_i$ tends to one for
displacement $o(\sqrt i)$ and to zero for displacement much
larger than $\sqrt i$. For the latter assertion, unimodality
bounds it by the ratio at any fixed multiple of $\sqrt i$
closer to the center, then let that multiple grow. If
$j/\sqrt i\to\infty$ the fixed-source limit is the hit
indicator. If $j=o(\sqrt i)$ every displacement is at most
$j+1$ in absolute value and the limit is one. First truncate
by (11), then apply (12). As $np/b_i\sim\sqrt{ni}$, this proves
(2) for $F_n$. The common integral in (6) cancels and the
scaled error is $O(2^{-i}\sqrt{i/n})$. Taking $n=4i$ proves
(3) with the indicated forward sign.

## 4. Summing the differences

At index $r$ the normalized weight of the bounded sum in
(10), after dividing its atom by $b_r$, is
$b_r/(2np)\ll(n(1+r))^{-1/2}$. For any fixed
$0<\epsilon<1/2$, uniformly on $\epsilon n\le r\le(1-\epsilon)n$
the sum tends to $\lambda d_1$ and the weight is asymptotic
to $1/(2\sqrt{nr})$. Both statements hold along every sequence
in this range. The two omitted strips together contribute
$O(\sqrt\epsilon+n^{-1/2})$ to any partial sum. Riemann summation
and then $\epsilon\downarrow0$ give
$\lambda d_1(1-\sqrt{i/n})+o(1)$ uniformly. Apply (6) again
to get (1).

The variable part of the profile divided by $\lambda$ at
$t=i/n$ is $(\sqrt t-d_1/2)^2+d_1-d_1^2/4$. It has a unique
minimum at $t=d_1^2/4$. Uniform convergence and approximation
by the mesh $1/n$ force every minimizing depth ratio there.

Finally, by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]],
the density of an invariant set of positive starts is its
mass under the tilted minimum law. Every nonempty such set
contains an odd site prime to three minimizing its own tilted
orbit. Indeed, from a member take the site after the first
odd departure. Its orbit stays prime to three. Minimize
$2^{h/128}$ times its site at date $h$. A minimum exists
as the product tends to infinity. Its site must be odd,
since a halving decreases the product, and is a minimizer
on its own tail. This fertile head has positive mass.
Thus $d_1>0$, and $1-d_1=0$ exactly when the complement is
empty. This proves both criteria.
