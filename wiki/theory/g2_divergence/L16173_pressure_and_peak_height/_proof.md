---
name: theory/g2_divergence/L16173_pressure_and_peak_height/_proof
desc: |
  Compare reverse paths of equal remaining duration. A centered
  walk between two height bounds controls simple histories and the
  mass retained by a fixed source.
tags: []
sources: []
created: 2026-12-27T10:44:12Z
updated: 2026-12-27T10:45:34Z
---

# theory/g2_divergence/L16173_pressure_and_peak_height/_proof

***

For [[theory/g2_divergence/L16173_pressure_and_peak_height/_index|L16173]]
we use the affine parity formula, counting, and elementary probability
estimates. We first distinguish valid inverse histories from edits. We then
relate the growth of a path to rival paths at each cut. The final section
proves the simple-path estimate used for the pressure lower bounds.

All logarithms are binary except $\ln$. Put $\theta=\log 3$,
$\beta=\theta-1$. On positive integers the shortcut $T$ halves an even
integer and sends an odd $x$ to $(3x+1)/2$. On the positive odds $X$ let
$g(x)=v_2(3x+1)$ and $Fx=T^{g(x)}x$. Define
$$
 T_2 f(y)=\sum_{g\ge1:\ 2^gy\equiv1\ (3)}9\,4^{-g}f((2^gy-1)/3),
 \qquad B_m=T_2^m1,\qquad P_m(y)=B_m(y)/y^2.
$$

## 1. Which paths use the squared slopes

An odd record $(x,y,g)$ qualifies exactly when $x,y$ are positive odd
integers, $g$ is a positive integer, and $2^g y-3x=1$. This tests exact
duration as well as successor. Every intervening even step must be ordinary
halving. We use this equality at every edge of a native path. The following
comparisons explain why even the correct parity and duration can be
insufficient.

For comparisons of deterministic edited maps, transport $x^{-2}$ multiplied
at each departure $u$ by $a(u)^2$, where $a(u)=3u/(3u+1)$. This convention
also works for one positive rational source. A lap contracts strictly. A
trapped source therefore loses all mass in the limit and has zero capped
height speed. These conclusions extend to summably weighted trapped sources
for mass by truncation, without any inference about other components. The
native residual is essential when replacing transport by inverse slopes.

| Comparison | Residual and duration |
|---|---|
| $3x-1$ | Starts $1,5,17$ have gaps $1,12,1112114$ respectively, writing single digits consecutively. Residual $-1$ throughout. |
| $3x+5$ | At 19 the lap has gaps $113$ and residual 5. |
| $3x+7$ | At 5 the lap has gaps $13$ and residual 7. A mod-six test misses this. |
| Rational | $1/17,19/5$ give $25,113$. Rational residual 1 survives, but clearing the fixed odd denominator gives residuals 17 and 5 on numerators. Integer label counting is unavailable. |
| $5x+1$ | At $1,13,17$ the gaps are $14,115,133$. Residual $2x+1$. Only 512 odd steps are tested from 7. No escape is inferred. |
| 445 | First records to $167,83,41$ at gaps $3,4,5$ have residuals $1,-7,-23$. In the first policy also take $167\to125$ at gap 2, residual $-1$. Use native steps elsewhere. Each separate policy closes in 17 odd steps and 27 shortcut steps. |
| One-site edit | At $M=10^{12}+3$ the gap-one fixed point has residual $-M$. Its comparison clock contracts even though the formal squared slope is $9/4$. Natively $27,445,M$ first reach 1 after $41,24,77$ odd steps. Other targets require their own edge tests. |

**Edits with gap one.** For both rules start at an odd $x_0\ge5$ prime
to three. In the first rule, from $x$ choose the odd
one of $T(x),T(x)-1$. The two choices are 2 and 1 modulo three
respectively. Alternatively take $Q=2^d w$ with integral $d\ge0$ and
positive odd $w$ divisible by three. For this rule require
$2^{d+1}\mid x_0+1$ and at each step choose the one of $T(x),T(x)+Q$ preserving this
divisibility. Exactly one works since $T(x)+1=3(x+1)/2$. A separate congruence test uses
$T(x)+kQ$ followed by $d$ native steps. Varying $0\le k<2^{d+1}$ keeps
those $d$ parities and changes the result by $kw3^j$ with fixed odd count
$j$, an odd stride. Thus one can reach any specified class modulo
$2^{d+1}$. The affine parity rule is proved below. The two gap-one rules
keep units, have gap one and grow at least by $4/3$. Unchanged steps
decrease $v_2(x+1)$ by one, forcing recurring residuals $-1$ or $1+2Q$.
Bounded offsets and $y-1\ge(3/2)(x-1)$ give growth of order $(3/2)^m$.
Since $1-a(x)^2\le2/(3x)$, summing a geometric series and using
$\prod(1-u_i)\ge1-\sum u_i$ for $0\le u_i\le1$ gives a contribution at
least $x_0^{-2}(1-8/(3x_0))>0$.

