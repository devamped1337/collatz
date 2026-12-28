---
name: theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/_proof
desc: |
  Enumerate the words giving a different terminal valuation.
  Derive the single clock law after removing powers of three.
  Compare the contributions of all site valuations.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:28:47Z
---

# theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/_proof

***

Use the notation of the [claim](_index.md). An independent
start in each experiment is uniform through $X$. We count a
positive-time first entry only when the start is above $Y$.

## Uniform enumeration on the other valuation classes

Take $Y>|c|+2$. From above $Y$ an odd step increases
the site and a halving that first enters lands in $I$.
There is no sign change before this first entry.
Write $h=\min(H,T)$ and $a=a(c)$ and let $b=v_3(y)\ne a$ with $y\in I$. Set
$k=\min(a,b)$. Uniformly over these $y$ and all $H$,
$$
        X\mu_{c,H}(y)=\frac{h^{k+1}}{(k+1)!}+O_c((1+h)^k).
                                                                    \tag{3}
$$
If $b=a$, the right side gives the contribution with at most
$a$ odd departures, with $k=a$. No upper bound on the other
visits is intended in that case.

In fact an even departure preserves the valuation at three.
An odd departure from valuation less than $a$ increases it by
at least one, and one from valuation at least $a$ leaves exactly
$a$. After $a+1$ odd departures the valuation is $a$ forever.
After $l$ odd departures it is at least $\min(l,a)$, so a
terminal valuation $b\ne a$ allows at most $k$.

For each $0\le l\le k$ enumerate the binary words of length
$n\ge1$ with $l$ ones, using one for an odd departure. Pull
back from $y$ by the indicated inverses $v\mapsto2v$ and
$v\mapsto(2v-c)/3$. All intermediate states are integers.
Before the next odd inverse, if any, the current value is
divisible by at least one further power of three, since $c,y$
were both divisible by $3^l$. Each inverse realizes exactly its
bit by oddness of $c$. The candidate is unique. Words counted
as first entries cannot count an input twice.

For every suffix of length $s$ with $l'$ ones the preimage is
$$
 \frac{2^s}{3^{l'}}(y-cU),\qquad
       U=\sum_{i=1}^{l'}3^{i-1}2^{-H_i},                         \tag{4}
$$
where $H_i$ is the position of the $i$th one read from the
right, starting at one. Thus $U=O_c(1)$ and all candidates are
positive for large $Y$. The initial candidate lies below or at
$X$ for all $n\le T-C_c$ and above $X$ for all $n>T+C_c$,
with a fixed sufficiently large $C_c$. Requiring a fixed number
$B_c$ of final zero bits suffices for first entry. For nonempty
suffixes of length at most $B_c$ the preimage is $2^s y>Y$.
For $s>B_c$ use (4) and $2^{B_c}/3^a>4$. If $n<B_c$ use the
all-zero word.

For an upper bound count all words through $\min(H,T+C_c)$.
For a lower bound use the final zeros through $\min(H,T-C_c)$.
At each fixed $l\ge1$ their counts differ by $O_c((1+h)^l)$
over all dates, since imposing $B_c$ zeros removes only
$O_c((1+n)^{l-1})$ words per date. For $l=0$ only the bounded
date margin matters. The sum of $\binom nl$ through $h$,
starting with $n=1$, is $h^{l+1}/(l+1)!+O_c((1+h)^l)$.
This proves (3), including the stated count on $b=a$.

For $h\to\infty$, fix $y$ with $v_3(y)\ne a$ and condition on
an entry there by $H$. On $v_3(y)=a$ the same description with
$k=a$ requires conditioning also on at most $a$ odd departures.
Up to variation $O_c(1/h)$ only $k$ ones occur and one
can choose the word and its end by a uniform $(k+1)$-subset of
$\{0,\ldots,\lfloor h\rfloor\}$, with the largest member the
end date. When $k=0$, discard the set with end date zero.
The date margin and the possible failure of first entry have
the error already bounded in (3). Coupling independent uniform
points to this grid and discarding ties proves the stated order
statistics convergence, uniformly in $y$.

## The clock for one offset

For each fixed odd $c$ the positive-time entry probability
under the deadline of (2) is $\Phi(z)+o(1)$. The centered
and normalized entry time conditioned by the deadline has
the corresponding truncated normal limit. We give the
argument to make the dependency on T1 explicit.

It suffices to use [[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]](c), the residue sum for $q$ odd
prime to three, with its T1 input. For $c=3^a q$ let $J_j(x)$
count odd departures at dates $0,\ldots,j-1$, and pass to
$n=\min\{j\ge0:J_j(x)=a\}$. For $a>0$ the last odd departure
of this prefix is at date $n-1$. For $a=0$ use the empty word
at $n=0$. The tail probability past any large **fixed**
$N$ has upper limit the fair binomial probability of fewer
than $a$ ones in $N$ letters. This tends to zero with $N$.
A hit before that cutoff costs $O_N(Y/X)$, by the halving
lower bound for departures from above $Y$. On each fixed
such word of length $n$, the input is one class modulo $2^n$ and
$$
 T_c^n x/3^a=(x+qB_n)/2^n
$$
is integral, where $B_n$ is the integer intercept
in $2^nT_c^n x=3^a x+cB_n$ on this word. These quotients run over consecutive integers
in a bounded translate of $[1,X2^{-n}]$, with endpoint error
depending on the fixed word. The future map after division
is $T_q$ and the level is $\lfloor Y/3^a\rfloor$. The new
log gap is $T-n+a\log_2 3+o(1)$, differing by a bounded
amount. Thus the normal statement for units transfers to
each fixed word. Send $N$ to infinity last.

Here is that statement for fixed $q$ of either sign.
At width $W$ write $s=\log_2(W/Y)$. As in the proof of [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]], expose
one fair bit and replace the next state by a uniform start
through $W/2$ or $3W/2$, adding one to the clock. Uniformly
over tests of the full first-entry outcome of absolute value at
most one, the error is $O_{q,A}(s^{-A})$ for arbitrarily large $A$, when $s$ is
large. Indeed the odd image occupies a single class modulo
three up to $O_q(1)$ endpoint errors. To replace this class
put $m=\lfloor s/4\rfloor$. The event of an entry within
the next $m$ steps is supported on positive starts through
$2^mY$ up to bounded rounding. Ignore that event in both
laws at cost $O(2^{m-s})$. Above the target no odd step decreases the current site
for sufficiently large $Y$. A test of a later entry can now
be evaluated on $T_q^m$ alone, with the clock shifted by $m$.
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]](c) and division by the interval length give the
claimed bound. In detail, use an indicator vector of the
outcome from the shifted site in that estimate. Its first
norm is at most one. The divided error is
$O_{q,A}(m^{-A}+2^m/W)$, and replacing the exact class
size by one third of the interval length costs $O(1/W)$.
Endpoint errors from negative images of
small odd starts for $q<0$ are $O_q(1/W)$ and immediate
entries cost $O(Y/W)$.

