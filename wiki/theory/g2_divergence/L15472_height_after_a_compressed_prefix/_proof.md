---
name: theory/g2_divergence/L15472_height_after_a_compressed_prefix/_proof
desc: |
  Extend a basis of monomial multiples by the repeated block
  contributions in order of local size. The change of basis
  at two uses the numerator after removing fixed odd primes.
  A change at an odd prime works in the other direction.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15472_height_after_a_compressed_prefix/_proof

***

For [[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index|L15472]]
assume the finite-place rational Subspace Theorem. Write
$\log=\log_2$, $\theta=\log 3$, and
$S=\{\infty,2\}\cup\mathcal P$. Use $|p|_p=p^{-1}$, with the
ordinary absolute value at infinity, and put
$$
                 L(z)=\sum_{v\in S}\log|z|_v\quad(z\ne0).
$$
For a nonzero integer this is the log of its absolute part
outside $S$. It vanishes on every product of integer powers
of two and three.

## 1. Reading a partition

Write $X_i=T^i(x/q)=x_i/q$ with $x_i$ integral. Keep the original
denominator here, even after cancellation. The parity of $x_i$
is the departure bit at time $i$. The next numerator is $x_i/2$
at a zero and $(3x_i+q)/2$ at a one. In particular
$$
                 |x_{i+1}|+q\le (3/2)(|x_i|+q).
$$
All these integers have $O(n)$ bits.

Let $J_i$ count the ones before $i$, and put $D_i=2^i3^{-J_i}$.
For a word $W$ of length $m$ with $k$ ones, set
$$
 N(W)=\sum_{0\le j<m,\,W_j=1} 2^j3^{\#\{u>j:W_u=1\}},
 \qquad c_W=3^{-k}N(W).
$$
Iterating across this piece starting at $i$ gives
$$
 D_{i+m}x_{i+m}=D_i x_i+D_i q c_W .
$$
The integer $N(W)$ lies between zero and
$\sum_{j<m}2^j3^{m-1-j}=3^m-2^m$. When positive, its valuation
at two is the first position of a one, numbered from zero.
Thus for $c_W\ne0$,
$$
 L(qc_W)\le\log q_*+\theta m,\qquad
             v_2(D_i q c_W)\le i+m-1.                      \tag{1}
$$
Here $q_*$ removes all prime powers in $\mathcal P$.

Given a partition as in (C), a cut through a piece can be copied
at that offset in all occurrences of the same word. Two such
cuts, specified in the original partition, at most triple the
number of pieces and cannot increase the total distinct length.
We may then discard any outside pieces. For a prefix ending at
$t$ the surviving pieces give
$$
       F=D_t x_t=x+\sum_{i<t}D_i q c_{W_i},                 \tag{2}
$$
where $i$ runs over their starts. Omit zero terms in sums used
for bases.

## 2. Products over bases

We give the details for both uses of (2). Work along a proposed
counterexample sequence. Fix the partition tolerance $\varepsilon$
before passing to subsequences. Its bound on the piece count is
then fixed. Pass to a subsequence fixing the count, coincidences
of piece words, vanishing terms, and any designated cut indices
in the list of pieces.

Form all monomials $M$ in the multipliers $D_i$ of the piece
starts and $D_t$, allowing positive and negative integer powers.
Include the constant monomial. Consider all the sequences
$$
               M,\quad Mx,\quad MF,\quad M q c_W,\quad M x_t .
$$
After diagonal subselection every fixed rational linear combination
is eventually zero or eventually nonzero. Indeed, enumerate these
combinations, successively restrict to an infinite set of zeros
when possible, and then take a diagonal subsequence. Use their
rational span modulo eventual equality. Every independent list in
this space remains independent on further subsequences.

Take a fixed finite-dimensional subspace and at each $v\in S$ any
fixed rational basis $\mathcal B_v$ of it. Then
$$
              \sum_{v\in S}\sum_{Z\in\mathcal B_v}\log|Z|_v
                            \ge -o(n).                       \tag{3}
$$
For a proof, take one basis of size $s$ as coordinates. Every
other basis gives $s$ independent rational forms in them.
The coordinates have logarithmic heights $O(n)$ and their common
denominator has bounded part outside $S$, since only fixed
rational coefficients can introduce other primes. Clearing it
increases the sum by at most a constant. For dimension one,
integrality after clearing gives (3).

In higher dimension, divide the resulting integer vector by its
positive gcd. This can only decrease the sum since the gcd has
nonnegative $L$. For a primitive vector $z$, the projective height
is $\|z\|_\infty\le 2^{O(n)}$ and every finite coordinate sup norm
is one. Thus, for any fixed $\eta>0$,
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|the Subspace Theorem (1.1)]]
puts the $z$ with
$$
              \prod_{v\in S}\prod_{j=1}^s |L_{v,j}(z)|_v
                           \le\|z\|_\infty^{-\eta}
