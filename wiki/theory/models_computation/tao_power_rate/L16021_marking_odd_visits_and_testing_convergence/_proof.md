---
name: theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_proof
desc: |
  Remove marks on the strict prefix by summing the variation
  between adjacent mark numbers. For head marks, estimate the
  delay tail at two different scales and iterate.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_proof

***

For [[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_index|L16021]] use the notation
of the statement. We use [[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
for both maps, uniformly for $1/16\le a\le53/256$.
At a head $v$ it gives
$$
 A_i(v)\ll1/v,\qquad
 |A_i(v)-w_v|\ll_P(1+i)^{-P}/v,\qquad
 \sum_{v>Y}1/v\ll Y^{-\eta}                                  \tag{8}
$$
for each $P>0$, some $\eta>0$, and $Y\ge1$. Sums in $v$
are over heads. We have $\sum_v w_v=\kappa$ and
$w_v\gg 1/v$ if $3\nmid v$. All odd return images are
prime to three, also for the changed return to $1819$.
From any start pass through one odd departure, then take
a first tilted minimum. This gives a head prime to three
of the same type, proving positivity whenever that type
occurs. In particular $b\ge w_1>0$.

## 1. Two estimates for mark dates

On any fixed path write $p_t$ for its marking probabilities,
all in $[0,1/2]$, and $\pi_t(k)$ for the probability of $k$
marks strictly before $t$. The probability that mark $r$
occurs at $t$ is $f_r(t)=p_t\pi_t(r-1)$, the contribution
to the coefficient at date $t$ before reciprocal weighting.
We use
$$
 \sup_t\pi_t(k)\ll(k+1)^{-1/2},\qquad
 \sum_{t\ge0}|f_{r+1}(t)-f_r(t)|\ll r^{-1/2}.                \tag{9}
$$
For the first bound activate each visit independently with
probability $2p_t$ and toss an independent fair coin on
activation. Conditional on $m$ activations, the probability
of $k$ successes is zero for $m<k$, and otherwise at most
the central binomial mass $O((1+m)^{-1/2})$.

At each $t$ the mass sequence is log-concave with interval
support. Indeed the Bernoulli update replaces $a_k$ by
$(1-p)a_k+p a_{k-1}$, with the old sequence extended by
zero. In the log-concavity difference the coefficient of
$p(1-p)$ is $a_ka_{k-1}-a_{k+1}a_{k-2}\ge0$ by ordered
ratios, and the other terms are nonnegative by induction.
Once $\pi_t(r)\ge\pi_t(r-1)>0$, the same comparison holds
one place to the left, so the update preserves it.
Before this happens the value at $r$ cannot decrease,
and afterwards it cannot increase. Hence the absolute
variation of $\pi_t(r)$ in $t$ is at most twice its
supremum. Its increments are $f_r(t)-f_{r+1}(t)$, proving
(9). Every use of (9) holds the entire table fixed.

We will also use concentration of a sum of $m$ independent
Bernoulli trials. At distance $s\ge0$ on either side of
the mean each tail is bounded by $\exp(-2s^2/m)$ for
$m\ge1$. Indeed the second derivative of each log moment
generating function is a tilted Bernoulli variance at most
$1/4$. Center, integrate twice, and use the exponential
moment with parameter $\pm4s/m$.

## 2. The cutoff and the strict prefix

An odd predecessor $x$ of $y$ satisfies $2^g y\le4x$ for
some $g\ge1$, with at most one $x$ per gap $g$. In the
altered rule the new gap-one parent of $1819$ has no
competitor since $2\cdot1819-1$ is prime to three.
Thus
$$
 \sum_{Ux=y}x^{-1/2}\le2y^{-1/2}\sum_{g\ge1}2^{-g/2}
 <5y^{-1/2}.                                                  \tag{10}
$$
For $p(y)\le C/y$, including all odd starts adds at most
$C 2^{-6n}5^n\sum_{y\ge1}y^{-3/2}$ over all coefficients
by (10) iterated to depth $n$.

Cut at the first tilted minimum $v=x_i$. For $j<i$ the
strict comparison to that minimum gives
$x_j>2^{a(i-j)}v$ because each odd return takes at least
one shortcut. When $i>n$, the contribution to rank $r$
is bounded in sum norm by
$$
 \sum_v\sum_{i>n} A_i(v)\frac{C2^{-a(i-n)}}v\,
 O(r^{-1/2})\ll_C r^{-1/2}
$$
using (9) before date $n$.

When $i\le n$, the expected number of marks before the cut
is at most $B=C\sum_{j\ge1}2^{-aj}$. The chance of at least
$\ell$ such marks is at most $B^\ell/\ell!$ by summing
over subsets. Write $f_{v,r}$ for the date probabilities
starting at $v$, with $f_{v,r}=0$ at nonpositive ranks.
Given $\ell$ marks before the cut, rank $r$ must occur at
suffix rank $r-\ell$. Replacing that rank by $r$ costs at
most
$$
 \frac{C_1}v\sum_{\ell\ge1}\frac{B^\ell}{\ell!}
    \sum_{t=0}^n|f_{v,r-\ell}(t)-f_{v,r}(t)|
 \ll_C\frac{1}{v\sqrt r}                                      \tag{11}
$$
for each $v$. Here (8) bounds the reciprocal mass for
each $i=n-t$. The endpoint for either summand is $U^tv$,
so the estimate holds in sum norm. For $\ell\le r/2$
telescope (9) at cost $O(\ell/\sqrt r)$, and for larger
$\ell$ bound the inner sum by two. The prefix law need
not be the same for different cuts.

After summing (11) over heads, replace $A_i(v)$ by $w_v$
at cost $O(r^{-1/2})$ by (8) and the point bound in (9).
The remaining terms for $v$ are the date probabilities
from zero through $n$ multiplied by $w_v$, placed at their
endpoints. This proves (1).

## 3. Two ranks and the delay at one

For $p(y)=1/(3y+1)$ the mean number of marks through $n$
divided by $n$ tends to $1/4$ on a hit, and to the cycle
average in $(0,1/10]$ on another cycle. On escape all
sites are distinct, so the mean is $O(\ln(n+2))$ by
ordering them. Concentration on cycles and Markov's
inequality on escape give the two limiting probabilities
for each head in (2). Sum against $w$ by dominated
convergence and apply (1).

We record a stronger reciprocal bound. On the odd segment
strictly before first reaching one, or on a path escaping
to infinity,
$$
                 \sum_i 1/x_i\ll1.                           \tag{12}
$$
There is no repeated shortcut site before hitting one
or on escape. Both kinds of path follow the original
rule, since reaching $1201$ under $F$ would force the
cycle in Section 5.
In $[2^h,2^{h+1})$ discard the starts among the last $h+1$
odd sites of a finite segment, at cost at most
$(h+1)2^{-h}$ in reciprocal weight. Also discard sites with
more than $3h/5$ odd departures in the next $h$ shortcuts.
The latter have total reciprocal weight $O(e^{-c h})$
for some $c>0$. Indeed each parity word occurs once in the
octave, since changing a start by $2^j$ preserves its
first $j$ parities and changes its $j$th image by a
power of three, flipping the next parity.
Apply the binomial bound from Section 1.

The remaining $h$-step images are distinct sites of the
same simple path. With $J$ odd departures the affine formula
bounds such an image by $3^J2^{-h}(x_i+2^h)$, by expanding
the additive terms. Thus at most $3\cdot3^{3h/5}$ sites
remain in the octave. Sum the two discarded weights and
$3(3^{3/5}/2)^h$ over $h\ge0$ to obtain (12).

For $r\ge n/8$ a head missing one has exponentially small
chance to reach $r$ marks by $n$, since every trial has
probability at most $1/10$. On a hit use (12) and the
subset bound of Section 2 to delete all pre-hit marks.
If $\tau(v)>n$ the whole probability has a factorial tail.
Otherwise the chance of at least $r$ pre-hit marks still
has a factorial tail. For $\ell<r$ deleted marks sum (9)
over the suffix at one as in (11). The change in probability
through $n$ is $O(r^{-1/2})$ uniformly in $v$. The remaining trials start on arrival,
so success means $S_r\le n+1-\tau(v)$. This gives (3).

## 4. A linear range of low ranks

Use the head table and for either $X=H,D$ let $f_{v,r}(t)$
be the law of the date of mark $r$ or stamp $8r$ from $v$.
For stamps this is a point mass. No head precedes the cut
since a smaller tilted value is still to come. Consequently
$$
 X_{n,r}=\sum_v\sum_{i=0}^n A_i(v)f_{v,r}(n-i)
                          +O(e^{-c n}).                      \tag{13}
$$
Indeed, for $v>2^n$ the omitted mass is
$O((n+1)2^{-\eta n})$ by (8). For smaller heads it is at
most $2^{-6n}\sum_{i=0}^n5^i\sum_{v\le2^n}v^{-1/2}$ by
(10). In (13) each head contributes $O(1/v)$ since a
specified rank has at most one date.

Formula (13) also holds in sum norm by endpoint, putting
each term at $U^{n-i}v$. On odds put
$$
 Z(y)=\min_{\ell\ge0}(a\ell+\log_2 U^\ell y),\qquad
 \Delta(y)=a+Z(Uy)-Z(y).
$$
By $Z(y)=\min(\log_2 y,a+Z(Uy))$ the increment is
nonnegative and can be positive only if $Z(y)=\log_2 y$.
Then $y$ is a shortcut head. Indeed after $t$ shortcuts
with $j$ odd departures the site is at least $U^j y$
and $t\ge j$. On this support
$\Delta(y)\le a+\log_2(Uy/y)\le a+\log_2(5/3)<1$.
Here the growth bound follows at $y=1$, at unchanged
$y\ge3$, and directly at $1201$.
Hence $8p(y)\ge\Delta(y)$. Telescoping gives
$$
 \sum_{t<m}8p(U^t v)\ \ge\ am-\log_2 v.
$$
Therefore each fixed rank is reached almost surely by
concentration as $m$ grows. For $m=\lceil n/2\rceil$ and
$v\le2^{n/128}$ the right side is at least $3n/128$ by $a\ge1/16$.
All constants here are uniform in $a$. This supplies
stamp $8r$ before $m$ for $r\le n/512$.
For marks it gives mean at least $3n/1024$, so the chance
of failing to reach $r$ before $m$ is exponentially small.
Larger heads cost exponentially little by (8). For $t<m$
one has $i=n-t\ge n/2$ and may replace $A_i(v)$ in (13)
by $w_v$ at cost $O_P(n^{-P})$ using (8) and
$\sum_t f_{v,r}(t)\le1$. All these errors hold in sum
norm by endpoint. Extending the date law through all
$t\ge0$ gives the first line of (4), including its
endpoint version.

At $r/n\to s\in(1/8,1/2)$ a missing head cannot give
$8r$ stamps by $n$ for large $n$, and its chance of
$r$ marks by $n$ tends to zero exponentially. For a fixed
hitting head, each visit from the hit on gives four stamps
or a fair trial. Take $2s<1-\epsilon<1$. The specified
rank occurs by $(1-\epsilon)n$ with probability tending
to one. Thus the head contributes $w_v+o(1)$ by (8).
The bound $O(1/v)$ permits summation, proving (4).
Equation (6) follows since the two larger ranks are in
this range. Positivity of every type present and $b>0$
give the equivalence.

## 5. What survives a change at one site

For the changed rule, iterating the odd return from $1201$
gives the following odd sites before returning to $1201$.
$$
 \begin{aligned}
 &1201,1819,2729,2047,3071,4607,6911,10367,15551,\\
 &23327,34991,52487,78731,118097,88573,33215,49823,\\
 &74735,112103,168155,252233,189175,283763,425645,\\
 &159617,119713,89785,67339,101009,75757,28409,21307,\\
 &31961,23971,35957,3371,5057,3793,2845,1067,1601 .
 \end{aligned}
$$
The binary valuations of the odd numerators sum to $65$.
All shortcut sites are at least $1067$. The first two
after $1201$ exceed it, and $2^3 1067^{16}>1201^{16}$,
so $1201$ is an $F$-head. For $T$ the odd sites through
first reaching one are
$$
 \begin{aligned}
 &1201,901,169,127,191,287,431,647,971,1457,\\
 &1093,205,77,29,11,17,13,5,1 .
 \end{aligned}
$$
This takes $18$ odd returns and $39$ shortcuts. Every
changed cycle site therefore reaches one under $T$ in
at most $65+39$ shortcuts, and $2^{104/16}<1067$. At
$a=1/16$ no such site is a $T$-head.

Every $T$-head remains an $F$-head. The tests through
first visiting $1201$ agree, and from there the changed
tilted values stay above or at the value there. Let
$B_i^S(y)$ sum reciprocal odd starts with first visit
to $y$ at odd date $i$ under rule $S$. A first visit to
$1201$ has the same date for both maps. Thus
$$
 B_i^F(1201)= B_{i+18}^T(1)-B_{i+18}^F(1).
$$
By L16020 (3) the left side tends
to the weight under $F$ of heads reaching $1201$, at least
the term $w^F_{1201}>0$ since $3\nmid1201$. The right side
tends to $b_T-b_F$.
Also $b_F\ge w^F_1>0$.

At $a=1/16$, when the original table is used along $F$
there are still no pre-cut marks or stamps. On each fixed head
eventually reaching $1201$ only finitely many dates
can contribute, since the entire altered cycle is
unmarked. On each other head both tables coincide along
the whole future. Apply (13) and domination by $O(1/v)$.
All three ranks grow, so the first entry loses exactly
$b_T-b_F$ and the other two lose zero.

The summation issue is already visible in the finite
polynomial for $H$. At ranks $j,j+k,j+2k$ write
$a_x,c_x,d_x$ for the path coefficients including the
weight, of respective totals $A,C,D$. Then
$$
 \frac C{\sqrt{AD}}-1=
 \frac{\sum_x(c_x-\sqrt{a_xd_x})}{\sqrt{AD}}
 -\frac12\sum_x\left(\sqrt{a_x/A}-\sqrt{d_x/D}\right)^2 .
$$
The totals are positive by the path at one, and the first
term on the right is nonnegative by Section 1. The second
term can dominate it. Even the sum of two equally weighted
constant schedules with probabilities $1/2,1/8$ and
$n=10$ has coefficients proportional to
$\binom{10}i(4^{11}+7^{10-i})$. At degree two the square
is smaller than the product at degrees zero and four.
This example concerns addition of schedules. The changed
map above gives the limiting obstruction for actual paths.

## 6. Comparing the two kinds of ranks

Return to the map's own heads. On a hitting head $v$ let
$m(v)$ count the head visits strictly before the first
visit to one. Put
$$
 d_*(v)=\tau(v)-m(v)/4,\qquad
 d(v)=\lceil d_*(v)\rceil=\tau(v)-\lfloor m(v)/4\rfloor .
$$
Set both to infinity on misses. Since $m(v)\le\tau(v)$
we have $3\tau(v)/4\le d_*(v)\le\tau(v)$. For $8r>n+1$
stamp $8r$ can occur by $n$ only at or after arrival
at one. From a head reaching one by $n$ its date is
$2r-1+d(v)$. Conversely $d(v)\le n+1-2r$ implies
$\tau(v)\le4d(v)/3<n+1$. Hence (13) gives
$$
 D_{n,r}=\sum_{d(v)\le n+1-2r} A_{n+1-2r-d(v)}(v)
                +O(e^{-c n}).                               \tag{14}
$$

Take $r=j+k$ or $j+2k$. Write $u=A$ or $B$ respectively,
now using
$$
 A=763/1280,\qquad B=251/1280,\qquad n-2r=un+O(1).
$$
Replacing $A_i(v)$ by $w_v$ in (14) costs an absolutely
summable error in $n$ by (8), since each $i$ at a given
$v$ occurs for boundedly many $n$. The result is
$\sum_v w_v[d_*(v)\le n+1-2r]$.

For $H$ the same replacement in (13) has absolutely
summable error as well. By (8) it suffices to prove
$$
 \sup_{i,v}\sum_{n\ge\max(i,512)}
            f_{v,r(n)}(n-i)<\infty .                         \tag{15}
$$
Before hitting one the upper tail costs exponentially
little in $n$, since $r(n)=sn+O(1)$ with $s=(1-u)/2>1/8$.
For later dates condition on the pre-hit count $\ell$.
Let $Y_t$ be the number of successes in the first $t$
fair trials after and including arrival. With
$t=n-i-\tau(v)\ge0$, a mark of the required rank at
$n-i$ needs $Y_t=r(n)-1-\ell$. Thus $Y_t-st$ lies in an
fixed-width interval whose center depends
on $i,\tau(v),\ell$. The expected number of visits to
any such interval is uniformly bounded. Restart at first
entrance, conditioning on its date and history. A return
after $h$ further trials requires that the fresh count
minus $sh$ have absolute value at most the width. Since
$s<1/2$, the resulting tail probabilities are summable.
This proves (15).

After the replacement the answer for $H$ is the
$w$-weighted probability of at least $r$ marks by $n$.
For $\tau(v)\le n$ the mean count through $n$ is
$(n+1-d_*(v))/2$. By concentration the error in replacing
the probability by $[d_*(v)\le n+1-2r]$ is
$$
                  O(\exp(-c(un-d_*(v))^2/n)).
$$
For $\tau(v)>n$ the indicator vanishes and the upper
tail costs $O(e^{-c n})$. For a fixed finite delay
$D=d_*(v)$, the displayed error is exponentially small
in $n$ outside $D/(2u)\le n\le2D/u$. Inside, the sum
of the Gaussian over $n$ is $O(1+\sqrt D)$ by comparison
with the integral. The factor $1/\sqrt n$ therefore
bounds the weighted sum uniformly, including bounded
$D$. Summing in $v$ proves (5). The claim for the two
determinants follows by (4) at low ranks and boundedness
of all the entries from (13).

## 7. The delay tail forced by an eventual bound

Define $V(x)=\sum_{d_*(v)>x}w_v$. For $x>L>0$ we have
$$
 \sum_{d_*(v)>x}\frac1v\ll V(x-L)+e^{-cL}.                   \tag{16}
$$
Indeed for each $v\ne1$ let $z(v)$ be the next head and
$h(v)$ the odd duration to it. On a hit,
$d_*(v)=d_*(z(v))+h(v)-1/4$ since $v$ contributes just
one pre-hit head before $z(v)$. On a miss the next head
also misses. The odd gap is at most the shortcut gap, so
L16020 (6) gives
$$
             \sum_{v:z(v)=z}\frac{e^{c h(v)}}v\ll1/z.
$$
Gaps above $L$ therefore contribute $O(e^{-cL})$ by (8).
For smaller gaps the next head has delay above $x-L$ and
is prime to three, so $1/z\ll w_z$. This proves (16)
including the incoming heads divisible by three, whose own
limiting weights vanish.

Write $O_\infty$ for an error $O_P(n^{-P})$ for every
$P>0$. Keep $u=A,B$ and the corresponding $r$ as in
Section 6. Put $L=n^{2/3}$ and let $h_u$ be the sum
against $w$ of the probabilities of fewer than $r$ marks
through $n$. Then
$$
 \begin{aligned}
 V(un+L)-O_\infty &\le h_u\le V(un-L)+O_\infty,\\
 |\kappa-H_{n,r}-h_u|&\ll n^{-1/2} V(un-3L)+O_\infty .
 \end{aligned}                                                \tag{17}
$$
The first line follows from the mean in Section 6 and
concentration outside the band of width $2L$. A head
hitting after $n$ has $d_*\ge3(n+1)/4$ and exponentially
small probability of reaching the rank by $n$.

For the second line replace the rows in (13). At
$i\ge L/2$ the cost is $O_\infty$ by (8). For $i<L/2$
and $d_*\le un-2L$ the head has already hit by $n-i$
since $\tau\le4d_*/3$ and $4u/3<1$. The mean strictly
before the last trial is
$(n-i-d_*)/2\ge r+L/2$ for large $n$, so the probability
of that mark date is $O_\infty$. For all remaining
heads use (9) to bound that probability by $O(n^{-1/2})$,
sum $|A_i(v)-w_v|$ over $i$ at cost $O(1/v)$, and apply
(16) at $x=un-2L$. This gives (17).

Assume $(M_n(H))_+\ll n^{-\lambda}$. By (6), $b=\kappa$
and $V(x)\to0$. Equations (4) and (17) give
$$
 M_n(H)=\kappa(2h_A-h_B)-h_A^2+
       O(n^{-1/2}V(Bn-3L))+O_\infty.
$$
It follows that
$$
 (2-h_A/\kappa)V(An+L)
 \le(1+O(n^{-1/2}))V(Bn-3L)+O(n^{-\lambda}).
$$
For large real $x$ take the largest integer $n$ with
$An+n^{2/3}\le x$. Then $n\asymp x$, and with $q=B/A$
there is a constant $K>0$ such that
$Bn-3L\ge qx-Kx^{2/3}$. By monotonicity,
$$
 V(x)\le (1/2+o(1))V(qx-Kx^{2/3})+O(x^{-\lambda}).           \tag{18}
$$
First enlarge the coefficient to $3/4$ and decrease the
argument to $qx/2$. Choose $0<\delta<\min(1/2,\lambda)$
with $(3/4)(q/2)^{-\delta}<1$. Multiplying by $x^\delta$
and iterating gives $V(x)\ll x^{-\delta}$ by the geometric
series bound. Thus $h_A\ll n^{-\delta}$ by (17), and the
coefficient in (18) is $1/2+O(x^{-\delta})$.

Now let $x_0=x$ and $x_{i+1}=qx_i-Kx_i^{2/3}$ until
$x_m$ first crosses below a fixed large threshold.
All ratios through the crossing lie in $[q/2,q]$.
Reading backwards from $m$ shows $\sum_{i<m}x_i^{-a'}$
is bounded for every fixed $a'>0$. Thus $x_i\asymp q^i x$
throughout, by multiplying the ratios relative to $q$
and using $a'=1/3$. Similarly products of the first $i$
coefficients in (18) are $O(2^{-i})$ by $a'=\delta$.
Consequently $q^m x\asymp1$ and
$$
 V(x)\ll2^{-m}+x^{-\lambda}\sum_{i<m}(q^{-\lambda}/2)^i.
$$
As $q^\beta=1/2$, the three cases $\lambda<\beta$,
$\lambda=\beta$, and $\lambda>\beta$ give the claimed
bound for $V$. Use (16) with $x=3t/4$ and $L=x/2$ to
transfer it to $P(t)$. Conversely $V(x)\ll P(x)$ by (8)
and $d_*\le\tau$, so the second implication of (7)
follows from (17) and (4).
