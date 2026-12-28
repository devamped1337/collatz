---
name: theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_proof
desc: |
  Use the parity profile on a progression and the contraction
  after a selected date. Bound the number of predictions
  from each later site by controlling integer roots in short
  intervals and the common factors of coefficients.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:01:37Z
---

# theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_proof

***

For the [claim](_index.md), work first with the word
profile of a translated progression. This yields a count
for predicting an earlier site from a later one. We then
bound how many possible earlier sites a polynomial
congruence can specify. All estimates are proved here.

For $0\le i\le512m$ use
$L_i=\lfloor bn2^{-i}\rfloor$, with $\ell=L_{512m}$.

## A profile with an adjustable additive error

Fix small $\alpha>0$ with $\nu-\alpha>1/8$. Put $\ell=L_{512m}\gg
n^{3/4}$ and let $\delta>0$ be small. We need, on every segment of
length $g$ ending by a horizon $T$, with odd count $J$,
$$
        |\log_2 R-\nu g|\le\alpha g+\delta \ell,
        \qquad R=2^g3^{-J},\qquad
        C/2^g\ll_{\alpha} 2^{\delta \ell},                       \tag{3}
$$
where $2^g z=3^J y+qC$ is the affine formula from the initial site
$y$ to the terminal site $z$. The final bound follows from the
others, since $C/2^g$ is a sum of half the slopes on suffixes after
odd departures, bounded by a geometric series.

First work on a progression $x=A+Q j$ of length $N_0$, using the
main scale $N$ even when $N_0$ is smaller. Suppose $T=O(n)$ and
$$
             \log_2 N_0-(\nu+\alpha)T\ge\beta n              \tag{4}
$$
for fixed $\beta>0$. Take $\delta \ell<\beta n/4$. Split into
boundedly many blocks of length at most $\lfloor\beta n/4\rfloor$.
Require the first inequality of (3) for every segment internal to
block $r$ with additive tolerance $a_r \ell$. Choose the finitely many
$a_r>0$ increasing so fast that $\sum_{j<r}a_j<c_0 a_r/2$ and
$\sum_j a_j\le\delta$, with $c_0=c_0(\alpha)>0$ specified next.

For uniform parity words on a whole block the failure proportion is
$O(n^2 2^{-c_0 a_r \ell})$. Indeed the odd count in any segment of
length $g\ge1$ has binomial law and the required deviation from
$g/2$ is $(\alpha g+a_r \ell)/\log_2 3$. The usual binomial tail and
$(\alpha g+a_r \ell)^2/g\ge4\alpha a_r \ell$ give the estimate. For
example the binomial tail $2\exp(-2t^2/g)$ follows from the moment
bound $\cosh(u/2)^g\le\exp(g u^2/8)$ and optimization.

At the beginning $i$ of the block, successful earlier blocks give
(3) up to $i$ with $d_r=\sum_{j<r}a_j$ in place of $\delta$, by
summation over pieces. Fix the prefix count $J_i$ and
$R_i=2^i3^{-J_i}$. All current sites occupy one class modulo $Q$,
since $2^i x_i\equiv 3^{J_i} A\pmod Q$. They lie on $O(N_0/R_i)$
consecutive terms in this class, by
$$
              x_i=3^{J_i} A/2^i+Q j/R_i+q C_i/2^i .
$$
Here $N_0/R_i\ge 2^{\beta n-\delta \ell}$ absorbs the error and
permits padding to whole parity periods at bounded cost. Each site
admits $O(R_i2^{d_r \ell})$ original indices by the same formula and
$R_i\ge 2^{-d_r \ell}$. The step $Q$ is odd, so every binary word
occurs once per period, since adding $2^i$ to an input preserves
its first $i$ letters and flips the next parity. Indeed the
numerator slope after $i$ steps is odd. This proves the parity
bijection by induction. Thus first failures at this block, after
summing over prefix counts, number at most $O(n^3 N_0
2^{(d_r-c_0a_r)\ell})$. This proves (3) off $O(N_0\exp(-c \ell))$
indices, uniformly in $A,q$.