There is a direct test of the comparison of two histories too. Start the
rule with outputs $T(x),T(x)-1$ at 101 and let each $x_i+6$ also go to
$x_{i+1}$ at gap one. These extra labels are strictly between consecutive
chain labels. Their residuals are $-17,-19$. At $k=0$ every cut now has a larger
equal-duration competitor despite fastest growth, contradicting (5) if
extended to these edits. Even without the larger rivals the chain retains
positive mass at height comparable to $(3/2)^m$.

**Slower edits.** Let $f(0)=0$, $0\le f(i+1)-f(i)\le\beta$. Set
$$
 e_i=\lfloor\beta i-f(i)\rfloor,\quad g_i=1+e_{i+1}-e_i\in\{1,2\},\quad
 S_i=3^i/2^{i+e_i}\in[2^{f(i)},2^{f(i)+1}).
$$
From an odd start prime to three, $x_0\ge5$, choose the least unused
positive odd $x_{i+1}>(3x_i+1)/2^{g_i}$ with $2^{g_i}x_{i+1}\equiv1\pmod3$.
The progression has step six. At most $i+1$ terms are excluded, so the
residual $c_i$ satisfies $1<c_i\le1+24(i+2)$ and $c_i\equiv1\pmod6$. Set
the shortcut output to $2^{g_i-1}x_{i+1}$, leaving even steps and
unassigned departures unchanged. These assignments are consistent since all
odd labels used on the path are distinct. Dividing the recurrence by
$S_{i+1}$ gives
$$
 x_i/S_i=x_0+\sum_{j<i}c_j/(3S_j).
$$
If $\sum(i+1)2^{-f(i)}<\infty$, this ratio is bounded and the clock product
is positive by $\ln(1+t)\le t$. Examples include $f(i)=vi$ for every
$0<v<\beta$, $f(i)=\lfloor\sqrt i\rfloor/2$, and $f(i)=p'\log(1+i/C)$ for
$p'>2$ and $C$ large. At $p'=2,C=16$ the ratio is at least $x_0$ and is
$O(1+\log(i+1))$ by harmonic summation, so the reciprocal heights sum, the
clock stays positive, and the polynomial exponent is 2. At linear speed,
$x_j/x_i\le 2^{1-v(i-j)}$ for $j\le i$, so only boundedly many earlier
labels can obstruct a candidate above $3x_i/4$. Even bounded edits suffice
there.

For $0<u<\beta$ the speed $v=\beta-u$ realizes total excess
$\lfloor um\rfloor$ at every depth. This is the single statistic in the
coefficient test of §2. Every gap here is at most two, whereas under the
independent law a gap of at least three has probability $1/16$. At length
six and total excess two the independent model still permits a single gap
three in six of its 21 equally likely compositions. The edits show the
limits of an argument using only the total and the comparison clock.

## 2. Native costs

Write $x_i=F^i x$, $G_i=\sum_{j<i}g(x_j)$, $A_i=\prod_{j<i}a(x_j)$. Direct
substitution gives
$$
 D_i=2^{G_i}x_i/3^i=x/A_i=x+\sum_{j<i}2^{G_j}/3^{j+1},\qquad
 P_m(y)=\sum_{x_m=y}D_m^{-2}.                                      \tag{2}
$$
Indeed every allowed reverse step gives a positive odd parent with the
exact gap, and each product of weights divided by $y^2$ is $D_m^{-2}$.
These sums are nonnegative with total at most $\sum_{n\ge1}n^{-2}\le2$. For
positive odd integral $C$ the total from $x>C$ is at most $1/(2C)$ by
integrating $u^{-2}/2$ over each $[x-2,x]$. For real $H\ge2$ use $2/H$
above $H$ by the whole-integer integral bound.

Inductively $B_m$ depends only on $y\bmod 3^m$, since compatible inverse
arguments agree modulo $3^{m-1}$. Thus a positive maximum of $P_m$ occurs
among odd $y<2\cdot3^m$. Given a gap word of sum $G$, the affine forward
formula fixes $y\bmod3^m$ and the inverse can be performed there, removing
one trit per step. More explicitly the congruence
$$
 2^G y\equiv \sum_{i<m}2^{G_i}3^{m-1-i}\pmod{3^m}