For fair bits put $S_i=i-\theta J_i$, $\theta=\log_2 3$.
Stop at first $S_i\ge T-r$ with
$r=\min(T^{1/4},\sqrt{\log_2Y})$. The expected number
of visits to a unit interval is uniformly bounded by
the geometric Chernoff tail after the first visit,
using the positive drift $\gamma$. Thus the total
replacement error is $O_{q,A}(r^{1-A})$. This follows
first on finite stopping horizons by telescoping the
one-step comparisons and then by taking the horizon
to infinity. At this point the remaining uniform width
has log gap in $[r-1,r]$. Through
$N=\lceil 2r/\gamma\rceil$ more steps the bits are fair
up to error $O(2^N/(Y2^{r-1}))=o(1)$. With probability
$1-o(1)$ the extra fair drop exceeds $r+1$. The affine
upper bound then gives an endpoint at most
$Y/2+|q|(3/2)^N<Y$ eventually. Before a first hit from
above the path stays positive. Hence misses have vanishing
mass and the extra duration is $o_{\Pr}(\sqrt T)$.

Finally at fixed $n$, $\max_{i\le n}S_i-S_n$ is tight
uniformly in $n$ by reversing the increments and using
negative drift for their negatives. At
$n=\lfloor T/\gamma+w\sigma_t\sqrt T\rfloor$ the binomial
central limit theorem then gives crossing probability
$\Phi(w)+o(1)$, because the individual increment standard
deviation is $\theta/2$ and $r=o(\sqrt T)$. This proves
the required deadline mass and the truncated clock limit
at every finite normalized deadline. Tightness gives the
limit at $+\infty$, also for the actual infinite deadline.
No quantitative relation between $T$ and $Y$ has been used.

## Overlap and collisions

If $3^r\mid y$, there is an index with $a_i\ne v_3(y)$ and
$\min(a_i,v_3(y))=r$. Indeed take an index with larger valuation
if $v_3(y)=r$, and one at $r$ otherwise. This gives the upper
bound with $k=r$ in (3). For every index, the words with at
most $r$ ones give the same lower estimate. The other sites
contribute $O(Y(1+h)^{r}/X)$ altogether, and there are
$Y/(2\cdot3^r)+O(1)$ selected sites. This proves (1) and
its uniformity assertion, since the relative counting
error on each of these multiples is $O(1/h)$ and the
total outside them is a vanishing fraction.

For (2) use the single-input deadline law just proved for each offset. Its mass
is $\Phi(z)+o(1)$, and (3) outside the site's own valuation
costs $O_c((Y/X)(1+T)^{a+1})=o(1)$. Thus the mass on valuation
$a_j$ of its own law is $\Phi(z)+o(1)$. The same conclusion
applies to any smaller central deadline with a fixed finite
normalized limit. Here $H>T$ eventually. At every $y$ of
valuation $a_j$ all other factors are given by (3) with
relative error $O(1/T)$. The contribution to (2) from these
sites is therefore
$$
 \big(\Phi(z)+o(1)\big)
       \prod_{i\ne j}\frac{T^{1+\min(a_i,a_j)}}
                            {(1+\min(a_i,a_j))!\,X}.             \tag{5}
$$
On sites with none of these valuations, (3) for all the
factors costs at most $O(Y(1+T)^{\sum_i(a_i+1)}/X^d)$
in total, which is negligible since $Y/X=2^{-T}$.
In (5) the exponent of $T$ is
$\sum_{i<j}(a_i+1)+(d-j)(a_j+1)$. The increase on going from
$j$ to $j+1$ is $(d-j-1)(a_{j+1}-a_j)$. Thus just the top
two terms have the maximal exponent, and their factorials
agree as well. This proves (2).

The shallow factors are uniform up to relative $O(1/T)$,
even after fixing the whole path of the remaining start.
The conditional site law and the normal clock therefore
follow from the corresponding single law. Given the site,
the shallow paths are conditionally independent and the grid
couplings above are uniform, giving the asserted joint limit.
