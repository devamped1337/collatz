---
name: theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/_proof
desc: |
  Stop a fair walk at bounded height in the log
  scale. On large weights compare survival with
  the first sign by a reflected bridge. Control
  future crossings on the remaining finite tails.
tags: []
sources: []
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/_proof

***

Use the definitions of [[theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/_index|L15638]].
The only corpus input is the first trit comparison of
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]].
We take $N\to\infty$ first and then send the stopping
scale to infinity.

For $z_i=(D_i,T^i x)$ the quantity $V(z_i)$ is
nonincreasing in $i$. Indeed the untruncated increment
at an even departure is at most $1-\beta$ except at
two where it is zero. At odd $w\ge3$ it is at most
$-1+\beta\log(5/3)<0$. At one it is again zero.
Also $g(y)\ge \log y\ge0$, so $V(z_m)$ dominates
$(1-D_t)_+$ for every $t\ge m$.

## The fair walk up to a bounded scale

Take a fixed large $L$. Use fair independent bits
with $h_i=i-2j_i$ where $j_i$ is the count of ones.
Write
$$
    s_i=B-\gamma i-\theta h_i/2=B-i+\theta j_i,
    \qquad \sigma=\inf\{i:s_i\le L\}.
$$
This stop is defined on the full walk, including paths
that have crossed below height zero. Denote uniform
summation on $1\le y\le2^s$ with mass $2^{-s}$ by
$P_s$. For date $i$, height $h$, scale $s$, and a site
$y$ of that row define the remaining duration $n=m-i$
and final label
$$
                    z(y)=(D_n(y)-h,T^n y).
$$
For all paths and such $y$ the monotone bound is
$$
                V(z(y))\le (1+h+\beta s)_+ .                 \tag{3}
$$

Fix $\epsilon>0$. Take any real function $f$ of the
terminal label with $|f|\le V[V>\epsilon\sqrt N]$.
The following two formulas hold uniformly in $f$,
for any fixed large $R$.
$$
 \begin{split}
 X^{-1}\sum_z A_z f(z)
   &=\mathbb E\left( [\sigma\le m,\ \min_{i\le\sigma}h_i\ge0]
       P_{s_\sigma}\{f(z(y))[M_n(y)\le h_\sigma]\}\right)
                     +O_R(L^{-R})+o(1),\\
 X^{-1}\sum_z E_z f(z)
   &=\mathbb E\left( [\sigma\le m]\, Z_r
       P_{s_\sigma} f(z(y))\right)+O_R(L^{-R})+o(1),
 \qquad r=\lfloor B/4\rfloor,\quad Z_r=h_r/r .
 \end{split}                                                 \tag{4}
$$
In the expectations use $i=\sigma$, $n=m-\sigma$.
When $\sigma>m$ take the displayed terms to be zero.

### One-step errors

For the first formula kill the walk at its first
negative height. For the second leave it unrestricted.
At an even departure the scale and height move by
$(-1,1)$, and the coefficient is exactly $1/2$.
At an odd departure they move by $(\theta-1,-1)$.
The odd images are the class two modulo three through
$2^{s+\theta-1}+1/2$. In the first formula the odd
term is zero at $h=0$. In every other case the class
restriction may be erased by L13856 after dropping
the possible final half unit. Specifically the error
at this split is
$$
                O_D((1+|h|+s)s^{-D})                         \tag{5}
$$
for every fixed $D$, by (3). Here the one-step weight comes from multiplying
the class indicator by three at the new scale and then
taking half the resulting mass. The terminal label and,
if imposed, the remaining barrier are determined by
the triple of L13856 whenever
$n-1\ge\lfloor(s+\theta-1)/2\rfloor$.

If that last condition fails, the high test is zero
except on an exponentially small fraction of the row.
The bound
$$
    1+h+\beta s=1+\beta(B-\gamma m+\gamma n)
$$
alone does not give this conclusion for an arbitrarily
large $s$. Instead retain the negative dependence on
$s$ using the following sharper estimate. For $n$
remaining steps from $y$ put
$$
 W_n(y)=\sum_{0\le j<n,\ T^j y\ {\rm odd}}
                          \log(1+1/(3T^j y)).
$$
The affine identity gives
$$
     1+h-D_n(y)+\beta\log T^n y
       =1+\beta(B-\gamma m+\log y-s+W_n(y)).                 \tag{6}
