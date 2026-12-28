---
name: theory/g0_cycles/L15611_edit_costs_at_typical_periods/_proof
desc: |
  Use two disjoint periodic schedules to realize a specified cost. A
  prescribed distance scale would require a divisor in a fixed
  multiplicative interval.
tags: []
sources: []
created: 2026-12-26T19:33:26Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15611_edit_costs_at_typical_periods/_proof

***

We prove
[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/_index|L15611]].
The adaptive construction uses
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]].
The converse and the fixed-scale result use
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]],
[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]]
and the indicated divisor estimate.

The shortcut map sends x to $x/2$ for even numerator and to
$(3x+1)/2$ for odd numerator on rationals with odd denominator. A
binary word $W=w_0\cdots w_{n-1}$ of weight $k=\sum w_i$ gives a
periodic point
$$
x_W=\frac{\sum_{i:w_i=1}2^i3^{\sum_{j>i}w_j}}
{2^n-3^k}.
$$
This is the fixed point of the prescribed affine branches. Reduction
modulo two and rotation verify the prescribed parities. Thus
primitive words, those which are not proper powers, give cycles of
least period n. Two such words of equal length give the same cycle
exactly when they are cyclic rotations. The reduced denominator
$b(W)$ is constant under rotation.

Fix a mixed binary word B. Write l for the length of its primitive
root, h for its fraction of ones, and set
$$
\beta=\max(\log 2,h\log 3),\qquad \xi=\log 3-1 .
$$
All logs are natural. Put $d=d_B(W)$ for the minimum number of
single-letter edits (substitutions, deletions and insertions)
turning a rotation of W into a power of B, allowing the empty power.
We study the normalized cost
$$
C_B(W)=\frac{d\log b(W)}{n}.
$$

Let X tend to infinity and choose an integer m uniformly in $[1,X]$.
Write $n=lm$. The following parameters may vary with X:
$$
\frac{\log H}{\log\log\log X}\longrightarrow\infty,\qquad
H\le\frac{\log X}{4\log\log\log X},\qquad
W_0\to\infty,\quad\log W_0=o(\log H).   \tag{1}
$$
One can take $H=(\log X)^\alpha$ for any $0<\alpha<1$, and $W_0$
tending to infinity arbitrarily slowly.

Fix $t\ge8\beta$ and set $\nu=2$ at equality, $\nu=1$ otherwise. For
$0<s<\nu\xi$ the simultaneous window is
$$
 H/W_0\le\log d\le H,\qquad |C_B(W)-t|\le H^{-s}.
$$
The canonical assertion instead constrains both factor logarithms to
$[H/W_0,H]$ and tests just the second inequality. We also treat
$s>\nu\xi$ for that assertion.

## Two schedules at a prescribed length

Write U for the primitive root of B and fix an internal adjacent
unequal pair in U. Given coprime integers $u>v>1$ with $uv\mid m$,
put
$$
g=m/(uv),\qquad P=m/u=gv,\qquad Q=m/v=gu .
$$
Number the m copies of U from zero in $U^m$. Swap the chosen pair in
copies with indices
$$
j\equiv0\pmod P\qquad\text{or}\qquad
j\equiv r\pmod Q,\qquad g/3\le r\le 2g/3 .   \tag{2}
$$
Call the choice $r=\lfloor g/2\rfloor$ the canonical placement. The
asymptotic claims below require $g\to\infty$ and $v\to\infty$. In
our application $m\ge\sqrt X$ with probability tending to one and
$u,v\le e^H=X^{o(1)}$, so $g=m^{1-o(1)}$.

**Lemma 1.** The resulting words W are primitive for all
sufficiently large parameters, and different triples $(u,v,r)$ at
fixed m give distinct cycles. Uniformly,
$$
d_B(W)=2(u+v)+O_B(1),\qquad
\log b(W)=l\beta(P+Q)+O_B(g).   \tag{3}
$$

**Proof.** A rotation relating two words must be a multiple of l. An
unaligned rotation of $U^m$ differs from it on at least m letters,
whereas $2(u+v)=o(m)$ letters were changed. The alignment thus also
identifies the union of the two marked classes up to translation
modulo m. We show this determines the parameters. Let S be this set
of copy indices, and put $e(x)=\exp(2\pi i x)$. Then
$$
\sum_{j\in S} e(tj/m)
=u{\mathbf{1}}_{u\mid t}+v e(tr/m){\mathbf{1}}_{v\mid t}
\qquad(t\in\mathbb Z).
$$
The smallest positive t with nonzero sum is v. The cardinality $u+v$
then gives u. Modulo g the two occupied classes have distinct counts
u and v, so any translating shift must be zero modulo g and the
value of r agrees. For a period, both classes must be preserved
individually. The period in copies is a multiple of
$\operatorname{lcm}(P,Q)=m$. This proves the claims about rotations.

The swaps are separated by at least $g/3$ copies. For the distance
to powers of U, the upper bound is immediate by substituting back.
For the lower bound consider an interval of five copies centered on
any swap. The intervals are disjoint for large g, and at most one is
split by a rotation cut. An intact interval needs at least two edits
in its letters or internal gaps. Indeed, with at most one edit there
is an unchanged complete copy on each side. Their locations force
the same phase modulo l in the target by primitivity of U. One
insertion or deletion between them would change the phase, and a
single substitution cannot repair both letters. The distance to
powers of B differs by at most $|B|$, by appending a bounded number
of copies of U.

