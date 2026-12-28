---
name: theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/_proof
desc: |
  Locate possible large ternary characters by two splits
  of a real Fourier integral. Remove the last gaps there.
  A count estimate on binary characters bounds all the
  resulting terms together.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/_index|statement]].
All logs are binary. Put $\theta=\log 3$,
$\gamma=1-\theta/2$, $e(t)=\exp(2\pi i t)$ and
$e_l(t)=e(\{t\}_l)$ for the negative-power part at the
prime $l=2,3$. Real transforms also use the plus sign.
All estimates below are uniform in the given real $x>0$.
An arbitrary power saving in $n$ means $O_A(n^{-A})$
for every prescribed fixed $A>0$. Small positive
constants in the argument may depend on that power.

## 1. Fixed durations and real grids

For a word of $n$ gaps write $H=H_n$, $U=U_n$,
$B=2^H U$ and $x_i=(2^{H_i}x-2^{H_i}U_i)/3^i$,
including $x_0=x$. Then
$$
 x_i=(1+3x_{i+1})2^{-g_{i+1}}\qquad(0\le i<n).
$$
Use zero extension on nonpositive reals. Write
$$
 L_{n,H}^\xi F(x)=3^{-n}\sum_{w:H_n=H}e_3(\xi U)F(x_n),
 \qquad L_{n,H}=L_{n,H}^0,\qquad L^n=\sum_H L_{n,H}.
$$
Use the identity at zero gaps and duration zero, and zero
for impossible durations. Change variables from $x$ to
$x_n$ in each term. The integral multiplier for $L_{n,H}$
is
$$
 P_n(H)=2^{-H}\binom{H-1}{n-1}\qquad(H\ge n\ge1).
$$
This is the law of the sum of $n$ independent gaps of
mass $2^{-g}$. We use $Lf=f$ pointwise, the quadratic
bounds for $f$ and its uniform approximation by iterates
from
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].

At depth $n$, put mass $3^{-n}f(x_n)$ at $U\bmod3^n$
per word. The next summand of the offset is divisible
by $3^n$ in $\mathbb Z_3$, and $Lf=f$ gives consistency
and total mass $f(x)$. This defines $\nu_x$ for every $x$.
Integrating in $x$ gives the original word probability
$2^{-H}$ with real continuation of density $f$, proving
the disintegration by testing each trit cylinder.
In particular for $\xi\in\Xi_n=3^{-n}\mathbb Z/\mathbb Z$,
$$
 \widehat\nu_x(\xi)=\sum_H F_{n,H}(\xi),\qquad
 F_{n,H}(\xi)=L_{n,H}^\xi f(x).
$$

In forward binary order the word has $H$ letters, $n$ ones
and first bit one. The positions of the ones in increasing
order are $b_i=H-H_{n+1-i}$, starting at zero. Thus
$B=\sum_{i=1}^n3^{n-i}2^{b_i}$. These integers are distinct
at fixed $n,H$, by taking the lowest power of two, subtracting
the corresponding term and repeating. Hence the grid of $x_n$
has spacing at least $3^{-n}$, or at least one at a fixed
residue of $U$ modulo $3^n$. Comparing with the intervals of
length $3^{-n}$ immediately to the right gives
$$
 L_{n,H}|F|(x)\le\|F\|_1+3^{-n}\operatorname{Var} F .          \tag{3}
$$
Here variation is for the specified representative on the
whole real line.

If $0<x_n\le2^a$ with $a\ge1$, all partial durations over
these paths together take $O(n^2(n+a))$ values. They may
be arbitrarily large. To see this take $D=4(n+a+1)$.
The backward equations give $x_i+1\le(3/2)^n(2^a+1)$ and
$$
  2^{-g_{i+1}}\le 3^i x_i\le 2^{D-g_{i+1}} .
$$
Mark the ones in the fractional binary expansion of $x$
more than $D$ positions after the preceding one, counting
from position zero initially and using terminating expansions
at dyadics. If $g_{i+1}>2D$, then $3^i x_i$ is the nonzero
fractional part of $2^{H_i}x$. Its leading one is marked
and lies in $[H_{i+1}-D,H_{i+1}]$. No other mark occurs
in that step. Each shorter step crosses at most two marks.
Every partial total is within $2nD+D$ of zero or one of
the first $2n$ marks, proving the count.

Split positive terminal values into $(0,2]$ and
$(2^{a-1},2^a]$ for integers $a\ge2$. At fixed duration
the mass in band $a$ is $O(2^{-a})$, and at a prescribed
trit residue it is $O(3^{-n}2^{-a})$, by spacing and the
quadratic bounds. Summing with the duration count gives
$$
     \sup_v\nu_x(v+3^n\mathbb Z_3)\ll (1+n)^3 3^{-n}.         \tag{4}
$$
Likewise $x_n>n^C$ can be discarded with any prescribed
power saving by taking $C$ large enough. These upper bounds
apply to terminal weights dominated by a constant times $f$.

**Inner durations.** For $r\asymp n$, $r\le n/4$, the
mass with $|H_n-H_{n-r}-2r|>\sqrt r\log n$ saves arbitrary
powers. First truncate $x_n$ as above. If the last $r$
inverse gaps have duration greater than $4r$, the first
$4r$ forward bits have at most $r$ ones. They determine
$B\bmod 2^{4r}$ since $n$ is fixed. For each full duration
the cost is at most a constant times
$$
 3^{-n}(1+n^C3^n2^{-4r})\sum_{a\le r}\binom{4r}{a}.
$$
Here the interval of possible integers $B$ has length
at most $n^C3^n$. Both terms save exponentially in $r$
up to polynomial factors by $4r\le n$ and a binomial tail.
Sum over polynomially many full durations.

