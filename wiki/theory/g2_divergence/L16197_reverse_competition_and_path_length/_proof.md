---
name: theory/g2_divergence/L16197_reverse_competition_and_path_length/_proof
desc: |
  Compare reverse observations through interval displacements and
  express the pressure loss by relative entropy. Four blocks of
  parity data bound the length of simple paths.
tags: []
sources: []
created: 2026-12-27T11:47:20Z
updated: 2026-12-27T11:47:59Z
---

# theory/g2_divergence/L16197_reverse_competition_and_path_length/_proof

***

For
[[theory/g2_divergence/L16197_reverse_competition_and_path_length/_index|L16197]]
we use §§5 and 6 of
[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_proof|L16198]]
for the finite loss and a two-coordinate estimate. Equations (1) and (8)
and sections 5 through 8 refer to that proof. Here §4.5 proves the uniform
clock bound used in §§2 and 3, independently of those pressure estimates.

All logarithms are binary except $\ln$. On the positive integers the
shortcut $T$ halves even $x$ and sends odd $x$ to $(3x+1)/2$. Write $X$ for
the positive odds, $g(x)=v_2(3x+1)$, $Fx=T^{g(x)}x$, $\theta=\log 3$ and
$\beta=\theta-1$. Use the standalone operator
$$
 T_2 f(y)=\sum_{g\ge1:\ 2^gy\equiv1\ (3)}9\,4^{-g}f((2^gy-1)/3),\qquad
 B_m=T_2^m1,\qquad P_m(y)=B_m(y)/y^2.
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
$2^{d+1}\mid x_0+1$ and at each step choose the one of $T(x),T(x)+Q$
preserving this
divisibility. Exactly one works since $T(x)+1=3(x+1)/2$. A separate
congruence test uses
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
chain labels. Their residuals are $-17,-19$. At $k=0$ every cut now has a
larger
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
$\lfloor um\rfloor$ at every depth. This specifies only the gap total.
Every gap here is at most two, whereas under the
independent law a gap of at least three has probability $1/16$. At length
six and total excess two the independent model still permits a single gap
three in six of its 21 equally likely compositions. The edits show the
limits of an argument using only the total and the comparison clock.

**Scope across the results.** For every row of the table and both chain
families, the rejection event concerns the actual integer source, target
and duration together. A curve of gap totals, a finite native prefix or a
residue projection cannot replace it. In §§2 and 3 it is required for the
inverse row, parent law, remainder recurrence and the identification of the
pressure increments. Generic reweighting and relative entropy apply more
widely. The graph bound in §4 uses the common affine translation on a
parity class, integer spacing and simplicity. The periodic coordinates in
§§5 and 8 require that translation through every complete period. The
arithmetic in §§6 and 7 has no dynamical premise. Some auxiliary arguments,
including binary lifting for other odd multipliers and parts of the graph
bound for fixed other adders, can survive a control. A trapped control need
not violate any escape implication. We do not infer separation of maps from
a shared necessary condition.

For a further test choose a rational $u\in(0,\beta)$ with denominator $d$
in lowest terms on the linear edit. The gaps then repeat every $d$
departures and their coded shortcut word repeats every $d+du$ letters since
even steps are unchanged. The increasing lower envelope implies escape. On
a native simple history this one-piece behavior at fixed period contradicts
the period bound (8) for large lengths. For general slow schedules we use
the joint parent test in §3.1, without assuming periodicity.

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
gives the analogous shorter congruence. Thus one first representative per
word receives probability $3^{-m}B_m(y)$ when gaps are independent with law
$3/4^g$. This means the probabilities of all words for that representative
add to the stated value. For a single word,
$$
 \underbrace{3^m4^{-G}}_{\text{probability}}\cdot
 \underbrace{3^m/y^2}_{\text{multiplier}}=D_m^{-2}.
