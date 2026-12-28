---
name: theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/_proof
desc: |
  Irredundant covers reduce to six tests. Two finite
  potential inequalities then charge every covered
  departure on the residue graph.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/_index|L15465]].
The [[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence/_index|certificate]]
uses integer arithmetic throughout.

## 1. From arbitrary primes to six tests

Take an odd unit $b$. Write $g=e+2s$ where $e=0$ if
$b\equiv1\bmod3$ and $e=1$ otherwise. Ignoring the missing
$s=0$ when $e=0$ does not affect coverage by periodic classes.
For a prime $p\ge5$ put $d_p=\operatorname{ord}_p(4)$.
Divisibility of the predecessor by $p$ either never occurs
or singles out one class of $s\bmod d_p$, since it means
$$
                          2^e b\,4^s\equiv1\pmod p.
$$
For $p=3$ use modulus nine in this congruence, with $d_3=3$.
Two cannot divide the predecessor.

Discard redundant classes from any cover of size at most
five. If $\ell^a$ is the exact power of a prime dividing
the least common multiple of the periods, at least $\ell$
classes have modulus divisible by $\ell^a$. Indeed, take
a point unique to one such class by irredundancy. Vary
only its last digit modulo $\ell^a$, holding the other
prime-power coordinates fixed. No lower-precision class
meets the resulting line. Each full-precision class covers
at most one of the $\ell$ points.

Here are the small orders used below. Factor $4^d-1$ and
retain only primes with exact order $d$, with nine replacing
the test at three.

| $d$ | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 12 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| test moduli | 5 | 7, 9 | 17 | 11, 31 | 13 | 257 | 19, 73 | 241 | 65537 |

No prime larger than five divides the period. If five divides
it, all five class moduli are multiples of five and must be
five by summing reciprocal densities. There are only two
available. If nine divides it, at least three moduli are
multiples of nine. With a class modulo two, restrict to
the opposite parity. There each multiple of nine covers
at most $1/9$ and the remaining class at most $1/2$.
Without a class modulo two the reciprocal sum reaches one
only for $9,9,9,3,3$, which is unavailable.

Thus the moduli divide three times a power of two. Some
are divisible by three since the five largest reciprocal
densities using only powers of two sum to at most $31/32$.
Consider two cases.

* Without a class modulo two, both classes modulo three
  are necessary. Otherwise the sum is at most
  $1/3+1/4+1/6+1/8+1/12<1$. On the remaining residue modulo
  three the largest three relative densities are $1/2,1/4,1/4$,
  coming from moduli $6,4,12$. All are needed.
* With a class modulo two, work on the opposite parity.
  At least three further moduli are multiples of three.
  Each such class meets only one residue modulo three. Within
  that residue and parity it covers either everything
  (modulus three or six), half (twelve), or at most a quarter.
  There is only one test of modulus twelve. If no further
  power of two occurs, each of the three residues needs a
  full class, since at most two classes can be spent on any
  residue. Otherwise there is one more power $2^j$, $j\ge2$,
  and exactly one class for each residue modulo three.
  If $j>2$ more than half the opposite parity remains,
  forcing all three classes to be full, against irredundancy.
  For $j=2$ the remaining half requires modulus three, six,
  or twelve in every residue.

Only the six tests dividing $Q$ remain. Conversely, a cover
by those six tests uses at most five essentially. If all six
are active, restrict again to the parity missed by modulus
two. Modulus four either does nothing or leaves one class
modulo four. In the latter case each of its three residues
modulo twelve needs just one of the four remaining tests.
In the former case modulus four can be dropped. The joint
period of the tests in $s$ divides twelve. The allowed gaps
in $[1,24]$ represent one whole period, as required.

## 2. The finite residue graph

Put $q=2^{12}-1=9\cdot5\cdot7\cdot13$. Let $A$ consist of
residues of $b\bmod q$ covered by these four tests. Let $B$
consist of the residues modulo $Q$ covered by the six tests
with the lifts of $A$ removed. To compute the sets, take
each subset of at most five tests. For each way of assigning
one class $j\bmod d_p$ to each selected test, check for
coverage of all twelve positions. For a covering assignment
solve $2^e b\equiv4^{-j}$ modulo each test, imposing also
$2^e b\equiv1\bmod3$ if nine is absent. Use both choices
of $e$. The constraints are exact on the selected tests.
There is no restriction on extra divisibilities. Lift each
result through its appropriate modulus and take unions.
This gives $|A|=24$ and $|B|=960$.

Allow both edges $v\to w=(3^k v+k)/2$ modulo $Q$, with
$k=0,1$ and modular division. Every positive shortcut
trajectory gives such a path. The mark at a departure needs
$k=1$ as well as the indicated residue. Define the adjusted
edge cost
$$
 d(v,k,w)=3-16\,{\bf1}_{k=1,\ v\bmod q\in A}
                    +p(v\bmod q)-p(w\bmod q).
$$
On the reduced graph modulo $q$, start $p$ at zero.
In each of 20 rounds replace each value by the minimum
of itself and the old values at its predecessors plus the
unadjusted costs. The certificate checks
$$
        -20\le p\le0,\qquad d(v,k,w)\ge0
$$
on all $2q$ edges. The same cost inequality holds modulo $Q$.

## 3. Paths between the additional marks

For any nonempty path from $x\in B$ to $y\in B$ beginning
with an odd departure, including $x=y$, the certificate gives
$$
                 \sum d\ \ge\ 16+h(y)-h(x),
                  \qquad -7\le h\le0 .                       \tag{1}
$$
It suffices to find the minimum for pairs admitting cost
below 23. For any path of such cost, split at the first edge
that raises total cost above 13, or the last edge if none
does. The prefix before the edge costs at most 13. The
suffix after it costs at most nine. For the crossing case
this uses integrality, since $22-14=8$.

Compute shortest paths for these two bounds by nonnegative
cost search. The forward search keeps the initial state
separate so that its first edge must be odd and a later
return can take either edge. The reverse search uses $2w$
and, if $w\equiv2\bmod3$, all three solutions to $3v=2w-1$
modulo $Q$. Join the searches by one edge. Every resulting
path is allowed, and replacing a prefix and suffix by
shortest ones never increases the cost. Thus the procedure
tests arbitrarily long paths, even with zero-cost circuits.

There are 362 ordered pairs with minimum cost $c(x,y)<23$.
Start $h$ at zero on $B$. In two rounds take the minimum
of each current $h(y)$ and all old $h(x)+c(x,y)-16$.
Check the range and (1) on every retained pair. These last
inequalities certify the potentials irrespective of how
many rounds produced them.

## 4. Telescoping

On an $H$-edge path let $C_A,C_B$ be the two counts of
marked departures. The total adjusted cost is at most
$3H-16C_A+20$. Between successive $B$ marks use (1), and
use nonnegativity elsewhere. The total is at least
$16(C_B-1)-7$, also valid with no $B$ marks. This proves
$16(C_A+C_B)\le3H+43$.

For a least miss $m$, every iterate is at least $m$.
The certificate checks that all starts through 32 reach
one by 70 shortcuts, so $m\ge33$. Let $J$ be the odd count
in the first $H$ departures. Then
$$
 m\le T^Hm\le m\,2^{-H}(3+1/33)^J,\qquad
                     (3+1/33)^5<2^8 .
$$
After one odd step all sites are prime to three. Counting
even the first odd site as a possible extra exception, the
upper limiting fraction of exceptions among odd departures
is at most $(3/16)\log_2(3+1/33)<3/10$.
