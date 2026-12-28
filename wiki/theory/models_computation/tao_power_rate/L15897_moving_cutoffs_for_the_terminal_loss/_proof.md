---
name: theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/_proof
desc: |
  Truncate a binomial rotation at a fixed endpoint.
  To sum over endpoints, retain the level in the
  first-step recursion and count central indices in
  complete blocks of a convergent denominator.
tags: []
sources: []
created: 2026-12-27T03:51:07Z
updated: 2026-12-27T03:51:07Z
---

# theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/_index|L15897]].
The fixed-site estimate uses L15646. We control all
remaining sites by the input trit estimate and the
crossing recursion of L15647.

## 1. A fixed odd endpoint

For $b_i(j)=2^{-i}\binom ij$ with zero extension, put
$$
 \begin{aligned}
 V_y(s)&=\sum_{k\in\mathbb Z}2^{-k-s}
                    [y\le2^{k+s}<y+1/3],\\
 R_{n,j}(y)&=3^j2^{-n}\#\{x:T^nx=y,\ J_n(x)=j\}.
 \end{aligned}
$$
The contribution at $y,j$ before either cutoff is
$R_{n,j}(y)V_y(s+j\theta)$ by scaling both endpoints
by $2^n3^{-j}$. At fixed $y$ the cost of replacing
$R_{n,j}(y)$ by $R(y)b_n(j)$ is $o_y(1)$ in the sum
over $j$ even with either cutoff, by
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646 (5)]].
The height cutoff acts on the individual boundary
inside $V_y$. Its original log level lies between
$n-\theta j+\log_2 y$ and $n-\theta j+\log_2(y+1/3)$.
Thus replacing that cutoff by $j\le n/2+u\sqrt n/\theta$
changes at most $O_y(1)$ terms, of total cost
$O_y(n^{-1/2})$ by the binomial peak bound.

Uniformly in $a,s$,
$$
 \sum_{j\le a}b_n(j)V_y(s+j\theta)
     =\left(\sum_{j\le a}b_n(j)\right)\int_0^1 V_y+o_y(1).
$$
On a nonconstant Fourier character, geometric summation
uses the irrationality of $\theta$ and gives bounded
partial sums. Summation by parts and unimodality give
$O(n^{-1/2})$ for each fixed such character. Approximate
continuous functions by trigonometric polynomials and
bound $V_y$ from above and below by continuous functions
with arbitrarily close integrals. This keeps the exact
boundary convention. Integration gives
$\int V_y=1/(y(3y+1)\ln2)$. L15646 (4) gives the stated
total mass. The central limit theorem for the fair
binomial, of variance $n/4$, holds uniformly in the
cutoff by continuity of $\Phi$. This proves the two
approximations at a fixed site even for arbitrary $u$.

## 2. Retaining the crossing level

It suffices to prove tightness in the terminal site for
the height restriction with $u=B_n$, where $B_n\ge0$
and $B_n=o(q)$ for the denominators of the statement.
Indeed for bounded upper cutoffs take $B_n$ constant
at least $\max(0,U,\theta U)$ and take the largest
denominator through $\sqrt n$. For (2) take
$B_n=\max(1,\theta)A_n$ for large $n$. The count
restriction implies the height restriction with
parameter $\theta u$ since every crossing satisfies
$\log_2 b\ge n-\theta J_n(x)$.

Write $W_r(x;s)$ for the uncut crossing weight at one
start as in
[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_proof|the proof of L15647]].
For $\chi(x)=3[x\equiv2\bmod3]-1$, its recurrence (4)
uses $P f(s)=(f(s)+f(s+\theta))/2$ and
$E_r(s)=\tfrac12\sum_x\chi(x)W_r(x;s+\theta)$.
We apply the recurrence with terminal site and log level
retained. An even predecessor of $x$ scales the heights
by two. An odd predecessor exists on class two modulo
three and scales them by $2/3$. Thus the two contributions
use phases $s,s+\theta$, add $1,1-\theta$ to the
respective log levels, and have weights $1/2$ and
$(1+\chi(x))/2$ times the old weights. The terminal
site is unchanged. This identity on the marked terms
can be iterated before testing the marks.

In the initial term $P^nL_0$, for each $j$ the phase
is $s+j\theta$ and the log level increases by $n-j\theta$.
The part from terminal sites $y>Y$ costs $O(1/Y)$
uniformly even without restriction. At date zero at
most one odd $y$ uses each boundary, and the reciprocal
weights above $Y$ sum geometrically.

In the term from $E_r$, put $i=n-1-r$. For
$0\le j\le i$ a crossing from $x$ at phase
$s+(j+1)\theta$ with original log level $v$ contributes
$$
 \tfrac12\chi(x)b_i(j)W_r(x;s+(j+1)\theta),\qquad
 \begin{cases}
 \text{terminal site }T^rx,\\
 \text{level }v+i+1-(j+1)\theta,\\
 \text{odd count }J_r(x)+j+1.
 \end{cases}                                                   \tag{3}
$$
There is at most one such crossing per phase since
the ratio of the endpoints is at most $4/3$. Call it
admitted if the displayed level is at least
$\gamma n-B_n\sqrt n$. The fixed-date absolute bound
in the proof of L15647 (5) justifies the sums, also
after imposing restrictions.

## 3. One start in the forcing term

For $2^l\le x<2^{l+1}$ let
$$
 D_{n,R}(x;s)=\sum_{R\le r<n}\sum_{j=0}^i b_i(j)
             W_r(x;s+(j+1)\theta)[\text{admitted}].
