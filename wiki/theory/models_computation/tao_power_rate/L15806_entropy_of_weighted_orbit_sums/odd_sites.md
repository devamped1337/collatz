---
name: theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/odd_sites
desc: |
  Condition the digit bounds on odd sites. Bound the
  entropy of nonlinear observations using a valuation
  condition, including products of integral powers.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/odd_sites

***

For (2) of the [claim](_index.md), use (7) through (11)
of the [sum estimate](_proof.md). All logarithms are binary except $\ln$.

**Theorem.** Take two possibly different positive shortcut
segments of the same length $N$, each with distinct sites
and at least $5N/8$ odd sites. Choose $X,Y$ independently,
each uniform on the odd sites of its respective segment.
For arbitrary nonzero integers $a,b$,
$$
                       H(X^aY^b)\ge 1.02\log N-O(1).             \tag{P}
$$
The same inequality holds for $H(F(X,Y))$ where $F$ takes
values in $\mathbb Z_2$ and preserves the valuation at two
of nonzero differences separately in each variable. This
includes integral polynomials with both first partial
derivatives odd at $(1,1)$. The constants are absolute.
If the hypothesis on the two odd counts is weakened to
$3N/5$, the same conclusions hold with $1.013$.

Thus in one such segment with odd sites $U$,
$$
                      |U\cdot U|,\quad |U/U|\gg N^{1.02}
$$
in the first range, since support size is at least two to
the power of entropy. The estimate with exponent $1.02$
holds for every full positive cycle of least period $N$
and for every segment of distinct sites with
$N\ge C(1+\log x_0)$ for an absolute $C$. In particular
it applies to all sufficiently long initial segments of
each escaping orbit.

## 1. Conditional entropy on the odd sites

First use just one segment. Retain the uniform date $t$ and
departure bits $W_i=x_{t+i}\bmod2$ of the sum estimate.
Let $q=\Pr(W_0=1)$ and
$$
 e_i=H(W_i\mid W_{<i},W_0=1),\qquad
 p_i=\Pr(W_i=1\mid W_0=1)\quad(i\ge1).
$$
Here $W_0=1$ means restriction to the odd sample. The
parity bijection gives the same $e_i$ for the binary digits
of its integer, conditional on lower digits. We have
$$
      \sum_{i\ge1}e_i=\log(qN),\qquad
      qe_i\le h_i\le qe_i+1-q,\qquad e_i\le h(p_i).
$$

Take $J$ the last index with $e_J>.975$, using zero if
there is none. For $1\le i\le J$ the bound (7) yields
$$
              e_i\ge 1+.975-1/q-h(1/N)/q.
$$
Thus $J=O(\log N)$ since $q\ge3/5$. More precisely for
large $N$ we have $e_i\ge h(v)$ throughout these indices,
where we take the following constants.
$$
 \begin{array}{c|ccc}
    \text{assumed lower bound on }q&v&A&\gamma\\ \hline
    5/8&.930&.48&.020\\
    3/5&.945&.40&.013
 \end{array}                                                       \tag{13}
$$
Indeed $h(.930)<.367$ and $h(.945)<.308$.

For $J>0$ put $r_i=p_i-1/2$ and
$\omega_i=(J+1-i)/(J+1)$. Counting pairs gives
$$
          \sum_{i=1}^J \omega_i r_i
                     \ge (q-1/2)J/2-O(1).                        \tag{14}
$$
To see this take $Z=\sum_{j=0}^J W_j$ on the original
unrestricted sample. Shifting dates by $j$ changes probabilities
of events on the continuation by at most $j/N$.
Hence $\mathbb EZ=(J+1)q+O(J^2/N)$ and
$$
 \sum_{i=1}^J(J+1-i)q p_i
   =\mathbb E\binom Z2+O(J^3/N)
   \ge ((\mathbb EZ)^2-\mathbb EZ)/2-O(J^3/N).
$$
Divide by $(J+1)q$ and use $J=O(\log N)$. This argument
uses the odd sample only as the left endpoint of a pair.
It requires no stationarity assumption.


## 2. An entropy inequality with explicit constants

Write $G=G_2$ and $g(s)=G(s)-s$. For each row of (13),
$h(v)\le s\le h(1/2+r)$ and $0\le a\le A$ imply
$$
                        g(s)\ge a r-a^2/8 .                      \tag{15}
$$
Indeed $g$ is concave, so it suffices to check both endpoints.
Its value at $h(1/2+y)$ for $0\le y\le v-1/2$ is
$$
      f(y)=h(1/2-2y^2)-h(1/2+y)=d(2y)-d(4y^2),