$$
Even for an escaping fixed source the word probability is at most
$(3/4)^m$, while the right side stays bounded below by §4. This gives the
exact loss in trying to use an independent-word rarity bound without an
arithmetic restriction on its representative. A fixed source eventually
uses first representatives since $Tz\le2z$ and on the odd map
$Fx+1\le(3/2)(x+1)$.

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
Indeed for $Q=\prod_{i<m}3R_i/(3R_i-1)$ the recursion gives
$R_0=2^{G_m}Q/3^m$ and $y+1=(1+x/R_0)Q$. Large $R_i$ therefore contribute
even at overlapping dates.

### 3.1. Several reverse observations

For $i<j\le m$ restart the reverse row at $x_j$ for $j-i$ steps and
restrict to duration $G_j-G_i$. Restrict further if desired to initial
labels congruent to $x_i$ modulo $2\cdot 3^k$, $k\ge0$. This guarantees the
same prescribed incoming $k$ gaps can be used when $k\le i$, by §2. The
restricted law is uniform by (2), has finite support by compositions and
includes $x_i$. Let $N$ count larger labels, $U$ be their probability, and
$d$ the largest positive difference from $x_i$, zero if none. By spacing
$d\ge 2\cdot 3^k N$ and $N\ge U/(1-U)$. Allow any collection of such tests
at a date, taking $d_i$ the maximum of the distances, zero on empty
collections. A maximum exists even if the family is infinite, since the
tests use finitely many compositions.

For every test the larger label at $i$ follows its own path to $x_j$ and
then the reference suffix, with exactly the reference duration. The minuend
defining $R_i$ is the same, and the other path has remainder at least 1.
Applying the recurrence also at earlier dates now gives
$$
 R_i\ge 1+D_i^*,\qquad D_i^*=\max_{i\le t<m} 2^{G_t-G_i}3^{i-t}d_t.          \tag{4}
$$
Indeed subtract 1 in the recursion and discard the nonnegative term
$(2^{g(x_i)}-2)/3$. We can therefore charge a whole interval for a single
observation. A hit with $k$ incoming matches at $t$ gives
$D_i^*\ge 2\cdot3^k(2/3)^{t-i}\ge 2^{k+1}$ for
$\max(0,t-k)\le i\le t$. Using a maximum avoids
counting a date twice.

Put $W=\log((x_m+1)/(x+1))$. Equations (3) and (4) imply
$$
 W\le\sum_i l(1+D_i^*)\le\beta\sum_i (1+D_i^*)^{-1}
 \le\beta\sum_i\frac{1-U_i}{1+U_i}.                            \tag{5}
$$
The initial logarithm in (3) is at most $\log(x+1)$. At a tested date,
$1+D_i^*\ge1+2N\ge(1+U_i)/(1-U_i)$.
Here the last bound takes any one included test at each date, or zero
probability on untested dates. In particular it deducts $2U_i/(1+U_i)$
instead of $U_i$. A different statistic is the fraction $p_k$ of dates
covered by the preceding intervals from hits with at least $k$ matches.
Then
$$
 W/m\le\beta-[\beta-l(1+2^{k+1})]p_k.                            \tag{6}
$$
A bounded lookahead sees only a subset of the full suffix competitors.
Equations (4) to (6) apply even if the chosen tests use only bounded
lookahead. The gain comes from charging preceding dates and using actual
displacement.

**One more reverse step.** For every fixed suffix beginning at odd $z$ with
a native parent, let $g_*=1$ if $z\equiv2\pmod3$ and 2 otherwise. Under
(2), even with arbitrary positive endpoint tilt, conditioning on this
suffix after the first step gives
$$
 \Pr(g=g_*+2j\mid z)=\tfrac{15}{16}16^{-j},\quad
 x=(2^g z-1)/3,\qquad
 \Pr(\text{two such parents coincide}\mid z)=15/17 .
$$
Here $j=0,1,2,\ldots$ and the tilt is assumed to have finite normalizing
mass. This is a fresh first step with unrestricted source measure $x^{-2}$.
Its mass is proportional to $4^{-g}$ and summing the squared probabilities
gives the last constant. A cut inside an original history has an extra
incoming row and need not have this law.

