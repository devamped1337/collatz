---
name: theory/g0_cycles/L15424_parity_distance_and_block_edits/_proof
desc: |
  Compare two cleared orbit equations across each cut in an
  alignment. A match whose carry is charged to the first basis
  contributes a second independent equation. Count disjoint
  windows on different scales, then compare the cycle minima.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g0_cycles/L15424_parity_distance_and_block_edits/_proof

***

We prove [[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|the parity distance bounds]]
under the hyperplane hypothesis (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]].
Sections 1 to 4 prove (a) and (b). Section 5 gives the
two-trajectory estimate for long errors. The
[dictionary argument](dictionary.md) and
[comparison on two lengths](comparison.md) finish (c).

Use binary logs except for $\ln$. A scale is a dyadic
interval $[2^i,2^{i+1})$ with integer $i\ge0$. Counts of
exceptional scales below are simultaneous over the data,
including the words, at the fixed parameters of each test.
Write $\theta=\log 3<8/5$.

## 1. Two equations on the same clock

Fix an odd positive denominator $b$ during iteration.
The signed numerator $Z$ goes to $Z/2$ on a zero and to
$(3Z+b)/2$ on a one. The height $\log\max(b,|Z|)$ increases
by at most one per step. On a word with $d$ letters and $a$
ones we have
$$
                    2^d Z'=3^a Z+bB,\qquad
                    0\le B\le3^d-2^d.
$$
Indeed appending a letter leaves $B$ unchanged or replaces it
by $3B+2^d$. The bound follows by induction from $B=0$.

In a window with $n\ge1$ matches and $j$ other columns keep
one piece for each nonempty maximal matching stretch and one
for each exception. The same construction will allow $j$
block errors of size at most $M$. In that case advance the
two sides of each error successively, making one piece for
each nonempty side. The original match positions stay the
same.

Use two initial coordinates followed by one coordinate per
piece. Thus the dimension $d$ is at most $2j+3$ for ordinary
edits and $3j+3$ for blocks. For piece $i$ let $t_i$ count
earlier matches, $m_i$ its own matches. For each side
$\alpha\in\{1,2\}$ let $s_{\alpha i}$ count its earlier steps,
$u_{\alpha i}$ its ones **after** this piece, $K_\alpha$ its
total ones, and $Z_{\alpha,s}$ its numerator after $s$
advances. Set $t_1=t_2=0$, $e_\alpha=K_\alpha$ on the
initial coordinates. Put
$$
 M_i=2^{t_i}3^{e_i},\qquad
 c_{\alpha i}=2^{s_{\alpha i}-t_i}3^{u_{\alpha i}-e_i}
                  \quad\text{on an active side}.
$$
Take $c_{\alpha i}=0$ on an inactive side. The witness $v$
has initial entries $v_\alpha=3^{K_\alpha}Z_{\alpha,0}$.
Choose the remaining data by the following rules.

* On a match piece both sides are active. Set
  $e_i=\min_\alpha u_{\alpha i}$ and $v_i=M_i b B_i$
  with its common carry. Keep these coefficients also for
  $B_i=0$.
* On an ordinary exception only a side reading a one is
  active. There is at most one. Use its $u_{\alpha i}$ as
  $e_i$, or zero if there is none. Put $v_i=M_i b$.
* On a one-sided block piece use the advancing side as active,
  $e_i=u_{\alpha i}$ on that side, and $v_i=M_i b B_i$
  with that word's carry.

All coefficients are integers at most $6^{jM}$, using $M=1$
for ordinary edits. Indeed previous unmatched steps and
differences in future odd counts both cost at most $jM$.
Define
$$
 F_\alpha(X)=X_\alpha+\sum_{i\ge3} c_{\alpha i}X_i .
$$
On $v$ the prefix through any complete piece equals
$2^s3^u Z_{\alpha,s}$ for the advances $s$ through that piece
and the remaining ones $u$. This follows by adding
$2^{s_{\alpha i}}3^{u_{\alpha i}}bB_i$ for an active piece
and zero otherwise. In particular $2^n\mid F_\alpha(v)$.

