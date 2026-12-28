---
name: theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/_proof
desc: |
  Express each first-visit count as a binomial convolution.
  Sum the errors over disjoint sites before removing a cutoff
  on the starting values. Each remaining escaping component
  can contribute at only one selected site.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/_index|L15860]].
We use the joint law modulo three of L13897, the product law
and annulus estimate of L14316, and the two-sided bound of
L14700 for the choice of powers at all large $N$.

## 1. The signed sum on a component

At an even departure $Z$ stays fixed. At an odd departure
from $v$ it gains the factor $1+1/(3v)$. Hence $Q(x)\ge x$.
A repeated site forces a cycle with at least one odd departure
per lap, whence $Q=\infty$. In the absence of repeats the
path leaves every finite set. On an escaping component $E$
we have
$$
 q(x)=\prod_{i\ge0,\ T^i x\ \mathrm{odd}}
          \frac{3T^i x}{3T^i x+1}=\frac{x}{Q(x)},\qquad
 Q(x)=2^r3^{-J_r(x)}Q(T^r x),
$$
with $1/\infty=0$. If any one height were infinite on $E$,
all would be, since the paths meet. The limiting product law
would be supported at zero, contrary to
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 (3)]]
with $\alpha=1/2$.

Let $F$ be one escaping component or their union. By the weak
law of L14316, the atoms of mass $1/X$ at $q(x)$ for $x\in F$,
$x\le X$, tend weakly to $\mu_F$. With the coordinate $x/X$
adjoined, the limit is the product of $\mu_F$ with Lebesgue
measure on $[0,1]$. Indeed restriction to $x/X\le t$ multiplies
the limiting integral of any continuous test on $q$ by $t$,
by using $tX$ instead of $X$ when $0<t\le1$. Use differences
and uniform approximation by steps in the extra coordinate.
The diagonal has zero mass for that product, so testing
$x/X\le q(x)$ gives
$$
       \kappa_F=\lim_{X\to\infty}X^{-1}\#\{x\in F:Q(x)\le X\}
                    =\int q\,d\mu_F(q).
$$
This is positive on each component by the same annulus bound.

To justify summation over components put
$\chi(z)=3[z\equiv2\bmod3]-1$. On $2^l\le z<2^{l+1}$
group by $(T^h z,J_h(z))$. For $h\ge l/200$ and every $A>0$,
$$
       \sum_G\left|\sum_{z\in G}\chi(z)\right|
                       \ll_A 2^l(1+l)^{-A}.                    \tag{7}
$$
Indeed use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
on $2^l$ consecutive starts with step one, time $h$, and
modulus three, admissible for all large $l$. Subtract one
third of each group size from the size of its residue-two
part and multiply by three. A group fixes both component
and $Q$. In particular, with $h=l$, the signed block sums
of $\chi(z)Q(z)^{-s}$ for real $s\ge1$ have sum of absolute
values over components $O_A((1+l)^{-A})$, since $Q(z)\ge2^l$.

For $s>1$ let $H_F(s)=\sum_{x\in F}Q(x)^{-s}$. Each $z\in F$
has even parent $2z$, and just when $z\equiv2\bmod3$ also
odd parent $(2z-1)/3$. These parents belong to $F$ and have
heights $2Q(z)$ and $2Q(z)/3$, respectively. Absolute
convergence and the split into parents give
$$
 \sum_{z\in F}\chi(z)Q(z)^{-s}
               =\big(3^{1-s}(2^s-1)-1\big)H_F(s).
$$
By integrating the height count against $sX^{-s-1}\,dX$
on $[1,\infty)$ we get $(s-1)H_F(s)\to\kappa_F$ as
$s\downarrow1$. Indeed the part on a fixed bounded interval
vanishes after the multiplication, while beyond a large cutoff
the count divided by $X$ is arbitrarily close to $\kappa_F$.
The multiplier vanishes at one with derivative $2c$.
By (7) we can pass to one in the block sums and add them over
components. This proves (1) and gives, for every $A>0$,
$$
 \sum_E\left|c\kappa_E-
       \frac12\sum_{\substack{z<2^L\\ z\in E}}\frac{\chi(z)}{Q(z)}
       \right|\ll_A (1+L)^{-A}.                               \tag{8}
