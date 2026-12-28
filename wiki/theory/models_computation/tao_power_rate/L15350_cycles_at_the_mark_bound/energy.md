---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/energy
desc: |
  Use 511 states to bound equal sums of four residues
  in the pair coordinates. The bound transfers through
  fixed intervening words to the original odd sites.
tags: []
sources: []
created: 2026-12-26T08:04:25Z
updated: 2026-12-26T08:54:43Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/energy

***

Continue the [counting proof](counts.md) with binary logarithms.
For a finite set $\mathcal A$ in a finite abelian group let
$E_4(\mathcal A)$ count ordered solutions of
$\sum_{i=1}^4 x_i=\sum_{i=1}^4 y_i$ in $\mathcal A$.
All eight entries may repeat. Put
$$
 a=928/1000,\quad b=43/1000,\quad A=\log(1/a),\quad B=\log(1/b),
 \qquad e=\frac{3B-7A}{5\theta},\quad c=\frac{A+(2\theta-3)e}{3}.
$$
The [integer check](evidence/util/energy.py) gives
$1<e<2$ and $0.073073<4c/7<0.073074$. For the logarithm bounds
reduce arguments above four by powers of two. On $1<x\le4$
put $v=(x-1)/(x+1)$. For $\ln x$ sum $2v^j/j$ over odd
$j\le87$ and bound the tail by $2v^{89}/(89(1-v^2))$.
Use outward quotients with the corresponding bounds for $\ln2$.

## The two letters

In the coordinate $w$ the two inverse maps are
$$
              w\mapsto8w/9,\qquad w\mapsto(128w-11)/27.
$$
All fractions with odd denominator have well-defined residues
modulo powers of two. With $n$ letters and $k$ long ones put
$h=3n+4k$, $r=2n+k$, $L=r\theta-h$. Each word specifies one
residue modulo $2^h$ by composing its inverse maps from terminal
value zero. The same residue results from any terminal fraction
of odd denominator. Different words of these counts have
different residues. After a common prefix the two possible
first letters give residues zero and seven modulo eight and the
prefix only multiplies differences by a power of two times a unit.

Denote this set of residues by $\mathcal A_{n,k}$. We prove
$$
 E_4(\mathcal A_{n,k})\le a^{-4(n-k)}b^{-4k},
 \qquad A(n-k)+Bk=ch-eL.                                      \tag{1}
$$
The identity is obtained by checking the two letters separately.
We give the finite certificate for the inequality.

### Prefix states

