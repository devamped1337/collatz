---
name: research/models_computation/relaxed_paths/periodic_words
title: "Which repeating blocks have a unique match at every power?"
desc: |
  A binary block either has a unique match at every power or
  has exponentially many at large powers. Finitely many simple
  cycles decide which. One case uses signed reachability.
tags: []
sources: []
created: 2026-12-27T00:14:40Z
updated: 2026-12-27T00:14:40Z
---

# Which repeating blocks have a unique match at every power?

***

Use $U(z)=3z+q$ at any integer and $D(z)=z/2$ at even
integers, with $q$ nonzero and odd. On an ordinary orbit
write a zero for $D$ and a one for $UD$. A match to a binary
word has the same numbers of the two letters and the same
affine map. It need not use the ordinary rule. As in
[[research/models_computation/relaxed_paths/word_substitutions|the substitution rule]], counts and the offset
$\sum_j 3^{a-j}2^{f_j}$ specify the affine map, with $a$
upward steps and $f_j$ prior halvings at upward step $j$.
An integral endpoint on an integral start forces legality
of every halving. The number of matches therefore depends
only on the binary word, independently of its lift and of $q$.

**Test.** Given any nonempty binary word $P$, one
can decide by finite operations which of the following holds.

1. Every $P^m$ has just the ordinary match.
2. The number of matches to $P^m$ grows exponentially in $m$.

One case uses the signed reachability argument at its stated
verification level. In the second case some power admits two
matches, and repeating the choices gives a positive lower
exponential rate. The point is a terminating test in the first
case. The criterion below identifies the source of rigidity.

## The rational point of a word

If $P$ has no ones the answer is the first case. Otherwise let
$n$ be its length, $a$ its weight, $C$ its ordinary offset.
Reduce the nonzero rational number
$$
                 \frac{C}{2^n-3^a}=\frac{x}{q},\qquad x>0 .
$$
The denominator is odd and prime to three. Use its displayed
sign in the definition of $U$. Then $P$ sends $x$ to $x$ on
the integer map with offset $q$. In fact the given $D$ or
$UD$ at each step is ordinary, by integrality of the endpoint
and the parity requirement before $D$. All sites are positive,
since a nonpositive site can never reach $x$ when $q<0$.
For $q>0$ positivity is preserved. Thus a match to $P^m$ is
exactly a relaxed return based at $x$ with $ma$ upward steps
and $mn$ halvings. No bound on the initial representative
of a long finite binary word is needed. A prescribed binary
word can always be realized at $q=1$ by solving for the starting
residue modulo $2^n$.

## Bounding the necessary cycles

We use [[research/models_computation/relaxed_paths/signed_offsets|signed reachability]]
with [[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|Proposition 1.2]]
at its partial verification status. The positive component of $x$
consists of $z>0$ with
$$
   2z+q>0,\quad 3\nmid z,\quad
   z\equiv 2^i3^j x\pmod {|q|}\quad\text{for some integers }i,j.
$$
It is strongly connected. At $x$ there are relaxed returns
with counts $A,D$ satisfying $A\to\infty$, $D/A\to\theta=\log_2 3$.
Indeed the proof there keeps the climb fixed and takes the ratio
$2^D/3^A$ in a fixed compact interval of positive reals, by the
chosen window and the two endpoints. Both conclusions include
the modulus one case. Every vertex on a relaxed return at $x$
belongs to this component by necessity, even without the
sufficiency proof.

Let $\epsilon$ be the sign of $q$. A loop with $A$ upward steps
and $D$ halvings has $A>0$ and
$$
 g=\epsilon(D/A-\theta)
   =\frac1A\sum_{U\ {\rm at}\ z} f(z),
 \qquad f(z)=\epsilon\log_2(1+q/(3z)).
$$
All factors here are defined, and $f$ decreases strictly to zero
on this component. Put $g_0=\epsilon(n/a-\theta)>0$ for $P$.
A simple directed cycle of score at least $g_0$ must use a
small site. In fact choose $K$ so that $f(z)\le g_0/2$ for
$z>K$, and take $M$ greater than the maximum of $f$ on the
component. No site occurs twice as a departure on a simple
cycle. Consequently
$$
                 A\le 2KM/g_0,\qquad D\le A(\theta+M).
$$
All these cycles can thus be enumerated by starting through
$K$ and following at most the resulting number of steps. The
bounds can be rounded strictly outwards, using rational
inequalities between powers for the logarithms. Compare scores
exactly by comparing $D/A$ with $n/a$ and accounting for the
sign.

1. If any enumerated cycle has score larger than $g_0$, the
   answer is exponential.
2. Otherwise take just the cycles of score $g_0$. If any
   of them uses a change and meets the ordinary cycle, the
   answer is exponential.
3. Otherwise all powers of $P$ have exactly one match.

**Proof.** Define the integer excess of a walk to be
$\epsilon(aD-nA)$. It is additive. In case 1 walk from $x$ to
the indicated cycle, go around it sufficiently often, and return
to $x$. This gives positive excess. The loops of slope approaching
$\theta$ have negative excess for sufficiently large $A$. Take
positive multiples of the two based walks to obtain zero total
excess. Repeat the result $a$ times to make both counts an
integer multiple of $(a,n)$. This word differs from the ordinary
one, since at least the completed positive excess loop cannot be
ordinary. Every ordinary return to $x$ follows the unique
ordinary cycle some whole number of times. In case 2 insert
the changed cycle at the common site during one ordinary lap,
and again repeat $a$ times.

In case 3 split a matching closed walk into simple cycles. Their
excesses are nonpositive, so all are zero. Their undirected
intersection graph is connected since together their edges
cover exactly one walk. Any cycle through $x$ must be ordinary.
If the decomposition uses a changed edge, the first cycle with
a changed edge on a chain from $x$ then meets the ordinary
cycle. This contradicts case 3. Thus only the ordinary word
occurs. If there are two matches for $P^k$, choosing independently
between them and appending the remaining copies gives at least
$2^{\lfloor m/k\rfloor}$ for every $m$. Moreover $m^{-1}\log M(P^m)$
has a limit, where $M$ counts all the matches. Indeed the limit
inferior is at least $k^{-1}\log M(P^k)$ for every fixed $k$
by the same concatenation, and $M(P^m)\le 2^{m(a+n)}$.

## Examples and limits

For $P=10$ the point is one and $q=1$. The ordinary cycle uses
only upward departures at one, attaining the maximum $f(1)$.
Equality forces the same cycle. For $P=1$ the point is $-1$
and $q=-1$, with the same conclusion on magnitudes. In a
different direction $P=11100$ has rational point $19/5$.
The $q=5$ shortcut orbit is $19,31,49,76,38,19$. The cycle
through one has one upward step and three halvings. It belongs
to the same component and its score is larger. The answer
is exponential even though both orbits are bounded.

At $q=1$ an additional ordinary cycle would likewise have a
strictly better relaxed cycle in its component, the one through
one. For each fixed word the integer question is easy to check
directly by testing $q=1$. The finite test leaves open the
existence of any other positive integer cycle and of any
escaping orbit.

See [[research/models_computation/relaxed_paths/period_prefixes|a finite prefix before the repetitions]]
for the more general alternative. These are research arguments.
The test for pure repetitions has had an independent reading.