$$
For $n\le s/2+2$, the typical histories from $y$ at
this scale have exponentially small $W_n$. To see
this, except on a proportion $O(2^{-s/4})$ of starts
we have $y\ge2^{3s/4}$ and
$T^j y\ge2^{-j}y\gg 2^{s/4}$ at every such date.
On these inputs (6) is bounded above by
$O(1+l)=o(\sqrt N)$.
On the exceptions use (3). These arguments apply
to both children as well, adjusting absolute constants,
including under the one trit restriction since its
multiplier is at most three. This proves (5) also
at short remaining durations. At $i=m$ with $s>L$
the terminal value is at most $1+\beta(B-\gamma m)$,
so is below the displayed high cutoff.

### Summing the errors

For the ballot expression divide the value of the row
by $h+1$ while the walk is alive. The new probabilities
are $(h+2)/(2h+2)$ and $h/(2h+2)$, so the error is
$O_D((1+s)s^{-D})$ and the scale has conditional drift
at most $-\gamma$. Before stopping, convexity of $1/s$
gives
$$
             \gamma\mathbb E\sum_{i<\sigma\wedge m}s_i^{-2}
                              \le (L-1)^{-1}
$$
under this changed walk. Its path multiplier relative
to the fair walk is $h_i+1$ on surviving prefixes,
which cancels the normalization at the stop. This
gives the first error in (4).

For the signed expression apply the first split
with signs plus for even and minus for odd, then
iterate to $r$. At these dates $s\ge B-r$ and
$|h|\le r$, so summing (5) costs $o(1)$ for large
$D$. Conditioning on the first count replaces the
first sign by $Z_r$, since all remaining data then
depend only on the count. Continue up to the stop or
$m$. For every unit interval of scales the number $U$
of visits by the free walk has bounded second moment,
uniformly in the interval. After the first visit
the return probability at lag $j$ is exponentially
small for large $j$ by the drift. This bounds the
expected number of visits uniformly, and summing
ordered pairs of visits using this bound at the first
date bounds the second moment. Thus
$$
    \mathbb E\big[U|Z_r|(1+\max_{i\le m}|h_i|)\big]\ll1
$$
by Hölder, the fourth moment bound $\mathbb E Z_r^4\ll N^{-2}$
and the fourth moment maximal inequality for $h_i$.
Summing (5) over the unit intervals gives the second
error in (4).

## The final segment

At the stop $L-1<s\le L$ there are only finitely
many possible $y$. For each such fixed integer,
either its trajectory is periodic after a finite
prefix or all its sites are distinct. In the second
case $W_n(y)\ll\log(n+2)$ by comparison of the
distinct reciprocals with the harmonic sum. By (6)
the weight $V$ is $O(1+l+\log(N+2))$, below the
high cutoff for large $N$. No conjecture on the
speed of escape is involved.

In the first case the sites are bounded in terms
of $L$. Also $M_n(y)-D_n(y)=O_L(1)$ uniformly in
$n$. Indeed every lap has nonnegative increment
of $D$, since $T^i y\le 2^{D_i(y)}y$ for all $i$
by the elementary bound $T w\le2w$ at odd $w$.
For a periodic trajectory the minimum of the future
increments relative to any date is bounded below
uniformly as well. It follows that at this stop a
nonzero test requires
$$
       h_\sigma\ge \epsilon\sqrt N-O_L(1),\qquad
       M_n(y)\le h_\sigma.                                  \tag{7}
$$
The second condition follows since otherwise
$1+h_\sigma-D_n(y)+g(T^n y)=O_L(1)$. Consequently
the two terminal tests in (4) now agree. In
addition $\log T^n y=O_L(1)$ on a high test.

## The two ends of the bridge

Condition on $j_i=k$ at a possible stopping date
$$
              i=\lceil B-L+\theta k\rceil,
       \qquad v=i-(B-L+\theta k)\in[0,1).
$$
Write $h=i-2k$. Only this date is possible for
each count $k$. Given the total, first passage
at $i$ requires that every nonempty reversed partial
sum of the increments $1-\theta\cdot\text{bit}$
be strictly larger than $v$. This follows by
subtracting each earlier position from the final
one. Call the reverse condition $\mathcal R$.

