---
name: theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof
desc: |
  Split at the first maximum of the tilted parity sum. Count
  the remaining prefixes on progressions at each height and
  charge their predecessors by the mass of a unit strip.
  The spacing of the targets cancels the ternary multiplicity.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof

***

For [[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_index|L16028]].
We use the digit and walk estimates in the
[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof|proof of L15379]],
the translated image bound of L15440 for the largest saving,
and the projection estimates specified in Section 5 for the
shorter deadlines. All logs are binary except $\ln$.

## 1. A common bound for record cells

Let $T_q$ halve evens and take $(3x+q)/2$ on odds, with $q$
any odd integer, $Q=|q|$, $A=3^{v_3(Q)}$, $T=T_1$. Write
$x_i=T_q^i x$, $J_i$ for the number of odd steps before date $i$,
$\theta=\log 3$, $R_i=2^i3^{-J_i}$. Fix $0<a<1-\theta/2$ and put
$$
 D_i=\log R_i-ai,\qquad C_a=\frac1{3(2^a-1)},\qquad
 p=\frac{1-a}{\theta},\qquad \delta=1-H_2(p).
$$
Here $H_2$ is binary entropy, so $\delta>0$ since $1/2<p<1$.
Every $n$-bit word occurs once on any complete set of residues
modulo $2^n$. Indeed the two lifts at each step preserve the
previous parities and differ by an odd number at the next site.
For fair letters the chance of at least $pn$ ones is at most
$2^{-\delta n}$, by applying Markov to $(p/(1-p))^{J_n}$.

For integers $t\ge0$, $0\le j\le t$, $y\in\mathbb Z$ let
$\mathcal C_q(y,t,j)$ consist of all integer starts with
$x_t=y$, $J_t=j$, and $D_t>D_i$ for $0\le i<t$. Write
$R=2^t3^{-j}$ and $d_j=\gcd(Q,3^j)$. We need a nonnegative
array $U(t,j)$, independent of $q,y$, with
$$
 \begin{aligned}
 \#\mathcal C_q(y,t,j)&\le {\bf1}_{d_j\mid y}\,d_j R\,U(t,j),\\
 \sup_v\sum_{v\le t-\theta j<v+1}U(t,j)&\le C_5(a)/8 .
 \end{aligned}                                                     \tag{1}
$$
We give an effective $C_5$ and show that $2^{216}$ works for
$2^{-24}\le a\le1/16$.

First, iteration gives
$$
 R_i x_i=x+\frac q3\sum_{l<i,\ x_l\ {\rm odd}}R_l .
$$
At a record, $R\ge2^{at}$ and $R_i<R2^{-a(t-i)}$ for $i<t$,
so
$$
                       |y-x/R|\le Q C_a .                         \tag{2}
$$
By L15379, Section 1 and (11), at each word of weight $j$ the
target runs over one class modulo $3^j$ with one start per target.
Its class for $T_q$ is $q$ times its class for $T$. This is true
also with the record requirement, which tests only the word.
Thus the cell at $y$ is empty unless $d_j\mid y$, and its size
then sums the sizes of $d_j$ cells for $T$ with the same $t,j$.
It suffices to majorize $\#\mathcal C_1(y,t,j)/R$ simultaneously
for all $y$.

### The trit estimate

We use the variable cut of L15379, Section 2, with ten
iterations. In that notation $I(n,1)\le1$ is the mean squared
modulus of the conditional character of trit $J_n+1$ of the
word offset given $J_n$ and the preceding trits. The inequality
following (4) gives
$I(n,1)\le2^{10}v^{-1/2}I(v,1)$ for $66v\le n$, $v\ge1$.
For $n\ge2^{61}>66^{10}$ the successive lengths
$\lfloor n/66^i\rfloor$ are at least $n/(2\cdot66^i)$.
Hence
$$
 \sqrt{I(n,1)}\le 2^{50+10/4}66^{55/4} n^{-5/2}
                         <2^{137} n^{-5/2}.
