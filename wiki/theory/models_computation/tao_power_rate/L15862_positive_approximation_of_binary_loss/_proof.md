---
name: theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof
desc: |
  Identify the phase mean, smooth the part before the
  tilted minimum, and estimate the distribution of its
  date and odd count. Count rotated crossings in blocks.
  Separate limiting phases only for a finite list at a
  common minimum.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof

***

We prove
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]]
using the product law on escaping components, the
distribution of tilted minima, and two residue estimates.
Use the card's notation, $\chi(x)=3[x\equiv2\bmod3]-1$,
and $1/\infty=0$.

## 1. Normalization and the integral

By [[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_proof|L15861, Sections 3 and 4]],
off $\mathcal E$ we have $Q=\infty$, while $x\le Q(x)\ll x$
on $\mathcal E$. Put $d_r(x)=x/Z_r(x)$, $d_\infty(x)=x/Q(x)$.
Each odd departure from $y$ multiplies $d_r$ by $3y/(3y+1)$,
and an even step leaves it fixed. Since $\mathcal E$ is a
union of meeting components,
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives a weak limit $\mu_{\mathcal E}$ for the atoms at
$d_\infty(x)$ from $x\in\mathcal E$ through $Y$, each with
mass $1/Y$. Adjoining $x/Y$ gives the product limit with
Lebesgue measure on $[0,1]$. Indeed restricting $x/Y\le t$
just scales the original limit by $t$ for $0<t\le1$ by
applying the result at $tY$. Approximate continuous tests
by steps in $x/Y$. The diagonal has product measure zero.
Testing $x/Y\le d_\infty(x)$ proves existence of $\kappa$
and gives
$$
           \kappa=\int u\,d\mu_{\mathcal E}(u)
                        \asymp p_{\mathcal E},                  \tag{4}
$$
where $p_{\mathcal E}$ is the natural density of escape,
the mass of the limit. The comparison uses the absolute
lower bound on $d_\infty$ on escape.

We need the exact limiting constant. For $1\le a\le2$ let
$$
 S_n(a)=\sum_{x\ge1}\chi(x)Z_n(x)^{-a},\qquad Z_\infty=Q,
$$
summing in complete blocks $2^l\le x<2^{l+1}$. The block
sums have a summable majorant uniform in $a$ and in
$0\le n\le\infty$. For $n\ge l$ the height is constant
on each label $(T^lx,J_l(x))$, also at infinity. The
group bound in L15861 (8) of the proof gives
$O((1+l)^{-2})$. For $n<l$ replace $Z_n$ by $x$. The
resulting block costs $O(2^{-l})$ by periodicity of $\chi$.
The error costs $O(2^{-l}(4/3)^n)$ since
$$
        Z_n(x)-x\le\frac13\sum_{i<n} 2^i3^{-J_i(x)}.
$$
Indeed the block average of $3^{-J_i}$ is $(2/3)^i$.
The first $i$ parities are in bijection with residues
modulo $2^i$, as adding $2^t$ preserves earlier bits and
changes the site at date $t$ by the odd number $3^{J_t}$.
Now use $|Z_n^{-a}-x^{-a}|\le2x^{-2}(Z_n-x)$.

It follows that $S_n(1)\to S_\infty(1)$ and
$S_\infty(a)\to S_\infty(1)$ as $a\downarrow1$. For
$a>1$ sum absolutely and split the predecessors of $x$.
Their completed heights are $2Q(x)$ and, on class two
modulo three, $2Q(x)/3$. Consequently
$$
 S_\infty(a)=(3^{1-a}(2^a-1)-1)\sum_x Q(x)^{-a}.
$$
Multiplying the last sum by $a-1$ gives limit $\kappa$.
This follows by integrating the counting function in (4)
against $aY^{-a-1}\,dY$ and using its asymptotic beyond
any sufficiently large fixed cutoff. Hence
$S_\infty(1)=\kappa\ln(4/3)$.

