---
name: theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof
desc: |
  Center each row at the excess from its least visitor.
  Use a growing table to select one first target for each
  fixed escaping component. At a cyclic endpoint sum a
  binomial kernel over whole laps.
tags: []
sources: []
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index|L15643]]. All logs are binary except $\ln$.
The uniformity in the joint first-visit law of [[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]]
will also be needed for a difference of rows. We record
the bounds on its source explicitly.

## 1. Uniform estimates for the first visit

For each admissible $A$ let $d_{A,y}$ denote the natural
density of starts whose first visit to $A$ is at $y$.
These densities exist, with convergence of the full label
law in total variation, by [[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2)]] with no
prescribed residues and quota $a+1$. Use zero for
impossible indices and set
$$
 \begin{aligned}
 E_y(s,i)&=F_{A,y}(s,i)-\tfrac12 F_{A,y}(s-1,i)
                          -\tfrac12 F_{A,y}(s-1,i-1),\\
 b'&=\log y+s-\theta i,\qquad
 b=\log y+h-\theta j.
 \end{aligned}
$$
Put $p_n(j)=2^{-n}\binom nj$ for $0\le j\le n$, zero
otherwise including $n<0$. Then
$$
 \begin{aligned}
 F_{A,y}(h,j)&=\sum_{s,i}E_y(s,i)p_{h-s}(j-i),\\
 \sum_{s,i}E_y(s,i)&=c d_{A,y},\\
 \sup_A\sum_{y,s,i}(1+|b'|)^N|E_y(s,i)|&<\infty
                                     \qquad(N\ge0).           \tag{3}
 \end{aligned}
$$
The convolution and total follow from
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_proof|L14199, proof (4) and (8)]].
An actual first visit satisfies
$$
                         x\le2^b\le C x                       \tag{4}
$$
by [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof (1)]]. Indeed the path is distinct
through the visit, and the product of $1+1/(3v)$ over its
odd departures $v$ is bounded. Consequently the source is
supported on $b'\ge 1-\theta$.

For the last line of (3) use the strip bound in
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_proof|L14199, proof (7)]]. Here are the details of
changing the weight in that estimate. On the strip of
index $\ell=\lfloor b'\rfloor$ the comparison at delay
$\lfloor\ell^{1/8}\rfloor$ costs $O_D(\ell^{-D})$ for
any fixed $D$, before testing further labels, by
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof §2]]. Endpoint rounding costs
$O(2^{\lfloor\ell^{1/8}\rfloor-\ell})$. For a hit at
comparison time $r$ with odd count $j'$ the index $a$ of
its site satisfies $a=\ell+\theta j'-r+O(1)$ and
$|a-\ell|\le\ell^{1/8}+O(1)$. Thus $(1+\ell)^N$ may be
replaced in these costs by $O_N((1+a)^N)$, with boundedly
many strips per $a,r,j'$. The sum over hit sites in that
octave, including immediate hits, costs
$O(\sqrt{(a+1)2^{-a}})$ before this weight by
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof (3)]]. This is the variation bound
integrated on a subset of relative size at most
$(a+1)2^{-a}$. The comparison holds on each starting
subinterval used for partial summation there. The resulting
series converges after weighting, taking $D>N+2$. Bounded
strips use only bounded starts by (4), each contributing
to at most three source entries. This proves (3).

Two consequences will be useful. First,
$$
 \lim_{M\to\infty}\sup_A
    \sum_{\substack{y\in A\\\text{no first visitor to }y
                       \text{ in }A\text{ through start }M}}
            d_{A,y}=0 .                                      \tag{5}
$$
Here a visitor is counted only if $y$ is the first site
of $A$ reached. Each of the three possible source terms
in this sum has $b'>\log M-1$. Apply (3).

Second, let $m_y$ be the smallest positive start ever
visiting $y$, even if it visits another site of $A$
earlier. Let $t_y$ be its first date at $y$ and put
$\Delta_y=2J_{t_y}(m_y)-t_y$. On all contributing source
entries with $b'\le K$ one has
$$
                       2i-s=\Delta_y+O_K(1).                 \tag{6}
