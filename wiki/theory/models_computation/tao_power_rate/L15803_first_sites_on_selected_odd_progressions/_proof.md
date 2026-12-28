---
name: theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_proof
desc: |
  Select several lengths at which the site recovers a
  binary word. Prove a positive variance on fair words.
  Condition on the count for each possible entry before
  transferring the resulting separating event.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:28:47Z
---

# theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_proof

***

Use the notation of the [statement](_index.md). Logarithms are binary.
Put $\theta=\log 3$ and $\gamma=1-\theta/2$. Write $J_s(x)$ for the
number of odd departures before date $s$, and set
$$
 E_s(x)=T^s x-3^{J_s(x)}2^{-s}x.
$$
We first use class zero.

We construct a statistic of a site. It reads binary words of several
lengths. Under uniform sites these words are asymptotically
independent and fair. The first-site law from ordinary starts then
inherits concentration by [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]]. On the progression one must weight
the words by the chance that the remaining steps supply a prescribed
count. This changes the mean of the statistic by a fixed amount. To
avoid conditioning a fair word on a first entry, we estimate failure
at each fixed possible time and count together with the event of that
count.

A fair word of length $s$ means independent uniform bits. We identify
it with the low bits of a uniformly chosen residue modulo $2^s$ and
use large positive lifts as needed. The first $s$ parities of the
trajectory from any odd integral slope and integral intercept in that
residue are fair. Indeed, after $r$ steps, conditional on the first
$r$ low bits of the argument, the state is integral affine with odd
slope in the remaining quotient. Its next parity is a fresh fair bit
or the complement.

## 1. The test on a fair binary word

Use $p_b(k)=2^{-b}\binom bk$, zero off $0\le k\le b$ on integers. For
a large even $l$ let
$$
    H=2\lfloor l/40\rfloor,\quad b=l-H,\quad
    m=l/2+\lceil l^{3/5}\rceil,\quad i_0=m-l/2 .
$$
For fixed $C\ge1$ put $I_l=\{i\in\mathbb Z: |i-i_0|\le C\sqrt l\}$.
All these $i$ are nonnegative for large $l$. For a binary word $Z$ of
length $H$, understood as low bits of an integer, define
$$
   A_l(Z)=\sum_{i\in I_l} p_b\big(m-i-J_H(3^i Z)\big),          \tag{2}
$$
where $J_s$ counts odd departures before step $s$. The summands depend
only on the given bits by parity lifting. The function is bounded by
$C_1(1+C)$ for an absolute constant $C_1$, since $b\asymp l$. For a
fair $Z$ write $\mu_l=\mathbb E A_l$ and $\nu_l=\mathbb E A_l^2$. Then
$$
    \mu_l=\sum_{i\in I_l} p_l(m-i)\le1,\qquad
    1-\mu_l\ll e^{-cC^2},\qquad
    \liminf_{l\to\infty}(\nu_l-\mu_l^2)\ge c_*>0,             \tag{3}
$$
where $c_*$ is independent of the fixed $C\ge1$. Indeed the marginal
parity words are fair by odd slope. Convolution and binomial tails
prove the first two assertions.

Here are details for the variance. For $0\le r\le H$, with $Z$ fair
and its first $r$ bits exposed, put
$$
     a_{i,r}=m-i-J_r(3^i Z),\quad M_{i,r}=p_{l-r}(a_{i,r}),\quad
     d_{i,r}=l\big(p_{l-r-1}(a_{i,r}-1)-p_{l-r-1}(a_{i,r})\big)
