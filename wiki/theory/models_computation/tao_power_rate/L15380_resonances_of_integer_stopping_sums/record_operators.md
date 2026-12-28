---
name: theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/record_operators
desc: |
  Factor the first strictly ascending record through the
  one-step operator. Two contracting blocks leave one
  scalar denominator. Integrating the overshoot gives the
  Dirichlet transform and its residues.
tags: []
sources: []
created: 2026-12-26T10:16:07Z
updated: 2026-12-26T10:19:08Z
---

# theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/record_operators

***

We derive the transform for
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_index|L15380]]
from the
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/landing_comparison|integer comparison (6)]].
Use the word convention, independent gaps, and heights $W_k$
of that argument. The one-step operator is the case
$A=3,c=1,\delta=1/2$ of the skew map studied in
[[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_index|L15381]].
We derive the bounds needed for the continuation on the
open strip $|\Re p|<1/2$.

## A triangular inverse

Write $Y=\mathbb Z_3\times[0,\infty)$, $o=(0,0)$, with metric
$$
 D((z,y),(z',y'))=|z-z'|_3+|y-y'|^{1/2}.
$$
Complete the finite complex sums of atoms of total mass
zero in the norm
$$
 \|\nu\|_0=\sup_{\psi(o)=0,\ {\rm Lip}_D\psi\le1}
                      |\nu(\psi)|
$$
to obtain $E_0$. The tests are complex valued. Tents at the
individual atoms, recentered at $o$, separate finite sums.
A dipole has norm the distance of its endpoints by testing
a recentered distance function. Use the sum norm on
$E=\mathbb C\delta_o\oplus E_0$. Thus an element $m\delta_o+\nu$
has scalar mass $m$ and acts on a Lipschitz test $\phi$ by
$m\phi(o)+\nu(\phi-\phi(o))$. A probability with finite
first $D$ moment defines such an element by moving its tail
to $o$ and approximating on compact sets by finite partitions
of small diameter.

Let $\mathcal B$ be the Banach space of half-Hölder functions
on $X_2$ with values in $E$, using the supremum plus seminorm.
On it define
$$
 V_v f(x)=(B_v)_* f(h_v x),\qquad a_g=3\cdot2^{-g},
$$
$$
 \mathcal A_p=\sum_{g\ge1}2^{-g}a_g^p V_g,\qquad
 M_3(p)=\sum_{g\ge1}2^{-g}a_g^p.
$$
Composition places the last letter on the left in the $V$
product. For a word of length $k$, pushforward on $E_0$ costs
at most $\max(3^{-k},e^{-W_k/2})$ by recentering pulled-back
tests. The image of $\delta_o$ is $\delta_{B_v o}$ and hence
has norm at most $2+\sqrt{Y_k}$ for the real offset $Y_k$.
Precomposition by $h_v$ contracts the seminorm by
$2^{-L_k/2}$. In particular $\mathcal A_p$ is holomorphic
in operator norm on $\Re p>-1$ by locally uniform geometric
summation.

Let $\sigma=\Re p$. Split each function into its scalar mass
minus its value at 1, that scalar value as a constant, and
its $E_0$ part. The matrix of $\mathcal A_p$ is lower
triangular in these three coordinates. The first block acts
on scalar functions modulo constants, with the seminorm
as an equivalent norm after anchoring at 1. For
$|\sigma|<1/2$ we have the following bounds.

* The first block has norm at most
  $M_3(\sigma+1/2)/\sqrt3<1$ from the binary scale.
* The middle block is multiplication by $M_3(p)$.
* On the last block the $k$th power has norm at most
  $(M_3(\sigma)/3)^k+M_3(\sigma+1/2)^k$. Sum the two
  bounds for word contractions against absolute weights.
  Both bases are below one, by strict convexity on $[0,1]$
  and $M_3(\pm1/2)<3$ with convexity between these endpoints.

The inverse at 1 on the first and last blocks is therefore
given by geometric series, bounded on each closed vertical
substrip. Solve first for the anchored mass, then for the
constant by one scalar division, then for the last block.
This gives
$$
 (I_{\mathcal B}-\mathcal A_p)^{-1}
 =\mathcal U_p+\frac{\mathcal V_p}{1-M_3(p)},               \tag{9}