For fixed $n$ let $D_n=\sum_x(1/Z_n(x)-1/Z_{n+1}(x))$,
absolutely convergent by the height increment bound.
Sum through $x\le Y$ and split the second part by first
step. It becomes
$$
 \frac12\sum_{v\le Y/2}\frac1{Z_n(v)}
 +\frac12\sum_{v\le(3Y+1)/2}\frac{1+\chi(v)}{Z_n(v)} .
$$
In differences of the unsigned sums replace $1/Z_n(v)$
by $1/v$ with error tending to zero, since the difference
is $O_n(v^{-2})$ and the coefficients cancel below $Y/2$.
The signed sum converges in increasing order by the same
comparison. Thus
$$
     \int_0^1L_n(s)\,ds=\frac{D_n}{\ln2}
           =\frac{\ln(4/3)-S_n(1)}{2\ln2}
                     \longrightarrow\lambda .                 \tag{5}
$$
For the integral, combine all lifts of the phase into
one real interval for each start and integrate $2^{-s}$.

## 2. The part before the tilted minimum

Put $\mathcal P f(s)=(f(s)+f(s+\theta))/2$. For every
bounded Riemann integrable periodic $f$,
$$
 \mathcal P^h f(s)=\sum_j b_h(j)f(s+j\theta)
              \longrightarrow\int_0^1 f,\qquad
 b_h(j)=2^{-h}\binom hj,                                       \tag{6}
$$
uniformly in $s$. Use zero for impossible indices. For
nonconstant Fourier characters this follows from
$|(1+e^{2\pi i k\theta})/2|<1$ at $k\ne0$ by irrationality.
Then approximate continuous functions by trigonometric
polynomials and bound interval indicators above and below
by continuous functions with arbitrarily close integrals.
The Riemann criterion gives (6).

The even and odd predecessors of $z$ scale its heights by
$2$ and $2/3$ respectively, so that
$$
 L_{n+1}=\mathcal P L_n+E_n,\qquad
 E_n(s)=\frac12\sum_z\chi(z)W_n(z;s+\theta).                    \tag{7}
$$
The sums converge uniformly at fixed date by (5) of
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_proof|the proof of L15861]].

Write $h(x)$ for the first minimizing date of $2^{\sigma i}T^ix$
over $i\ge0$, $P(x)=T^{h(x)}x$, and call $z$ a head if
$P(z)=z$. The minimum exists since the tilted value tends
to infinity, and $h(x)\le128\log x$. Each $P(x)$ is a
head and odd, since halving strictly lowers the tilted value.
Put $L_n^{\rm pre}(s)=\sum_{h(x)>n}W_n(x;s)$. We claim
$$
 \|L_{n+1}^{\rm pre}-\mathcal P L_n^{\rm pre}\|_\infty
                           \ll_A(1+n)^{-A}\quad(A>0).           \tag{8}
$$
For $2z$ the minimum is at $1+h(z)$. For the odd predecessor
$(2z-1)/3$ when defined it is either there or at zero.
Hence the defect equals the term $E_n$ restricted to
$h(z)>n$, less the contributions from odd predecessors
which are heads on this same set.

Only blocks $2^l\le z<2^{l+1}$ with $l+1>n/128$ occur.
Except for $O(2^{(1-c)l})$ starts with some absolute
$c>0$, $J_l(z)\le11l/20$ by the parity bijection above
and the binomial tail. For large $l$ on this good set,
$$
  2^{\sigma l}T^lz
   \le 2^{(\sigma-1)l}3^{11l/20}(z+2^l)<2^{-l/10}z .
$$
Here $1-\sigma-11\theta/20>1/10$. It follows that
$h(z)>t=\lfloor l/16\rfloor$, since $T^iz\ge 2^{-i}z$.
Also the odd predecessor, if present, is at least $z/2$
and cannot be a head by the same bound at its date $l+1$.

If $n\ge t$, replace $[h(z)>n]$ on the whole block by
$[h(T^tz)>n-t]$ and drop the head exception, at cost
$O(2^{-cl})$ by the bound $1/z$ per crossing. The new
test and the weight are functions of $(T^tz,J_t(z))$.
The sum against $\chi$ now costs $O_B((1+l)^{-B})$ for
every $B$ by
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at step one, modulus three, length $2^l$, and time $t$
with any fixed lower time ratio below $1/16$. If $n<t$,
use the absolute bound (5) of the proof of L15861,
exponentially small in $l$ here. Sum in $l$ with $B>A+1$.

