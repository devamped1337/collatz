---
name: research/models_computation/relaxed_paths/period_prefixes
title: "How much can a finite prefix change the count?"
desc: |
  A finite prefix can create exponential growth even with
  a rigid repeating tail. A finite graph separates exponential
  growth from eventual polynomials on residue classes.
tags: []
sources: []
created: 2026-12-27T00:15:30Z
updated: 2026-12-27T00:15:30Z
---

# How much can a finite prefix change the count?

***

Write $M(W)$ for the number of relaxed words with the same
counts and affine map as the binary word $W$. A zero means a
halving $D$, a one the pair $UD$, with $U(z)=3z+q$ for an odd
integer $q$. A relaxed word allows $U$ also at evens and may
end in $U$. The number $M(W)$ is independent of $q$ since the
counts and offset determine the affine map. For $a$ upward steps,
$d$ halvings, and $f_j$ halvings before the $j$th upward step,
the map and offset are
$$
           (3^az+qC)/2^d,\qquad C=\sum_{j=1}^a3^{a-j}2^{f_j}.
$$

Given finite binary words $B,P$ with $P$ nonempty, the following
two possibilities for $M(BP^m)$ can be distinguished effectively.

* It agrees eventually with a polynomial in $m$ on each residue
  class modulo a fixed integer.
* Its logarithm has a positive lower linear bound.

The same alternative holds for every prefix length of the
infinite word $BP^\infty$ as the length tends to infinity.
Apply the test separately to each final partial period by
rotating $P$ and extending $B$. The counts in between are
bounded by the two adjacent whole-period counts, since
ordinary continuation preserves a match.

## The first integer

Put $d=|B|$, $k=|B|_1$, $n=|P|$, and $a=|P|_1$, with the
subscript one denoting the number of ones. If $a=0$, the
offset stays fixed, bounding every nonnegative $f_j$ in a
match. Only the available number of trailing halvings grows.
The count stabilizes.

For $a>0$ use the [[research/models_computation/relaxed_paths/periodic_words|test for pure repetitions]].
If the repetitions give exponential growth, so does appending
them to $B$. Otherwise use the signed denominator $q$ from
$$
           \frac{C(P)}{2^n-3^a}=\frac{x}{q},\qquad
           x>0,\quad \gcd(x,q)=1 .
$$
Write $\epsilon=\operatorname{sgn}q$,
$\theta=\log_2 3$, $g=\epsilon(n/a-\theta)>0$.
The pure test has excluded any positive-excess simple cycle
in the positive component of $x$. For a walk with $A$ upward
steps and $D$ halvings, the excess is $E=\epsilon(aD-nA)$.
The component consists of positive integers $z$ with
$2z+q>0$, $3\nmid z$, and residue in the orbit of $x$
under multiplication by two and three modulo $|q|$.
The exclusion uses the same partially verified reachability
input as the pure test.

The word $BP^m$ sends the rational
$$
                \xi=(2^d x-qC(B))/3^k=u/3^s
$$
in lowest terms to $x$. Its denominator is odd. On such
rationals, halving is legal when the numerator is even.
An illegal halving would give a reduced even denominator
that persists under both operations. Thus any word with
the required counts taking $\xi$ to $x$ is legal, and is
a match by the affine formula. In particular $BP^m$ is
ordinary, since $UD$ is legal only at odd numerators.
Hence $\xi\ne0$ since zero is fixed under ordinary steps.
Also $\gcd(u,q)=1$.

Cut each match just after its $s$th upward step, at the start
if $s=0$. An upward step before the cut removes exactly one
factor three from the denominator. The numerator before the
cut is nonzero, so the number of successive halvings there
is bounded at each node. This gives a computable finite list
of cut prefixes. From any resulting integer $z$, after $e$
halvings, we need a walk to $x$ with
$$
 \begin{aligned}
    A&=k-s+ma,&D&=d-e+mn,\\
    E&=E_*=\epsilon(a(d-e)-n(k-s)).
 \end{aligned}                                                    \tag{1}
$$
Every site of the walk is in the required residue orbit,
by the formula for a suffix ending at $x$.

## The exceptional cut at zero

For $q<0$, every successful walk after the cut has $2z+q>0$
at each site. Below this threshold positive sites can only
decrease, and nonpositive sites remain nonpositive.
For $q>0$, a visit to zero requires $q=1$ by the residue
condition. Here zero has no nonzero integer predecessor, so
it must be the cut itself. Moreover the period must follow
the cycle through one, since this cycle has strictly larger
score than any other ordinary cycle at $q=1$.

