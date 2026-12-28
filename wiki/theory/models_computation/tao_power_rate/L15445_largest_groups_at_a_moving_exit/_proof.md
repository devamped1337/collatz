---
name: theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_proof
desc: |
  Hold the cut site fixed when summing over laps. This keeps
  the accumulated error independent of the cycle gap. A
  conditional binomial comparison handles decimal classes.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_index|statement]].
Let $\varphi$ denote the standard normal density. Write
$V=\sqrt u$, $l_0=u/\gamma$ and $b_n(i)=2^{-n}\binom ni$,
extended by zero. Throughout the proof $K$ is the full
cutoff, also when restricting the sample.
For an endpoint $x$ and count $k$ use the phase
$$
 s=u-\log_2 x-L+\theta k .
$$

## 1. First visits and their cuts

Write $t_x(y)$ for the first date at $x$ from $y$, including
date zero. For a visitor put $H=t_x(y)$, $j=J_H(y)$,
$w=H-\theta j$ and
$$
 D_y^{(x)}=\frac{y}{x2^w}
    =\prod_{\substack{0\le i<H\\ T^iy\ {\rm odd}}}
               \frac{3T^iy}{3T^iy+1}.
$$
Write $\mu_x$ for the weak limit of the measures on these
marks from visitors through $K$ with mass $1/K$ per start.

Here are the precise inputs from
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
They apply to the positive integer shortcut and include
targets divisible by three, whose limiting measure vanishes.

* By `first_arrivals_uniform_size` and `first_visit_series`
  the marks lie in $[D_*,1]$ for an absolute $D_*>0$ and
  $\mu_x$ is atomless. Its total mass is the visitor density,
  hence $d_C$ at any site of a cycle $C$.
* An arrival at $z$ in $l$ steps is strict if
  $T^{l-b}y>2^{b/16}z$ for $1\le b\le l$. Include the
  empty arrival. By `first_visit_minima`, the visitors to
  $x$ split into disjoint sets of strict arrivals at sites
  $z\in L_x$, together with the cycle itself when $x$ is
  periodic. Off cycles cut at the first minimum of
  $2^{i/16}T^iy$ through the visit. At a periodic target
  cut through the **last site before entering the cycle**.
  This ensures that attaching an arbitrary strict prefix
  preserves the first visit. Uniformly in $x$, for some
  absolute $\eta>0$,
  $$
    \sum_{z\in L_x,\ z>R}\frac1z\ll R^{-\eta},\qquad
    \#(C\cap[1,K])\ll K^{1-\eta}.
  $$
  The strict starts for each $z$ through $K$ number
  $O(K/z)$ by `strict_uniform_upper` in `strict_size_law`.
* At a strict arrival let $h=J_l(y)$, $c=l-\theta h$,
  $U=z-2^{-c}y$. Then $0\le U\le8$ and $1-U/z\ge D_*$.
  Let $D_l^I(h;z)$ give weight $2^{-c}$ per such start
  with $U\in I\subset[0,8]$. By `strict_bands_error` and
  `strict_bands_measure`, for each $M>0$,
  $$
   \|D_l^I-b_1*D_{l-1}^I\|_1
       \ll_M |I|l^{-M}+l2^{-l/20},\qquad
   \lim_{l\to\infty}\sum_h D_l^I(h;z)=\beta_z(I).
   \tag{1}
  $$
  The error is uniform over $z$ and all intervals, even
  singletons. We denote the manuscript's offset measure
  $B_z$ by $\beta_z$. Write $a_z=t_x(z)$, $k_z=J_{a_z}(z)$,
  $\psi_z(U)=D_z^{(x)}(1-U/z)$. Then `first_visit_series` gives
  $$
   \mu_x=\sum_{z\in L_x}\mu_{x,z},\qquad
   \mu_{x,z}=(\psi_z)_*
         \left(\frac{d\beta_z(U)}{\kappa(z-U)}\right),
   \qquad \|\mu_{x,z}\|\ll1/z .
   \tag{2}
  $$
  Here $\|\cdot\|$ denotes total mass for positive measures.

The other input for lower bounds is the reciprocal row from
`first_arrivals_uniform_row`. Put
$$
 A_{x,G}(H,j)=
   \sum_{t_x(y)=H,\ J_H(y)=j}\frac{G(D_y^{(x)})}{y}.
