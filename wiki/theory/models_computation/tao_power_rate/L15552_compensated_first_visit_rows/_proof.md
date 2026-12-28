---
name: theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_proof
desc: |
  A strict prefix gives a binomial count up to summable
  errors. Keep its linear fluctuation before taking absolute
  values. Compare negative lags at the reference date and
  cut again after the first step at multiples of three.
tags: []
sources: []
created: 2026-12-26T11:51:21Z
updated: 2026-12-26T11:51:21Z
---

# theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_proof

***

For [[theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_index|L15552]]
use the strict arrival estimates of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
We specify the estimates where used. All constants below
are absolute unless dependence is indicated.

## 1. The cut and its reciprocal masses

Call an arrival $T^l x=z$ strict if
$$
        T^{l-j}x>2^{j/16}z\qquad(1\le j\le l).
$$
Allow $l=0$. If $y$ is nonperiodic put $w=y$. If $y$ is
periodic, set its cycle starts aside and take each possible
last site $w$ outside the cycle with $Tw$ on it. In either
case $w$ is nonperiodic. The other cut sites are exactly
the $z$ visiting some such $w$ with
$$
           2^{j/16}T^jz\ge z\qquad(0\le j\le t_w(z)).
$$
A strict prefix to $z$ and the suffix of length $a_z=t_y(z)$
give a first visit. An earlier visit to $w$ would make $w$
periodic, and a path cannot enter a cycle and leave it.
Strictness before the cut and the weak inequalities after
it recover the earliest minimum uniquely. At a periodic
target the suffix includes all steps from $w$ to $y$.
For instance at two a cut through the target itself could
attach $2,1$ to $1,2$, which repeats two.

By `first_visit_minima`, for some $\eta>0$,
$$
           \sup_y\sum_{z\in Z_y,\ z>R}\frac1z
                         \ll R^{-\eta}\qquad(R\ge1),              \tag{7}
$$
including cycle starts. Thus even $\ln^2(2z)/z$ sums
uniformly, by dyadic intervals.

For a strict arrival with $h$ odd departures put
$U=z-3^h2^{-l}x$. We have $0\le U\le8$ and
$e^{-8}z\le z-U\le z$. Indeed the product for $1-U/z$
has one factor $(1+1/(3v))^{-1}$ per odd departure $v$.
By strictness the sum of $1/(3v)$ is at most
$1/(3z(2^{1/16}-1))<8/z$, using $25^{16}<2\cdot24^{16}$.
Now use $1-e^{-8/z}\le8/z$.

Let $W_l(h;z)$ sum $1/x$ over these strict arrivals and
$M_l(z)=\sum_h W_l(h;z)$. At a cycle start use only the
empty prefix, of mass $1/z$. Put $M_l(z)=0$ for $l<0$.
Below we use the following estimates for $l\ge0$.
$$
 \begin{aligned}
 M_l(z)&\asymp c_z(l)/z,\qquad
 c_z(l)=
 \begin{cases}
   [l=0]&\text{cycle start},\\
   1&\text{other unit},\\
   2^{-l}&3\mid z,
 \end{cases}\\
 M_l(z)&\longrightarrow M_\infty(z),\qquad
 \sum_{z\in Z_y}M_\infty(z)=\kappa p(y).                        \tag{8}
 \end{aligned}
$$
In particular the full reciprocal first-visit row
$\sum_z M_{H-a_z}(z)$ is bounded uniformly in $y,H$.

To prove (8), first consider the ordinary strict prefixes.
By `strict_bands_measure` the offset measures on strict
arrivals with weights $3^h2^{-l}$ converge weakly at fixed
$z$ to a measure $B_z$ of uniformly bounded mass. Its mass
is bounded below by an absolute positive constant at every
unit. This follows there by taking the interval $(0,1/4)$.
Testing against
$$
         A_z(U)=1/\max(z-U,e^{-8}z)
$$
gives $M_\infty(z)=\int (z-U)^{-1}\,dB_z(U)$.
The bounds on $z-U$ hold also on the limiting support.

Let $p_j$ be the fair binomial distribution on $j$ bits,
and set $W_{-1}=0$. By `strict_bands_variation` the count
errors satisfy for every $P>0$
$$
 E_j=W_j-p_1*W_{j-1},\qquad
 \|E_j\|_1\ll_P (1+j)^{-P}/z,\qquad
 W_l=\sum_{j=0}^l p_{l-j}*E_j.                                  \tag{9}
