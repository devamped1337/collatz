---
name: theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/_proof
desc: |
  Use the first loss of integrality after reducing local terms.
  Use the leading integral coefficients for signed sums.
  Tilt the word law to bound errors relative to growth events.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:01:37Z
---

# theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/_proof

***

The [claim](_index.md) uses the word estimate and its
interpolation argument from [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]]. We first work with the
independent letters. We then count lifts in the indicated
integer interval. All logs without a subscript are binary.

## A cut with small integral coefficients

Take $b=\max(p,1-p)$ and let $J_i$ count the ones among
the first $i$ letters. The fixed-arity conclusion follows
from [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]] after decreasing $k$. Consider the prescribed
list, with $k>0$ to be chosen.

Write $s=\lceil\delta N\rceil$, $a=\lfloor\delta N/2\rfloor$.
Drop the event that there are fewer than $r$ ones before $a$.
Drop also the event that some contiguous interval $[i,t)$ has
$$
       \theta(J_t-J_i)-(t-i)<-\gamma N ,
$$
for a small fixed $\gamma>0$. Both exclusions cost
$O(\exp(-c_\gamma N))$ by the elementary binomial tail in [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]]
and a union over intervals. This cost is paid once. All bounds
that follow at a specified cut will be used on the original
unconditioned law, or conditional only on fixed earlier or later
bits, without imposing this good event.

First reduce the monomials. With $w=\lfloor k N\rfloor$, replace
all variables in each nonconstant monomial by affine functions
from that monomial's earliest date $i$. Multiply the full
expression by $2^{Dw}$. This gives
$$
                        \sum_{i=s}^N P_i(x_i)
$$
with $P_i$ integer polynomials of degree at most $D$, and
$\sum_i\|P_i\|\le 2^{k N}(2\cdot3^w)^D$. Add any original
constant, after scaling, at $s$. The important direction of
dependence is that each $P_i$ uses only bits at dates at least
$i$. Multiplication by $2^{Dw}$ is harmless modulo $3^r$.

At date $t$ write $G_{i,t}(Z)$ for the rational affine inverse
from site $t$ to site $i$ on the given branch. Its slope is
$2^{t-i}3^{J_i-J_t}$. The absolute value of its constant term is
at most $\frac13\sum_{j=i}^{t-1}2^{j-i}3^{J_i-J_j}$ by the
affine formula. On the retained profile its norm is at most
$(N+1)2^{\gamma N}$. Put
$$
               Q_t(Z)=\sum_{i=s}^t P_i(G_{i,t}(Z)).
$$
Each $Q_t$ has coefficients in $\mathbb Z[1/3]$, degree at most
$D$ and norm at most
$$
        B=2^{k N}(2\cdot3^w)^D(N+1)^D2^{D\gamma N}.
$$
Start with $Q_s=P_s$. At a step with parity $e_t$ one passes to
$$
     Q_{t+1}(Z)=Q_t((2Z-e_t)/3^{e_t})+P_{t+1}(Z).
$$
If this first ceases to be integral in its coefficients, take
$t$ immediately before that update. Thus $Q_t$ is integral and
$e_t=1$. Otherwise take $t=N$, again with $Q_t$ integral. This
choice is used only to supply a witness and need not be a
stopping time.

At the first kind of witness fix the suffix at dates
$t,\ldots,N-1$ and a possible integral polynomial $Q=Q_t$ of
norm at most $B$. Let $F_{t,i}$ be the forward branch from $t$
to $i$. The polynomial governing the original congruence, after
scaling, is
$$
          R(Z)=Q(Z)+\sum_{i>t}P_i(F_{t,i}(Z)).
$$
It has coefficients integral at three and at least one has
valuation below $D$. Otherwise $R((2Z-1)/3)$ is integral at
three, and subtracting the suffix terms, which become
$P_i(F_{t+1,i}(Z))$, shows $Q((2Z-1)/3)$ is integral at three.
Its coefficients are in $\mathbb Z[1/3]$, so this contradicts
the chosen failure. At $t=N$ use $R=Q$. If this polynomial is
zero the original relation is forced since the final affine map
has nonzero slope. Otherwise some coefficient has valuation at
most $\log_3 B$.