$$
For $0\le j\le H$, $A_{x,1}(H,j)\ll (1+\max(0,w))^{-1/2}$.
At **fixed** $x$ as $w\to\infty$, uniformly in these indices
and in tests of bounded supremum and bounded total variation
with common bounds,
$$
 \sqrt w\, A_{x,G}(H,j)=
  2\kappa\sqrt\gamma\,\varphi\left(\frac{2j-H}{\sqrt{w/\gamma}}\right)
        \int G\,d\mu_x+o_x(1).                                    \tag{3}
$$
The count through $K$ at $(H,j)$ divided by $K$ is exactly
$2^{-v}A_{x,G_v}(H,j)$ with
$v=u-\log_2 x-w$ and $G_v(D)=D[D\le2^v]$. These tests on
$[0,1]$ obey the required bounds.

## 2. A uniform estimate before summing over laps

For now the date $L\ge0$ is arbitrary. At a periodic site
write $P,Q,d$ for its period, odd count per lap and gap.
For a path with $r\ge0$ whole laps following its first visit
to $x$, the strict prefix to $z$ has
$$
 l=L-a_z-rP,\qquad h=k-k_z-rQ,\qquad c=l-\theta h.
$$
Off cycles use $r=0$ alone. Since $w=c+a_z-\theta k_z$,
$$
 y/K=2^{c-u}(z-U)=2^{-s-rd}\psi_z(U).
 \tag{4}
$$
At $r=0$ read $rd=0$ also off cycles.

Fix $A>0$ and $0<\epsilon<1$. Take $B$ so large that
$B,\eta B>A+2$. Drop cycle starts, those with $z>u^B$ and
those with $y<K/u^B$. By Section 1 their total probability
for this target is $O_A(u^{-A-1})$. In every term with a
remaining start,
$$
 c=u+O_A(\ln u),\qquad
 u-O_A(\ln u)\le l\le16u,\qquad
 2^{c-u}\le1/(zD_*).                                           \tag{5}
$$
Indeed $D_*z\le z-U\le z$ and strict arrival requires
$y>2^{l/16}z$ for $l>0$. Thus there are $O(u)$ possible
$r$ for each $z$ even with no bound on $1/d$. Restoring
small starts within each retained term only enlarges its
contribution. The enlarged term equals
$$
 2^{c-u}D_l^I(h;z),\qquad
 I=\{U\in[0,8]:\psi_z(U)\le 2^{s+rd}\}.
$$

Set $m=\lfloor u^{\epsilon/2}\rfloor$. By (1),
for any fixed $N>0$,
$$
 D_l^I(h;z)=
 \sum_{i=0}^m D_m^I(i;z)b_{l-m}(h-i)+O_{N,\epsilon}(u^{-N}),
 \qquad
 \sum_iD_m^I(i;z)=\beta_z(I)+O_{N,\epsilon}(u^{-N}).              \tag{6}
$$
Convolution by $b_1$ contracts the sum of absolute errors.
Sum (1) from $m+1$ to infinity with $M$ arbitrarily large.
In particular the error is additive even for tiny intervals.

For $n=l-m$ and $\Delta=2(h-i)-n$, (5) gives
$$
 n\asymp u,\qquad
 \Delta=2\gamma(l-l_0)/\theta+O_A(m+\ln u).
$$
Stirling's formula at the mode and ratios of successive
binomial probabilities give, with absolute $\alpha>0$,
$$
 b_n(j)\le\sqrt{2/(\pi n)}
   \exp\big(O(1/n)-\alpha(2j-n)^2/n\big).
$$
On the upper side the ratio at $a\to a+1$ is
$1-(2a+1-n)/(a+1)$. Summing the subtracted fractions from
$\lceil n/2\rceil$ to $j-1$ gives at least
$((2j-n)^2-1)/(4n)$. Use symmetry for the other side.
Relative to $\sqrt{2/(\pi l_0)}$ the log of the prefactor
is $O_A((|\Delta|+m+\ln u)/u)$. Absorb the linear term
into the negative quadratic. Hence
$$
 b_{l-m}(h-i)\le \frac{2\sqrt\gamma\,\varphi(0)}V
             (1+O_{A,\epsilon}(u^{-1+\epsilon})).                \tag{7}
$$

