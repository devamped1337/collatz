---
name: theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/_proof
desc: |
  Count deletions at the first tilted minimum or cut instead
  at the prescribed odd return. The signed kernel is a binomial
  mass times its slope. Average the threshold over the irrational
  phases, and use strict suffixes farther from the center.
tags: []
sources: []
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/_index|L15657]]
using the two root choices in
[[theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/_proof|L15656, proof Sections 1–7]].
We cite equations from that proof by prefixing them with
a letter A. All unmarked logarithms are binary.

## 1. Coordinates and exact weights

Use $T(2x)=x$, $T(2x+1)=3x+2$, $\theta=\log 3$,
$d=2-\theta$, and $\sigma=1/128$. Write
$U(x)=(3x+2^{v_2(x)})/2$ and $Q_m=(2/3)^m U^m$.
The multiplier for $Q$ at each odd site $v$ is
$1+1/(3v)$, since $U$ commutes with doubling.
Consequently $Q_m(x)$ increases to $Q(x)$, infinite
on periodic basins and finite on escape by the elementary
reciprocal bound of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].
On the basin of cycle $C$ with period $P_C$ and $k_C$
odd departures,
$$
       \log Q_i(z)=\tau_C i+O_z(1),\qquad
                     \tau_C=P_C/k_C-\theta>0                   \tag{5}
$$
by multiplying around a lap. In particular $\tau_1=d$
on the component of one and every other cycle satisfies
$\tau_C\le\log(10/9)<d$ since each odd site is at least three.

In the rectangle $x\le X$, $Q_m(x)-\alpha x\le B$ take
$0\le\alpha\le1$, $(1-\alpha)X\le B$. We use
$$
 \begin{gathered}
 \lambda=X/B,\quad a=(\log\lambda)_+,\quad
 a_- =(-\log\lambda)_+,\quad L=\log\min(X,B),\\
 n=m-a_-/d,\quad \Delta=L-dn=\log B-dm,\quad p=2n+\Delta,\\
 \rho=n/p,\quad b=1-\rho,\quad \tau=\ln(2b),\qquad
 I=p\ln2\,(1-H_2(\rho))=\tau\Delta-n\ln M(\tau).
 \end{gathered}                                                   \tag{6}
$$
Here $M$ is the moment in A(5)–A(8), $H_2$ is entropy
in bits, and $n$ need not be integral. We always have
$\Delta=o(n)$ and $n\to\infty$. In particular
$\tau=\Delta/(2n)+O((\Delta/n)^2)$,
$I=(1+o(1))\Delta^2/(4n)$, and
$\ln B_\tau=d\tau+O(\tau^2)$ for $B_\tau=e^{d\tau}M(\tau)$.

Cut at the earliest minimum of $2^{\sigma i}T^ix$.
Each start occurs once with a head $z$, $j$ strict gaps
backwards from $z$, and $e$ initial halvings. Use
$H_j,V_j$ of A(5), $t=H_j+e$, and
$$
   x=2^{t-\theta j}(z-V_j),\qquad
   Q_m(x)=2^{t-\theta j} F,\qquad
   F=\begin{cases}
       Q_{m-j}(z)&j\le m,\\
       z-V_{j-m}&j>m .
      \end{cases}                                               \tag{7}
$$
These follow from the multiplier formula through the
first $j$ or $m$ odd departures. Put $D=2^{L+a+\theta j-t}$.
The starts deleted from the interval have mark
$$
               z-V_j\le D<\lambda(F-\alpha(z-V_j)).            \tag{8}
$$
For each $z,j,t$ the signed count of these deletions,
odd minus even, divided by $Xe^{-I}$ is
$$
    D^{-1+\tau/\ln2} e^{-\tau a} B_\tau^{j-n}
                                   S_j^\tau(G,t),              \tag{9}
$$
where $G$ denotes the test (8) and $S$ is from A(17).
The unsigned count uses $C$ in place of $S$. Indeed
$t-2j=\Delta+a+d(n-j)-\log D$ and (9) follows on
dividing out A(17). At a tilt other than the one in
(6) the same calculation holds with $I$ replaced by
$\tau\Delta-n\ln M(\tau)$. In particular at zero
tilt all counts are divided by $X$. The signed answer
$R$ is minus the signed deletion plus a term bounded
by one before normalization. That term is negligible
even on dividing by $Xe^{-I}$ since $L=dn+o(n)$.

Always $D\ge c_0z$ on the source interval by A(6).
For fixed $j$ the sum over integer $t$ there of
$D^{-1+\tau/\ln2}(1+|\ln D|)$ is $O(z^{-1+\eta/2})$
for small $|\tau|$, with $\sum_z z^{-1+\eta}<\infty$
by L15656, proof Section 1. Thus large $D$ and large
heads have summable bounds. Also $t-\theta j\ge\sigma t$,
so $t,j=O(L+a)$.

If $\lambda\le1$ a deletion with $j\le m$ requires
$$
        c_0z\le D<\lambda Q_{m-j}(z)
                    \le z(4/3)^{n-j},
$$
hence $j\le n+O(1)$. At $j>m$ we need $c_0z<\lambda z$
and so $m-n=O(1)$. For either source ratio, at
$j=m+l>m$ (8) gives
$$
            0\le D-(z-V_j)<\lambda(V_j-V_l)
                                    \ll2^{a-\sigma l}           \tag{10}
$$
because $\lambda(1-\alpha)\le1$.

## 2. Clipping the marks

We specify how to use A(15) even when the second
threshold depends on some of the earlier gaps. In the
range of A(12) set $E=0$ here. Otherwise use
$E=\exp(-c\ln^2(1/u))$ with $|\tau|\le 2u$ as in A(13).
At $j=m+l>m$ with $l>C_0(a+1)$ for sufficiently large
absolute $C_0$, (10) forces $V_{\lfloor l/2\rfloor}$
within $O(2^{-\sigma\lfloor l/2\rfloor})$ of $z-D$.
Thus the mark costs $O(e^{-c_1l+jE})$ in $Z_j^\tau$.
This bound also controls either kernel, since $b^e\le1$.

Suppose now $l\le l_0$ when $j>m$, and put
$r=\lceil K l_0\rceil\le j$ with $K$ large. Replace
$V_j$ by $V_r$ in (8), keeping $F$ unchanged. The
same replacement is allowed in its retained version
$z-V_j\le D$, $\lambda(F-\alpha(z-V_j))\le D$.
Changes cost
$$
                        O(e^{-c_2 l_0+jE})                      \tag{11}
