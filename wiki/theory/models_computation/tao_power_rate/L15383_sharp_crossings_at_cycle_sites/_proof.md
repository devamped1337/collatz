---
name: theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_proof
desc: |
  First visits resolve the phase at each cycle site. Consecutive
  product intervals at a strict arrival cut give a summable bound
  over cycles. Averaging and rounding give the rational windows.
tags: []
sources: []
created: 2026-12-26T10:17:02Z
updated: 2026-12-26T10:17:02Z
---

# theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_index|L15383]].
We apply the interval law for first visits at fixed odd depth
to each odd cycle site. A separate bound from strict arrivals
allows us to sum the limits over different cycles.

## Products and basins

Write $J_h(x)$ for the count of odd sites at shortcut dates
$0,\ldots,h-1$. Multiplying the step ratios gives
$$
 T^h x=2^{-h}3^{J_h(x)}x Q_{J_h(x)}(x).
$$
This includes even $x$, with the product beginning at its odd
part. In a lap starting at $y\in C_o$ we have $Q_p(y)=e^L$,
where $L=l\ln2-p\ln3>0$. Every cycle has an odd site. After
one odd departure the orbit is prime to three, so $C_o$
consists of integers prime to six.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a,b)]]
the density of each invariant set equals its mass for a single
probability on the positive integers. Here invariant means that
$x$ belongs exactly when $Tx$ does. Every nonempty such set
has positive mass. Indeed start in it after one odd departure
and take the state $z$ at the first minimum of
$2^{h/128}T^h x$ from this new start $x$. The minimum exists
since the tilted values tend to infinity. An even site would
give a smaller value one step later. Thus $z$ is prime to six
and is its own first minimum, so has positive mass by (a).
For each invariant set its relative density on odds agrees
with this density. Doubling maps the members through $X/2$
bijectively to the even members through $X$.

The basins are disjoint, and their union is the set of bounded
orbits. The remaining orbits escape since they never repeat a
positive integer. Thus $\sum_C d_C\le1$ is the density of
bounded orbits, with equality to one exactly in the absence
of escape.

If $S^nx$ is nonperiodic then all odd departures through this
one are distinct and greater than one. Hence
$Q_{n+1}(x)<29/20$ by
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]].
This excludes a crossing at any $t\ge B$. For a first visit to
a periodic odd $y$ after $m$ odd departures the same argument
gives $Q_m(x)<29/20$. A repeat before arrival would force an
earlier visit, and the site one cannot occur before a first
visit to any such $y$.

## Exact levels

Put $R=e^t$ and $s=t-nb_C$. At $S^nx=y\in C_o$ write
$n=m+jp$ from the first visit to $y$, so $j\ge0$. Then
$$
 Q_n(x)=Q_m(x)e^{jL},\qquad Q_{n+1}(x)=Q_n(x)e^{\ell(y)} .
$$
Solving the two crossing inequalities for $1/Q_m(x)$ gives
$I_m(s)$ in (1), with equality allowed at its left end only.
For a congruent $m>n$ the right end is at most $e^{-t}$
since $\ell(y)\le L$. All marks exceed $20/29$, so these
extra terms are empty. This proves (1). A necessary condition
for a contribution is
$$
                  0\le mb_C+s<B+\ell(y).                           \tag{6}
$$
In the residue class of $n$ this leaves at most
$2+(B+\ell(y))/L$ possible depths.

For the cycle of one put $b=\ln(4/3)$. When $n\ge2$ and
$0<s<b$ the exact answer is
$$
 M_{n,1}(nb+s)=
 1+\sum_{\substack{g\ge4\\g\ {\rm even}}}
 \frac{3}{2^g-1}\,[s<-\ln(1-2^{-g})].                              \tag{7}
$$
The first term comes from the start one. At first depth one
the starts are $(2^g-1)/3$ with the indicated $g$, and the first
product is $(1-2^{-g})^{-1}\le16/15<4/3$. The upper crossing
inequality gives the strict test in (7). At first depth two
we would need a product greater than $4/3$, whereas the first
two odd departures give at most $(10/9)^2$. At greater depths
we would need more than $(4/3)^2>29/20$. This proves the
jump assertion. Imposing the duration cut keeps precisely
$g\le6n+2$ since the rest takes $2(n-1)$ steps. In particular
a bounded positive offset can retain mass at least one even
though the indicator in (3) vanishes.

