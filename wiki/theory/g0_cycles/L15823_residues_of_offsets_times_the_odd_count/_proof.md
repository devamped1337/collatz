---
name: theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/_proof
desc: |
  Translate an interval attaining the discrepancy and
  compare a short progression to a complete grid.
  Combine the resulting displacement with a congruence
  and a lower bound for a logarithm form.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/_proof

***

Use the notation of the [statement](_index.md) and
let $b_i$ be the departure parities.

## Translating an interval

For a nonconstant cyclic binary word put
$$
       \Delta=\max_I\left|\sum_{i\in I}(b_i-K/A)\right|>0,
$$
over all cyclic intervals. For any offset $l$ with $d$
disagreements and $d>0$ there are coprime $b,q$ with
$$
     1\le q\le 2A/\Delta,\qquad
     |ql-bA|\le 2Ad/\Delta.                                    \tag{5}
$$
In fact let $Q=\lfloor\Delta/(2d)\rfloor$. If $Q=0$,
take $q=1$ and the nearest integer to $l/A$ for $b$.
Otherwise take $1\le q\le Q$ with
$|ql/A-b|\le1/(Q+1)$, by the shortest circular gap
among the multiples from zero through $Q$ of $l/A$
modulo one. If two multiples agree take their positive
index difference. Reduce the fraction if necessary.
This gives the displacement bound of (5).

Take an interval attaining $\Delta$. Translating by
$l$ changes its count by at most $d/2$, since there
are just $d/2$ changes in each direction on the circle.
Translating by $v$ dates changes its count by at most
$\|v\|_A$, by moving one date at a time. Every possible
translate, in units of one lap, lies within
$$
                \frac{1}{2q}+\frac{1}{Q+1}\le\frac{3}{2q}
$$
of one of the shifts $jl/A$, $0\le j<q$. Indeed the
points $jb/q$ form the complete grid and the error is
at most $j/(q(Q+1))$. Thus the count on any translate
differs from the chosen count by at most
$q d/2+3A/(2q)$. Its average over all translations is
its share of the total weight. Consequently
$$
        \Delta\le q d/2+3A/(2q)\le\Delta/4+3A/(2q).
$$
This proves (5).

## Height on an integer cycle

We have $0<\eta=A-\theta K<1$ by [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]](1a).
For the minimum $z$ the sum of the corrections over
the lap gives $\eta\le K/(3z\ln 2)$, so (1) implies
$\log z\ll\log A$. Go from the minimum to the maximum.
The gain at the mean odd frequency is nonpositive, the
corrections sum to at most $\eta$, and the centered
count on this interval is at most $\Delta$. It follows
that $H\ll\log A+\Delta$.

For this nonzero $l$ we have $d>0$ and $dH\ge A$ by
[[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/_index|L15822]]. Hence $X=A/H\le d$. If $\Delta$ is at least
a sufficiently small fixed multiple of $H$, (5) proves
(2). Otherwise $H\ll\log A$. Here $dX\ge X^2\gg A$,
so we may use $q=1$ and round $l/A$. We also have
$X\gg1$ in all cases since $\Delta\le A$.

## Multiplication by a near odd count

Let $r=ql-bA$ from (2), and take $v$ with $|v|=V$
and $v=al\bmod A$. Then
$$
                       h=(ar-qv)/A\in\mathbb Z .
$$
If $r\ne0$, (1) gives $|r-\theta h|\gg |r|^{-w}$.
Indeed for $0<|h|\le2|r|$ change signs together if
needed and apply (1). For $h=0$ or $|h|>2|r|$ the
estimate holds directly. But
$$
   A|r-\theta h|
       \le |A-\theta a||r|+\theta q V
       \ll R|r|+q V.
$$
Using (2) gives
$$
           A\ll |r|^w(R|r|+qV)\ll X^{w+1}d^w(Rd+V).
$$
If $r=0$ and $V>0$, $A$ divides the nonzero integer
$qv$, so $A\le qV\ll XV$. This too gives (3).

With the finite-place rational Subspace Theorem, (1)
of [[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/_index|L15822]] gives $X=o(d)$ uniformly. This proves the two
little-oh conclusions for (2). Substitution in (3)
gives
$$
                R d^{2w+2}+V d^{2w+1}\gg A
$$
with the ratio of the left side to $A$ tending to
infinity. This is (4). Just using $X\le d$ gives the
constant lower bounds.

## Inverses and the common divisor

At an inverse offset take $V=1$. The smaller scale
in (4) is then $(A/R)^{1/(2w+2)}$. There is a positive
integer coprime to $A$ in any interval of
$4^{\omega(A)}+1$ consecutive positive integers,
where $\omega$ counts distinct prime factors.
Inclusion-exclusion gives an error at most $2^{\omega(A)}$
from the prediction using the fraction of units, and
that fraction is at least $2^{-\omega(A)}$. Since the
product of $j$ distinct primes is at least $j!$,
$4^{\omega(A)}=A^{o(1)}$. This proves the assertion
about the least unit at or above $K$.

For $a=K$ use $R=1$ in (4). If $V$ is at most a fixed
multiple of $A^{1/(2w+2)}$ and positive, both scales
are at least a fixed multiple of $A^{1/(2w+2)}$.
For $g=\gcd(A,K)$, applying (1) at $A/g,K/g$ gives
$$
                1>\eta\gg g^{w+1}K^{-w},
       \qquad g\ll A^{w/(w+1)}.
$$
On the stated congruence $0<V=g$ since $0<K<A$
and $g$ is a proper divisor of $A$. Thus the second
scale in (4) is $\gg A^{1/((w+1)(2w+1))}$ and the
first is even larger. The congruence is solvable by
the definition of $g$. This completes the proof.