### The rank at a match

Take any rational subspace containing $v$. Append the two
forms $-F_1,-F_2$ to the coordinates at time $n$, viewing
all rows as linear forms on this space. Take coordinate bases
$C,D$ by greedy selection from the start and from the end,
respectively, keeping the given order even for ties of time.
The earliest basis $C$ uses no appended row. The latest
basis $D$ avoids both initial rows since the piece rows and
the two appended forms recover them.

Let $a_i$ be the dimension of the intersection of the spans
on either side of the cut after row $i$. Then
$$
 \sum_{i\in D}t_i-\sum_{i\in C}t_i
      =\sum_{i=1}^{d+1}a_i(t_{i+1}-t_i).                  \tag{2}
$$
Indeed the number of selected rows to the right is the
right rank for $D$ and the full rank minus the left rank
for $C$. Their difference is $a_i$.

Suppose the states at every match differ. At the cut after
a match piece $i$, both prefixes of $F_\alpha$ belong to
the intersection by the appended relations. Before the piece,
their values on $v$, divided by their respective
$c_{\alpha i}$, are
$$
             2^{t_i}3^{e_i+a}Z_{\alpha,s_{\alpha i}},
$$
where $a$ is the number of ones in the piece. They differ.
After the piece both quotients have gained $v_i$, so the
pair of prefix values is independent of
$(c_{1i},c_{2i})$. In particular $v\ne0$.
If $i\in C$ some vector in the space vanishes on every
earlier row and takes value one on row $i$. Its prefix
values are exactly the coefficient pair. Hence $a_i\ge1$,
and $a_i\ge2$ for $i\in C$. Only matches advance time, so
$$
          \sum_D t_i-\sum_C t_i\ge n+m_C,\qquad
          m_C=\sum_{i\in C,\ i\ge3}m_i.                  \tag{3}
$$

## 2. Ordinary edits and reference pieces

Fix an integer $R\ge16$. Consider windows with $n\ge1$
matches and $j$ ordinary edits. Require different departing
states at every match, $2j+3\le R$, and
$$
 H_1+H_2+R\log b\le n/16,\qquad
 H_\alpha=\log\max(1,|Z_{\alpha,0}|).                     \tag{4}
$$
These $n$ occupy $O(R^7\ln(2R))$ scales. Discarding $n<R^{10}$
costs only $O(\ln R)$.

Use [[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(a)]]
with two leading forms $F_\alpha$. Impose $M_i\mid X_i$
and $2^n\mid F_\alpha(X)$ in $\mathbb Z^d$. Give this
lattice the sup norm scaled by $A_i=M_i2^{H_i}$, where
$H_i=\log b+\theta m_i$ for $i\ge3$. The witness has norm
at most one. The coefficient bound is $6^j\le2^{10R}$,
$0\le e_i\le n+j$, and $\sum H_i\le(\theta+1/16)n$.

Let $\lambda_i$ be the successive minima. The scaled
covolume is $2^{2n-\sum H_i}$ since the two odd initial
moduli permit independent residues in the two equations.
The determinant of independent minimum vectors gives
$$
             \sum\log\lambda_i
             \ge2n-\sum H_i-\log(d!)>n/32.
$$
From the last minimum at most one to the first exceeding
$2^{n/(32d)}$, some consecutive pair has log ratio at
least $n/(32d^2)$. Write $k$ for its lower index. Then
$\lambda_k\le2^{n/(32d)}$. The strict gap means the span
$S$ of the first $k$ minimum vectors contains $v$.

Append the two forms of Section 1 to get a graph $S'$.
Let $h'$ be the log maximum of the absolute primitive
integral maximal minors of $S'$, and $H_2(S)$ the Euclidean
norm of the primitive minors of $S$. Expanding at most two
appended rows gives
$$
              h'\le \log H_2(S)+20R+2\log d .
$$
Indeed the original primitive minors remain present and each
new one is a sum of at most $d^2$ terms with coefficients
at most $2^{20R}$ in magnitude.