$$
gives the last compatibility by reduction modulo three, then substitution
gives the analogous shorter congruence. Thus each word has one odd
representative in $[1,2\cdot3^m)$. Under independent gaps of law $3/4^g$,
all words with a given first representative $y$ have combined probability
$3^{-m}B_m(y)$. For a single word,
$$
 \underbrace{3^m4^{-G}}_{\text{probability}}\cdot
 \underbrace{3^m/y^2}_{\text{multiplier}}=D_m^{-2}.
$$
Even for an escaping fixed source the word probability is at most
$(3/4)^m$, while the right side stays bounded below by §4. This gives the
exact loss in trying to use an independent-word rarity bound without an
arithmetic restriction on its representative. A fixed source eventually
uses first representatives since on the odd map $Fx+1\le(3/2)(x+1)$.

A shortcut segment is simple if all vertices including both endpoints are
distinct. First visits to an odd endpoint from an odd start have simple
shortcut histories, since removing any repeated loop gives an earlier
visit. Within a prescribed shortcut parity word of length $t$ and odd count
$J$, the map is $(3^J z+b)/2^t$, with $b$ the sum of $2^i3^{J_{>i}}$ over
odd positions $0\le i<t$, counting later ones in $J_{>i}$. Hence equal
words force equal starting residues modulo $2^t$. Conversely, adding
$2^t u$ preserves the word by induction and adds $3^Ju$ at the end. Each
residue has two lifts at the next bit, giving opposite parities there, so
all words occur once modulo $2^t$.

### 2.1. Finite comparisons for the gap law

The small exact row checks group gaps in classes modulo $2d$ when passing
from $d=3^{m-1}$ residues to $3d$. Indeed $2^{2d}\equiv1\pmod{3d}$ by
cubing successively from $4\equiv1\pmod3$, so the omitted repetitions form
a geometric series of ratio $4^{-2d}$. The sum over three lifts of each old
residue equals three times the old row value by induction, since for each
compatible gap the three parents comprise the three corresponding lifts,
with the initial sum $9\sum_{g\ge1}4^{-g}=3$. The excess-$e$ independent
probability is $\binom{m+e-1}{e}3^m4^{-m-e}$ by compositions. With
$u=e/m>0$ the coefficient bound uses the generating function $(3/(4-z))^m$
at $z=4u/(1+u)$. The ratio to that upper bound is $m/(m+e)$ times the mass
at $e$ of a binomial with $m+e$ trials and success probability $e/(m+e)$.
This is a mode by consecutive ratios, giving the lower factor
$m/((m+e)(m+e+1))$. At zero excess use $z=0$ directly.

## 3. How reverse competitors restrict speed

Fix an arrival at $y=x_m$ and use the backward quantities
$$
 R_i=\frac{2^{G_m-G_i}}{3^{m-i}}(y+1)-x_i,
 \qquad R_m=1,\qquad R_i=(1+2^{g(x_i)}R_{i+1})/3 .
$$
By induction $1\le R_i\le2^{E_i}$ with $E_i=G_m-G_i-(m-i)$, since
$1+2\cdot2^{E_i}\le3\cdot2^{E_i}$. Put
$$
 l(r)=\log\frac{3r}{3r-1},\qquad c(r)=\beta-l(r).
$$
Here $l$ decreases from $\beta$ to zero and $l(r)\le\beta/r$, since
$-\log(1-z/3)$ is convex on $[0,1]$ and vanishes at zero. Multiplying the
recursion after extracting the factor $3R_i/(3R_i-1)$ proves
$$
 \begin{split}
 G_m-m&=\log R_0+\sum_{i<m}c(R_i),\\
 \log(y+1)&=\log(1+x/R_0)+\sum_{i<m} l(R_i).
 \end{split}                                                     \tag{3}
$$
Indeed, for $Q=\prod_{i<m}3R_i/(3R_i-1)$ the recursion gives
$R_0=2^{G_m}Q/3^m$ and $y+1=(1+x/R_0)Q$. The first equality of (3) charges
each large $R_i$ separately even when the remaining intervals overlap.

