---
name: theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/_proof
desc: |
  Bound entry dates by the accumulated correction and
  count inverse words at a fixed bias. A choice of the
  last inverse gaps gives enough initial deficit for the
  running barrier at the same exponential rate.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/_index|L15868]].
We bound the whole tail by a weighted count up to the
entry site. For the lower bound on an exact height we
use the block construction for a prescribed duration.

## 1. Separation

For the cycle $C$ put $\delta=2m/P-1$, so
$b=1-c\delta$. The correction on a lap is
$$
 P-\theta m=\sum_{y\in C,\ y\ \mathrm{odd}}\log(1+1/(3y))>0 .
$$
Every lap has an odd site. Since each term is at most
$2-\theta$, we have $P\le2m$ and $\delta\ge0$. Thus
$0<b\le1$. Also $D_s(y)=\delta s+O_C(1)$ uniformly for
$y\in C$ by removing whole laps.

On a path of distinct departures the sum of the same
corrections is less than one, by
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]].
If one occurs, use $29/20$ before reaching it and include
its own factor $4/3$. Multiplication on the entire path
gives
$$
 \theta(-D_N(x))/2=\log x-\gamma N-\log T^N x+
      \sum_{\substack{0\le i<N\\T^i x\ \mathrm{odd}}}
                           \log(1+1/(3T^i x)).                 \tag{2}
$$
Thus $-D_N>2(1+\gamma)/\theta$ at $x\le X$ forces a
repeat, with an extra cycle if one has not been visited.
For $x$ in the basin of $C$ with this deficit write $t$
for the first entry date into $C$, $j=J_t(x)$, and
$y=T^t x$. The correction in (2) is at most
$2+\gamma b(N-t)$ by splitting into the transient
part, whole laps, and a partial lap.

For $-D_N(x)\ge h$ with $h\to\infty$ it follows that
$$
 \begin{aligned}
 t&\le N-ch/b+O_C(1),\\
 2j&\le t-h-\delta(N-t)+O_C(1)
                \le N-h/(\gamma b)+O_C(1),\\
 t-\theta j&\le\gamma N+O_C(1).
 \end{aligned}                                                  \tag{3}
$$
The second line uses the excess on the cycle and
$b+c(1+\delta)=1/\gamma$. The third uses (2) at $t$
in place of $N$, or directly
$t-\theta j=\log x-\log y+$ the prefix correction.
Nonnegativity of $j$ proves the upper cutoff. At
$h/N\to\gamma b$ we have $j=o(N)$. Given $y$ and the
prefix parity word the start is unique, so the count
is at most $2^{o(N)}$ by summing binomial coefficients
over the possible dates and counts.

For the matching tail example take any $z\in C$,
$e=\lfloor B-\log z\rfloor$, and $x=2^e z$. Then
$$
       -D_N(x)=e-\delta(N-e)+O_C(1)=\gamma b N+O_C(1).
$$
The first $e$ steps are even and the greatest excess
afterward is at most $D_N+O_C(1)$ since $\delta\ge0$.
Thus the path obeys the ballot condition for all large
$X$. On an extra cycle this also proves the converse
witness assertion.

## 2. Exponential upper bound

Let $0<u<\gamma b$ and $h/N\to u$. Put
$$
 v=u/b,\qquad T_*=1-cv,\qquad j_*=(1-v/\gamma)/2,\qquad
                  p=j_*/T_* .
$$
Then $T_*-\theta j_*=\gamma$, $T_*-2j_*=v$ and
$0<p<1/2$. By the positive-target upper estimate of
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]],
the sum of $(3p)^{J_t(x)}(1-p)^{t-J_t(x)}$ over
$T^t x=y$ for fixed $y$ is at most $2^{o(t)}$.
The fixed height factor there is absorbed. For
$t\le N$ the error in the logarithm is $o(N)$
uniformly by separating bounded $t$.

Set $s=-\log(1-p)$ and
$\chi(s)=\log(3^{s-1}/(2^s-1))$. This is nonnegative
for $0<s\le1$ since it vanishes at one and
$\chi'(s)=\theta-2^s/(2^s-1)<0$. Divide by the word
weight at count $j$. Using (3), the binary log of the
count at $y,t,j$ is at most
$$
 \begin{aligned}
  s(t-\theta j)+\chi(s)j+o(N)
      &\le N(s\gamma+\chi(s)j_*)+o(N)\\
      &=N(T_*H_2(p)-\theta j_*)+o(N).
 \end{aligned}
