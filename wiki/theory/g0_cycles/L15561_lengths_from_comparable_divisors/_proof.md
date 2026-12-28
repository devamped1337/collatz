---
name: theory/g0_cycles/L15561_lengths_from_comparable_divisors/_proof
desc: |
  Intersect the periods of the sparse expansion with the
  balanced determinant. Small intersections cost less than
  the precision at regular cuts. For the converse use long
  runs marking a separate slot for each divisor.
tags: []
sources: []
created: 2026-12-26T12:08:24Z
updated: 2026-12-26T12:08:24Z
---

# theory/g0_cycles/L15561_lengths_from_comparable_divisors/_proof

***

We prove [[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]].
Only necessity and the matching lower bounds use the arithmetic
inputs of [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].

## 1. Balance and the determinant

First take $A=1$. Write $d=d_B(W)$, $k=k(W)$, and $b=b(W)$.
By hypothesis $d=O(n/N)=o(n)$ and $\ln b=O(N)$. The elementary
bound $\ln b\gg_B n/(1+d)$ in L15512 gives $1+d\gg n/N$.
Since $n/N\to\infty$ we have
$$
             d\asymp n/N,\quad F=n/d\asymp N,\quad \ln b\asymp N.
$$
One edit changes $\ell k-hn$ by at most $\ell$, so
$|\ell k-hn|\le\ell d=O(N)$ by $n=O(N^2)$. Nonzero values
along an infinite subsequence would have absolute value divided
by $F$ tending to infinity by part 1 of the comparison in
L15512. Hence $\ell k=hn$ eventually.

Write $a=\ell/\gcd(\ell,h)$ and $c=h/\gcd(\ell,h)$. Thus
$n=am$ and $k=cm$ for an integer $m$. Order $2^a,3^c$ as
$P<Q$, and set
$$
               q=P/Q,\qquad D_t=Q^t-P^t\quad(t\ge1).
$$
These are the contracting base of L15512 and its positive
determinants. We have
$$
                  b\mid D_m,\qquad
                  \gcd(D_i,D_j)=D_{\gcd(i,j)}.                   \tag{1}
$$
Indeed the first follows from the word formula. For $i>j$,
$D_i\equiv P^j D_{i-j}\pmod{D_j}$ and $\gcd(P,D_j)=1$,
giving the Euclidean algorithm. Every $D_t$ is prime to six
since $B$ is mixed.

Take a subsequence and the origin used for part 3 of L15512.
The state $x_0$ there has denominator $b$ and
$$
  x_0-x_B=\sum_j c_jq^{u_j}
              +\sum_i\frac{c'_i q^{v_i}}{1-q^{U_i}},
            \qquad U_i\asymp F.
$$
The term counts and rational coefficients are fixed. The powers
of $q$ are units in $\mathcal R=\mathbb Z[1/6]$. A fixed integer
$K>0$ clears the coefficients and $x_B$. As $b$ is prime to
six, $b\mid K\operatorname{lcm}_i D_{U_i}$. Intersect with $D_m$
in (1). Since gcd distributes over least common multiple and
$\gcd(u,Kv)\mid K\gcd(u,v)$, this gives
$$
       b\mid K\operatorname{lcm}_i D_{G_i},
                    \qquad G_i=\gcd(U_i,m).
$$

Pass further so that each $G_i$ is either comparable with $F$
or $o(F)$, possible by taking limits of $G_i/F$. Put
$$
   L=\operatorname{lcm}_{G_i\asymp F}G_i,\qquad
   H=\prod_{G_i=o(F)}D_{G_i},
$$
taking both empty operations to give one. Thus
$$
           L\mid m,\qquad b\mid K H D_L,\qquad
                         \ln H=o(F).                             \tag{2}
$$
We will show $L\gg n$ even with the loss $H$.

## 2. Many small state differences

We detail the use of the
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|boundary estimates of L15512]].
Take its minimizing tiling by copies of the primitive root
of $B$ and single-letter defects. Replacing $B$ by its root
leaves $q,x_B$ unchanged and alters the distance by $O_B(1)$.
In the orientation fixed by that proof there are $M\asymp n$
tiles and $D\asymp d$ defects per lap. Put
$N_0=\lfloor M/D\rfloor\asymp F$ and continue the tiles
periodically. Use $z_j=x_j-x_B$ at boundary $j$.
Equations (2) and (3) of that proof give
$$
          z_0-q^{T_j}\lambda^{E_j}z_j\in K_0^{-1}\mathcal R
                      \quad(j\ge0),                              \tag{3}
$$
where $K_0$ is a fixed positive integer clearing the finitely
many tile constants, $T_j,E_j$ are integers, and $\lambda$
is a fixed unit of $\mathcal R$. Across a regular tile
$z_j=q^g z_{j+1}$ with $g$ a fixed positive integer.
The denominator of each $z_j$ divides $b\,b(B)$.

In the interval $[N_0^2,2N_0^2]$ there are $\gg N_0^2$
integer boundaries $j$ with both of the following properties.

- At all radii $tN_0$ with $t\ge1$ there are $O(t)$ defects
  within that radius of $j$, with one common constant.
- There is no defect within $\eta N_0$ of $j$ for some fixed
  $\eta>0$.

