---
name: theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/pressure
desc: |
  The rates at a fixed target detect long first visits.
  A separate normalization at moving targets tests the
  time to cycles and the best uniform even fraction.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/pressure

***

Use the notation and estimates of the [weighted bound](_proof.md)
in [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]. Write $J_n(x)$ for the number
of odd departures in $n$ forward steps from a positive
integer $x$ and $W_n(p,y)$ for the sum of $W_p$ on words
ending at $y$ in forward order. Put
$$
 \begin{aligned}
 D_n(x)&=\frac{x3^{J_n(x)}}{2^n T^n x}
     =\prod_{\substack{0\le i<n\\T^i x\ {\rm odd}}}
                     \frac{3T^i x}{3T^i x+1},\\
 B_n(x)&=\ln(x/D_n(x))
    =\ln T^n x + (n-\theta J_n(x))\ln 2 .
 \end{aligned}                                                \tag{1}
$$
The product follows by iterating $T$. For distinct preterminal
sites, $-\ln D_n\le(1+\ln n)/3$ by summing the reciprocals
of the $n$ smallest possible sites.

## 1. Visitors to a fixed target

Fix $y$ prime to three. Let $t_y(x)$ be the first visit
time, when finite, with $t_y(y)=0$. Suppose first that
$t_y(x)\le C_y\ln(2x)$ on visitors. Then for every visit
of duration $n$,
$$
                   n-\theta J_n(x)\ge c_y n-O_y(1)            \tag{2}
$$
for some $c_y>0$. On first visits this follows from
$B_n(x)\ge\ln x$. Every repeated visit adds complete laps
at $y$, each of strictly positive gain by (1) since a cycle
has an odd departure.

Apply (2) to every inverse prefix from $y$. Choose
$0<\sigma<\min(c_y,1-\theta/2)$. A negative tilted height
is possible only at bounded dates, so the exceptional
initial piece of the weighted proof has bounded length.
Choose $P>1/2$ below $p_*$ and close enough to $1/2$ for
strict inequality in (3) of that proof. Such a choice
exists since $L_{1/2}=0$ and $I(\rho)>0$. Sections 3
through 7 there apply with no guard on paths to $y$.
This proves the same exact-count and pattern estimates
through $P$. For $1/2\le p\le P$ the full weighted sum
and the first-visit sum from sources prime to six have
$n$th root tending to one.

Now suppose there is no such $C_y$. There are first visits
of duration $N\to\infty$ with $\ln x=o(N)$. The sites up to
arrival are distinct. By (1) their odd fraction tends to
$r=1/\theta$. We may take the starts $z$ prime to six.
Remove the initial halvings. If the first odd site is
divisible by three, take one odd departure and again remove
the following halvings. The new odd site is prime to three.
At most $O(\ln(2x))=o(N)$ steps were removed. Relabel the
remaining lengths $N$. We still have $\ln z=o(N)$ and
$J_N(z)/N\to r$. Also $z\to\infty$ since finitely many
starts have only finitely many first visit times.

Take **any** integers $k_n$ with $k_n/n\to v\in(1/2,r)$.
For each selected $N$ choose $n$ nearest to
$N(r-1/2)/(v-1/2)$. Prepend strict arrivals to $z$ of
duration $n-N$ with $k_n-J_N(z)$ odd departures. The new
duration grows linearly in $n$ and the required fraction
tends to $1/2$. Thus the lower construction (8) in the
[weighted proof](_proof.md) supplies at least
$$
         2^{(n-N)f(1/2)+o(n)}=2^{n-\theta k_n+o(n)}
$$
starts prime to six. The prepended sites stay above $z>y$
for large $N$, so all are first visits to $y$. At every
length and count $k$ the matching upper count is
$y2^{n-\theta k}$ by (1). This proves the claimed upper
limit for both counts. It exceeds $f(v)$ by $I(v)>0$.