$$
per $z,j,t$ before the prefactor. Indeed a change puts
$V_r$ in one of two intervals of length $O(2^{-\sigma r})$,
dividing out $\lambda\alpha$ at the second threshold
unless $\alpha=0$, when that test is constant in $V_j$.
For $j\le m$ both intervals are fixed and A(15) applies.
For $j>m$ take $l_0$ integral. Discard $H_{l_0}>40l_0$
by first using $3^{2l_0}\Pr_\tau(H_{l_0}>40l_0)$
at lengths $l_0$ through $2l_0$, then A(14). This
costs $O(e^{-c_3l_0+jE})$ by the moment at $4/3$.
The remaining prefixes through $l_0$ have at most
$2^{40l_0}$ possible values by counting compositions.
Apply A(15) to the interval for each possible $F$,
without requiring that particular prefix. Taking
$K$ after the decay constant in A(15) proves (11).
The single-root test now uses at most $r$ gaps.

## 3. At the central scale and at small positive tilts

For the relative asymptotic write
$w_A(n)=\exp(-A\sqrt{\ln n})$. We first treat
$0\le\Delta\le n w_A(n)$ with
$$
                   a(\tau+1/\sqrt n)=O(1).                    \tag{12}
$$
The central case below will also allow $\lambda\ge1$,
$-\Delta=O(\sqrt n)$, $\Delta<0$, $a=O(\sqrt n)$.
Work along subsequences. There are two cases.

* In the central case $\Delta=O(\sqrt n)$, use zero tilt
  in (9). Then $a=O(\sqrt n)$.
* In the other case $\Delta/\sqrt n\to\infty$, use (6)
  in (9). Then $a=O(1/\tau)=o(\sqrt n)$.

Use (10) to discard $l>l_0=\lceil C_1(a+\ln n)\rceil$
with $C_1$ sufficiently large. If $j>m$ occurs then
$m-n=O(1)$ for $\lambda\le1$ and $m=n$ otherwise.
Consequently $B_\tau^{j-n}\le\exp(O(\tau(l+1)))$
on the discarded tail, which (10) and the following
bound absorb. For $j<n/2$ in the second case the
factor $B_\tau^{j-n}$ suffices. In the central case
the range $j<n/2$ with $\log D\le dn/4$ has
$t-2j\gg n$. For $j$ below a sufficiently small
constant times $n$, use $3^j$ times the independent
geometric upper tail for $H_j+e$ with spare weights
$2^{-e}$. For the other $j<n/2$ use A(12) with an
empty mark from $\lfloor n^{1/4}\rfloor$, at power
40, and A(18), giving $O(n^{-9})$
per cell by the binomial tail and the exponential
bound on the initial total above $40n^{1/4}$. The
range $\log D>dn/4$ is exponentially small by the
geometric sum in Section 1, weakening the exponent
on $z$ to $-1+\eta$.

In the remaining range apply (11) with $r=\lceil K l_0\rceil$.
All discards so far cost $O(n^{-5})$ in the units of
(9), since $B_\tau^{j-n}$ is bounded on the retained
indices. In the central case use that factor at zero
tilt. Put $s_0=\lfloor n^{1/4}\rfloor+2r$. Use A(12)
with power 40 to convolve from $s_0$ to $j$, at total
cost $O(n s_0^{-39})$. At duration $h$ in the initial
measure the remaining kernel is A(18) with
$N=j-s_0$, $T=t-h$.

Here are bounds justifying the truncations and leading
terms in that kernel. In the central case, on
$|j-n|\le C\sqrt n$ and bounded $D$ we may use
$h=2s_0+o(\sqrt n)$ in mass, uniformly in $y=z$.
Indeed at any length $s\to\infty$, zero tilt gives
$H_s=2s+O_{\rm prob}(\sqrt s)$ uniformly, by A(12)
applied from $\lfloor s^{1/4}\rfloor$ with initial
total at most $40s^{1/4}$ and the variance of the
remaining independent gaps. The notation means the
mass outside a sufficiently large multiple of $\sqrt s$
is arbitrarily small. The signed kernel is uniformly
$O(1/n)$ by Stirling, with bound
$$
        O(n^{-1})\exp(-c_4(T-2N)^2/n)
$$
for $N\asymp n$, $N\le T=O(n)$. On $h\le40s_0=O(\sqrt n)$
this bounds the tails in $|j-n|$ by a Gaussian after
shifting its center by $O(\sqrt n+|\log D|)$.
More precisely the sum over $j$ at fixed
$k=\lfloor\log D\rfloor$ is $O(1/\sqrt n)$, since
$t-2j=\Delta+a+d(n-j)-k+O(1)$, and $h>40s_0$
costs exponentially little. The summable bound in
Section 1 thus permits first fixing finitely many
heads and bounded $D$, then letting $C$ tend to infinity.
Stirling gives the signed kernel on this central window,
up to $o(n^{-1})$ in integrated error per cell, as
$$
       -\frac{w_j}{2n\sqrt{\pi n}}\exp(-w_j^2/(4n)),
                  \qquad w_j=\Delta+a+d(n-j).                 \tag{13}
$$
Here $w_j$ is a scalar for this formula only.

In the second case $s_0=o(\sqrt n)$. For $h\le40s_0$
a bound for the kernel is
$$
 O\!\left(\frac{\Delta+a+|n-j|+|\log D|+s_0}{n^{3/2}}\right)
$$
from A(18) and the upper bound on a binomial atom.
Use the exponential tail in $h$ otherwise. On $j<n$
the additional weight in (9) is at most $e^{-c_5\tau(n-j)}$.
Thus $n-j>C/\tau$ costs $O(e^{-c_6 C}/\sqrt n)$,
using $\Delta/\tau\asymp n$ and $\tau^{-2}=o(n)$.
Again large heads and large $D$ have the summable
bound from Section 1 times $O(1/\sqrt n)$.
On the retained range, $|n-j|=O(1/\tau)$ and
$T=p+O(s_0+1/\tau)$ for bounded $D$. Stirling now
gives the signed kernel and the factor beside $D$
in (9) as
$$
    -(1+o(1))\frac{\Delta}{p\sqrt{\pi n}},\qquad
                 (1+o(1))e^{-\tau a+d\tau(j-n)}.              \tag{14}
