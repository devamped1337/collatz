---
name: theory/g2_divergence/L16172_two_windows_for_escape/_proof
desc: |
  On an escape the total logarithmic correction is small
  enough to force two bits on separate phase intervals. Every lap
  contradicts one of them by irrational rotation. Edited orbits
  show which exact edge hypotheses the test requires.
tags: []
sources: []
created: 2026-12-27T10:45:17Z
updated: 2026-12-27T10:45:17Z
---

# theory/g2_divergence/L16172_two_windows_for_escape/_proof

***

For [[theory/g2_divergence/L16172_two_windows_for_escape/_index|L16172]] we
use
[[theory/g2_divergence/L16170_excess_over_all_components/_proof|the joint budget]]
to control the error on an escape and
[[theory/g2_divergence/L16171_complexity_of_carry_words/_proof|the separation estimate]]
in Appendix B of
[[theory/g2_divergence/L16171_complexity_of_carry_words/_index|L16171]] for a
deadline after entering a cycle. The
[[theory/g2_divergence/L16172_two_windows_for_escape/evidence/_index|finite checks]]
test individual phases and modified rules.

Write $\lg=\log_2$, $\theta=\lg 3$, $\beta=\theta-1$. On positive integers the
shortcut $T$ halves evens and sends odd $x$ to $(3x+1)/2$. Write $x_t=T^t x$.
Every orbit either repeats and is eventually periodic, or visits each integer
at most once and tends to infinity. Call the latter escape. Futures which
meet, allowing different dates, form a component. This is an equivalence
relation by determinism. All members of a component have the same alternative.

For $r\ge1$ integral put $K_r(t)=rt+\lfloor r\lg(x_t/9)\rfloor$. Set
$c(x)=\lg(1+1/(3x))$.

Let $t_j$ be the successive dates of odd departures, indexed from zero, and
$y_j=x_{t_j}$. Each even step keeps $K_r$ fixed. At odd $x$ the real
expression inside the floor, including $rt$, advances by $r(\theta+c(x))$.
Thus the odd increment at resolution one is either one or two.

For $r=1$ write the increment as $1+D_j$, $D_j\in\{0,1\}$. For start $x$ use
$$
 u_j(x)=\{\lg(x/9)+j\theta\},\quad
 I_0=[0,1/64),\quad I_1=[1/2,1/2+1/64).
$$
A start escapes if and only if for both bits $b$ and every $j\ge0$,
$$
                    u_j(x)\in I_b\quad\Longrightarrow\quad D_j=b. \tag{2}
$$
There is also an exact limit, using no repetition check, valuation threshold
or test of height growth,
$$
 \lim_{m\to\infty}\frac{64}{m}
 \sum_{x=1}^m\frac{1}{x(x+1)}
 \sum_{j=0}^{m-1} D_j(x)
       \big({\bf1}_{I_1}(u_j(x))-{\bf1}_{I_0}(u_j(x))\big)
   =\sum_{x\ {\rm escaping}}\frac{1}{x(x+1)} .                  \tag{3}
$$
All positive starts have bounded orbits exactly when the left side vanishes.
The weights sum to one by telescoping. There is no density assertion.
There is no uniform deadline for the failure of (2) proved here.

Write $J_t$ for the number of odd departures before $t$ and $C_t$ for their
sum of $c$. We use two inputs from
[[theory/g2_divergence/L16170_excess_over_all_components/_index|L16170]]. We need
the bound (1), which gives $C_t<0.386$ on escape, and the following identity
(4), obtained by multiplication.
$$
 \lg(x_t/x)=\theta J_t-t+C_t,\qquad
 K_r(t)=\lfloor r\lg(x/9)+r\theta J_t+r C_t\rfloor .           \tag{4}
$$

## 5. Drift, records, and the binary criterion

### 5.1. Balances on every escaping window