All these functions are Riemann integrable by the same
fixed-date tail bound. Iterate (8) with its actual defects.
The initial term and any finite list of propagated defects
converge uniformly to constants by (6). Their remaining
tail has arbitrarily small supremum by summability and
contraction. Thus $L_n^{\rm pre}$ tends uniformly to a
constant, denoted by $\lambda_0$.

## 3. Duration and odd count at one head

For each head $z$ put
$$
 A_{h,j}(z)=3^j2^{-h}
      \#\{x:P(x)=z,\ h(x)=h,\ J_h(x)=j\}.
$$
There are $0\le c_z\ll1$ such that
$$
 \begin{aligned}
 A_{h,j}(z)&\ll(1+h)^{-1/2}
      \left(1+\frac{|h-2j|}{\sqrt{1+h}}\right)^{-6},\\
 \sum_j|A_{h,j}(z)-c_z b_h(j)|&\longrightarrow0
                                      \quad(h\to\infty).       \tag{9}
 \end{aligned}
$$
The implied bound is absolute. We give the duration
argument because a count up to a size threshold alone
would not justify (9).

Read odd returns backwards from $x_0=z$ with positive
gaps $g_i$, $H_i=\sum_{a=1}^i g_a$ and
$$
 x_i=\frac{2^{g_i}x_{i-1}-1}3,\qquad
 w_i=3^i2^{-H_i},\quad Y_i=\frac13\sum_{a=1}^i w_a,\quad
 x_i=\frac{z-Y_i}{w_i}.
$$
Require integral steps and $x_i>2^{\sigma H_i}z$ for
$i\ge1$. Call such a word strict. These are exactly the
odd-site tests for the first minimum at the given date,
since intervening halvings decrease the tilted value.
Later ties are allowed. Write $W_j^*(u)$ for the sum of
$w_j$ over strict words with $j$ gaps and total $u$, with
$W_0^*=\delta_0$. Let $p(g)=2^{-g}$ for $g\ge1$ and zero
otherwise. In the duration variable put
$$
 E_0^*=\delta_0,\quad E_k^*=W_k^*-W_{k-1}^* * p\quad(k\ge1).
$$
Here $*$ between measures denotes convolution. We show
$$
 \sum_{k,u}(1+k+u)^6|E_k^*(u)|\ll1,\qquad
 A_{h,j}(z)=\sum_{k,u} E_k^*(u)b_{h-u}(j-k).                  \tag{10}
$$

**One additional gap.** We use (5) and (6) of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|the proof of L13814]].
For $p_0\ge1$ strict gaps and nonnegative $F$ of period
$3^d$ with $d\le p_0/400$, (5) there gives
$$
          \sum_{\rm strict}w_{p_0}F(x_{p_0})
                        \ll p_0\operatorname{av} F
$$
with average over the full period. For $q_0$ independent
gaps with law $p$ write
$$
 R(v,u)=3^{q_0}\Pr(Y_{q_0}\equiv v\bmod 3^{q_0},\ H_{q_0}=u).
$$
Let $R_b(v,u)$ use the variable $Y_{q_0}+3^{q_0}2^{-u}b$,
modulus $3^{q_0+1}$ and multiplier $3^{q_0+1}$ instead,
for one trit $b$. Use modular inverses of two. By (6)
there at one extra digit, for large $q_0$,
$$
 \operatorname{av}_{v\bmod 3^{q_0+1}}
             \sum_u |R_b(v,u)-R(v,u)|\ll q_0^{-10}.
$$