For $1/2<p<1$ the contribution of a count $k$ to $W_n(p,y)$
is at most $y2^n p^k(1-p)^{n-k}$ by the same bound, and
$k\le rn+\log_3 y$. Sum this increasing progression.
A single selected first visit gives the reverse bound in
the upper limit since $3^r=2$. Consequently
$$
                 \limsup_n W_n(p,y)^{1/n}=2p^r(1-p)^{1-r}
$$
also for the restricted sum. This expression equals one
at $1/2$ and $3/4$, and exceeds one precisely between them
by strict log concavity.

In particular the logarithmic alternative in Section 1 can
also be read off from pattern concentration at $p=1/2$
without conditioning on the count. In that alternative
the bounded initial piece and the positive-slope twist
give the exponential bound exactly as at $0<t<3$ in
the [weighted proof](_proof.md). In the other alternative
the single long first visits used above have fractions
tending to $r>1/2$ and weights $2^{o(N)}$ at $p=1/2$.
The total weight is at most $2^{o(N)}$ by (7) there,
so exponential concentration fails even for the fraction
of ones.

## 2. Moving targets

For $1<s<2$ let
$$
 \begin{aligned}
 p&=1-2^{-s},\qquad
 \lambda(s)=\ln((2^s-1)3^{1-s}),\\
 F(s)&=\limsup_n n^{-1}\ln\sup_{y\ge1} y^{-s}W_n(p,y).
 \end{aligned}
$$
The function $\lambda$ is strictly concave by differentiation,
vanishes at one and two and has derivative $\ln(4/3)$ at one.
At its endpoint $y=T^n x$ each word has normalized weight
$$
                     e^{\lambda(s)J_n(x)-sB_n(x)} .           \tag{3}
$$
Indeed substitute (1) into the right side.

Fix $0<\sigma<1-\theta/2$ and put $\rho=(1-\sigma)/\theta$.
For a given path set $R_i=2^i3^{-J_i(x)}$. Cut at the
first maximum of $\log_2 R_i-\sigma i$ for $0\le i\le n$.
Its forward prefix satisfies the inverse guard ending at the
cut site $z$. In the remaining $h$ steps we have
$$
      R_i(z)=2^i3^{-J_i(z)}\le 2^{\sigma i}\quad(0\le i\le h).
$$
For a fixed final endpoint $y$, let $\mathcal N_y$ contain
all positive $z$ satisfying this last condition through some
$h\ge0$ with $T^h z=y$.

In $2^L\le z<2^{L+1}$, $L$ a nonnegative integer, the sites
with such $h\ge L$ number at most $2^{H_2(\rho)L}$ by the
parity bijection and $J_L(z)\ge\rho L$. Indeed each such
bit word has independent bias-$\rho$ mass at least
$2^{-H_2(\rho)L}$. For $h<L$ fix $h,J_h(z)$ and iterate
the affine identity to get
$$
             R_h(z)y-z
              =\tfrac13\sum_{\substack{i<h\\T^i z\ {\rm odd}}}
                           R_i(z)\ll_\sigma 2^{\sigma h}.
$$
This gives $O_\sigma((1+L)^2 2^{\sigma L})$ more sites,
bounded by $O_\sigma(2^{H_2(\rho)L})$ since
$\sigma<1/4$ and $H_2(\rho)\ge2(1-\rho)>2/3$.
Here $3/2<\theta$ gives $\rho<2/3$. Thus for each fixed
$0<b<1-H_2(\rho)$,
$$
                   \sup_y\sum_{z\in\mathcal N_y} z^{-1+b}
                             <\infty .                        \tag{4}
$$

For $s>1$ sufficiently close to one use Section 3 of
the [weighted proof](_proof.md) and (7) there on the
prefix, with $p$ satisfying (3) of that proof. Its total
weight at each $z$ is at most $2^{o(n)}$, uniformly in
length up to $n$ by taking the maximum. At fixed $h,z$
the remaining trajectory is unique. Use (3) here with
$h,z$ in place of $n,x$ for its normalized weight.
Since $B_h(z)\ge\ln z$, remove a factor
$e^{-(1-b)B_h(z)}\le z^{-1+b}$ and sum by (4). There are
only $n+1$ durations, giving
$$
 F(s)\le\limsup_n\frac1n
     \max_{\substack{0\le h\le n\\ z\ge1}}
     \big\{\lambda(s)J_h(z)-(s-1+b)B_h(z)\big\}.             \tag{5}
