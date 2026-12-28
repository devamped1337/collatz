---
name: theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/_proof
desc: |
  The discount fixes the mass of a conserved flow. Average
  a clipped power of a ternary density over many short paths
  for a lower bound. A current on shortcut edges gives the
  matching upper bound and strict convexity forces the profile.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/_index|L16157]]. Write $T(2y)=y$,
$T(2y+1)=3y+2$, $\lambda=2\kappa=\ln(4/3)$,
$\omega(x)=x^{-1-s}$ and $q=p/(p-1)$. The exponents $p,q$
stay in compact subsets of $(1,\infty)$ in either regime.

## 1. Input estimates and two averages

Here are the precise facts used from the two inputs.
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]],
$R_k\to R$ in first norm, $m(R>t)\sim A/t^2$ with
$0<A<\infty$, and $m(\sup_k R_k>t)\ll t^{-2}$ for $t\ge2$.
By [[theory/g2_divergence/L14500_critical_current_nonattainment/_proof|L14500, Section 1]],
$$
                 \|R_k-R\|_1\ll\exp(-c\ln^2 k)                   \tag{5}
$$
for some $c>0$. The component of one for $T$ consists of
the positive starts reaching one and has positive natural
density $\rho$. Its even part has density $\rho/2$, since
halving an even start preserves membership. Thus the
odd part $V$ has the stated relative density and
$$
 \sum_{\substack{x\in V\\ 2^\ell\le x<2^{\ell+1}}}1/x
                       \longrightarrow \rho\ln2/2.              \tag{6}
$$
In the same sum over any subinterval of that octave, a
factor depending only on $x\bmod3^k$, $k=O(\sqrt\ell)$,
bounded by a fixed polynomial in $\ell$, can be replaced
by its uniform mean up to $O_B(\ell^{-B})$ absolute error
for any fixed $B$. This is the parity-restricted component
estimate in Section 1 there. Partial summation allows
the extra factor $x^{-s}$ at the same cost. In particular
$\sum_V\omega\sim N\rho/2$ by (6) and summation of
$2^{-\ell/N}$, since the discount varies within each
octave by a relative $O(1/N)$.

A separate average uses **all** odd sites of an octave.
Let $g(x)$ be the exponent of two in $3x+1$. A prescribed
list of $b$ consecutive odd gaps starting at $x$, of total
$L$, is one odd class modulo $2^{L+1}$. It fixes the first
$L$ shortcut departure parities and an odd site at date $L$.
Adding $2^i$ preserves the first $i$ bits and changes the
site then by $3^{J_i}$, with $J_i$ the number of odd
departures so far. Thus parity words give a bijection.
When $\ell\ge5b+2$ every list with $L\le5b$ has exactly
its independent probability $2^{-L}$ on the uniform odds
of the octave. The remaining probability is exponentially
small in $b$, since $\mathbb E(4/3)^{G_i}=2$. For a
nonnegative test an upper bound for its uniform mean
also bounds its normalized $\omega$ mean up to a constant
for $0<s\le1$.

## 2. The mass forced by the discount

From a feasible $h$ send mass one out from the root,
splitting the amount at each vertex among the children
with capacities $h(x)/x$. Fill in increasing child order.
The sum of capacities suffices by $Kh\ge h$, even when
infinite. If a positive amount remained after the countable
split, every capacity would have been exhausted with
total less than the amount to split. Thus one obtains a
conserved flow $f(x)\le h(x)/x$. Replacing $h(x)$ by
$xf(x)$ only decreases the cost and gives $Kh=h$. This
proves the assertion about the infimum.

For the lower bound take any such flow of cost $O(N\ln N)$
and write $h(x)=xf(x)$ for its amplitude.
It suffices to consider this range because Section 4 will
give a feasible comparison of that order. Write
$$
 \nu(x)=f(x)x^{-s}=h(x)\omega(x),\qquad M=\sum_V\nu(x),\qquad
 d(x)=\ln(x/Ux)=g(x)\ln2-\ln(3+1/x).
$$
Hölder gives $M=O(N(\ln N)^{1/p})$. Conservation gives
$$
          \sum_{x\in V,\ x>1}\nu(x)(e^{sd(x)}-1)=1 .             \tag{7}
$$
The exponential term sums to $M$ by pushing each child
to its parent. The subtracted sum is $M-1$. In particular
the deleted loop matters.