Evaluate $C,D$ on the first $k$ minimum vectors. The
$D$-minor has binary valuation at least $\sum_D t_i$.
All evaluation minors are the same nonzero integer times
the primitive minors. The primitive $D$-minor can account
for at most $h'$ bits, so the $C$-minor has valuation at
least $\sum_D t_i-h'$. It also contains $3^{\sum_C e_i}$
since $C$ uses only original coordinates. Its absolute
value is at most $k!2^{n/32}\prod_C A_i$. Thus (3) gives
$$
 \begin{aligned}
 h'&\ge n+m_C-\sum_C H_i-n/32-\log(k!)\\
   &\ge (2-\theta-1/16-1/32)n-\log(k!).
 \end{aligned}
$$
Since $n\ge R^{10}$ and $d\le R$, this gives
$\log H_2(S)\ge n/16$. The normalized log gap, capped
at one, is at least $1/(64R^2)$. This proves the scale
bound by (a) of L15422.

### Reference pieces

Now take the hypotheses of the second assertion of part (a)
of the card. Put $H=1+h(x)+B$ and keep the initial reduced
denominator $b$. On a piece $[l,p)$ the difference from its
reference evolves by multiplication by $3^a/2^{p-l}$ for
the common odd count $a$. Hence $2^{p-l}$ divides the nonzero
integer difference at $l$ after cross multiplication, since
both final denominators are odd. Its absolute value is at
most $2^{H+l}$. Thus $p-l\le H+l$. For $H\le t\le L$ the
first piece boundary $b(t)$ at or after $t$ lies in $[t,3t]$.

Take windows from $b(u)$ to $b(32u)$ with $u$ successive
powers of 32, $u\ge128R(R+1)H$, $32u\le L$. Their lengths
$n$ lie in $[29u,96u]$, on distinct scales. Suppose one
contains $j$ complete pieces with $d=1+2j\le R$. Write
$x_t$ for the actual states from the new window start,
$K$ for its total odd count, $o(t)$ for the number before
$t$, and $U(t)=2^t3^{K-o(t)}$. On each rebased piece $[l,p)$
with reference endpoints $z_l,z_p$,
$$
             U(p)x_p-U(l)x_l=U(p)z_p-U(l)z_l.
$$
Take the product $D$ of all $2j$ reduced reference endpoint
denominators. Make a list beginning with $bD U(0)x_0$ and
then the pairs
$$
                    -bD U(l)z_l,\quad bD U(p)z_p .
$$
The sum is $bD2^n x_n$, divisible by $2^n$. Each entry at
time $t$ is an integer multiple of $U(t)$. Every positive
time increment follows a nonzero prefix
$bD U(l)(x_l-z_l)$, so the list itself is nonzero.

Apply [[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(b)]]
with base 2, other prime set $\{3\}$, size constant 2,
and $\eta=1/2$. Indeed $3^{K-o(t)}\le2^{2n}$.
Above the moduli $U(t)$ allow $(R+1)H$ bits per entry
and another $4u$ on the first entry. These bound the factors
$bDz_l,bDz_p,D$ and the initial numerator, since the latter
has log magnitude at most $h(x)+b(u)\le4u$ when nonzero.
The total is at most $R(R+1)H+4u\le n/2$ and the
zero-prefix penalty vanishes. Thus the windows with this
piece count occupy $O(R^7\ln(2R))$ scales.

## 3. Disjoint windows

Let $L$ be the number of matches for the first comparison,
the number of steps for the second. Let $H$ be the leading
factor on the respective right side in part (a). In both cases
$H\ge1$. The cost $r$ counts exceptions or reference
pieces. The case of bounded $L/H$, including zero, is
immediate since $r\le\exp(O(f(r)))$.

Take $Q=\ln(L/H)$ large. If $r>Q^2$ then $Q\ll f(r)$,
so suppose $r\le Q^2$. Choose
$$
            R=\left\lfloor c_0(Q/\ln Q)^{1/7}\right\rfloor
$$
with $c_0>0$ sufficiently small. For reference pieces
Section 2 gives $\gg Q$ disjoint windows since the lower
cutoff on $u/H$ has log $O(\ln Q)$.