$$
The maximum exists since for fixed $n$ the expression
tends uniformly to $-\infty$ as $z$ grows.

## 3. The slope and the time to a cycle

Put
$$
 R=\lim_{\epsilon\downarrow0}\limsup_n
       \max\big(\{J_n(x)/n:B_n(x)\le\epsilon n\}\cup\{0\}\big).
$$
A positive term in (5) requires $B_h(z)\le\lambda(s)h/b$.
Bounded $h$ have zero rate, and otherwise $h/n\le1$.
Taking $n$ to infinity first, then $s$ down to one gives
$\limsup_{s\downarrow1} F(s)/\lambda(s)\le R$.
Conversely $F(s)\ge0$ near one by the strict lower count
at $y=1$, frequency tending to $p$ with count
$\lfloor pn\rfloor$. When $R>0$, take a realizing sequence
with $B_n(x)=o(n)$ and $J_n(x)/n\to R$ by diagonal selection.
Then $R\ge r$ by (1) and $T^n x\ge1$. A single word in
(3) gives $F(s)\ge\lambda(s)R$ for **every** $1<s<2$.
Therefore
$$
       \lim_{s\downarrow1}\frac{F(s)}{\lambda(s)}
                   =R\in\{0\}\cup[r,1].                      \tag{6}
$$

We have $R=0$ exactly when some $c>0$ gives $B_n(x)\ge cn$
for all sufficiently large $n$ and all $x$. Otherwise a
sequence with $B_n(x)=o(n)$ would force $R\ge r$ by (1).
With this lower bound (5) gives $F(s)=0$ near one on the
right since $\lambda(s)\to0$. Conversely zero at a single
$s$ in $(1,2)$ forces $R=0$ by the single-word bound.

The uniform linear lower bound is equivalent to entrance
of every positive start $x$ into a cycle within
$O(\ln(2x))$ steps and finiteness of the number of cycles.
Indeed, outside cycles the orbit has distinct sites until
entry. A start never entering a cycle or a sequence of
finite entry times with unbounded ratio to $\ln(2x)$
contradicts the bound by the harmonic estimate following
(1). Infinitely many cycles give unbounded minima $m$ and
$B_n(m)\le\ln m+n/(3m)$, also a contradiction. In the
other direction, if $\ln(2x)$ is sufficiently small
relative to $n$, at least half the path lies on a cycle
from a finite list. Each complete lap contributes a fixed
positive amount to $-\ln D_n$. For the other starts
$B_n(x)\ge\ln x$ suffices.

One can identify the positive value in (6) more explicitly.
Let $c_*$ be the supremum of $c$ for which
$$
       n-J_n(x)\ge c n-K\ln(2x)\quad(x\ge1,\ n\ge0)
$$
with some fixed $K$. Then $1-c_*$ is the maximum limiting
odd fraction along sequences with $n\to\infty$ and
$\ln(2x)=o(n)$. For the proof, replace $B_n$ by $\ln(2x)$
in the definition of $R$ to obtain this maximum $V$ by
diagonal selection. The displayed inequality gives
$V\le1-c_*$. For every $\eta>0$, sufficiently small fixed
$\epsilon$ gives $J_n(x)\le(V+\eta)n$ when
$\ln(2x)\le\epsilon n$ and $n$ is sufficiently large.
For the remaining pairs use a sufficiently large $K$
to absorb $n$, giving the converse.