The class with gap $g$ starts at a site at least $2^g/6$
and has step $2^{g+1}$. Bounding its sum by the first
term plus an integral gives $\omega$-mass $O(N2^{-g})$.
Since $|d|\ll 1+g$, Hölder now gives
$\sum_V\nu (1+g)^2 e^{s|d|}\ll N\ln N$ for $N$ large.
Expanding (7) with remainder bounded by
$s^2d^2 e^{s|d|}$ and dividing by $s$ gives
$$
      N=\ln2\sum_V\nu g-\ln3\,M+o(N).
$$
Indeed $d(1)=0$ and the correction
$\sum\nu\ln(1+1/(3x))$ costs $O((N\ln N)^{1/p})$
by $\sum\omega x^{-q}=O(1)$. Also
$\|U_*\nu-\nu\|_1=O(\ln N)$. To see this, use conservation with
the factors $e^{sd}$ on the children, bound their
removal by $\sum\nu s|d|e^{s|d|}$, and add the single
root mass since $U1=1$ in this push. Thus shifting a
bounded test forward by $j$ costs $O(j\ln N)$ times
its supremum in the $\nu$ integral.

Truncate $g$ at $(\ln N)^2$, at cost $o(N)$ against
$\nu$ by the gap tail and Hölder. Average the truncated
test over $b=\lfloor\sqrt N\rfloor$ forward dates starting
with zero. The shift estimate costs $O(b\ln^3 N)=o(N)$.
Under independent gaps this average has variance $O(1/b)$
and mean differing from two by $O(2^{-(\ln N)^2})$.
Its $q$th absolute moment about two is $O(N^{-c_1})$
for some $c_1>0$. For $q\le2$ use the second moment,
and above two multiply that moment by a power of $\ln N$.
The octave comparison in Section 1 transfers the estimate
to $\ell\ge5b+2$, since the truncated average is bounded
by $(\ln N)^2$. Hence the error against $\nu$ there is
$$
 O\left((N\ln N)^{1/p}(N^{1-c_1})^{1/q}\right)=o(N).
$$
Earlier octaves cost $O((N\ln N)^{1/p} b^{1/q}\ln^2 N)=o(N)$.
This proves $\sum\nu g=2M+o(N)$ and therefore
$$
                          M\sim N/\lambda .                     \tag{8}
$$
No assumption on gap independence along a flow is needed.

## 3. A lower bound from the ternary density

Fix $0<\epsilon<1/4$ and put
$$
 k=\lceil N^{\epsilon/8}\rceil,\qquad
 D=\lceil N^{1-\epsilon/2}\rceil,\qquad J=20D .
$$
In the moving regime use $L=N^{1-\epsilon}$. For fixed $p$
use a fixed $L\ge2$. Set
$$
 F=\min(R_k,L),\quad \phi=F^{p-1},\quad
 B=\int R_k\phi\,dm,\quad C=\int F^p\,dm .
$$
In the moving case,
$$
 B-C=O(1),\qquad
 C\sim 2A\ln N\int_0^{1-\epsilon} e^{au}\,du .                  \tag{9}
$$
In fact $B-C=L^{p-1}\int(R_k-L)_+\,dm\ll L^{p-2}$.
Replacing $R_k$ by $R$ in the clipped power costs at most
$pL^{p-1}\|R_k-R\|_1=o(1)$ by (5). Integrate
$pt^{p-1}m(R>t)$ from zero to $L$. The part below one
is bounded. Above one, setting $t=N^u$ gives the integrand
$pN^{(p-2)u}t^2m(R>t)$ after division by $\ln N$.
Dominated convergence proves (9). For fixed $1<p<2$ both
$B$ and $C$ tend to $\int R^p\,dm$ on taking $N\to\infty$
and then $L\to\infty$. The two functions of $R_k$ are
Lipschitz for a fixed cap, and the tail bound gives
integrability of $R^p$.

Use $W(y)=\mathbf1_{y\ge2^J}\phi(y)$ on odd integers.
The averaging on $V$ in Section 1 gives
$$
 \sum_V\omega W^q\sim N\rho C/2 .                               \tag{10}
$$
Here $k=O(\sqrt\ell)$ above the cutoff, and $L^p$ there
is polynomially bounded in $\ell$. The discarded mass
before multiplication by $C$ is $O(J)=o(N)$.

If $\tau(x)$ denotes odd depth, conservation gives for $j\ge1$
$$
 \sum_V\nu W
  =\sum_{\tau(x)\ge j}f(x)(U^jx)^{-s}W(U^jx)
  \ge 2^{-sj}\sum_{\tau(x)\ge j}\nu(x)W(U^jx),                  \tag{11}
