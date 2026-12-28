---
name: theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/_proof
desc: |
  Construct expanding and contracting paths from every
  nonthin regular set with both numerals normal. Apply
  the least cost rate on successive sets of ties, then
  compare the two length ratios for a signed scalar.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/_proof

***

Use the maps and domains of
[[theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/_index|L16076]].
Both domains are forward closed for their respective maps.
In particular an odd shortcut step gives a unit modulo
three and halving preserves units.

## 1. Inputs from the paper

Write $\ell_b(x)$ for numeral length. A set is regular
when its canonical base-$b$ numerals form a regular
language. It is thin if its count through $X$ is
$O(X^{1-\delta})$ for some $\delta>0$. A sequence of
words is normal if lengths tend to infinity and for
each fixed nonempty word of length $f$ the number of
overlapping occurrences divided by length tends to
$b^{-f}$. For random words use convergence in probability.
Reversing every word preserves these properties.

Use the following inputs from
`paper/parts/p06_certificates/automatic_relations.tex`,
at the indicated specializations.

- **Factors and aligned blocks** (`automatic_relations_regular_sets`).
  A regular set is nonthin exactly when every finite digit
  word is a factor of some numeral in it. For a nonthin
  regular set $A$ there are integers $z,L,l\ge1$ such
  that for every sufficiently large multiple $m$ of $l$,
  each block of $b^L$ integers starting at a multiple
  of $b^L$ and lying between $zb^m$ inclusive and
  $(z+1)b^m$ exclusive meets $A$.
- **Agreement on a finite block** (`automatic_relations_finite_block`).
  For every $M\ge1$ there are nonnegative integers
  $t,h,r,c$ with $r<2^t$, $c<3^h$ such that
  $T^t(2^t v+r+i)=3^h v+c$ for every integer $v\ge1$
  and $0\le i<M$.
- **First visits in an automatic set** (`automatic_relations_first_visits`).
  With both moduli one, every $y\in U$ has a positive-time
  predecessor in any nonthin regular $A$, with every
  earlier site at least $2y$.
- **Digits in a progression** (`automatic_relations_digit_law`).
  For $p=2$ or $3$ let $B=p^a\to\infty$, $0\le D_0<B$.
  Take $W$ uniform on $N\ge B^2$ consecutive integers
  between fixed positive multiples of $N$. Then
  $BW+D_0$ is normal in probability in base $b$, provided
  that when $b$ is a power of $p$ the $a$ low base-$p$
  digits of $D_0$, padded to width $a$, are normal.
- **Minimum cost per digit** (`automatic_relations_cost`).
  For a finite automaton with one digit per edge, costs
  in $[0,K]$, and accepted language the numerals of a
  nonthin set, let $c(v)$ be the least accepting path
  cost. There is $\mu\ge0$ with
  $\liminf c(v)/|v|\ge\mu$ on every normal sequence
  of accepted words and limit $\mu$ on every normal
  sequence in some nonthin regular sublanguage.
  If $\mu=0$, some constant bounds the cost of words
  containing any prescribed factor, one word per factor.

For either domain, first visits between members of
$D$ supply paths of $G$ with all departures above one.
For $O$ just keep the odd sites of the path.

## 2. Two changes of length

For any nonthin regular $A\subseteq D$ we need paths
from $x\in A$ to $y\in D$, with all departures above
one and both sequences of numerals normal. We construct
two sequences. In both, a parameter $k$ tends to infinity,
$\ell_b(x)=12k+O(1)$, and there are at least $k$ odd
departures. In the second there are also at least $k$
even departures for $T$. The limiting ratios
$\ell_b(y)/\ell_b(x)$ are
$$
       \beta_+=1+\tfrac1{12}\log_b(3/2)>1,
       \qquad
       \beta_-=1+\tfrac1{12}\log_b(3/4)<1.                 \tag{1}
$$
The first is a version of the paper's
`automatic_relations_growth` with a longer free part.
The second inserts a run of halvings before the long
odd run. We prove both to track the parity counts.