Use (7) on the nonnegative masses in (6) before replacing
their sum by $\beta_z(I)$. The additive errors for $N>A+4$
cost $O_{A,\epsilon}(u^{-A})$ even after multiplying by $V$,
by (5), $O(u)$ terms per site and $\sum_z1/z\ll1$ on the cut.
By (2) and (4) the exact conversion is
$$
 2^{c-u}\beta_z(I)=\kappa F_{\mu_{x,z}}(s+rd),\qquad
 F_\nu(v)=2^{-v}\int_{D\le2^v}D\,d\nu(D).
$$
Extend the nonnegative main terms over every $z$ and all
integer lap indices. This proves
$$
 Vp(x,k)\le (1+O_{A,\epsilon}(u^{-1+\epsilon}))c_0 B_x(s)
                       +O_{A,\epsilon}(u^{-A})                  \tag{8}
$$
for every periodic $x$, where $p(x,k)$ is the full probability.
For **first visits only** to any target the same inequality
holds with $F_{\mu_x}(s)$ in place of $B_x(s)$. One may also
restrict both sides to any subset of cut sites in the latter
bound, retaining the additive error for cycle starts.

## 3. A complementary bound in the period

Keep $m=\lfloor u^{1/4}\rfloor$ in (6). The binomial bound
shows that terms with $|l-l_0|>\sqrt{C_Au\ln u}$ cost
$O_A(u^{-A})$ in total by (5), taking $C_A$ large. In the
remaining window Stirling's formula gives uniformly for
$i\le m$
$$
 b_{l-m}(h-i)\le
 (1+o_A(1))\frac{2\sqrt\gamma\,\varphi(0)}V
       \exp\left(-\frac{2\gamma^3(l-l_0)^2}{\theta^2 u}\right).
$$
In fact $\Delta=O_A(\sqrt{u\ln u})$ so the log error in the
normal approximation is $O_A((\ln u)^2/u)$. Replacing $n$ by
$l_0$ and $\Delta$ by $2\gamma(l-l_0)/\theta$ in
$\Delta^2/(2n)$ costs $o_A(1)$ by (5).

Use $F_{\mu_{x,z}}\le\|\mu_{x,z}\|$. For a fixed $z$ the
lengths are spaced by $P$. The Gaussian sum on this progression
is at most one plus its integral divided by $P$, by counting
the points in every superlevel interval. The integral is
$\theta V\sqrt{\pi/2}/\gamma^{3/2}$. Using
$c_0\theta\sqrt{\pi/2}/\gamma^{3/2}=\ln3$ and (2) gives
$$
 p(x,k)\le(1+o_A(1))d_C\left(\frac{c_0}V+\frac{\ln3}P\right)
                +O_A(u^{-A}).                                  \tag{9}
$$
In particular for every fixed $\delta>0$,
$Vp(x,k)=o(1)$ uniformly over periods $P\ge\delta V$.
Indeed different cycles have disjoint basins, so for each
positive lower bound on $d_C$ only finitely many cycles
can meet it.

## 4. The fixed-cycle law

On a cycle the product of the edge corrections is $2^{-d}$,
so $d>0$ and
$$
 d\ln2=\sum_{x\in C,\ x\ {\rm odd}}\ln(1+1/(3x)).
$$
After one edge, the rest of the least lap gives a first
visit to the original site. Thus $2^{-d}\ge3D_*/4$ and the
gaps are bounded above absolutely.

For each mark $D$, the first included summand of
$B_x(s)=\sum_{r\in\mathbb Z} F_{\mu_x}(s+rd)$ has
$2^{-d}<D2^{-s-rd}\le1$. The remaining terms are geometric.
Atomlessness and the uniform geometric tail on a fixed period
give continuity. Integrating on one period unfolds the sum to
$\int_{\log_2D}^\infty D2^{-v}\,dv=1/\ln2$ per mark. Hence
$$
 \frac{d_C}{2^d-1}\le B_x(s)\le\frac{d_C}{1-2^{-d}},\qquad
 \frac1d\int_0^d B_x(s)\,ds=\frac{d_C}{d\ln2}.                  \tag{10}