$$
since $Ux\le2x$. Average over $k\le j<k+D$. Restrict on
the right to $x\ge2^{2J}$ and to lists of the first $k+D$
gaps with total at most $5(k+D)$. All the sites tested
then exceed $2^J$ for large $N$ since $Ux\ge x2^{-g(x)}$.
Thus no depth or height cutoff in (11) removes a retained
term.

Under independent gaps the residue of $U^j x$ modulo
$3^k$ is determined by the last $k$ gaps alone. Iteration
of $y\mapsto(3y+1)/2^g$ leaves zero coefficient on the
initial value modulo $3^k$ and the offset defining $R_k$
with those gaps read backwards. The density is $R_k$.
Thus before the restriction on gap totals,
each test $\phi(U^j x)$ has mean $B$, and tests $k$ or
more dates apart are independent. In the moving case
$$
 \int R_k\phi^2\,dm\ll L,\qquad
 \operatorname{Var}\left(\frac1D\sum_{j=k}^{k+D-1}\phi(U^j x)\right)
                      \ll kL/D\ll N^{-3\epsilon/8}.
$$
Indeed $\phi^2\ll1+F^2$ since $L^{2|p-2|}=O(1)$.
The integral of $R_k^3$ below $L$ and $L^2$ times that
of $R_k$ above $L$ are both $O(L)$ by the tail bound.
Count the pairs of overlapping windows and use
Cauchy–Schwarz. At fixed $p,L$ the variance is $O_L(k/D)$.

In either case the $q$th absolute moment of the average
about $B$ is $O(N^{-c_2})$ for some $c_2>0$. As before use
the second moment for $q\le2$. For $q>2$ the extra factor
$(2L^{p-1})^{q-2}$ is bounded, since either $L$ is fixed
or $q-2=O(1/\ln N)$. Setting the average to zero when
the total exceeds $5(k+D)$ costs exponentially little
even after taking this moment. The all-odd comparison of
Section 1 and Hölder as in Section 2 show that the integral
of the resulting average against $\nu$ on $x\ge2^{2J}$
is $B\sum_{x\ge2^{2J}}\nu(x)+o(N)$. The excluded small
sites have $\nu$-mass $O((N\ln N)^{1/p}J^{1/q})=o(N)$.
Since $s(k+D)=o(1)$, (8) and (11) give
$$
 \sum_V\nu W\ge(1-o(1))NB/\lambda .
$$
Hölder with (10) gives
$$
 E(h)\ge(1-o(1))N\frac{(B/\lambda)^p}{(\rho C/2)^{p-1}} .       \tag{12}
$$
For fixed $p$ let $L\to\infty$ after the limit in $N$.
In the moving regime apply (9) and let $\epsilon\downarrow0$.
Since $\lambda=2\kappa$, these give the lower bounds in
(1) and (2).

## 4. A comparison on the actual tree

Write $Z(x)=\kappa\rho\, z(x)$ using the same formula on
**all** positive integers. We first estimate $E(z)$ on $V$.
In an octave of index $\ell\ge3$ put $L_\ell=\ell\ln^2\ell$
and $C_\ell=\int\min(R,L_\ell)^p\,dm$. Its contribution
before division by $(\kappa\rho)^p$ is
$$
 (1+O(1/N))2^{-\ell/N} C_\ell
             \sum_{x\in V,\ 2^\ell\le x<2^{\ell+1}}1/x
                       +O(\ell^{-2}).
$$
Use Section 1 for the periodic factor, then (5) with the
polynomial Lipschitz bound for the clipped power.
For fixed $p<2$ the moments $C_\ell$ increase to
$\int R^p\,dm$. In the moving case, uniformly when
$\ell/N$ is in a compact subinterval of $(0,\infty)$,
$$
                  C_\ell/\ln N\longrightarrow 2A H(a).
$$
This follows from the integral in (9) since
$\ln L_\ell/\ln N\to1$ uniformly there. For all $\ell\ge3$
the same tail bound gives, with a fixed $C_0$,
$$
 C_\ell \ll (1+\ln\ell)\exp(C_0\ln\ell/\ln N).
$$
Thus $C_\ell/\ln N$ is bounded by a fixed polynomial in
$1+\ell/N$ for large $N$. Equation (6) and a Riemann sum
in $v=\ell\ln2/N$ now give exactly the equivalents in
(1) and (2) for $E(z)$. In fact the central ranges have
weight proportional to $e^{-v}\,dv$, and the polynomial
bound controls both omitted ends.