### Two progressions

Take $z,L,l$ as in §1 and merge $M=2b^L$ starts by
finite block agreement. Append $d$ odd steps and one
even step to the common path, with $d\to\infty$.
Indeed, choosing the low bit of $v$ prescribes the
next parity since the slope is odd. Replacing $v$ by
twice a new variable plus that bit retains the form
of the agreement, with $r<2^t$ and $c<3^h$ for the
updated parameters. For the last bound, a constant
less than $2\cdot3^h$ before the step becomes less
than $3^h$ on halving and less than $3^{h+1}$ on an
odd step. Thus
$$
 t=d+O(1),\qquad h=d+O(1),\qquad H=3^h,\qquad
 0<c<H,\qquad c\equiv1\pmod3 ,
$$
the congruence following from the last odd and even
steps.

Let $k=6^{2d}$ and set $s=0$ or $s=k$, respectively.
Choose the unique $0\le u<2^{s+k}$ satisfying
$$
                Hu+c+2^s=2^{s+k}v_0 .
$$
Here $1\le v_0\le H$ since the left side is positive
and less than $(H+1)2^{s+k}$. Put
$v=2^{s+k}(2^d W+a)+u$. The common site is
$$
       2^s\bigl(2^k(H(2^d W+a)+v_0)-1\bigr).
$$
After $s$ halvings and $k$ odd steps it becomes
$3^k(H(2^d W+a)+v_0)-1$. There is a unique
$0\le a<2^d$ making this divisible by $2^d$, since
$3^kH$ is odd. After these last $d$ halvings the
two progressions are
$$
 \begin{aligned}
  x_i&=BW+D_0+i, & B&=2^{t+s+k+d},
       & D_0&=2^{t+s+k}a+2^t u+r,\\
  y&=QW+F_0, & Q&=3^kH,
       & F_0&=(3^k(Ha+v_0)-1)/2^d .
 \end{aligned}                                                \tag{2}
$$
We have $0\le D_0<B$, $0\le F_0<Q$, and $3\nmid y$.
For $W$ tending to infinity these paths stay above
one, even under the lower bound $x_i/2^j$ at step
$j\le t+s+k+d$.

### The digits prescribed by (2)

The low $k$ trits of $F_0$ are those of $-1/2^d$.
For the bits of $u$, let $u_0=u\bmod2^s$. Its $s$
bits are those of $-c/H$. Put
$$
                c_s=(Hu_0+c)/2^s .
$$
Then $1\le c_s<H$, and $c_s\equiv1\bmod3$ since
$s$ is even. In particular $c_s+1<H$ and $3\nmid c_s+1$.
The next $k$ bits of $u$ are those of $-(c_s+1)/H$.
This also covers $s=0$.

For clarity, the low $k$ base-$p$ digits of $-r_0/J$
are normal in each use above. Here $0<r_0<J$ is prime
to $J$, with either $p=2,J=3^h$ or $p=3,J=2^d,r_0=1$.
Generate digits $a_i$ by
$r_{i+1}=(r_i+Ja_i)/p$ integral, $0\le a_i<p$.
Then $0<r_i<J$ and $r_i\equiv p^{-i}r_0\bmod J$.
The length-$f$ block starting at $i$ represents
$-r_i/J\bmod p^f$ by telescoping. For $p=2$ a period
visits every unit modulo $3^h$, since
$v_3(2^{2\cdot3^j}-1)=1+j$ for $j\ge0$ by successive
cubing. For $p=3$ and $d\ge3$, the period visits all
integers below $2^d$ congruent to one or three modulo
eight. Indeed $v_2(3^{2^j}-1)=j+2$ for $j\ge1$ by
successive squaring, giving order $2^{d-2}$, exactly
the size of those two classes. In each case counting
residues modulo $p^f$ in these progressions gives
frequency $p^{-f}+O_f(1/J)$ over a period. The partial
period costs $O(J/k)$ and the last $f-1$ positions
cost $O_f(1/k)$. Both $J\to\infty$ and $J/k\to0$.
Concatenating the one or two long strings and adding
$O(d)$ other digits preserves normality. This checks
the extra hypotheses for powers of two and three.