$$
Indeed $A_z$ has supremum plus variation at most $2e^8/z$
on $[0,8]$ and $3^h2^{-l}A_z(U)=1/x$ on the row.
This bounds variation in the count after testing the
offset. Summing (9) over counts gives uniform convergence
of $zM_l(z)$ to $zM_\infty(z)$. The all-even word gives
the lower bound for the bounded lengths left at units.
For $3\mid z$ only that word occurs.

For a cycle start put $M_\infty(z)=0$. The density identity
in (8) is the total mass calculation of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|L14158, A measure at the first visit]]
when $3\nmid y$. The size law `strict_size_law` there
assigns $M_\infty(z)/\kappa$ to each strict part, with
$O(X/z)$ starts through $X$ before taking the limit.
Thus (7) permits summation and the finite cycle costs no
density. For $3\mid y$ the visitors are just the doublings
of $y$, the only cut is $y$, and both sides vanish.

## 2. Fluctuations of the strict prefix

Write $V=h-l/2$. With sums over a strict prefix row,
$$
 \begin{aligned}
 \left|\sum V/x\right|&\ll1/z,&
 \sum V^2/x&\ll(l+1)/z,\\
 \sum |V|/x&\ll\sqrt{l+1}/z,&
 \sum |V|/x&=\sqrt{l/(2\pi)}\,M_\infty(z)+o_z(\sqrt l)
                         \quad(l\to\infty).                      \tag{10}
 \end{aligned}
$$
For an error at date $j$ and count $h'$ in (9), the
translated binomial has mean displacement $h'-j/2$ and
second moment about $l/2$ at most $(l+j^2)/4$. Sum
against the absolute errors to obtain the first two
bounds. The third follows by Cauchy-Schwarz.

For the last formula, replacing the first $j$ fair bits
by $h'$ changes absolute deviation by at most $j$.
Hence the absolute sum differs by $O(1/z)$ from
$M_l(z)$ times the mean absolute deviation of $p_l$.
For $l>0$, summing on the upper half and telescoping
$(2h-l)\binom lh=l(\binom{l-1}{h-1}-\binom{l-1}h)$
gives that mean as
$$
 l2^{-l}\binom{l-1}{\lfloor l/2\rfloor}
   =\frac l2\,4^{-n}\binom{2n}n,\qquad n=\lfloor l/2\rfloor .
$$
For completeness put $I_j=\int_0^{\pi/2}\sin^j u\,du$.
Integration by parts gives $j I_j=(j-1)I_{j-2}$ for $j\ge2$.
Thus $I_{2n}=(\pi/2)4^{-n}\binom{2n}n$ and
$I_{2n}I_{2n+1}=\pi/(2(2n+1))$. Since $I_{2n+2}\le I_{2n+1}
\le I_{2n}$ the ratio $I_{2n+1}/I_{2n}$ tends to one.
This proves (10). The empty cycle prefixes satisfy the
same estimates directly.

## 3. The error before and after taking absolute values

We have
$$
 b=\kappa\epsilon-\ln\cosh(\epsilon\ln3/2)
   =\kappa\epsilon+O(\epsilon^2).
$$
In each contributing part $l=H-a_z=d-g_z\ge0$. Replacing
$x^{-\epsilon}$ in $F$ by $e^{-bl}$ gives $B$ exactly.
The displacement in the exponent is
$$
 bl-\epsilon\ln x
   =(b-\kappa\epsilon)l+\epsilon V\ln3-\epsilon\ln(z-U).
$$
Both $x^{-\epsilon}$ and $e^{-bl}$ are at most
$e^{-c\epsilon l}$ for some absolute $c>0$ at small
$\epsilon$, by $x\ge2^{l/16}z$. Taylor's formula uses
the larger endpoint exponential as a bound for the second
derivative. By (10) the sum of the absolute remainders
over this part is at most a constant times
$$
 \frac{e^{-c\epsilon l}}z
       \left(\epsilon^2(l+\ln^2(2z))+\epsilon^4l^2\right).
$$
This sums to $O(\epsilon)$ by (7). The first and last
terms of the displacement cost $O(\epsilon)$ in total
after multiplication by $e^{-bl}/x$, using (7) and (8).
Consequently
$$
 F(x)=B(x)+J(x)+R(x),\qquad
 J(x)=e^{-b(-d)_+-bl}\epsilon V\ln3/x,\qquad
 \sum|R(x)|\ll\epsilon .                                        \tag{11}