## A uniform bound summed over cycles

For any positive integer $z$, let a strict arrival be a first
visit $T^h x=z$ such that
$$
               T^{h-j} x>2^{j/16}z\qquad (1\le j\le h).
$$
Include $x=z$ with $h=0$. For each $i\ge0$ let $G_i(z)$ put
mass $1/(2x)$ at $x3^i/(2^hz)$ for all such arrivals with
$J_h(x)=i$. Put $G_{-1}=0$. The strict columns lemma
`odd_strict_columns` in
`paper/parts/p04_backward_tree/odd_first_visits.tex` gives
$$
 \sum_{i\ge0}\sup_I |(G_i(z)-G_{i-1}(z))(I)|\ll 1/z .                \tag{8}
$$
This holds uniformly for even as well as odd $z$. The supremum
over intervals allows either endpoint convention. The interval
may change with $i$.

For clarity, (8) also follows directly from the expansion in
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|the proof of L14169, Strict arrivals at one count]].
In its notation $G_i(z)(I)$ sums $\int A_I\,dE_a(j)$ over
$a\ge0$ and $0\le j\le i$. Here $A_I$ is the test for $I$ on
the offset variable, with the reciprocal weight included.
Its supremum plus variation is $O(1/z)$ uniformly in $I$.
Subtracting the preceding column keeps only $j=i$. Summing
the suprema in $i$ at each $a$ costs $O((1+a)^{-2}/z)$ by
equation (2) of that proof. This gives (8).

First replace the odd starts by all starts with half their
reciprocal weights. The family $2^k x$ for each odd $x$ then
has the original weight and the same successive odd departures.
For basin $C$, set aside the starts in $C$ itself. On each
other path stop at its last nonperiodic shortcut site $w$.
Cut the path at the first minimum of $2^{j/16}T^j x$ from
the start through $w$, inclusive. The prefix is a strict
arrival. The possible cuts are precisely the nonperiodic
sites $z$ in this basin satisfying
$$
  2^{j/16}T^j z\ge z\quad (0\le j\le h_z),
$$
where $h_z$ is the time from $z$ to its last nonperiodic
site. Denote the set of cuts by $Z_C$. Every strict arrival
at such a $z$ joins to the prescribed suffix with first
minimum at that cut. Thus the decomposition is disjoint.

A crossing here occurs after the cut, since its site is
periodic. With $i$ odd departures before the cut the product
through the first $n$ odd departures is $Q_{n-i}(z)$ divided
by the mark in $G_i(z)$. This works for a cut in the middle
of a halving run too. The contribution at that cut, summed
over the odd sites of $C$, is
$$
 \begin{aligned}
 &\sum_{i=0}^n G_i(z)
       \big([Q_{n-i}(z)/R,Q_{n-i+1}(z)/R)\big)\\
 &=\sum_{i=0}^n (G_i(z)-G_{i-1}(z))
       \big([1/R,Q_{n-i+1}(z)/R)\big)\ll 1/z .
 \end{aligned}                                                     \tag{9}
$$
Indeed expand each $G_i$ in differences. For a given difference,
the remaining adjacent intervals join exactly. Apply (8).
The starts set aside cost at most $\sum_{x\in C}1/(2x)$.

### Summing the cut bound

Here are the counting details, as in the summability argument of
[[theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_index|L14521]].
For $j\le h$ and $2^h\le z<2^{h+1}$, each length $j$ parity
word occurs $2^{h-j}$ times. Indeed adding $2^i$ preserves
the first $i$ bits and changes the next bit, since at that
date the states differ by $3^{J_i(z)}$. Hence the number with
$J_j(z)>11j/20$ is bounded by $2^h q^j$, where
$$
 q=(11/10)(6/5)^{-11/20}<1 .
$$
This follows by averaging $(6/5)^{J_j}$. The affine expansion
gives
$$
 T^j z\le 2^{-j}3^{J_j(z)}z+(3/2)^j ,