Indeed use (4) and the proof of (5) of L15512 with $s=1$.
The origin bound gives at most $3C_1N_0$ defects in
$[0,3N_0^2]$. For radii $u\le N_0^2$ select disjoint offending
intervals in decreasing order of radius, testing for more than
$100C_1(2u+1)/N_0$ defects. Their total length in integer sites
is at most $3N_0^2/100$. Tripling the radii covers all offending
centers. Larger radii obey the bound by comparison with the
origin. Discard at most $3C_1N_0(2\eta N_0+1)$ further centers
for the second property. Small fixed $\eta$ suffices.

By (6) of L15512 the state difference is bounded uniformly
at the end of the next $\lfloor\eta N_0\rfloor$ tiles. Thus
for some fixed $\xi>0$ all retained cuts satisfy
$$
                         |z_j|\ll\exp(-\xi F).                   \tag{4}
$$

We also need $|E_j|\ll1$ for **all** these cuts. This uses the
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|projection in L15512]]
and its [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|zero-slope conclusion]].
Use the origin subsequence and a pole root fixed before the
choice of translated cuts. There is at least one pole. For
any sequence of retained cuts the translated count above gives
(13) of that proof, with uniformly bounded term counts and
one finite coefficient set. On further extraction (17) through
(20) apply. In the notation there, $E_j-\ell'(m'+\tau)$
ranges over a fixed finite set, where $\ell'$ is the root's
transverse slope and $m'$ the quotient in (17). The set comes
from the unit equation with those bounded term counts and the
fixed coefficient sets. It does not depend on which cut was
chosen. The common-step contradiction in L15512 gives
$\ell'=0$. If the simultaneous bound failed, a sequence of
offending cuts with $|E_j|\to\infty$ would contradict this
conclusion on a further subsequence.

## 3. Recovering the length

Keep one retained cut per distinct residue modulo $M$. The
interval meets any residue at most $1+N_0^2/M$ times, so there
are $\gg\min(M,N_0^2)\gg n$ representatives since
$F\asymp N\gg\sqrt n$. Two representatives $j,j'$ with
$$
                   E_j=E_{j'},\qquad T_j\equiv T_{j'}\pmod L
$$
satisfy $q^{T_j-T_{j'}}z_j-z_{j'}\in K_0^{-1}\mathcal R$ by
(3). For any integer multiple $w$ of $L$,
$q^w-1\in D_L\mathcal R$, including negative $w$. Since
$b\,b(B)z_j$ is integral, (2) gives
$$
          K_0 K H b(B)(z_j-z_{j'})\in\mathcal R .
$$
This last number also has denominator prime to six, so is an
integer. Its absolute value tends uniformly to zero by (2)
and (4). Equality of the two states would follow for all
sufficiently large indices. Distinct tile residues correspond
to distinct letter positions in a lap, which have distinct
states by primitivity. Hence there are at least a constant
times $n$ distinct pairs $(E_j,T_j\bmod L)$, and $L\gg n$.

In particular the list of large $G_i$ is nonempty. The integers
$(n/L)G_i$ for this list divide $n$, are comparable with $N$,
and have least common multiple $n$. To see uniformity along
the original sequence, suppose no common bounds suffice.
Choose increasing indices so that at the $j$th chosen index
no list of at most $j$ divisors in $[N/j,jN]$ works. The same
argument on this sequence gives a further subsequence with
fixed bounds, a contradiction.

For a fixed multiplier $A$ apply necessity at length $An$
with the same $N$, still satisfying both scale conditions.
Replace each resulting divisor $v$ of $An$ by $\gcd(v,n)$.
This loses a factor dividing $A$, and distribution of gcd
over least common multiple gives $n$ as required. The cost
estimates and exact balance at $An$ were proved in Section 1.

## 4. A slot for each divisor

For $1\le i\le r$ put $R_i=\ell+i$. Take a block $B^{A/\ell}$
with one initial copy of $B$ followed by disjoint slots
$B^{R_i}$ and any unused copies. Make $n$ blocks numbered
from zero. For each supplied divisor $m_i$, in blocks whose
number is divisible by $m_i$, replace slot $i$ by
$$
                   0\,1^{hR_i}\,0^{(\ell-h)R_i-1}.
$$
Both ends are zero. Each maximal run of ones of length greater
than $\ell$ now identifies a replaced slot by its length.
The remaining letters lie in unchanged portions of the
periodic mixed word. The starts of runs of length $hR_i$
form one class modulo $Am_i$ on the circle of length $An$.
Every cyclic period must therefore be divisible by every
$Am_i$. Their least common multiple is $An$.

There are $J=\sum_i n/m_i\asymp n/N$ marked runs, summing
over supplied divisors only. Rotation splits at most one.
In any alignment with a power of $B$, every intact run needs
a deletion, substitution, or interior insertion. These
requirements concern disjoint letters and disjoint interior
gaps. Undoing all replacements gives the opposite bound, so
$$
                       J-1\le d_B(W)\le \ell R_r J.
$$

All replacements keep length and weight. In the numerator of
$x_W$, the contribution of a slot depends on the slots after
it only through their total weight. Thus changes add exactly,
as in [[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|the exchanges of L14456]].
For $W_i$ using only the $i$th schedule on the full length,
$$
                 x_W=x_B+\sum_i(x_{W_i}-x_B).
$$
Each $W_i$ repeats a block of length $Am_i$ and weight
$hAm_i/\ell$. Its determinant is divisible by $2^\ell-3^h$
since $\ell\mid A$. Consequently
$$
 b(W)\mid\operatorname{lcm}_i
    \left|2^{Am_i}-3^{hAm_i/\ell}\right|,
 \qquad
                     \ln b(W)\ll A\sum_i m_i\ll N .
$$
This proves sufficiency with the claimed uniformity.