$$
Indeed $N-\rho T=o(\sqrt n)$ and $T-2N\sim\Delta$.
Here $D^{-1+\tau/\ln2}$ can be replaced by $D^{-1}$
on bounded ranges.

## 4. The limit at a head

We identify the measure on $V_r$ in the initial
convolution. Under the strict zero-tilt weights the
law of every fixed number of initial gaps converges in
variation by A(10)–A(12), summing the mass errors
uniformly over prefix events. The limiting finite
measures are consistent and have common mass $c_z$.
Since $V_j-V_l\ll2^{-\sigma l}$ on strict paths,
their offset has a limiting law $\beta_z$ on
$0\le V\le(1-c_0)z$. In both cases of Section 3
the $s_0$-gap measure on $V_r$ converges weakly to
$\beta_z$. To see this at nonzero tilt, telescope A(12)
from any sufficiently large fixed length on a fixed
prefix mark, then let the tilt go to zero at fixed
length. The summable tail is uniform. Finally let the
number of marked gaps increase using A(6).

The limiting population measure at this head, including
initial halvings, is
$$
                d\nu_z(V)=\frac{2}{d\ln2}\frac{d\beta_z(V)}{z-V}.
                                                                   \tag{15}
$$
Here is a direct normalization check. Count all starts
through $X$ at this head with any continuous test of the
offset. Use (7)–(9) with source test $z-V_j\le D$ only,
$L=\log X$, $n=L/d$, $a=\Delta=0$, and the unsigned
kernel. Clip at $\lceil C_1\ln n\rceil$ by A(6), A(15)
and uniform continuity, with the continuity cost bounded
by the total population. The estimates of Section 3 for
the central case hold with the unsigned Gaussian bound
$O(n^{-1/2})\exp(-c_4(T-2N)^2/n)$, now on both sides of
$n$ with $j=O(n)$ by strictness. In particular no truncation
at $m$ is used. The leading unsigned kernel is
$(\pi n)^{-1/2}\exp(-d^2(n-j)^2/(4n))$. Its sum tends
to $2/d$ by integration.

For fixed $0<u<v\le\infty$ the sum over integer $t$ of
$D^{-1}$ on $u\le D<v$ is a periodic function of
$L+a+\theta j$ of mean $(1/u-1/v)/\ln2$ and variation
$O(1/u)$. The mean follows by integrating over one
period and the variation by summing the endpoint jumps
and smooth pieces. For $v\le u$ the sum is zero.
Irrational rotation by $\theta$ averages such functions
uniformly over the initial phase and these endpoints
when $u$ is bounded below. Indeed the discrepancy of
intervals tends to zero uniformly by trigonometric
approximation on a fixed fine grid and geometric sums.
Integration against functions of bounded variation then
gives the assertion, including either convention at a
jump. On intervals of length $O(W)$ with $W\to\infty$
this gives error $o(W)$ in the sum, also after weighting
by functions of uniformly bounded supremum and variation
by partial summation. Use $W=\sqrt n$ in the present
count and (13), $W=1/\tau$ in (14), after taking out
the respective kernel scales. We may sum over all $t$
in the leading terms because the previously discarded
large $D$ have the geometric bound. The initial gap
measure is common to all these terms. Apply this
averaging before integrating in that measure. This
proves (15) with $u=z-V$, $v=\infty$.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the masses $\pi(z)=\nu_z(\mathbb R)$ sum to one, with
$\pi(1)>0$. Their sums over cyclic components are the
densities $d_C$. On escaping heads the image of $\nu_z$
under $q=(z-V)/Q(z)$ gives the contribution to the
limiting law $\mu_E$ of $x/Q(x)$ by (7) with $m\to\infty$
at fixed $x$. Sum over these heads by total variation
convergence in L13778. In particular $0<q<1$ there
because $Q(z)\ge z+1/3$. This identifies the exact
unconditional mass convention of the statement.

## 5. Summing up to a moving boundary

Use $W=\sqrt n$ or $W=1/\tau$ as in Section 4.
At a fixed head suppose first that the upper endpoint
is infinite and the sum runs to $j\le n+c$ with
$c=O(W)$. After the phase averaging, the contribution
of the head to $2\sqrt{\pi n}\,e^I R/X$ is
$\pi(z)$ times the following factor, up to $o(1)$,
$$
 \begin{cases}
  \exp(I-(\Delta+a-dc)^2/(4n)) &\text{in (13)},\\
  \exp(-\tau a+d\tau c) &\text{in (14)} .
 \end{cases}                                                     \tag{16}
$$
Indeed integrate the negative of (13) up to the
endpoint by substituting $w=\Delta+a+d(n-j)$. The
integral is $e^{-(\Delta+a-dc)^2/(4n)}/(d\sqrt{\pi n})$.
In (14) use $\Delta/p\sim\tau$ and sum the exponential.
Rounding the endpoint makes an $o(1)$ difference on
the displayed scale. These calculations use the tail
bounds of Section 3, and work also with $c/W\to-\infty$,
giving zero in that limit. For a fixed upper endpoint
$v$ at offset $V$, multiply the integrand in (15) by
$(1-(z-V)/v)_+$. In applying this rule we can first
hold the gap measure fixed at length $s_0$ and use
$V_r$, then pass to its weak limit, because the
averaged expression is continuous. All upper endpoints
used below are positive where the deletion is possible.

Take subsequences on which $\lambda$ has a limit in
$[0,\infty]$ and $\alpha$ has a limit.

**Finite positive limit.** Here $a,a_-=O(1)$, and
the $O(\ln n)$ terms with $j>m$ have negligible
contribution since $\ln n=o(W)$. For $m-j\ge k_0$
sandwich $F$ between $Q_{k_0}(z)$ and $Q(z)$.
Discard the bounded number of intervening terms
and let $k_0\to\infty$ after the averaging. With
$c=m-n=O(1)$ the factor (16) tends to one.
The upper endpoint is $\lambda(Q(z)-\alpha(z-V))$,
giving the integrand
$(1-q/(\lambda(1-\alpha q)))_+$ on escaping heads
and one on periodic heads.

