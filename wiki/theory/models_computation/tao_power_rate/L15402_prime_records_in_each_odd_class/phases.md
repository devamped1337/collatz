---
name: theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/phases
desc: |
  An elementary bilinear estimate in a single odd class saves
  a power away from very small twists of rationals. Separation
  at two places leaves only twists killed by a dyadic average.
tags: []
sources:
  - "Corvaja and Zannier (2005), rational Subspace Theorem on page 741"
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/phases

***

Use $N=\log_2 X$, $c=1/200$, $\epsilon=1/100000$,
$Q=2^u\le X^\epsilon$ with $u\ge1$, and $a$ odd, as in
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|the comparison in one class]].
Write $e(t)=\exp(2\pi i t)$ and $\|t\|$ for distance to an integer.
Let $g$ on the integers be supported on $(X,2X]$, bounded in
modulus by one, and of total variation at most $J-1$, with
$1\le J\ll X^{c/3}$. Write
$$
 S_w=\frac QX\sum_{x\equiv a\bmod Q} w(x)g(x)e(\xi x),
 \qquad w=\Lambda\ \text{or}\ 1 .
$$
Here $\Lambda$ denotes the von Mangoldt function. All bounds are
uniform in the class, the multiplier, and the phase in the stated
ranges.

## Two estimates

Fix $0<\sigma\le\epsilon$. The first condition gives
$|S_w|\le X^{-\sigma/2+o(1)}$ and the second gives
$|S_w|\le X^{-c/12+o(1)}$.
$$
 \begin{aligned}
 \text{(i)}\quad&
  \|dQ^2\xi\|\ge X^{-1/20}\qquad (1\le d\le X^\sigma,\ d\in\mathbb Z),\\
 \text{(ii)}\quad&
  \xi=b/R'+\lambda,\quad b\in\mathbb Z,\quad
  Q\mid R',\quad 1\le R'\le X^{10\epsilon},\quad
  X^{-1+c/2}\le|\lambda|\le X^{-1/25}.
 \end{aligned}                                                     \tag{1}
$$
There is no restriction to dyadic $R'$ in (ii).

Use Dirichlet convolution, $V=X^{1/100}$, and subscripts for
restriction of support. The identities $1*\Lambda=\ln$ and
$\mu*1=\mathbf1_{\{1\}}$ for the Möbius function $\mu$ give
$$
 \Lambda=\Lambda_{\le V}+\mu_{\le V}*\ln
       -(\mu_{\le V}*\Lambda_{\le V})*1
       +(\mu_{>V}*1)*\Lambda_{>V}.
$$
The first term vanishes on the interval. All divisor sums in
the coefficients below cost $X^{o(1)}$ by the divisor bound.
For the middle two terms the first variable $d\le V^2$ is
odd, and the other lies in a single class modulo $Q$. Geometric
summation and summation by parts, absorbing the logarithm, give
$$
 X^{o(1)}\frac QX\sum_{d\le V^2}
       \min\left(\frac X{dQ},\frac J{\|dQ\xi\|}\right).           \tag{2}
$$
The weight one needs only $d=1$. A zero denominator always
selects the length bound.

For the last term use dyadic boxes $m\sim M$, $r\sim L$,
$M\ge L\ge V/2$, $ML\asymp X$, interchanging the variables if
necessary. Here $m\sim M$ means $M\le m<2M$. With coefficients
of size at most $X^{o(1)}$, write
$$
 \mathcal B=\frac QX
    \sum_{\substack{m\sim M,\ r\sim L\\mr\equiv a\bmod Q}}
       A_m B_r g(mr)e(\xi mr),\qquad
 \alpha=Q^2\xi,\quad H=\lceil 2L/Q\rceil,\quad \Delta=JQ/M .
$$
Then
$$
 |\mathcal B|^2\le
 X^{o(1)}\frac1H\sum_{|k|\le H}
            \min\left(1,\frac{\Delta}{\|k\alpha\|}\right).       \tag{3}