Keep the common final modulus $2^h$ fixed. For four prefixes
$\mathbf u=(u_1,\ldots,u_4)$ let $Q(\mathbf u)$ count solutions
with both $x_i,y_i$ from words beginning in $u_i$. Incompatible
prefixes give zero. For compatible prefixes let $h_i,r_i$ be
their binary widths and odd counts and put
$$
  D_i=a^{-\#P\text{ remaining}}b^{-\#R\text{ remaining}}.
$$
Consider tuples with $\max h_i-\min h_i\le6$. Write
$d_i=h_i-\min h_j$, $t_i=r_i\bmod2$. The state is the sorted
quadruple of $2d_i+t_i$, minimized lexicographically over the
choice of complementing all parity bits together. Enumerate all
sorted quadruples from $0,\ldots,13$ with first entry below two
and identify the two representatives by this rule. Sorting the
distinct states gives 511 indices starting at zero.

For a positive vector $M$ specified below we claim, at state $I$,
$$
                   Q(\mathbf u)\le (M_I/M_0)\prod_iD_i.
$$
Induct on $\sum_i(h-h_i)$. When all prefixes are complete, every
pair is fixed, all $r_i$ are equal and the state is zero. Otherwise
$h-\min h_i\ge3$ and every $d_i<3$ is nonterminal.

### Splitting the prefixes

Extend selected prefixes on the two sides separately by a short
or long letter, coded as $s_i,v_i\in\{0,1\}$. The two children
in the suffix coordinate start at zero and seven modulo eight.
The common prefix translations cancel in $x_i-y_i$ and the
multipliers are $2^{h_i}3^{-r_i}$. Divide the sum of differences
by $2^{\min h_i}$ and reduce modulo eight. Up to a common sign
the test is
$$
        \sum_{d_i<3}2^{d_i}(1+2t_i)(s_i-v_i)\equiv0\pmod8,
$$
since $3^{-r_i}\equiv1+2t_i\bmod8$. Complementing all parities
multiplies this sum by three modulo eight.

First split all positions with $d_i=0$. With partial sum $\Delta$
and next depth $d=1,2$, stop and keep a term if $8\mid\Delta$,
without restricting the remaining positions. This can overcount
and loses no actual solution. Discard if $2^d\nmid\Delta$.
Otherwise split both sides at all positions of depth $d$ and
update $\Delta$. An empty depth has a single choice. After depth
two keep exactly those terms with $8\mid\Delta$.

For a retained term let $\mathbf u_X,\mathbf u_Y$ be its extended
prefix tuples. Cauchy applied to the two histograms of four-term
sums bounds the term by
$\sqrt{Q(\mathbf u_X)Q(\mathbf u_Y)}$. Both tuples have smaller
total remaining width. Both still have spread at most six. If
the deepest position actually split was at depth $j\le2$, all
old positions through depth $j$ were split. Thus the smallest
new width is at least $\min h_i+j+1$ and the largest at most
$\min h_i+j+7$. This proves the required induction conditions.
Any unavailable child contributes zero.

Let $X,Y$ denote the child state indices, $\ell$ the number of
positions split, and $z$ the sum of both sides' long-letter bits
at those positions. Dividing out the parent factors, the required
inequality in row $I$ becomes
$$
       \sum_{\rm retained}\sqrt{a^{2\ell-z} b^z M_X M_Y}\le M_I. \tag{2}
$$
The sum can include unavailable choices since all terms are
nonnegative. To compute a child replace each split label $w$ by
$w+6+8s$ and toggle the low bit when $s=1$, using its own side's
bit $s$. Subtract twice the least depth, sort and minimize over
the parity toggle again. The rule commutes with permuting
indices and with the common parity change after normalization.

Start every entry at $10^{10}$. Replace all rows simultaneously
by their left sides in (2) with each summand rounded to its floor
plus one. This uses only the integer square root of
$928^{2\ell-z}43^z M_X M_Y$ followed by integer division by
$1000^\ell$ and addition of one. Take the vector after 640 rounds.
A further round, used as an upper bound for (2), has all entries
strictly smaller. The [check](evidence/util/energy.py) verifies
positivity, 511 rows, 2190 retained terms and minimum integer
slack 161802. This proves (2), and the empty prefixes give (1).

## Returning to the original residues

Take one of the frozen windows of the [path extraction](counts.md).
Every connector and every pure piece has fixed duration $H\ge0$
and length $J$. For one fixed word (including any switch
numerators) two realizations satisfy
$$
                       2^H\Delta x'=3^J\Delta x
$$
by subtracting their iterated equations. Thus they have one input
residue modulo $2^H$. This includes connectors of width zero.
For a pure piece the residue determines the word as well. The
first $H$ shortcut parities are determined by the input modulo
$2^H$ by iterating the two branches. The pair strings are
$110$ and $1101000$. A short letter followed by another letter
begins $11011$, whereas a long one begins $11010$. A final
single letter is distinguished by remaining width.

Remove the frozen last two pairs of a pure piece to obtain its
core. An empty core leaves the entire word fixed and gives a
singleton alphabet. A nonempty core
has width $h\le H-6$. At both ends of the core and all intervening
pair starts $x+5$ is divisible by sixteen by the gaps $12$.
Consequently $(x+5)/48$ has odd denominator and obeys the two
pair equations throughout the core. Reducing it modulo $2^h$
gives one of the residues in (1). This projection is injective
on the piece's input residues, since the core residue identifies
its word and the remaining letters are frozen. An equality of
two four-term sums modulo $2^H$ projects to an equality modulo
$2^h$ after adding the constants and dividing by 48. Thus (1)
also bounds the energy for the entire piece using its core counts.

For concatenation the energy is at most the product of the
energies. To see this, take a prefix with fixed duration $H$ and
length $J$ whose residue determines the prefix word, and a suffix
of width $l$. Reduce a full sum equality modulo $2^H$. For any
fixed eight prefix residues satisfying it, choose representatives
and write the full residues as these representatives plus $2^H t_i$.
The corresponding suffix residues are $3^J t_i+C_i$ modulo $2^l$
with possibly different constants. The constants are integral
by subtracting from one realized lift. The map in $t_i$ is
injective since $3^J$ is odd. The full sum condition prescribes
one difference of two four-term sums of the suffix residues.
Its count is at most the suffix energy by Cauchy on the sum
histogram. Also the full starting residue determines both
successive words by this same lift formula. Induction gives the
product estimate, even for a subset of all concatenations.

## Window bound

Write $g(t)=\inf_{v\ge t} F(v)$ for the future infimum of the
profile. Take a window starting at $t_i$ with $F(t_i)\le g(t_i)+\eta$.
Let $d_i=g(t_i+u)-g(t_i)$. The log gain on this entire window
is at least $m(d_i-\eta)+o(m)$. The connectors and frozen
tails together account for $o(m)$ total absolute duration and
length. Thus the cores have total width $mu+o(m)$ and total
gain at least $m(d_i-\eta)+o(m)$. By (1) and the product bound,
$$
 \frac1m\log\sqrt{E_4(\mathcal S_i)}
           \le 2cu-2ed_i+2e\eta+o(1).
$$
This is the estimate used in the [projection argument](projection.md).