**A cut and two paths.** For $0\le i<m$ restrict the reverse row started
anew at $y$ of length $m-i$ to total gap $G_m-G_i$. One may further
restrict to labels $z$ at the cut with $z\equiv x_i\pmod{2\cdot3^k}$ for
any $k\ge0$. For $k\le i$ this congruence is necessary for two incoming
histories with the same last $k$ gaps by the preceding affine formula. It
is also sufficient for the specified $k$ reverse steps to exist there. For
$k=0$ there is no extra restriction. For $k>i$ we use only the congruence.
The class contains $x_i$, is finite because there are finitely many
compositions of the duration, and has uniform weights by (2) since the
duration and endpoint fix each cost and each label determines its path.

Let $N_{i,k}$ count members strictly above $x_i$ and $U_{i,k}$ be their
fraction of the whole class. Every such member has its own remainder at
least one with the same minuend as $R_i$. Spacing gives
$$
 1+2\cdot3^k N_{i,k}\le R_i\le2^{E_i},\qquad
 \frac1{R_i}\le \frac1{1+2\cdot3^k N_{i,k}}\le 1-U_{i,k}.          \tag{4}
$$
For class size $M\ge N_{i,k}+1$, $1-U_{i,k}=1-N_{i,k}/M\ge1/(1+N_{i,k})$.
In particular, a single larger competitor costs $c(3)=\log(4/3)$ or more,
and one with $k$ incoming matches needs $E_i\ge\log(1+2\cdot3^k)$. These
are one-sided tests. A smaller competitor needs a larger remainder on its
own path.

Writing $L_k$ for the number of dates with $N_{i,k}=0$, use $1+x/R_0\le1+x$
in (3) to obtain
$$
 \frac{\log((y+1)/(x+1))}{\beta}
 \le\sum_{i<m}\frac1{1+2\cdot3^k N_{i,k}}
 \le \min\left\{m-\sum_{i<m}U_{i,k},\ L_k+\frac{m-L_k}{1+2\cdot3^k}\right\}.        \tag{5}
$$
For $\log y\ge vm$ and $\log x=o(m)$ this forces
$L_k/m\ge(v/\beta-\epsilon_k)/(1-\epsilon_k)-o(1)$ with
$\epsilon_k=1/(1+2\cdot3^k)$. For $w=\log((y+1)/(x+1))>0$ take
$k=\max(0,\lceil\log(\beta m/w)/\theta\rceil)$. Since $3^k\ge\beta m/w$,
the other cuts contribute at most $w/(2\beta)$ in total. Thus
$L_k\ge w/(2\beta)$, including at subexponential speeds. If actual incoming
letters are required, discard the first $k$ dates at a cost at most $k$.
The congruence version has no such loss.

For this comparison fix a common $k$ for both histories. Sampling
**both** histories from the full depth-$m$ row
gives a second moment. With weights $p_x=D_m(x)^{-2}$ on arrivals, the sum
of $p_xp_z$ over ordered pairs with distinct cut labels, equal remaining
duration and congruent cut labels modulo $2\cdot3^k$, divided by
$P_m(y)^2$, is at most twice the probability under $p_x/P_m(y)$ that
$N_{i,k}>0$. Orient each pair by the smaller cut label to see this. Summing
in $i$, the normalized total is bounded by
$$
 \frac{2}{c(1+2\cdot3^k)}
 \left(\beta m-\log(y+1)+\mathbb E\log(x+1)\right)                 \tag{6}
$$
by (3). For a fixed positive peak level $P_m(y)\ge\eta$, the expectation is
bounded by $\eta^{-1}\sum x^{-2}\log(x+1)<\infty$.

There is a limitation to the full-depth statistic. Uniformly at such peaks
its normalized total divided by $m$ tends to zero, even for the comparison
transport of a deterministic edit. Truncate both sources at $C$. Each
ordered pair there either never merges synchronously or does so for good at
a finite first date. The maximum of these finite dates (or zero) bounds the
number of dates with distinct states for any retained arriving pair. The
omitted probability is at most $1/(C\eta)$ for odd $C$. Take $m$ large and
then $C$ large. This proves why a vanishing time average for two original
histories cannot separate the edited chains of §1. The new row in (5)
avoids this particular argument.

### 3.1. Pressure slopes

Take $K>\beta$, $s_m(y)=\min(K,\log y/m)$, $m\ge2$, and $b_m=m,\log m,1$ in
the three cases below. Take $\lambda>0$. Use
$$
 Z_m=1+\sum_y P_m(y)2^{\lambda b_m s_m(y)},\qquad
 \Phi(\lambda)=\limsup_m b_m^{-1}\log Z_m .