$$
For an interval of $D$ integers, a class $b\bmod 3$, and
any event determined by $(T^n x,J_n(x))$, the proof of (5)
there gives the following absolute bound for the sum of
$3{\bf1}_{x\equiv b\bmod3}-1$ over the event in the interval:
$$
 D\big(3\sqrt{I(n,1)}+9(5/6)^n\big)+2^{n+1}
               \le 2^{140} D n^{-5/2}+2^{n+1}.                    \tag{3}
$$
The first terms come from complete blocks and the last from one
remainder. We use $(1+n)^k z^n\le k!(1-z)^{-k-1}$ for integer
$k\ge1$, $0<z<1$, by the binomial series.

### Imbalance at a record

Put $B=2C_a+1$, $T_0=\lceil2^{64}/a\rceil$, and
$$
 C=B\big(2^{140}+48(1-2^{-\delta})^{-5}\big)+384,\qquad
 F(t)=\begin{cases}
 2B & t<T_0,\\
 C(8/a)^{5/2} t^{-5/2}& t\ge T_0.
 \end{cases}
$$
The absolute sum of $3{\bf1}_{x\equiv b\bmod3}-1$ over a cell
for $T$ is at most $RF(t)$. Indeed if the cell is nonempty,
(2) puts it in an interval of $D\le BR$ integers, giving the
first case. Otherwise the claim is immediate.

For $t\ge T_0$ take $n=\lfloor at/4\rfloor\ge at/8\ge2^{61}$.
Within this interval relax the record comparisons to
$n\le i<t$, keeping the target and count fixed. The event is
now determined at $n$, so (3) applies. Each added start has
$D_i\ge D_t>D_{2n}$ at some $i<n$. More than the fraction $p$
of letters between $i$ and $2n$ are odd. On each complete block
of $2^{2n}$ integers this costs at most a fraction
$n2^{-\delta n}$ by the fair bound. Allow one further block.
Since $R\ge2^{4n}$, division by $R$ bounds the imbalance by
$$
 B\big(2^{140} n^{-5/2}+2n2^{-\delta n}\big)+4\cdot 2^{-n}
 \le Cn^{-5/2}\le F(t)
$$
using the binomial series bound with $k=4,3$.

### Sum over strips

On $0\le j\le t$ set $P(t,j)=2^{-t}\binom tj$ and set
$E(0,0)=1$, $E(t,j)=F(t-1)$ for $t\ge1$. Extend both arrays
by zero. Take $U=E*P$ in both indices. To see the majorization,
remove the first step of a record word for $T$. Its suffix
is a record. The even predecessor is unique and the odd
predecessor exists only in class $2\bmod 3$. On dividing
by $R$ the two suffix masses have coefficients $1/2$ and
$3/2$, respectively, the second restricted to that class.
Replacing the class count by a third of the total therefore
costs at most $F(t-1)/2$ in normalized mass. Pascal's recursion
and induction give the first inequality of (1).

The total of $E$ is bounded by
$$
 M=1+2B(T_0+1)^2+9 C(8/a)^{5/2}T_0^{-1/2}.
$$
Indeed there are $t+2$ entries at date $t+1$, and for the tail
use $t+2\le3t$, $\sum_{t\ge T_0}t^{-3/2}\le3/\sqrt{T_0}$.
Each translate of $P$ has mass at most $256$ in a unit strip by
L15379 (7), the fair walk estimate independent of $a$.
This proves (1) with $C_5=8\cdot256M$.
On $2^{-24}\le a\le1/16$ we have $B\le2^{25}$,
$T_0\le2^{88}$, $\delta>1/64$, $1-2^{-\delta}>1/128$,
and $C\le2^{166}$. Using
$(8/a)^{5/2}/\sqrt{T_0}\le8^{5/2}a^{-2}2^{-32}$ gives
$M<2^{205}$, as required.

## 2. The finite cut

