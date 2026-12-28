---
name: theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/_proof
desc: |
  Leave the last few letters exact and reverse them. An
  input trit controls successive densities. Splitting
  the conditioned reverse walk at its last zero gives
  stationarity for the forward records.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/_index|L15871]].
We use [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
for a trit and the valuation bound, and
[[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_index|L15870]]
for the transfer and the conditioning mass.

## 1. Reverse words and means

Fix a word $r$ of length $k$ with $l$ ones. Its inverse
state from $u$ has the form $(2^k u-b)/3^l$ with $b$
integral. Each new one specifies exactly one of the
three lifts of the previous legal class, since the
current numerator has unit coefficient on $u$ modulo
three. A zero leaves the constraint unchanged. Hence
$I_r$ specifies one class modulo $3^l$. On positive
integer inputs every legal step stays positive, and
the resulting state has the prescribed departure parity.

The transition kernel of the fair walk killed below zero
is symmetric. Thus $P_i(h)$ is also the probability of
going from $h$ to zero in $i$ live steps. The function
$h+1$ is harmonic for this walk, with value zero at $-1$.
Integrating (1) removes $3^l I_r$. The kernel composition
law and harmonicity give the asserted means. Both functions
in (1) are periodic modulo $3^k$ and at most $3^k$, by
the same sums without the legality constraint.

## 2. A trit in the last inverse state

For $r\in\mathcal R_k$ with $l$ ones and $h=2l-k$ write
$y$ for its legal inverse state from $u$. A further one
is allowed precisely for $y\equiv2\bmod3$. A further
zero is always legal arithmetically, and at height zero
its walk weight is zero. Subtracting the old contribution
from the sum over the two extensions therefore gives
$$
     2^{-k-1}3^l I_r(u)(3[y\equiv2\bmod3]-1)H(h),                \tag{8}
$$
where $H(h)=h+2$ for $R_k$, and
$H(h)=P_{n-k-1}(h+1)$ for $R_{n,k}$. Set (8) to zero
off the legal class. This uses the two recursions of
Section 1 at $h$, including when $n=k+1$.

Group by $l$ before taking first norms. For a fixed word,
the three legal residues modulo $3^{l+1}$ correspond to
the three starts $1\le y\le3\cdot2^k$ having forward word
$\mathrm{rev}(r)$. Indeed increasing a start by $2^i$
preserves the first $i$ parities and adds $3^{J_i}$ after
$i$ steps. This flips the next parity, giving one class
modulo $2^k$ per word by induction. The three lifts add
$3^l$ successively to $u=T^k y$ and cycle through the
input trits. The residue of $u$ determines $y\bmod3$
within that word.

The reverse prefixes are nonnegative precisely when
$M_k(y)=D_k(y)$. With $w=\log(3\cdot2^k)$, integrating
the absolute sum at each $l$ and summing over $l$ gives
the upper bound
$$
 \tfrac12\left\|
 E_w\big([M_k=D_k] H(D_k)(3[y\equiv2\bmod3]-1)
       \delta_{(J_k,\,T^ky\bmod3^{J_k+1})}\big)\right\|_1 .     \tag{9}
$$
Here $2^{-k-1}3^l/3^{l+1}=2^{-w}/2$. For $k\ge2$ the
triple at date $\lfloor w/2\rfloor\le k$ consisting of
excess, maximum, and site determines the data at $k$
by continuation. The factor $H$ is bounded by $k+2$.
Apply L13856 (1) to (9) at any sufficiently high power,
uniformly in $n$. This proves (2), absorbing the first
two indices in the constant. Summing the differences
from $k$ onward proves the rate for the limit.

## 3. Which dates can occur

By [[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_proof|L15870, Section 1]],
a terminal $u>2^A$ odd at date $n$ is described exactly by
$$
             D_n=M_n=0,\qquad T^n x=u .
$$
In particular $n=2j$ is even, and no earlier represented
input can be a power of two. At each of the $j$ earlier
odd departures the represented input shrinks by a factor
at most $5/6$. Hence $u\le(5/6)^j2^B$ and $n=O(B)$.
The ordinary affine product gives
$$
 \log u=\log x-\gamma n+
   \sum_{\substack{0\le i<n\\T^i x\text{ odd}}}
            \log(1+1/(3T^i x)).
$$
On a segment of distinct sites the sum is $O(\ln(2+B))$
by the harmonic sum. If a repeat occurs, $u$ is on the
resulting cycle. For least period at least $A/4$, at most
$O(1+B/A)$ segments of distinct sites suffice, giving
$o(A)$ in total. For shorter period every cycle site is
at least $2^{3A/4}$ since a step grows by at most two and
the site reaches $u$ within one lap. The entire cycle
part then costs $o(1)$. Thus $w_n\ge A/2$ uniformly for
all possible dates when $B$ is large.

## 4. Leave the final segment exact

For every even $n$ with $w_n\ge A/2$, set $k=\min(n,K)$.
At remaining length $s$ and allowance $h$ transfer
$$
 G_{s,h}(y)=[M_s(y)\le h,\ D_s(y)=h,\ T^s y>2^A,\
                 T^s y\text{ odd}]\,\delta_{T^s y}.
$$
Starting at $s=n$, $h=0$, apply the even and odd
recursions of L15870, Section 2, until $s=k$.
An odd step at zero kills the test. For $s\ge k$ the
triple $(D_k,M_k,T^k)$ determines the test by killing
on a crossing or continuing with allowance $h-D_k$.
When $k=n$ there is no transfer.

Otherwise all trit removals use $k=K$. Stop early at
width $B-\gamma i-\theta h_i/2<A/4$, with $h_i$ the
fair allowance. Such a prefix reaches height $\gg A$
within $O(B)$ steps since $w_n\ge A/2$. Its probability
is $O(\exp(-c_1 B^{1/3}))$ for some $c_1>0$, by a
binomial tail bound summed over dates. Each earlier
removal uses the short comparison in L15870 (5) at
width at least $A/4$. The errors for early stops, trits,
and rounding sum to $O_H(B^{-H})$ for every $H>0$,
even over all $O(B)$ dates. Restoring any omitted fair
paths at this same cost leaves
$$
         \sum_{h=0}^k P_{n-k}(h)
                  E_{w_n+\gamma k-\theta h/2}G_{k,h}.           \tag{10}
$$
Only $h\le k$ can end at zero allowance.

Reversing a suffix with $M_k=D_k=h$ gives exactly a
word in $\mathcal R_k$ ending at $h$. For $l=(k+h)/2$
ones, the width in (10) is $w_n+k-\theta l$, so the
input weight is $2^{-w_n-k}3^l$. At a legal positive
endpoint $u$ the inverse input is positive. Its upper
bound translates to
$$
                u\le 2^{w_n}+b_r,\qquad
                   0\le b_r\le (3/2)^k-1 .
$$
Indeed the additive constant in the forward affine map
is at most the one for $k$ odd steps. Dropping $b_r$
changes at most $1+(3/2)^k$ integers per word. The
cost even after summing all $2^k$ words is
$2^{-w_n+O(k)}$, negligible at every inverse power.
Now all terms with $w_n<A$ disappear. Applying (1)
to (10) proves (3), including the empty suffix at $n=0$.

## 5. Geometric sum of the even dates

For $u\le2^{cB}$ the dates $n<(1-c)B/(2\gamma)$ in (3)
cost exponentially little by $R_{n,k}\le3^k$. Otherwise
$n\asymp_c B$ on the contributing dates and $k=K$.
For $0\le h\le K$, $h\equiv K\bmod2$, put $i=n-K$.
Reflection and Stirling give uniformly
$$
 \begin{aligned}
 P_i(h)
 &=2^{-i}\binom{i}{(i+h)/2}\frac{2(h+1)}{i+h+2}\\
 &=2c_0(h+1)n^{-3/2}\big(1+O_c((K+1)^2/B)\big).
 \end{aligned}
$$
Indeed the binomial atom at the permitted central
parity is $c_0 i^{-1/2}(1+O(1/i))$, and moving out
to $h$ changes it relatively by $O((h+1)^2/i)$ by
successive ratios. In (1) this replaces $R_{n,K}$
by $2c_0 n^{-3/2}R_K$ with the same relative error
on nonzero terms. The resulting total is $O_c(B^{-1/2})$.
Each date costs $O_c(B^{-3/2})$ since a period of length
$3^K$ has mass $3^K$ under $R_K$ and $2^{w_n}\ge 2^A$.

At a given $u$ the final even date is
$n_*=2\lfloor(B-\log u)/d\rfloor$. At $n_*$ the factor
$2^{-w_n}$ is $2^{-\{B-\log u\}_d}/u$. Every earlier
even date multiplies this weight by another $2^{-d}$.
At $n=n_*-2j$ still in the retained range, replacing
$n^{-3/2}$ by $((B-\log u)/\gamma)^{-3/2}$ costs a
relative $O_c((1+j)/B)$. The geometric weights have
finite first moment and the discarded geometric tail
starts at $j\gg_c B$. This gives (4) for odd terminals.

All bounds apply uniformly to $b\in[B,B+d]$ as input
width with $A,K,cB$ unchanged, since $A\asymp b^{2/3}$,
$K\asymp b^{1/8}$, and $b-\log u\gg_c B$. Replacing
$b$ by $B$ in the slow factor costs a relative $O_c(1/B)$.
The phase has mean $1/(d\ln2)$ over a period by integration.
Even terminals cost $O(1/A)=o(B^{-1/2})$ throughout by
the bounded mean valuation in L13856. This proves the
window and parity assertions.

For example a reference list placing weights
$d_C c_0 j\exp(-j^2/(2N))/N$ at $p(2^j o_C)$, $j\ge0$,
for fixed representatives $o_C$ of the components
of masses $d_C$, has negligible tail above $2^A$ in
the scaled comparison on the card. Indeed the sums
over $j$ without $d_C$ are bounded by the corresponding
Riemann sums. Retain finitely many components up to
arbitrarily small lost density by L15870. On each,
$p(2^j o_C)\le2^j o_C$ forces $j\ge A-\log o_C$ in
the tail, and $A/\sqrt N\to\infty$. This tail estimate
does not require a formula for the small-cutoff counts.

## 6. Stationary ternary law

Give a length $k$ prefix $r\in\mathcal R_k$ probability
$2^{-k}(1+D_k(r))$. Harmonicity makes these probabilities
consistent. Each prefix fixes the legal class of the
starting $u$ modulo $3^{J_k}$, with $J_k\ge k/2$. These
nested classes determine a ternary integer. Filling the
unfixed digits uniformly at level $k$ gives density $R_k$,
so the integer has density $R$ by (2), testing first on
each fixed number of digits.

From height $h>0$ under this conditioned walk the probability
of hitting zero is $1/(h+1)$. Indeed the path weights
telescope to $1/(h+1)$ times the fair weights at a first
hit, and fair recurrence follows by the linear hitting
probability before an arbitrarily high level. Thus after
each visit to zero the next step is one and the probability
of no return is $1/2$. There is almost surely a last zero.
For $r\in\mathcal R_{2j}$ ending at zero, the probability
that $r$ is the prefix through that last zero is $2^{-2j-1}$.

Given this event, after the following one the remaining
walk with heights reduced by one has the original law.
Indeed each nonnegative shifted segment of length $l$
ending at $h$ has probability
$$
       2^{-l}\frac{h+2}{2}\cdot\frac{h+1}{h+2}\bigg/\frac12
                        =2^{-l}(h+1).
$$
The factors account for the path from height one and the
conditioning on never reaching zero. This law is independent
of $r$. To recover the original ternary integer from the
one specified by this remaining walk, undo the inverse
prefix $r\,1$ in reverse order. That is precisely the
forward map $\phi_r$. Hence the law with density $R$ is
stationary for (6). The linear coefficient of $\phi_r$ is
$3^{j+1}2^{-2j-1}$. Applying the same words to any two
states forces agreement on at least $i$ low trits after
$i$ steps. This proves uniqueness on every finite projection
and hence on $\mathbb Z_3$.

## 7. Conditioning and the next words

By L15870 (3) the probability in (5) is asymptotic to
$$
       \frac{c_0}{\sqrt N}
          \big((1-c)^{-1/2}-(1-a)^{-1/2}\big)>0.
$$
Thus using (4) after conditioning costs $o(1)$ in first
norm. In each cell of constant $\lfloor(B-\log u)/d\rfloor$
freeze the slow factor $((B-\log u)/\gamma)^{-3/2}$
at the upper endpoint of that cell. The relative error
is $O_c(1/B)$. Since $2^{-\{B-\log u\}_d}/u$ is constant
in the cell, the weights on odd integers there are now
proportional to $R_K(u)$.

Split each of the $O(B)$ cells into complete blocks of
length $2^{q+1}3^q$ and a remainder. The total lost
conditional mass is exponentially small. Indeed
$R_K\le3^K$, $u>2^{aB}$, and $(1+\theta)\eta<a$.
Eventually $K\le q$. On each complete block the Chinese
remainder theorem gives uniform binary residues modulo
$2^{q+1}$ subject to oddness, independently of the residues
modulo $3^q$ weighted by $R_K$. The latter law can be
replaced by the projection of the density $R$ at cost
$o(1)$ by (2). By the parity bijection of Section 2 this
gives $q$ fresh fair bits after the current odd departure.

For the actual records, the allowance identity says that
the odd site before the first crossing of $i$ is $u_i$.
Also $p(2v)=p(2p(v))$ since $P(2v)=2P(v)$ for even $v$
and we can iterate until fixation. From an odd record
site the known first letter is one. From the next date
the excess must first rise one further unit to reach
the next crossing. This requires $2j$ fresh letters
with nonpositive prefix excess and total zero, followed
by a one. The $2j$ letters form exactly $\mathrm{rev}(r)$
for a word of (6). The final one is the parity at the
next site and is excluded from the intervening word.
Thus its probability is $2^{-2j-1}$ and the next trial
again starts with a known one and fresh subsequent bits.
All site updates modulo $3^q$ use only these words and
the current residue.

For independent trials the duration $L=2j+1$ is the
first passage time of a fair walk to one. Reflection
gives $\Pr(L>t)\ll(1+t)^{-1/2}$, hence
$\mathbb E\min(L,q)\ll\sqrt q$. If the sum of $m$
durations exceeds $q$, the sum of their truncations
at $q$ is at least $q$. The failure probability is
$O(m/\sqrt q)=o(1)$ by Markov's inequality. Otherwise
the retained bits determine the entire list, including
the odd parity of the last site. This proves the joint
comparison, allowing the cemetery outcome.

When $m\to\infty$ the sum of the independent durations
has the law of the first hit of $m$ by a fair walk.
By reflection and the binomial central limit theorem
the probability it is at most $s m^2$ tends to
$2\Pr(Z\ge1/\sqrt s)$ for $s>0$. This gives the law
of $1/Z^2$ after division by $m^2$. On success with
total duration $t\le q$, the actual path has every
site at least $2^{aB-q}$. Its intervening words have
total excess $m$, so the affine product gives
$$
        \log u_m-\log u_0=-\gamma t+\theta m/2+O(q2^{q-aB}).
$$
The exceptional probability tends to zero. Dividing
by $m^2$ proves (7).