For the comparison transport, keep the joint label and gap. Conditional
total variation distance (supremum of event probability differences) from
this parent law is at least the conditional probability of a rejected edge,
by using the rejection event. A nonunit with incoming mass is itself a
failure of native support. Thus at any nonnative integer departure of §1
this fresh test has strictly positive discrepancy at its target, even if
gap parity is preserved. The statement concerns a genuine source of
positive mass in the fresh experiment. It does not say that the discrepancy
is bounded below uniformly in the site. On the slow chains of the displayed
examples in §1 one can also adjoin one larger odd parent at each date of
the chain with displacement at least $2^{i+1}$ and the same prescribed gap.
Infinitely many unused odd labels are available because
$x_i\ge x_0 2^{f(i)}$ in the examples and the number through $X$ is $o(X)$,
including the quadratic case. Pick distinct such parents recursively, using
shortcut output $2^{g_i-1}x_{i+1}$. Were (5) valid, it would bound the log
growth by $\beta\sum_i 2^{-i-1}$, impossible even at polynomial escape.
Thus the displacement test also has a sharp domain restriction. This latter
example adds extra assignments. The parent support check already separates
the original slow edits.

### 3.2. Three slopes

Take $\lambda>0$, $K>\beta$, $s_m(y)=\min(K,\log y/m)$, $m\ge2$, and
$b_m=m,\log m,1$ respectively. Use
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
$\lambda\alpha+\log 3$ respectively. Conversely, for $0<\alpha<V$ take
admitted arrivals above that threshold and replace $m$ by the first visit
$j\le m$ to the same site. By (3), $j\ge(\alpha m-\log(x+1))/\beta$, hence
the start is still admitted and the speed at least $\alpha$. The uniform
clock bound in §4 gives weight $\gg x^{-2}$. This disproves the respective
decay conclusion at $\alpha$ and bounds $\Phi$ below by $\lambda\alpha$ in
case one and $\lambda\alpha-O_\alpha(1)$ otherwise. Nonnegativity handles
$V=0$. No assertion at the threshold is needed.

### 3.3. Adding a step at the end

Here is an exact comparison to the independent gap pressure. With horizon
$m$ fixed keep $q=\lambda b_m/m$ fixed **throughout** the interpolation. We
need only $0<q\le1/2$ for the slope limits. At each date $i\le m$ use
$$
 C_i(q)=1+\sum_x x^{-2}A_i^2 x_i^q,\qquad
 \mu_i(x)=x^{-2}A_i^2 x_i^q/C_i(q).
$$
Give the extra atom probability $1/C_i(q)$. We estimate the cap error at
the last date for the stated slope limits. If $x_m>2^{Km}$ then
$x+1>2^{(K-\beta)m}$, and the uncapped tail is
$$
 O\left(2^{q\beta m-(1-q)(K-\beta)m}\right)
$$
by $x_m\le2^{\beta m}(x+1)$ and the integral test. It tends to zero
exponentially for small fixed $\lambda$ in case one and eventually for
every fixed $\lambda$ in the other cases. Since $Z_m\ge1$ this gives the
same limiting pressures in those ranges.

For an ordinary source set
$$
 d_i=q(\beta+1-g(x_i))+(2-q)\log a(x_i)
$$
and set $d_i=0$ on the extra atom. Direct multiplication gives
$C_{i+1}/C_i=\mathbb E_{\mu_i}2^{d_i}$. For the independent comparison take
$g$ with probability $3/4^g$ and $d^0=q(\beta+1-g)$. Then
$$
 c(q)=\mathbb E2^{d^0}=2^{q\beta}\frac3{4-2^{-q}},\qquad
 \mathbb E d^0=q(\beta-1/3)
