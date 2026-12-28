---
name: theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/increments
desc: |
  At one step the rounded reading retains a periodic function
  of the starting scale. Three choices of this phase give
  a fixed multiple of the product of the escape and cycle masses.
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/increments

***

We prove the [one-step laws](_index.md). Use (2) and (3) of
the [pair estimates](pair.md) and the two arrivals and
escape measure in the [main proof](_proof.md).

## Taking a single difference

The log growth per step belongs to $[\theta,2]$, so the
rounded growth is one or two. The oriented positive parts
have increments of magnitude at most one in either case.
For $j<N/2-B^{0.6}$ the early estimate in Section 3 of the
proof gives $o(1)$ for both scaled expected increments,
uniformly. Both terms in the proposed approximation also
vanish uniformly there. For $j$ above this cut the contribution
off $A_X$ is negligible by counted agreement. It suffices to
evaluate the conditional expectations of the two increments.

Take any sequence along which $u_j\to u$ on the extended
real line and $B+\theta j\to s$ modulo one. The two arrival
conditions are $G+R<cu$ and $G-R<cu$. This follows from the
predictions $j_i^*$ by (3). The comparisons in the main
proof hold away from strips of arbitrarily small fixed
width around the thresholds on this scale. For finite $u$
their limiting boundaries have zero probability, so we can
let the widths decrease to zero. At either infinite endpoint
use tightness of the counts. The upper row arrives last in
this limit.

Before the upper arrival both of its corrections at $j,j+1$
are negligible. The lower corrections are nonnegative. Thus
the real positive parts vanish in probability there. The
rounded ones also vanish in probability because an error in
the favorable direction would require a vanishing perturbation
of the common uncorrected angle across an integer. The
limiting angle $t$ has a density on $[0,1]$ independent of
the count variables. This leaves only the event of both
arrivals, of probability $P(u)$ in the limit.

## Periodic rows

At an odd site $z$ with $l=v_2(3z+1)$ the next odd site is
$z'=(3z+1)2^{-l}$. The two increments of the log reading
before taking a difference, real and rounded, are
$$
  l+\log z'-\log z,\qquad
  l+\lfloor\log z'\rfloor-\lfloor\log z\rfloor .
$$
On a cycle their sums over the $q_C$ odd sites both equal
$p_C$. After entry, the index of the current odd site is
$j$ minus the count to the fixed reference site, modulo
$q_C$, with the reference assigned index zero. By the
single-phase result in the pair estimates the mean of
either increment is therefore $\theta+ca_C$ in the limit
on each region determined by the two components and the
scaled count variables with negligible boundary. One can
first retain a finite component list and pass to a subsequence
of constant $j$ modulo each period, then let the omitted
mass decrease to zero. The bound on increments makes this
valid without any bound on the periods.

For two periodic rows past arrival the sign of the oriented
difference for finite $u$ is the sign of
$(a-b)(cu-G)-(a+b)R$ in the limit by (5). The probability
of equality is zero, including at $a=b>0$ where this quantity
is $-2aR$. At $u=+\infty$ unequal slopes give the sign of
$a-b$ by (4), while equal positive slopes still give
$-2aR$ after division by $W$ because the common term cancels.
Outside arbitrarily small boundary sets this sign holds at
both indices before and after rounding. The contribution
on the positive region averages to $c(a-b)$ for either
increment, and is zero on the negative region.

For a periodic upper and escaping lower row past arrival,
the sign is positive by the same argument and the bounded
escape correction. The real increment then averages to
$ca$. For the rounded calculation the escaping row at $j$
has argument $B+\theta j+t+r_-+o_{\Pr}(1)$ with
$r_-=F_\infty(y_-)$. The next argument adds $\theta$
up to $o_{\Pr}(1)$. The limiting angle has a density
independent of the marks, so floors preserve the limiting
calculation. Thus the mean receives the extra term
$-h(s+r_-)$ integrated against the escape mark. The case
of an escaping upper and periodic lower row contributes
zero. Only separate expectations of the two increments
were used.

## Escape marks and phase contrast

For two escaping rows the real increment tends to zero.
In the rounded limit the positive difference of floors at
each index equals their difference times
$\mathbf1_{\{r_+>r_-\}}$ by monotonicity. This also gives
zero for equal limiting corrections, since the independent
angle avoids all the floor boundaries. The extra mean
increment at fixed marks is
$$
 \mathbf1_{\{r_+>r_-\}}\big(h(s+r_+)-h(s+r_-)\big).
$$
Here $h(s)=\int_0^1(\ln2)2^t
(\lfloor s+t+\theta\rfloor-\lfloor s+t\rfloor-\theta)\,dt$.
Combining the two cases with escaping lower row gives the
total additional term $P(u)C(s)$ in the conditional
expectation, where
$$
 \begin{aligned}
 C(s)&=\int h(s+r)\,d\mu(r),\\
 \int f\,d\mu
   &=\iint_{r>v}(f(r)-f(v))\,d\nu(r)\,d\nu(v)
                -(1-e)\int f(r)\,d\nu(r).
 \end{aligned}
$$
Here $\nu$ already carries mass $e$. The real contribution
multiplied by $A$ equals $H_1'(u)$ by Section 4 of the
main proof. Both expressions are continuous in $u$ including
its infinite endpoints by bounded convergence, and $C$ is
continuous and periodic. The calculation thus gives the
uniform approximation by compactness, using
$W\Pr_X(A_X)\to A$.

For $0\le s\le1$ the part of the rounded growth beyond one
is the indicator of $\{s+t\}\ge c$, where braces indicate
fractional part. Integrating first on $t<1-s$ and then on
the remainder gives
$$
 h(s)=
 \begin{cases}
 (2/3)2^{-s}-(\theta-1),&0\le s\le c,\\
 c-(2/3)2^{-s},&c\le s\le1 .
 \end{cases}
$$
Put $M=\int d\mu=-e(1-e)$ and $Q=\int 2^{-r}\,d\mu$.
By the double integral and $2^{-r}\ge6/7$ on the support,
$Q\le-(6/7)e(1-e)$. For $s_*=\log(8/7)$ we have
$s_*+\log(7/6)=c$ and $c+\log(7/6)<1$. Thus
$$
 \begin{aligned}
 C(0)&=\tfrac23Q-(\theta-1)M,\\
 C(s_*)&=\tfrac7{12}Q-(\theta-1)M,\\
 C(c)&=cM-\tfrac12Q .
 \end{aligned}
$$
In particular $C(s_*)-C(0)\ge e(1-e)/14$ and
$C(c)\ge(3/7-c)e(1-e)\ge0$, since $(4/3)^7<8$.

At $j=N$ we have $u_j\to+\infty$ and $P(u_j)\to1$.
All phases are attained in the limit. Indeed at
$X=\lceil2^{\gamma l}\rceil$ one has $N=l$ eventually
and $B+\theta N=-\gamma l+o(1)$ modulo one. Irrationality
of $\gamma$ gives the assertion. Add the common term
$H_1'(+\infty)=Ac\mathbb E(a-b)_+$ to $A$ times each
of the three values above. This proves the stated linear
combination and bounds. If $e=0$ the phase correction
vanishes identically. If $e>0$, then $1-e\ge d>0$ and
the first two limits are unequal. The third can vanish only
if $H_1'(+\infty)=0$, which by positivity of the component
densities is equivalent to all starts reaching one.
