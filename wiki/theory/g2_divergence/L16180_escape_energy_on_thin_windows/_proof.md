---
name: theory/g2_divergence/L16180_escape_energy_on_thin_windows/_proof
desc: |
  Construct an analytic predictor using a positive kernel near the holes
  and a fixed smooth cutoff outside. A repeated memory state on an
  escape forces prediction errors. A separate correlation test uses weak
  convergence of translated differences.
tags: []
sources: []
created: 2026-12-27T10:45:13Z
updated: 2026-12-27T10:45:13Z
---

# theory/g2_divergence/L16180_escape_energy_on_thin_windows/_proof

***

For [[theory/g2_divergence/L16180_escape_energy_on_thin_windows/_index|L16180]]
we use the parity bijection and (2) in the
[[theory/g2_divergence/L16179_poles_from_reflected_cycles/_proof|proof of L16179]]
together with elementary Fourier estimates. Here $T$ halves an even positive
integer and sends an odd one to $(3x+1)/2$. Write $b_t=T^t p\bmod 2$,
$\alpha_x=3x/(3x+1)$, $\log=\log_2$ and $\ln$ for the natural logarithm. The
first four sections and (1) to (5) belong to the preceding proof.

## 5. A bandlimited majorant for the holes

Use $dm$ for normalized length on $\mathbb T$ and $J_E(F)=\int_E|F|^2dm$.
From a positive odd start $p$, put $c_t=w_t b_t$, with $w_t$ the product of the plus losses at
odd departures strictly before $t$. Use either

$$
F=\sum_{t<N}c_t z^t,\quad\text{or}\quad F=\sum_{t\ge0}c_t e^{-t/N}z^t.
$$

The first includes the exit response with $N$ the first shortcut date of an
odd site above $R\ge p$. In this section assume a fixed escaping odd start
$p$. Inside the first $N$ dates either weight sequence (including any radial
damping) is decreasing in the weak sense and at least $\eta=e^{-169}$ by (2).
All coefficients everywhere have modulus at most one.

**Window theorem.** Suppose $E$ contains up to null sets a compact $K$ of
positive measure. On the observation lengths in question suppose there are
unions $U_N$ of $k_N=o(\log N/\log\log N)$ arcs with

$$
m(K\mathbin{\triangle}U_N)\le N^{-2}.
$$

Then for each $0<\epsilon<1$ eventually on these lengths

$$
J_E(F)\gg_{K,\epsilon,p}(\log N)^{1-\epsilon}.         \tag{6}
$$

For all lengths the conclusion applies, for example, when the complementary
gap lengths of $K$ in decreasing order have tail after $k$ at most
$C_1\exp(-c_1 k^{1+\nu})$ for some $c_1,\nu>0$. Take
$k=O((\ln N)^{1/(1+\nu)})$. A concrete nowhere dense example starts from a
closed interval and removes a central fraction $2^{-4^j}$ of each surviving
interval at level $j\ge1$. The total removed length is strictly smaller than
the initial length, the diameters halve or better and every point is
approached by surviving endpoints. After level $j$ the remaining removal has
measure at most $2\cdot2^{-4^{j+1}}$, with $2^j$ intervals then present. For
an exit $N>\log(R/p)$, so (6) gives at least the corresponding power of
$\log\log R$ for such sets. By real coefficients one can also apply the
theorem to $E\cup\overline E$, where the bar means complex conjugation,
losing at most a factor of two.

### 5.1. Constructing the predictor

We prove the needed one-sided bandlimited estimate directly, in the spirit of
Beurling and Selberg. Extremality is unnecessary. Use coordinate
$z=e^{2\pi i t}$, distance to the nearest integer $\|t\|$, and let $A$ denote
the absolute Fourier sum norm. For smooth $h$,