$$
The signed first moment in (10) gives
$|\sum J(x)|\ll\epsilon$, proving the signed assertion.

At fixed $m,z$ the lags $g_z$ are bounded over all $i$
where defined. With an eventual cycle there are only
finitely many targets. Otherwise the targets are distinct.
After $z$ visits one target, its first date at each
successor increases by one, since an earlier visit would
force a repeat. Here $r=i$.

For $a_z\le H$ we have
$$
 e^{-bd_+}|e^{bg_z}-1|\le\min(1,b|g_z|).                        \tag{12}
$$
For $g_z\ge0$ use $d\ge g_z$, and for $g_z<0$ drop the
outer exponential. Thus for $z\le R$ the sum of $|B(x)|$
is $O_{m,R}(\epsilon)$. For $z>R$ the sum of $|J(x)|$
is $O(\sqrt\epsilon R^{-\eta})$ by (7) and (10).
The difference between $|B+J|$ and $|B|+|J|$ costs at
most twice the smaller absolute value. First let $\epsilon$
decrease, then let $R$ grow. This gives
$$
               A=Q+\sum |J(x)|+o_m(\sqrt\epsilon).
$$

For fixed $z$ the contribution of $|J|/\sqrt\epsilon$ is
$$
     \ln3\, e^{-\kappa t}\sqrt{t/(2\pi)}\, M_\infty(z)+o_m(1)
                 \qquad(t=\epsilon d_+),                       \tag{13}
$$
where the error here may also depend on $z$. If $l$ is
bounded or negative, $d_+$ is bounded and both terms tend
to zero, including when the prefix is absent. For
$l\to\infty$ we have $d>0$, $\epsilon l=t+O_{m,z}(\epsilon)$.
Apply (10) and $b/\epsilon\to\kappa$. When $t\to\infty$
both terms vanish by exponential decay. This proves
uniformity in $i,H$ at fixed $z$. Each side is bounded by
a constant times $1/z$, so (7) and (8) give (2).

## 4. Suprema and compensation

For $H\le r$ all terms of $L$ are nonpositive and $Q=|L|$.
At $H>r$ only cuts with $a_z<r$ can give negative terms.
Their masses $M_{H-a_z}(z)$ are at most a constant times
$M_{r-a_z}(z)$ by (8). No negative cycle term survives.
The damping is at most one. Thus
$$
          Q(i,H)\le |L(i,H)|+O(|L(i,r)|).
$$
In particular $\sup Q\asymp\sup |L|$. By (2),
$\sup Q\ll\Sigma_m+\epsilon$. At $H=0$, fix $y=m$ for
$m>1$ and $y=T1=2$ for $m=1$. The sole term has magnitude
$(1-e^{-br}y^{-\epsilon})/y\gg_m\epsilon$.
This gives the first comparison in (3).

For the second choose any fixed unit on the orbit. Such a
site occurs since the first odd departure produces one.
Now $p(y)>0$ by L14158. Take $H=r+\lfloor1/\epsilon\rfloor$
in (2) to see $\Delta_m\gg_m\sqrt\epsilon$. Together with
$|A-Q|\ll\sqrt\epsilon$ from (11) this proves the comparison.
By (7), (8), and (12), truncating at fixed $z$ gives
$\sup Q\to0$. The same truncation works uniformly over
component minima, since each retained $z$ determines
the only possible $m$ in that family. The upper errors
$|S-L|\ll\epsilon$ and $|A-Q|\ll\sqrt\epsilon$ are absolute.

Multiplying $F$ by $e^{bd_+}$ gives the first difference
in (1), since $y-Y=Gx$. The multiplier is bounded for
$\epsilon d\le C$. For the second difference multiply by
$D^s$ and use $|D^s-D|\le\epsilon$ on $[0,1]$ with the
uniform reciprocal bound in (8).