To compare $W_{n+1}^*$ with $W_n^* * p$ take
$q_0=\lfloor n/10000\rfloor$ and $p_0=n-q_0$. First
keep strictness only for the first $p_0$ gaps. After that
prefix let the next $q_0$ have total $u$, and the extra
gap length $g$. The $q_0$ steps are integral if and
only if $Y_{q_0}\equiv x_{p_0}\bmod 3^{q_0}$
for the new gaps, by reducing the inverse formula
successively. For the extra inverse step the site after
those gaps must also lie in class $b=2^{-g}\bmod3$.
Thus the two suffix weights at $u,g$ are
$2^{-g}R_b(x_{p_0},u)$ and $2^{-g}R(x_{p_0},u)$.
Summing absolute differences first in $u$, then over
weighted prefixes and $g$, costs $O(p_0 q_0^{-10})$,
since $q_0+1\le p_0/400$ for large $n$. This bounds
the first norm error in total duration even with
arbitrary restrictions on prefixes.

**Restoring strictness.** Set $\alpha=\theta/(1-\sigma)$.
A strict prefix satisfies $H_i>\alpha i$ and
$1-Y_i/z\gg1$, since the latter equals the product of
$(1+1/(3x_a))^{-1}$ and $\sum_a1/x_a$ is bounded by a
geometric series. Discard prefixes with
$H_{p_0}<(\alpha+10^{-4})p_0$. For $l=\lfloor p_0/1000\rfloor$
they have
$$
        H_{p_0}-H_{p_0-l}<\alpha l+10^{-4}p_0<9l/5
$$
for large $n$. For either side bound their mass by
keeping strictness only up to $p_0-l$ and imposing this
short total on the next $l$ gaps. Use the prefix bound
there with $d=l+q_0+1\le(p_0-l)/400$. The mean suffix
weight is at most $\Pr(H_l<9l/5)$ under independent gaps.
Indeed each word of $m$ integral inverse steps selects
one class modulo $3^m$, canceling its weight multiplier
$3^m$. On the convolution side the extra independent gap
just sums to one. The probability is exponentially small
by the geometric lower tail bound.

For a retained prefix and $0\le i\le q_0+1$ we have
$$
 H_{p_0+i}-\alpha(p_0+i)
        \ge 10^{-4}p_0-(\alpha-1)i\gg p_0 .
$$
Thus $w_{p_0+i}2^{\sigma H_{p_0+i}}$ is exponentially
small. The added $Y$ terms are exponentially small in
total, so $1-Y_{p_0+i}/z$ stays bounded below and every
integral extension is strict. This proves
$\|E_k^*\|_1\ll(1+k)^{-9}$, using $k=n+1$ and enlarging
the constant for bounded $k$.

For $u\le10k$ this suffices for the moment in (10).
For larger $u$ both rows are bounded by $3^k p^{*k}(u)$.
The moment there is exponentially small since
$\mathbb E(4/3)^g=2$ and $6(3/4)^{10}<1$, even allowing
a polynomial factor in $k$. Indeed bound
$(1+k+u)^6(3/4)^u$ by $O((1+k)^6(3/4)^{10k})$ in that
range. This proves the first part of (10).

**Initial halvings.** Any number $e\ge0$ of initial
halvings is allowed. Thus $A_{h,j}=\sum_{e=0}^h2^{-e}W_j^*(h-e)$.
Iterate the convolution defining $E_k^*$. The independent
kernel $p^{*j}(v)=2^{-v}\binom{v-1}{j-1}$ for $v\ge j\ge1$
satisfies
$$
                     \sum_{e=0}^h2^{-e}p^{*j}(h-e)=b_h(j)
$$
by the sum of binomial coefficients. This also holds at
$j=0$ with $p^{*0}=\delta_0$, proving (10). If $3\mid z$,
there is no integral odd predecessor through any gap and
$A_{h,j}=2^{-h}[j=0]$.