$$
Here and below $L$ is a positive integer. We increased the
exponent in (7) before summing over blocks. No absolute
convergence over the individual starts is needed.

## 2. Admissible powers

The order $B$ of three modulo $2^d$ is $1,1,2$ at $d=0,1,2$
respectively, and $2^{d-2}$ thereafter. Indeed
$v_2(3^{2^n}-1)=n+2$ for $n\ge1$, starting at $3^2-1=8$
and gaining exactly one at each squaring. Thus the low bits
in (3) prescribe one progression of step $B\le N^\delta$.
Either count window contains $M\asymp N^\nu/B$ of its terms.
The other requirement is that $j\theta$ modulo one belong
to the image of $\log_2(y+I)$, an arc of length
$\lambda\gg_b N^{-\epsilon-\xi}$. The resulting integer
$m$ is positive for large $N$ since $j\asymp N$.

The number $\theta$ is irrational by unique factorization.
Under (2) choose a small fixed $\eta>0$ and take the largest
convergent denominator $q\le MN^{-\eta}$ of $B\theta$.
If $a'/q$ is a convergent of an irrational
$\rho$ and $q'$ the next denominator, then
$|q\rho-a'|<1/q'$. This follows by writing $\rho$ with the
next complete quotient $t$ as
$(ta'+a_{\rm prev})/(tq+q_{\rm prev})$. The adjacent
determinant has modulus one by the convergent recurrence,
and $tq+q_{\rm prev}>q'$. Thus by
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700 (a)]]
at $K=Bq$ with the nearest integer to $K\theta$,
$$
 (Bq)^{-\beta}\ll\|qB\theta\|<N^\eta/M,\qquad
 q\gg N^{(\nu-\delta-\eta)/\beta-\delta}.
$$
Here $\|\cdot\|$ denotes distance to an integer. By (2) the
last exponent exceeds $\epsilon+\xi$ for $\eta$ small enough.
In any $q$ consecutive terms each position is within $1/q$
of a point of a translated $q$-grid, in some permutation,
by using the rational step $a'/q$ from the first position.
Thus the count in the arc is $q\lambda+O(1)$. An incomplete
last block costs at most $O(q\lambda+1)$ by extending it.
Since $q\lambda\to\infty$ and $q=o(M)$ the total count is
$(1+o(1))M\lambda$ uniformly.

For (4) use the specified convergent of $\theta$ itself.
Infinitely many denominators are odd because adjacent ones
are coprime. Multiplication by $B$ permutes the grid since
$B$ is a power of two. The error per position is at most
$B/q=o(\lambda)$ since $q\sim N^s$ and
$s>\epsilon+\xi+\delta$. Each complete block therefore has
count $q\lambda+O(B+1)\sim q\lambda$. Again $q=o(M)$ by
$s<\nu-\delta$, so the same asymptotic holds. This proves
existence in both ranges.

## 3. Exact crossings and first visits

For $T^p x=y$ odd and $J_p(x)=j$ the jump interval is
$$
       [Z_p(x),Z_{p+1}(x))=2^p3^{-j}[y,y+1/3).
$$
Condition (3) therefore selects the crossing of $2^{p-m}$,
with weight $2^{m-p}$, and $x\le Z_p(x)\le2^{p-m}$.
In fact the whole loss is finite. At any crossing use
$m=p-h$. For $m\le0$ the integer $3^j2^{-m}$ must equal
$y$. Oddness forces $m=0$, then $j=0$ since the endpoint
after any odd step is prime to three and halvings preserve
this. Thus in all cases $x\le2^p$.