On the high terms in (7) we have $k/i\le1/2$.
Truncate the reverse condition after $u=\lceil C\ln N\rceil$
bits. The conditional probability of a missed
violation is $O(N^{-4})$ for large fixed $C$.
Indeed in $b$ reversed bits a violation requires at
least $(b-1)/\theta$ ones. For $a>0$ the conditional
exponential moment of the count is at most
$(1+(k/i)(e^a-1))^b$, by expanding the product
and bounding the probability of $j$ specified ones
by $(k/i)^j$. Apply the bound at small fixed $a$
and sum over $b>u$.

Fix the last $u$ bits. Write $h'$ for the height at
$i-u$. Since $h>2u$ for large $N$, these final bits
cannot violate the nonnegative-height condition.
The unused prefix is a uniform bridge with this
endpoint. Reflection and exchangeability give
$$
 \Pr(\min_{j\le i}h_j\ge0\mid k,\text{suffix})
               =\frac{2(h'+1)}{i-u+h'+2},
 \qquad
 \mathbb E(Z_r\mid k,\text{suffix})=\frac{h'}{i-u}.
$$
Here $r<i-u$ since $i\ge B-L$. The first probability
minus twice the second expectation has magnitude
$O(1/N+h^2/N^2)$, since $i\asymp N$. Both formulas
can be multiplied by the same truncated reverse
test. Removing the truncation therefore gives
$$
 \big|\Pr(\mathcal R,\min_{j\le i}h_j\ge0\mid k)
              -2\mathbb E(Z_r[\mathcal R]\mid k)\big|
                        \ll N^{-1}+h^2/N^2.                 \tag{8}
$$
This comparison needs no asymptotic equidistribution
of the overshoot.

Multiply by $2^{-i}\binom ik$ and the terminal
expectation, bounded by $1+h+\beta L$. Since
$i\asymp N$, the binomial factor is
$O(N^{-1/2}\exp(-c_0 h^2/N))$ by Stirling and
the binomial tail. At most a fixed number of $k$
give any one $h$ since $h=B-L-(2-\theta)k+v$.
Thus the total error in (8) is $O_L(N^{-1/2})$.
Taking $N$ to infinity and then $L$ to infinity
shows (1) on the high weights, by testing with
$V$ times the sign of $A_z-2E_z$ there.

### Removing the lower cutoff

For the ballot part the weights $V\le\epsilon\sqrt N$
cost $O(\epsilon)$ since survival to $m$ implies
survival to $r$ and the first $r$ bits are fair
up to total variation $O(2^r/X)$. The fair survival
probability is $O(N^{-1/2})$ by reflection. For
the signed part take any terminal test bounded by
$\epsilon\sqrt N$. Use just the first $r$ steps
of the second expansion in (4), for which the
trit estimate always has sufficient remaining
duration. The expectation is bounded by
$\epsilon\sqrt N\,\mathbb E|Z_r|+o(1)=O(\epsilon)+o(1)$.
Taking the sign of $E_z$ in the test gives the same
bound in absolute mass over the labels. Letting
$\epsilon$ decrease proves (1).

## All later observation dates

Two further estimates follow by the same argument.
With $z=(d,y)$, write $H(z)=(1-d)_+$ and
$$
        U(z)=\sup_{j\ge0}
               (1-d-D_j(y))_+[d+M_j(y)>0].
$$
Both $V-H$ and $U$ are nonnegative and at most $V$.
We show
$$
  X^{-1}\sum_z(A_z+|E_z|)\{V(z)-H(z)+U(z)\}\longrightarrow0.
                                                               \tag{9}
$$
For the ballot part restrict again to high $V$.
At the bounded-scale stop these labels have cyclic
tails with terminal $g(y)=O_L(1)$, so $V-H=O_L(1)$.
Also $U=O_L(1)$ by the uniform lower bound on
increments after any date of a trajectory from those
finitely many cyclic starts. The probability of
survival to the stop is $O(N^{-1/2})$ by survival
to $r$, so the first expansion of (4), divided by
two if necessary to bound the test by $V$, gives
the result on this part. The low weights again cost
$O(\epsilon)$. For $|E_z|$ use (1) and
$2|E_z|\le A_z+|A_z-2E_z|$.

At date $p=m+j$ all starts in the label have the
same $D_p=d+D_j(y)$. The number still surviving
is $A_z[d+M_j(y)\le0]$. The error in (2) is
therefore bounded after normalization by (1) and
the contribution of $A_z U(z)$ to (9). This proves
the uniform claim.