A zero cut gives exponential growth. Wait at zero by halving,
then take $U$ to one. Reserve $UD$ at the end if $x=2$.
On each block of eight upward steps from one take
$$
                       (UD^2)^4,\qquad U^3D^3UD^4
$$
in either order. Both parts return to one. The block saves
one halving relative to two per upward step. Use as many
blocks as possible, filling any remaining upward count by
$UD^2$. The initial wait supplies the rest of the halvings.
It is nonnegative for large $m$ since $D-2A$ is fixed and the
number of blocks grows linearly. The two orders differ at
their second letter. For example $B=0011$, $P=10$ gives
$\xi=-4/9$ and a cut at zero by $UU$. Thus a prefix can
turn a unique match on every power into exponential growth.

## Bounding the graph for a nonzero cut

Assume from now on that zero is absent. For a positive walk
from $v$ to $w$ we have
$$
 E/a=\epsilon\log_2(v/w)+\sum_{U\text{ at }t}\big(f(t)-g\big),
 \qquad f(t)=\epsilon\log_2(1+q/(3t)).
$$
Choose $M>\max f$ and $K$ with $f(t)\le g/2$ for $t>K$,
over positive integers with $2t+q>0$. Every positive simple
cycle used lies in the indicated component, since it has
an upward step, after which all sites are prime to three.
Thus its excess is nonpositive. Negative sites can occur only
for $q>0$. On an entirely negative part the corresponding
formula for magnitudes uses factors $1-q/(3|t|)<1$.
A negative cycle has strictly negative excess. The only
possible crossing is one upward step from $-q/3<t<0$, with
excess $-n$.

For a simple path from $z$ to $x$ these formulas give
$$
                           E/a\le L-gA/2
$$
with a computable $L\ge0$. At most $K$ upward inputs are
small and positive. Allow $KM$ for them, plus an upper
bound on the endpoint term for the positive part starting
at $z$ or one of the finitely many crossing outputs.
For a negative initial part add $\log_2|z|$. The crossing
costs $n/a>g/2$ when $q>0$. The same estimate holds on any
simple cycle with $L=KM$.

Erase simple cycles until a simple path remains. Its excess
lies in $[E_*,aL]$. Each erased cycle has excess in
$[E_*-aL,0]$. The inequalities bound $A$ on the simple path
and separately on each cycle. Their excesses then bound $D$.
Use strict outward roundings throughout. Enumerate bounded
simple paths from $z$ and bounded nonempty cycle words.
For each cycle the only candidate starting site is
$qC/(2^D-3^A)$. Check integrality and the legal steps.
Keep the resulting vertices in the allowed sign ranges
and residue orbit, including the endpoints. Draw every
legal edge between retained vertices. This finite graph
contains every solution of (1) and still has no cycle of
positive excess.

## Counting on the graph

Let $R$ be the maximum excess on any simple path in the
graph, including paths of length zero. Adjoin to a vertex
the running excess in $[E_*-R,R]$ and the upward count
modulo $a$. The interval suffices since erasing cycles in
a prefix or suffix can only increase its excess. Trim to
vertices on routes from $(z,0,0)$ to $(x,E_*,k-s\bmod a)$.
Count by upward steps. When $A$ has the value in (1), the
excess fixes the number of halvings.

If a strongly connected component has two internal edges
from the same vertex, complete each to a closed walk. Both
have positive upward counts divisible by $a$, as a nonzero
integer cannot return by halving alone. Take powers with
equal counts. The two walks differ at the first edge.
Inserting independent choices between fixed entrance and exit
paths gives exponential growth on an arithmetic progression
of $m$. Appending ordinary laps fills the bounded gaps.

Otherwise each cyclic component is just a directed cycle.
There are finitely many routes through the components.
Each gives a generating function in the upward count equal
to a monomial times factors $(1-t^j)^{-1}$, one per cycle
encountered, with $j>0$ the number of upward steps on a lap.
Replacing the denominators by $1-t^J$ for a common multiple
$J$ and expanding gives eventual polynomials on residue
classes. Taking the coefficients prescribed by (1) and
summing over the finite set of cut prefixes preserves this
form. This proves the test.

## Scope

This is a research argument. It applies when a period and
prefix are given. It cannot assume an unknown ordinary orbit
has such a description.