Let $\tau_y(z)$ be the first date at $y$, zero allowed and
infinity on a miss. A repeated visit at $p$ would force a
return of $y$ within $p$ steps. In both versions of (5) the
weight at an allowed site thus equals
$$
 A_N(y)=\frac{y}{t_y}\frac{D_{p,j}(y)}{b_p(j)},\qquad
 D_{p,j}(y)=\frac{3^j2^{-p}}{y}
            \#\{x:\tau_y(x)=p,\ J_p(x)=j\}.
$$
Extend binomial probabilities by zero outside their range.
If $y$ has least period $P\le p$ with $K$ odd departures,
write $C_{p,j}(y)=3^K2^{-P} b_{p-P}(j-K)/y$. Otherwise
set $C_{p,j}(y)=0$. Then
$$
 \begin{aligned}
 D_{p,j}(y)&=b_p(j)/y-C_{p,j}(y)\\
   &\quad+\tfrac12\sum_{r<p}\sum_{z\ge1}
       \frac{\chi(z)}{Z_r(z)}[\tau_y(z)=r]\,
                  b_{p-1-r}(j-1-J_r(z)).                     \tag{9}
 \end{aligned}
$$
Indeed start with the mass $1/y$ at $(0,0)$. Extending a
first visit from $z$ by prepending the even parent multiplies
the mass by $1/2$. Prepending the odd parent adds one to the
count and multiplies by $(1+\chi(z))/2$, including zero
when that parent is absent. The two halves give binomial
convolution, and the remaining signed part at time $r+1$
uses the mass $1/Z_r(z)$ at time $r$. The only spurious
parent is the start $y$ itself. It occurs exactly at $(P,K)$
because the suffix from $Ty$ must first hit $y$ at $P-1$.
Subtract its entire weight once. Propagating that subtraction
and each signed term by the two halves gives (9).

## 4. Truncation uniform over disjoint sites

In both conventions $p\asymp N$, $p\le4N$, and
$0\le v=p/2-j\le\sqrt p$. Put
$$
 K_{p,j}(r,z)=\frac{b_{p-1-r}(j-1-J_r(z))}{b_p(j)}
 \quad(0\le r<p)
$$
and use zero at $r\ge p$. We use the binomial estimates
$$
 \begin{aligned}
 b_n(i)&\ll(n+1)^{-1/2}\exp(-c_0(i-n/2)^2/(n+1)),\\
 b_n(i)&=(1+o(1))\sqrt{2/(\pi n)}\exp(-2(i-n/2)^2/n)
                         \quad (|i-n/2|=O(\sqrt n)).
 \end{aligned}
$$
Here $c_0>0$ is absolute. For the first bound the central
mass is $O((n+1)^{-1/2})$ by Stirling. Above $\lceil n/2\rceil$
each ratio $b_n(i+1)/b_n(i)$ is at most
$\exp(-(2i+1-n)/(n+1))$. Multiply and use symmetry.
For the second bound Stirling gives the prefactor
$(2\pi n w(1-w))^{-1/2}$ for $w=i/n$, with exponential part
$\exp(-n(w\ln(2w)+(1-w)\ln(2-2w)))$. The expression in
parentheses is $2(w-1/2)^2+O((w-1/2)^4)$ near $1/2$.

Uniformly for $2^l\le z<2^{l+1}$,
$$
              K_{p,j}(r,z)/Z_r(z)\ll\sqrt{1+l}\,2^{-l}.       \tag{10}
$$
Indeed $K_{p,j}\ll\sqrt{p/(p-r)}$ when $r<p$. Together with
$Z_r(z)\ge z$ this suffices if $r\le p/2$ or $r\le C(1+l)$
for a fixed large $C$. Otherwise choose $1/2<a_0<1/\theta$.
For $J_r(z)<a_0 r$ we have $1/Z_r(z)\le2^{-(1-\theta a_0)r}$
since $T^r z\ge1$. For $C$ large this gives the claim even
with the factor $\sqrt p\le\sqrt{2r}$. For $J_r(z)\ge a_0 r$
the numerator's displacement from its center is
$-(J_r(z)-r/2+v+1/2)$, of modulus at least $(a_0-1/2)r$.
Its row length is less than $r$, so the exponential in the
binomial bound absorbs $\sqrt p$.