$$
since each added $1/2$ grows by at most $3/2$ per later step.

On the periodic sites $T^h$ is injective. At $j=h$ the sites
apart from the exceptional count have images bounded by
$2\cdot3^{11h/20}+(3/2)^h$. Both bases are below two.
Thus the number of periodic sites through $Y$ is
$O(Y^{1-\delta})$ for some fixed $0<\delta<1$, by summing
over octaves. The same estimate holds for all possible last
nonperiodic sites $w$, since $Tw\le2w$ is periodic and has
at most two parents.

Now take $z\in Z_C$ in the same octave and set
$r=\lfloor\delta h/4\rfloor$. If $h_z=i<r$, its image at
$i$ is such a $w$ below $2^{h+1+i}$. Counting at most $2^i$
parents at distance $i$, then summing $i<r$, gives
$$
 O\big(2^{(1-\delta)h+(2-\delta)r}\big)
$$
possibilities across all cycles. If $h_z\ge r$, then
$T^r z\ge2^{-r/16}z$. For large $h$ this forces
$J_r(z)>11r/20$ by the affine bound, since
$3^{11/20}<2^{15/16}$ and $(3/2)^r2^{r/16}=o(2^h)$.
There are at most $2^h q^r$ such sites. Both counts times
$2^{-h}$ are summable. This proves
$$
 \sum_C\sum_{z\in C\cup Z_C}1/z<\infty .
$$
Together with (9) it gives (2), taking the supremum after
grouping the sites on each cycle.

## The phase limit

Fix $y\in C_o$. For each start $x$ visiting $y$ at first
shortcut time $h$ put
$$
 D_x^{(y)}=x3^{J_h(x)}/(2^h y),\qquad u_y(x)=-\ln D_x^{(y)} .
$$
Thus $u_y(x)$ is the log product before the visit. By
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
the empirical measures on $D_x^{(y)}$ for all such $x\le X$,
divided by $X$, tend weakly to an atomless measure $\mu_y$
of mass $d_C$. Its compact null support is the closure of
the marks of visitors prime to six. The marks lie in
$(20/29,1]$, so the continuous map $D\mapsto-\ln D\bmod L$
gives the asserted limit $\nu_y$. This image remains atomless
with compact null support since the map is Lipschitz with
finite fibers on $[20/29,1]$.

We use precisely the fixed target conclusion of
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]],
$$
        \sup_I|\eta_{m,y}(I)-c\mu_y(I)|\longrightarrow0
        \quad (m\to\infty)
$$
over all intervals with either endpoint convention. The first
measure uses odd starts including multiples of three. The second
uses the all-start limit.

For $s\to+\infty$ there are no terms by (6). For $s\to-\infty$
all candidate $m$ in (6) tend to infinity, and the bound on
their number depends only on $C$. Replace each measure in (1)
by $c\mu_y$ with total error $o(1)$. Condition (6) holds for
the replacement as well, by the support bounds and the open
right end of $I_m(s)$. Thus we may include negative congruent
$m$ when $s<0$. Writing $m=n-jp$ leaves the full grid
$j\in\mathbb Z$. For $u=-\ln D$ the test becomes
$$
                u+jL\le t<u+jL+\ell(y).
$$
Summing the indicators gives the arc defining $g_y(t)$,
including the full circle when $\ell(y)=L$. This argument is
uniform once $s$ is sufficiently negative for this fixed $y$.

Each visit to $y$ is followed by one to $Sy$ with the log
product increased by $\ell(y)$. If $Sy$ had already been
visited, the cost difference from that visit is an integral
number of laps. Thus $\nu_{Sy}$ is $\nu_y$ rotated by
$+\ell(y)$. Pull the arcs back to the measure for one initial
site of the cycle. Each next arc ends where the preceding one
begins, and their lengths sum to $L$. Hence their masses sum
to $d_C$ at every phase, giving $\sum_{y\in C_o}g_y=c d_C$.
Integrating a single arc over one period gives the stated mean.

The cycle error in (3) tends to zero, including when $s$
alternates between the two sides. It is bounded by the
summand of (2) plus $c d_C$. Summability gives (3) with no
uniform convergence hypothesis in $y$.