$$
using $d$ only before $H$. The $M_{i,r}$ are martingales by fresh fair
bits. For two rows $i,i'$ let $I_r$ be their disagreement indicator at
date $r$. It is determined by the prefix since both slopes in the
remaining quotient are odd. The two centered departure bits are either
equal or opposite. Hence
$$
 \operatorname{Cov}(M_{i,H},M_{i',H})
    =\frac1{4l^2}\sum_{r<H}\mathbb E[(1-2I_r)d_{i,r}d_{i',r}].   \tag{4}
$$
Uniformly $|d|\ll1$, and for any deterministic $u\le r$,
$$
        \mathbb E |d_{i,r}-d_{i,r-u}|\ll \sqrt{u/l}.           \tag{5}
$$
For these assertions the first and second finite differences of $p_v$
have suprema $O(v^{-1})$ and $O(v^{-3/2})$. This follows by bounding
the Fourier inversion integrals by constant multiples of $\int_0^\pi
t^j e^{-cvt^2}\,dt$ for $j=1,2$. The $d_{i,r}$ are themselves
martingales by binomial convolution, with one-step increments
$O(l^{-1/2})$ by the second difference bound. Orthogonality gives (5).

Put $g_r=i'-i+J_r(3^{i'}Z)-J_r(3^i Z)$. We show uniformly in the
selected indices that
$$
 \sum_{r<H}\mathbb E[(1-2I_r)d_{i,r}d_{i',r}]\ge-o_C(l).
$$
Take $u=\lfloor l^{1/4}\rfloor$ and a cutoff $w(g)$ zero for $|g|\le
u$, one for $|g|\ge2u$, and linear between. Split the sum with the
weights $w(g_r)$ and $1-w(g_r)$.

For the first part discard the first $u$ dates with cost $O(u)$. In
the remainder replace the cutoff and both $d$ factors by their values
at $r-u$. The total cost is
$$
        O\big(l/\sqrt u+\sqrt{lu}\big)=o(l)
$$
by $\mathbb E|g_r-g_{r-u}|\le\sqrt u$ and (5). Given the prefix there,
orient the two affine functions of the remaining quotient by
increasing slope. Their ratio is $3^g$ with $g=|g_{r-u}|$ and their
intercept difference after multiplication is integral. The smaller row
is fair modulo $2^{u+1}$ in that quotient. Thus the conditional mean
of $1-2I_r$ is the sign correlation at lag $u$ of [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]]. On the
cutoff support $u<g\le H+O_C(\sqrt l)$, so $g$ is the least absolute
exponent modulo $2^{u+1}$ by the order $2^{u-1}$ of three for large
$u$. Indeed $v_2(3^j-1)=1$ for odd positive $j$ and $2+v_2(j)$ for
even positive $j$, by first squaring and then repeatedly factoring the
difference of squares. The **uniform** assertion [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]](1) bounds
the absolute conditional mean by
$$
            \operatorname{erfc}(g/\sqrt u)+o(1)=o(1).
$$
This proves that the entire first part is $o_C(l)$.

The gap moves on disagreements by a fresh symmetric sign. Pad unused
signs independently. The expected number of entrances to any level of
this embedded simple walk is $O(\sqrt l)$ by the binomial maximum,
including the initial visit. At nonzero level $j$ the conditional mean
duration through the next move is $O(1+\log(1+|j|))$. Indeed $k$
agreements need equality of the two current states modulo $2^k$, of
probability at most $\min(1,2^{v_2(3^{|j|}-1)-k})$, and the valuation
is at most $2+\log|j|$. This estimates the entire contribution of
$0<|g_r|\le2u$ by $O(u\sqrt l\log l)=o(l)$. At gap zero the two $d$
values are identical. Only dates with a move can contribute negatively
there, and their expected number is $O(\sqrt l)$. This gives the lower
bound without estimating the length of a wait at zero. Thus every
covariance in (4) is at least $-o_C(1/l)$.

For $|i-i_0|\le\epsilon\sqrt l$ with $\epsilon>0$ sufficiently small,
$\operatorname{Var}(M_{i,H})\gg 1/l$. Indeed $\sqrt l p_b(m-i-J_H)$
has a nonconstant Gaussian profile evaluated at a nondegenerate normal
variable in the limit when $(i-i_0)/\sqrt l\to0$, by the ordinary
binomial central and local limit theorems. The variables are uniformly
bounded and the same limit with a translated argument holds for each
fixed limiting displacement. Continuity gives the claim uniformly for
small $\epsilon$. For any two rows in this interval [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]](b1) with
initial intercept zero gives
$$
      \Pr(M_{i,H}\ne M_{i',H})\ll (1+|i-i'|)/\sqrt H .
$$
Apply the pair bound with exponent gap $|i-i'|$ and intercept zero,
putting the smaller power first. A merger includes equality of the
adjusted counts $i+J_H(3^iZ)$ and $i'+J_H(3^{i'}Z)$. By the bound
$M\ll1/\sqrt l$, shrinking $\epsilon$ if necessary gives covariance at
least a fixed positive multiple of $1/l$ for all these pairs. Their
number is $\gg\epsilon^2 l$. The total of the possible negative
contributions from all remaining pairs is $o_C(1)$. This proves (3).

## 2. Choosing the common lattice