Take $X\ge m\ge1$ and an integer $N\ge0$. Count integer starts
$1\le |x|\le X$ with $|x_i|\ge m$ through date $N$. Let $\tau$
be the first maximum of $D_i$ over $0\le i\le N$. Then $x$
lies in the cell at $y=x_\tau$, and for $0\le i\le N-\tau$,
$$
             D_i(y)=D_{\tau+i}(x)-D_\tau(x)\le0.                \tag{4}
$$
This is a finite version of the cut in L15324, Lemma 4.1.
Put $b=Q$ and $u=m/b$. For the single block test below we
also allow $b=A$. With $h=\lfloor\log(|y|/b)\rfloor$ we need
$\tau+\lfloor Lh\rfloor\le N$. Here are two ways to ensure it.

If $m\ge2QC_a$, (2) gives $|y|\le2X2^{-a\tau}$. For $1\le L\le1/a$,
$$
 \tau+Lh\le a^{-1}\log(2X/|y|)+L\log(|y|/b)
              \le a^{-1}\log(2X/m)+L\log u .                    \tag{5}
$$
If $aL\le1/2$ and $u\ge4$, this is at most $a^{-1}\log(X/b)$.

Alternatively let $\kappa>1$ and
$m\ge\kappa Q/(3a(\kappa-1)\ln2)$. Iterating the absolute ratios
$R_{i+1}|x_{i+1}|/(R_i|x_i|)$, each at most $1+Q/(3m)$,
gives $R_\tau |y|\le X2^{a(1-1/\kappa)\tau}$.
Thus $|y|\le X2^{-a\tau/\kappa}$ and for $1\le L\le\kappa/a$,
$$
              \tau+Lh\le (\kappa/a)\log(X/m)+L\log u.          \tag{6}
$$
No sign restriction is needed.

Suppose that for every integer $h\ge h_0\ge1$, every interval
of $2^h$ integers contains at most $c_0 2^{(1-g)h}$ starts for
$T$ with $J_i\ge pi$ for all $i\le\lfloor Lh\rfloor$.
Assume $u\ge2^{h_0}$, $m\ge2QC_a$, and enough time by (5) or
(6) under the indicated hypotheses. Then $h\ge h_0$ and
(4) requires this entire prefix test from $y$ under $T_q$.

Fix $t=\tau$, $j=J_\tau$ and one sign of $y$. In the shell
$b2^h\le |y|< b2^{h+1}$ only multiples of $d_j$ can occur.
For $b=Q$ these form $Q/d_j$ progressions of $2^h$ terms with
step $q$ in one orientation. In a progression $y=r+qv$,
choose $c$ with $qc\equiv r\bmod 2^{\lfloor Lh\rfloor}$.
Since $T_q(qz)=qTz$, the test on $y$ is exactly the test
for $T$ on $v+c$, by the parity rule. Thus at most
$(b/d_j)c_0 2^{(1-g)h}$ sites qualify. For $L=1$, $g=\delta$
and $c_0=h_0=1$, the fair bound applies directly to each
progression of step $b$ since $b$ is odd. There are $b/d_j$
such progressions also for $b=A$.

Apply (1) to those sites. The factor $d_j$ cancels. Every
nonempty cell used has $R\le2X/(b2^h)$ by (2). On summing
over all dates and counts with $1\le R\le Z$, (1) gives
$\sum R U(t,j)\le4Z C_5/8$ by grouping according to
$\lfloor\log R\rfloor$. Hence this shell for this sign
accounts for at most $c_0 C_5 X2^{-gh}$ starts. Summing
over both signs and $h\ge\lfloor\log u\rfloor$ gives
$$
 E_q(X,m;N)\le\frac{2^{1+g}c_0 C_5(a)}{1-2^{-g}} X u^{-g}.       \tag{7}
$$
With $b=Q$ the omitted small heights have $u$ bounded in
terms of the parameters, so the trivial bound $2X$ suffices
there after enlarging the constant. When $m>X$ the count is
zero at date zero.

**One fewer bit.** For $b=Q$, $m/Q\ge\max(4/a^2,2^{h_0+1})$
and $1\le L\le1/a$, we can instead require just
$$
                    N\ge a^{-1}\log(X/m)+L\log u.              \tag{6a}