$$
We show for all sufficiently large $n$, uniformly in $x,s$,
$$
 D_{n,0}(x;s)\ll(1+l)/x,\qquad
 \lim_{R\to\infty}\limsup_{n\to\infty}\sup_s D_{n,R}(x;s)=0
                       \quad\text{for each fixed }x.           \tag{4}
$$

Group indices in bands
$t\sqrt n\le|j-i/2|<(t+1)\sqrt n$, $t\ge0$ integral.
In each band $b_i(j)\ll(i+1)^{-1/2}e^{-ct^2}$ and
the total binomial probability in that band is
$O(e^{-ct^2})$ with absolute $c>0$. These follow by
the central binomial bound and consecutive ratios,
summing the resulting Gaussian tail with $i\le n$.
The atom at $i=0$ lies in band zero.

Because $v\le\log_2 Z_r(x)+1$, (3) forces
$$
 \log_2 Z_r(x)\ge\gamma r-C(B_n+t+1)\sqrt n.
$$
Thus for
$r\ge C'(l+1+(B_n+t+1)\sqrt n)$ with $C'$ large enough,
$W_r\le1/Z_r(x)\le2^{-\gamma r/2}/x$. Summing over
$j$ and these $r$ costs $O(2^{-c'(t+1)\sqrt n}/x)$
for some $c'>0$.

Below this bound on $r$, the case $i<n/2$ requires
$n\ll l+1+(t+1)^2$ for large $n$. Indeed $r>n/2-1$,
$B_n=o(\sqrt n)$ and the remaining multiple of
$(t+1)\sqrt n$ is bounded by $n/8+O((t+1)^2)$.
Since $W_r\le1/x$, these terms cost
$O((l+1+(t+1)^2)e^{-ct^2}/x)$. For fixed $x,t$ they
are absent eventually. Both ranges therefore have
vanishing total for fixed $x$ by summation in $t$.

## 4. Padded rotation blocks

It remains to consider $i\ge n/2$ and
$R\le r<C'(l+1+(B_n+t+1)\sqrt n)$.
Split this range into consecutive integer intervals $I$
of length at most $\sqrt n$, using
$O(1+B_n+t+l/\sqrt n)$ intervals. Write
$$
 F_I(z)=\sum_{r\in I}W_r(x;z),\qquad
                         a_r(x)=\int_0^1W_r(x;z)\,dz .
$$
The sum $F_I$ counts the boundaries in the single
interval $[Z_{\min I}(x),Z_{1+\max I}(x))$. Its variation
on the circle is $O(1/x)$. Indeed the sum of reciprocal
grid boundaries at least $w$ is
$2^{1-\{z-\log_2 w\}}/w$, including the value $2/w$
at a tie. Take the difference at the two endpoints.

On $q$ successive rotation indices the sum of $F_I$
is at most $q\int F_I+O(1/x)$. The points differ from
a translated uniform mesh by at most $1/q$, using the
convergent with denominator $q$. This gives bounded
counting error on any interval, including its endpoints
with either convention. Integrating the discrepancy
against the variation gives the stated bound.

For one $I$ all the relevant $j$ lie in one interval
of length $O((1+t)\sqrt n)$. Bound the binomial weights
by $Ce^{-ct^2}/\sqrt n$, remove restrictions by positivity,
and pad the index interval to a multiple of $q$.
As $q\le\sqrt n$, the complete blocks give cost at most
$$
 C(1+t)e^{-ct^2}\left(\sum_{r\in I}a_r(x)+\frac1{qx}\right).
$$
Summing over $I,t$ bounds this last range by
$$
 C\sum_{r\ge R}a_r(x)+C\frac{1+B_n+l/\sqrt n}{qx}.
$$
The first sum equals
$(1/Z_R(x)-1/Q(x))/\ln2$ with $Q=\lim Z_r$, counting
$1/\infty$ as zero. The second term tends to zero for
fixed $x$. This proves (4), including the uniform bound
at $R=0$.

## 5. Removing large terminal sites

On $2^l\le x<2^{l+1}$ the sum of absolute contributions
for $r<l$ is exponentially small in $l$. Indeed the
proof of L15647 (5) bounds the absolute crossing sum on
the block by $O((1+r)2^{-l}3^{r/2})$ uniformly in phase,
and each binomial row sums to one.

For $r\ge l$ group the inputs by $(T^lx,J_l(x))$.
Within a group the crossing, terminal site, and shifted
level in (3) agree for each $r,j$. Hence the same
grouping works after restricting to $T^rx>Y$. By
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at step one, modulus three, length $2^l$, and time $l$,
the sum of absolute group sums of $\chi$ is
$O(2^l(1+l)^{-4})$. Apply (4) to one representative
per group. This gives $O((1+l)^{-3})$ for the block
and permits uniform removal of all large input blocks.

For the remaining finite list of inputs, the second part
of (4) removes large $r$ in the upper limit. At bounded
$r$ only bounded terminal sites occur. With the initial
term of Section 2 this proves
$$
 \lim_{Y\to\infty}\limsup_{n\to\infty}\sup_s
                        \sum_{y>Y} H_n(s,B_n;y)=0 .
$$
Both original measures are positive. This bound and
the tail of $\mu$ let us sum the fixed-site limits of
Section 1, proving (1) and (2).

For the all-date example take the largest denominator
$q\le\sqrt n$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
its successor is less than $360q^{133/10}$. Thus
$q\gg n^{5/133}$, enough for the stated power.
