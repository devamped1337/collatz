---
name: theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/_proof
desc: |
  Pair each ascending odd run with its merger. Track the
  two old paths separately, then condition on the odd
  part of the source plus one to count maximal outputs.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/_index|statement]].
A multiple of three has only its double as predecessor.
Each odd multiple with all its successive doublings thus
forms a chain with at most one attachment to the units,
even after a height cut. Removing these chains preserves
all connections among units. All minima below are taken
among units.

## 1. Births and peaks

At insertion a unit $x$ has a lower incoming arrow
precisely if $x\equiv2\bmod3$ and $x\not\equiv5\bmod9$.
These conditions make $(2x-1)/3$ an odd unit. The
outgoing arrow is present exactly when $x$ is even.
Listing the cases gives $B,U$ in (a).

Along odd steps the quantity $x+1$ is multiplied by
$3/2$, so the first even site from $b$ is $P(b)$.
It has both arrows. Conversely, from any $u\in U$
follow the smaller odd unit predecessor as long as
possible. The sites strictly decrease to an odd unit
with no such predecessor, a birth. This gives the
inverse bijection. Since $a(b)\le\log_2(b+1)$, the
claimed height bound follows.

Every minimum was born isolated. In a merger the
larger minimum stays connected to a smaller site from
that insertion on. It can never be returned a second
time. This proves injectivity, since marks are distinct.

## 2. The path in a component

At any cut follow forward arrows to a directed cycle
or the first arrow out of the cut. The outcome, keeping
the exit arrow itself, is constant along every retained
edge and hence throughout a component. The last site
before exit must be odd. Tracing backwards along its
smaller odd predecessors gives a unique birth already
present whose peak is pending. Conversely each such
birth gives an exit by the first missing edge of its
increasing odd run.

Induct on the insertions. An isolated birth starts a
one-vertex path. A single arrow changes neither the
birth set nor the processed matching. At $u=P(b)$
the first component, with minimum $m$, has its path
ending at $b$ by the induction hypothesis. There are
three possibilities.

* If $m<n$, the arrow $b\to n$ appends the entire other
  path, including its mark if present.
* If $n<m$, the arrow $b\to m$ closes a permutation
  cycle. The path from $n$ stays unchanged.
* If $m=n$, the half-height site already belongs to the
  first component. It flows to the exit at $u$, so the
  insertion creates a directed cycle. The arrow from
  $b$ goes to the new mark. This includes $u=2$.

The first two insertions preserve the exit or the
directed cycle on the half-height side. This proves
the finite assertion.

Now take the minimum of a full component. Its path
can only extend, since it is never the larger minimum.
A pending peak is processed at a finite height. Thus
the path continues indefinitely on distinct births
unless it reaches a mark. Any given birth of this
component is joined to the minimum at a finite height
by a finite path of edges. If off the path from the
minimum there, it is already on a completed permutation
cycle. Similarly a directed cycle, if present, is joined
to the minimum at a finite height and forces a mark.
Every mark arose from a directed cycle.

The path from one ends immediately with the mark at
two. In its full component every other birth is on a
permutation cycle. Membership in that component is
equivalent to reaching one, since reaching one is
constant along edges. Under the hypothesis in (b),
a birth $y>1$ missing one is the least unit of its
component, so its path cannot return to $y$.

## 3. Half-height and the loss at other outputs

For $a(b)=1$ and $b>1$ the peak $(3b+1)/2$ precedes
$2b$. Thus $b$ is still isolated just before the
peak, while the half-height is below $b$. This gives
$\sigma(b)=b$.

For $a(b)\ge2$ the least possible birth is $7$, whose
half-height is $13$. All others have $b\ge13$ and
$$
 2v+1\ge9(b+1)/4,\qquad v>b,\qquad v\equiv4\pmod9.
$$
If $v\equiv3\bmod4$ then $v$ is a birth and its own
peak exceeds $2v$. Before $2v$ the inserted part of
its ascending run is isolated from the rest. The only
possible predecessors of those odd sites are the
preceding odd site when present and doublings at least
$2v$. Thus $n=v>b\ge m$, giving an append.

Otherwise an even $v$ already connects to $v/2$.
For $v\equiv1\bmod4$ the even site $(3v+1)/2<2v$
connects it to $(3v+1)/4$. Thus $n\le(3v+1)/4$,
which suffices on an append. For any ordinary output
in these cases,
$$
 d\le\max\{b,(3v+1)/4\}\le (8v-5)/9<v.
$$
The second inequality uses $9(b+1)\le4(2v+1)$ and
$5v\ge29$. This proves (1) and (2).

On an append put $A=v+1/2=(3/2)^{a(b)}(b+1)/2$.
For $d=v$ one has $d+1=A+1/2$. Otherwise
$d+1\le3A/4+7/8$. In both cases
$$
 \frac{d+1}{b+1}
 \le \frac{(3/2)^{a(b)}}2
     (3/4)^{\mathbf1_{\{d\ne v\}}}
     \left(1+\frac7{6b}\right).
$$
Multiplication and $\ln(1+x)\le x$ give (3).
The sources are distinct since each append joins
disjoint paths, and every permutation cycle requires
a closing arrow. Their reciprocal sum is at most
the harmonic sum through $r$.

## 4. Fixed lengths

The initial condition $b\in B$, $a(b)\ge2$ restricts
$b$ to $3\bmod4$ and a set of classes modulo nine.
By the Chinese remainder theorem its limiting binary
law at any fixed precision is uniform on $3\bmod4$.
Thus $a=k$ has probability $2^{1-k}$ for $k\ge2$,
and given this value $t=(b+1)/2^k$ is uniform on
odd classes at each binary precision.

By (1) the output equals half the peak exactly when
$3^k t\equiv7\bmod8$. One of four odd classes works.
Writing $t=t_0+8j$ in that class, $v$ progresses by
$4\cdot3^k$ as $j$ increases by one. Any initial
ternary restriction leaves $j$ uniform modulo each
fixed power of two. Thus $v$ is again uniform on
$3\bmod4$ in binary precision and lies in $13\bmod18$.
This calculation can be iterated for any fixed list
of valuations, since each finite binary test pulls
back to a finite test at the previous step.

To sum over the lists, first stop when a valuation
exceeds $K$. For fixed $K$ the limiting fraction
stopped at any specified step after previous successes
with valuations at most $K$ is at most $2^{1-K}$,
by summing those finitely many preceding lists. The
total omitted upper density is at most $r2^{1-K}$.
Letting $K$ grow proves (d).

Finally the two congruences on $y$ are compatible,
as their moduli have greatest common divisor two.
They imply $y\equiv7\bmod36$. Define $b_i$ by the
formula in (d). Each $b_i+5$ is divisible by
$2^{3(r-i)+2}$. Hence $b_i\equiv3\bmod4$ throughout
and $a(b_i)=2$ for $i<r$. Substitution gives
$P(b_i)=2b_{i+1}$. Starting at $y$, (1) now proves
inductively that these are the claimed outputs.

Before $P(y)$ the only possible extra attachment to
the run $y,Ty$ is $2y$, since $2Ty>P(y)$. But
$2y\equiv5\bmod9$ has no odd unit predecessor and
$4y>P(y)$. The minimum is still $y$. This argument
does not control later attachments through the
doublings of earlier sites.