$$
with $d$ from (11). Symmetry permits $y=|r|$. If $y\le1/4$,
the positive series gives
$$
          f(y)\ge(1-4y^2)d(2y)
                \ge (1-4y^2)2y^2/\ln2 \ge 2y^2\ge a y-a^2/8 .
$$
On $[1/4,v-1/2]$ we have
$$
 f''(y)=\frac4{\ln2}
       \left(\frac{1-12y^2}{1-16y^4}
                    -2\operatorname{arctanh}(4y^2)\right)<0 .
$$
While the numerator is positive the fraction is at most
$(1/4)/(1-1/9)=9/32$, and the subtracted term is at least
$8y^2\ge1/2$. Thus it suffices to check the other endpoint.
There $a y-a^2/8$ increases in $a$ up to $A$. We have
$f(.430)>.19>.48\cdot.430-.48^2/8$ and
$f(.445)>.17>.40\cdot.445-.40^2/8$. This proves (15), also
for $s=h(v)$ since $r\le v-1/2$. All four strict entropy
comparisons at rational points follow, for example, from
$$
 \ln z=2\sum_{l=0}^{40}\frac{w^{2l+1}}{2l+1}+E,\qquad
 |E|\le\frac{2|w|^{83}}{83(1-w^2)},\qquad w=(z-1)/(z+1),
$$
after scaling by powers of two to $1\le z\le2$.

Sum (15) for $i\le J$ with $a=A\omega_i$ and use (14).
Since $\sum_{i\le J}\omega_i^2\le J/3$,
$$
 \sum_{i=1}^J g(e_i)
    \ge \left(\frac{A(q-1/2)}2-\frac{A^2}{24}\right)J-O(1)
    \ge \gamma J-O(1).
$$
For all later indices $e_i\le .975$.
The coefficients of the series (11) sum to one, so if
$d(u)=.025$, then $u^2\le .05\ln2$ and
$d(u^2)\le u^4\le(.05\ln2)^2$. Thus $G(.975)>1.02\cdot.975$.
Monotonicity of $G(s)/s$ gives $g(e_i)\ge.02e_i$ there.
Together, including $J=0$,
$$
                \sum_{i\ge1}G(e_i)
                     \ge (1+\gamma)\log(qN)-O(1).               \tag{16}
$$


## 3. The output and the range of the theorem

If the two coordinates are separately isometric then at
each $i\ge1$ the output bit is the sum of the two input
bits modulo two, up to a flip determined by their lower
digits. Indeed changing one input at digit $i$ flips
the output there, and all later digits have no effect.
The lower input digits determine the earlier output digits.
By the argument of (10), the conditional output entropy
at $i$ is at least $B(e_i,e'_i)$, hence at least
$(G(e_i)+G(e'_i))/2$, with the prime for the second segment.
Apply (16) to both. The polynomial criterion follows by
taking the difference quotient in each input and reducing
modulo two.

For the product with powers put $\alpha=v_2(a)$ and
$\beta=v_2(b)$. For odd $x,x'$ congruent modulo four,
$$
              v_2(x^a-x'^a)=\alpha+v_2(x-x')
$$
by factoring the odd power and then successively squaring.
Inversion handles negative powers. Before observing output
digit $j$, reveal all input digits below $\max(2,j-\alpha)$
and $\max(2,j-\beta)$ respectively. These fix all lower
output bits. If $j-\alpha\ge2$, the next unrevealed digit
in the first variable flips the current output bit. Otherwise
its two known digits already determine that coordinate's
contribution. The second coordinate works in the same way.
Take $u_i=e_i$ for $i\ge2$ and zero for lower indices,
and similarly $u_i'$ for the other sample. The entropy gain
at $j$ is at least
$$
 B(u_{j-\alpha},u'_{j-\beta})\ge
              (G(u_{j-\alpha})+G(u'_{j-\beta}))/2.
$$
Summation loses at most one bit per profile in (16),
regardless of the two shifts. The sum of output digit
entropies conditional on earlier digits gives the full
entropy because the output takes finitely many 2-adic
integer values. This proves (P).

By (8), $\log(x_N/x_0)$ vanishes for a cycle and is at
least $-\log x_0$ on any segment. Since $p>5/8$, we have
$q\ge5/8$ on all sufficiently large cycles and whenever
$N\ge C(1+\log x_0)$ for a sufficiently large absolute
$C$. Bounded cycle lengths are absorbed in the constant.

Some condition is necessary. A segment of successive halvings
has only $2N-1$ different pair products. Also the $N$ odd
sites starting at $2^N-1$, translated by one, have common
ratio $3/2$ and only $2N-1$ different pair products. Thus
the conclusion need not persist under an arbitrary translation.
