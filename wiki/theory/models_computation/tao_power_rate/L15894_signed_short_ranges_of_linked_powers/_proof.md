---
name: theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/_proof
desc: |
  Express a partial sum as the difference of two unsigned
  crossing counts. At a small starting height, sum late
  crossings by disjoint intervals and a rational mesh.
  The difference of the binomial kernels then resolves
  a window shorter than the square root of the date.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/_proof

[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/_index|..]]

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/_index|L15894]].
The unsigned transition fixes the mass of an initial row.
The short range needs a separate bound on later contributions
to the signed count.

## 1. The crossing at one power

For $W>0$ write
$$
 \begin{aligned}
 A_t(W)&=W^{-1}\#\{x\ge1:Z_t(x)\le W\},\\
 S_t(W)&=W^{-1}\sum_{Z_t(x)\le W}(-1)^{x+1}.
 \end{aligned}
$$
Let $a_j$ be the time just after the $j$-th odd departure,
$a_0=0$. These times exist since a positive integer cannot
halve indefinitely. Each halving leaves $Z$ unchanged.
The definition of $U$ gives, by induction,
$$
 U^j(x)=2^{a_j-j}T^{a_j}x,\qquad
 Q_j(x):=(2/3)^j U^j(x)=Z_{a_j}(x).
$$
Indeed the power of two in the first identity is preserved
by $U(2y)=2U(y)$, and each halving before the next odd
departure adds one to its exponent. Thus $Z_t=Q_{J_t}$.
At odd $u$, the equation $U^j(x)=2^{t-j}u$ with $t\ge j$
holds exactly for $J_t(x)=j$, $T^t x=u$. The remaining
$t-a_j$ steps are all halvings.

For a crossing $Z_s(x)\le 2^t3^{-l}<Z_{s+1}(x)$ at $s<t$,
the current site $u=T^s x$ must be odd. With $j=J_s(x)$
the height increases by $2^s3^{-j-1}$, so the test is
$$
 u\le 2^{t-s}3^{j-l}<u+1/3,\qquad 1\le l-j\le t-s.             \tag{4}
$$
Indeed $j\ge l$ would give an even integer in the interval,
and $3^{l-j}\le 2^{t-s}$ gives the upper bound.

For $t=n$, $l=m$, this is exactly the pair of tests in
the sum for $F_{m,b}$, with $r=n-s$, $d=m-j$, and
$s-j=b+d-r\ge0$. Conversely each such pair counts the
starts in the preceding equation for $U^j$. The powers
$r\le R$ collect the crossings in $[n-R,n)$, each start
at most once. Thus, with $P=[\lfloor X\rfloor\text{ odd}]$,
$$
          F_{m,b}(R)=P+X(S_n(X)-S_{n-R}(X)).                    \tag{5}
$$
At $R=n$ this is $XS_n(X)$. If $Z_n\le X$ then
$J_n\ge m$ since $T^nx\ge1$, hence $Q_m\le X$.
Conversely, if $Q_m\le X$, a crossing before $n$ would
have $j<m$ by (4), violating $Q_m\le X$. This proves
the stated full count.

For fixed $e\ge0$ and odd $u$, $s_j(2^e u)$ depends
only on $u\bmod 3^j$. At $j=0$ only $e$ matters.
For $j\ge1$ a predecessor with valuation $k$ requires
$0\le k\le e$ and has odd part $(2^{e+1-k}u-1)/3$.
Keep all integral values, necessarily positive and odd.
Their integrality and residues modulo $3^{j-1}$ are
known, so induction proves the assertion. In the sum
at a given $r$, $2^r\bmod 3^m$ gives both $v_d(r)$
and $u_d(r)\bmod 3^{m-d}$ by division by $3^d$.
Oddness of $u_d(r)$ is that of $v_d(r)$ since $r\ge1$.

## 2. A signed estimate at one date

Write $\mathcal N$ and $\varphi$ for the standard normal
distribution function and density. Use binary logarithms.
For $t\to\infty$ and
$v=(\log W-\gamma t)/((\theta/2)\sqrt t)$ bounded, we have
uniformly
$$
 \begin{aligned}
 A_t(W)&=\kappa+(1-\kappa)\mathcal N(v)+o(1),\\
 S_t(W)&=\frac{1-\kappa}{\sqrt t}\varphi(v)+o(t^{-1/2}).
 \end{aligned}                                                   \tag{6}
$$
For the first line use
[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_index|L15866 (4)]]
at level $\log W$. There the binomial distribution function
is $\Pr(t-\theta\,{\rm Bin}(t,1/2)\le\log W)$, which equals
$\mathcal N(v)+o(1)$ uniformly by the central limit theorem.
The difference between $A_t(W)$ and this probability is
$\kappa+o(1)$ times the complementary probability.