$$
For $x'=Tx$ put $\rho=\log_2(2x'/x)-\theta[x\ {\rm odd}]$.
The first visit to $x'$ is one step after that to $x$,
possibly shifted back by one lap. Thus
$\log_2 D_y^{(x')}\equiv\log_2 D_y^{(x)}-\rho\bmod d$
for every visitor. The two log-mark laws on the circle
are translates by weak convergence. The geometric kernel
depends only on $s-\log_2 D\bmod d$, so
$B_{x'}(s-\rho)=B_x(s)$.

Now assume $(L-l_0)/V\to+\infty$. Fix a cycle and site $x$,
and put
$$
 k_c=\frac{u}{2\gamma}+\frac QP(L-l_0),\qquad
 Z=\frac{2\gamma^{3/2}P}{dV}(k-k_c).
$$
For every whole-lap index $r\ge0$ the candidate first visit
has $H=L-rP$, $j=k-rQ$, $v=s+rd=u-\log_2 x-w$.
Use only $0\le j\le H$. Marks below the support threshold
give no terms for $v<\log_2 D_*$. All starts with $w<u/2$
satisfy $y\le x2^{u/2}$, so their combined probability is
$O_x(2^{-u/2})$. For $w\ge u/2$, the absolute bound preceding
(3) and the geometric sum bound the contribution of $v>R$
by $O_C(2^{-R}/V)$.

For bounded $v$ one has $w=u+O_{x,R}(1)$ and
$$
 d(2j-H)=2\gamma P(k-k_c)+(2Q-P)(w-u).
$$
Thus the argument of $\varphi$ in (3) is
$(1+O_{C,R}(u^{-1}))Z+O_{C,R}(1/V)$, which changes the
density by $o_{C,R}(1)$ uniformly in $Z$. For bounded $Z$,
**every** integer $r$ with $\log_2 D_*\le s+rd\le R$ has
$H=l_0+O_{C,R,Z}(V)$ and
$j=u/(2\gamma)+O_{C,R,Z}(V)$. In particular $r\ge1$ for
large $u$ and all indices are valid. If $|Z|\to\infty$
both the valid terms and the missing Gaussian terms vanish
after scaling in this bounded range of lifts. There are
$O_{C,R}(1)$ such terms. Taking $R$ to infinity gives,
uniformly over $k$,
$$
 Vp(x,k)=2\kappa\sqrt\gamma\,\varphi(Z)B_x(s)+o_C(1).             \tag{11}
$$
The same limit formula holds keeping only paths with a repeat.
Working with full laps avoids any assumption on $\gcd(P,Q)$.

On $\lfloor u^{1/4}\rfloor$ consecutive integers starting at
$\lceil k_c\rceil$ one has $Z=o(1)$ and $0\le k\le L$
eventually. The phases advance by $\theta\bmod d$.
The ratio $\theta/d$ is irrational since $\theta=\log_2 3$
is irrational and $d=P-\theta Q$. The maximal gap of such
a block tends to zero independently of the initial phase.
Indeed the union of the initial blocks is dense by irrational
rotation, so compactness supplies a finite net of any given
mesh, and translation preserves the mesh. Thus $V$ times
the maximum over $k$ tends to $c_0\max B_x$.

## 5. Moving targets and separation

A repeat anywhere by date $L$ forces an earlier visit to
the endpoint by determinism. Thus the groups without a
repeat are exactly the first-visit groups. A repeat group
can only end on a cycle. By (8) its limiting upper bound
after scaling is $c_0\mathcal B$ if $\mathcal B<\infty$.
Section 4 gives the matching lower bound cycle by cycle,
including when the supremum is infinite.

For first visits to sites in components **with** a cycle,
restrict first to $z\le R$ in the cut of Section 1. Each of
these finitely many starts in cyclic components has only
finitely many first visits. Thus $a_z=O_R(1)$ for every
target reached this way. For a retained term, $l=L-O_R(1)$
and $(l-l_0)/V\to+\infty$. With $m=\lfloor u^{1/4}\rfloor$
the binomial bound in Section 2 is $o(1/V)$ uniformly over
these terms, since $|\Delta|/V\to\infty$ and $n\asymp u$.
There is just one lap index. The remaining contribution from
$z>R$ after scaling is $O(R^{-\eta})+o(1)$ by (2) and the
restricted version of (8). Let $R\to\infty$. This gives a
vanishing first-visit peak uniformly over **all sites** in
cyclic components, including those off the cycle.

In an escaping component $E$, let $D_\infty(y)$ be the full
product and $\sigma_E$ its limiting measure. We use
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_proof|L14316, Sections 1 and 2]].
The products are bounded away from zero uniformly. For any
$x\in E$, multiplying first-visit marks by $D_\infty(x)$
gives the full products on its visitors, hence a submeasure
of $\sigma_E$ in the limit. The functional
$\mathcal V(\nu)=\sup_s F_\nu(s)$ is monotone under measure
domination and invariant under multiplying marks by a fixed
positive constant, which translates $s$. Therefore (8) for
first visits bounds the scaled peak by
$c_0\sup_E\mathcal V(\sigma_E)+o(1)$.

For the reverse inequality fix an odd site $z$ prime to three
on an escaping path and a real phase $a$. Among a block of
$\lfloor u^{1/4}\rfloor$ integers beginning at
$\lceil u/(2\gamma)\rceil$ choose $j$ and then an integer $H$
with
$$
 u-\log_2 z-H+\theta j=a+o(1).
$$
Use rotation modulo one as in Section 4. Then
$H=l_0+O_{a,z}(u^{1/4}+1)\le L$ eventually,
$2j-H=o(V)$ and $w=u+O_{a,z}(1)$. By (3) and
atomlessness the probability of this first visit at $(H,j)$
times $V$ tends to $c_0F_{\mu_z}(a)$. All these starts reach
the same $T^{L-H}z\ge3$ at date $L$ with the same total count,
and none can repeat. Along successive odd sites of a ray in
$E$, after the first odd departure, the scaled first-visit
measures increase to $\sigma_E$ in total variation by the
cited result. Each test defining $\mathcal V$ lies in $[0,1]$.
Taking the supremum over $a$ and then along the ray yields
the claimed lower bound. No rate of growth of the ray enters.

Both types of component have positive density when present.
Indeed each contains a site prime to three after an odd
departure, whose visitor density is positive by
`first_visit_series`. Each $\mathcal V(\sigma_E)$ lies
between a positive absolute multiple of $d_E$ and $d_E$.
The component densities sum to at most one by disjointness.
Thus a positive supremum over escapes is attained.

For the unsplit maximum, any group with a repeat has a
uniformly negligible first-visit part by the cyclic-component
argument. Alternatively split whole groups according to
return of the endpoint within $\lceil V\rceil$ more steps.
Every fixed cycle eventually passes this test, and (9)
makes all longer periods negligible. Escaping paths have
no such return. This proves both separations and the
unsplit formula.

## 6. Finiteness and a lower bound for any extra cycle

For $3\nmid y$, use $c_y$ from [[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_index|L14146]].
By [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]] at $H=2n$ we have
$c_*=\inf_{3\nmid y}c_y>0$. Set $c_y=0$ for $3\mid y$.
By `first_visit_series` and `first_arrivals_at_one` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
$$
 \kappa\int D\,d\mu_y=
 \frac{c_y}{y}
 \begin{cases}
  1-2^{-d}, & y\text{ periodic},\\
  1, & y\text{ nonperiodic}.
 \end{cases}                                                   \tag{12}