**Limit zero.** At an escaping head the upper endpoint
tends to zero and no deletion remains. On a periodic
head we have $j\le m$ and by (5)
$$
  \log(\lambda Q_{m-j}(z))=\tau_C(n-j-\omega_C)+O_z(1),
      \qquad \omega_C=a_-(1/\tau_C-1/d)\ge0.                   \tag{17}
$$
The subtracted part is $O_z(\lambda)$. Outside
$|n-j-\omega_C|\le\epsilon W$, bounded $D$ pass
the upper test on the side $n-j>\omega_C$ and fail
on the other side, for fixed $\epsilon>0$ and large
$n$. The window costs $O_z(\epsilon+1/W)$ on the
normalized scale. Let $\epsilon$ decrease to zero
and take $c=-\omega_C$ in (16). This gives
$$
                   e^{-d\tau\omega_C-d^2\omega_C^2/(4n)}+o(1).
$$
Indeed in (13) use $I=\Delta^2/(4n)+o(1)$ and
$\tau=\Delta/(2n)+O(1/n)$ from (6), even though
the summation itself used zero tilt. In (14),
$\omega_C=O(W)$ gives $\omega_C=o(\sqrt n)$.
If $\omega_C/W\to\infty$ both answers tend to zero.

**Limit infinity.** Now $m=n$, and at $j<m$ the
upper endpoint tends to infinity since $F\ge z+1/3$.
At $j=m+l>m$ after clipping it equals
$$
            \lambda(1-\alpha)(z-V_r)+\lambda(V_r-V_l).
$$
For $l\to\infty$ with $l\le l_0$ we claim
$$
              \log(V_r-V_l)=-dl+o(l)
                     \quad\text{in the initial measure}.      \tag{18}
$$
For clarity, for each fixed $\epsilon>0$ the measure
of absolute errors $>\epsilon l$ tends uniformly to
zero. At any $s\le r$ tending to infinity, the cost
of $|H_s-2s|>\epsilon s$ in $W_s^0$ is $O_\epsilon(s^{-5})$
by A(12) convolved from $\lfloor\sqrt s\rfloor$ and
the independent geometric tails. At $k=s+\lfloor s/10000\rfloor$
the same test in $W_k^0$ also costs $O_\epsilon(s^{-5})$.
Either $|H_k-2k|>\epsilon s/2$ or the last $k-s$ gaps
deviate by more than $\epsilon s/2$. For the latter
pack through $s$ by A(8) with $u=k-s$ permitted by
A(6), then average the remaining unrestricted gaps.
Their exponential tail absorbs the polynomial. Through
$k$, changing the tilt costs $O(1)$ at total $\le40k$
by $|\tau|r=O(1)$, and the higher totals have an
exponential bound. From $k$ to $s_0$ telescope A(12)
with this prefix event and power 40. The errors sum
to $O(s^{-39})$. Sum these bounds from $s=l+1$ to
$r$. On the complementary set bound the sum in A(5)
from below by its first term and from above by a
geometric series, then decrease $\epsilon$ to obtain (18).

Discard $l\le\sqrt W$ and $j=m$, costing $o(1)$.
For $l<a/d-\epsilon W$ the second term of the upper
endpoint tends to infinity in measure, and for
$l>a/d+\epsilon W$ it tends to zero in measure by
(18) and $l_0=O(W)$. Exceptional marks cost $o(1)$
by the geometric bound before averaging. On the latter
side $\lambda(1-\alpha)\le1$ leaves at most an
arbitrarily short right neighborhood of $z-V_r$.
Its contribution vanishes by the mean formula.
The intervening window costs $O_z(\epsilon+1/W)$.
Thus take $c=a/d$ in (16), with factor tending to one.

The summable bounds of Section 3 now permit summing
over all heads. Dominated convergence also applies to
the coefficients on the right of (1), with the escape
integral tending to the whole escape mass when
$\lambda\to\infty$. This proves (1) under (12) and
the asserted central extension on the negative side
in this range of $a$. In particular the coefficient
is bounded below by $d_1>0$, and tends to $d_1$
when $\lambda\to0$ and $a_-(\tau+1/\sqrt n)\to\infty$
by (5).

## 6. Global cells at the wider positive displacements

For (2) take $u=\Delta/n$, $n^{-1/40}\le u\le
\exp(-A\sqrt{\ln\ln n})$ and put
$$
 E=\exp(-c\ln^2(1/u)),\qquad
        L_0=\lceil K_0(nE+\ln n)/u\rceil=o(nu^2).              \tag{19}
$$
Use $c>0$ sufficiently small for all the A estimates,
$A$ sufficiently large thereafter. Make $K_0$ sufficiently
large that the errors below are negligible against
$u^2\exp(-C_2(nE+\ln n))$ for any previously fixed
$C_2$. All counts here and below are in units of
$Xe^{-I}$ unless otherwise specified.

Consider all deletions for $\lambda\le1$. For $\lambda>1$
consider just $j<m$ with $a\le8m$ here. The full
unsigned deletion count is at least
$$
                        \exp(-C_2(nE+\ln n))                    \tag{20}
$$
for $\lambda$ bounded above by any fixed constant,
with $C_2$ allowed to depend on it. Indeed take
$z=1$, $j=\lfloor n\rfloor-4$, $t=\lfloor L+a+\theta j\rfloor$.
Then $1\le D<2$, and $\lambda(Q_{m-j}(1)-1)>2$
since $Q_k(1)=(4/3)^k$ and $(4/3)^4-1>2$. Thus the
whole strict cell is deleted. The duration lies within
$O(1)$ of $pj/n$ and A(19) applies in (9).

For $j\le m$ retain only $|n-j|\le L_0$, $a\le L_0$,
$|\log D|\le L_0$. By Section 1 we have $j\le n+O(1)$
on the relevant cells. Now A(13) in (9), together with
$\ln B_\tau\asymp u$, $\tau\asymp u$ and the geometric
sum over $D$, gives tail cost
$O(n e^{nE-c_7uL_0})$. For large $D$ use part of the
exponent reserved by $\sum_z z^{-1+\eta}<\infty$.
If $j=m+l>m$ is being counted then $\lambda\le1$
and $m-n=O(1)$. At $l>L_0$ use Section 2 with (9)
to get total cost $O(e^{nE-c_8L_0})$. At $l\le L_0$
also impose $|\log D|\le L_0$, with an exponentially
small tail in $L_0$ after the factor
$\exp(nE+O(u L_0))$. Clip in all cases by (11)
with $l_0=L_0$ and $r=\lceil K L_0\rceil$, at a
similarly negligible cost. The unsigned mass is at
most $\exp(O(nE+\ln n))$ since $uL_0=O(nE+\ln n)$.

