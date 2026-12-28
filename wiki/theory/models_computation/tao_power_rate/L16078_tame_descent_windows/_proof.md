---
name: theory/models_computation/tao_power_rate/L16078_tame_descent_windows/_proof
desc: |
  Transfer checks on finitely many pieces to a product
  with finitely many coordinates excluded at each prime.
  Use rational cycles for strict descent and a growing
  path with distinct coordinates for proper weak descent.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16078_tame_descent_windows/_proof

***

Use the notation and hypotheses of
[[theory/models_computation/tao_power_rate/L16078_tame_descent_windows/_index|L16078]].
The map $T$ is definable. The parity test at two
selects one of two products of affine graphs, and the
chosen branches preserve the valuation rings. Each
individual piece is definable, even if the collection
of pieces has no uniform definition.

## 1. Transfer of tests at a single point

A definable set is a finite union of products, with
one definable factor per sort, grouping all variables
of that sort. Atomic formulas involve just one sort.
Finite unions of products are closed under intersection
and complement, and existential quantification projects
each product by changing just one factor. This proves
the assertion by induction on formulas.

Suppose a definable $Y\subseteq\Omega$ contains every
sufficiently large diagonal integer. Then it contains
$$
       \Omega(K,F)=\{\xi:\xi_\infty>K,\
                           \xi_p\notin F_p\ (p\in P)\}        \tag{2}
$$
for some real $K$ and finite $F_p\subset\mathbb Z_p$.
Indeed split its complement into the indicated products.
A real factor either misses a final ray or contains
one. In the second case some other factor must be
finite. Otherwise every other factor contains a ball
and the Chinese remainder theorem gives arbitrarily
large integers in the product. Take $K$ large enough
for all the rays and exclude one such finite factor
per product of the second kind.

Suppose (1) of the card holds. Fix any finite set
of pieces and let $U_0$ be their union. Take as $Y$
the points satisfying the following test. If $\xi$
belongs to a selected piece $U_i$ and all the next
$h_i$ sites stay in $U_0$, then some $1\le k\le h_i$
has $R(\xi,T^k\xi)$. This is a finite definable test
by splitting according to the endpoint piece. It
holds at every integer $n\ge n_0$, including when
the antecedent fails. Hence it holds throughout some
set (2).

We will construct the following orbits, with a fixed
finite set of pieces for each construction.

- For the strict case, periodic orbits entirely in
  $U_0\cap\Omega(K,F)$ for every $K,F$.
- For the weak case, a path eventually in $U_0$ whose
  real coordinate tends to infinity and whose coordinate
  at each prime takes distinct values at distinct times.

In the first case the test gives a successor on the
orbit at every site. Iterating gives a repeated site
and by transitivity a self-comparison. This contradicts
irreflexivity.

## 2. Why a growing path suffices in the weak case

The second path eventually remains in
$U_0\cap\Omega(K,F)$ for any $K,F$. Following the test
from a late enough site gives a sequence $\eta_j$ at
strictly increasing times with $R(\eta_i,\eta_j)$
for every $i<j$, by transitivity.

The restriction of $R$ to $U_0^2$ is a finite union
of products $H=H_\infty\times\prod_p H_p$, with
two variables per sort. For each $i$ some product
contains $(\eta_i,\eta_j)$ for infinitely many
$j>i$. Fix one product chosen for infinitely many
$i$. At each such $i$, the fibre of $H_\infty$
over the real coordinate of $\eta_i$ is unbounded
above and hence contains a final ray. The fibre of
each $H_p$ over its corresponding coordinate is
infinite and hence contains a ball.

The sets of first coordinates having these fibre
properties are themselves definable. For the real
factor quantify the ray threshold. For a ball use
$z+r\mathbb Z_p$ with $z,r\in\mathbb Z_p$ and
$r\ne0$, quantifying $z,r$. The real set is again
unbounded above and the other sets are again infinite.
Thus they contain a ray and balls respectively. The
Chinese remainder theorem puts some integer $n\ge n_0$
in this product of first-coordinate sets. Its fibre
in $H$ then contains a ray times balls, hence infinitely
many diagonal integers $m\ge n_0$. This contradicts
the finiteness requirement on $R(n,m)$. We have used
transfer only for a unary test.

## 3. Word formulas

For a word $w$ of length $N$ with $J=J(w)$ ones at
positions $q_0<\cdots<q_{J-1}$ numbered from zero,
let $g_w$ apply the branches in chronological order.
By composition
$$
       g_w(x)=\frac{3^Jx+C(w)}{2^N},\qquad
       C(w)=\sum_{i=0}^{J-1}3^{J-1-i}2^{q_i}.