We will also use the unsigned limits as $\log W\to\infty$
when $t$ is far from $(\log W)/\gamma$. Uniformly for
any fixed $0<\delta<1$,
$$
 \begin{array}{ll}
 A_t(W)=1+o(1)& (t\le(1-\delta)(\log W)/\gamma),\\
 A_t(W)=\kappa+o(1)& (t\ge(1+\delta)(\log W)/\gamma).
 \end{array}                                                     \tag{7}
$$
The fraction decreases weakly with $t$, between one and
$W^{-1}\#\{x:Q(x)\le W\}$, whose limit is $\kappa$ by
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]].
Use (6) for the unsigned count at dates nearest to
$(\log W)/\gamma\pm K\sqrt{\log W}$, then let $K$ tend
to infinity. Also $\kappa<1$. In fact the first minimum
of $2^{i/128}T^ix$ is attained at site one for a positive
limiting fraction of starts by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]].
These starts have infinite $Q$ since each subsequent
two-step lap multiplies $Z$ by $4/3$. Always $Q(x)\ge x$.

To obtain the second line of (6), let $L=\log W\to\infty$,
$t\ge L$, and $1\le h\le L/2$ be integral. Put
$W_i=W2^{-h}3^i$ and $b_h(i)=2^{-h}\binom hi$, zero off
its support. For each $D>0$,
$$
 S_t(W)=\sum_{i=0}^h b_h(i)\frac{2i-h}{h}\,A_{t-h}(W_i)
                 +O_D(L^{-D}).                                 \tag{8}
$$
In the first step, even starts contribute $-A_{t-1}(W/2)/2$.
Odd starts give the test at threshold $3W/2$ on sites
$y\equiv2\bmod3$, since these are exactly the images
of positive odd starts. Replace the class by a factor
$1/3$ to get $A_{t-1}(3W/2)/2$ up to error. All later
splits have two positive signs. At each odd split use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
on the positive integers through the new threshold, with
step one and modulus three. The mask depends only on the
remaining site and odd count. The log length is comparable
to $L$, and the remaining time is at least $L/2$.
The normalized error is $O_D(L^{-D-1})$ per split,
including the effect of integer endpoints. Absolute
coefficients sum to one at each depth. Of all words with
$i$ ones the fraction starting with a one is $i/h$.
This gives (8).

Now take $h=\lfloor\epsilon t\rfloor$ for fixed
$0<\epsilon<\gamma/2$ in the central range of (6).
Under $b_h$ write $z=(2i-h)/\sqrt h$. The argument for
the unsigned fraction in (8) is
$(v+\sqrt{h/t}\,z)/\sqrt{1-h/t}$. After multiplication
by $\sqrt h$ the terms with $|z|>K$ cost at most $1/K$
since $\mathbb E z^2=1$. On bounded intervals apply the
first line of (6) and the central limit theorem. The
constant term contributes zero in the limit. Integration
by parts and convolution of normal densities give
$$
 \int_{\mathbb R} z\varphi(z)
   \mathcal N\!\left(\frac{v+\sqrt\epsilon\,z}{\sqrt{1-\epsilon}}\right)dz
       =\sqrt\epsilon\,\varphi(v).
$$
This proves (6), uniformly by taking convergent subsequences
of bounded $v$.

In (5) the two arguments are $-a/\sqrt2+o(1)$ and
$(-a+\beta c)/\sqrt2+o(1)$ for bounded $a,c$.
Also $X$ grows exponentially in $m$. This proves (1),
including the full comparison by $XS_n(X)$.

For (3) take $W=X$ with $Y\le X<2Y$ and write $L=\log X$.
Then $m\ge L/\gamma$, $n=L+\theta m$, and
$p=\lfloor(\log Y)/\gamma\rfloor\le n$.
At time $p$ the argument of (6) is $O(p^{-1/2})$.
At time $n$ use (8) with $h=\lfloor L/2\rfloor$.
For every $0\le i\le h$,
$$
 \gamma(n-h)-\log W_i
   \ge \gamma n-L-(\gamma+\theta-1)h
   \ge (\theta/2)(L-h).
$$
Since $\log W_i\asymp L$, the late case of (7) gives
$A_{n-h}(W_i)=\kappa+o(1)$ uniformly, with no upper bound
on $n$. The coefficients in (8) sum to zero and their
absolute sum is at most $1/\sqrt h$ by the binomial
variance. Thus $S_n(X)=o(p^{-1/2})$. Apply (5) and
$P/X=O(1/Y)$ to get (3).

## 3. The initial mass for a short range