Set
$$
   t_0=\lfloor N/\gamma\rfloor,\quad J_{\rm mid}=\lfloor t_0/2\rfloor,
   \quad M=\lceil N^{11/20}\rceil,\quad t_+=t_0+M,\quad J_-=J_{\rm mid}-M.
$$
For a candidate $q$ let
$$
                    \Delta=q3^{J_-}2^{-t_+} .
$$
Thus $\log\Delta=-(1+\theta)M+O(1)$. Use a list of even lengths $l$
beginning with the first even integer at least $N^{2/3}$, multiplying
by $\lceil\log N\rceil$ each time while $l\le N^{9/10}$. The number
$K$ of lengths tends to infinity. The largest ratio of smaller to
larger distinct lengths tends to zero. For every length use $m,H$ from
Section 1. Choose an odd $q$ in $[2^N,2^{N+1})$ so that simultaneously
$$
      \operatorname{dist}\left(\frac{2^l\Delta}{3^m},2^H\mathbb Z\right)
                                      \le 2^{-10M}.            \tag{6}
$$
Such an integer exists for all large $N$. In the variable
$q/2^N\in[1,2]$ the multiplier on the left before the distance has
logarithm $\gamma l+o(l)$ uniformly. The intervals of allowed values
have radius $2^{-\gamma l+o(l)}$ with spacing
$2^{-(\gamma-1/20)l+o(l)}$, and $\gamma>1/20$. At the first length
take a whole such interval inside $[5/4,7/4]$. At each later length
the new spacing is little-oh of the previous radius, so take a whole
new interval inside the previous one. Finally the odd grid has step
$2^{1-N}$, smaller than the last radius.

At any integer site $y$ form the following deterministic word for each
length on the list,
$$
      Z_l(y)=\left\lfloor\frac{2^l\Delta}{3^m}
                       \left\lfloor y/\Delta\right\rfloor
                  \right\rfloor\pmod {2^H}.                   \tag{7}
$$
Use the corresponding statistic $K^{-1}\sum_l A_l(Z_l(y))$ with $C$
fixed sufficiently large, to be chosen below. The statistic can be set
to zero on absence.

## 3. Choosing rotations inside the last interval

The last interval contains at least $2^{N-O(N^{9/10})}$ odd integers.
We may require the following additional properties. For all even
integers $d$ with $N^{19/20}\le d\le N/1000$, all even integers $r$
with $d\le r\le N/\gamma+d$ and all integers $0\le G\le N^{2/3}$,
impose
$$
     \|j\omega\|_{\mathbb R/\mathbb Z}>2^{-5d}
                \quad(1\le j\le 2^{3d/2}),                    \tag{8}
$$
for both
$$
        \omega=q3^{r/2-G}2^{-r-d},\qquad
        \omega=3^{m_*}/\Delta,
$$
where $m_*$ is the largest block trit depth. These requirements
exclude at most a fraction $2^{-\Omega(N^{19/20})}$ of all odd $q$ in
the dyadic interval. We give the count.

* For $r\le N/2$, the first rotation multiplied by $j$ has odd
  numerator and denominator $2^{r+d-v_2(j)}$ after reduction. The
  denominator is at least $2^{d/2}$ and at most $2^{N/2+d}$. The odd
  residues are uniform up to bounded domination. Touching the
  forbidden arc requires denominator at least $2^{5d}$, giving
  fraction $O(2^{-5d})$ in all cases.
* For $r>N/2$ write $j\omega=q s$ with $s=j3^{r/2-G}2^{-r-d}$. $q s$
  exceeds $2^{-5d}$, since $G=o(d)$ and $r\le N/\gamma+d$. There are
  $O(2^N s)$ possible positive integers near it. Counting their
  intervals of length $O(2^{-5d}/s)$ gives a fraction $O(2^{-5d}+s)$.
  The sum over $j$ is $O(2^{-7d/2}+2^{2d-\gamma N/2})$.
* In the second rotation $j\omega$ has size comparable to
  $V=j3^{m_*}2^{t_+-N}3^{-J_-}\gg1$ throughout the dyadic interval,
  with derivative magnitude comparable to $V/2^N$. Integer
  neighborhoods cost fraction $O(2^{-5d}+V/2^N)$. The sum over $j$ is
  $O(2^{-7d/2}+2^{3d+o(N)-N})$.