$$
Indeed, Cauchy–Schwarz in $m$ costs $M X^{o(1)}$ before
normalization. In the expanded square the two odd variables
$r,r'$ differ by $Qk$. For fixed $r,r'$ the $m$-sum lies in a
single class modulo $Q$ with phase increment $k\alpha$.
The variation of $g(mr)\overline{g(mr')}$ is at most $2J$,
including on this progression, so its exponential sum costs
$O(\min(M/Q,J/\|k\alpha\|))$. For each $k$ there are $O(L)$
pairs. Now $(Q/X)^2 M L(M/Q)\asymp 1/H$. Keeping the minimum
inside the sum avoids paying for jumps at every close return.

In (i) put $\rho=X^{-1/20}/2$. The integers with
$\|k\alpha\|<\rho$ include zero and have mutual spacing
greater than $X^\sigma$. The reciprocal sum of the positive
ones through $V^2$ is $O(X^{-\sigma}\log X)$. Use the length
bound on these in (2), and $\|dQ\xi\|\ge\rho/Q$ elsewhere.
The result is at most
$$
 X^{o(1)}(X^{-\sigma}+V^2 J Q^2 X^{-1+1/20})
 \le X^{-\sigma+o(1)} .
$$
In (3) the bound is
$X^{o(1)}(H^{-1}+X^{-\sigma}+\Delta X^{1/20})$.
Here $H^{-1}\ll X^{-1/100+\epsilon}$ and
$\Delta\ll X^{-1/2+\epsilon+c/3}$. Summing over the
$O(\log^2 X)$ boxes proves (i).

In (ii) split the progression in (2) into $R'/Q$ progressions
modulo $R'$. On each the phase increment reduces to
$dR'\lambda$, of modulus at most $X^{-1/50+10\epsilon}<1/2$.
Thus the resulting bound in place of (2) is
$X^{o(1)}J/(X|\lambda|)\le X^{-c/6+o(1)}$.
For (3) write $\alpha=b'/s+\beta$ with $1\le s\le R'$,
$b'$ integral, $\beta=Q^2\lambda$, and $B=|\beta|$.
For $0<t\le1/2$,
$$
 \frac1H\#\{|k|\le H:\|k\alpha\|\le t\}
      \ll \frac sH+sB+t+\frac{t}{BH}.
$$
In one residue modulo $s$ the real arguments after removing
integer increments span length at most $2BH$ with spacing
$sB$. Only $O(1+BH)$ integers contribute, each accounting for
$O(1+t/(sB))$ points. Sum over the $s$ classes. Apply this
first at $t=\Delta$ and then in dyadic shells up to $1/2$,
using $X^{-1}\ll\Delta=o(1)$. The squared bound is
$$
 X^{o(1)}
 \left(\frac sH+sB+\Delta+\frac{\Delta}{BH}\right).
$$
The first two terms are $O(X^{-1/100+11\epsilon})$ and
$O(X^{-1/25+12\epsilon})$. In the last,
$$
       \frac{\Delta}{BH}\ll\frac{J}{ML|\lambda|}
                                \ll X^{-c/6}.
$$
This proves (ii). The cancellation of both factors of $Q$
is needed at the lower endpoint of the twist.

## A gap among powers of two

Set $R=2^{\lfloor8\epsilon N\rfloor}$. Suppose, for a bounded
number $k$ of terms and fixed $0<\eta<\epsilon$, that
$$
 Q^2\xi=z_0 2^{-v}+\sum_{i=1}^k B_i3^{p_i}2^{-v_i},\qquad
 \begin{gathered}
 0\le v\le3\epsilon N,\quad v_i\ge v+\eta N,\quad
 0\le p_i,v_i\le20N,\\
 \prod_i\max(1,|B_i|)\le X^{\eta/20}.
 \end{gathered}                                                   \tag{4}
$$
All coefficients and exponents in the sum, $z_0$, and $v$ are
integers. Take $0<\sigma<\eta/(20(k+1))$. If (i) fails, then
$$
                 \xi=z'/R+\lambda,\qquad |\lambda|\le X^{-1/20}
                                                                    \tag{5}
$$
for some integer $z'$, assuming the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

Indeed multiply the failed relation by $2^v$. For some
$1\le d\le X^\sigma$ and integer $z$,
$$
 \left|\sum_i y_i-z\right|<X^{-1/20+3\epsilon},\qquad
 y_i=dB_i3^{p_i}2^{v-v_i}.
$$
Delete zero terms. With $S=\{\infty,2,3\}$ and
$|y|_S=|y||y|_2|y|_3$, every remaining $|y_i|_2$
is at least $X^{9\eta/10}$. Each $|y_i|_S$ is at least
one and their product is at most $X^{\eta/10}$, since only
the parts of $dB_i$ prime to six contribute.

Suppose $z\ne0$ along a sequence tending to infinity.
Keep the index list fixed on a subsequence. The empty list is
impossible. Whenever a fixed nontrivial rational relation on
the $y_i$ recurs infinitely often, pass to that subsequence
and eliminate a coordinate. After finitely many eliminations
the retained list has no such relation, and all original
coordinates are fixed rational linear combinations of it.

For any list so free of recurring relations, the product of
absolute values of independent rational forms at each place
in $S$, using as many forms as coordinates, is at least
$X^{-\delta}$ eventually for every fixed $\delta>0$.
Here we only use lists of these coordinates with or without
$z$. A common power of two clears denominators, scales this
product by one, and leaves integral height $\le X^{100}$
by (4) and the bound on $z$. Apply the theorem with exponent
$\delta/100$, since lying in finitely many proper subspaces
infinitely often would give a recurring relation. In dimension
one the same assertion follows directly from the product
formula and integrality after scaling.

If $z$ is a fixed linear combination of the retained list
infinitely often, take this subsequence and replace one
coordinate form used in that combination by the combination
at two. Keep the other forms, and those at infinity and three,
as coordinate forms. The product is at most
$X^{\eta/10-9\eta/10}$ since $|z|_2\le1$. This is impossible.
Hence adjoining $z$ preserves freedom from recurring relations.
Replace its coordinate at infinity by the small difference
above, expressed in the retained coordinates and $z$.
Independence holds since the coefficient of $z$ is $-1$.
The product is at most $X^{-1/20+3\epsilon+\eta/10}$ since
$|z|_2|z|_3\le1$. This too is impossible.

Thus $z=0$ for all sufficiently large $X$. Undo the multiplication
using the actual bound $2^v X^{-1/20}$ on the error. The tail in
(4) has absolute value at most $X^{-1/20}$ and $2^vQ^2\mid R$.
This proves (5), including exact cancellations. The proof fixes
the dimension at each accuracy. It gives no effective onset.

## Subtracting an average

Take
$$
 L=\lfloor X^{1-c}/R\rfloor,\qquad
 \mathcal A F(x)=L^{-1}\sum_{j=0}^{L-1}F(x+Rj).
$$
For $F(x)=g(x)e(\xi x)$ with $g$ bounded by one on $(X,3X]$
and variation $O(X^{c/3})$ there, (4) gives
$$
 \left|\frac QX
    \sum_{\substack{X<x\le2X\\x\equiv a\bmod Q}}
      w(x)(1-\mathcal A)F(x)\right|\le X^{-\nu},
        \qquad \nu=\sigma/3.                                    \tag{6}
$$
In (i) or (ii) apply the corresponding estimate separately
to each translated multiplier clipped to $(X,2X]$.
In the remaining case of (5), $|\lambda|<X^{-1+c/2}$, the
phase changes by $O(X^{-c/2})$. The normalized change from
the multiplier is $O(J(X^{1-c}+Q)\log X/X)$, by counting
the points within $RL$ of each unit of variation and using
$w(x)\ll\log X$. These bounds prove (6).

The denominator condition in (5) matters. For $Q=2$ and
$\xi=1/3$, the real part of the phase is $-1/2$ on odd prime
powers except powers of three. With $g=1$ throughout the
enlarged interval the progression average tends uniformly to
zero by geometric summation, since $3\nmid R$. The normalized
weighted sum tends to $-1$ in real part under the prime
hypothesis on the card, whereas the integer sum tends to zero.