### Choosing the starts

Take $m=12k+O(1)$ a multiple of $l$. Sample $W$
uniformly over integers with
$$
           (z+1/4)b^m\le BW+D_0\le(z+1/2)b^m .
$$
The sample size $N$ is comparable to $b^m/B$ and
the integers lie between fixed positive multiples of
$N$. Since $\log_2 N\ge10k-O(d)$ and
$\log_2\max(B^2,Q^2)\le4k+O(d)$, the progression
lemma applies to both $x_0$ and $y$. We can insist on
odd $y$ since $Q$ is odd and this retains asymptotically
half the sample. A union bound on each finite list
of digit tests, with increasing lists and decreasing
tolerances, supplies a sequence on which both numerals
are normal.

Each $x_i$ is also normal. Adding a bounded integer
changes only boundedly many digits and possibly a run
of maximal digits. A run of length $r'$ contributes
at least $r'-f+1$ occurrences of the all-maximal word
of length $f$. Normality bounds the limiting upper
fraction of the length occupied by a longest run by
$b^{-f}$ for every $f$, hence by zero. The $M$ starts
include a whole aligned block in the required interval,
so some $x=x_i$ lies in $A$. From (2) the length
difference is $\log_b(Q/B)+O(1)$, giving (1).
Keeping the odd sites for $S$ preserves every odd
departure because both endpoints then belong to $O$.

## 3. Normalizing a readout

On a regular nonempty set $V\subseteq D$ first reverse
the automaton if necessary to read low digits first,
exchanging initial and final roles. Take its product
with an automaton testing $V$ and discard states off
all accepting paths. Suppose the readout $f$ is bounded
below on $V$. A negative cycle could be repeated on
some accepting path, producing accepted words with
arbitrarily negative cost. Thus there is no such cycle.
Let $\pi(q)$ be the least cost to reach state $q$,
including initial cost. It is finite and attained by
removing cycles. Replace edge cost $w$ from $p$ to
$q$ by $w+\pi(p)-\pi(q)$, subtract $\pi$ at the
initial state, and add it at the final state. Each
edge and initial weight is now nonnegative. Add a
common constant to all finite final weights to make
them nonnegative too. These changes telescope, so the
least cost is $f$ plus that constant. Absorb boundary
costs into the first and last transitions with fresh
start and end states, including both on single-digit
words.

A bounded sum of nonnegative costs from a finite list
has only boundedly many positive summands. Thus below
any fixed upper bound there are only finitely many
values of $f$ and its sublevel sets in $V$ are regular.
An automaton keeps the partial sum while within budget
and discards a path when the sum exceeds it. For the
minimum this tests existence of an affordable path.

## 4. Successive sets of ties

After $j$ coordinates let $V_j$ be the set attaining
the lexicographic maximum of that prefix and
$B_j=D\setminus V_j$. Start with $V_0=D$. Inductively
$B_j$ is regular, thin, and closed under $G$ off one.
Then $V_j$ is nonthin and regular since $D$ is a union
of positive-density residue classes.

Normalize the next coordinate $f$ on $V_j$ by §3.
The minimum-cost input gives a rate $\mu\ge0$ and a
nonthin regular $A\subseteq V_j$ attaining it on normal
sequences. Use the expanding paths of §2 from $A$.
Since $B_j$ omits a factor by §1 and the endpoints
are normal, eventually $y\notin B_j$. The entire
path stays in $V_j$ by closure of $B_j$. Hence the
earlier coordinates tie along the path and $f(y)\le f(x)$.
The additive normalization constant disappears on
division by length. We get
$$
       \beta_+\mu\le\liminf\frac{f(y)}{\ell_b(x)}
                      \le\lim\frac{f(x)}{\ell_b(x)}=\mu .