The union over polynomially many choices gives the claimed bound.
Hence such moduli exist inside the nested interval, in fact all but a
vanishing fraction within that interval. This choice is independent of
$\delta$ and all interval endpoints.

For each fixed $\delta$ now fix even $d\sim \min(\delta,1)N/2000$. By
pigeonhole and reduction, (8) gives a rational approximant with
denominator between $2^{3d/2}$ and $2^{5d}$, with a complete block
within $2^{-5d}$ of a translated uniform grid. Discrepancy over $P$
terms is $O(2^{-3d/2}+2^{5d}/P)$ uniformly on arcs, including
arbitrary endpoint choices. In particular for $x=qn$ in the sample the
first $d$ low bits of each
$$
                     V_r=\lfloor 3^{r/2-G}2^{-r}x\rfloor        \tag{9}
$$
are within exponentially small variation of fair, by summing over
$2^d$ cells. The same holds for the initial low bits of $x$ by odd
stride. No independence across dates is asserted.

## 4. Uniform sites and ordinary reports

For uniform integers $1\le y\le Y$ the trits through $m_*$ are within
$O(3^{m_*}/Y)$ in total variation of the uniform law. Given these
trits the fractional part of $y/\Delta$ advances by the second
rotation in (8) along $\asymp Y/3^{m_*}$ positions. The discrepancy
just proved is exponentially small in $N$. Replace the fraction by an
independent uniform real $v$ in $[0,1)$. Each word in (7) then has the
expression
$$
      \left\lfloor2^l(y-\Delta v)/3^m\right\rfloor\bmod 2^H.
$$
It depends only on $v$ and the first $m$ trits of $y$. As a function
of $v$ the joint vector has at most
$O(\sum_l(1+2^l\Delta/3^m))=2^{o(N)}$ breaks. Thus even the sum of the
discrepancy costs over all intervals of constancy is $o(1)$.