Only a periodic $y$ permits repeats. Let its period be $P$
with $q$ odd departures in a lap. The lap has positive
offset, so $\rho=3^q2^{-P}<1$. Each extra lap multiplies
the ordinary tilted weight in (1) by $\rho^s\lambda^{-P}$
and the comparison weight by $\rho$. For the fixed cycle
both factors are at most a common $\rho'<1$ at small
$\epsilon$. Group visits by their number $j$ of extra
laps. The first-visit comparisons apply at $H-jP$ when
nonnegative, with a bound $O_C((\rho')^j)$ for the two
masses after restoring laps. For fixed $j$ the factors
converge to each other. Summing proves the extension.

In contrast, take $m=y=x=1$ and even $H$ with
$\epsilon H\to1$. The gap weight tends to $e^\kappa$
against one. For failure of arbitrary-start uniformity take
$m=2^j$, $i=j$, $y=1$, and $H=0$. Then $A=1-e^{-bj}$.

## 5. Which lags are measured

Fix $m$. Suppose $\sup Q=O_m(\epsilon^\alpha)$ with
$0<\alpha<1$. Take $\epsilon=1/R$ and
$H=r+\lceil2R\rceil$ for large $R$. All noncycle unit
cuts with $R\le|g_z|<2R$ occur, with (12)'s left side
bounded below by a positive constant and reciprocal mass
$\gg1/z$. Cycle lags are bounded. Sum over dyadic bands
to get the right side of (4). For $\alpha=1$ take any
finite selection of noncycle unit cuts at one $i$ and
fix $H$ large enough to include all of them. Divide by
$b$ and send $\epsilon$ to zero. Each factor divided by
$b$ tends to $|g_z|$, and (8) bounds each mass below by
a constant times $1/z$. This proves (5), uniformly in $i$.

We show that adding multiples of three preserves both
conditions. Those equal to $w$ have bounded lags for this
$m$. On escape only finitely many targets precede the
first odd departure or equal its starting site, and later
targets are units. With an eventual cycle only finitely
many $w$ occur.

For every remaining multiple of three $z$, the first
inequality after the cut forces $z$ odd. Cut the path from
$u=Tz$ to $w$ again, at a unit $v$ after $l$ steps.
Then $v\in Z_y$ and
$$
        g_z=g_v+l+1,\qquad
        u\le2z\le2^{1+(l+1)/16}v .
$$
The path into $v$ is strict, so $3^h2^{-l}u\ge e^{-8}v$
and
$$
           h\ge \frac{15l}{16\log_2 3}-O(1).
$$
The slope exceeds $1/2$. For fixed $v,l$ the sum of $1/z$
here is $O_P((1+l)^{-P}/v)$ for every $P>0$. Indeed
$z\mapsto u$ is injective and $1/z\le2/u$. In (9) at $v$,
error dates $j>\delta l$ give the asserted bound by
summation with exponent $P+2$. For $\delta>0$ sufficiently
small the earlier translates require a binomial excess
$\ge c l$ for all large $l$ and some $c>0$. This costs
$O(e^{-c' l})$ by the exponential moment bound
$\cosh(a/2)^{l-j}\le e^{la^2/8}$ with small fixed $a>0$.

For $|g_z|\ge R$, either $l+1\ge R/2$ or $|g_v|\ge R/2$.
Summing first in $l$ and using (7) proves the tail
assertion for all cuts. Weighting the same bound by
$|g_v|+l+1$ proves the first moment assertion.

Conversely a tail bound for all cuts gives
$\sup Q\ll_m b^\alpha$ by (8) and (12). Indeed summing
over $2^j\le |g_z|<2^{j+1}$ costs at most
$$
       O_m\left(\sum_{j\ge0}2^{-\alpha j}\min(1,b2^{j+1})\right)
                  =O_m(b^\alpha)
$$
for $0<\alpha<1$. A bounded first moment gives $O_m(b)$
directly. This proves the rate tests by (3).

## 6. Polynomial bounds on all relative dates

If (6) holds, a cut with $|g_z|\ge R$ has
$z\ge(R/K)^{1/B}$. By (7) the full tail has some positive
power, uniformly when $K,B$ are common. The upper bounds
in Sections 3 to 5 give a positive power for both suprema.

Conversely a positive power for $\Sigma_m$ implies one for
$\Delta_m$ by the bound on $\sup Q$ in Section 4. This
implication is uniform over component minima. Given
$\Delta_m\ll\epsilon^\alpha$ and any visitor $x$, put
$H=t_y(x)$ and take $\epsilon=1/|d|$ for large $|d|$.
If $|d|$ exceeds a sufficiently large multiple of $\ln(2x)$
then $x^{-\epsilon}$ is close enough to one that
$x|F(x)|$ is bounded below by an absolute positive constant,
since $b|d|\to\kappa$ for either sign. Thus
$1/x\ll |d|^{-\alpha}$. The remaining lags are already
$O(\ln(2x))$ or bounded, giving (6) in every case.