$$
At a periodic site the factor comes from subtracting the
row one full lap earlier. Since $D_*\le D\le1$ and $d$ is
bounded above, (10) and (12) give
$$
 \max B_x\asymp\frac{d_C}{d\ln2}\asymp\frac{c_x}{x}
 \quad (x\in C),\qquad
 c_y/y\le\kappa\quad(y\text{ nonperiodic}).
$$
The ordinary cycle adds just two fixed sites. This proves
the equivalences concerning finiteness.

Here is a quantitative lower bound with no dependence on
the period. Set $f(y)=c_y/c_*$. At a site prime to three,
splitting the L14146 row at $(2n,n)$ by its last step gives
$$
 f(y)\ge\tfrac12 f(2y)+\tfrac32 f(Ry),\qquad Ry=(2y-1)/3,
 \tag{13}
$$
where the second term is omitted unless $Ry$ is integral
and prime to three. Use the rows $(2n-1,n)$ and $(2n-1,n-1)$
at the fixed predecessors. Each retained $f$ is at least one.

Take an odd cycle site $x$. Every cycle site is prime to
three since an odd step produces such a site and halving
preserves that property. Write
$$
 s=\min(5,v_3(x-1)),\quad v_3(0)=\infty,\qquad
 b=(0,3/4,0,0,0,21/64).