For the other exceptional inner durations $D\le4r$,
majorize the terminal test by $C'(1+u)^{-2}$ on $u>0$.
Its image by $L_{r,D}$ has first norm $O(P_r(D))$ and
variation $O(2^D3^{-r})$ by counting terms. Apply (3) at
each possible outer duration from the truncated paths,
enlarging by positivity once the duration is fixed.
The variation penalty is $O(2^{4r}3^{-n})$. The sum of
$P_r(D)$ outside the indicated window saves arbitrary
powers by the binomial tail for the date of the $r$th one.
This proves the assertion.

## 2. Smoothing at fixed duration

Use $r\asymp n$, $|D-2r|\le\sqrt r\log n$ and $W=2^D/3^r$.
For every fixed $A>0$ some $\tau>0$ gives
$$
              \|L_{r,D}F\|_1\ll_A n^{-A}                       \tag{5}
$$
whenever $F$ is zero on the nonpositive line, has integral
zero, $\int(1+\sqrt u)|F(u)|\,du\le1$ on the positive line
and $\operatorname{Var} F\le2^{\tau r}$. A fixed constant
in the moment bound only changes the implied constant.

For all length $d$ forward words of count $j$ set
$$
 P_{d,j}(t)=2^{-d}\sum_{w}e(tB_w/2^d).
$$
The superscript $+$ restricts the sum to first bit one,
keeping the same normalization. Each polynomial has squared
integral at most one on any period of length $2^d$, by
distinctness at fixed count. Also
$|P_{D,r}^+(t)|=|P_{D-1,r-1}(t)|/2$ since the first bit
adds $3^{r-1}$ to twice the remaining numerator. The
real transform of $L_{r,D}F$ is
$\widehat F(t/W)P_{D,r}^+(t)$.

At $|t|\le T=2^{\gamma r/2}$ we have
$|\widehat F(t/W)|\ll(|t|/W)^{1/2}$ by the zero integral
and half moment. The squared integral here is $O(T^2/W)$.
From $T$ to $W2^{2\tau r}$ in absolute frequency use
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786 proof (4)]].
On $[R,2R]$ it bounds the squared integral of
$\sum_j|P_{d,j}|$ by $O_P((\log R)^{-P})$ if
$d\ge(1-\delta_P)(\log R)/\gamma$ for some $\delta_P>0$.
Take $d=D-1$ and then $\tau$ sufficiently small, since
$\log W=2\gamma r+O(\sqrt r\log n)$. There are $O(n)$
dyadic bands. For bands above this range use the
variation bound and the period integral. The cost on
such a band is
$$
 O\left((1+R2^{-D})2^{2\tau r}W^2/R^2\right),
$$
summably small. This last estimate also holds for an
arbitrary translation of the polynomial.

The absolute half moment of the output is bounded.
Per word the real image is $U+u/W$ with factor $2^{-D}$.
One may bound the square root of the offset by summing
square roots of its terms over unrestricted fair bits.
The mean square root of the one-bit multiplier is
$(1+\sqrt3)/(2\sqrt2)<1$. Thus this sum of means is
bounded. Plancherel and Cauchy on $[0,n^C]$, with the
half moment on the complement, prove (5) by choosing
$C$ and then $P$ sufficiently large.

We require a terminal function of controlled variation.
Take a smooth probability density $F_0$ supported on
$[1,2]$. Use $f_*=L^{\lfloor n^{1/8}\rfloor}F_0$
retaining only durations through $\lfloor n^{1/4}\rfloor$.
It is bounded by $C f$ since $F_0\ll f$, and summing
variations gives $\operatorname{Var} f_*\le2^{O(n^{1/4})}$.
For every $A$ and $m\asymp n$,
$$
       \|f-f_*\|_1+ L^m|f-f_*|(x)\ll_A n^{-A}.                  \tag{6}
$$
For the untruncated approximation use the sup norm
estimate of L13786 on $u\le n^C$. Even after applying
$L^m$ there is only polynomial loss from grid spacing and
the duration count. Outside use $Cf$ and the band tail.
The removed durations have exponentially small integral
in $n^{1/4}$. For the pointwise cost append the extra
gaps to the $m$ inverse gaps, ending in $[1,2]$. For
each full duration the first $\lfloor n^{1/4}\rfloor$
forward bits contain at most $n^{1/8}$ ones. These give
$2^{O(n^{1/8}\log n)}$ possible numerator residues modulo
$2^{\lfloor n^{1/4}\rfloor}$. The same interval count as
in §1, now with terminal bound two, saves exponentially
in $n^{1/4}$ even after summing over the possible totals.

## 3. A translated frequency band

Take $r,D,W$ as in §2. For any integer $A_0$ set
$$
 Q(y)=3^{-r}\sum_{w:H_r=D}
       e(A_0B/3^r)f_*((2^D y-B)/3^r).
$$
For any prescribed $J>0$ and all sufficiently small
$\zeta>0$, $\|Q\|_1\ll_{J,\zeta}n^{-J}$ unless some
integer $R\in[c_{J,\zeta}r,r]$ and dyadic $\eta$ satisfy
$$
 A_0\equiv\eta\pmod {3^{\lfloor c_* R\rfloor}},\qquad
 |\eta|\le2^{2\sqrt n},\qquad
               2^{\lfloor\zeta R\rfloor}\eta\in\mathbb Z .      \tag{7}
$$
The constant $c_*>0$ is absolute. Congruences of dyadics
use inversion of two.

Indeed, with $z=t/W$,
$$
      \widehat Q(t)=\widehat f_*(z)P_{D,r}^+(W(A_0+z)).