For a single progression of length $N$ take
$T=\lceil(1-\kappa/2)n/\nu\rceil$ and small enough $\alpha$ for
(4). For positive starts partition them into progressions by
residue modulo $Q$, each of length $N_0\asymp N/Q\gg
N^{1-\kappa+\lambda}$. Take $T=\lceil
(1-\kappa+\lambda/2)n/\nu\rceil$ and $T'=\lceil
(1-\kappa+\lambda/4)n/\nu\rceil$. Choose $\alpha$ sufficiently
small for (4) and $(\nu-\alpha)T'\ge(1-\kappa+\lambda/8)n$. By (3),
$$
 x_{T'}\le N 2^{-(\nu-\alpha)T'+\delta \ell}
                   +O(Q 2^{\delta \ell})<N^\kappa
$$
for $\delta b<\lambda/16$ and large $N$. Thus $\tau\le T'<16 n$. In
both settings choose $b$ small so the allowed dates have at least
$L_0$ further steps before $T$. In the second setting entry by the
indicated time follows even if some later sites are negative. No
sign or record condition enters (3).

## Prediction from a later site

For a length $L_i=L$ and a fixed date $t$ with $t+L\le T$ let
$y=x_t$ and $z=x_{t+L}$. Prescribe up to $2^{L/32}$ possible
integers $y$ for each $z$, as arbitrary functions of $z$. Fix both
prefix counts at $t,t+L$. There are $O(N_0/R_{t+L})$ choices of $z$
and $O(R_t2^{\delta \ell})$ indices per $y$ by the estimates just
proved, with $\delta$ for $d_r$. On summing the counts the total is
$$
 O\left(n^2 N_0 2^{-(\nu-\alpha)L+2\delta \ell+L/32}\right).
$$
This saves $\exp(-c \ell)$ for small $\delta$. The additional $O(n)$
possible starting dates and $O(m)$ lengths are harmless.

## A direct root bound including common factors

Fix $z,L$ and a block count $J$. Suppose $y_i$ are $R$ distinct
choices satisfying
$$
             2^L z=3^J y_i+q C_i,\qquad 0\le C_i<3^L.