$$
In fact $QC_a/m\le a/(12\ln2)<a/8$ and
$-\log(1-a/8)\le a/(4\ln2)<a$. Thus (2) gives
$|y|\le X2^{a-a\tau}$ and
$\tau\le a^{-1}\log(X/|y|)+1$. On the same shell test
$h-1$ bits of scale, with prefix length $\lfloor L(h-1)\rfloor$.
The saved $L\ge1$ covers the extra step. Each class now
splits into two intervals of $2^{h-1}$ terms, increasing the
right side of (7) by $2^g$.

## 3. The single block

Take $L=1$, $g=\delta$, $c_0=h_0=1$ as above. At $a=1/158$
we have $\delta>0.047004$. For $m\ge160Q$ both $m\ge2QC_a$
and $u\ge4$ hold even for $b=Q$. Thus $N\ge158\log(X/b)$
suffices and (7) holds with constant $2^{224}$ for either
$b=Q$ or $b=A$. For $b=Q$ the same constant works below
this range by $E_q\le2X$.

## 4. From pair counts to a deadline

Write $I(K,h)$ for the largest number of distinct pairs
$(T^{Kh}x,J_{Kh}(x))$ on any interval of $2^h$ integers,
$K\ge1$ integral. Suppose
$$
               \limsup_{h\to\infty} h^{-1}\log I(K,h)<s<1 .
$$
For $0<g<1-s$ take $L=K$, $a=(1-s-g)/K$, provided
$a<1-\theta/2$. The prefix test of Section 2 implies
$R_i\le2^{ai}$ through date $Kh$. For each final pair $(Y,j)$,
$R=2^{Kh}3^{-j}$ is fixed. By the affine identity at $q=1$
the starts passing the test with this pair lie in
$$
            RY-C_a 2^{aKh}\le x\le RY.
$$
Hence the number passing is eventually at most $2^{(1-g)h}$,
since the strict margin in the limsup absorbs $1+C_a$.
With $s\ge1/2$ and $a<1-\theta/2$ this gives
$$
 E_q(X,m;N)\ll_{K,s,g} X(Q/m)^g\qquad
 \left(N\ge\frac{K}{1-s-g}\log(X/Q)\right).                    \tag{8}
$$
Indeed $aK\le1/2$, and the thresholds in (5) and (7) are
bounded in units of $Q$.

By [[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440 (a)]]
with offset one and the single zero schedule, some $K$ has
limsup strictly below $0.905947$. Choose $s$ strictly between
the larger of this limsup and $0.9$, and $0.905947$.
Equation (8) applies at $g=0.094053$. Neither the resulting
deadline coefficient nor the implied constant is explicit.

## 5. Seven short tests and one longer one

We use [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (c)]]
with the extra branches of
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609 (e)]].
We spell out the upper bound needed from the dual formula in
L13533, Corollary 5.2. For $L>1$ set $G=2(1-1/L)$.
For a density $x\in[0,1]$, let
$$
 H=H_2(x),\qquad w=\min(1,2\theta x),\qquad c=\max(1,\theta x).
$$
At a price $\ell\ge0$ let $\psi_\ell(x)$ be the minimum of
$$
        (1-w)H+wS_k(x)+\ell c w(1-1/k)
$$
over the orders. At orders one and infinity take $S_1=H$ and
$S_\infty=H/2$. At each finite order $k\ge2$ used here,
$S_k$ is at most each of
$$
 F_{k,b_2}(z)-x\log z,\qquad x F^{(3)}_{k,b_3}(y)-\log y,
$$
where the $F$ are the normalized logarithms of the binary
and ternary moments in those two claims, at common finite
block lengths $b_2,b_3$. Use the union of the listed tilts
for each base, allowing more branches than we need.

For a row $(d,p_0,L,R_*)$ of the table in the statement we
show $p_0\le(1-1/d)/\theta$ and, for every $0\le\ell\le1/G$,
there is $\mu\ge0$ such that
$$
         \psi_\ell(x)+\mu(x-p_0)-\ell G\le R_*
                       \qquad(0\le x\le1).                      \tag{9}