$$
The initial $N$ parities specify a single residue
modulo $2^N$ and conversely. Indeed from a prescribed
prefix the two possible lifts of its residue to
one more bit give next values differing by the odd
integer $3^J$. They therefore prescribe opposite
next parities. Nested residues give a unique point
in $\mathbb Z_2$ for any infinite parity string.

For $J\ge1$ the periodic string $www\cdots$ gives
the fixed point
$$
      X(w)=\frac{C(w)}{2^N-3^J},\qquad
      \theta(w)=N\ln2-J\ln3 ,
$$
since the shifted string after $N$ steps is unchanged.
The denominator is prime to six. Rotations of the
string describe the succeeding sites. When $\theta(w)>0$
all these rational sites satisfy
$$
              X(\text{rotation of }w)
                  \ge\frac{1}{3(\exp(\theta(w))-1)}            \tag{3}
$$
because the term for the first one is at least
$3^{J-1}$. If the denominator is prime to $P$,
these rationals also define a diagonal periodic
orbit in $\Omega$.

## 4. Choosing two recurring blocks

Prepend $2|r_0|+1$ zeros to the forcing word $r_0$
to obtain $r$. Write $l=|r|$, $k=J(r)$, so
$l\ge3k+1$ and $g_r(x)=cx+e$ with $0<c<1$, $e\ge0$.
Let $M$ be the least common multiple of $p-1$ for
$p\ge5$ in $P$, or one for the empty list. Choose
$1\le z\le M$ with $z\equiv1-l+2k\bmod M$.
For sufficiently large $m\equiv-k\bmod M$ set
$$
              u_m=r(10)^m0^z,\qquad v_m=r(110)^m .
$$
Then $\theta(u_m)>0>\theta(v_m)$, since the two
repeated words contribute $\ln(4/3)$ and $\ln(8/9)$.
The length and number of ones of $u_m$ are respectively
one and zero modulo $M$.

The reduced denominators of both fixed points tend
to infinity. In fact $g_{10}$ has fixed point one
and slope $3/4$, while $g_{110}$ has fixed point
$-5$ and slope $9/8$. Their equations are
$$
 \begin{aligned}
   x&=2^{-z}\bigl(1+(3/4)^m(cx+e-1)\bigr) &&(x=X(u_m)),\\
   (8/9)^m(y+5)&=cy+e+5 &&(y=X(v_m)).
 \end{aligned}
$$
Solving gives limits $2^{-z}$ and $-(e+5)/c$.
The first cannot be attained by an odd-denominator
point. The second would force $y=-5$ and $e=5(c-1)<0$.
Convergence to an unattained finite limit excludes
bounded denominators on any subsequence.

Choose one $m$ large enough that, writing $u=u_m$,
$v=v_m$, neither $X=X(u)$ nor $X=X(v)$ satisfies
either of the following conditions.

- $X=T^j(\alpha)$ in $\mathbb Z_2$ for some $\alpha\in A$
  and $j\ge0$. Each such orbit contains only finitely
  many periodic points. After the first periodic point
  it stays on that cycle.
- $g_s(X)=\gamma$ in $\mathbb Z_3$ for some $\gamma\in B$
  and finite word $s$, possibly empty. For $X=a/q$
  in lowest terms the numerator of $g_s(X)$ over
  $2^{|s|}q$ is prime to $q$ since $3\nmid q$.
  Thus the odd part of the reduced denominator remains
  exactly $q$. Irrational $\gamma$ never occur and
  the rational ones allow only finitely many such $q$.

This is possible by the denominator limits. In any
infinite concatenation of $u,v$, every tail sees a
complete copy of $r$ within $|u|+|v|$ letters. The
remaining part of the current block has length at
most $\max(|u|,|v|)$ and the next block begins with
$r$. Thus the initial codeword at each site has
bounded length.

For the regular codes mentioned on the card, a
forcing word exists. Use a complete deterministic
automaton on the reachable states for the language
of words having a code prefix. Take a single
absorbing accepting state, since all continuations
of an accepted word are accepted. From each state
acceptance is reachable by the extension hypothesis.
Process each state in turn, appending letters that
take its current image to acceptance. Earlier images
stay accepted. The resulting word works after any
prefix.

## 5. Valuation bounds from long runs

Here are two tests for a sequence of sites on the
paths used below. Write $Y$ for $u$ or $v$, and $s$
for a fixed finite word.

- If the future at each site starts with $sY^j$ where
  $j\to\infty$, then after $|s|$ steps its binary
  coordinate agrees with $X(Y)$ modulo $2^{j|Y|}$.
  The original binary coordinates therefore cannot
  converge to an $\alpha\in A$. Otherwise continuity
  of the shortcut map on $\mathbb Z_2$ would give
  $T^{|s|}(\alpha)=X(Y)$.