$$
Both the visitor and $m_y$ are at most $2^{K+1}$ by (4).
For each pair in this finite set, first dates and odd
counts at common sites differ by bounded amounts. On a
nonrepeating common tail after a meeting, both differences
are constant. The remaining common sites, including those
of any periodic orbits, form a finite set. Allowing the
source shifts changes the excess by at most one.

## 2. Centering at the excess

The form of the first-visit estimate we use is
$$
 \lim_{B\to\infty}\sup_A\sum_{y\in A}
 \sup_{\substack{0\le j\le h\\ b\ge B}}
 \left|\sqrt{b/\gamma}\,F_{A,y}(h,j)
      -2c d_{A,y}\phi\left(\frac{2j-h-\Delta_y}{\sqrt{b/\gamma}}\right)
 \right|=0.                                                   \tag{7}
$$
To see this directly from (3), put $n=h-s$, $l=j-i$,
$u=2l-n$. Then $b-b'=n-\theta l=\gamma n-\theta u/2$.
For a nonzero kernel $n\ge b-b'$, so
$\sqrt{b/\gamma}\,p_n(l)\ll\sqrt{1+|b'|}$ by the binomial
maximum bound. For $b'\le K$ and $|u|=O(\sqrt b)$ one has
$n=b/\gamma+O_K(\sqrt b)$ and Stirling's formula gives
$$
 \sqrt{b/\gamma}\,p_n(l)
    =2\phi\left(\frac{2j-h-\Delta_y}{\sqrt{b/\gamma}}\right)
       +o_K(1)
$$
by (6). Impossible indices do not occur in that window for
large $b$. If $|u|/\sqrt b\to\infty$, both sides tend to
zero. For a nonzero kernel use
$p_n(l)\ll n^{-1/2}\exp(-c_1u^2/n)$ at $n\ge1$ and
$n=O_K(b+|u|)$. These cases give uniformity on the bounded
strips. Sum the errors in absolute value, using (3) on
$b'>K$ and then increasing $K$. This proves (7), with
the supremum for each coordinate inside the sum.

## 3. One finite table

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] the first global minimum of $2^{i/128}T^i x$
has a limiting probability law in total variation on the
sites. The minimizing site belongs to the same component
as the start. Hence the component densities sum to one
and are the masses of these components under this law.
They are positive by [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].

Use $h=H,j=k$ of (1) of the statement. Even when
$k=\lfloor H/\theta\rfloor$ the first-norm error in (7)
tends to zero at this pair. Indeed $b\ge\log y$, and
$b<B$ implies $x,y\le2^B$ at any first visit. Such
finitely many pairs have bounded first dates, so their
rows vanish for large $H$. Their Gaussian terms tend to
zero as $e\to\infty$ with $\Delta_y$ bounded on these
sites. On $b\ge B$ apply (7), then increase $B$.

For any fixed start with eventually periodic orbit the
set of possible sites is finite, and $b\le H+O(1)$ on
them. Thus $e/\sqrt H\to\infty$ makes their Gaussian
terms vanish. First taking starts through $M$, then
using (5), shows that the total contribution of all
eventually periodic components is $o(1)$ uniformly in $A$.
In each escaping component the sum of $d_{A,y}$ is at
most $d_C$. The maximum of $\phi$ is $\phi(0)$, so grouping
the coordinates by component proves the upper bound in
(1) for all the stated norms.

Fix an escaping component with least member $m$. For each
fixed $x$ there the sites are distinct and tend to infinity.
The product bound as in (4) at the first visit to $T^H x$
gives
$$
  2J_H(x)-H=(2/\theta-1)H+(2/\theta)\log T^H x+O_x(1).
$$
This exceeds $e$ by a quantity tending to infinity. The
excess moves by one at each step, so its first date at
$e$ tends to infinity and is separated from $H$ by a
number of steps tending to infinity. This argument also
works for any integer threshold $e\to\infty$ below
$(2/\theta-1)H$.