For ordinary alignments take columns just after match $u$
through match $256u$, where $u$ runs through powers of 256,
$u\ge R(H+r)$ and $256u\le L$. This also gives $\gg Q$
disjoint windows since $H\ge1$. Their $n=255u$ matches
lie on distinct scales. Their two initial numerator bounds
are at most $H+u+r$ each, giving (4) since
$2(H+u+r)+RH\le(3+2/R)u$.

In either construction, at most $O(R^7\ln(2R))$ windows
can have $2j+3\le R$. This is fewer than half for small
enough $c_0$. Every other window costs $\gg R$ exceptions
or pieces. Consequently
$$
                 r\gg QR\gg Q^{8/7}/(\ln Q)^{1/7}.
$$
This implies $\ln Q\ll\ln(2+r)$ and then $Q\ll f(r)$.
This proves part (a), including the count $L+r$ in the
first comparison. Equivalently $r\gg G(L/H)$ for large
$L/H$, also in the discarded case $r>Q^2$.
For a positive integer departure word, split at changes of
letter. The references $0$ and $-1$ are fixed points reading
zeros and ones respectively, with both endpoint heights zero.
This proves the run consequence. Equal-time distinctness
suffices for the Hamming consequence, and disjoint forward
orbits ensure the match condition under any alignment.

## 4. Closing a lap

A word $W$ of length $p\ge1$ and weight $a$ acts by
$(3^a z+B_W)/2^p$ with $B_W$ as on the card. The formal
fixed point $B_W/(2^p-3^a)$ has odd denominator and realizes
the word. Indeed following the prescribed inverses $2z$ and
$(2z-1)/3$ backwards gives the right parity at every step
and recovers the fixed point. Its rotations have the same
denominator in the displayed formula. For $a>0$ that
denominator is prime to six, so both forward branches preserve
the reduced denominator. The numerators $B_W$ of these
formulas are all positive for $a>0$. This gives a nonzero
cycle of one sign. Its sites are distinct if $W$ is primitive,
since a repeat fixes the word by a nonidentity rotation.
Conversely a least-period lap has primitive word by uniqueness
of the fixed point for the full word at any two sites with
identical rotations.

On a nonzero cycle there is an odd step since otherwise all
steps halve. Let $z$ be the minimum magnitude. If $z>1$,
multiplying the ratios around the lap gives
$$
 |p\ln 2-a\ln 3|
     =\left|\sum_{\rm odd}\ln(1+1/(3x_i))\right|
     \le a/(2z).
$$
Use $|\ln(1+t)|\le|t|/(1-|t|)$ here. The left hand side
is $\gg a^{-91/20}$ by the
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|two-sided estimate in L15339, Section 8]]
at $d=a,h=p$. Thus $z\ll p^{111/20}$, also for $z\le1$.

### Comparing the minima

Take an alignment of cost $r$ on the two full words.
Distinct cycles have disjoint sites. On the same cycle,
an alignment of cost $r<2d$ has equal numbers of insertions
and deletions, at most $r/2$ each. At every cut the change
of relative phase is therefore at most $r/2$ in magnitude,
too small to bring the two sites together. A substitutions-only
comparison always preserves phase. In these cases every match
compares distinct states. Rotating the columns preserves all
site pairs since each side makes exactly one lap.

Label the two magnitudes $U,V$, putting the negative site's
magnitude in $V$ if signs differ. For two positive cycles
follow the alignment forward, for two negative cycles
backward. At a match $V/U$ stays between one and its previous
value. The odd transformation in these directions is
$z\mapsto(3z+1)/2$ or $z\mapsto(2z+1)/3$ respectively,
and the even one is a common scaling. For opposite signs
go forward. An odd match then decreases the ratio, and an
even one preserves it.

A single step changes the log magnitude by at most
$1+\log b$ in either direction. For input magnitude at least
one the forward ratio is between $1/2$ and $2$. Otherwise
both magnitudes are in $[1/b,2]$. At a cut with $V$ minimal,
$V/U\ll b P^{111/20}$. Continue cyclically in the indicated
direction until $U$ is minimal. At most $r$ exceptions occur.
Thus at this last cut both signed numerators have log absolute
value at most
$$
                  O(\log(2P)+(r+1)(1+\log b)).