Fix $v$ and expose the trits in order of increasing $m$. Given the
previous trits through $m'$ (zero at the first block), the outer
argument divided by $2^H$ runs modulo one over a translated grid of
denominator $3^{m-m'}$, since $2^{l-H}$ is prime to three. Hence the
conditional law of the new word differs from fair by
$O(2^H/3^{m-m'})$. The sum is $o(1)$, proving the assertion. The
uniform statistic therefore equals
$$
                        K^{-1}\sum_l \mu_l+o_{\Pr}(1)          \tag{10}
$$
by boundedness at fixed $C$ and the variance estimate for an
independent average.

In particular the sets on which the statistic exceeds this center by
any fixed positive amount have cardinality $o(Y)$. By [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]] they have
ordinary first-entry mass $o(1)$. This also holds for a lower
deviation, with absence separately of vanishing probability.

## 5. Control of the path on the progression

Take $x=qn$ in the interval. Thus $n$ is uniform on a consecutive
interval of length comparable to $Y$.

We give the details of the reduction for class zero. At any prescribed
tolerance restrict to a positive lower fraction of $X$, if needed. The
following path bounds, where $t$ is the first-entry date and $y=T^t
x$, then hold outside an arbitrarily small fixed loss, uniformly in
the stated parameters,
$$
 \begin{aligned}
  |t-t_0|+|J_t-J_{\rm mid}|&\le C_0\sqrt N,\qquad
  \max_{s\le t}|J_s-s/2|\le C_0\sqrt N,\\
  0\le E_s&\le 2^{C'_0\sqrt N}\quad(s\le t),\quad Y/2<y\le Y .
 \end{aligned}                                                   \tag{11}
$$
Indeed on a fair base of $d$ bits use the whole family $3^i V+B$ with
$0\le i\le u$ and $|B|\le2^u$, $u=O(\sqrt N)$. Section 2 of the proof
of [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]] gives expected count $O(1+u/\sqrt s)$ at date $s_0+s$ with
$s_0=O(u+1)$. The expected maximum over the family of centered count
deviations through $d$ is $O(\sqrt d+u+1)$. The first $s_0+1$ steps
cost $O(u+1)$. For successive dyadic blocks from $s_0+s$ to $s_0+2s$
use the binomial maximal inequality and a union bound over the $R$
representatives at block entry. The conditional expected maximum in
the block is $O(\sqrt{s\log(2R)})$. Jensen and
$\sqrt{\log(2+Cz)}\ll1+\sqrt z$ bound the sum by $O(\sqrt d+\sqrt
u\,d^{1/4}+u+1)$. After merging, future increments agree even for rows
with different earlier counts. Adding the maximal deviations of the
successive blocks bounds the deviation of every original row. Each
retained representative has fresh fair bits individually. Take
successive blocks of length $d$ through $\lfloor N/\gamma\rfloor+d$,
truncating the last one. At a positive block start $r$, the preceding
deterministic bound on centered counts allows $G=O(\sqrt N)$ in (9)
large enough for the true state to be one member of the above family.
Indeed $i=J_r-r/2+G$ and the residual is $E_r$ plus at most $3^i$,
with $E_r\le 2^{O(\sqrt N)}$ by summing the suffix multipliers. Apply
the fair comparison to the event that any deviation exceeds
the chosen bound. The expectation on the fair base suffices
by Markov's inequality. Increase the constants successively over the
fixed number of blocks. The resulting log height is $\log X-\gamma
s+O(\sqrt N)$, since all main terms through this range are
exponentially large in $N$. This implies (11). In particular
$q3^J2^{-t}\asymp1$ since $J=J_t$, $x\asymp qY$, $E_t=o(Y)$ and
$y\asymp Y$. At each date only a bounded number of counts can occur.
Hence the retained options $(t,J)$ number $O(\sqrt N)$.

Take even $r$ nearest $N/\gamma-3d/4$, $k=\lfloor d/4\rfloor$, and
$G=O(\sqrt N)$ large enough for (11). Use the single fair comparison
base $V=V_r$ from (9), with $A_*=r/2-G$. At time $r$ consider all family
members as above with sufficiently large $u=O(\sqrt N)$. At $r+k$
collapse equal affine representatives, describing each as
$$
           3^{K_0-A_*}2^{-k}V+w_0 ,
$$
where $K_0$ denotes the adjusted total count including $A_*$. Keep only
$K_0=(r+k)/2+O(\sqrt N)$ and $|w_0|\le2^{O(\sqrt N)}$ with constants
sufficient for (11). The offset here is relative to $V$ itself, as in
the proof of [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]]. The true state is included on (11), since its
offset is $E_{r+k}$ plus $3^{K_0-A_*}2^{-k}$ times the fraction dropped
at $r$. The list depends only on the first $k$ bits and has bounded
expected size on the fair law.

## 6. Reading a word at a possible entry

For a fixed retained option $(t,J)$, put $s=t-r-k\asymp d$. Eventually
$J\ge J_-$ and $t\le t_+$. For each $l$ set
$$
 \lambda=3^{J-m-A_*}2^{-(t-l-r)},\qquad
 Z_l^*=\lfloor\lambda V\rfloor\bmod 2^H .
$$
Here $A_*=r/2-G$ as above. We have $J-m-A_*>0$ and
$\log\lambda=-\gamma(t-l-r)+o(N)\le-cN$ for some $c>0$ depending on
$\delta$. Given a fair $d$-bit base $V$, the fraction of $\lambda V$
is uniform on the grid of denominator $2^{t-l-r}$. With probability
$1-o(1)$, even after a union over lengths and options, it stays
farther than $2^{-5M}$ from an integer. These tests and the words
$Z_l^*$ use only the first $d$ bits, since $t-l-r+H\le t-r\le d$.

At an actual retained report $y=3^J2^{-t}qn+E_t$, the quotient of the
main term by $\Delta$ is an integer. Hence
$$
 \begin{aligned}
   \left\lfloor y/\Delta\right\rfloor
      &=3^{J-J_-}2^{t_+-t}n+\lfloor E_t/\Delta\rfloor,\\
   2^l3^{-m}3^J2^{-t}qn&=\lambda(V+\rho),\qquad 0\le\rho<1,
 \end{aligned}
$$
where $\rho$ was dropped in (9). Now $0\le\lfloor
E_t/\Delta\rfloor\le2^{4M}$ for large $N$ by (11). Its contribution to
the outer argument in (7) is within $2^{-6M}$ of a multiple of $2^H$
by (6). The loss from $\lambda\rho$ is even smaller. Thus away from
the exceptional fractions,
$$
                         Z_l(y)=Z_l^* .                          \tag{12}
$$

Fix the first $k$ bits of the fair base, one retained representative
and one option. The representative has a fair parity word of length
$s$ by odd slope in the remaining quotient. Require the remaining
count $J-K_0=s/2+O(\sqrt N)$. It has probability
$p_s(J-K_0)\asymp1/\sqrt N$ by the binomial local limit theorem, with
fixed constants. Given this count we will show, uniformly,
$$
 \begin{aligned}
   \frac1K\sum_l A_l(Z_l^*)&=\frac1K\sum_l\omega_l+o_{\Pr}(1),\\
   \omega_l&=\mathbb E_Z A_l(Z) A_l^+(Z)\ge\nu_l ,
 \end{aligned}                                                   \tag{13}
$$
where $Z$ is a fair $H$-bit word and $A_l^+$ uses every integer $0\le
i\le m$ in (2). This includes $I_l$ for large $N$.

## 7. Conditioning on the total number of odd departures

Consider one or two lengths $l$. Immediately before the $H$-step block
starting at date $t-l$, denote the adjusted count by $K_1$. This is
$K_0$ plus the number of odd steps so far on the representative. Use
$$
                     i=m-J+K_1 .
$$
On meeting the required count, $m-i$ is the total number of odd steps
remaining in the final $l$ steps. Keep $|i-i_0|\le D\sqrt l$ for
auxiliary fixed $D\ge C$. This loses conditional probability
$O(e^{-cD^2})$, with constant depending on the option window. Indeed
the unconditional binomial tail for the last $l$ letters is multiplied
by at most $\sup_j p_{s-l}(j)/p_s(J-K_0)=O(1)$. By binomial
convolution the omitted indices in $\mathbb E A_l^+$ cost
$O(e^{-cD^2})$ too.

Given the prefix, write $V=V_0+2^{t-l-r}v$. The integer
$Z=\lfloor\lambda V\rfloor$ is affine of odd slope $3^{J-m-A_*}$ in $v$.
Its low $H$ bits are fair. The current state is exactly $3^i Z+B'$
with
$$
 B'=3^i\{\lambda V\}+3^{K_1-K_0}2^{-(s-l)}w_0+U ,
$$
where $U$ is the correction accumulated over $s-l$ steps of the
representative. This follows by expanding the affine expression at
date $r+k$. The integer $B'$ depends only on the prefix. On the
central range for $i$ the multiplier of $w_0$ is
$2^{-\gamma(s-l)+O(\sqrt N+\sqrt l)}$. The middle term is negligible.
The bound $U\le N^6$ fails with probability $O(N^{-5})$ on the
unconditioned fair word since $\mathbb E U=(s-l)/4$ by the recursion
for the correction. For the other prefixes $|B'|\le3^i+N^6+1$. Apply
the equal-slope bound of [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]](b1), switching the two starts for
negative $B'$. The chance of a discrepancy between the actual block
count and $J_H(3^i Z)$ is at most
$$
     O\!\left(\sqrt{(1+\log(2+3^i+N^6))/H}\right)=o_D(1)