For the denominator let $D_j=|2^{lj}-3^{k(U)j}|$. Changing the pair
in one block changes the unreduced numerator of the fixed point for
a single schedule by a signed product of powers of two and three.
Indeed the two possible orders $01,10$ have local numerators 2 and 1
and equal weights. When the schedule has j blocks per period with
one swap, the change in fixed point thus has reduced denominator
exactly $D_j$, since $D_j$ is prime to six. Relative to the same
initial boundary, the changes from the two schedules add exactly, as
all outside powers of two and three used by each slot are unchanged.

Consequently $x_W$ is $x_U$ plus two rationals of exact denominators
$D_P,D_Q$. Their gcd is $D_g$ by the Euclidean algorithm. At a prime
where these denominators have unequal valuations, the larger
survives in the denominator of the sum since
$\operatorname{den}(x_U)\mid D_1\mid D_g$. At equal valuations we
allow complete loss. Therefore
$$
D_P D_Q/D_g^2\ \le b(W)\le D_P D_Q .
$$
Since $\log D_j=l\beta j+O_B(1)$, this proves (3).

For $u/v$ in a fixed compact subinterval of $[1,\infty)$ the
resulting formula is
$$
C_B(W)=G(\log(u/v))+O_B(1/v),\qquad
G(z)=2\beta(2+e^z+e^{-z}).   \tag{4}
$$
In fact even without that restriction the additive error is
$O_B(1/u+1/v)$ by direct multiplication in (3).

## The cost spectrum

**Proof.** There is a unique $z\ge0$ with $G(z)=t$. The function G
is strictly increasing there, has strictly positive derivative at
positive z, and $G(w)-G(0)\sim 2\beta w^2$ at zero. Thus near z for
$w\ge0$,
$$
|G(w)-t|\asymp_{B,t}|w-z|^\nu .
$$
Off such a neighborhood the difference is bounded away from zero. On
the factor range in the theorem the error in (4) is smaller than
every negative power of H.

For any small fixed $\varepsilon>0$, the ratio condition at exponent
$s/\nu+\varepsilon$ therefore suffices, and that at
$s/\nu-\varepsilon$ is necessary. For $z=0$ restriction to $u>v$
divides the ordered count by two for large H, since coprimality
excludes equality. For $z>0$ the ordering holds automatically. Apply
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]],
then let $\varepsilon$ decrease to zero. This proves the canonical
count and its upper cutoff.

To achieve both inequalities in the stated distance and cost window,
use the lower bound on pairs with parameters $H'=H/2$, $W_0'=W_0/4$
and exponent slightly larger than $s/\nu$. For these parameters
$2H/W_0\le\log u,\log v\le H/2$. By (3) the logarithm of the edit
count lies in the required interval. There are $\gg g=m^{1-o(1)}$
placements in (2), all giving distinct cycles by Lemma 1. This
proves the theorem.

## Prescribing the scale

Fix a constant $A>0$ and a scale $D\to\infty$ with $D\le\sqrt X$.
Count the lengths $n\le X$ admitting $d\le AD$ and $\log b\le AX/D$.
Fix $\lambda>0$ small and consider $\lambda X<n\le X$. With $N=n/D$
we have $\sqrt n\ll_\lambda N=o(n)$ and $\log b\ll_{\lambda,A} N$
for the words at issue. By the necessity proof of
[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]]
at the given length, n then has a divisor comparable to N, and
therefore a complementary divisor comparable to D. The constants are
uniform for the fixed parameters by the sequence formulation of that
proof. A bounded number of dyadic windows covers the allowed
divisors. Each interval $(y,2y]$ has $y$ comparable with $D$ and
eventually $1\le y\le X/2$. Since $D\le\sqrt X$, the parameter
$\min(y,X/y)+3$ is comparable with $D$. By
[[../library/ford_2008_distribution_integers_divisor_given_interval/corollary_2|Ford’s Corollary 2 on divisors in an interval]]
the number of such n is at most
$$
\ll_{\lambda,A,B}
\frac{X}{(\log D)^{1-(1+\log\log 2)/\log2}
(\log\log D)^{3/2}}=o(X).
$$
Letting $\lambda$ tend to zero proves the assertion.

## The exact density when the root counts are coprime

If the length l and weight of the primitive root of B are coprime,
the factor l in the density statement is exact. For fixed
$t\ge8\beta$ and $0<s<\nu\xi$, the proportion of $n\le X$ supporting
a cycle of least period n satisfying the stated distance and cost
window tends to $1/l$. Indeed restricting the $o(X)$ exceptional
values of m to $m\le X/l$ still gives $o(X/l)$ exceptions since l is
fixed. Conversely $d=X^{o(1)}$ tends to infinity, and $d=O(\sqrt n)$
when $n\ge\sqrt X$. The balance conclusion of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
forces the odd fraction h, since $\log b=O(n/d)$ and
$|lk(W)-lh n|=O_B(d)=O_B(n/d)$. Hence $l\mid n$.