We record the comparison that will also apply later
with $j=m$, $t$ replaced by a local duration. All
retained cells have $t-2j=\Delta+O(L_0)$ and
$j=n+O(L_0)$. The mark is fixed before gap $\lfloor j/2\rfloor$.
Apply A(21) at $(h,k)=(0,1)$ in its signed form,
since $|t/j-2|\le2u$, $j\ge u^{-40}/2$, and the
logarithmic condition there follows by increasing $A$.
Multiplying the raw comparison by $a_\tau(j,t)$ of A(17)
does not increase the additive error beyond its numerator,
because this weight is maximal at the tilt centered at
$t/j$. We obtain
$$
 S_j^\tau(G,t)=
    \left(-\frac{\Delta}{p}+O(u^2)\right) C_j^\tau(G,t)
       +O\left(e^{-c_9(n^{3/4}+n E^{1/2})}\right).             \tag{21}
$$
Here $(2j-t)/t=-\Delta/p+O(L_0/n)$, and the other
ratio error is $o(u^3)$. Summing the additive errors
in (9) costs the displayed bound times $\exp(O(nE+\ln n))$,
negligible against $u^2$ times (20) since $E\to0$.
This proves (2) for $\lambda\le1$ by subtracting
the deleted signed sum from the ordinary interval.
For $\lambda>1$ it gives the needed comparison
on $j<m$ with the stated absolute error.

## 7. Large ratios and the part before the prescribed return

All remaining cases have $\lambda\ge1$, $n=m$.
For the narrow range take subsequences still to be
treated in Sections 3–5.

* At $|\Delta|=O(\sqrt m)$ take $a/\sqrt m\to\infty$,
  use zero tilt and count deletions. The units in this
  case only will be $X$.
* At $\Delta/\sqrt m\to\infty$ take $\tau a\to\infty$,
  use (6) and count deletions.
* At $-\Delta/\sqrt m\to\infty$ assume $\ln\lambda\ge C I$
  and use (6) to count retained starts.

In the wider range (2), (4) count deletions for $\Delta>0$
and retained starts for $\Delta<0$, with the same condition
on $\ln\lambda$ for the latter. Here $u=|\Delta|/m$ and
use (19) with this $u$.

First suppose $a\le8m$. At positive displacements of
the wider range Section 6 already handles $j<m$.
For the other cases the following bounds allow us
to omit $j<m$.

For narrow positive displacements outside the central
case, clip by (11) with $l_0=\lceil C_1\ln m\rceil$,
since $F$ is independent of the gaps. Use (9) and
the kernel bound preceding (14) at this shorter clip.
The cost in signed mass is
$$
          O(m^{-1/2}(1+a/\Delta)e^{-\tau a})+O(m^{-5})
                             =o(m^{-1/2})
$$
as $\tau\Delta\to\infty$. In the central case the
zero-tilt argument preceding (13), with this same
shorter clip, gives $o(m^{-1/2})$ as well. Indeed
on $\log D<a/2$ we are in a Gaussian tail since
$t-2j\ge\Delta+a/2+d(m-j)$. On $\log D\ge a/2$
the geometric tail suffices. For $j<m/2$ use also
the split at $\log D=dm/4$ of Section 3. All durations
are still $O(m)$.

At negative displacements outside the central case
the retained starts with $j<m$ have signed and
unsigned masses bounded respectively by
$$
              O(e^I\lambda^{-\eta}/\sqrt m),
                         \qquad O(e^I\lambda^{-\eta}).          \tag{22}
$$
To see this, work at zero tilt first. At $j<m$ we need
$D\ge\max(c_0 z,\lambda/3)$ since $F\ge z+1/3$.
For each $j$ and $k=\lfloor\log D-a\rfloor\ge-2$
there is at most one integer $t$, with
$t-2j=\log B-k-dj+O(1)$. On each head, the sum of
$(\lambda 2^k)^{-1}$ over relevant $k$ is
$O(1/\max(\lambda,z))=O(\lambda^{-\eta}z^{-1+\eta})$.
For $k>(\log B)/2$ it is also $O(1/(\lambda\sqrt B))$.
Take the geometric mean of the first and last bounds
with weights $1-\eta,\eta$ to save $B^{-\eta/2}$
in addition to $\lambda^{-\eta}z^{-1+\eta}$. Thus
the trivial bound $O(m)$ over $j$ by A(12) suffices here.

For the other $k$, at $j\le c_{10}m$ with $c_{10}>0$
small, the independent upper tail times $3^j$ is
exponentially small since $t\gg m$. At larger $j$
clip $V_j$ at $r=\lfloor m^{1/4}\rfloor$ by A(15)
since both thresholds are fixed. Convolve from $2r$
using A(12) with power 40 and truncate at $H_{2r}\le80r$.
Up to $O(m^{-8})$ per cell, (13)'s bounds for the
signed and unsigned kernels give
$O(m^{-1})e^{-c_{11}(t-2j)^2/m}$ and
$O(m^{-1/2})e^{-c_{11}(t-2j)^2/m}$ respectively.
The Gaussian sums over $j$ cost $O(\sqrt m)$.
Summing in $k,z$ and restoring $e^I$ proves (22).
Choose $C>3/\eta$. Then $e^I\lambda^{-\eta}\le e^{-2I}$.
This tends to zero and in the wider range is negligible
even against $u^2$ times (20), since $I\sim mu^2/4$.

## 8. Cut at the prescribed return

When $a\le8m$ count $j\ge m$ by taking $y$ to be the
odd site after $m$ odd departures from the odd part
of the start. Use the average problem of L15656,
now with $m$ local gaps, $v=H_m+e$, $V_m$ measured
from $y$. Write
$$
         D'=2^{p-v},\qquad Y=\lambda D',\qquad
         x=2^{v-\theta m}(y-V_m),\quad Q_m(x)=2^{v-\theta m}y .
$$
The local strict test gives exactly $j\ge m$ because
$A(y)$ uses the first occurrence of the minimum and
every preceding site must be strictly higher after
allowing for the tilt. Thus the mark for deletions is
$$
            y-V_m\le Y,\qquad (1-\alpha)y+\alpha V_m>D',         \tag{23}