$$
in finitely many proper rational subspaces. Here $L_{v,j}$ are
the forms just described. If (3) failed by a fixed multiple of
$n$ along a subsequence, some $\eta>0$ would work throughout
its tail. A fixed rational relation would recur infinitely often,
contrary to the choice of coordinates.

For independent monomials $M_1,\ldots,M_d$ and a fixed nonzero
rational coefficient vector $\alpha$, at each $v\in S$ we have
$$
 \left|\sum_j\alpha_j M_j\right|_v
          \ge 2^{-o(n)}\max_{\alpha_j\ne0}|M_j|_v.            \tag{4}
$$
Use the monomial basis everywhere except at $v$, where any one
participating monomial is replaced by the combination. Apply (3)
and cancel the monomial products, each of which is one.

Let $d_J$ be the dimension spanned by monomials with all exponents
in $[-J,J]$. This is positive and grows at most polynomially in
$J$ because the number of multipliers is fixed. Choose a fixed
$J$ with $d'=d_{J+1}\le2d_J$, else growth would be exponential.
Take a basis $M_1,\ldots,M_d$ of monomials in the smaller box,
$d=d_J$. Each $M_j D_i$ and $M_j D_t$ lies in the larger box.
For any fixed generator $G$ among $q c_W$ and $x_t$, at most
$d'$ of its larger-box multiples can belong to an independent
list. This counts equal pieces together.

## 3. An endpoint after the numerator bound

For $x=0$ the entire trajectory is zero. Otherwise write
$c=\log(x_*)=\log |x|-\sum_{p\in\mathcal P}v_p(x)\log p$,
where $x_*$ retains the factor at two. Fix $\delta>0$.
If the conclusion on heights fails uniformly, choose a sequence
of times $c+\delta n\le t\le n$ at which the reduced height is
at least a fixed positive multiple of $n$. The reduced denominator
of $X_t$ divides $q$. Its factor outside $\mathcal P$ has $o(n)$
bits. The remaining denominator bits are the sum over
$p\in\mathcal P$ of $\log\max(1,|X_t|_p)$, and the reduced
height is the log denominator plus $\log(1+|X_t|)$. Hence on
a subsequence
$$
               |X_t|_v\ge 2^{\gamma n}
$$
for some fixed $\gamma>0$ and $v\in S$ other than two.

Take $0<\lambda<\min(\delta/2,\gamma/(4\theta))$ and
$0<\varepsilon<\lambda/(4\theta)$. Cut at $t$ and
$a=t-\lfloor\lambda n\rfloor$. In (2) call the terms with
$i\ge a$ late and all others, including $x$, early. For a late
term we have
$$
 \left|\frac{D_i q c_{W_i}}F\right|_v
     =\frac{|D_i/D_t|_v\,|c_{W_i}|_v}{|X_t|_v}
     \le 2^{2\theta(t-i)-\gamma n}\le 2^{-\gamma n/2}.
                                                               \tag{5}
$$
Indeed $D_i/D_t=3^{J_t-J_i}/2^{t-i}$ and both numerator and
denominator of $c_{W_i}$ are at most $3^{t-i}$.

Apply §2. The $M_j F$ are independent since $F$ is nonzero.
Extend them to a basis of their span with all larger-box
multiples of the nonzero $q c_W$. Process these additional
columns in order of increasing absolute value at $v$, retaining
a column when it increases the span. Fix this finite order and
that of the $|M_j F|_v$ on a further subsequence. In the basis
expansion of any additional column, the retained columns used
are no larger at $v$ than the column itself. This follows from
the span at the time of processing.

Let $E$ be the early sum. Then the $M_j E$ can replace the
$M_j F$ simultaneously in the basis. Indeed each term in
$M_j(F-E)$ is an additional column of size at most
$2^{-\gamma n/2}|M_j F|_v$ by (5). Subtract its retained-column
part. The remaining combination of the $M_k F$ has size bounded
by a constant times the same quantity, because the expansions
use fixed coefficients. After division by $F$, (4) shows that
only $M_k$ strictly smaller than $M_j$ at $v$ can occur.
Thus modulo the retained columns the replacement is triangular
with diagonal one.