$$
because $i=O_D(l^{3/5})$. Large lifts preserve every tested bit.

For one block and a fixed retained $i$ the prefix probability is
$p_{s-l}(J-K_0-m+i)$. Given a block count $j$, the last $b=l-H$ steps
supply the remaining count with probability $p_b(m-i-j)$. The maximum
of this probability is $O(1/\sqrt l)$. Thus in the conditional
expectation of the observable times the last count indicator we can
make the count replacement just proved with error $o_D(1/\sqrt l)$ at
fixed $C$. Uniformly in the retained indices
$$
            \frac{p_{s-l}(J-K_0-m+i)}{p_s(J-K_0)}=1+o_D(1)       \tag{14}
$$
by the central binomial local limit, since $l=o(s)$ and the shift in
the centered count is $O_D(\sqrt l)$. Summing over $O_D(\sqrt l)$
indices gives the conditional mean $\omega_l+o(1)$ on sending $N$ and
then $D$ to infinity.

For two lengths write $l_1>l_2$, using subscripts on all their
parameters. The counts required in the three independent gaps before,
between and after their respective blocks have binomial probabilities
$$
 \begin{aligned}
   &p_{s-l_1}(J-K_0-m_1+i_1),\\
   &p_{b_1-l_2}(m_1-i_1-j_1-m_2+i_2),\\
   &p_{b_2}(m_2-i_2-j_2).
 \end{aligned}                                                  \tag{15}