$$
The part $|z|>2^{\sqrt n}$ saves arbitrary powers in
squared integral by the translated period estimate of
§2 and $\operatorname{Var} f_*\le2^{O(n^{1/4})}$. On the
remaining band write $\xi=W(A_0+z)$. Splitting off the
first $k$ forward bits gives
$$
 P_{D,r}^+(\xi)=
 \sum_j P_{D-k,r-j}(\xi)
          P_{k,j}^+(2^{-(D-k)}3^{r-j}\xi).                     \tag{8}
$$
In fact $B=3^{r-j}B_k+2^k B_{D-k}$ there.
For $1\le k\le r/3$ the first factor has squared integral
at most one over the band in $t$, whose length
$2W2^{\sqrt n}$ is below $2^{D-k}$. In the second factor
the phase is $(A_0+z)B_k/3^j$.

**First split.** At $k=\lfloor r/4\rfloor$ a nonzero
second factor requires $j\ge1$. Removing the initial one
leaves the coefficient $2(A_0+z)/3$ on $B_{k-1}/3^{j-1}$
up to a constant phase. Use the fixed-product estimate
[[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_proof|L15596 proof §2 (5) and (6)]].
In its notation take word length $t_0=k-1$ in (6),
$l=1000t_0$, so the shorter word there has precisely that
length. Use integer shift zero, frequency $-2(A_0+z)/3$
and product $3^{j-1}$. The binary weights include the
count indicator. This gives any prescribed inverse power
unless for some integers $b,d,R$,
$$
    |A_0+z-b/2^d|\le 2^{-c_0 R},\qquad
  1\le d\le\zeta R,\qquad c_{J,\zeta}r\le R\le r ,
                   \qquad c_0=\gamma/5 .                     \tag{9}
$$
Indeed use the denominator allowance $\zeta/2000$ in
that estimate. Replace its scale by its minimum with $r$,
losing a factor at most $1000$ in the allowance. Absorb
one additional bit and the factor $3/2$ in the accuracy
for large $r$. The power in the estimate may be chosen
in terms of $J$ before fixing the small constants.
By (8) and Cauchy over counts, the squared integral off
(9) then saves the required power.

**Second split.** For each possible $R$ in (9) take
$k=\lfloor c_0R/8\rfloor$. In the second factor of (8)
replace $A_0+z$ by $b/2^d$. This costs $O(2^{k-c_0R})$
since $B_k/3^j\le 2^k$. Counts $j<k/3$ have exponentially
small total binary weight. For $j\ge k/3$ fix the first
$d$ bits, with $i$ ones. The remaining phase is
$bB_{k-d}/3^j$ up to a constant. Its denominator still
uses $j$ while the count is $j-i$.

Set $c_*=c_0/200$. Unless $3^{\lfloor c_*R\rfloor}\mid b$,
the conductor exponent $h=j-v_3(b)$ satisfies
$$
             k/4\le h\le(1+\epsilon_P)(j-i).
$$
Indeed $c_*R\le .041k$ eventually and $i\le\zeta R$,
where we choose $\zeta$ sufficiently small for each
required power $P>1$. We use the paper's digit lemma
T1(a), with auxiliary modulus one, in
`paper/parts/p07_machinery/ternary_digits.tex`.
For $j-i$ independent fair gaps, the $h$th trit of their
offset may be replaced by an independent uniform trit
with $O_P(h^{-P})$ error in summed absolute mass,
retaining the duration and all lower trits, whenever
$h\le(1+\epsilon_P)(j-i)$ for some $\epsilon_P>0$.

To apply it, read the remaining $k-d$ bits in reverse.
If the $j-i$ ones end at date $D'$, weight by
$\mathbf1_{D'\le k-d}2^{D'-(k-d)}$ for trailing zeros.
This bounded test uses the retained duration. The
numerator is $2^{k-d}$ times the gap offset, with a
ternary unit multiplier. The primitive character at
depth $h$ averages to zero after replacement. Thus the
second factor saves any required power when divisibility
fails. Summing over the fixed first bits costs at most
one by their binary weights.

If divisibility holds then $\eta=A_0-b/2^d$ satisfies
(7), using $|z|\le2^{\sqrt n}$. Otherwise for each $R$
we have a uniform pointwise bound on the second factor
where (9) holds. We integrate the square of the first
factor on the entire band just once per count and $R$.
No factor for the number of possible centers occurs.
The polynomial losses are absorbed by choosing the input
powers sufficiently large. The half moment argument of
§2 applies also to $Q$ by dropping the phases, proving
the claimed first norm bound.

## 4. Removing the last gaps

Fix a large error exponent $J$. We first choose a small
constant $\lambda>0$ for (11) below, then
$0<\delta_0<\lambda/10$. Put $T=2^{2\sqrt n}$.
There is a list of boundedly many integers
$c_1 n\le r\le n/40$ with $c_1>0$ depending on these
choices. For $\xi=a/3^n$ at duration $H$ the test at
scale $r$ is
$$
  a\equiv 2^H\eta\pmod {3^r},\qquad
    \eta\in 2^{-d}\mathbb Z,\quad d=\lfloor\delta_0 r\rfloor,
                       \qquad |\eta|\le T .                    \tag{10}
$$
There is at most one such $\eta$ per scale and duration
even with $2T$ in place of $T$, since $4T2^d<3^r$.