$$
where both numerators are holomorphic and uniformly bounded
on such substrips. Here and below the identity operator may
also be written as $1$. The term $\mathcal V_p$ is the
outer product of the right vector from one unit of constant
mass and the left functional giving the scalar right hand
side after the first solve. At $M_3(p)=1$ these are a right
and left fixed vector and functional. The right vector has
constant mass one. The functional ignores the stable part
and takes value one on constant mass one. This follows
directly from the triangular equations, or by multiplying
(9) on either side by $1-\mathcal A_p$.

## Stopping at the first positive height

Put $N=j(0)$, $H=W_N$, and let $v_k$ be the random word
through $k$. Define
$$
 \begin{aligned}
 \mathcal P_p&=\mathbb E[e^{-pH}V_{v_N}],\\
 \mathcal G_p&=1+\sum_{k\ge1}
   \mathbb E[1_{\{N>k\}}e^{-pW_k}V_{v_k}].
 \end{aligned}
$$
The scalar versions with each $V$ replaced by 1 are denoted
$F(p),G(p)$. For all $k$,
$\Pr(N>k)\le M_3(1/2)^k$. On $N>k$ we have
$Y_k\le k e^{-W_k}/3$ from the offset formula, so the
$k$th summand of $\mathcal G_p$ has absolute norm sum
$$
 \ll (1+\sqrt k) M_3(1/2+\sigma)^k.
$$
On $N=k$ we have $Y_k\le k/3$ and $H\le g_k\ell$. The
last gap is independent of $N>k-1$. Hence $\mathcal P_p$
converges absolutely for $\sigma>-1$. Both series define
holomorphic functions uniformly bounded on closed vertical
substrips of $|\sigma|<1/2$. On any such substrip a small
extra exponential factor in word length still gives
convergence. In particular $0<\mathbb E H<\infty$.

Appending a final letter to a surviving word either gives a
nonempty survivor or completes a first record. Consequently
$$
 1-\mathcal P_p=(1-\mathcal A_p)\mathcal G_p.              \tag{10}
$$
To invert $\mathcal G_p$, let $\mathcal D_p$ sum the same
weighted word operators over reversals of words stopped
at the first strictly negative height. Each such reversal
survives. Indeed every nonempty suffix of the unreversed
word has negative sum. All heights at distinct times are
distinct by irrationality of $\theta$. Reversing any
nonempty survivor places its endpoint at the strict minimum.
Splitting at the successive strict minima, then reversing
the pieces and their order, factors the survivor uniquely
into the words of $\mathcal D_p$. Conversely every such
concatenation survives. Removing the first or last piece
shows by absolutely convergent summation that
$$
 \mathcal G_p^{-1}=1-\mathcal D_p.
$$
This gives the same uniform bounds for the inverse. The
scalar series $G$ and its inverse are even holomorphic for
$\sigma<1$. On compact subsets take $c\in(0,1)$ above all
these real parts. Since $W_k<0$ on survival, $M_3(c)^k$
majorizes the absolute scalar sum at length $k$.
In particular
$$
 1-F(p)=(1-M_3(p))G(p)\qquad(-1<\sigma<1).                 \tag{11}
$$

## Integrating the last record

Let $f_0(x)=a_0(x)\delta_o$ and let the bounded functional
$\Lambda$ on $\mathcal B$ be
$$
 \Lambda(g)=\int_{X_2} b_0(x)\,g(x)(\phi)\,dm_2(x).
$$
Write $w=1+dp$. For $0<\Re p<1/2$ the model transform is
$$
 \begin{aligned}
 \mathcal T(p)
 &=\tfrac12\int_1^\infty t^{-w} \Phi_q(d\ln t)\,dt\\
 &=\frac1{2d}\Lambda\left(
   \frac{\mathcal P_q-\mathcal P_p}{p-q}
   (1-\mathcal P_p)^{-1} f_0\right).
 \end{aligned}                                             \tag{12}
$$
The difference quotient at $p=q$ uses its removable value.
To see the identity, set $u=d\ln t$ and split the path at
successive strict upward records. These records continue
without bound since the probability of $W_k\le u$ is
summable for each fixed integer $u$. Successive record
words are independent by partitioning into their cylinders.
If the previous height is $v$ and the last increment is $H$,
the integral from $v$ to $v+H$ gives
$$
 e^{-pv}\int_0^H e^{-ps-q(H-s)}\,ds
 =e^{-pv}\frac{e^{-qH}-e^{-pH}}{p-q}.