$$
Let $V$ be the supremum of upper limits of $s_m(F^mx)$ on subsequences
with, respectively, $\log x=o(m)$, $x\le m^A$ for some fixed $A$, or $x$
bounded. Then $0\le V\le\beta$ by (3), and
$$
 V=\lim_{\lambda\to\lambda_*}\Phi(\lambda)/\lambda,\qquad
 \lambda_*=0^+,\ +\infty,\ +\infty
$$
in the three cases.

Indeed for $V<\alpha<K$, arrivals above $2^{\alpha m}$ eventually exclude
all starts $x\le2^{\epsilon m}$ for some $\epsilon>0$ in case one
(otherwise select a diagonal sequence), all fixed polynomial cutoffs in
case two and all fixed finite cutoffs in case three. By (2) the tail then
decays exponentially, faster than any power, or to zero respectively.
Splitting $Z_m$ there bounds $\Phi$ by
$\max(\lambda\alpha,\lambda K-\epsilon)$, $\lambda\alpha$, or
$\lambda\alpha+\log 3$ respectively.

Conversely, for $0<\alpha<V$ take admitted arrivals above that threshold
and replace $m$ by the first visit $j\le m$ to the same site. By (3),
$j\ge(\alpha m-\log(x+1))/\beta$, hence the start is still admitted and the
speed at least $\alpha$. The simple-path bound in §4 gives weight
$\gg x^{-2}$. This disproves the respective decay conclusion at $\alpha$
along the first visit dates and bounds $\Phi$ below by $\lambda\alpha$ in
case one and $\lambda\alpha-O_\alpha(1)$ otherwise. Nonnegativity handles
$V=0$. No assertion at the threshold is needed.

**Conditional bounds.** Normalize the summands of $Z_m$ by their sum,
splitting each endpoint into sources by (2), with the added 1 an extra
atom. Let $u_m(\lambda)$ be the expectation of $m^{-1}\sum_{i<m}U_{i,k}$
under these probabilities, zero on the extra atom. The choice of $k$ can
depend on the path and date. Then
$$
 \boxed{V\le\beta\left(1-\liminf_{\lambda\to\lambda_*}\liminf_{m\to\infty}
 u_m(\lambda)\right).}                                         \tag{7}
$$
In fact put $q=\lambda b_m/m$ and base weights $p_x(x+1)^q$, plus the extra
unit. For $q\le1/2$ their sum is at most 6 by $\sqrt{x+1}\le\sqrt{2x}$ and
the integral of $t^{-3/2}$ from 1. The condition holds for small $\lambda$
in case one and eventually at each fixed $\lambda$ otherwise. For the
normalized tilted distribution, the expectation of the log of base weight
divided by probability is at most $\log 6$ by concavity. This expectation
equals $\log Z_m$ minus the expected log tilt relative to the base. The
latter tilt is at most $\lambda b_m\beta(1-m^{-1}\sum U_{i,k})$ by (5),
also on the extra atom. All logs here are integrable by (2) and the cap. In
particular
$$
 \frac{\log Z_m}{\lambda b_m}\le
 \beta(1-u_m(\lambda))+\frac{\log 6}{\lambda b_m}.
$$
The last term disappears in the inner limit for growing $b_m$ and in the
outer limit when $b_m=1$. This proves (7). In particular if the double
lower limit is $\ge1/4$, the corresponding tail conclusion holds at every
base above $(3/2)^{3/4}$. This is conditional. A slope equal to $\beta$
forces the inner lower limits to tend to zero, by the same finite bound
before taking the outer limit.

## 4. Simple paths in a bounded height range

Use the parity coding in §2. For a simple finite shortcut segment let $N_n$
count its vertices below $2^{n+1}$, setting $N_n=0$ for $n<0$. Write
$W_t=\theta J_t-t$ for a word with $J_t$ ones through $t$ letters. For a
start $z\in[2^n,2^{n+1})$ and $0\le t\le n$,
$$
 z2^{W_t}\le T^tz\le 2z2^{W_t}.
$$
Indeed the multiplicative correction on odd steps is at most
$\exp(\sum_{i<t}2^i/(3z))<2$ since $T^iz\ge z/2^i$. Give independent bits
probability $p=1/\theta$ of one, so $W$ is centered with increments of
magnitude at most one and variance $\theta-1>1/2$. An individual length-$n$
word has probability $2^{-sn+\tau W_n}$ where $s=-p\log p-(1-p)\log(1-p)$
and $\tau=\log(p/(1-p))/\theta>0$, by substitution. In particular $0<s<1$
by differentiation of binary entropy.