Assume the hypotheses of (2) throughout the rest of the
proof. In particular $R/m^{1/4}\to\infty$ since $q\le R$.
For integers $t\ge R$, $l\ge0$ put
$$
 d=t-\theta l,\qquad W=2^d,\qquad
 G_{t,l}=A_{t-R}(W)-A_t(W).
$$
This is the fraction crossing during $[t-R,t)$.
It is between zero and one and vanishes when $d<0$,
or when $l=0$ by (4). Set it to zero for $l<0$.
Since $R<n$, the crossings from even starts at $(n,m)$
are in bijection by halving with all crossings at
$(n-1,m)$. The latter use threshold $X/2$. With the
normalizations above this gives
$$
      F_{m,b}(R)=P-X(G_{n,m}-G_{n-1,m}).                         \tag{9}
$$
The sign subtracts twice the even count from the unsigned
count in computing signed deletions.

Take $H=m^{1/8}$ and let $\chi$ be zero through $H$,
linear from zero to one on $[H,2H]$, and one thereafter.
Write $G^*_{t,l}=\chi(d)G_{t,l}$. At $t_0=2R$,
$$
       \sum_l G^*_{t_0,l}=(1-\kappa)\frac\gamma\theta R+o(R).     \tag{10}
$$
Indeed for fixed small $\epsilon>0$, omit $0\le d<\epsilon R$
and the intervals within $\epsilon R$ of $\gamma R$
or $2\gamma R$. This costs $O(1+\epsilon R)$ indices.
Elsewhere on $0\le d\le 2R$ the ramp is one for large
$m$, and (7) at $R,2R$ gives $1-\kappa+o(1)$ for the
difference inside $\gamma R<d<2\gamma R$, and $o(1)$
outside, uniformly. The strip has $\gamma R/\theta+O(1)$
indices. Let $\epsilon$ decrease to zero.

At $2R<t\le n$ with $d\ge H$ and $l\ge1$, split both
unsigned tests once as in (8). The log lengths for the odd
split are $d+O(1)$ and the remaining dates are at least
$(t-1)/2\ge (d-1)/2$. Thus L13897 (2) gives
$$
       G_{t,l}=\tfrac12(G_{t-1,l}+G_{t-1,l-1})+O_D(m^{-D})      \tag{11}
$$
for every $D>0$, using a sufficiently large inverse power
of $d$. For $l\le0$ the equality holds with zero error.

## 4. Crossings near the ramp

For $L\ge 2R$ put
$$
 M(L)=\sum_{2R\le t\le L}
       \sum_{H-1\le t-\theta l\le2H+1}G_{t,l}.
$$
We claim
$$
 M(L)\ll H(R+L/q),\qquad
 M(C\sqrt m)=o(HR)\quad\text{for every fixed }C>0.              \tag{12}
$$

Fix a contributing start $x\le2^{2H+1}$. At its crossing
date $s\in[t-R,t)$, put $j=J_s(x)$, $\xi_j=\log Q_j(x)$.
By (4),
$$
           \xi_j\le d<\xi_{j+1},\qquad 1\le l-j\le R.
$$
Group the odd counts $j$ into intervals $[iR,(i+1)R)$.
Within one such group $iR\le l<(i+2)R$ and
$d\in I_i=[\xi_{iR},\xi_{(i+1)R})$. The $I_i$ are
disjoint. Also split $d$ among unit intervals
$J_h=[\log x+h,\log x+h+1)$, $h=0,1,\ldots$.
For each $l,h$ there is at most one possible integer $t$,
with weight $2^{-d}\le2^{-h}/x$.

In a given group and unit interval, the number of $l$ is
$$
                   O(R|I_i\cap J_h|+R/q).                     \tag{13}
$$
Indeed the fractional part of $d$ is that of $-\theta l$.
For a convergent $p'/q$ of $\theta$, on any $q$ consecutive
indices the phases differ from a translated uniform grid
by at most $1/q$. This follows by fixing the first phase
and using $|\theta-p'/q|<1/q^2$ for the increments.
An interval of length $w\le1$ thus admits $O(qw+1)$
positions, endpoints included. Cover the $2R$ indices
by $O(R/q)$ such blocks. There are $O(L/R)$ groups since
$j<t$. Their lengths in $J_h$ sum to at most one.
Summing (13) over groups and then the geometric weights
over $h$ gives $O((R+L/q)/x)$. The harmonic sum over $x$
proves the first bound in (12).

For the second, first restrict the site $z=T^{i_0}x$
at the first minimum of $2^{i/128}T^ix$ to $z\le B$,
with $B$ fixed. Then
$$
 i_0\le128\log x\le400H,\qquad s\ge R,\qquad
 Z_s(x)=2^{i_0}3^{-J_{i_0}(x)}Z_{s-i_0}(z).