For the amplitude coordinate fix $0<r<1$ in the moving
regime. On those same compact ranges the threshold
$T_r=\kappa\rho N^r$ is less than $L_\ell$ eventually.
Replace $L_\ell$ by $T_r$ in the clipped moment. Its
equivalent divided by $\ln N$ becomes
$2A\int_0^r e^{au}\,du$. To count just $z\le N^r$
one must subtract the plateau above $T_r$. Its cost in
each such octave before normalization is $O(T_r^{p-2})$
plus a summable error, by applying Section 1 to
$T_r^p\mathbf1_{R_{\lfloor\sqrt\ell\rfloor}>T_r}$ and
using the uniform tail bound. This cost is $O(1)$.
The change from $\ell\ln2/N$ to $\ln x/N$ is at most
$\ln2/N$. Thus the limits on rectangles with height in
a compact interval of $(0,\infty)$ and log amplitude
at most $r$ give (4) for the energy law of $z$. Letting
$r$ approach zero and one controls the two amplitude tails.

We next exhibit feasible comparisons. Use the nonnegative
current extracted in
[[theory/g2_divergence/L14500_critical_current_nonattainment/_proof|L14500, Section 2, after (6)]]
before the signed correction. On the shortcut component of
one and for fixed $0<\delta<\kappa\rho$ it gives a current
$j(x)$ along $x\to Tx$ with
$$
 0\le j(x)\le Z(x)/x,\qquad
 Dj(y)=\sum_{Tx=y}j(x)-j(y)\ge0,\qquad
 \sum_y Dj(y)\ge\kappa\rho-\delta ,
$$
where $Dj$ is supported on a finite set. That extraction
uses the full component including the two cycle arrows.
Here $j(1)=j(2)=0$ by the cap. From each $y\ne1$ with
$Dj(y)>0$ send this amount along the forward path to the
first visit to one. These are finite paths by membership
in the component. The resulting current $j'$ has no
outgoing mass at one, incoming mass $b_\delta\ge\kappa\rho-\delta$
there, and zero imbalance elsewhere. Only finitely many
values changed.

At odd $y$, unfold incoming mass through $2y,4y,\ldots$.
The remainder $j'(2^k y)$ tends to zero by the cap away
from the finite changes. The other incoming terms are
exactly $j'(x)$ at odd $x>1$ with $Ux=y$. Hence
$h_\delta(1)=1$ and $h_\delta(x)=xj'(x)/b_\delta$ on
$V$ above one give $Kh_\delta=h_\delta$. Outside a finite set,
$$
           0\le h_\delta(x)\le\frac{\kappa\rho}{\kappa\rho-\delta}z(x).
                                                                    \tag{13}
$$
The cost of the exceptional set is bounded for fixed
$\delta$. Take the upper limit in $N$ and then let
$\delta\downarrow0$ to obtain the matching upper bounds.

## 5. Stability

Take $\delta\downarrow0$ sufficiently slowly with $s$ that
the exceptional sets of (13) cost $o(I)$ for $h_\delta$
and $z$. This is possible by using a sequence of fixed
$\delta$ and increasing the threshold in $N$ at each step,
since $I\to\infty$. The energies of $h_\delta$ and of the
inflated comparison on the right of (13) are both asymptotic
to $I$. For $b\ge c\ge0$ we have $(b-c)^p\le b^p-c^p$.
Apply this off the exceptional set and then remove the
inflation, whose factor tends to one. The triangle inequality
in weighted $L^p$ gives $E(h_\delta-z)=o(I)$.

Let $h$ be any near minimizer. Its midpoint with $h_\delta$
is feasible by linearity of the constraints. The integrated
convexity gap of their $p$th powers at the midpoint is
therefore $o(I)$. For each $\eta>0$, when two nonnegative
numbers differ by at least $\eta$ times their sum, this gap
dominates a fixed positive multiple of the sum of their
$p$th powers. Normalize the sum to one and use strict
convexity and compactness of the exponent range. Elsewhere
the $p$th power of the difference is bounded by
$2^{p-1}\eta^p$ times that sum of powers. Let $\eta\downarrow0$.
Thus $E(h-h_\delta)=o(I)$, proving (3).

Finally $|h^p-z^p|\le p|h-z|(h+z)^{p-1}$ and Hölder
give total variation distance $o(1)$ between the two
normalized energy laws on sites. Under the law of $z$,
the $p$th moment of $|h/z-1|$ is at most $E(h-z)/E(z)$.
Consequently the ratio tends to one in probability.
Zeros of $h$ have vanishing probability under this law,
and carry no mass in its own energy law. The log amplitudes
divided by $\ln N$ therefore have the same joint limit
with height, which proves (4).