**Outside the list.** For each character, the sum of
$|F_{n,H}(\xi)|$ over all $H$ failing (10) at every
scale is $O(n^{-J})$. Replace $f$ by $f_*$ at that cost
by (6), and split off the last $r_0=\lfloor n/50\rfloor$
inverse gaps of duration $D$. Their phase is
$e(A_0 B_{r_0}/3^{r_0})$ with $A_0\equiv a2^{-H}\bmod3^n$,
using the **full** duration. Discard noncentral $D$ by
§1, since $f_*\ll f$. For each remaining $D$ use §3 at
$r_0$ with power $J+20$. Round $\lfloor c_*R\rfloor$
down to a power of two. These powers form the list and
(7) implies (10) if $\zeta<\delta_0 c_*/4$. Otherwise
the inner function has first norm $O(n^{-J-20})$ and
variation $O(2^{D+O(n^{1/4})}3^{-r_0})$ by counting
words. Drop the outer phase in absolute value and apply
(3) at each outer total. Its variation penalty is
exponentially small. Only $O(n^3)$ outer totals are needed
by the marked positions of §1, since any nonzero term
extends via $f_*$ to $[1,2]$ after $O(n)$ gaps. This
count and the $O(n)$ choices of $D$ prove the bound.

**On the list.** Put $j=\lfloor\lambda r\rfloor$ and
$$
 c_{j,i}(\eta)=2^{-i}\sum_{w:H_j=i}e_2(-\eta B_w/3^j).
$$
For each $H$ in any selection satisfying (10) with
$2T$ allowed, we have
$$
 \begin{aligned}
 F_{n,H}(\xi)
 &= e(2^H\eta x/3^n)\widehat f(-\eta)
   \sum_{i\ge j}c_{j,i}(\eta)
      F_{n-j,H-i}((a-2^H\eta)/3^n)+E_H,\\
 &\hspace{32mm}\sum_H|E_H|\ll n^{-J}.                         \tag{11}
 \end{aligned}
$$
The sum of errors is over the selection. We can sum such
errors separately for each scale as there are boundedly
many. In particular $\eta$ may depend on the full duration.

To see this, subtract $2^H\eta/3^n$ from the character.
The remaining character reads only the first $n-r$ gaps.
Since $e_3(y)=e(y)e_2(-y)$ on $\mathbb Z[1/6]$, the
removed factor for a full word is
$$
  e_3(\eta B/3^n)=e(2^H\eta x/3^n)e(-\eta x_n)
                            e_2(-\eta B_w/3^j),
$$
where $w$ is its last $j$ inverse gaps of duration $i$.
Indeed $B=2^i B_{\rm out}+3^{n-j}B_w$ and $i\ge j\ge d$.

Use $f_*$ at the terminal point. For fixed $j,i,\eta$,
let $C_{j,i}^\eta$ act like $L_{j,i}$ with the binary
phase in the preceding display attached to each word.
The function
$$
 F=C_{j,i}^\eta(e(-\eta\,\cdot) f_*)
          -c_{j,i}(\eta)\frac{\widehat f_*(-\eta)}{\int f_*}\,f_*
$$
has integral zero by the factor $2^{-i}$ per word.
The denominator tends to one. For $i\le4j$ its variation
is $O(2^{4j+O(\sqrt n)})$ by the term count and
$\operatorname{Var}(e(-\eta\,\cdot)f_*)\le
\operatorname{Var}f_*+2\pi|\eta|\|f_*\|_1$.
Its first norm and absolute half moment are bounded,
using the fair-bit estimate of §2 for the offset and
the same geometric bound for the square root of the
slope even at noncentral $i$.