First, $N_n\ll2^{sn}$ uniformly. For a fixed large integer $D$ separate the
starts in this octave with $n$ remaining letters according to whether their
site after $n$ steps is below $2^{n-D}$. The small images are distinct by
simplicity, contributing at most $N_{n-D-1}$. The other words have
$W_n\ge-D-2$, and occur at most once each in the octave. Counting by the
preceding probabilities gives
$$
 N_n\le N_{n-1}+n+N_{n-D-1}+2^{sn+\tau(D+2)} .
$$
There are at most $n$ missing lookaheads. Choose $D$ so
$2^{-s}+2^{-s(D+1)}<1$. Induction proves the estimate because $n2^{-sn}$ is
bounded.

Consequently the sum of reciprocals over a simple path is bounded by an
absolute constant, by summing over octaves. In particular $A_m\ge a_*>0$
for every simple history by $\ln(1+t)\le t$. This completes the clock
justification in §§2 and 3. A nonperiodic orbit that never repeats leaves
every finite set and has this uniform bound. Every eventually periodic
orbit loses all its mass. Thus by (2) and truncation, uniform extinction of
$P_m$ is equivalent to absence of unbounded orbits. Even starts reduce to
odd starts.

For $P_m(y)\ge\eta>0$ a least-cost arrival exists since $D_m\ge x$. Writing
its cost as $d$, the sum of $\min(d^{-2},x^{-2})$ over positive integers is
at most the integral from zero, $2/d$. Every minimizer therefore starts
below or at $2/\eta$, and eventually only escaping starts in that finite
list can minimize such peaks.

**Two boundaries.** Suppose every vertex is below $2^{n+1}$, $n$ large.
Take $b=\lfloor\epsilon n^{1/3}\rfloor$ with fixed small $\epsilon>0$.
There are at most $(n+1)N_{n-b-1}$ dates whose next $n$ steps, including
the initial date, encounter a label below $2^{n-b}$. Also omit at most $n$
terminal dates. All remaining starts have distinct length-$n$ words up to
multiplicity two, by the modulus $2^n$. Throughout their words,
$$
             -b-2\le W_t\le b+1 .
$$
The previous comparison of $T^tz$ with $z2^{W_t}$ applies here with a
precaution when $z<2^n$. Along this window **all** sites are $\ge2^{n-b}$,
so the actual logarithmic correction in natural units is at most
$n/(3\cdot2^{n-b})<\ln2$ for large $n$.

Put $d=\lceil64(b+2)^2\rceil$. For $d$ independent increments let $V$ be
their sum. Then $\mathbb E V^2>d/2$ and $\mathbb E V^4\le d+3d(d-1)\le3d^2$
by expanding and dropping terms with a solitary centered factor. On
$|V|\le2b+3$ its second moment contribution is at most $d/4$, so
Cauchy-Schwarz gives $\Pr(|V|>2b+3)\ge1/48$. Each disjoint full $d$-block
in the window must avoid this event. Thus the number of retained words is
at most
$$
 2^{sn+\tau(b+2)}(47/48)^{\lfloor n/d\rfloor}.
$$
For large $n$, $d\le 256\epsilon^2 n^{2/3}$ and
$\lfloor n/d\rfloor\ge n^{1/3}/(512\epsilon^2)$. Fix $\epsilon$ with
$1024\tau\epsilon^3<\log(48/47)$. The word bound and the omitted count are
both $O(2^{sn-c n^{1/3}})$ for some $c>0$, since polynomial factors are
absorbed by a smaller positive $c$. Taking $n=\lfloor\log H\rfloor$ proves
the asserted bound for maximum $H$.

For $m$ accelerated steps of an escape the shortcut length is at least $m$
and its maximum is at most twice the largest odd label. Thus the latter
must exceed $m^{1/s}2^{c'(\log m)^{1/3}}$ for some $c'>0$ and all large
$m$, by taking logs (already $\log H\ge\log m$ by simplicity). This
excludes a whole-history bound $C m^{1/s}(\log m)^A$ at any fixed
$C>0,A\ge0$. It imposes no such lower bound on the last site. Also any
simple history in height $H$ has at least $N/(P+\log H)$ periodic pieces of
periods at most $P$ over $N$ letters. Indeed a piece of length $l>p'$ and
period $p'$ gives two distinct sites $p'$ apart with the same next $l-p'$
letters, hence a nonzero difference divisible by $2^{l-p'}$. The
restriction on the maximum still allows escape with sufficiently large
excursions.