$$
Rotate to start there, reading the alignment forward.
If $r>\sqrt A$ then $r\gg G(A)$ already. Otherwise the
column count divided by the initial height factor in (a)
is $\gg\sqrt A$, since there are at least $P$ columns
and $\log(2P)\ll\sqrt P$. Part (a) gives $r\gg G(A)$
by inversion. Moving the shorter end of a word by deletion
and reinsertion costs $2d$. Shift one has Hamming distance
twice the number of maximal cyclic odd runs since a
nonconstant lap contains both letters. This proves the
distance and run bounds.

### Products of powers

For a base word of length $l\le q$ use its rational fixed
point. Each phase has height at most $\theta l$ by the
bounds on the carry and the denominator. No phase can agree
with the actual cycle since it returns in $l<P$ steps.
Rotate at the minimum, splitting at most one piece. Each
fragment still has its reference and the same height bounds.
Part (a) now gives
$$
          P\le O(q+\log b+\log(2P))\exp(O(f(r))),
$$
using $f(r+1)\ll f(r)$. If the log term dominates, absorb
it by $\log(2P)\ll\sqrt P$ and square, using $q\ge1$.
This proves part (b). For $b=1$ and $q\le P^{1-\rho}$
inversion gives the last assertion there.

## 5. Two low starts with long errors

Fix an integer $J\ge1$ and $R_0=C_1(J+2)$ with $C_1$ a
sufficiently large absolute integer. Consider two trajectories
over $b$ aligned with $n$ matches having distinct departing
states and at most $J$ block errors of size at most $M$.
Suppose
$$
 \begin{aligned}
 H_1+H_2&\le n/16,\qquad H_\alpha=\log\max(b,|Z_{\alpha,0}|),\\
 n&\ge (M+\log(2b))\exp(2R_0^{15}).
 \end{aligned}
$$
We show that these $n$ occupy $O(R_0^{14}\ln(2R_0))$ scales.

Use Section 1 with the block convention. In
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(c), the changing matrix estimate]]
take dimension $d\le3J+3\le R_0$, parameter $R_0$, and
$\kappa=R_0^{-20}$. At two replace the first two coordinates
by $F_1,F_2$. The matrix is an integral shear of determinant
one. Its inverse negates the added coefficients and the log
height of both with one is at most $JM\log 6$, below
$\kappa n\exp(-R_0^{15})$. At the other places use the identity.

On each piece of length $l_i$ set $H_i=\log b+\theta l_i$.
At infinity, two, and three respectively use scores
$$
 \frac{t_i+\theta e_i+H_i}{n},\qquad
 -\frac{t'_i}{n},\qquad -\frac{\theta e_i}{n},
 \qquad
 t'_i=\begin{cases}n&i=1,2,\\ t_i&i\ge3.\end{cases}
$$
They bound the binary log absolute values of the witness
evaluations divided by $n$ by construction. They have
magnitude below $R_0$ since $e_i\le n+JM$, $t_i\le n$,
and $l_i\le n+M$. Their total times $n$ is at most
$$
       -(2-\theta-1/16)n+W,\qquad
       W=(3J+1)\log b+2\theta JM,
$$
which is below $-n/4$.

Outside the exceptional scales, L15422(c) gives a rational
subspace containing the witness on which any choice of
row bases, one per place, has total score at least
$-1/R_0^2$. Choose $C$ at infinity and three, $D$ at
two, on that subspace. By Section 1 the latter basis uses
only piece rows and appended forms, which are available at
two up to sign. By (3) their selected sum times $n$ is
at most
$$
     \sum_C H_i-n-m_C
     \le n/16+(\theta-1)m_C+W-n<-n/4.
$$
This contradiction proves the count. The rank inequality
works even though a long error could make the graph height
estimate of Section 2 expensive. The
[block comparison](comparison.md) uses this count for two
copies of the same factor.