$$
and for retained starts reverse the second inequality,
including equality. For an absolute $C_3>2/c_0$ we
need only $y\le C_3Y$ by A(6), hence $Y\ge1/C_3$.
Average over odd $y\le C_3Y$ with factor $1/Y$, which
is $C_3$ times the average in L15656. Use tildes for
this normalization. For each $v$ the contributions
in Section 7's units are exactly
$$
              (D')^{\tau/\ln2}
          \big(\widetilde C_m^\tau(G,v),\widetilde S_m^\tau(G,v)\big)
                                                                  \tag{24}
$$
by A(17). This includes the central choice $\tau=0$.
Here $v\le p+a+\log C_3=O(m)$.

If $a>8m$ count all $j$ at this return, with no
strict test. The part $v>6m$ is negligible even
without using (23). It implies at most $m$ odd departures
among the first $6m$ steps. The binomial tail and the
parity bijection bound the relative cost by
$O(e^{-c_{12}m}+2^{6m}/X)$, still exponentially small
on multiplication by $e^I$. For $v\le6m$ we have
$Y=2^{a+p-v}>2^{4m+\Delta}\ge2^{3m}$ for large $m$.
The true interval of $y$ for fixed gaps uses
$0<y-V_m\le Y$ and the second test in (23).
Its length for deletions equals $Yg(D',V_m)$, where
$$
             g(D',V)=\int_0^1 [V+(1-\alpha)Yw>D']\,dw.          \tag{25}
$$
For retained starts use $1-g$. The odd legal lifts
have spacing $2\cdot3^m$ by A(5), so (24) holds with
independent gaps, no factor $3^m$ in the measure,
and mark $g/2$ or $(1-g)/2$. The error before the
prefactor is $O(3^m/Y)$ per duration by summing the
independent probabilities with $b^e\le1$. It remains
exponentially small after that factor since $|\tau|=o(1)$.

In the independent calculation we will use
$$
 \mathbb E_\tau\sqrt{V_s}\ll1,\qquad
  g(D',V)\le\min(1,V/D'),\qquad V_s\ge2^{-g_1}\quad(s\ge1).     \tag{26}
$$
The first bound follows by summing the square roots
in A(5), since $\sqrt3\,\mathbb E_\tau 2^{-g_1/2}<1$
by continuity from $\sqrt3/(2\sqrt2-1)<1$ at zero.
The second uses $(1-\alpha)Y\le D'$.

We also need a bound on how often the global minimum
lies near the starting level at $y$. Except for
$O(Y^{1-c_{13}})$ odd integers $y\le C_3Y$, we have
$$
                 y>Y^{9/10},\qquad y/A(y)>Y^{1/2}.             \tag{27}
$$
Indeed let $z,l,h_y$ be as in A(7). Under $1/Y$
counting, omit $z>Y^{1/10}$ at cost $O((1+\log Y)Y^{-\eta/10})$
by A(7), head summability and the zero-tilt mass bound.
If $h_y>8\log Y$ then $h_y-\theta l\le\log Y+O(1)$
by A(6), so $l\gg\log Y$ and $h_y<1.9l$ for large
$Y$. This costs $O(e^{-c_{14}l})$ in zero-tilt mass
at the head. In fact apply A(13) at a sufficiently
small fixed tilt $-u_1$ to bound it by
$O(\exp(l(E(u_1)+\ln M(-u_1)-0.1u_1)))$.
Use (10)–(13) of that proof with $u_1$ fixed below
the absolute smallness threshold, for arbitrary $l$.
Summing via A(7) again and excluding $y\le Y^{9/10}$
proves (27) since $A(y)=2^{\sigma h_y}z$.

## 9. Lower bounds for the wider ranges

It remains to verify (20) for positive displacements
at large ratios and for negative displacements with
the retained population. Suppose $a\le8m$ first.

For positive displacements and all sufficiently large
$\lambda$ take $v=\lceil p+3\rceil$, so $1/16<D'\le1/8$.
A positive fraction of the $y$ in $[Y/2,Y]$ are odd
and allow a first gap one with $y_1=(2y-1)/3$ an odd
unit modulo three. This condition occupies fixed classes
modulo 18. By (27) a positive fraction also satisfy
$y\ge3A(y)$, so this first gap preserves the global
strict test since $y_1>y/2$. Complete with a single-root
strict path of length $m-1$ and total $v-1$ from $y_1$
without spare. These paths qualify in (23) since its
second left side is at least $V_m\ge1/2$. Apply A(19)
at duration within $O(1)$ of the center and include the
constant weight on the first gap to get (20).
The bounded remaining ratios are covered by Section 6.

For negative displacements use $v=\lfloor p-7\rfloor$,
$128\le D'<256$. At every odd unit $y\le Y/2$ take
ordinary strict paths of length $m$ and duration $v$
without spare. They satisfy the local test and (23)
with the retained inequality since
$$
 V_m\le\tfrac13\sum_{i\ge1}2^{-\sigma i}<64,\qquad
              (1-\alpha)y+\alpha V_m\le D'/2+64\le D'.
$$
Such $y$ are a positive fraction as $Y\ge128$.
Apply A(19) again.

For $a>8m$ use the independent version of (24).
In the positive case at $v=\lceil p+3\rceil$ the
first gap one suffices for $g=1$. Use zero spare
and the binomial kernel A(18) for the other gaps
to get mass $\gg m^{-1/2}$. In the negative case at
$v=\lfloor p-4\log m\rfloor$ we have $D'\ge m^4$.
The independent exact duration with zero spare has
probability $\gg m^{-1/2}$ by A(18) and Stirling.
The part with $V_m>D'/2$ costs $O(m^{-2})$ by (26).
On the remainder $1-g\ge1/2$ and the prefactor
in (24) is at least $e^{-O(u\ln m)}$. This proves
(20) in all cases.

## 10. Local tails and truncation

For the wider ranges take $u_0=u$ and $L_0$ as in
(19). For the narrow ranges only, set
$$
          u_0=e^{-C_4\sqrt{\ln m}},\qquad
                     L_0=\lceil e^{C_5\sqrt{\ln m}}\rceil
$$
with $C_4$ large enough that $mE(u_0)\le1$, then
$C_5>C_4$. Increase $A$ in the narrow upper limit
so that A(12) holds through $m$ at power 40 and
$(|\tau|+m^{-1/2})L_0^4=o(1)$. In either range put
$r=\lceil K_1 L_0\rceil$ with $K_1$ sufficiently
large. Then $|\tau|\le u_0$ and $r=o(m)$. The costs
of the truncations below, **including the prefactor
in (24) and summing over durations**, are $o(m^{-5})$
in the narrow range, negligible against $u^2$ times
(20) in the wider ranges.

For deletions omit $\log D'>L_0$. In the average
case, if $V_m>\sqrt{D'}$ then for some $i\le m$
$$
             H_i-\theta i\le di/2-(\log D')/3
$$
by geometric summation. A(16) gives cost
$O(m e^{mE(u_0)-(8/3)u_0\log D'})$ before the
prefactor, enough since it grows by at most
$e^{u_0\log D'}$. Otherwise (23) implies
$Y-\lambda\sqrt{D'}<y\le Y+\sqrt{D'}$.
Through $s_1=\lfloor(\log D')/20\rfloor$ gaps,
dropping all legality tests, the mass with this
restriction on $y$ is $O(3^{s_1}(D')^{-1/2})$
or smaller, including rounding since $Y\ge D'$.
Apply A(14) with this restriction from $s_1$ to
get $O(e^{mE(u_0)-c_{15}\log D'})$ at $m$.
In the independent case (26) suffices directly.

For retained starts omit $-\log D'>L_0$.
At $k=-\log D'$ the test forces $g_1\ge k$ since
$V_m\le D'$. Through $s_1=\lfloor k/20\rfloor$ gaps
this costs $O(3^{s_1}2^{1-k})$ at the negative tilt
before any legality test. Propagate by A(14) to get
$O(e^{mE(u_0)-c_{16}k})$, absorbing $e^{|\tau|k}$.
Here $k\le8m+O(1)$ in the average case, so $s_1\le m$
as required. Again the independent estimate is direct.

In the wider ranges omit the opposite tails as well,
retaining $|\log D'|\le L_0$. There the falling factor
$e^{-|\tau||\log D'|}$ alone handles the tail by A(13)
and $|\tau|\asymp u$. For both ranges the prefactor
on what remains is at most $e^{|\tau|L_0}$, bounded
in the narrow range. In particular the whole unsigned
mass in (24) in the wider range is at most
$\exp(O(mE+\ln m))$.

Replace $V_m$ in (23) or (25) by $V_r$. In the average
case use A(16) to exclude poor gains
$H_i-\theta i\le di/2$ at any $i\ge r$, with cost
$O(m e^{mE(u_0)-c_{17}u_0 r})$ before the prefactor.
On good paths $|V_m-V_r|\ll2^{-dr/2}$ so a change
forces $V_r$ within that tolerance of a threshold
depending only on $y$ and the parameters. There are
at most two such thresholds. The second is absent
if $\alpha=0$. To bound this prefix event at lengths
$r\le s\le2r$ first discard poor gains from $r$ to
$s$ at the same cost with $m$ replaced by $s$.
On the rest $V_s$ is within $O(2^{-dr/2})$ of the
threshold. At fixed $y$ and total $h\le40s$ its values
have spacing at least $w_s$, where $w_s\le2^{-dr/2}$,
and weight per value at most $w_s e^{O(u_0 r)}$.
Summing over $h$ costs $O(r2^{-dr/2} e^{O(u_0r)})$.
The higher totals have an exponential tail. Average
and propagate this event by A(14) from $2r$ through
$m$. All these costs are absorbed after multiplication
by $e^{|\tau|L_0}$ since $K_1$ can be taken large,
$u_0L_0/\ln m\to\infty$ in the narrow range, and
$uL_0\ge K_0(mE+\ln m)$ in the wider range.

In the independent case the poor gains beyond $r$
have exponentially small probability in $r$ by ordinary
geometric tails. For each integration variable in (25)
use the spacing $2^{-h}$ for $V_r$ at total $h\le40r$,
by A(8)'s distinctness argument. Each value has probability
at most $2^{-h}e^{O(u_0 r)}$, and $h\ge r$. Summing and
integrating therefore gives the same truncation.

Now (21) applies to the average case in the wider
ranges at $j=m$, $t=v=p+O(L_0)$, with the mark
depending only on $y$ and the first $r$ local gaps.
The absolute errors sum to a negligible amount as
in Section 6. In the independent case truncate at
$H_r\le40r$, again at exponentially small cost.
In A(18) with $N=m-r$, $T=v-H_r$, the exact signed
factor is $-\Delta/p+O(u^2)$ when the kernel is nonzero,
since $r=o(mu^2)$. This proves the required ratio in
(24). Combine with Section 7 and the lower and upper
bounds. For deletions subtract the signed sum from
the ordinary interval. For retained starts keep the
sign. This proves (2) and (4).

## 11. Averaging the initial local gaps

It remains to prove the narrow estimates of Section 7.
Convolve from $2r$ to $m$ with the clipped mark.
Use A(10) with a fixed $q=\lceil e^{C_6\sqrt{\ln m}}\rceil$
for all these lengths, taking $C_6$ large enough for
$\eta_q\le m^{-40}$ and $C_5>C_6$ in Section 10.
Then $q=o(r)$ and $|\tau|\le1/(q+1)$. By A(13)
the masses through $m$ are bounded. Thus the summed
error over all steps and durations is $O(m^{-38})$.
The independent convolution is exact. Truncate at
$H_{2r}=h\le80r$, with an exponentially small loss
in $r$ in either case.

The remaining signed kernel A(18) at $N=m-2r$,
$T=v-h$ is bounded in magnitude by
$$
                           O((|\tau|+m^{-1/2})/\sqrt m)         \tag{28}
$$
uniformly. Indeed the binomial atom is $O(m^{-1/2})$
and its product with $|N/T-\rho|$ is $O(m^{-1})$
by the Gaussian upper bound from Stirling. Use
$\rho=1/2$ at zero tilt. Thus the $O(r^2)$ possible
durations with $1/C_3\le Y<2^{r^2}$ contribute
$o(m^{-1/2})$ by the choice in Section 10.

For $Y\ge2^{r^2}$ the initial mass at $2r$ in (24)
equals, up to $o(m^{-10})$,
$$
     \tfrac12\mathbb E_\tau\,g(D',V_r)
      \quad\text{or}\quad \tfrac12\mathbb E_\tau(1-g(D',V_r)),  \tag{29}
$$
using independent gaps. To see this for the average
problem, remove the exceptional $y$ of (27). Their
cost even with unrestricted weights is $O(3^{2r}Y^{-c_{13}})$.
For the other $y$ all integral extensions of length
$2r$ satisfy the local strict tests. Indeed $V_i\le3^{2r}$
and $x_i2^{-\sigma H_i}\ge(y-V_i)/3^{2r}>A(y)$
for $i\le2r$. The condition $y>V_r$ is automatic.
We can thus count all legal lifts subject to
$0<y-V_r\le Y$ and the second clipped test, at the
same negligible error. The interval lies in $[0,C_3Y]$
and has length $Yg$ or $Y(1-g)$. As before counting
the odd lifts costs $O(3^{2r}/Y)$ and leaves (29).
For the independent case we already have this formula.
The discarded initial totals cost $O(e^{-c_{18}r})$.

## 12. Evaluation of the signed sum

First let $|\Delta|/\sqrt m\to\infty$ in the narrow
range and set $k=v-p$ for deletions, $k=p-v$ for retained
starts. The prefactor in (24) is $e^{-|\tau|k}$.
For $k<0$ the sum of (29) with this prefactor is
$O(1)$, by (26) for deletions and
$1-g\le[2^{-g_1}\le D']$ for retained starts.
Thus (28) makes this part negligible. On $k\to+\infty$
the mass (29) tends to $1/2$ uniformly by the same
bounds on the complementary test.

Fix $C_7>0$. For $0\le k\le C_7/|\tau|$ we have
$T=p+O(r+1/|\tau|)=p+o(\sqrt m)$ and $N=m-o(\sqrt m)$.
So the signed kernel equals
$$
                         -(1+o(1))\tau/\sqrt{\pi m}
$$
by Stirling, since $|\tau|\sim|\Delta|/(2m)$ and
$|\Delta|/\sqrt m\to\infty$. This uniform estimate
allows the initial mass to be used without conditioning
on $h$. The whole interval of dates occurs for deletions
since $a\tau\to\infty$, so $a-k\ge r^2$. For retained
starts $a+k\ge0$, and at most $O(r^2)$ dates have
$Y<2^{r^2}$. In the independent case all required
dates are below $6m$. The sum of $e^{-|\tau|k}$
over the shifted lattice tends, after multiplication
by $|\tau|$, to $1-e^{-C_7}$. The larger $k$ contribute
$O(e^{-C_7}/\sqrt m)$ by (28). Letting $C_7$ increase
proves a signed sum asymptotic to $-1/(2\sqrt{\pi m})$
for deletions and $1/(2\sqrt{\pi m})$ for retained
starts, in units of $Xe^{-I}$.

Finally take $|\Delta|=O(\sqrt m)$ with $a/\sqrt m\to\infty$.
At zero tilt count deletions with $k=v-p$. The part
$k<0$ is negligible as above. For $k\ge0$ use (13)'s
signed Gaussian with $w_j$ replaced by $\Delta+k$
and $n=m$. The initial $O(r)$ shift costs $o(m^{-1})$
per term on bounded multiples of $\sqrt m$, and the
kernel bound $O(m^{-1})e^{-c_{19}(\Delta+k)^2/m}$
handles the tail. For $k\le C_7\sqrt m$ we have
$Y\ge2^{r^2}$ for large $m$ and the mass (29) tends
to $1/2$ as $k$ grows. Integration with respect to $k$
therefore gives the signed deletion in units of $X$
as
$$
                -\frac{e^{-\Delta^2/(4m)}}{2\sqrt{\pi m}}
                                  +o(m^{-1/2}).
$$
Here $I=\Delta^2/(4m)+o(1)$. Combining with Section 7
and changing sign for deletions completes (1) and (3).
In the positive range the limiting coefficient in (1)
is one whenever $\lambda\to\infty$. In the negative
range, bounded $\lambda$ under $\ln\lambda\ge CI$
forces the central case, treated in Section 5.

The narrow and wider ranges overlap since
$n^{-1/40}=o(\exp(-A\sqrt{\ln n}))$. Their coefficients
give strict positivity as stated. No bound on the
remaining escape mass has been used.

## 13. Ordinary height and the shifted cumulative

Take $X=B$, $\alpha=0$. The same proof applies to
$Q_m(x)<B$ with the source bound unchanged. In (8)
the upper endpoint then belongs to the deletion.
For $j\le m$ the test on that endpoint is independent
of $V_j$. For $j>m$ use the same truncation (11),
keeping $V_{j-m}$ unchanged. All interval bounds
include closed endpoints, and Section 4 averages
either endpoint convention. The lower example in
Section 6 has strict room. This proves the claimed
ordinary-height forms, since $Q_m(x)>x$ for $m\ge1$
and the coefficient in (1) is
$1-\int q\,d\mu_E(q)$.

For integer $p$ with $p\ge2m$ let $J$ count odd
departures in $p$ steps from $x$ and $r=T^p x/3^J$.
We have
$$
             r\le3^{-m}\quad\Longleftrightarrow\quad
                   Q_m(x)\le 2^p/3^m,                          \tag{30}
$$
and likewise with strict inequalities. Indeed $2^p r=Q_J(x)$
by the multiplier identity. If $J<m$, then $r>3^{-m}$
and $Q_m(x)\ge Q_J(x)>2^p/3^m$. For $J\ge m$ let
$y$ be the odd site after $m$ odd departures, reached
at duration $v$ including the initial halvings.
The right test is $y\le2^{p-v}$. If $v>p$ the right
test fails and $J=m$, so both fail. For $v\le p$
start with the bound $y\le2^{p-v}$. After $i$ further
steps and $k$ further odd departures the bound is
$3^k2^{p-v-i}$ by induction. Indeed when the current
bound is even and the site odd, the site is at least
one below the bound. This also propagates a strict
inequality. The converse follows from monotonicity of
$Q_j(x)$.

On $1\le x\le2^p$ each reduced denominator of $r$
is a power of three. Every $r<3^{-m}$ has denominator
$N(r)>3^m$, so $r+1/N(r)\le3^{-m}$. Thus cancellation
at each $r$ followed by the positive shift loses only
the positive part of the signed atom at equality.
The shifted cumulative equals the minimum of the
strict and weak sums. This proves the corollary.