$$
The last record acts on the left. Each earlier record gives
$\mathcal P_p$. The scalar integrals allow Fubini by
boundedness of the tests and $\Re p>0$. The operator sum of
powers converges there as well. On the scalar quotient the
norm is at most $\mathbb E[e^{-\sigma H}2^{-L_N/2}]<1$,
the middle multiplier has modulus at most $F(\sigma)<1$,
and the stable norm is at most
$\mathbb E[e^{-\sigma H}\max(3^{-N},e^{-H/2})]<1$.
A power of the triangular matrix has at most two transitions
between blocks, giving only polynomial factors in length.

By partial summation the actual series equals
$\mathcal T(p)+\mathcal E(w)$, with
$$
 \mathcal E(w)=w\int_1^\infty t^{-1-w}
 \left(\sum_{\substack{n\le t\\ n\ {\rm odd}}} f(n)
       -\tfrac12\int_1^t \Phi_q(d\ln x)\,dx\right)dt.           \tag{13}
$$
By (6) this is holomorphic on $\Re w>1-\min(I,d/2)$,
or on $\Re w>1-I$ for unit tests. No decay of this error
in the vertical direction is needed.

For marks, (9) and (10) give the continued inverse
$$
 (1-\mathcal P_p)^{-1}=\mathcal G_p^{-1}
 \left(\mathcal U_p+\frac{\mathcal V_p}{1-M_3(p)}\right).
                                                               \tag{14}
$$
This suffices throughout the indicated marked range to the
left of the line of convergence. Glue on its right to the
original series. For unit tests only the scalar mass acts,
and (11) gives
$$
 \mathcal T(p)=\frac{F(q)-F(p)}{2d(p-q)(1-F(p))}
   =\frac{1+(F(q)-1)Q(p)}{2d(p-q)},                         \tag{15}
$$
$$
 Q(p)=\frac{2^{1+p}-1}{(2^{1+p}-1-3^p)G(p)}.
$$
The right hand expression uses $F$ only at $q$. It therefore
continues to $\Re p<1$ even where the expectation $F(p)$
need not exist. The factor $2^{1+p}-1$ cannot vanish at a
root of the other exponential polynomial. Since $F(q)<1$,
all those roots with $-I/d<\Re p\le0$ give poles of the
actual unmarked series. For $0<\Re p<1$ there are no such
roots since $|M_3(p)|\le M_3(\Re p)<1$. Further right use
absolute convergence of the integer series.

## Residues and the stationary past

At any simple root $p_*$ with $|\Re p_*|<1/2$ giving a
candidate pole in the marked continuation, put
$$
 R_*=\mathcal G_{p_*}^{-1}\mathcal V_{p_*}.
$$
The coefficient of $(w-1-dp_*)^{-1}$ is
$$
 -\frac{\Lambda((\mathcal P_q-\mathcal P_{p_*})R_* f_0)}
       {2(p_*-q) M_3'(p_*)}.                               \tag{16}
$$
The change of variable from $p$ to $w$ cancels $1/d$.
A zero coefficient means the singularity is removable.

At zero the left functional of $\mathcal V_0$ integrates
scalar mass against $m_2$. That integral is invariant by
the binary branch partition and takes value one on constant
mass one. Uniqueness follows by invertibility on the first
and last diagonal blocks. The right vector of $\mathcal V_0$
is constant in the binary argument, since the scalar mass
is constant and the stable equation preserves constant
inputs. Applying $\mathcal G_0^{-1}$ to it gives a constant
vector fixed by $\mathcal P_0$ by (10), of mass $1/G(0)$.

For existence of the probability $\pi$ in the statement,
take independent record maps $C_i$ of law $B_{v_N}$. The
expected Lipschitz factor is bounded by
$\mathbb E\max(3^{-N},e^{-H/2})<1$. Also
$\mathbb E D(C_1 o,o)<\infty$ by $Y_N\le N/3$. The expected
distances between successive $C_1\circ\cdots\circ C_k(o)$
are thus summable by independence. Completeness gives an
almost sure limit with finite first $D$ moment, whose law
satisfies $\pi=\mathbb E(C_1)_*\pi$. This fixed probability
is unique among those of finite first moment by contraction
on mass zero. Hence the constant vector above is $\pi/G(0)$.
Differentiating (11) gives
$$
 \mathbb E H=\mu G(0),\qquad
 \mu=2\ell-h=-M_3'(0).
$$
Inserting these expressions in (16) gives the marked
constant on the card. The
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_proof|inversion and rate argument]]
shows that the residue at $w=1$ is indeed the limiting mean.