$$
The $C_i$ are distinct. The displayed range follows by starting at
zero for the offset coefficient and appending bits by $C\mapsto3^e
C+e2^i$ after $i$ steps. Thus $C\le3^L-2^L$. Let $M'\mid M$ and let
$f$ be an integral polynomial of degree $d\ge1$ whose joint
coefficient gcd with $M'$ is one. Then
$$
  \prod_{i=1}^R\gcd(M',f(y_i))
       \ \le\ (M')^d\gcd(M',Q)^{d R}
                       \prod_{i<j}|C_i-C_j| .                 \tag{5}
$$

For each $p^e\Vert M'$ use capped valuations $v(u)=\min(e,v_p(u))$,
with $v(0)=e$. Choose $i_*$ maximizing $v(f(y_i))$. If the maximum
is zero the estimate is immediate. Otherwise
$$
       f(Y)=f(y_{i_*})+(Y-y_{i_*})g(Y)
$$
with $g$ integral and primitive at $p$, since the subtracted value
is divisible by $p$. For every remaining index,
$$
 v(f(y_i))\le v(y_i-y_{i_*})+v(g(y_i))
            \le v(Q)+v(C_i-C_{i_*})+v(g(y_i)).
$$
The first inequality follows by subtracting the value of maximal
capped valuation. For the second use
$3^J(y_i-y_{i_*})=-q(C_i-C_{i_*})$. Charge the deleted index at
most $e$ and iterate on the rest with degree reduced by one. The
constant primitive case costs zero. Each pair is charged at most
once and at most $d R$ terms $v(Q)$ occur. Sum the resulting bounds
over $p$ after weighting by $\log p$, replacing each
$\gcd(M',C_i-C_j)$ by $|C_i-C_j|$. This proves (5).

In particular, under the conditions on $a,\gamma$ only
$O_{a,\gamma}(1)$ choices can have $\gcd(M',f(y_i))\ge M^{a d}$.
Otherwise choose a fixed number $R>2/(a-\gamma)$ of them. Taking
binary logs gives
$$
       R(a-\gamma)d\log_2 M
        \le d\log_2 M+\binom R2 L\log_2 3 ,
$$
impossible for $L\le b n$ with $b$ sufficiently small in terms of
$a,\gamma,\rho$. This handles moduli of arbitrary size without
reducing them to a divisor of controlled size.

## Grouping and the coefficient chain

For fixed dates and consecutive gaps put $G(L)=\sum_{g<L}g$. Each
gap contributes at most two to $\sum_iG(L_i)/L_i$, by geometric
growth in reverse order. Thus some $L$ among the $512m+1$ choices
has $G(L)\le L/256$. Group across gaps shorter than $L$. Fix all
internal words, in at most $2^{G(L)}$ ways, and substitute the
affine branches from each group's first site, temporarily keeping
the offset variable $U$. Multiply by $2^{D G(L)}$. The result has
total degree at most $D$ and coefficient sum at most
$$
                     K H(2\cdot3^{G(L)})^D\le N^\zeta .
$$
Indeed, with the common denominator $2^{G(L)}$, each numerator and
the denominator have coefficient sum at most $2\cdot3^{G(L)}$.
Choose $b$ sufficiently small in terms of $\zeta,D$. In the
equality case use any fixed positive $\zeta$. Only the forward
congruence implication is used when clearing denominators.

Set $U=q$. If the result is identically zero in the group
variables, the branch identity follows. Otherwise successively take
the leading coefficient in the first group variable actually
occurring. Write $d_j$ for the eliminated degrees,
$h_j=d_1+\dots+d_j$, $h_0=0$. The chain ends with a nonzero
constant after at most $D$ steps. For total eliminated degree $h$
this final constant is the value at $q$ of a coefficient polynomial
of degree at most $D-h$ and height $\le N^\zeta$. If the original
value is zero, some step has zero value followed by a nonzero
leading coefficient. If initially divisible by $M$, condition (2)
ensures some step $j$ has gcd at least $M^{1-a h_{j-1}}$ followed
by gcd less than $M^{1-a h_j}$. This includes the possibility of a
constant polynomial from the start, in which case the initial bad
value is already impossible.

At the chosen step specialize the later variables at actual sites.
They are determined by $z=x_{t+L}$ from the current group's first
date $t$, since group starts are at least $L$ apart. The internal
words, including the ones before $t$, are enumerated in making the
list. No requirement of agreement with the actual prefix is used to
shorten the list. The specialized polynomial $f_0$ has degree
$d_j$, by the leading coefficient test. In the equality case it has
at most $d_j$ integer roots. In the congruence case let $G$ be the
gcd of $M$ with all coefficients of $f_0$. Then $G<M^{1-a h_j}$.
The integer polynomial $f=f_0/G$ is primitive relative to $M'=M/G$
and the present site has
$$
        \gcd(M',f(y))=\gcd(M,f_0(y))/G>M^{a d_j}.
$$
By (5) only a bounded number of candidates per block count $J$ are
possible. All choices needed to form the list either are prescribed
or depend on $z$ only.

The total list per $z$ for a fixed $L$ has size at most
$$
 O_{D,a,\gamma}\big((L+1)m(1+16 n)^m(1+2H)^K 2^{L/256}\big)
                  \le 2^{L/32}
$$
for large $N$, since $\ell\gg n^{3/4}$, $K=O_D((1+\log n)^D)$ and
$H^K=2^{\ell/2048}$. Apply the prediction bound. A branch identity
implies literal vanishing by evaluation, giving the reverse
direction even at even moduli.

In fact the proof shows that the zero polynomial identity already
holds in the independent group-site variables at each eligible cut,
except on the stated exceptional set.