The binomial bound in Section 2 of the proof of L15861
gives the first estimate of (9) for $b_h(j)$. For $u\le h/2$
the bound for $b_{h-u}(j-k)$ costs an additional factor
$O((1+u+k)^6)$ by the triangle inequality. For $u>h/2$
use (10) to bound the contribution by $O((1+h)^{-6})$,
sufficient for $0\le j\le h$. Outside this range $A$ is zero.
For each fixed $u,k$,
$\sum_j|b_{h-u}(j-k)-b_h(j)|\to0$ by unimodality.
Indeed a unit shift costs twice the peak, which tends to
zero, and $u$ extra trials give a mixture of bounded shifts.
Thus (10) and dominated convergence give (9) with
$c_z=\sum_{k,u}E_k^*(u)\ge0$, the limit of the row sums.
These sums are uniformly bounded by (10).

## 4. The reciprocal sum over escaping heads

For all heads together,
$$
          \sum_{z>Z:\ P(z)=z}1/z\ll_\delta Z^{-\delta}
                                 \qquad(Z\ge1).                \tag{11}
$$
On the block $2^l\le z<2^{l+1}$ the test at date $l$
requires $J_l(z)\ge(1-\sigma)l/\theta-O(1)$ by the
height bound in Section 1 of the proof of L15861. Use
the parity bijection and the binomial upper tail. Since
$(1-\sigma)/\theta>1/2$, the proportion is
$O_\delta(2^{-\delta l})$ in the indicated open entropy
range. Summing the blocks proves (11).

For escaping heads we have
$$
          \sum_{z\in\mathcal E:\ P(z)=z}1/z
                     \asymp p_{\mathcal E}\asymp\kappa .       \tag{12}
$$
Indeed [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]]
gives the first comparison for heads prime to three
since escape is invariant, and (4) gives the second.
To include all heads take $z$ in the sum, $y=Tz$,
$w=P(y)$, $h=h(y)$ and $j=J_h(y)$. The head $w$ escapes
and is prime to three since $z$ is odd and $T$ preserves
units modulo three. By Section 1 and the head test at $z$,
$$
        2^h3^{-j}w=Z_h(y)\le Q(y)\ll y\ll z
                                      \le2^{\sigma(h+1)}w.
$$
Thus $1/z\ll3^j2^{-h}/w$ and $j\ge(1-\sigma)h/\theta-O(1)$.
The map $z\mapsto y$ is injective on odds. At each $w$
the cost over these $z$ is
$$
   \ll \frac1w\sum_{h\ge0}
            \sum_{j\ge(1-\sigma)h/\theta-O(1)}A_{h,j}(w)
          \ll\frac1w
$$
by (9), since the large $h$ terms have $|h-2j|\gg h$.
Summing proves (12). If any start escapes then so does
its head. Hence $\kappa>0$ exactly when escape occurs.
Every escaping head is at least $x_*$, so (11) and (12)
give the last bound of (2), using $Z=x_*/2$ when $x_*\ge2$
and finite.

## 5. Positive expansion and lower bounds

For each head let
$$
 C_n(z;s)=\sum_{\substack{h+r=n\\h,r\ge0}}\sum_j
                     A_{h,j}(z)W_r(z;s+j\theta).
$$
We have exactly
$$
                L_n=L_n^{\rm pre}+\sum_{z:\ P(z)=z}C_n(z).
                                                                  \tag{13}
$$
Indeed if $h(x)=h\le n$, $P(x)=z$, $J_h(x)=j$, then
$Z_n(x)=2^h3^{-j}Z_{n-h}(z)$, with the same multiplier
at the next date. This gives both the weight and the
positive sign of the phase shift. Define
$$
 \tau_R(z)=\sum_{r\ge R}\int_0^1 W_r(z;s)\,ds
               =\frac{1/Z_R(z)-1/Q(z)}{\ln2}.
$$
This is $O(1/z)$ and tends to zero at each fixed $z$.

For fixed $z,r$ the contribution with $h=n-r$ tends
uniformly to $c_z\int_0^1 W_r(z;s)\,ds$ by (6) and (9).
The integral of $C_n(z)$ is bounded by a constant times
$\tau_0(z)$ by the row sums, and the part with $r\ge R$
by a constant times $\tau_R(z)$. Thus (11) permits passage
to the limit in the sum of integrals over heads. By (5)
and (8),
$$
                \lambda=\lambda_0+\sum_{z:\ P(z)=z}c_z\tau_0(z).
                                                                  \tag{14}