For a disjoint $S$ we first bound the number of targets by
$$
        \#\{y\in S:y\le V\}\ll V^{1-\sigma},\qquad
                 \sigma=1/40,\quad V\ge1.                    \tag{11}
$$
We can cap $V$ at $2Y$. At $h=\lceil\log_2 V\rceil\le4N$
the endpoints $T^h y$ are distinct. Among $1\le y\le2^h$
each length-$h$ parity word occurs once. Indeed adding $2^i$
preserves the first $i$ bits and changes $T^i y$ by the odd
number $3^{J_i(y)}$, so each word has both next bits on its
two lifts. The number with $J_h>3h/5$ is at most
$2^{hH_2(3/5)}$, where $H_2$ is binary entropy. To see this,
under independent bits of mean $3/5$ each such word has
probability at least $2^{-hH_2(3/5)}$. In the other case
$$
        Z_h(y)\le y+(2^h-1)/3,\qquad
        T^h y\le(4/3)3^{3h/5},
$$
since the increment at an odd step $i$ is $2^i3^{-J_i(y)-1}$.
Both $H_2(3/5)$ and $3\theta/5$ are below $39/40$, giving
(11). In particular $\sum_{y\in S}1/y\ll Y^{-\sigma}$.

We claim that the normalized signed term of (9) satisfies
$$
 \sum_{y\in S}\left|
    \sum_{r<p}\sum_{z\ge2^L}\frac{\chi(z)}{Z_r(z)}
               K_{p,j}(r,z)[\tau_y(z)=r]\right|
                         \ll_A(1+L)^{-A}.                     \tag{12}
$$
The indices $p,j$ can depend on $y$. Here and in (9) the
sum over dates starts at zero.

On the block at $l$ take $h=\lfloor l/100\rfloor$.
Every target reached before $h$ is at most $C2^l(3/2)^h$
since $T^r z+1\le(3/2)^r(z+1)$. A site has at most three
ancestors two steps back. When it has two parents, it is
two modulo three, and the even parent is one modulo three,
with only one parent of its own. Summing the geometric bound
over $r<h$ and using (11), the number of sources in the block
reaching any such target before $h$ is at most
$$
       O\big((2^l(3/2)^h)^{1-\sigma}3^{h/2}\big)
                          \ll 2^{(1-\eta_0)l}
$$
for some $\eta_0>0$, since
$(39/40)(1+(\theta-1)/100)+\theta/200<1$.

Replace $\tau_y$ by the first visit at or after $h$, still
requiring a date below $p$. Only the sources just bounded can
change. Each contributes at most once before and once after
the change, even for periodic targets. Indeed two distinct
targets seen from one source by date $4N$ would have
intersecting forward segments. Thus (10) makes the total
change exponentially small in $l$. For the modified sum a
group in (7) now fixes the target, if any, and the entire
term except $\chi(z)$. This uses $r\ge h$, so both $T^r z$
and $J_r(z)$ are determined by the group. For large $l$,
$h\ge l/200$. Combining (7) and (10) bounds the sum of the
absolute errors over targets by $O_B((1+l)^{1/2-B})$ on
this block for every $B>0$. For bounded $l$ use (10) and
the same uniqueness per source. Sum with $B>A+2$ to get
(12).

## 5. The limit after truncation

Fix $L$. No nonescaping source $z<2^L$ reaches the band for
large $N$, since each such orbit is bounded. The finitely
many sources in any one remaining component $E$ have a
common tail. For $Y$ large any band target reached by one
lies on this tail, with dates and counts from the different
sources differing by fixed offsets. Take one representative
among them. At most one selected target in $E$ contributes
from these sources. Otherwise the two representative dates
would both be at most $4N+O_L(1)$ and both tend to infinity.
Their difference would be at most $4N$, contradicting
disjointness.