### The least period

Atomlessness gives continuity of $g_y$. Outside the support of
$\nu_y$ and its translate by $\ell(y)$ the arc mass is locally
constant. This gives derivative zero almost everywhere. On
the cycle of one the full arc gives the constant $c d_C$.

Suppose now that $y>1$. Then $\ell(y)/L$ is irrational.
Otherwise positive powers of $(3y+1)/(3y)$ and $2^l/3^p$
would agree. The former has a prime other than three in the
reduced denominator since $y>1$ is prime to six.

For $0<d<L$, the increment of $g_y$ from $t$ to $t+d$ is
$$
 c\left(\nu_y((t,t+d])-
         \nu_y((t-\ell(y),t+d-\ell(y)])\right)
$$
on the circle. If $h$ is a period, the signed measure
$E\mapsto\nu_y(E+h)-\nu_y(E)$ is therefore invariant under
rotation by $\ell(y)$, first on arcs and hence on all Borel
sets. By density of the rotations and continuity against
continuous tests it is invariant under every rotation.
Averaging any such test over rotations gives zero integral
against this measure since its mass is zero. Thus $h$ preserves
$\nu_y$ and its support.

We adapt the gap argument of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|the proof of L14158]]
to the lap length $L$. The support is nonempty and null, so
there is a complementary open arc. Take a lift $(r-\delta,r)$
of a component of the complement. The lifted support is the
closure of
$$
        u_y(x)+kL,\qquad k\in\mathbb Z,\quad
        \gcd(x,6)=1,\quad x\text{ visits }y .
$$
The right endpoint $r$ itself has this form. Indeed, for
$0<\epsilon<\delta$ choose such a point in $[r,r+\epsilon)$
with least first odd depth. If $x\ne y$, replacing $x$ by
$Sx$ preserves coprimality with six, reduces the depth by one
and subtracts $\ell(x)$ from the point, with the same $k$.
It must now lie below $r$ by minimality and hence at or below
$r-\delta$. Thus $\ell(x)\ge\delta$, bounding $x$ independently
of $\epsilon$. The alternative $x=y$ is fixed. Only finitely
many points remain in this bounded interval, proving the claim
as $\epsilon$ decreases to zero.

A period permutes the finitely many gaps of this length,
so $h/L$ is rational. Apply the endpoint description at $r$
and $r+h$ with starts $x,x'$ respectively. By the formula for
$D_x^{(y)}$, including the two integral lap shifts gives
$$
             e^h=2^a3^b x/x'\qquad(a,b\in\mathbb Z).
$$
Some positive integral power of $e^h$ is a product of powers
of two and three alone. Comparing valuations at every other
prime yields $x=x'$ since both starts are prime to six. Their
first marks then agree, so $h\in L\mathbb Z$. This proves
the least period, even when $l$ and $p$ have a common factor.

### Averaging and two choices of level

For $0\le u\le\ln2$ apply (3) at $t+u$. On each fixed cycle
the indicator eventually equals the one at $t$, uniformly
in $u$. The same summable bound as before allows integration
against $2e^{-u}$, whose integral is one. If
$G(t)=2\int_0^{\ln2}e^{-u}g_y(t+u)\,du$, then
$$
                G'(t)=G(t)+g_y(t+\ln2)-2g_y(t).
$$
For a period $h$ of $G$ this gives $f(t+\ln2)=2f(t)$ with
$f(t)=g_y(t+h)-g_y(t)$. Boundedness forces $f=0$. The reverse
implication is immediate, so the period groups agree.

At $R=2$ all fixed cycles eventually lie on the side $t<nb_C$
with separation tending to infinity. This gives the stated
vector limit. For first arrival at one at odd depth $m$ we have
$Q_m(x)\in[1,29/20)$. Multiplying by successive powers of $4/3$
gives crossing index $n=m+1$ if $Q_m(x)>9/8$ and $n=m+2$
otherwise. Equality would require
the dyadic mark $D_x^{(1)}$ to equal $8/9$ and cannot occur.