$$
We claim $f(3x+1)\ge1+b_s$. By (13) through $2(3x+1)$,
$f(3x+1)\ge 1/4+3f(4x+1)/4$ when $3\nmid4x+1$.
If $s=1$, $4x+1$ is $8$ or $2$ modulo nine, so its odd
predecessor is prime to three and $f(4x+1)\ge2$.
If $s=5$, put $z=4x+1\equiv5\bmod243$ and $w=4z$.
Then $4w,2Rw$ are $80,26$ modulo $81$ respectively.
Each admits three successive odd predecessors prime to
three, as shown by the representatives
$80,53,35,23$ and $26,17,11,7$. Each inversion loses
one power of three in the congruence. Three applications
of $a\mapsto1/2+3a/2$ to one give $23/4$. Thus
$$
 f(w)\ge f(4w)/4+3f(2Rw)/4\ge23/4,\qquad f(z)\ge23/16.
$$
This proves the claim, using $f(3x+1)\ge1$ for all other $s$.

Write $g=v_2(3x+1)$, $Sx=(3x+1)/2^g$, $t_x=1/(3x+1)$
in the rest of this section. The site $3x+1$ enters the
cycle at $Tx$ and is off the cycle since $x$ already
precedes $Tx$ there. Take one additional entrance when
$$
 e=e(s,g)=
 \begin{cases}
  12 & g=3,4\text{ and }s=0,\\
  3\cdot2^g/16 & g\ge5,\\
  0 & \text{otherwise}
 \end{cases}
$$
is positive. For $1\le j\le\lfloor(g-1)/2\rfloor$,
$T^{2j+1}x=(3x+1)/2^{2j+1}\equiv2\bmod3$ has odd
predecessor $z_j=(x-(4^j-1)/3)/4^j$. Its cycle predecessor
is even. Since $z_j\equiv x-j\bmod3$, take the largest
allowed $j$, decreasing it by one if necessary to avoid a
multiple of three. When $g=3,4$ and $s=0$ one has $x\equiv2$
modulo three so $j=1$ works. For $g\ge5$ there are at least
two choices and the selected $4^j\ge2^g/16$. Consequently
$1/z_j>3\cdot4^jt_x\ge e t_x$.

The runs $Tx,\ldots,T^gx$ partition the cycle as $x$ runs
over odd sites. The selected sites enter at distinct places.
Their visitor sets are disjoint since the step after a visit
enters the cycle forever. Apply (12) off the cycle to obtain
$$
 \kappa d_C\ge c_*\sum_{x\in C,\ x\ {\rm odd}}(1+b_s+e)t_x .
 \tag{14}
$$
To sum the surplus set $a=(3,0,55/3,13,9,0)$ and
$s'=\min(5,v_3(Sx-1))$. Then
$$
 34(b_s+e)\ge1-a_s+(2^g/3)a_{s'}.                              \tag{15}
$$
For odd $g$, $s'=0$. At $g=2$ one has $s'=\min(5,s+1)$.
At $g=4$ with $s>0$ one has $s'=1$ from
$Sx-1=3(x-5)/16$. Substitution bounds the right side by
the entries below, each at most $34(b_s+e)$.
$$
 \begin{array}{c|rrrrrr}
 g\backslash s&0&1&2&3&4&5\\\hline
 1&0&3&-46/3&-10&-6&3\\
 2&-2&229/9&0&0&-8&1\\
 3&6&9&-28/3&-4&0&9\\
 4&862/9&1&-52/3&-12&-8&1
 \end{array}
$$
For $g\ge5$ use $1+(55/9)2^g\le34e$. Since
$t_{Sx}=2^g/(3(3x+1)+2^g)\le2^gt_x/3$ and all $a_s\ge0$,
multiply (15) by $t_x$ and sum. The two potential terms
cancel as $S$ permutes the odd sites. Thus (14) yields
$$
 \kappa d_C\ge\frac{35}{34}c_*\sum_{x\in C,\ x\ {\rm odd}}t_x
 \ge\frac{35}{34}\frac{6m_C}{6m_C+1}\,c_*\,d\ln2 ,
 \qquad m_C=\min C .                                           \tag{16}
$$
For the last inequality use the trapezoid bound
$\ln(1+t)\le t(2+t)/(2(1+t))$ at $t=1/(3x)$.
The minimum is odd and $3,5,8,4,2,1$ reach one, so
$m_C\ge7$ on every extra cycle. This gives $735/731$
as claimed. It makes no assertion that a smallest start
missing one lies on a cycle.

## 7. Comparing decimal classes

Let $E$ be any event in the joint endpoint and count at
a date with $(L-l_0)/V\to+\infty$. Take an integer
$3\le h\le C\ln u$ and $m=10^h$ with $C$ fixed.
Use $p$ for the full probability and $p_a$ for $m/K$
times the number from class $a\bmod m$ passing the event.
In classes $a\equiv4\bmod8$ the optional pair test costs
at most $m/K$. Indeed $8v+4,8v+5$ both reach $3v+2$ in
three steps with one odd departure. Only $y=K$ can fail
through the cutoff. All estimates allow dependence on $C$.

Fix $A>0$, set $B=A+6$ and use $\delta\in(0,1)$ from
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] at exponent $B$ and time constant one.
Put
$$
 r=\lfloor\delta u/8\rfloor,\quad
 D_i=\lfloor3^i2^{-r}K\rfloor,\qquad
 f_i=\Pr_{1\le z\le D_i}
  \{(T^{L-r}z,i+J_{L-r}(z))\in E\}
