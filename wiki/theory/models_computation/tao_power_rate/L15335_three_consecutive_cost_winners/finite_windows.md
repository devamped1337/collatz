---
name: theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/finite_windows
desc: |
  Two rational cycles supply arbitrarily long strings of
  direct returns between successive integer cost winners.
  The gaps repeat 412 or 4212.
tags: []
sources: []
created: 2026-12-26T09:29:59Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/finite_windows

***

The [middle-value bounds](_index.md) concern permanent winners.
Here we show which ratios can already arise for the marks in
finite lists. A mark has an incoming direct even gap and an
outgoing direct gap of at least two.

Fix any number of desired extra winning returns on each end
of a finite interval. There are actual positive unit terminals
whose exact-depth winners have consecutive direct gap words
$412$ repeated arbitrarily often, including the required
extension on both ends. Likewise for $4212$. The $412$ words
make the ratio of two middle values separated by $l$ successive
mark intervals arbitrarily close to $(128/27)^l$ from below.
The $4212$ words make the ratio of two successive marked
middles arbitrarily close to $16/3$ from below. In either
case the sequence of marked middle values in the constructed
finite list decreases strictly in forward order for all
sufficiently large representatives.

## Two rational cycles

For an odd positive integer $c$ coprime to three, set
$G_c(b)=\operatorname{odd}(3b+c)$ on positive odd integers
$b$ coprime to three. Its gap is $v_2(3b+c)$. Use these cycles
with the indicated forward gap sequence.
$$
 \begin{array}{c|c|c|c|c}
 c & \text{cycle numerators} & \text{gaps}
   & \text{unit inputs checked} & \text{maximum steps} \\
 \hline
 101 & 89,23,85 & 4,1,2 &30&43\\
 431 & 491,119,197,511 & 4,2,1,2 &171&37
 \end{array}
$$
For $c=101$, no positive odd unit $b\le89$ off the cycle
feeds the cycle. For $c=431$, the only such input $b\le511$
is $461$, which reaches $197$ via $907$ in five shortcuts.
The aligned two returns $491\to119\to197$ take six shortcuts,
and $461\cdot2^6>491\cdot2^5$.

These two small classifications are reproducible with the
following complete prescription. For each odd $b$ in the
indicated range with $3\nmid b$, start at $b$, duration zero
and empty set of seen sites. Until reaching a cycle site or
a seen site, insert the site, add the gap and apply $G_c$.
Fail if unfinished after the indicated step count. The only
positive-length entry to the designated cycle in the two
runs is the one above. The [finite check](evidence/util/windows.py) verifies the
cycle gaps, the classification and the parent tests below.

For each target $b$ on the designated cycle, any inverse list
of rational units under the formal rule
$$
              b\longmapsto(2^g b-c)/3
$$
stays positive as long as all numerators are integral and
prime to three. To see this, a positive numerator encountered
so far feeds the cycle. Above the largest cycle numerator
positivity of every parent is immediate. In the smaller range,
the only targets with a possible nonpositive parent are $23$
for $c=101$ and $119,197$ for $c=431$. At $23$ the gaps one
and two respectively give a noninteger and $-3$, which fails
the unit condition. At $119,197$ only gap one needs attention,
giving a noninteger in both cases. Induction proves positivity.
Every integral parent is odd and follows the displayed gap
exactly since its target is odd.

At any prescribed depth ending on the designated cycle,
the aligned cycle segment strictly maximizes the product
of $1+c/(3b)$ over departures. Indeed before first entry
all off-cycle departures exceeding the largest cycle
numerator contribute strictly less than their aligned
cycle departures. The only possible smaller off-cycle
departure is $461$ in the second example. If present
it is followed by $907$ and entry at $197$, so replace
both factors together by the larger product from $491$
using the displayed duration comparison. After entry
the actual and aligned paths coincide, by injectivity
on the cycle backwards from the endpoint. Equality forces
the entire cycle segment.

## Transfer to positive integer terminals

Let $b_0$ be the first displayed cycle numerator, $r$ the
cycle length, $L\ge1$, and $d=rL$. Put $y_*=b_0/c$.
Take any positive odd integer
$$
                     y\equiv y_*\pmod{3^{d+1}}.
$$
Reduction of a rational with denominator prime to three
uses the modular inverse. In particular $y$ is a unit.
At any length $k\le d$, an inverse gap list at $y$ is
legal precisely when it passes the integral unit numerator
tests at $y_*$. Indeed each step removes one power of
three from the congruence and there remains at least one
power at the final numerator. The target in the rational
model is $b/c$, so the parent numerator is exactly
$(2^g b-c)/3$. The preceding argument supplies positivity
for these numerators. In the integer model positivity
of an integral parent is automatic.

For a fixed inverse list of length $k$ and duration $h$,
the offset $y-3^k x/2^h$ is independent of the terminal.
For inverse gaps $g_1,\ldots,g_k$ it equals
$$
           \sum_{i=1}^k 3^{i-1}2^{-(g_1+\cdots+g_i)}.
$$
Thus the comparison of offsets at $y$ is identical to
that at $y_*$. There the reward is the terminal divided
by the terminal minus that offset, positive and strictly
increasing with it. Its factorization on numerators is
the product just maximized. Consequently all the exact
winners through depth $d$ are precisely the successive
integer inverse images using the cycle word backwards.
In particular the forward gaps across the list are $L$
copies of the stated word. No passage from a finite to
an infinite winner is used.

The start at depth $i$ is affine in $y$, with slope
$2^{h_i}/3^i$. Slopes are distinct across depths, so for
large enough representatives all the sites are distinct.
This also supplies the extra distinct return needed by a
finite middle test whenever the required return is inside
the chosen window. Taking a longer window gives arbitrary
fixed margins on both ends. A finite example for word
$412$ at three copies has source $10464997$ and terminal
$98221$. For word $4212$ at two copies they are $1408645$
and $35257$, respectively.

## Consequences and scope

A repeated $412$ marks just the start of each full word
after its preceding two. Across one word the forward
formula is $Q=(27P+89)/128$. Across $l$ words,
$$
                P=89/101+(128/27)^l(Q-89/101).
$$
For fixed $l$, $P/Q$ increases to $(128/27)^l$ as
$Q\to\infty$. No bound on a segment ratio of the form
$C K_0^l$ with $K_0<128/27$ and constant $C$ can hold
for all these finite winner lists, even with any prescribed
fixed number of adjacent winning returns added to each end.

In a repeated $4212$ the first two departures of each
interior word are marked. The first ratio is
$P/Q=(16Q-1)/(3Q)\to16/3$. The next intermark segment
has word $212$, with limiting ratio $32/27>1$. Thus
the marked values decrease strictly for large enough
representatives, and no other marked value in that list
intervenes. For any $B<16/3$ with $B>1$, choose successive
marked middles $P>Q$ with $P>BQ$, then $Q<X<P/B$.
The interval $[X,BX)$ has no marked value in that list.
This excludes reducing the band factor by arguments using
only these finite lists with a fixed amount of continuation.

Neither construction rules out a stronger conclusion for a
permanent orbit. Such a conclusion would need additional
information.