$$
Averaging over any profile of mean at least $p_0$ drops the
nonnegative mean of the $\mu$ term. Higher prices need no test
since $\psi_\ell\le H\le1$. The dual formula now bounds the rate
by $R_*$. Thus the two cited clauses give, for any $e>0$ and all
sufficiently large $h$, at most
$2^{\lfloor Lh\rfloor(R_*+e)}$ starts on each interval of
$2^h$ integers with $J_{\lfloor Lh\rfloor}\ge p_0\lfloor Lh\rfloor$.
This bounds the entire prefix test. Choose $e$ small enough
that $L(R_*+e)\le1-g$, and use (6a) and (7) with $a=1/d$.
The implied constant absorbs the bounded range of $m/Q$.
For the row $d=65536$, (9) at its exact parameters comes from
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_proof|L13632, Proposition 2.1]].
For the other seven rows the following certificate is used.

**Moment bounds.** The table gives $k,z$ and an integer $f$.
We use $F_{k,b_2}(z)\le f/10^{12}+10^{-7}$.

| $k$ | $z$ | $f$ |
| ---: | ---: | ---: |
| 8 | $17/10$ | 995547653617 |
| 8 | $9/5$ | 1048102658599 |
| 12 | $27/20$ | 774334155093 |
| 12 | $33/25$ | 755796130533 |
| 24 | $69/50$ | 771816710487 |
| 24 | $7/5$ | 783897520744 |
| 32 | $27/20$ | 748496035443 |
| 32 | $33/25$ | 729764354144 |

To certify a row put $z=u/v$ in lowest terms and
$F_*=f/10^{12}+10^{-7}$. At depth nine of
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630 (b),(c)]]
the [[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/_index|full check]]
constructs a positive integer array $V$ of size $256$ by $512$.
For the two lift operators there let $A_i=v^2M_iV$.
It checks entry by entry, with $D=10^{10}$ and $P$ a positive
integer strictly below $2^{2F_*}Dv^2$,
$$
                D^k(A_0^k+A_1^k)\le(PV)^k.
$$
Thus $\limsup_b F_{k,b}(z)<F_*$ and one sufficiently large
$b_2$ works throughout the table. The ternary bounds are
the entries of L13632, Lemma 1.2 for $k=2$ with
$y=17/50,9/25,19/50$ and $k=3$ with $y=9/25,3/8$, at its
common $b_3$. No simultaneous choice across the two bases is
required.

**Cover of the price and density intervals.** For each row
the file `evidence/assets/prices.txt` gives successive
$(\ell,\mu)$ vertices. Join the vertices by straight segments.
The check covers $[0,1/G]$ and uses only nonnegative slopes
$\mu$ in (9). For each price segment, separate $x$ at
$1/(2\theta)$ and $1/\theta$. On each of the three density
intervals use upper bounds of the form
$$
                    A+Bx+\ell(C+Dx).
$$
The order-one bound is any tangent to $H_2$. In the first
interval the infinite-order bound uses a tangent to
$(1-\theta x)H_2(x)$ and adds $2\theta x\ell$.
This function of $x$ without the price is concave there since
$H_2'$ is positive and $H_2''$ is negative in the interior.
In the two other intervals use tangents to $H_2/2$ and add
$\ell c$. The tangent points are $i/101$ for $1\le i\le100$
and $i/1000$ for $565\le i\le572$, restricting the first
interval's product tangents to that interval. The moment
bounds above are used only in the two intervals where $w=1$.
There they too have the displayed form.

Round each coefficient upward, since $x,\ell\ge0$.
For each such bound intersect the half-lines of $x$ on which
it proves (9) at the two endpoints of the price segment.
On this intersection the same bound proves (9) throughout
the segment by affinity in $\ell$. The check takes the union
over bounds and verifies coverage of each entire density
interval. This proves (9) over the continuum, including the
break points.