$$
Since $R/H\to\infty$, a bounded orbit of $z$ gives no
crossing here for large $m$. It is eventually periodic
and $Z$ grows exponentially on its periodic tail. Indeed
each lap contains at least one odd site, where $Z$ is
multiplied by $1+1/(3T^i z)>1$. The prefactor above is
at least $2^{-(\theta-1)i_0}$, so $Z_s(x)>2^{2H+1}$
eventually, uniformly over these finitely many tails.

An unbounded orbit has distinct sites, so it escapes.
The unconditional reciprocal sum in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives $Q(z)<\infty$ by the same product formula.
For such $z$ all crossing intervals $[\xi_j,\xi_{j+1})$
in use lie in the translate by $i_0-\theta J_{i_0}(x)$
of
$$
             [\log Z_{R-i_0}(z),\log Q(z)).
$$
Its length is $o(1)$ uniformly for the finitely many
$z\le B$. Intersect each $I_i$ in (13) with this common
interval before counting. The bound per $x$ becomes
$o(R)/x+O(L/(qx))$. For $L=C\sqrt m$ the second term is
$o(R)/x$ by hypothesis.

The omitted starts with $z>B$ have harmonic mass divided
by $H$ tending to zero in the iterated limit $m\to\infty$,
$B\to\infty$. This follows by partial summation from
the limiting probability on minimum sites in L13778 (a).
Apply the first bound per start to this part. This proves
(12).

## 5. Differencing the binomial kernels

For $t_0<t\le n$ put
$$
 E_{t,l}=G^*_{t,l}-\tfrac12(G^*_{t-1,l}+G^*_{t-1,l-1}).
$$
By (11) this is, apart from an error of total absolute
mass $O_D(m^{-D})$ for every $D$,
$$
 \tfrac12(\chi(d)-\chi(d-1))G_{t-1,l}
  +\tfrac12(\chi(d)-\chi(d+\theta-1))G_{t-1,l-1}.                \tag{14}
$$
Indeed only $O(m^2)$ cells can contribute to the error
and we multiply (11) by $\chi(d)$. The two differences
in (14) have magnitude at most $1/H$. Where they are
nonzero both the current and corresponding preceding
value of the log threshold are in $[H-1,2H+1]$.
The total absolute mass of (14) through date $L$ is
therefore $O(M(L)/H)$.

Set $E_{t_0,l}=G^*_{t_0,l}$. Iterating the recursion
to $n$ and $n-1$ with the same ramp gives
$$
 G_{n,m}-G_{n-1,m}=
    \sum_{t=t_0}^n\sum_l E_{t,l}K_{n-t}(m-l),
 \qquad K_s(j)=b_s(j)-b_{s-1}(j),
$$
since the ramp is one at both final points. Use
$b_{-1}=0$. Thus $K_0(j)=[j=0]$ and
$$
              K_s(j)=b_s(j)\frac{2j-s}{s}\qquad(s\ge1).
$$
Stirling's bounds give
$b_s(j)\ll s^{-1/2}\exp(-c_0(j-s/2)^2/s)$ for some
$c_0>0$ (use a binomial tail outside the middle half).
It follows that $K_{n-t}(m-l)=O(1/m)$ for $t\le n/2$.
For fixed $C$, the terms (14) up to $C\sqrt m$ thus
contribute $o(R/m)$ by (12).

On the support of (14),
$$
    m-l-(n-t)/2\le O(\sqrt m+H)-(1/\theta-1/2)t .
$$
For $t\ge C\sqrt m$ with $C$ large relative to the bound
on $|a|$, the kernel is therefore
$O(m^{-1}\exp(-c_1t^2/m))$ for some $c_1>0$.
This uses the Gaussian bound through $n/2$ and exponential
decay or empty support afterward, including the atom at
$n$. On $L<t\le2L$ with $L=2^i C\sqrt m$, $i\ge0$,
the contribution is at most
$$
       O\!\left(\frac Rm e^{-c_1 4^i C^2}
                       \left(1+\frac{2^i C\sqrt m}{Rq}\right)\right)
$$
by the first bound in (12). Summing and then increasing
$C$ makes the total negligible on the scale $R/m$.

Finally $t_0=2R=o(\sqrt m)$. Uniformly for
$0\le l\le t_0/\theta$, we have
$2(m-l)-(n-t_0)=a\sqrt m+o(\sqrt m)$, so Stirling gives
$$
 K_{n-t_0}(m-l)=\frac{a e^{-a^2/4}}{2\sqrt\pi\,m}+o(1/m).
$$
Multiply by the nonnegative mass in (10), use
$\gamma/\theta=\beta/2$, and take the minus sign in (9).
The initial parity term divided by $X$ is exponentially
small. This proves (2) with an additive error, including
when the leading coefficient vanishes.