For $t=\lfloor\sqrt n\rfloor\ln2$ the same separation holds.
The ratio $\ln2/L$ is irrational by $L=l\ln2-p\ln3$ and
$p>0$. Every positive integer occurs as $\lfloor\sqrt n\rfloor$,
so the phases are dense modulo $L$ on every tail. A continuous
nonconstant $g_y$ therefore gives a nonconvergent coordinate
at each extra site. If no extra cycle exists, (3) gives
convergence to $c d_{\{1,2\}}$ at one and zero elsewhere.
For either sequence the cycle totals tend to $c d_C$, and
(2) gives the limit of the total.

## Finite evaluation

Take the gaps in reverse order from terminal odd site $y$.
For the partial sums $h_i$ in the statement use
$$
 Y_i=\sum_{j=1}^i3^{j-1}2^{-h_j},\qquad Y=Y_n.
$$
The $i$th backward value is $2^{h_i}(y-Y_i)/3^i$, by iterating
$z\mapsto(2^{g_i}z-1)/3$. Thus terminal odd $y$ is admissible
exactly when $y\equiv Y\bmod 3^n$, with powers of two inverted
modulo $3^n$. Necessity follows at $i=n$. Conversely the
congruence holds with $Y_i$ modulo $3^i$ at every step, so
each value is integral. Each is positive and odd since the
previous one is positive and odd. Reversing the step gives
exactly the prescribed gap. This proves the bijection at each
word with all its positive odd lifts.

Writing $v=y-Y$ gives
$$
 x=2^{h_n}v/3^n,\qquad Q_n(x)=y/v,\qquad
 Q_{n+1}(x)=(y+1/3)/v.
$$
For $R\ge29/20$, the strict upper crossing inequality implies
$$
 \begin{aligned}
 y&<\frac{RY+1/3}{R-1}\le\frac{29Y+20/3}{9}\\
  &<\frac{29}9(3/2)^n<2\cdot3^n ,
 \end{aligned}
$$
using $Y\le(3/2)^n-1$ and $n\ge1$. Only the unique odd lift
in this range can contribute. For the averaged sum, changing
variables to $e^{-u}/R$ gives the rational contribution
$$
 \frac{2R}x
 \left(\min\left(\frac1R,\frac vy\right)
 -\max\left(\frac1{2R},\frac v{y+1/3}\right)\right)_+ .
$$
The same lift restriction applies throughout the integral.

For any one lift per word we have
$$
         \frac1x=\frac{3^n Q_n(x)}{2^{h_n}y}
                 \le 4^n2^{-h_n},
$$
since every product factor is at most $4/3$. Take independent
gaps with probability $2^{-g}$ at $g\ge1$. They give a word
probability $2^{-h_n}$ and $\mathbb E(3/2)^g=3$. Thus the
discarded mass for $h_n>8n$ is at most
$$
        4^n\Pr(h_n>8n)\le\left(12(2/3)^8\right)^n=o(1).
$$
This counts even the union over all allowed thresholds at the
same depth, since the possible lift is fixed. It proves the
assertions about the duration cut in (b).

## Windows of growing width

Start with the full sharp vector $M_n(t)$. Take any real
interval $I=[a',b')$ of length at most $2W$ with $a'\ge B$.
As $W\to\infty$, uniformly in the interval, the vector
$$
                     W^{-1}\int_I M_n(t)\,dt
$$
differs by $o(1)$ in sum norm from the vector with entries
$$
      c d_C\,\frac{\ell(y)}L\,
      \frac{|I\cap(-\infty,nb_C)|}W\qquad (y\in C_o),              \tag{10}
$$
extended by zero. Indeed on a fixed cycle the error of the
phase approximation tends uniformly to zero as
$|t-nb_C|\to\infty$ by (6) and the interval convergence.
Outside any sufficiently large fixed strip about $nb_C$ this
costs at most twice any prescribed error. Inside the strip
the normalized integral tends to zero by (2). On the part
below $nb_C$ the integral of $g_y$ differs from the length
times its period mean by $O_C(1)$, by removing full periods.
The cycle error is bounded by twice the summand of (2) plus
$2c d_C$, even when maximizing over intervals. This proves
(10) after summing over cycles.