$$
with uniform $z$. Each word of $r$ parities and $i$ ones
specifies one class modulo $2^r$ with
$T^r y=3^i2^{-r}y+U$, $0\le U<3^i$. This follows by
successively fixing the next binary digit, since the
numerator slope is odd. The affine recursion gives
$U\le(3/2)^i-1$. The class $a$ fixes the first $h$ parities.
Write $j=J_h(a)$ using a positive representative. Each
extension selects one class modulo $2^r5^h$. Its image
lies on a progression of step $3^i5^h$ in the interval
$(U,3^i2^{-r}K+U]$. Replacing the interval by $[1,D_i]$
on integer sites costs $O(1)$ points. This and the
rounding of class sizes cost $O(2^r5^h/K)$ relatively
to the sample size per word. For unrestricted starts omit
the factor $5^h$. For all $i$ eventually
$$
 \log_2 D_i\ge u-r-1,\qquad
 L-r\ge\log_2 D_i,\qquad 3^i5^h\le D_i^\delta .
$$
Indeed $\log_2 D_i\le u-r+\theta r$ and $1/\gamma>1+\theta$.
L13897 on $[1,D_i]$ with unit step erases the progression
condition for the joint event with error $O_B(u^{-B})$.
Average over the words to obtain
$$
 p=\sum_i b_r(i)f_i+O_B(u^{-B}),\qquad
 p_a=\sum_i b_{r-h}(i-j)f_i+O_B(u^{-B}).                        \tag{17}
$$
In particular classes with equal $j$ agree up to this
additive error.

Let $I$ have law $b_r$. Write $X=(2I-r)/r$,
$\Delta_a=2j-h$, $M_1=\mathbb E[f_I X]$ and
$M_2=\mathbb E[f_I(X^2-1/r)]$. The likelihood ratio is
$$
 R(i)=\frac{b_{r-h}(i-j)}{b_r(i)}
      =\frac{2^h(i)_j(r-i)_{h-j}}{(r)_h},
$$
where $(i)_j$ is a falling factorial. On
$|X|\le C_B\sqrt{(\ln u)/r}$ Taylor expansion of the logs
of the factors gives
$$
 \ln R(I)=\Delta_a X-\tfrac h2 X^2+
 \frac{h-\Delta_a^2}{2r}
 +O(h|X|^3+h^2|X|/r+h^3/r^2).
$$
Indeed the constant numerator at order $1/r$ is
$-j(j-1)-(h-j)(h-j-1)+h(h-1)/2$. Exponentiating gives
$$
 R(I)=1+\Delta_a X+\tfrac12(\Delta_a^2-h)(X^2-1/r)
       +O\big(h^3(|X|+r^{-1/2})^3\big).
$$
Take $C_B$ sufficiently large. The fair binomial tail
bound gives $O_B(u^{-B-2})$ mass outside this band for
both laws in (17), since the shift is $O(\ln u)$.

For $p\ge u^{-A}$ put $z_p=\ln(2/p)$. For $q=1,2,3$
we have $\mathbb E[f_I |X|^q]\ll_A p(z_p/r)^{q/2}$.
Integrate
$\mathbb E[f_I[|X|>v]]\le\min(2p,2e^{-rv^2/2})$
against $qv^{q-1}$ with the split at $\sqrt{2z_p/r}$.
Thus (17) implies
$$
 \frac{p_a}p=1+\Delta_a\frac{M_1}p+
    \frac{\Delta_a^2-h}{2}\frac{M_2}p+
    O_A\big(h^3(z_p/u)^{3/2}\big).                              \tag{18}