$$
Thus $\mu=0$. By the zero-cost-rate clause there is a
fixed $C$ for which $\{x\in V_j:f(x)\le C\}$ contains
numerals displaying every factor. This set is regular
by §3, hence nonthin. Every $y\in V_j$ has a path from
this set by first visits. Again the path stays in
$V_j$, so $f(y)\le C$.

Consequently $f$ has finite range on $V_j$ and an
attained maximum there. Restrict to its maximizers
inside $V_j$ to obtain the nonempty regular $V_{j+1}$,
using the sublevel sets and finiteness of the range.
Lexicographic monotonicity gives closure of $B_{j+1}$
off one. Were it nonthin, first visits would give a
path from it to any fixed member of $V_{j+1}$, which
is impossible. This proves the induction, including
the scalar assertion at the first step.

For the final $B$ and $G=T$, define a relation on
all positive integers by
$$
               R(x,y)\quad\Longleftrightarrow\quad
                      x\notin B\ \text{or}\ y\in B .
$$
It is transitive, contains every shortcut edge above
one by closure, and is rational in bases $b,b$ by
independent regular tests. Its rows missing a target in
$U$ are precisely those with $x\in B$ since $U\setminus B$
is nonempty. The count now follows from
[[theory/models_computation/L14155_exceptional_rows_of_a_transitive_rational_relation/_index|L14155's classification of exceptional rows]].

## 5. Strictness and missing paths

Take the contracting paths of §2 from the set of
maximizers itself. Again the endpoint avoids $B$
eventually, so the tuple is constant along the entire
path. There are odd steps and for $T$ also even steps.
This proves the strictness obstruction.

In the certificate of
[[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|L7712]]
or its extension
[[theory/models_computation/L7723_missing_boundary_minplus_certificate/_index|L7723]],
each natural coordinate is a ternary readout. A first
trit selects the seed. Infinite entries mean absent
choices. The override at one is a change on a single
word, realized by a separate path and exclusion of that
word from the old automaton.

To see the promised decrease, write $u,v$ for the
quotient and source cost vectors of a coordinate.
For $3\le n<9$ the actual seeds give $u\le Cv$ in a
common cone across coordinates. Appending digit $d$
to $n$ appends $e=\lfloor(3(n\bmod2)+d)/2\rfloor$
to its quotient by two. Propagation gives
$M_e u\le M_e C v\le C' M_d v$ in the designated
next cone. At a unit source the target is the quotient
for even $n$, or that quotient with a two appended
for odd $n$. Hence the terminal row $o$ with the
appropriate operation $E$ gives
$o E u\le o E C v\le (o-\delta)v$ in min-plus notation,
with $\delta=0$ on earlier coordinates and $\delta=1$
at the designated payer. The last value is $ov-\delta$
since the output is finite, also when missing choices
are present. The override at one can only decrease the
target and the edge from two is tested separately.
This forces the excluded strict tuple.

## 6. A signed scalar

When $f$ has no lower bound, absorb boundary weights
on the regular domain $D$ as before but omit the
potential change. Add $K$ to every edge for $K$ at
least the absolute value of each cost. Every run gains
exactly $K$ times the numeral length. Applying the cost
lemma and subtracting $K$ from its rate gives a real
$\mu$, a lower limit at least $\mu$ on normal sequences
in $D$, and limit $\mu$ on normal sequences in a
nonthin regular $A\subseteq D$.

Use both paths of §2 from this same $A$. Weak decrease
gives $\beta_+\mu\le\mu$ and $\beta_-\mu\le\mu$,
so $\mu=0$. A margin $\epsilon>0$ on either indicated
parity would give on the contracting paths
$$
          \beta_-\mu\le\mu-\epsilon/12
$$
since at least $k$ such steps occur. This is impossible.
Rational weights lie on a common lattice by clearing
their finitely many denominators, which proves the last
assertion.