Take $L=\lfloor r/(2D)\rfloor$. For small enough $k,\gamma$ and
large enough $N$, both $D$ and $\log_3 B$ are below $r-D(L-1)$.
In counting possible witnesses keep only $R$ with some
coefficient below this valuation threshold. This restriction
depends only on $Q$, the fixed test and the suffix at $t$.
Clear any dyadic denominator of $R$. By the interpolation
argument in [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]], the site $x_t$ must lie in at most $D$
classes modulo $3^L$. Fix the prefix of length $t-L$ and the
suffix starting at $t$. Since $t-L\ge a$, the prefix with at
least $r$ ones before $a$ fixes the ternary input of the fresh
block. Thus for each specified $t,Q$ and original polynomial
this necessary event has probability at most $D\pi_L$, using (2)
of the proof of [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]]. This estimate discards any requirement
that the cut really was a witness, or that earlier terms really
gave $Q$.

There are at most $(2B+1)^{D+1}$ choices for $Q$. The full cost
in addition to the two exclusions is at most
$$
         2^{k N}(N+1)(2B+1)^{D+1}D(L+1)b^L.
$$
Here $L/N\to p\delta/(8D)>0$ and $N^{-1}\log_2 B\le(1+\theta
D)k+D\gamma+o(1)$. Choose positive $k,\gamma$ small enough and
the bound decays exponentially. This proves the assertion.

## Signed sums

Apply the list estimate, initially with constant $k_0$, to
the tests
$$
                  \sum_i c_i x_i^h-v,\quad
         c_i\in\{-1,0,1\},\quad 1\le h\le D,\quad |v|\le2^{kN}
$$
for integral $v$ and between one and $kN$ active terms.
For $k<1/2$ the list size is at most
$2^{(H_2(k)+2k+o(1))N}$ by the binomial count,
where $H_2$ is binary entropy. For example each set of
at most $kN$ active dates has probability at least
$2^{-NH_2(k)}$ as a subset of $N$ dates sampled with
inclusion probability $k$. The sign choices cost at most
$kN$ bits. Take $k$ small enough for the enlarged list,
including the original arbitrary list of size at most
$2^{kN}$, and its norms to fit the initial bounds.

The coefficient of $Z^h$ after the prefix substitutions is
$$
                        \sum_i c_i 3^{hJ_i}2^{-hi}.
$$
Only the latest active date attains its minimum valuation
at two. The coefficient is therefore nonzero. This rules
out every listed congruence, including those represented by
negative $v$. The least absolute residue exceeds $2^{kN}$.

## From random words to surviving integer starts

Write $E_N$ for the bad words in the conclusions so far.
Some $u>0$ gives $\Pr_p(E_N)=O(2^{-uN})$. Choose
$\epsilon>0$ so small that
$$
 p(1+\epsilon)<1,\qquad
 (\theta-1)(1+\epsilon)<1.
$$
There will be one more smallness condition below.
For each $n\le N\le(1+\epsilon)n$ each $N$-letter word
has at most one lift in the indicated interval, by the
parity bijection. Every one of the growth tests implies
$x_N\ge2^{dN}x$. By (1) in the proof of [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]],
$$
                   x_N\le 3^{J_N}2^{-N}x+(3/2)^N.
$$
The correction is $o(x)$ uniformly. Hence $J_N\ge pN-1$
for large $n$, and every retained word has weight at least
$$
                 \frac{1-p}p\,2^{-NH_2(p)}
$$
since $p>1/2$. At most $O(2^{N(H_2(p)-u)})$ bad starts
are retained.

For the denominator put $j=\lceil pN\rceil$ and take
$n$-letter words with $j$ ones. At least
$\binom nj/n$ have $J_i\ge ij/n$ for every $1\le i\le n$.
Indeed rotating after a minimum of $J_i-ij/n$ works, and
each image has at most $n$ preimages. Each such word has
exactly one lift in $[2^n,2^{n+1})$. Up to $n$ these
prefixes have $J_i\ge pi$. At every later date $i\le N$
the count is at least $j\ge pN$ regardless of any later
letters. Thus every multiplier is at least $2^{di}$ and
each nonempty prefix has a positive correction. The
strict prefix and terminal tests both hold. For the
suffix test at $N=n$ reverse these words. Every
nonempty suffix then has a large enough count and
a positive correction.

The binomial count is at least
$2^{nH_2(j/n)}/(n+1)$ since the mass at $j$ is maximal
for that bias. By continuity at $N/n=1$, choose
$\epsilon$ still smaller so that for all large $n$
$$
               nH_2(j/n)>N(H_2(p)-u/2).
$$
The exceptional fraction is exponentially small even
after the factor $n(n+1)$. The tests have been considered
separately, so their intersection needs no lower bound.
All conclusions follow after adjusting $c$.