$$
\|h\|_A\le C_2(\|h\|_\infty+\|h'\|_\infty)
$$

by Cauchy-Schwarz with weights $1+j^2$ and orthogonality for the derivative.
The Fourier series represents $h$ since convolution by
$K_d=d^{-1}|1+z+\cdots+z^{d-1}|^2$ converges uniformly for continuous
functions. Indeed this kernel has mass one and is at most $1/(4d\|t\|^2)$ by
the geometric sum and the chord bound on sine. In particular it places at
least $7/8$ of its mass within $4/d$.

Put $n=\log N,\ d=\lfloor n/(10000\ln n)\rfloor$, and fix
$0<\delta<\epsilon/4$. We construct a smooth $f$ vanishing off $U_N$ and an
analytic polynomial $P$ with

$$
P(0)=1,\quad m_*= \deg P\le n/4,\quad
\|P-f\|_A=o(1),\qquad \|f\|_\infty\le d^\delta.                  \tag{7}
$$

The distinction between the many small holes and the fixed outer cutoff is
important for the arbitrarily small exponent.

Choose fixed nested neighborhoods of $K$ with positive distances between
successive boundaries,
$K\subset A_0\Subset A_1\Subset A_2\Subset A_3$, each a finite union of arcs,
with $m(A_3\setminus K)$ as small as needed. Indeed the decreasing metric
neighborhoods of a compact set have measures tending to its measure and each
fixed-radius one has finitely many components. For $K=\mathbb T$ take all
four neighborhoods equal to the circle and the fixed cutoffs one. Use the
following fixed smooth cutoffs. Let $0\le\chi,S_0\le1$, with $\chi=1$ near
$\overline{A_1}$ with support inside $A_2$, let $S_0=1$ near $\overline{A_2}$
with support inside $A_3$, and let $w$ be a smooth nonnegative bump supported
in $A_0$, of integral one and supremum at most $2/m(K)$. For the latter
normalize a cutoff equal to one on $K$. These cutoffs follow by smoothing
nested intervals with the step $s(v)/(s(v)+s(1-v))$, $s(v)=e^{-1/v}$ for
positive $v$ and zero otherwise.

Erode $U_N\cap A_0$ by distance $4/d$ from its complement to obtain $V$. The
lost mass is at most $8(k_N+O_K(1))/d=o(1)$, counting endpoints. Define

$$
B=S_0-1_V,\qquad h=K_d*B,\qquad
g=(a+32\textstyle\int B\,dm) K_d*w-a-32h .
$$

Here $a>0$ is fixed sufficiently small. We have $0\le B,h\le1$, and
$\int B\le m(A_3\setminus K)+o(1)$. Choose the neighborhoods and $a$ so the
first positive term in $g$ is at most $\delta$ for large $N$. Thus $g$ has
mean zero, $-33\le g\le\delta$, and $h\ge7/8$ on
$\operatorname{supp}\chi\setminus U_N$ by the kernel bound. In particular
$8h/7$ majorizes the missing portion there. Off $A_1$, $g\le-a/2$ eventually
by separation from the support of $w$.

Let $Q$ be twice the strictly positive Fourier part of $g$, so
$\operatorname{Re}Q=g$. Put $P_\infty=\exp((\ln d)Q)$. Choose a smooth step
$\xi$ zero up to $1/4$ and one from $3/4$ onwards, in $[0,1]$, and set
$f=\chi(1-\xi(h))P_\infty$. It has the required support and size. On the
support of $\xi(h)$, $g\le\delta-8$, and both $Q'$ and $h'$ are $O(d^2)$ by
summing coefficients. Thus $\|\chi\xi(h)P_\infty\|_A=o(1)$.

On the support of $1-\chi$ the derivative $Q'$ is $O_K(1)$ with the fixed
cutoffs understood. For the smooth terms this follows by three integrations
by parts. For $1_V$, the analytic half-kernel including the constant is

$$
\sum_{j=0}^{d-1}(1-j/d)z^j=\frac1{1-z}-\frac{z(1-z^d)}{d(1-z)^2}.
$$

Its derivative is bounded uniformly off a fixed neighborhood of one. Convolve
with $1_V$ and use separation. Hence
$\|(1-\chi)P_\infty\|_A=O_K((1+\ln d)d^{-a/2})=o(1)$.

For the degree bound, extend the Laurent polynomial $g$ to radius $r=1+1/d$.
Multiplying by $z^{d-1}$ and applying the maximum modulus bound to the
reversed polynomial gives $|g(rz)|\le33r^{d-1}$ on the unit circle.
Equivalently the modulus bound for a polynomial on the disk follows by
averaging its values against the nonnegative Poisson kernel
$(1-s^2)/|1-se^{it}|^2$, whose Fourier coefficients are $s^{|j|}$ by two
geometric series. Since
$2\operatorname{Re}g(rz)=\operatorname{Re}Q(rz)+\operatorname{Re}Q(z/r)$, the
same averaging gives $\operatorname{Re}Q(rz)\le33(2e+1)<220$. By integrating
the power series at radius $r$, its exponential $P_\infty$ has coefficient
bound $d^{220}r^{-j}$. Truncate at $\lceil1000d\ln d\rceil\le n/4$ for large
$N$. The discarded absolute sum is $o(1)$ by $\ln r\ge1/(2d)$. This proves
(7).

### 5.2. Errors and loss variation

Predict the bit at date $t$ by the nearest bit in complex distance to
$-\sum_{j=1}^{m_*}P_j b_{t-j}$, breaking ties towards zero. Pad to memory at
least one, using $m_*=\max(1,\deg P)$ in this argument. Write $v_t$ for the
weights including damping when present.
Cauchy-Schwarz gives $\|P\|_A\le2\sqrt{m_*+1}\,d^\delta$. Start a new piece
at each date of height below $n^4$ in $[0,N)$, keeping the initial and
final boundaries. There are at most $1+n^4$ pieces by simplicity. Take a longest
piece, of length $L\ge N/(1+n^4)$. Its first height is at most $n^4+p$.
Relabel dates relative to this start for the next argument. For $t>m_*$
within this piece,

$$
\|P\|_A(v_{t-m_*}-v_t)
\le \|P\|_A m_*(n^{-4}+N^{-1})=o(1).
$$

This choice of piece avoids assuming a last-visit rate for a fixed escape.

Put $B_*=2^{m_*}\le N^{1/4}$. On each interval $[r,4r)$ inside the piece with
$r\ge\lceil\sqrt N\rceil$ there is an error. Otherwise two memory states
between $r$ and $r+B_*$ coincide. At those two dates the future bits agree
for at least $3r-B_*$ steps, so the two distinct sites agree modulo
$2^{3r-B_*}$. Both are at most $(n^4+p)2^{r+B_*}$, a contradiction. Taking
successive factors of four produces $\gg\log N$ distinct errors.

At any such error, in the original date coordinates,
$|\widehat{fF}(t)|\ge\eta/8$. Otherwise replacing $f$ by $P$ costs at most
$\|P-f\|_A$ in that coefficient and replacing the preceding weights by $v_t$
costs $o(1)$ as above. After division by $v_t\ge\eta$ the predictor is then
within $1/2$ of the true bit. Orthogonal projection onto the error dates
gives

$$
d^{2\delta}J_{U_N}(F)\ \gg\ \log N .
$$

Also $\|F\|_\infty\le 2N$ by the geometric sum. The holes of $E$ inside $U_N$
cost at most four units of energy. This proves (6). The proof works unchanged
without losses. The point of this estimate is the varying collection of
holes.

### 5.3. What remains on general measurable sets

For any positive-measure $E$ the construction gives a finite scale inequality
whenever the stated mask estimates hold. More directly, for **any** union
$U$, bounded $f$ supported there, and polynomial $P$ with constant one and
$\|P-f\|_A\le\eta/8$, the argument yields

$$
J_E(F)\ge\frac{\eta^2\,b}{64\|f\|_\infty^2}-4N^2m(U\setminus E),            \tag{8}
$$

where $b$ counts prediction errors at dates $m_*\le t<N$ satisfying
$\|P\|_A(v_{t-m_*}-v_t)\le\eta/8$. This allows other majorants. A continuous
minorant alone cannot be positive anywhere for a closed nowhere dense $E$.

One can also charge the holes locally. Write
$\Delta_N=\sup_{I:m(I)=1/N}m(I\cap(U\setminus E))$. For both readings the
subtraction in (8) can be replaced by $C_5 N^2\Delta_N$ for an absolute
constant. Indeed on each of $N$ equal arcs $I$, in the coordinate of period
one,

$$
\sup_I |F|^2\le 2N\int_I |F|^2dm+\frac2N\int_I |F'|^2dm .
$$

Start from a point at most the mean square and apply Cauchy-Schwarz to the
integral of the derivative. Sum over the partition and use
$\int|F|^2=O(N),\ \int|F'|^2=O(N^3)$ by orthogonality, grouping the radial
coefficients in blocks of length $N$ with squared damping at most $e^{-2j}$
in block $j$. Thus (6) still holds if the symmetric difference condition is
replaced by $m(K\setminus U_N)=o(1)$ and $\Delta_N=O(N^{-2})$ with $U=U_N$.
Only the first condition is needed to bound $\int B$ in the predictor
construction. This local estimate allows dispersed leakage.

For a separate test on exit polynomials, extend the observed bits on
$0\le t<N$ by zero on both sides and for fixed $h>0$ integral put
$d_t=b_t-b_{t-h}$, $D=\sum d_t^2$, $Z(z)=\sum d_t z^t$. Write
$a_\infty=\lim w_t>0$. For $D\to\infty$,

$$
\|(1-z^h)F-a_\infty Z\|_2=o(\sqrt D).                            \tag{9}
$$

On mismatches use convergence after any fixed prefix. On matched ones the
absolute differences sum to at most $h$ by telescoping. The lag predictor
itself gives $D\gg\log N$ by the repeated-state argument starting from $p$.

Assume a fixed nonzero signed pattern $P_0=\sum_{a=0}^s e_a z^a$ with
coefficients $0,\pm1$ occurs at $k\ge cD$ positions $v$ in $d_t$, with **zero
guards** of length $H\to\infty$ on both sides and disjoint copies. Put
$Y=\sum_v z^v$. Assume only the following cross bound, with no signed
cancellation needed if the absolute entries are used instead,

$$
\sum_j\left|\sum_v d_{v+j}\right|^2\le C_4 k^2.                  \tag{10}
$$

Then for every fixed measurable $E$ of positive measure

$$
\liminf \frac{4J_E(F)}{k}
\ \ge\ a_\infty^2\left(\int_E |P_0|\,dm\right)^2>0.              \tag{11}
$$

In fact $Z\overline Y/k$ has bounded $L^2$ norm by (10) and each fixed
Fourier coefficient eventually equals that of $P_0$. Test against
$1_E\overline{P_0}/|P_0|$, zero at roots. Polynomial approximation in $L^2$
follows by approximating sets in measure by finite unions of intervals,
smoothing endpoints and applying $K_d$. Thus the integral tends to
$\int_E|P_0|$. Apply Cauchy-Schwarz with $\|Y\|_2=\sqrt k$, then (9) and
$|1-z^h|\le2$. A nonzero polynomial has finitely many roots, proving
positivity.

For example copies of $1-z$ centered at $8^j,\ 1\le j\le n$ have fixed
lag-one correlation $-D/2$. Use the last half as representatives, with
growing guards. Positive differences of powers of eight are unique by
removing the exact power of eight and comparing the remaining factors. Thus
the fourth moment of the full representative sum is $2n^2-n$ by counting
equal differences. Restricting one list cannot increase this unsigned count,
and two translates give (10) by the triangle inequality. These are
illustrative words, with no claim of realization on one native escape. The
test allows a residual part outside the copies subject only to the cross
bound. It avoids demanding vanishing short correlations of the entire
difference sequence. Lack of both an approximation rate in (6) and any
control of the remote correlations still leaves a genuine gap.

### 5.4. A finite comparison

For $z=e^{i\phi}$ the function $-\cos\phi\,|(1-z)/2|^8$ is bounded above by
the indicator of $\cos\phi<0$. Its integral against $|F|^2$ equals minus the
sum of adjacent coefficient products of $((1-z)/2)^4 F$ by orthogonality for
real coefficients. This tests finite observations without presuming an
escape. The guarded pattern criterion uses the additional hypothesis (10),
and the general measurable case without either type of control remains open.