On an escaping interval of $t$ shortcuts with $j$ odd departures, let $b$
denote the number of $+2$ jumps at resolution one. Write $x,x'$ for its first
and last states, $u=\{\lg(x/9)\}$ and $C$ for its correction. Equations (1)
and (4) give
$$
 b=\lfloor u+\beta j+C\rfloor,\qquad
 -1<b-\beta j<1.386,\qquad
 0\le\lg(x'/x)-(\theta j-t)<0.386.                              \tag{15}
$$
Thus the fraction of double jumps among odd departures tends to $\beta$
uniformly in all such windows as $j\to\infty$. At resolution $r$ the error of
total advance from $r\theta j$ lies in $(-1,1+0.386r)$. For prefixes along any
one escape $\theta J_t-t\to+\infty$. If along a subsequence
$\lg(x_t/x)/t\to v$, then
$$
 0\le v\le\beta,\qquad
 J_t/t\to(1+v)/\theta,\qquad b/t\to\beta(1+v)/\theta .
$$
The upper bound uses $J_t\le t$ and the lower bound uses escape. In particular
subexponential escape would have odd density $1/\theta$ with an unbounded
positive excess in the count. Equality in the upper speed bound as a limit
would require $o(t)$ even departures. An eventually all-odd tail is impossible
since $x+1$ would multiply by $3/2$ forever. The formulas do not exclude zero
speed or a limiting density one of odd departures.

Among the first $t$ shortcuts let $R_t$ count strict new height records after
the start, and put $H_t=\max_{0\le i\le t}x_i$. Only an odd departure can make
a record. Its contribution to the increase of $\lg H$ is at most
$\beta+c(x_i)$. Consequently
$$
       (\lg(H_t/x)-0.386)/\beta\le R_t\le J_t .
$$
A more precise count for records of the **octave** $\lfloor\lg(x_i/9)\rfloor$
is its running maximum minus its initial value, since it increases only by one
on a double jump. This count lies between $\lg(H_t/x)-1$ and $\lg(H_t/x)+1$.
For the union of one ray per escaping component, the number of odd visits
below $Y$ is at most $b_s(4Y)^s$ by $c(x)\ge1/(4x)$, using
$\ln(1+u)\ge u/(1+u)$ and $\ln 2<1$. The same holds for all shortcut visits
below $Y$ with a factor $1/(1-2^{-s})$ by grouping even sites $2^k y$ with
their next odd $y$ and summing the bounds at $Y/2^k$. In particular
$H_t\gg (1+t)^{52/51}$, giving $R_t\ge(52\lg(1+t)/51-\lg x-O(1))/\beta$. This
is a maximum or sorted-visit estimate. A late drop below a previous record
need not obey a chronological polynomial lower bound. These explicit exponents
are not proposed as improvements on earlier asymptotic image estimates.

For a finite climb on an arbitrary orbit (4) remains exact with its actual
$C$. Section 2 of the budget proof bounds the high unit part with the stated
endpoint terms when the lookaheads stay above the floor. The separate estimate
(9) in
[[theory/g2_divergence/L16171_complexity_of_carry_words/_proof|the carry proof]]
has no lower bound on the sites. Repeating a small cycle can give unbounded
cumulative $C$.

### 5.2. The two phase intervals

At odd index $j$ subtract the integer part of $\lg(x/9)+j\theta$ from the real
lift. The current value is $u_j(x)+C_{t_j}$, the next one
$u_j(x)+\theta+C_{t_{j+1}}$. On escape both corrections are below $0.386$. On
$I_0$ the current floor is zero and the next is one since
$$
        3/2<\theta<102/64,\qquad 1/64+102/64+0.386<2 .
$$
On $I_1$ the current floor is zero since $1/2+1/64+0.386<1$, and the next is
two. These are exactly (2). Initial halvings do not change the fractional
phase.

For completeness, irrational rotation by any $\alpha$ visits an interval with
limiting frequency its length from every initial phase. Putting $m+1$
multiples in $m$ equal cells and taking differences gives arbitrarily small
nonzero $h=\|q\alpha\|$. In steps of length $q$ each block of
$\lfloor1/h\rfloor$ points is a grid in one orientation with spacing $h$ and a
remaining circular gap between $h$ and $2h$. On any interval its count differs
from length divided by $h$ by at most four, by cutting at the first point of
the grid. Split the original dates into residues modulo $q$, then into these
blocks. For fixed $q$ the final partial blocks are negligible in the limit and
the frequency error is $O(h)$. Let $h$ tend to zero. This proof works on any
fixed arithmetic progression of indices by using its step times $\alpha$.

A bounded orbit is eventually periodic, so $D_j$ is eventually constant on
each residue class of the odd period. Both intervals are visited infinitely
often in each class by the preceding result. In fact, once on a lap of odd
period $p$, failure occurs within $O(p^{63})$ further odd steps. Apply
pigeonholing to $p\theta$ with 256 equal cells to find $1\le q\le256$ with
$0<h'=\|qp\theta\|<1/256$. The grid of $\lfloor1/h'\rfloor$ points at stride
$qp$ has largest gap below $2/256$, so it meets both intervals while the
actual bit is constant. Appendix B gives $1/h'\ll p^{62}$. Thus (2) fails, and
the average contrast in (3) for this start tends to zero. On escape it tends
to one after multiplication by 64. For a cutoff $X$, the total contribution
from $x>X$ is bounded in absolute value by $64/(X+1)$ by telescoping the
weights. Take the limit on the finite head and then $X\to\infty$ to prove (3).
The phase memberships can be decided without transcendental evaluation by
normalizing $x3^j/9$ to $[1,2)$ and taking the 64th power. No assumption about
the existence or number of nontrivial cycles enters the test.

## 6. Examples under modified rules

The numerator error on an edge $x\to z$ is $2z-(3^e x+e)$, where $e$ is input
parity. Set
$$
 R(x,z)=\frac{2z}{3^e x+e},\qquad
 A(x,z)=|\lg R(x,z)|.
$$
As in Section 1 of
[[theory/g2_divergence/L16170_excess_over_all_components/_proof|the budget proof]],
$A$ is the absolute discrepancy after averaging over a uniform floor shift for
this edge. Integrality is a separate condition. Each string of digits below
gives successive odd gaps, computed by valuation. The rational examples use
reduced fractions with odd denominator.

| Law | Checked examples | Scope of the deductions |
|---|---|---|
| $3x-1$ | $1,5,17$ give $1,12,1112114$ | Odd numerator error $-2$. A negative correction reverses the direction of the floor change in the carry proof and the lower side of (15). |
| $3x+5$ | $19,1$ give $113,3$ | Error $4$. At 1 the excess $3-\theta$ exceeds one. The native descent and debit tables do not transfer. |
| $3x+7$ | $5,7$ give $13,2$ | Error $6$ despite equality modulo six of the offsets. At 5 the defined $c$ is too small. |
| Odd-denominator rationals | $1/17,19/5$ give $25,113$ | $R=1$ exactly. Positive integer membership fails, as does the integer interval count across grids. At $1/17$ even the odd shortcut growth exceeds two. |
| $5x+1$ | $1,13,17$ give $14,115,133$. From 7 the first 513 shortcut sites are distinct. | Error $2x$. The increment can be three, for example at $x=15$ where $T_5x=38$. The factor $(1+\sqrt5)/(2\sqrt2)$ in the analogous parity count exceeds one. No divergence claim follows from the trace. |
| Relaxed 445 relation | Native $445,668,334,167$ and alternatives $83,41$ | The rounded odd alternatives violate exact division. Multiple choices also invalidate determination of a suffix from a site. |
| One-site $T_M$ control | The trap is at $m=10^{12}+3$. The native start reaches 1 after 162 shortcuts. The trap fixes $m$. | The trap has error $-m-1$. Its coarse increment is one, with no actual height gain. Any changed positive target gives $R\ne1$. |

For the 445 test the native gap is 3. The relaxed successors are successive
rounded halvings of 167. For three concrete realizations use first images
$668,664,656$ respectively and change $167\to250$ if visited, otherwise
following the native map after the first step. Each returns in 27 dates with
17 odd and 10 even departures. The single numerator errors are respectively
$-2,-8,-24$. The first realization changes a later edge. The unedited edge to
167 has zero error.

For an infinite edited orbit take $Q=-1,m=2$, or $Q=2^s w$ with $s\ge0$ and
$w$ odd positive divisible by three, $m=2^{s+1}$. On odd $x\ge5$ prime to three with
$x+1=mu$, choose
$$
                F_Q(x)=T(x)+Q\,{\bf1}_{u\ {\rm odd}} .
$$
Use this rule along a selected forward chain, leaving other sites native. The
next label is ready again because $T(x)+1=3mu/2$ and the edit corrects the
missing half modulus when $u$ is odd. For $Q=-1$ the two choices $T(x)$ and
$T(x)-1$ have residues $2$ and $1$ modulo three. For positive $Q$ each output
agrees with $T(x)$ modulo $Q$ and is prime to three since $3\mid Q$. Growth is at
least $4x/3$. Edits recur infinitely since an edit-free tail would force $x+1$
to keep multiplying by $3/2$ in the integers. Thus there are genuine escaping
controls from arbitrarily high initial sites. The numerator error is $2Q$ at
each edit. The choice $Q=-1$ gives offset $-1$ there.

For the positive congruence construction, among $T(x)+kQ$, $0\le k<m$, exactly
one has an $s$-step native image congruent to $-1$ modulo $m$. The first $s$
bits are fixed and the image varies with odd slope $3^{J_s} w$ by the parity
lifting argument in Section 1 of the budget proof. This checks the linking
operation as well as the chain. The verifier tests 216 links and 37 chains of
128 steps, observing 2,267 edits. The mathematical escape assertion uses the
induction above.

The unshifted clock alone misses some edits. On each chain sufficiently high
up, the increments are still one or two, and the absolute phase errors
relative to rotation by $\theta$ are summable by geometric growth and the
bounded offsets. The double-jump density among odd departures is still $\beta$
by telescoping. In fact a positive-$Q$ chain started sufficiently high can
pass both windows in (2), since the total positive correction using offsets
$1$ or $1+2Q$ can be made arbitrarily small. The parity residue count fails on
that tail, where distinct integers have identical all-odd parity sequences. At
a single edit the phase-averaged discrepancy detects what a coarse bit can
miss. A path reaching the fixed trap stays there. A change at one site
on a simple escape occurs at most once, leaving an escaping suffix of the
original map.

Thus a combined diagnostic for a proposed positive integer law is to first
require zero $A(x,z)$ on **every** edge and then apply (3). The first
condition requires an identity at every height. It excludes every edited law
above, while membership excludes the rational grids. For the original shortcut
the zero-limit question is precisely boundedness of every orbit. No part of
the argument uses foreign cycles as counterexamples to a divergence theorem.
The rotation facts, word tilting for odd affine multipliers, and combinatorics
of weighted paths can hold more widely than the full set of hypotheses.

## Finite phase tests and remaining question

At resolution one on the first 21 odd steps from each odd start through 8,191,
whenever the correction through the next odd arrival is below $193/500$, the
verifier checks the forced bit if the phase is in a test interval. There are
1,160 zero and 1,146 one probes. Raising the ratio of actual to homogeneous
height to power 500 implements the comparison.

Finite tests cannot show that every start eventually fails (2). The unresolved
step in this approach is to rule out an integer path obeying the two forced
windows forever. The small description of the clock alone leaves the odd gaps
unknown, and the edited chains show why ignoring exact arithmetic cannot
resolve that step.
