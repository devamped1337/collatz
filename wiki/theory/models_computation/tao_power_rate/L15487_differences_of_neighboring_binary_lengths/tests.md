---
name: theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/tests
desc: |
  Three further odd steps detect arrival at one. A second
  length threshold separates extra cycles from escape in
  the limit. One count suffices for an escape test on
  a prescribed sequence of octaves.
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/tests

***

We prove the [length tests](_index.md) using the
[pair estimates](pair.md) and the arrivals of
[Section 2 of the proof](_proof.md).

## A finite cycle certificate

Let $j=\lfloor N/2\rfloor=\lfloor B/c\rfloor$. For one
row $y$ define $z_l$ as the odd part of $\mathcal R^l(y)$
and $D_l^*=4^{-l}\mathcal R^l(y)$. Thus
$$
 \frac{D_{l+1}^*}{D_l^*}=\frac{3+1/z_l}4\in(3/4,1],\qquad
 L_l(y)-2l=\lfloor\log D_l^*\rfloor .
$$
We use the plateau criterion of `critical_time_plateau`
in `paper/parts/p01_one_random_start/critical_time.tex`.
For $j\ge1$,
$$
 I=[L_{j+3}(y)-L_j(y)=6]=[z_{j+2}=1].
$$
Indeed if $z_{j+2}=1$, then $D_{j+2}^*=D_{j+3}^*$ is a
power of two, and $D_{j+2}^*\le D_j^*<2D_{j+2}^*$.
Otherwise none of the three odd sites is one. They are
prime to three since $j\ge1$, and the first two cannot
be five since five goes to one in one odd step. Hence
$z_j,z_{j+1}\ge7$ and $z_{j+2}\ge5$, giving
$D_{j+3}^*/D_j^*\le(11/14)^2(4/5)<1/2$.

Suppose $X\ge15$ and $I=0$. All odd inputs of index
less than $j$ exceed one. If they are distinct then
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
gives $2^{F_j(y)}<29/20$. Since $y<2X+1$ and
$0\le B-cj<c$,
$$
 D_j^*=\frac{y}{X}2^{B-cj+F_j(y)}
       <\frac{31}{15}\frac43\frac{29}{20}<4 .
$$
Thus if also $Z=[L_j(y)\ge 2j+2]=1$, an odd site must have
repeated. Its cycle excludes one by the plateau criterion.
This implication uses the finite product bound alone.

## Two readings per row

Off $A_X$ both rows agree at both counts except on a set
of probability smaller than any inverse power of $B$, by
[Section 3 of the proof](_proof.md). On $A_X$, $u_j\to0$.
The arrival inequalities are $G+R<0$ for the upper row
and $G-R<0$ for the lower row. In the limiting tests,
an arrival means a count past its prediction. As in the
[one-step proof](increments.md), exclude narrow strips about
the thresholds, then let their widths decrease to zero.

The plateau on either row requires its component to be
that of one and, in the limit, its arrival. Conversely
these conditions suffice in the limit, by the estimate
for the index of the first periodic odd site. Before arrival
the adjusted log is bounded above by $1+c+o_{\Pr}(1)$,
so $Z=0$ with probability tending to one there. After
arrival on a periodic component the correction divided by
$W$ has a strictly positive limit in (5), so $Z=1$ with
probability tending to one on that part. This only uses
pointwise positivity on each cyclic component, by first
discarding a tail of small mass. On escape $Z=0$ by the
finite implication and absence of a plateau.

The upper plateau therefore forces both arrivals in the
limiting calculation. Their conditional probability is
$$
 \Pr(G+R<0)=\int_0^\infty\phi(z)(1-e^{-z^2/2})\,dz
    =\tfrac12-\tfrac1{2\sqrt2}=p_0
$$
for $\phi$ the standard normal density. Given both arrivals,
$I_+=1$ has probability $d$, independently of the lower
component. The lower label with $I_-=0$ has mass $b_*$
at $Z_-=1$ and mass $e$ at $Z_-=0$. Multiply by
$W\Pr_X(A_X)\to A$ to get the ordered tests.
For the unordered test $Z_+=Z_-=1$ requires both arrivals
and two periodic components. Unequal plateaus then require
exactly one component of one, in either order.

## One reading per row

Set $X=(4/3)^j$ for positive integers $j$. Then $N=2j$,
$W=\sqrt j$ and $B-cj=0$. On $A_X$ the adjusted length
is the floor of $t+F_j(y)+O(1/X)$ for both rows, where
$t=\log(x/X)$. Before arrival the adjusted length is zero
in the limit. After arrival on a cycle it is at least two
in the limit. After arrival on escape we can replace $F_j$
by the escape mark $r$ up to a vanishing error in probability.
The independent angle has a density, so the resulting adjusted
length is one precisely for $t+r\ge1$ up to vanishing errors.
It is zero otherwise since $0\le r<1$.

The test thus requires both arrivals and a periodic row
paired with an escaping row. At fixed escape mark the chance
of passing the angle condition is
$$
 \int_{1-r}^1(\ln2)2^t\,dt=2(1-2^{-r}).
$$
Integration with respect to $\nu$ gives $2(e-\kappa)$.
Multiply by the periodic mass $1-e$, the factor two for
the orders, the cut probability $p_0$ and the survival
coefficient $A$. This gives the asserted limit. Its use
of escape is asymptotic. No finite pair passing this last
test certifies escape by this argument.