- If the past ends with $Y^j s$ where $j\to\infty$,
  let $x$ be the ternary coordinate before this
  segment. Then $g_Y^j(x)-X(Y)$ is divisible by
  $3^{jJ(Y)}$ in $\mathbb Z_3$, by the slope formula.
  Applying $g_s$ preserves divisibility. Thus the
  site tends at three to $g_s(X(Y))$, outside $B$.

Consequently if every sequence of sites going out
along a construction has a subsequence of the first
kind and one of the second kind, all the specified
valuation depths are eventually bounded and finite.
Otherwise take sites approaching one fixed centre,
allowing equality, and apply the corresponding test.
The two subsequences need not be the same. Together
with the code length bound this confines all late
sites to a fixed finite set of pieces, even after
the finite cuts.

## 6. Periodic orbits

Take $w=u^a v^b$ with $a,b\to\infty$,
$a\equiv1$, $b\equiv0\bmod M$, and
$\theta(w)\to0$ from above. To justify the choice
put $\lambda=\theta(u)/|\theta(v)|$. This number
is irrational. A rational ratio would give a
nontrivial positive integer combination of the
two $\theta$ values equal to zero, impossible by
unique factorization. For $a=1+Mi$, choose
$b=M\lfloor i\lambda+\lambda/M\rfloor$. The
fractional parts of $i\lambda+\lambda/M$ approach
zero from above along some sequence $i\to\infty$.
Indeed the pigeonhole principle gives a positive
multiple of $\lambda$ at distance arbitrarily
small and nonzero from an integer. Successive steps
of that size in either direction, up to one turn,
hit every interval longer than the step, starting
from any tail. Thus $a\lambda-b\to0$ from above.

For each $p\in P$ above three, the length $N$ and
odd count $J$ of $w$ are one and zero modulo $p-1$.
Thus $2^N-3^J\equiv1\bmod p$ by Fermat's theorem.
The orbit of $X(w)$ lies on the diagonal in $\Omega$,
and its minimum tends to infinity by (3).

Take arbitrary sites on these successive orbits.
Starting anywhere in a run, pass to a subsequence
fixing its block type and position inside a block.
After that partial block, either unboundedly many
whole blocks of that type remain, in which case
take a subsequence with that number tending to
infinity, or fix their bounded number and reach
the next long run. This gives the future test of
§5. Going backwards gives the past test by the
same argument, since both run lengths tend to
infinity. All sufficiently late orbits therefore
use only a fixed finite collection of pieces.
For any $K,F$ the growing minimum excludes $K$
and all rational members of the finite $F_p$,
while irrational ones cannot equal a diagonal
rational. This proves the strict case of §1.

## 7. A growing path

Choose $j_0\ge1$ with $j_0|\theta(v)|>\theta(u)$.
Use the parity string
$$
               v^{j_0}u\ v^{j_0+1}u\ v^{j_0+2}u\cdots
$$
to specify the binary coordinate. Start the real
coordinate at one. Choose any irrational element
of $\mathbb Z_p$ for each odd $p\in P$, possible
since digit strings are uncountable.

Each round $v^j u$ multiplies the positive real
coordinate by at least
$\exp(j_0|\theta(v)|-\theta(u))>1$ by the slopes
and nonnegative offsets. At the intervening whole
$v$ boundaries it never falls below its value at
the round start. Within any block it loses at most
a factor $2^{|u|+|v|}$ since each step retains at
least half the value. Hence it tends to infinity.

The binary string is not eventually periodic. Put
$\rho=J(v)/|v|$. The frequency of ones at the
ends of successive rounds tends to $\rho$ since
the number of copies of $v$ grows quadratically
and the number of copies of $u$ grows linearly.
Yet the deficit from $\rho$ times length grows
by $\rho|u|-J(u)>0$ each round, using the
opposite signs of the two $\theta$ values.
An eventually periodic string would have bounded
discrepancy from its limiting frequency. Thus no
two binary coordinates agree, since agreement
would repeat a tail. At every odd prime the
affine functions at different times have distinct
rational slopes $3^J/2^N$. Equality of their
values would require a rational initial point.

Finally, for any sequence of dates tending to
infinity, the future and past tests of §5 apply
after passing to subsequences. The runs of $v$
on either side of each single $u$ grow without
bound. From a site inside a $v$ run, in either
direction one can take arbitrarily many whole
copies along a subsequence, or fix the bounded
distance to a single $u$ and pass it to reach
the adjacent long run. Sites inside $u$ have
only bounded distance to those runs. Thus a
finite collection of pieces contains the tail
of the path. This is the second construction
needed in §1 and finishes the proof.