$$
For a uniform lower bound on $L_n$ keep the pre-minimum
term and only finitely many $z,r$ in (13). Every fixed
finite set of starts eventually has $n-h(x)$ larger
than all these $r$ and has left the pre-minimum term.
Thus one can remove its contributions first. Take the
lower limit, then exhaust (14). This proves (1).

If there is escape, at every late odd departure of $x_*$
one can choose $s=\log Z_n(x_*)$ to obtain
$W_n(x_*;s)\ge1/Q(x_*)$. Apply (1) with $X\ge x_*$.
By the odd departure count in Section 4 of the proof of
L15861,
$$
 \liminf_M U(M)\ge\frac1{\theta Q(x_*)}\gg\frac1{x_*}
                                     \gg_\delta\kappa^{1/\delta}.
$$
This proves the lower bound of (2), trivial without escape.

## 6. Counting rotated crossings

Let $q$ be a convergent denominator of $\theta$ and
$1\le M\le q^2$. Restrict $C_n(z)$ to $h\ge H$ and
$r\ge R$ with $H,R\ge0$ integers, calling the result
$C_n^{H,R}(z)$. We claim
$$
 \mathcal M_M(C^{H,R}(z))\ll
   \frac1z\left(\frac1{\sqrt{H+1}}+\frac{\sqrt M}q\right)
       +\frac q{\sqrt M}\tau_R(z).                             \tag{15}
$$
Constants are absolute. For a block $B$ of at most $q$
consecutive integers and consecutive dates $a\le r\le b$,
$$
 \sum_{j\in B}\sum_{r=a}^b W_r(z;s+j\theta)
          \ll 1/z+q\sum_{r=a}^b\int_0^1 W_r(z;t)\,dt .          \tag{16}
$$
In fact the date sum uses the single half-open interval
$[Z_a(z),Z_{b+1}(z))$. Cut at powers of two. On each
piece of log length $u$, the number of contributing $j$
is at most $qu+4$. After absorbing the first $j$ in $s$,
replace $\theta$ by its convergent. The points then lie
on a translated $q$-grid with displacement at most $1/q$
from the original points. Each piece has reciprocal weights
within a factor two, so the $qu$ terms cost at most twice
$q$ times the phase integral. The extra terms cost a
geometric sum starting at $O(1/z)$. This proves (16)
also at endpoint ties.

Group $I\le h+1<2I$ with $I$ dyadic. By (9) we can use
the majorant
$$
 \frac{C}{\sqrt I}\sum_{k\ge1}(1+k)^{-6}
           [|h-2j|\le k\sqrt I]\,[0\le j<2I].
$$
Indeed one term with $k$ the rounded-up deviation, at
least one, suffices. Split the $j$ into consecutive
blocks of length $q$ and a last partial block. For each
block and fixed $k$, the possible $h$ lie in an interval
of length at most $I$, within $k\sqrt I$ of twice some
index in the block. Enlarge to this whole interval
subject to $h\ge H$. Then $r=n-h$ ranges in a translated
interval clipped at $r\ge R$, so we may apply (16)
by positivity. At fixed $n$ and $r$ the intervals of
different blocks have overlap $O(1+k)$, since
$\sqrt I\le q$. For each $r$ there are at most $I$
choices of $n$ before this overlap is counted.

There are $O(1+I/q)$ blocks. The term $1/z$ in (16)
costs that many times $1/z$ before applying the majorant.
The integral term costs $O(q(1+k)I\tau_R(z)/M)$ on average.
Multiplying by the majorant and summing in $k$ gives
$$
      \ll \frac1z\left(I^{-1/2}+\frac{\sqrt I}q\right)
                          +\frac{q\sqrt I}M\tau_R(z).
$$
Sum geometrically over $(H+1)/2<I\le M$ to obtain (15).