Between this function and the first $n-r$ gaps there
are $r-j$ gaps of duration $D'$. For central $D'$ apply
(5) to $F$ with exponent $J+30$. Choose $\lambda<1/10$
sufficiently small that
$4j+O(\sqrt n)\le\tau(r-j)$ eventually for each fixed
$c_1$. This is possible before choosing $c_1$ since
the threshold on $\tau$ in §2 depends only on the
power and $r-j$ is a fixed positive fraction of $n$.
Apply (3) after dropping the outer phase. The additional
penalty is
$$
              O(2^{D'+4j+O(\sqrt n)}3^{-(n-j)}).
$$
The possible outer totals on either side number $O(n^3)$
by the same terminal extension as above, now at either
depth $n$ or $n-j$. Summing also over $i,D'$ costs only
a polynomial factor.

Durations $i>4j$ cost arbitrary powers on the original
side by §1 and on the replacement side by
$|c_{j,i}|\le P_j(i)$. For noncentral $D'$ drop all
phases and sum the inner majorants first. These give
$O(f)$ by $L^j f=f$ or $\sum_i P_j(i)=1$, respectively.
Use §1 at depth $n-j$ on its last $r-j$ gaps, with the
window $\sqrt{r-j}\log n$. These positive bounds allow
arbitrary selections by $H$. Replacing $f_*$ by $f$ on
both sides costs arbitrary powers by (6), using the first
norm also for the scalar coefficient. The remaining
phase reads only the outer gaps, so the outer and middle
rows combine to give (11).

## 5. A binary estimate with a fixed count

For odd $t$, $2\le k\le i/2$ and any $\epsilon>0$ we claim
$$
       |c_{j,i}(t/2^k)|\ll_\epsilon i^{-1} k^{-1/2+\epsilon}.
                                                                  \tag{12}
$$
This extra factor in $k$ will improve the conductor tail.
For the shortcut $T(2m)=m$, $T(2m+1)=3m+2$ on
nonnegative integers and $X$ uniform modulo $2^i$,
the first $i$ parities
$b_1,\ldots,b_i$ are independent fair bits. Adding $2^l$
preserves the first $l$ parities and changes the next site
by a power of three, so it flips the next parity. Also on the word
of count $j$, $X\equiv-B/3^j\bmod2^i$. Therefore
$$
 c_{j,i}(t/2^k)=\mathbb E\left[
   \mathbf1_{\sum b_l=j}\mathbf1_{b_1=1}e(tX/2^k)\right],
 \qquad X\equiv-\sum_{l=1}^k b_l2^{l-1}3^{-\sum_{m\le l}b_m}
              \pmod{2^k}.
$$
The last displayed parity $b_k$ gives a sign $(-1)^{b_k}$.
With the first $k-1$ fixed, averaging this sign subject to
the count means taking half the difference of consecutive
binomial masses in $i-k$ trials. This costs $O(1/i)$,
for example by integrating $2|\sin(\pi v)||\cos(\pi v)|^{i-k}$
over a period.

For large $k$ put $H=\lfloor k/4\rfloor$. Starting at
$b_{k-1}$, read $H$ pairs backwards, with sums $s_a$ for
$0\le a<H$ and partial counts $P_a=\sum_{c<a}s_c$.
This leaves $b_1$ outside the pairs. Let $Q=\sum_{l<k}b_l$.
For each candidate $q$ choose an odd integer
$u_q\equiv t3^{-q}\bmod2^k$. Define
$$
 w_a(q)=\frac{u_q3^{P_a}}{8\cdot4^a},\qquad
 D(q)=\prod_{a<H:s_a=1}|\cos(\pi w_a(q))|.
$$
Indeed, swapping the order of a mixed pair changes
$tX/2^k$ modulo one by $\pm w_a(Q)$. The two possible
terms for its one have denominators $2^{2a+2}$ and
$2^{2a+3}$, with multiplier $t3^{P_a-Q}$.
The order choices are independent given the sums and
remaining parities. Thus it suffices to show
$\mathbb E D(Q)\ll_\epsilon k^{-1/2+\epsilon}$.

**Long divisions for a fixed candidate.** Fix $q$ without
conditioning on $Q$. Put $w_a=h_a+y_a$ with $h_a$ the
nearest integer. Use $w_H$ as well for the last update. There are no ties.
Then
$$
 4y_{a+1}=3^{s_a}y_a+z_a,\qquad
 z_a=3^{s_a}h_a-4h_{a+1},\qquad |z_a|\le7 .
$$
Call $a$ bad if $|y_a|>1/32$. Consecutive good indices
force $z_a=0$. Badness is known before pair $a$.
With $W$ the number of bad indices $0\le a<H$ and
$\rho=(1+\cos(\pi/32))/2<1$, successive conditioning
gives $\mathbb E[D(q)\rho^{-W}]\le1$. Thus the
contribution with $W>K\log k$ is $O(k^{-5})$ for large
fixed $K$.

Choose $0<\sigma<\min(\epsilon/4,1/8)$.
We describe a scan determined by the pair sums.
Skip a bad index. At a good index $a$ put
$v=\max\{d:4^d\mid h_a\}$, infinite at zero. When
$v<k^\sigma$ skip the current good run. It has length
at most $v+1$ by the zero corrections. Otherwise record
$[a,a+v]$ truncated at $H$. With $I=a+v$ and
$L=\lceil2\log k\rceil$, stop if $I+L>H$.
Otherwise inspect through the $L$ pairs beginning at
$I$ and resume at $I+L$.

Conditionally on the past at the start of each complete
trial, the probability of fewer than $c\log k$ bad indices
in $[I,I+L)$ is $O(k^{-\sigma/4})$ for sufficiently small
$c>0$. Indeed off an exponential tail in $v$,
$$
                   h_I=(h_a/4^v)3^{P_I-P_a}.
$$
This follows by rounding since $P_I-P_a$ is binomial
in $2v$ trials and $3^v<4^v$, with an exponential margin.
Fix the $L$ subsequent pair sums. Few bad indices allow
at most $2c\log k+1$ nonzero corrections in these steps,
so at most $k^{\sigma/4}$ strings by the binomial bound
for a bounded alphabet. Each string fixes $h_I\bmod4^L$
since the multipliers are odd. The values
$(h_a/4^v)3^b$ for $0\le b\le2v$ are distinct there,
since $v_2(h_a/4^v)\le1$ and three has order $2^{m-2}$
modulo $2^m$ for $m\ge3$ by repeated squaring.
The count $P_I-P_a$ is independent of the subsequent
sums and has maximum mass $O(v^{-1/2})$. A union bound,
without conditioning on successful rounding, proves the
trial estimate.

On $W\le K\log k$ at most $K/c$ trials can have at least
$c\log k$ bad indices in those last $L$ pairs. Hence
outside a further event of probability $O(k^{-5})$ at
most a fixed number $R_0$ of trials are completed.
Indeed choose $R_0$ large and multiply the conditional
bounds at the specified exceptional trials among the
first $R_0$, summing over at most $2^{R_0}$ possible
subsets. The trial length is known at its start.

**Packing the candidates.** Freeze the first $H$ sums and
keep the candidates meeting both bounds on $W$ and the
number of trials. Each has at most $R_0+1$ recorded
intervals. The uncovered length in $[0,H]$ is
$O((1+K\log k)(1+k^\sigma)+(R_0+1)(L+1))$ since skipped
good runs end at a bad index or the end.
For dyadic $D$ in $[k^{2\sigma},k/100]$, all but
boundedly many scales have $[D/10,4D]$ contained in one
recorded interval. Indeed each missed window contains
an interval endpoint, since its length exceeds the total
uncovered length. Each endpoint belongs to boundedly
many such windows.

On a covered scale the recording index $a\le D/10$
gives an odd integer $b$ with
$$
 t3^{P_a-q}\equiv b\pmod {2^{8D}},\qquad |b|\le4\cdot4^a .
$$
Take $b=u_q3^{P_a}-8\cdot4^a h_a$ and use $a+v\ge4D$.
If $D\le q'-q<2D$ this scale cannot be covered for both
candidates. Otherwise $b\equiv b'3^{q'-q+P_a-P_{a'}}$
modulo $2^{8D}$ with exponent in $[.8D,2.2D]$. Both
sides have absolute value below $2^{8D-1}$ but the
right side has absolute value at least $3^{.8D}$,
greater than $4\cdot4^{D/10}$.

Group candidates by their identical sets of missed scales.
There are $(1+\log k)^{O(1)}$ groups. In each group
distances at least $2k^{2\sigma}$ occupy boundedly many
dyadic ranges, including those above $k/100$. A group
thus has $O(k^{2\sigma})$ elements. Split its enclosing
interval into four equal parts to eliminate the dyadic
range of the diameter in each part. Repeat until only
small diameters remain. In total there are $O(k^{3\sigma})$
kept candidates. Given the frozen sums there remain
at least $k/2-1$ independent bits of $Q$, so each value
has conditional probability $O(k^{-1/2})$. For the
discarded candidates sum the fixed-$q$ bounds over at
most $k$ choices. This proves the desired expectation,
hence (12), absorbing bounded $k$ by the sign estimate.

## 6. Combining lifts of a frequency difference

Put $b=p/(p-1)$, $\alpha=1-2/p$. Fix a small
$0<\epsilon_1<\alpha/4$ and large $A>p+10$. At each
fixed $x$ let $N_n$ be the supremum of
$$
 \int|P(v)|^2\,d\nu_x(v),\qquad
 P(v)=\sum_{\xi\in\Xi_{\lfloor\beta n\rfloor}}
            a_\xi e_3(\xi v),\qquad \|\mathbf a\|_b\le1,         \tag{13}
$$
where $\beta<1$ will be close to one. We may additionally
require every nonzero difference to have conductor
greater than $3^K$, with $K$ fixed throughout the recursion.
By (4) and orthogonality the integral is
$O((1+n)^3\|\mathbf a\|_2^2)$. Keep only the largest
$\lfloor n^B\rfloor$ coefficients at the present length,
with $B(1/b-1/2)>A+4$. Decreasing rearrangement bounds the
omitted second norm by $O(n^{-B(1/b-1/2)})$, so Cauchy
costs $O(n^{-A})$ in (13). Keep the full shorter norms.

Take $J>10B+10A+100$ in §4, then choose $\lambda,\delta_0$
and the list there. Take $0<1-\beta<c_1/10$ and put
$r_b=\lfloor c_1 n/2\rfloor$. Partition the characters
$a/3^n$ by $a\bmod3^{r_b}$. A difference $a/3^n$
across blocks satisfies
$$
                (1-\beta)n\le v_3(a)<r_b .
$$
All functions of $a$ below are periodic modulo $3^n$.

**Selecting a scale.** Fix a smooth cutoff $\chi$ between
zero and one supported in $[-2,2]$, equal to one on
$[-1,1]$. With $d=\lfloor\delta_0r\rfloor$, $D=2^d$
at each scale, define
$$
 K_{r,H}(a)=
  \sum_{m:\ 2^Hm/D\equiv a\bmod3^r}\chi(m/(DT)),
 \qquad L_{r,H}(a)=\prod_{r'<r}(1-K_{r',H}(a)).
$$
Here $T=2^{2\sqrt n}$. At most one term is active at a
scale. Split unity into $\sum_r L_{r,H}K_{r,H}$ and
the product of all $1-K_{r,H}$. In the expansion of
$\int P\overline{Q}\,d\nu_x$ for two truncated polynomials,
apply this at each difference and full duration.
The product remainder costs $O(n^{-J})$ per pair after
summing in $H$ by (10). For each scale use (11) on the
enlarged range. Discard $|i-2j|>\sqrt j\log n$ in that
formula using $|c_{j,i}|\le P_j(i)$ and
$\sum_{h}|F_{n-j,h}|\le f(x)$ at every frequency, also
with varying frequencies by positivity. Errors sum to
$O(n^{-A})$ over the polynomial number of pairs.

The normalized Fourier coefficients of $L_{r,H}$ on
$\mathbb Z/3^r\mathbb Z$ have bounded absolute sum.
Indeed a single cutoff, up to multiplying indices by
a unit, is a periodized smooth bump sampled on the
integers. On modulus $Q_0=3^{r'}$ with bump width $M=D'T$
its coefficients at $k$ are
$O((M/Q_0)(1+M\|k/Q_0\|)^{-2})$, where the double bars
denote distance to the nearest integer. Use the trivial
bound and two finite differences. Since $M<Q_0$, these
sum to $O(1)$. Lifting to a multiple of the modulus
preserves the sum, and the number of factors is bounded.

**Matrix on the residues.** Fix a scale $r$ and shorter
duration $h$. At $v\in\mathbb Z_3$ group the two polynomials
by $u=a\bmod3^r$, writing $P_u,Q_u$ for their parts.
On the occupied residues form the matrix with entry at
$u,u'$ given by the sum over retained $i$ of
$$
 L_{r,H}(u-u')
 \sum_{\substack{\eta=m/D\\2^H\eta\equiv u-u'\bmod3^r}}
 \chi(\eta/T)c_{j,i}(\eta)\widehat f(-\eta)
               e(2^H\eta x/3^n)e_3(-2^H\eta v/3^n),            \tag{14}
$$
where $H=h+i$. Delete entries within a common $r_b$ block.
For any surviving nonzero term,
$v_3(\eta)=v_3(u-u')\ge(1-\beta)n$ and $\eta\ne0$.
Thus in lowest terms its denominator $2^k$ satisfies
$$
      \theta(1-\beta)n-2\sqrt n-1\le k\le d\le i/2 .
$$
For large $n$ this rules out the exceptional denominators
one and two. Since $k\asymp i\asymp n$, (12) gives
$O(n^{-3/2+\epsilon_1})$ per entry at fixed $i$.
The norm from $\ell^1$ to $\ell^\infty$ after summing
in $i$ is therefore $O(n^{-1+\epsilon_1}\log n)$.

For the second norm bound fix $i$. Multiplication by
$L_{r,H}$ on differences costs a bounded factor by its
Fourier expansion into diagonal unitary twists. Deleting
the diagonal blocks costs at most two, since their union
is an average of conjugations by independent signs on
the blocks. Before masking or restricting indices we
have convolution on $\mathbb Z/3^r\mathbb Z$. Its
eigenvalues have the form
$$
     \sum_m \chi(m/(DT)) c_{j,i}(m/D)
                        \widehat f(-m/D)e(m\tau)
$$
for real $\tau$, since all remaining phases and the
group character are characters of $m$. The parity formula
of §5 gives
$$
 c_{j,i}(m/D)=D^{-1}\sum_{a=0}^{D-1}w_a e(ma/D),
 \qquad 0\le w_a\ll i^{-1/2},
$$
where $w_a$ is the indicator of odd $a$ times the
binomial probability of completing the specified count
with $i-d\ge i/2$ bits. Expand $\widehat f$ by integration
and sum the smooth cutoff by two differences as above.
The resulting bound for the eigenvalue is
$$
 \ll i^{-1/2}\int_{\mathbb R} f(y)
           \sum_{l\in\mathbb Z}\frac{T}{(1+T|D\tau+l-y|)^2}\,dy
   \ll i^{-1/2}.
$$
Indeed the factor $D^{-1}$ cancels $D$ in the width,
and the periodization of $f$ at period one is bounded
by its quadratic envelope. Plancherel and the sum over
$i$ give second norm operator bound $O(\log n)$.
Interpolating the two bounds with parameter $2/p$ gives
$$
                   \|\mathcal M\|_{\ell^b\to\ell^p}
                           \ll n^{-\alpha+2\epsilon_1}.        \tag{15}
$$
Here $\mathcal M$ is the summed matrix. One may apply the
finite matrix interpolation argument in L15596 proof §5.

## 7. Summing the positive rows

At fixed $r,h$ use the positive measure $\sigma_h$ giving
mass $3^{-(n-j)} f(x_{n-j})$ at the offset of each word
of $n-j$ gaps and duration $h$. In (11) the reduced
character belongs to $\Xi_{n-r}$, so its value is
independent of the lift of the offset past depth $n-j$.
By expanding (14), the retained cross terms at this
scale are exactly
$$
       \sum_h\int\sum_{u,u'}\mathcal M_{u,u'}(v)
                    P_u(v)\overline{Q_{u'}(v)}\,d\sigma_h(v).
$$
The sum over $i$ was taken at fixed $h$ before (15).
Apply (15) pointwise to bound the integrand by
$O(n^{-\alpha+2\epsilon_1})$ times the product of the
two $\ell^b$ norms of the vectors of polynomial values.
This bound no longer depends on $h$. The absolute values
$|P_u|,|Q_u|$ use only $n-r$ trits since each polynomial
part can be modulated into $\Xi_{n-r}$. Thus we can sum
the measures to $\nu_x$ on these tests.

Use Cauchy on the product and Minkowski with exponent
$2/b$. For coefficients $\mathbf a$ of $P$,
$$
 \int\left(\sum_u|P_u|^b\right)^{2/b}d\nu_x
 \le\left(\sum_u\left(\int|P_u|^2\,d\nu_x\right)^{b/2}\right)^{2/b}
 \le N_{n-j}\|\mathbf a\|_b^2 .
$$
Indeed $n-r\le\lfloor\beta(n-j)\rfloor$ and modulation
preserves every difference. This holds with or without
the spacing restriction of (13). With $\mathbf a'$ for
$Q$, the absolute value of the sum of the cross terms
over all scales is therefore at most
$$
 C n^{-a}\max_r N_{n-j}\|\mathbf a\|_b\|\mathbf a'\|_b
                  +O(n^{-A}),\qquad a=\alpha-2\epsilon_1 .
                                                                  \tag{16}
$$
Here both truncated inputs have coefficient norm at most
one. The additive error need not be relative.

For the squared norm, contributions within the original
blocks use $N_{n'}$ with $n'=\lceil(n-r_b)/\beta\rceil$.
All shorter lengths here and in (16) lie between $.8n$
and $(1-c)n$ for a fixed $c>0$ and large $n$.
Write $M_n$ for the maximum of $N_l$ over this shorter
range. Let $t$ be the sum of $b$th powers of coefficients
outside the largest block of the truncated polynomial,
measuring size by this sum. The within-block contribution
is at most
$$
 M_n(1-t)^{2/b-1}\le M_n(1-\alpha t)
$$
since the block masses sum to at most one. Apply (16)
to the outside against the whole polynomial and the
largest block against the outside. These two terms cover
all ordered cross pairs. Their bound is
$C M_n n^{-a}t^{1/b}+O(n^{-A})$. Maximizing
$-\alpha t+C n^{-a}t^{1/b}$ gives $O(n^{-pa})$.
Restoring the omitted coefficients yields
$$
                 N_n\le(1+C n^{-pa}) M_n+O(n^{-A}).           \tag{17}
$$

Up through length $\lfloor K/\beta\rfloor$ the spacing
restriction allows at most one character. The supremum
is exactly $f(x)$. Beyond that point take successive
blocks $L<n\le\lfloor(1+c/2)L\rfloor$ starting at the
last covered length $L$. The shorter maximum uses only
previous lengths. The product of losses on the blocks is
at most $\exp(O(L_0^{-pa}))$ and the sum of additive
errors is $O(L_0^{-A})$ for initial $L_0$ sufficiently
large. For bounded $K$ or unrestricted spectra start
at a fixed large length using (4). Every finite spectrum
fits eventually. This proves the spaced assertion (2)
on taking $2p\epsilon_1<\epsilon$, and by duality gives
the uniform extension bound.

For the quantitative tail, take $P=1$ and $Q$ supported
on $\Xi_{\lfloor\beta n\rfloor}\setminus\Xi_{n-r_b}$.
All pairs are cross pairs, still so after truncation.
Use unrestricted shorter norms, now bounded, in (16)
and restore the omitted coefficients using (4).
Duality bounds the $\ell^p$ norm of $\widehat\nu_x$ on
this band by $O(n^{-a})$. Beginning with
$n=\lceil(K+1)/\beta\rceil$, increase $n$ geometrically
with ratio sufficiently close to one, rounding up.
The bands cover every depth above $K$ for large $K$
because $1-c_1/2<\beta$. Summing the $p$th powers proves
the claimed tail, with bounded $K$ covered by extension.

For the dependence on $x$, use (13) without spacing.
At depth $n$ extension into $\ell^2(\Xi_n)$ costs
$O((1+n)^{3/2})$ by Cauchy on each trit class, (4)
and Parseval. Into $\ell^\infty$ it costs $\sqrt{f(x)}$.
The product bound for the $p$th powers and duality give
$$
                     N_n\ll(1+n)^{6/p} f(x)^{1-2/p}.
$$
Start the blocks for (17) at
$L_0=\lceil(1+x)^\rho\rceil$ for small $\rho>0$ with
$6\rho/p<2\epsilon$. Take $A$ at the outset with
$\rho A>3$. The initial bound and the summed additive
errors give $N_n\ll_{p,\epsilon}(1+x)^{-2+4/p+2\epsilon}$
at all lengths, using uniform boundedness for bounded $x$.
Taking square roots gives (1).

## 8. The endpoint and sums

We show singularity even at every ratio of positive odd
integers. For $N\ge1$ put
$$
 D_N(x,v)=3^N\nu_x(v+3^N\mathbb Z_3).
$$
For the original joint sample, $D_N(Y,V)$ tends to
infinity in probability. Indeed this is the observed
density with exact real location and $N$ trits.
[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_index|L15464]]
gives convergence in law after division by $\sqrt{2N}$
to a random variable positive almost surely. The
subsequence argument at the end of this section applies
also to the joint sample against
real length times ternary Haar probability, since each
$D_N$ integrates to one against that reference measure.
The resulting joint null set has Haar-null sections for
Lebesgue almost every $x$ and full $\nu_x$-measure there
by disintegration. We give the extra argument for
individual rational coordinates.

Fix a positive odd denominator $q$. Start $X_0$ at
$b/q$ with probability $2f(b/q)/q$ over positive odd
$b$ by L13786. Given $X_i=x$, choose a gap $g$ and
$X_{i+1}=y=(2^g x-1)/3>0$ with probability
$f(y)/(3f(x))$. The resulting ternary offset conditional
on $X_0=x$ has law $\nu_x/f(x)$ by telescoping. At step
$j$ the grid has denominator $Q=q3^j$ and probabilities
$2f(b/Q)/Q$ for positive odd $b$. Indeed for each
positive odd numerator $a$ at the next step the predecessor
is unique, obtained from $2^g b=a+Q$ with $b$ odd.
The transition gives exactly the asserted mass even
if the displayed fraction is reducible.

Write $V'$ for the offset of the suffix after $j$ gaps.
The terms extending those actual gaps in the cylinder
sum give
$$
               D_{j+N}(X_0,V)\ge D_N(X_j,V').
$$
The prefix slope has ternary valuation $j$, so the suffix
test reads exactly $N$ trits. For any fixed $N$ and
continuous $0\le\phi\le1$ the expectation of
$\phi(D_N(X_j,V'))$ converges as $j\to\infty$ to the
corresponding expectation at $(Y,V)$. It is a midpoint
grid sum of mesh $2/Q$ for
$$
           3^{-N}\sum_{v\bmod3^N}D_N(x,v)\phi(D_N(x,v)).
$$
This function is bounded by $f(x)$. Each finite word
summand in $D_N$ is continuous except at countably many
points since $f$ is left continuous. Indeed for a fixed
positive oscillation threshold each point has an open
interval immediately to its left containing no points
above the threshold. The left intervals of points above
the threshold can thus be taken disjoint. Outside the
countable union of exceptional points for all summands
and $f$, each cylinder sum is lower semicontinuous by
finite approximation. Since the sum over the finitely
many cylinders is $3^N f(x)$, each is continuous there.
This proves Riemann integrability on compact intervals.
The bounds for $f$ control the tails and the end near zero.

Take $\phi$ equal to one up to a fixed threshold and zero
above twice it. Let $j$ grow first, then $N$. The displayed
inequality gives divergence in probability of $D_n(X_0,V)$
as $n\to\infty$, hence at every grid atom $x$ of positive
initial mass. At each such $x$ choose $n_i$ making
$\{D_{n_i}(x,v)\ge2^i\}$ have complement of normalized
$\nu_x$-mass at most $2^{-i}$. Its Haar mass is at most
$2^{-i}f(x)$. The lower limit has full $\nu_x$-mass and
zero Haar mass. Singularity excludes square summability
of the unweighted transform by Plancherel.

Finally multiplying by a ternary unit permutes the
characters and preserves their conductors. Apply (1)
at $p=4$ or $p=3$ to two or three factors respectively.
Hölder puts the product of transforms in $\ell^2$ or
$\ell^1$. Plancherel and Fourier inversion give the
stated densities.