$$
where $j_1,j_2$ are the actual block counts. This is a sequential
computation, using the required prefix counts defining the indices
$i_1,i_2$. First given the later prefix, evaluate the last probability
times its block observable. Its expectation over the later block can
be replaced by
$$
          \mathbb E_{Z_2} A_{l_2}(Z_2)
                 p_{b_2}(m_2-i_2-J_{H_2}(3^{i_2}Z_2))
$$
for a fresh fair word $Z_2$, with error $o_D(1/\sqrt{l_2})$ by the
block replacement. This replacement holds for every allowed prefix
outside the excessive corrections. It removes any dependence on the
preceding history except the selected $i_2$. The middle gap now costs
at most $O(1/\sqrt{l_1})$ by the binomial maximum. Thus the propagated
error is $o_D(1/\sqrt{l_1l_2})$ per pair of indices, before
multiplying by the first probability. Apply the same replacement in
the earlier block with a fresh $Z_1$ using the middle gap maximum and
the bound $O_C(1/\sqrt{l_2})$ for the later factor. The same
propagated error applies. On an excessive correction, bound both the
actual conditional expectation and its replacement by a fixed
constant. Charge this error to the original prefix probability before
replacing any earlier probabilities. A later prefix fixes both
indices. An earlier prefix fixes only $i_1$. For that error, sum
first over $i_2$ at fixed $i_1,j_1$. The middle gap probabilities
in (15) sum to at most one since their arguments are distinct,
and the later factor is bounded. This costs $O_C(N^{-5})$ for
each block after summation, before division by the target
probability.

Replace the first factor in (15) by $p_s(J-K_0)$ as in (14). The
middle factor differs from $p_{b_1}(m_1-i_1-j_1)$ by
$o_D(1/\sqrt{l_1})$ uniformly in $j_1$. Indeed convolution with a
fresh binomial of length $l_2$ gives the latter. The first difference
estimate in Section 1 bounds the error by $O_D(\sqrt{l_2}/l_1)$ since
$|m_2-i_2-l_2/2|\le D\sqrt{l_2}$ and $l_2/l_1=o(1)$. The main terms
now separate. Sum over $O_D(\sqrt{l_1l_2})$ pairs and divide by
$p_s(J-K_0)$. Sending $D$ to infinity after $N$, the result is
$\omega_{l_1}\omega_{l_2}+o(1)$ uniformly in distinct lengths and the
options. There is no summation loss in $K$ because we use mean and
variance of an average. The bounded diagonal contributes $O_C(1/K)$.
Chebyshev gives (13).

## 8. Separation and change of class

At fixed first $k$ bits of a fair base, take the union over the
retained representatives and options of the failures of (13) by a
fixed tolerance **together with** their matching adjusted counts. For
each representative and option this costs $o(1/\sqrt N)$ by the count
probability. There are $O(\sqrt N)$ options and the expected number of
retained representatives is bounded under the fair law. So the union
has probability $o(1)$. The resulting event is a function of the first
$d$ bits. Transfer this union and the exceptional fractions in Section
6 to the actual sample by (9). A true retained report has a matching
representative, option and count. Therefore (12) and (13) apply, up to
the arbitrary tolerance in (11). There is no conditioning on how the
representative or the entry date was selected.

Choose a fixed large $C$ so that the deficiency $1-\mu_l$ in (3) is
below $c_*/8$. For all large $N$, simultaneously over the list,
$$
                \omega_l-\mu_l\ge\nu_l-\mu_l\ge c_*/2 .
$$
The set of finite sites at which the statistic exceeds the
deterministic center in (10) by $c_*/4$ has cardinality $o(Y)$ and
ordinary probability $o(1)$. Its probability for class zero tends to
one, on removing the arbitrary tolerance. This proves (1) for that
class. The estimates at fixed $a_0,b_0,A,B,\delta$ are uniform in the
stated size ranges. The modulus sequence and site statistic were
chosen independently of $\delta$.

The same conclusion holds whenever the least absolute representative
$c$ satisfies $\log(1+|c|)=o(N)$. Couple $qn+c$ with $qn$, losing at
most a bounded number of endpoints. Take a delay
$v=\lfloor\min(1,\delta)N/4\rfloor$. Early entry for either start
costs $O(2^v/q+1/Y)=o(1)$ by counting. The lower of the two starts is
fair in its low $v$ bits up to $O(2^v/Y)$. [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]](b1) gives failure
to coalesce by the delay at most $O(\sqrt{(1+\log(1+|c|))/v})+o(1)$.
Thus these class laws are at vanishing distance from class zero.