Expand the determinant of this latter basis multilinearly in
the $M_j E$. A nonzero term gives a basis with the retained
columns and a choice $M_j G_j$ of one early summand for each $j$.
Use it at every place except two. At two restore the $M_j F$
and leave the retained columns unchanged.

For $G_j=x$ the total contribution to (3), after canceling
the monomial, is
$$
        \sum_{w\in S,\,w\ne2}\log|x|_w+\log|F|_2
                        \le c-t\le-\delta n.
$$
Here $v_2(F)\ge t$ by integrality of $x_t$. For $G_j=D_i q c_{W_i}$
the switch at two saves at least $t-a$ by (1) since the
piece ends by $a$. Before switching, all intercept columns,
both retained and selected, contribute at most
$$
      d'\sum_{\text{distinct } W}\big(\log q_*+\theta|W|\big)
                   \le 2d\theta\varepsilon n+o(n).
$$
Indeed each is a larger-box multiple and these columns occur
together in a basis. The sum in (3) is therefore at most
$-d\lfloor\lambda n\rfloor+2d\theta\varepsilon n+o(n)$,
a contradiction. This proves the uniform height assertion.

## 4. Odd factors of the starting numerator

Suppose $h(X_t)=o(n)$ for some $0\le t\le n$ along the sequence.
Work where $x\ne0$ and fix any odd prime $p$. Include $p$ in
$\mathcal P$, which only decreases $q_*$. Restrict to indices
where $p$ divides $x$, so $p$ does not divide $q$. Write (2) as
$$
              x=D_t q X_t-\sum_{i<t}D_i q c_{W_i}.
$$
Cut at $t$ using any fixed tolerance $\varepsilon>0$. Apply §2,
this time extending the $M_j x$ to a basis using larger-box
multiples of $q c_W$ and $q X_t=x_t$. Omit zero terms, including
the endpoint term if zero. Multilinearity as above selects one
summand times $M_j$ for each $j$ while keeping a basis.
There is no need to order columns here.

For a nonzero endpoint term,
$L(q X_t)\le\log q_*+h(X_t)$, since the reduced denominator
of $X_t$ divides $q$ and the absolute reduced numerator is at
most $2^{h(X_t)}$. Thus by (1) the total log product for this
basis at all places is at most $d'\theta\varepsilon n+o(n)$.
Every selected summand $G_j$ before multiplying by $M_j$ satisfies
$$
                v_p(G_j)\log p\le\theta\varepsilon n+o(n).
$$
In fact $v_p(D_i)\le0$ even at $p=3$, $q$ is a unit at $p$,
and the numerator bounds for $X_t$ and for $c_W$ apply.

Restore the $M_j x$ at $p$ only. Inequality (3) therefore gives
$$
       d\,v_p(x)\log p\le (d+d')\theta\varepsilon n+o(n).
$$
Divide by $dn$ and take the upper limit. Since $d'\le2d$ and
$\varepsilon$ was arbitrary, $v_p(x)=o(n)$.

## 5. Repeated inputs

Suppose $c\le bn+o(n)$ for fixed $b<1$. For each sufficiently
small fixed $\delta>0$, take the interval of departures
$$
      [\lceil c+\delta n\rceil,\lfloor c+2\delta n\rfloor).
$$
Its input heights are uniformly $o(n)$ by §3. Restrict a
partition for $\varepsilon=\delta/4$ to this interval. Set aside
the first occurrence there of each distinct piece. At least
$\delta n/2$ letters remain for large $n$, spread among at most
$3K(\varepsilon)$ pieces. Thus two pieces agree over a length
$m\ge\delta n/(6K(\varepsilon))$.

If two reduced starts $A/B$ and $C/D$ have the same $m$ bits,
then $2^m\mid AD-BC$. Indeed the difference of their outputs
is $3^k(AD-BC)/(2^m BD)$ with odd denominator after reduction.
Here $|AD-BC|\le2^{o(n)}$, so the two states coincide.
The true cycle entry is no later than the first occurrence
and the least period divides the difference of the two dates.
Sending $\delta$ to zero gives entry by $c+o(n)$ and least
period $o(n)$. If $n$ distinct inputs had $c<n$ by a fixed
fraction infinitely often, this argument on that subsequence
would contradict distinctness.