$$
by geometric summation and differentiation. For either variable $d$, let
$$
 J(d)=\frac{\ln 2}{2}\int_0^1(1-u)\,
         \mathbb E_u[(d-d')^2]\,du ,
$$
using two independent copies under the law reweighted by $2^{ud}$ and
normalized. Twice differentiating $\log\mathbb E 2^{ud}$ gives $\ln 2$
times the tilted variance, half the expected squared difference times
$\ln 2$. The first derivative at zero is the mean. Differentiation under
the sum is justified by the upper bound $d_i\le q\beta$,
$g(x_i)\le\log(3x_i+1)$ and the integrable majorant
$O_i(x^{-3/2}(1+\log x)^2)$, and by geometric decay in the reference law.
Integration therefore gives the exact identity
$$
 \log\frac{C_m}{C_0}-m\log c(q)
 =\sum_{i<m}\{\mathbb E_{\mu_i}d_i-q(\beta-1/3)+J(d_i)-J(d^0)\}.       \tag{7}
$$
In particular the squared difference here samples two independent copies of
the current tilted law before conditioning on a final peak. No sign is
assumed for the variance difference. The independent comparison has
limiting normalized increment $\beta-1/3$ as $q\downarrow0$.

### 3.4. A variational formula and a finite loss at all three tilts

Write $e_i=g(x_i)-1$ and $b_i'=-\log a(x_i)$. Define
$$
 L_m(q)=\beta m-q^{-1}\log(C_m/C_0),\qquad
 H_q(x)=\sum_{i<m}[e_i+(2/q-1)b_i'],\qquad H_q(*)=\beta m .
$$
The baseline has probabilities $\pi_q(x)=x^{q-2}/C_0$ and $\pi_q(*)=1/C_0$.
Then
$$
 L_m(q)=\min_\nu\left[\mathbb E_\nu H_q+q^{-1}\sum_s\nu(s)\log\frac{\nu(s)}{\pi_q(s)}\right],
 \qquad
 V=\beta-\lim_{\lambda\to\lambda_*}\liminf_m L_m(q)/m .
$$
In this section $d_i$ denotes the log increment of §3.3, distinct from the
displacement used locally in §3.1. The minimum runs over laws with finite
displayed terms, ignoring zero weights. Indeed $\mu_m$ is proportional to
$\pi_q2^{-q H_q}$ by multiplying the steps. Subtracting $L_m$ from the
functional leaves $q^{-1}$ times relative entropy to $\mu_m$, nonnegative
by $\ln u\le u-1$ and zero there. Integrability follows as for (7). The
slope formula follows from §3.2 since $1\le C_0\le4$ by the integral test
and $\log C_0/(\lambda b_m)$ vanishes in the indicated successive limits.

Put $a=\log m$, $r=2^{-16}a(a/\log a)^{1/8}$ and suppose $\log a\ge170$. We
claim uniformly for $0<q\le1/2$ that
$$
 L_m(q)\ge r,\qquad
 \sum_{i<m}\big[\beta-q^{-1}(\mathbb E_{\mu_i}d_i+J(d_i))\big]\ge r.
$$
In fact §5 of
[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_proof|L16198]]
excludes every $x\le2^{19r/16}$ from reaching $2^{\beta m-17r/16}$ at time
$m$. For these starts
$H_q=\beta m-\log(x_m/x)+(2/q)\sum b_i'\ge17r/16$. The extra atom also
satisfies this, and $H_q\ge0$ everywhere. By integrating $t^{-3/2}$ from
$\lfloor 2^{19r/16}\rfloor$, the baseline probability of the other starts
is at most $v=4\cdot2^{-19r/32}<1$. Thus
$$
 C_m2^{-q\beta m}/C_0\le (1-v)2^{-17qr/16}+v .
$$
At $q=1/2$ the right side is at most $5\cdot2^{-17r/32}\le2^{-r/2}$ since
$r>100$. At $q=0$ it is 1. Its log is convex in $q$ by the same variance
computation, so the chord bounds it above by $-qr$ throughout. The sum
identity follows from (7). The lower bound grows without bound but is
sublinear. On the fast edited examples one source alone forces the
comparison $C_m(q)$ to be at least a fixed positive multiple of
$2^{q\beta m}$ for fixed $q>0$. Hence they fail this loss estimate.

### 3.5. Consequences of reverse encounters

For any path-dependent choice of observations in (4) put
$$
 D_m^{\rm obs}=m^{-1}\sum_{i<m}\big[1-l(1+D_i^*)/\beta\big],
$$
zero on the extra atom. With the terminal law $\mu_m$,
$$
 V\le\beta\left(1-\liminf_{\lambda\to\lambda_*}\liminf_m
                        \mathbb E_{\mu_m}D_m^{\rm obs}\right).
$$
Indeed the same entropy inequality as above, with unnormalized weights
$x^{-2}A_m^2(x+1)^q$ and an extra unit, bounds $\log C_m$ by
$\log 6+q\beta m(1-\mathbb E D_m^{\rm obs})$ via (5). The total of the
weights is at most $1+\sqrt2\sum_{x\ge1}x^{-3/2}<6$. Division by
$\lambda b_m$ proves the result. The cap changes bounded expectations by
$o(1)$ in the ranges used. More explicitly, compare $\mu_m$ with the
normalized weights just given. Nonnegativity of relative entropy gives
$\log C_m$ at most their log total plus $q$ times the mean of $W$ with
$W=0$ on the extra atom. The cap discards only the tail bounded in §3.3,
and the normalizing mass is at least one.

One may substitute $m^{-1}\sum 2U_i/(1+U_i)$, or
$[1-l(1+2^{k+1})/\beta]p_k$, by (5) and (6), using zero on the extra atom.
For example, a double lower mean of at least $1/4$ for $U_i$ together with
$U_i\le1/2$ bounds the slope by $2\beta/3$ since $2U_i/(1+U_i)\ge4U_i/3$.
More generally one gains at least half the mean of $U_i(1-U_i)$ over the
linear probability penalty. These numerical improvements are conditional.
Neither the fresh parent coincidence $15/17$ nor the independent gap
comparison supplies a positive limiting frequency of larger equal-duration
competitors.

## 4. Four blocks on a finite simple path

Let $H$ be the maximum shortcut label of a simple finite path. We prove
that for every
$$
 \gamma>\gamma_0=\tfrac23(\log V_0-2\kappa\log z),\qquad
 \kappa=1/\theta,\quad z=83/50,\quad V_0=(1+6z^2+z^4)^{1/2},
$$
the number of vertices is $O_\gamma(H^\gamma)$. Here $\gamma_0<0.9353$.
Indeed $2^{100000}>3^{63092}$ and $(V_0^2)^{100000}<2^{280590}z^{252368}$
by the integer tests. This is less than the entropy exponent $s$ defined in
§4.5. For example $\kappa<0.632$ follows from $3^{10000}>2^{15849}$. Binary
entropy decreases above $1/2$ by differentiation, and at $79/125$ it
exceeds $0.94$ by $125^{250}>2^{235}79^{158}46^{92}$.

### 4.1. Two coordinates

For fixed $C,\delta>0$ and all sufficiently large $n$, nonzero distinct
integers $U,V'$ of magnitude at most $2^{Cn}$ cannot satisfy
$$
 3^a\mid U,\quad 2^b\mid V',\quad |V'||U-V'|\le 2^{-\delta n}3^a2^b
$$
for nonnegative integers $a,b$. We give the deduction from §6 of
[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_proof|L16198]].
Suppose there are infinitely many such scales. Divide by the common gcd of
the two numbers and reduce the required prime powers by their gcds with
that divisor. The product of required powers loses at most one factor of
the divisor, while the left side loses its square. Continue with coprime
data. Then $|U-V'|\le2^{-\delta n}|U|$, so
$L=\log\max(|U|,|V'|)\ge\delta n$ and $|V'|\ge 2^{L-1}$ eventually. Write
$A'=a\theta,B'=b,E'=L-\log|U-V'|$. We have $A'+B'+E'\ge2L+\delta n-1$. Pass
to a subsequence with $(A',B',E',L)/n\to(\alpha,\rho,e,\lambda)$ by nested
bisection in a bounded box.

Fix $0<\epsilon<1/4$ with $(1/2-2\epsilon)(\alpha+\rho+e)>\lambda$. Use the
parameters of §6, choosing $h$ large enough that $1/U_{\rm scale}<\delta$
with $U_{\rm scale}=2^{32h}$ and group count $b_*=(32h)^8>8/\epsilon^2$.
Take $b_*$ members $n_i$ of this subsequence as scales $t_i$ satisfying §6,
with $n_1$ as large as needed. Use $q_i=1$ and $H_i=V'_i X_i-U_i$. Their
heights meet the lower bound.

Construct a polynomial of individual degrees at most $d_i$ by retaining
only indices $j$ with $|\sum j_i/d_i-b_*/2|\le\epsilon b_*$ and imposing
zero Taylor coefficients about all ones of weights $<(1/2-\epsilon)b_*$.
Uniform indices in the full box have mean weight $b_*/2$ and variance at
most $b_*/4$ by independence. The excluded and constrained fractions are
each at most $1/(4\epsilon^2 b_*)<1/8$ by the second moment. With
$N=\prod(d_i+1)$, matrix entries are bounded by $2^{\sum d_i}$. Assign each
retained coefficient integer values from 0 through $J=(4N2^{\sum d_i})^2$.
There are at most $J^2$ values of each constraint, hence two distinct
assignments have identical images. Indeed the number of assignments exceeds
$J^{7N/8}$ whereas the number of images is at most $J^{N/4}$. Their
difference has log norm at most $\log(NJ)\le b_*^2 d_1$.

By §6 some divided derivative of weight $<1$ is nonzero at the specified
points. In this derivative every ordinary exponent and its complement
(relative to the original degrees) have total weight at least
$(1/2-2\epsilon)b_*$, as does every Taylor term about one. Differentiation
loses at most one unit. Both expansions have log norm $O_{b_*}(d_1)$ by the
binomial formula. Multiply its evaluation by $\prod(V'_i)^{d_i}$, obtaining
a nonzero integer. In the ordinary expansion the log divisibilities at
three and two sum to at least
$$
 D(1/2-2\epsilon)b_*(\alpha+\rho)-o(D).
$$
Indeed each occurrence of $U_i$ contributes $A'_i$ at three and each
complementary $V'_i$ contributes $B'_i$ at two. In the expansion about one
the differences instead save $E'_i$ in log size per occurrence. Thus the
log magnitude is at most $Db_*[\lambda-(1/2-2\epsilon)e]+o(D)$, a
contradiction. Here $d_i n_i=D$ and errors divided by $D$ tend to zero as
$n_1$ increases with $b_*$ fixed.

### 4.2. Pair counts of one block

In the next paragraph $V=V_0$.

For length $l$ take residues modulo $2^l$ with exactly $j$ odd steps. Write
$P(v)$ for the number of ordered pairs of these residues differing by $v$.
With $z=83/50$ set
$$
        V=\big((1+z^2)^2+4z^2\big)^{1/2}.
$$
Then
$$
        \left(\sum_v P(v)^2\right)^{1/2}\le V^l z^{-2j}.    \tag{H}
$$
Indeed let $f(x)=z^{J_l(x)}$ on the residue group and let
$C_l(v)=\sum_x f(x)f(x+v)$. The left side is bounded by $z^{-2j}\|C_l\|_2$.
Any cross-correlation $\sum_x f(x)f(ax+v)$ with odd $a$ has squared norm
$\sum_t C_l(t)C_l(at)$ by expanding the square and grouping by the
difference $t$ of the two bases. This is at most $\|C_l\|_2^2$ by
Cauchy-Schwarz.

For $v=2w$ the even and odd bases give $C_{l-1}(w)+z^2 C_{l-1}(3w)$. For
$v=2w+1$, even bases $2u$ give child arguments $u,3u+3w+2$, and odd bases
$2u+1$ give $3u+2,u+w+1$. Each contributes $z$ times a cross-correlation at
level $l-1$, with the shift parameter permuted as $w$ varies. Thus the two
parity classes have norms at most $(1+z^2)\|C_{l-1}\|_2$ and
$2z\|C_{l-1}\|_2$ by the triangle inequality, itself obtained by expanding
the squared norm and applying Cauchy-Schwarz. Start with $C_0(0)=1$. This
proves (H). Appending a deterministic integer label to each residue
preserves the bound when shifts include the difference of the appended
labels. Each old pair count splits into nonnegative counts with sum of
squares at most its square.

### 4.3. Enough starts with a lower boundary

Put $n=\lceil\log H\rceil$, $l=\lceil(1+\epsilon)n/3\rceil$ with
$0<\epsilon<1/10$ fixed. Call a date usable if it has $4l$ future steps and
none of these takes its state below half the starting value. **For large
$n$ every interval of $4l(n+2)$ successive dates contains a usable date.**
Otherwise from the first date jump to a witness of failure at most $4l$
ahead, for a total of $n+1$ jumps. Each jump starts with enough future
steps inside the interval and the last state would be below 1. Thus a
polynomial factor in $n$ suffices to count all dates from usable dates,
plus an additive polynomial for a last incomplete interval.

At most $2^{4n/5}$ starts are below $2^{4n/5}$ by simplicity. Partition
remaining usable dates by the four successive length-$l$ odd counts. There
are at most $(l+1)^4$ classes. On one class put $\Lambda_t=3^{J_t}2^{-t}$
at cuts $t=0,l,2l,3l,4l$ where $J_t$ is the cumulative count. For each of
its starts $x$,
$$
 T^t x=\Lambda_t(x+O(n)),\qquad 1/3\le\Lambda_t\le2^{n/5}.
$$
Indeed the product of corrections is between 1 and $\exp(8l/(3x))=1+O(n/x)$
by the lower boundary and the exponential series. The lower bound on
$\Lambda_t$ follows for large $n$ from $T^t x\ge x/2$, the upper from
$T^t x\le H$. In particular $J_{4l}\ge4\kappa l-O(1)$. These estimates
require no assumption of typical parity frequencies.

### 4.4. Four observations

Record the starting residue modulo $2^l$ in each block. On the first three
append $2^l T^l r-3^j r$ for its least residue $r$ and fixed count $j$. By
§2 this is the actual block translation $2^l y'-3^j y$ at states $y,y'$. In
a difference of two observations or a difference of two ordered
differences, write $U_t$ for the same signed combination of states at a
cut. Then
$$
 U_t=\Lambda_t(U_0+O(n)),\qquad |U_t|\le4H.
$$
Zero signed symbol means divisibility by $2^l$ of the signed start and, on
augmented blocks, $2^l U_{t+l}=3^j U_t$. Thus $k$ consecutive vanishing
symbols give $2^{kl}$ dividing their signed start by oddness.

If three symbols vanish, the remaining signed symbol takes only $O(n+1)$
possible values, uniformly. For three adjacent vanishings the signed start
is zero since $2^{3l}>4H$ eventually, giving $U_0=O(n)$. Otherwise the
vanishing runs begin at 0 and $t=2l$ or $3l$, with lengths $u,v$ in bits
summing to $3l$. Apply §4.1 to
$$
 U=3^{J_t}U_0/2^u,\qquad V'=2^t U_t/2^u .
$$
These integers have size $2^{O(n)}$ and the required divisors
$3^{J_t},2^{t+v-u}$. The product ratio is at most
$$
 \frac{(2^t 4H/2^u)(3^{J_t}O(n)/2^u)}{3^{J_t}2^{t+v-u}}
 =O(n)H2^{-3l}.
$$
It is exponentially small. Either one vanishes or they coincide. In the
equality case $2^{t+v}=2^{4l}$ divides $U_0$, forcing zero. All cases give
$U_0=O(n)$. Thus each observed start is zero in the signed sum by
divisibility and the upper bound $O(n2^{n/5})<2^l$. Each observed augmented
block also ends at zero. A missing first block therefore has only $O(n+1)$
signed starts and ends at zero. A missing interior block has both endpoints
zero. A missing last block starts at zero and carries only the residue.
This proves the assertion.

Join the first two symbols to the last two in a bipartite graph with an
edge for each starting date of the class. All four symbols together
distinguish starts by divisibility by $2^{4l}$, so the graph is simple. Let
$P_L,P_R$ count ordered pairs on each side sharing a neighbor, including
diagonal pairs at nonisolated vertices. For $E$ edges we have
$E^2\le P_LP_R$. In fact for left vertex $x$ of positive degree the size of
its set of partners is at least the average degree of its neighbors. Thus
$P_L\ge\sum_{xy}\deg(y)/\deg(x)$ over edges, and the reverse bound for
$P_R$ gives the claim by Cauchy-Schwarz.

On each side, among realized pairs of symbol shifts for such partners,
fixing either shift leaves $O(n+1)$ choices for the other. Compare to one
completion, using edges witnessing the shared neighbor in each instance.
The opposite two signed shifts vanish, giving the three vanishings just
analyzed. At fixed shifts the product of the individual block pair counts
bounds the number of vertex pairs regardless of witnesses. Cauchy-Schwarz
over the shift pairs costs at most $O(n+1)$ times the product of the two
norms of §4.2 since each single shift repeats at most that many times.
Therefore
$$
 E\ll(n+1)V_0^{2l}z^{-J_{4l}}\ll(n+1)2^{(1+\epsilon)\gamma_0 n}.
$$
Since $\gamma_0>4/5$ by $\kappa<2/3$, $z^4<8$ and $V_0^4>512$, taking
$\epsilon$ small and absorbing polynomial factors proves §4. The onset
depends on the two-coordinate argument.

### 4.5. Clocks and height

To bound the clock on arbitrary simple paths, we need a count of visits to
small labels even when the maximum is much larger. Here is a separate short
argument. For $n\ge0$ count all vertices below $2^{n+1}$ by $N_n$, and set
$N_n=0$ for negative indices. For a start in $[2^n,2^{n+1})$ with $n$
remaining steps, the endpoint is at most $2x\,3^{J_n}/2^n$ by the
correction bound $\exp(\sum_{i<n}2^i/(3x))<2$ from $T^i x\ge x/2^i$. If it
is at least $2^{n-D}$ for fixed large integer $D$, then
$J_n\ge\kappa(n-D-2)$. Give each word the independent probability with
one-bit probability $\kappa$. At such counts every word has probability at
least $c_D2^{-sn}$ for $s=-\kappa\log\kappa-(1-\kappa)\log(1-\kappa)$ by
multiplying the probabilities, since $\kappa>1/2$. The octave has at most
one start per word. The other endpoints are distinct by simplicity. Thus
$$
 N_n\le N_{n-1}+n+N_{n-D-1}+c_D^{-1}2^{sn}.
$$
Since $0<s<1$ by differentiation and $2^{-s}+2^{-s(D+1)}<1$ for large $D$,
induction gives $N_n\ll 2^{sn}$ (enlarge the constant to absorb bounded
$n2^{-sn}$). Summing the reciprocal bound over octaves gives an absolute
bound for $\sum_i1/x_i$ on simple histories. Thus $A_m\ge a_*>0$ there by
$\ln(1+t)\le t$. Every orbit without repetitions leaves every finite set. A
repeated orbit is eventually periodic and its clock tends to zero.
Truncating (2) now proves that uniform decay of $P_m$ is equivalent to
absence of divergent orbits, including even starts by initial halving.

At a peak $P_m(y)\ge\eta>0$ call an arrival minimizing if it has least
$D_m$ among arrivals. The minimum $d$ exists since $D_m\ge x$. The sum over
positive integers of $\min(d^{-2},x^{-2})$ is at most its integral from
zero, $2/d$, by monotonicity. Thus every minimizing start is at most
$2/\eta$. Its individual mass is at least $\eta^2/4$, ruling out the
eventually periodic members of this fixed finite list for all sufficiently
large $m$. Consequently these minimizing histories are simple then.

For a simple path starting at an odd label with $m$ odd steps the largest
shortcut label is at most twice the largest odd label, since every even run
begins after an odd departure. Thus for every $\gamma>\gamma_0$ the maximum
odd height is $\gg_\gamma m^{1/\gamma}$, in particular eventually greater
than $m^{1/0.9353}$ on an escape by taking $\gamma<0.9353$. No estimate
here puts that height at a specified final date.

The period bound (8) in §5 of
[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_proof|L16198]]
therefore applies at $N=m$ to the first $m$ shortcut letters of every
minimizing history at any fixed positive peak level for all sufficiently
large $m$. The starting labels are bounded uniformly. For instance
$P\le m^{1-\gamma}$ with $0<\gamma<1$ gives $L\ge\gamma\log m-1$ in that
bound.