For the representative $z$ reaching such a target at date
$r$, put $u=J_r(z)-r/2$. Since $Q(z)<\infty$ and $T^r z\ge1$,
$$
              u\ge(1/\theta-1/2)r-O_L(1).
$$
In particular $u>0$ eventually. When $r/\sqrt p\to\infty$,
$K_{p,j}(r,z)\to0$ by the first binomial estimate. For
$r\le p/2$ the prefactor is bounded, and for $p/2<r<p$
the exponential absorbs $\sqrt p$. Use the zero extension
at larger dates. For $r=O(\sqrt p)$ the second estimate
and displacement $-(u+v+1/2)$ give
$$
        K_{p,j}(r,z)=
          \exp\big(-2((u+v)^2-v^2)/p\big)+o(1).               \tag{13}
$$
Indeed changing $p-1-r$ to $p$ in that exponent and dropping
the extra half both cost $o(1)$. Fixed offsets in $r,J_r$
also cost $o(1)$. The leading factor lies in $[0,1]$ since
$v\ge0$. Moreover $Z_r(z)^{-1}=Q(z)^{-1}+o_L(1)$ and
$y/t_y=1+O(1/Y)$. These comparisons are uniform for fixed
$L$ by passing on any sequence to a subsequence where
$r/\sqrt p$ stays bounded or tends to infinity.

Thus each contributing component gives to the truncated
signed part of $\sum_{y\in S} A_N(y)$ a factor in $[0,1]$
times
$$
          \tfrac12\sum_{\substack{z<2^L\\z\in E}}
                          \chi(z)/Q(z)
$$
up to $o_L(1)$. Here $o_L(1)$ tends to zero as $N$ grows
with $L$ fixed. There are at most $k$ such components and
at most $2^L$ even without a cap. Drop the nonpositive
correction in (9), bound the initial terms by (11), and
apply (12), using $y/t_y\le1$. By (8) we can replace those
signed sums by the nonnegative $c\kappa_E$ at a total cost
$O_A((1+L)^{-A})$ before ordering. This gives the upper
bound in (6) by taking the upper limit and then $L\to\infty$.

Conversely fix any finite list of at most $k$ distinct escaping
components. From a fixed odd start in each, take the first odd
iterate $y\ge Y$. Consecutive odd iterates satisfy
$y'\le(3y+1)/2$, so $y<2Y$ for large $Y$. Every earlier
iterate is below $2Y$, including the intervening even ones,
and all are distinct. Thus its date is $O(Y)=o(\sqrt N)$
by (2) or (4). These sites pass the return test and are
disjoint. For each fixed $L$ all sources below $2^L$ in
these components reach their respective chosen targets at
dates $o(\sqrt N)$ for large $N$. The factor in (13) tends
to one. There is no return correction, so (12) and (8)
give a limiting sum equal to $c$ times the sum of the
chosen masses. Take the largest masses, exhausting finite
lists for $k=\infty$. This proves (6).

In the greedy rule each listed candidate reached during the
scan is retained or blocked by a retained site of at least
its weight in its own component. These assignments are
distinct. If the list fills, every unscanned candidate has
weight at most that of each retained site, and there are
enough unassigned slots to cover them. This proves the same
lower bound, and the upper bound applies to every disjoint set.

The stated replacements of $1/b_p(j)$ have uniform relative
error $o(1)$ by the second binomial estimate. Thus the upper
bound and the candidate comparison apply also with the new
weights and their own ordering. At one date with $\nu=1/2$,
the reciprocal at $j=N-\lfloor\sqrt N\rfloor$ is asymptotic
to $e\sqrt{\pi N}$. Throughout both ranges $b_p(j)\asymp N^{-1/2}$.
Thus (6) at $k=1$ and positivity in (1) prove the common
subsequence criterion.