$$
The error is $o(hz_p/u)$ and the first two absolute moment
bounds give the relative estimate in the statement. For
$p<u^{-A}$ the bounded likelihood on the band and negligible
tails give $p_a=O_A(u^{-A})$. Consequently, without a lower
bound on $p$,
$$
 |p_a-p|\ll_A p(\ln u)^{3/2}/V+u^{-A}.                         \tag{19}
$$

## 8. The bias on a fixed cycle

Take $E=\{(x,k)\}$ with $x$ on a fixed cycle and $|Z|\le Z_0$
in (11). Then $p\asymp_{C,Z_0}1/V$ by (10) and (11).
Use (17) with $A=1$. Write $u_i=\log_2 D_i$,
$W_i=(2i-r)/\sqrt r$, $\lambda=\sqrt{\gamma r/u}$.
Here $C$ in subscripts denotes the cycle and the bound on
$h/\ln u$ remains fixed. Uniformly in $i$,
$$
 u_i=u-r+\theta i+O(2^{r-u}).
$$
The phase of the shorter problem is $s+O(2^{r-u})$.
Substituting $u_i,L-r,k-i$ into the displacement gives
$\sqrt{u/u_i}(Z-\lambda W_i)+o(1)$. For bounded $W_i$,
$L-r-u_i/\gamma=L-l_0+O(V)$, so (11) applies, and
$u_i/u=1-\lambda^2+O(1/V)$. Thus
$$
 V f_i=2\kappa\sqrt\gamma\, B_x(s)
   \frac{\varphi((Z-\lambda W_i)/\sqrt{1-\lambda^2})}
        {\sqrt{1-\lambda^2}}+o_{C,Z_0}(1)
$$
on any fixed bounded range of $W_i$. Uniformity follows
by taking sequences there. For other $i$ use (8), valid
at every date, to obtain $V f_i\ll_C1$ since $u_i\asymp u$.

The binomial tails allow truncation of $W_I$ also against
$W_I$ and $W_I^2-1$. By the central limit theorem the
remaining averages converge to the Gaussian averages,
uniformly for bounded $Z$ by compactness and continuity.
For independent standard normals $G,G'$ the displayed
density at $W_i=G$ is the conditional density at $Z$ of
$\lambda G+\sqrt{1-\lambda^2}G'$ given $G$. Its averages
against $1,G,G^2-1$ equal $\varphi(Z)$ times
$1,\lambda Z,\lambda^2(Z^2-1)$ by normal conditioning.
Divide by (11) and use $X=W_I/\sqrt r$. This gives
$$
 \frac{M_1}p=\frac{\sqrt\gamma}{V} Z+o_{C,Z_0}(1/V),\qquad
 \frac{M_2}p=\frac{\gamma}{u}(Z^2-1)+o_{C,Z_0}(1/u).             \tag{20}
$$
The uniform upper bound for $Vf_i$ and the binomial
third absolute moment give $O_{C,Z_0}(h^3/V^3)$ in place
of the error in (18). For $\Delta_a=0$ this proves the
stated second-order bias. The class $0\bmod m$ has
$\Delta_a=-h$, so the largest absolute deviation over
all classes has the claimed first-order size.

## 9. Taking the least class and restricting the exits

Equation (19) holds simultaneously for all classes and
joint groups. With $A>1$ the scaled additive error is
$o(1)$ and the relative error tends to zero. Thus taking
a minimum over any nonempty family of classes within
each group and scaling by $m$ preserves the limit of the
unsplit maximum, also for infinite limits. This works
as well for the two whole-group tests based on return
of the endpoint.

For the restricted rows $K=3t+1$, $L=\lceil\theta K\rceil$,
$b=\lfloor u\rfloor$ and $k\le K-2b$, a first visit at
the observation date would require
$$
 y\ge D_*x2^{L-\theta k}\ge D_*x2^{2\theta b}>K
$$
eventually. Thus only periodic targets contribute.
For fixed $x\ge3$ on a cycle, $3\nmid x$ and $x\le K$
eventually. Also $k_c=Q\theta K/P+O_C(u)$ with
$0<Q\theta/P<1$, so the block in Section 4 lies in the
permitted range for all large $K$. It gives the lower
bound for each such $x$, and (8) gives the upper bound
when $\mathcal B$ is finite. The class comparison proves
the limit with either pair convention. Formulae (10) and
(16) give the absolute lower threshold when a second cycle
exists.