Now $M=\lfloor q/K\rfloor^2$ with $q\ge2K$. At $H=R=0$,
(15) gives $\mathcal M_M(C(z))\ll(1+K)/z$. For each fixed
nonescaping head we have uniform convergence in phase to
$c_z\tau_0(z)$ by Section 5 and
$\sum_r\|W_r(z;\cdot)\|_\infty<\infty$ on eventual
periodicity. For fixed $K$ their total deviation from
these constants tends to zero in $\mathcal M_M$ by
(11) and domination. Take $K=1$. On escaping heads
sum the bound from (15) and the corresponding constants
by (12). Together with (8), (13), and (14) this gives
$\limsup_q U(q^2)\ll\kappa$, proving (2).

## 7. From short durations to a cutoff on starts

Fix $K$ and a positive integer $H$. In the contribution of
escaping heads to (13) keep only $h<H$. Call that part
$V_n^H$. By (12) and (15) the part with $h\ge H$ and
$r\ge R$ costs in $\mathcal M_M$ at most
$$
 C\kappa\big(H^{-1/2}+1/K\big)
         +C K\sum_{z\in\mathcal E:\ P(z)=z}\tau_R(z).
$$
For fixed $R$ the part with $h\ge H$ and $r<R$ tends
uniformly to its sum of constants in (14), since each
$r$ eventually has $h\ge H$ and the row bound gives
summable domination by $O_R(1/z)$. The omitted constants
cost $O(\sum_z\tau_R(z))$ over heads. This tends to zero
as $R$ grows by (11). Taking the upper limit in $q$
first and then sending $R$ to infinity, and using the
nonescaping estimate above, gives
$$
 \limsup_q\mathcal M_M(L-\lambda-V^H)
                            \ll\kappa(H^{-1/2}+1/K).            \tag{17}
$$
By the row sums and (11), restricting $V_n^H$ to heads
$z\le Z$ costs $O_\delta(HZ^{-\delta})$ uniformly in
$n$. The starts retained are finite since
$x\le Z_h(x)=2^h3^{-j}z\le2^H Z$.

For fixed $X'\ge X\ge2$ we have, uniformly in the cutoffs
after the upper limit,
$$
 \limsup_n\|F_n(X';\cdot)-F_n(X;\cdot)\|_\infty
        \ll_\delta\frac{\kappa}{\sqrt{\log X}}+X^{-\delta/2}.
                                                                  \tag{18}
$$
Group this finite list by head. Within each head $z$ the
limiting phases $\log Q(z)-j\theta$ are distinct modulo
one for distinct $j$. Each nonempty interval tends to its
limiting phase, so eventually a phase can see at most one
$j$. At fixed $j$ different $h$ use disjoint half-open
log intervals of the same trajectory at dates $n-h$,
with a common translation modulo one. Eventually the whole
remaining log increase is less than one, so these intervals
stay disjoint under projection. Thus at most one pair
$(h,j)$ per head contributes at a given phase. This uses
finiteness of both cutoffs before taking the upper limit.
It requires no separation between heads.

At that pair the cost is at most $A_{h,j}(z)/z\ll
1/(z\sqrt{1+h})$. For $z\le\sqrt X$, $x>X$ implies
$h\ge\log(X/z)\ge(\log X)/2$. Sum over these heads by
(12) and over $z>\sqrt X$ by (11). This proves (18).

Take $H>128\log X$ and $Z\ge X$. The truncated sum in
(17) then includes all of $F_n(X)$ for $n\ge H$, since
$P(x)\le x$. By positivity its excess costs at most (18)
with $X'=2^H Z$, also in the upper limit of the averages.
Take that upper limit, then let $Z$ and finally $H$ grow.
This proves (3).

For the single sequence choose $K=a$ at integer stage $a$.
Fix a sequence of positive exponents increasing to the
upper endpoint of the allowed range. Choose a denominator
so large that $M$ increases and (3) with an added error
$1/a$ holds at all integer cutoffs $2\le X\le a$ for the
first $a$ exponents. This is possible by the finite list
of upper limits at each stage. Every fixed real cutoff
uses its integer part, which only changes the bound by a
constant factor. For any allowed $\delta$ use the first
listed exponent larger than $\delta$. Taking the upper
limit in $a$ gives the assertion.