Clearly $R\le V$. If $V<r$ then $R=0$ by the gap.
Otherwise take a sequence attaining $V$. On this sequence
$B_n(x)=o(n)$. Indeed, if $B_n(x)\ge\delta n$ on a
subsequence with $\delta>0$, then $-\ln D_n(x)\ge\delta n/2$
there for large $n$. Each term from a site larger than a
fixed $M$ contributes at most $1/(3M)$ to $-\ln D_n$.
Take $1/(3M)<\delta/4$. A positive fraction of the sites
are at most $M$, so one repeats. This places the endpoint
on one of the finitely many cycles meeting $[1,M]$ and
thus keeps it bounded. Now (1) gives
$\limsup B_n(x)/n\le(1-\theta V)\ln 2\le0$, a contradiction.
Consequently $R=V=1-c_*$ when $c_*\le1-r$.

## 4. Distance to the least site in a component

Let $m$ be the least positive integer in a component of
the undirected shortcut graph. Write
$$
 d(x,m)=\min\{i+j:T^i x=T^j m\}
$$
with value infinity off the component. Each meeting gives
an undirected walk. Conversely a simple shortest path can
change from following $T$ to going against it, but the
opposite switch would require two distinct outgoing
neighbors. Thus this is graph distance, also on a cycle.
In the two-cycle each edge can be given either applicable
orientation.

For $A>0$ put
$$
 A_i=(1-\theta\,2^{i-2})^{-1}\quad(i=0,1),\qquad
 p_A=\max(1/4,\min(1/2,(1-1/A)/\theta)).
$$
Uniformly in $m$ as $R\to\infty$,
$$
   \#\{x\le mR:d(x,m)\le A\log_2 R\}
             =R^{\min(A,A_1)f(p_A)+o(1)} .                   \tag{7}
$$

For a shortest meeting each leg is simple. Put $y=T^j m$,
$L=\log_2 R$, $k=J_i(x)$. By (1) and the harmonic bound,
$$
          \theta k\ge i-L+\log_2(y/m)-O(\ln(2+i)).
$$
Every inverse visitor to $y$ is in this component. Thus
$2^{-a_s}\le y/m$ at each inverse date by the state formula,
so (7) of the [weighted proof](_proof.md) gives
$W_i(p,y)\le(y/m)^{\alpha(p)}2^{o(i)}$.

Take $p=p_A$, $q=1-p$, $c=\log_3(3p/q)$ and
$d=-\log_2 q-c$. Then $c,d\ge0$ and $\alpha(p)\le c$.
Indeed $p\ge1/4$ gives $c\ge0$ and
$3p q^{\theta-1}\le1$ by the per-letter estimate at $r$.
Taking logs gives the other two inequalities.

Each word has weight $q^i 2^{c\theta k}$, giving an upper
count at fixed $i,j$ of
$$
     2^{cL+di+o(L)} (y/m)^{\alpha(p)-c}\le R^{c+Ad+o(1)}.
$$
Here $i\le AL$, so the logarithmic loss and maximum over
shorter durations are absorbed. Summing over $O_A((1+L)^2)$
pairs does not affect the exponent. For $A\le A_0$ the
exponent is $A\log_2(4/3)=Af(1/4)$. In the middle range
$1-A=-A\theta p$, giving $Af(p)$. At $A\ge A_1$ we have
$c=1$, $d=0$ and $A_1f(1/2)=1$.

For the lower bound $m$ is odd by minimality. Use $j=0$
if $3\nmid m$ and $j=1$ otherwise, so $y=T^j m$ is prime
to three and $m\le y\le2m$. Take
$$
 \begin{aligned}
 i&=\lfloor\min(A,A_1)L\rfloor-j,\\
 k&=\max\big(\lfloor i/4\rfloor,
         \lceil(i-L+\log_2(y/m))/\theta\rceil\big).
 \end{aligned}
$$
Then $k/i\to p_A$ uniformly. Every arrival at $y$ of this
duration and count satisfies $x\le y2^{i-\theta k}\le mR$.
The lower construction (8) in the [weighted proof](_proof.md)
applies uniformly, including any rounding slightly above
one half. It gives $2^{if(p_A)+o(i)}$ starts, proving (7).