$$
This used no barrier. Summing polynomially many choices
and subtracting $B=\gamma N+O(1)$ proves the upper
rate $-I(v)$ for the normalized tail.

## 3. The exact height under the barrier

Assume the finite-place rational Subspace Theorem as in
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]].
Fix an odd cycle site $y$. It is prime to three, since
an odd departure gives a site prime to three and this
property persists. Choose the least $s\ge0$ with
$$
       t=N-s,\qquad j=(N-h)/2-J_s(y),\qquad
                           t-\theta j\le B-\log y.              \tag{4}
$$
Indeed $t-\theta j=\gamma N+\theta h/2-\gamma b s+O_C(1)$,
so the first such $s$ is $ch/b+O_C(1)$. It lies in
$[0,N]$ for large $N$, with $t/N\to T_*$ and
$j/N\to j_*>0$. The parity hypothesis gives integer $j$.
Here $t$ is a chosen visit date, with no first entry
requirement. Any path to $y$ of length $t$ and count $j$
has $x\le2^{t-\theta j}y\le X$ by the positive correction.
Its final deficit at date $N$ is exactly $h$.

We detail which paths also satisfy the running condition.
Use [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof|L13848 §§4–6]]
at $j$ inverse odd gaps of total length $t-2$, reserving
two initial halvings in forward order. A gap $g\ge1$
inverts an odd return by $z\mapsto(2^g z-1)/3$.
It represents an odd departure and $g-1$ halvings
in forward order. The limiting duration per gap is
$S=T_*/j_*>2$. Fix $2<S'<S$ and sufficiently small
$\eta>0$ depending on $S,S'$.

In that construction use typical slope $S'$ and tolerance
$\eta$ (the parameter $\epsilon$ of L13848 §5).
Start with one inverse gap $(S-S')j/3+O(1)$ leading to
an odd unit. Use $m'=\lfloor(j-3)/r\rfloor$ blocks of
$r$ gaps for a sufficiently large fixed $r$. At most
$\eta m'$ blocks pay a penalty. Each other block has
duration in $[(S'-\eta)r,(S'+\eta)r]$, and each penalty
block costs at most $6r$ steps. The count supplied by
§5 there is at least
$$
                   2^{m'r(S'H_2(1/S')-\theta-3\eta)} .
$$
Complete the list except for its last two gaps using
fewer than $r$ further gaps of size at most six.
All blocks and these further gaps lead to odd units.
The remaining duration is
$$
             D=\tfrac23(S-S')j+O_{S'}(\eta j)+o(j).
$$
From the current odd unit $z$ use gaps $D-i,i$ with
$1\le i\le18$ and $2^i\equiv2^D z-12\bmod27$. This is
possible since two has order 18 there and the right
side is a unit. The intermediate inverse is integral
by reduction modulo three and the source
$(2^D z-2^i-3)/9$ is an odd unit. Both sites are positive
for large $D$.

After the initial two halvings the first two odd
departures therefore fit below the barrier. They use
$D$ steps in their two gaps, leaving deficit $D-2$.
Each complete typical block in forward order has
nonpositive excess since $S'-\eta>2$. All penalty
blocks together can add at most $2\eta j$ to any prefix
excess, and a partial typical block and the bounded
remainder cost $O_{S',\eta}(1)$. The final long gap
can add at most one. Choose $\eta$ small so $D-2$
absorbs these increases for all large $j$. From $t$
through $N$ the maximum excess is at most $-h+O_C(1)$
by periodicity. Thus every constructed path survives.

Distinct inverse lists yield distinct starts by forward
determinism and the fixed lengths. Letting $\eta$ tend
to zero and then $S'$ increase to $S$ gives the lower
rate before normalization
$$
 j_*(S H_2(1/S)-\theta)=T_*H_2(p)-\theta j_* .
$$
Subtracting $\gamma$ matches §2, proving (1) for the
exact height and hence for the upper tail.