Let $y_m$ be the candidate of $m$. It tends to infinity,
has $m_{y_m}=m$ and $\Delta_{y_m}=e$, and is eventually
selected. Only $m-1$ starts precede it, fewer than its
eventual quota. Every fixed $x$ in this component reaches
$y_m$ by $H$ for all large $H$, since it meets the path
of $m$ at fixed dates. Likewise the candidate of any
fixed larger start in this component is reached by $m$
by date $H$ and is rejected. Among the finitely many
starts through $x$, only $m$ can therefore select a site
on the path from $x$ through $y_m$. A larger start cannot
select an earlier site on that segment because $x$
already reaches it in the table.

The density of visitors to $y_m$ tends to $d_C$. Indeed
every fixed finite set of minimizing sites in $C$ eventually
reaches $y_m$. Starts with these minima all visit $y_m$,
and their densities exhaust $d_C$. The total density
entering $A_H$ in this component is between the visitor
density at $y_m$ and $d_C$. At any other target in $C$
there is eventually no first visitor through a fixed $M$
by the preceding paragraph. Thus (5) gives
$$
                        d_{A_H,y_m}\longrightarrow d_C .       \tag{8}
$$
The same holds with the singleton $\{y_m\}$. Substituting
these sites for any finite collection of escaping components
in (7) proves the lower bound in (1), including the
singleton assertion.

## 4. Counting every lap

Now $k=\lfloor11H/20\rfloor$. At a nonperiodic site every
visit is a first visit and (7) gives a uniform $O(H^{-1/2})$
bound since $b\ge(1-11\theta/20)H$. For a periodic site
$y\ge3$ let $P,l$ be its lap data and set
$\delta=2l-P$, $\beta=\delta/P$. Each odd departure on
this cycle multiplies the site by at most $5/3$ and by
more than $3/2$. Thus $3^l<2^P\le(10/3)^l$, giving
$\beta\ge2/\log(10/3)-1>3/20$.

Apply (3) to the singleton and add all possible whole laps.
The full sum is
$$
 \sum_{s,i}E_y(s,i)K_{P,l}(H-s,k-i),\qquad
 K_{P,l}(n,j)=\sum_{r\ge0}p_{n-rP}(j-rl).                     \tag{9}
$$
These kernels are uniformly bounded. For simple symmetric
walk $S_t$ from zero, the term with $t=n-rP\ge0$ is the
probability of $S_t-\beta t=2j-n-\beta n$. Over all dates
the expected number of visits to this level is bounded by
the expected number of visits to zero, by restarting on
the first hit. The latter is at most
$\sum_{t\ge0}\Pr(S_t\ge3t/20)<\infty$.

For fixed $P,l,s,i$ put $n=H-s,j=k-i$,
$r_0=(2j-n)/\delta$, and $N=n-r_0P$. Both $r_0$ and
$N$ are asymptotic to positive multiples of $H$ since
$(2k-H)/H\to1/10<\beta$. For $|r-r_0|\le A\sqrt N$
Stirling gives
$$
 p_{n-rP}(j-rl)=
      2N^{-1/2}\phi\big(\delta(r-r_0)/\sqrt N\big)+o(H^{-1/2})
$$
uniformly at fixed $A$. For $n-rP\ge N/2$ use the bound
$O(H^{-1/2}\exp(-c_2(r-r_0)^2/H))$ outside this window.
For $0\le n-rP<N/2$ the imbalance has order $H$ and
the terms are exponentially small. The Riemann sum tends
to $2/\delta$ after increasing $A$. By (3) and the uniform
kernel bound, (9) tends to $2c d_C/\delta$ at this site.

Along periodic sites tending to infinity the minimum
visitor tends to infinity. Each fixed start can visit
only finitely many periodic sites. Thus (4) excludes
every bounded source strip eventually and (3) makes (9)
uniformly negligible. The fixed-site limits give (2),
also for the stated truncations. A nonempty supremum of
positive $d_C/\delta$ is attained since $\delta\ge1$
and the densities sum to at most one.