Put $u_x=\ln Q_n(x)$ and $y=S^nx$. Each sharp contribution
extends across $[u_x,u_x+\ell(y))$. By nonnegativity we can
integrate term by term. Replace the intersection length with
$I$ by $\ell(y)[u_x\in I]$. A discrepancy requires a crossing
at one of the two endpoints of $I$, and its size is at most
$\ell(1)$. The sum norm cost is at most
$$
 \frac{\ell(1)}W\big(\|M_n(a')\|_1+\|M_n(b')\|_1\big)=O(1/W).
$$
Each retained start crosses at level $u_x\ge B$, so already
uses the least odd lift. Imposing the duration cut costs
$o(1)$ by the preceding word bound.

### Windows beginning below the threshold

We can use the same conclusion for any $a'\ge0$ in the sum
with weights $\ell(y)[u_x\in I]/(Wx)$ and both cuts.
Truncating $I$ below $B$ changes (10) in sum norm by at most
$c B/W$. To bound the discarded part of the actual sum let
$\rho_n(y)=3^n\Pr(Y\equiv y\bmod 3^n)$ under the gap law
above. Summing the absolute differences from $\rho_0=1$ in
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
gives
$$
      \sup_n\sum_{y\ {\rm odd}}\frac{\rho_n(y)}{y(3y+1)}
      <\infty ,
$$
where the sum is over positive odd sites. Allowing all lifts
can only increase the low product contribution.
With $y=S^nx$ in the summand, the identity for $1/x$ gives
$$
 \sum_{\substack{x\ {\rm odd}\\u_x<B}}\frac{\ell(y)}x
 \le \frac{29}{20}\sum_{y\ {\rm odd}}\rho_n(y)\frac{\ell(y)}y
 = O(1),
$$
since $\ell(y)\le1/(3y)$. After dividing by $W$ this is
negligible, as required.

### The shape, rounding, and tests

For the rectangle take $I=[A,A+W)$. For the tent integrate
the estimate over $0\le v\le1$ with
$$
           I_v=[A+(1+v)W,A+(3-v)W).
$$
Indeed $\int_0^1\mathbf1_{[1+v,3-v)}(s)\,dv=(1-|s-2|)_+$.
The error is uniform and the length factor in (10) becomes
$H((nb_C-A)/W)$ in both cases. This proves (5) for the weights
$$
             \frac{\ell(y)}{Wx}F\left(\frac{u_x-A}W\right).
$$

Replacing $\log_2 Q_n(x)$ by its floor changes no rectangle
indicator since $a$ and $r$ are integers. For the tent the
change in the function is at most $1/r$, supported where
$A+W\le u_x<A+3W$. The rectangle estimate bounds the sum
of $\ell(y)/(Wx)$ there by $O(1)$. Finally for $0<v\le1/2$
the discarded tail of $-\ln(1-v)$ after $P_r(v)$ is at most
$2v^{r+1}$. Since $P_r(v)\ge v$, we obtain uniformly in $y$
$$
             d_r(y)=\frac{\ell(y)}{\ln2}(1+O(2^{-r})).
$$
The total masses before this substitution are bounded. This
proves the comparison of (4) with (5). For the tent a positive
summand requires $u_x\ge\ln2$, as it does for a rectangle
with $a\ge1$. Such a summand crosses at its own left endpoint
and must lie on a cycle.

At $a=0$, $r=\lfloor\sqrt n\rfloor$, the factor $H$ tends to
one on every fixed cycle. The limiting weights are positive
there and sum to $c d_C$ on that cycle. Summability now proves
the three density statements. In particular the mass at one
has a limit at most $c$, equal to $c$ exactly when every
start reaches one, by positivity for nonempty invariant sets.
In fact a missed start $x$ forces a deficit $\gg1/x$ at one.
After the first odd departure the new start is at most $2x$
and prime to three. Its first tilted minimum $z$ from the
opening argument is at most $2x$ and still misses one. The
probability in L13778(a) gives it mass $\gg1/z$.

The rational thresholds $P_k(1/4)/2$ increase strictly to $c$.
Exceeding each at some depth $n\ge k$ therefore gives precisely
the criterion stated in the roadmap.
