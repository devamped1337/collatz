---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_proof
desc: |
  Read the zero costs between permanent winners and
  intersect the two possible continuations with the
  ternary past at a minimum. An adjacent exchange
  excludes balanced schedules at every period.
tags: []
sources: []
created: 2026-12-26T07:17:36Z
updated: 2026-12-26T08:54:43Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_proof

***

For the [claim](_index.md) we use the adjacent comparison
and fourth-return exclusion of [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]] to get the tiling.
The remaining arguments on this page use only the two blocks.
The [period argument](period.md) uses the minimum bound below.
A separate [counting proof](counts.md) starts from the same
cost table and allows small positive total cost.

## Equality gives the tiling

Write $x_j$ for the permanent winners and $\ell_j$ for
the increments of their shortcut labels in [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]].
A direct step has $\ell_j=g(x_j)\in\{1,2,3,4\}$ and
$Sx_j=x_{j+1}$. A switch has $\ell_j=-t<0$ and
$0<x_{j+1}-3\cdot2^t x_j\le2^t$. Write $e_j$ for the mark
indicator. Set $d_j$ to zero, one or five according as
the arrival is direct even, direct odd or a switch.
The slack at this step is
$$
       D_j=3+5e_j-2\ell_j-d_{j+1}+d_j .
$$
The rule for marks and the exclusion of direct gaps
three and four after an odd arrival give the table
$$
 \begin{array}{c|ccccc}
  d_j\backslash\ell_j & 1&2&3&4&-t\\ \hline
  0 & 0&4&1&0&2t-2\\
  1 & 1&0&&&2t-1\\
  5 & 5&4&1&0&2t+3
 \end{array}
$$
All entries are nonnegative. Their sum along the actual
list of steps in one period is $5M-2s+3r$ since the
increments sum to $s$.

At equality a switch would require $t=1$ and an even
arrival. Then $x_{j+1}=6x_j+1\equiv3\bmod4$ by oddness.
The next step would be a direct one or a switch, both
strictly costly in the last row. Thus every step is
direct. By periodicity the winners trace the cycle in
this component and the last row is absent.

Now each one is followed by a two, and every two follows
a one. A four must follow an even gap. If two fours were
consecutive, the fourth-return exclusion of [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]]
applied to the pattern $a,4,4$ with $a$ even would give
$a=2$ from a source one modulo three. But a zero-cost
two follows an odd arrival, so its source is two modulo
three. This rules out consecutive fours. Every four
therefore starts $412$, and the remaining pairs are $12$.

## Pair coordinates

Index the cycle at every start $x$ of a pair $12$. Each such site follows a two or four, so $x\equiv1\bmod 3$. The two gaps give $9x+5\equiv8\bmod16$, hence $x\equiv11\bmod16$. Therefore
$$
          w=(x+5)/48
$$
is a positive integer. In this part $w$ always denotes this coordinate. Use $P=12$ when no four follows this pair, and $R=124$ when a four follows it. This moves the four to the preceding pair. The two transitions, with their domains on the integer coordinate, are
$$
   P(w)=9w/8\quad(w\equiv0\bmod8),\qquad
   R(w)=(27w+11)/128\quad(w\equiv47\bmod128).
$$
Indeed $12$ gives $(9x+5)/8$, and appending four gives $(27x+23)/128$. The congruences follow by requiring the new coordinate to be integral. Conversely on these domains the gaps are exact. The first two are forced by $x=48w-5$. On the second branch the output after the four is odd. Thus the pair equations give an equivalent positive integer cycle problem. The transitions are disjoint in the forwards direction. In reverse their images are respectively $0\bmod9$ and $10\bmod27$, also disjoint.

Each $12$ strictly increases the odd source, so at least one four occurs. A minimum cannot follow a one, which increases its source, or a two, which ends a strictly increasing pair. It follows a four and starts a pair. Write $w_0=(m+5)/48$. Then $w_0\equiv10\bmod27$, so $w_0\ge10$. Its predecessor in pair coordinates is $47+128(w_0-10)/27$.

## Forward paths and their minima

Use the two maps also without closure. Write $U$ for the partial
map with branches $P,R$ and $A_j$ for the set of positive integers
with an infinite forward path and at least $j$ steps of past.
Thus $A_j=U^j(A_0)$, and each $A_j$ maps injectively into itself.

Along any edge, divisibility by eleven is invariant. Work either
with $z=w$, or on the multiples of eleven with $z=w/11$. The short
branch stays unchanged. The long branch in the two cases is
$R_c(z)=(27z+c)/128$, with $c=11,1$ respectively. For an arrival
by this branch, the new coordinate and its predecessor have the form
$$
 z_0=A+27v,\qquad z_{-1}=V+128v,\qquad v\ge0.
$$
Here $(c,A,V)$ is $(11,10,47)$ or $(1,23,109)$, since
$27V+c=128A$ and $0<V<128$. Thus $R_c$ is available exactly at
$V\bmod128$. Division by eleven preserves precisely the legal
edges on multiples of eleven.

Take $z_0$ to be a minimum of its whole forward path. For a prefix
of $i$ pairs with $j$ long steps, any lower bound $z_0\ge L$ gives
$$
     9^i(27L+11)^j\ge(9L)^j\,2^{3i+4j}.
$$
Indeed each short ratio is $9/8$ and each long ratio is at most
$(27+11/L)/128$. The product is at least one. With $L=1$ the first
long step cannot occur before step 12, counting from one. The
first eleven short steps require $8^{11}\mid z_0$. With $L=2^{33}$
the first six long steps have earliest possible positions
$15,29,43,57,72,86$ under this test.

### Binary continuations

The [minimum calculation](evidence/util/minimum.py) stops at the
first prefix of binary width at least $H$, where the width is
three per short step and seven per long step. List the increasing
positions $i_1,\ldots,i_k$ of long steps through the cut. In addition
to the growth test above require
$$
             v_j=3i_j+4j-7<H,
$$
the width just before long step $j$. At $H=275$ the sixth is
impossible because $3\cdot86+24-7=275$. Every list, including the
empty one, gives one leaf. Fill the unspecified positions with
short steps up to length $n$, where
$$
    n=\max(i_k,\lceil(H-4k)/3\rceil),\quad i_0=0,\qquad
    H\le h=3n+4k\le H+6.
$$
This includes every admissible prefix, with some possible extra
ones. Explore all lists by appending each allowed further position.

Write $2^h z_n=Fz_0+N$ with $F=3^{2n+k}$. For the prefix through
the last listed position keep just its additive numerator, initially
zero. Appending long step $j$ multiplies this numerator by
$3\cdot9^{i_j-i_{j-1}}$ and adds $c\,2^{v_j}$. Multiply by
$9^{n-i_k}$ for the final short run. These are precisely the two
affine recursions after clearing powers of two.

Solve for the least nonnegative residue
$$
    v\equiv-(AF+N)(27F)^{-1}\pmod{2^h}.
$$
Set $z=A+27v$, $x=(Fz+N)/2^h$. All integral trajectories with
this prefix, even without the arrival restriction, start at
$z\bmod 2^h$ since $F$ is odd. For $c=11$ the unrestricted search
through $2^H$ therefore needs only the least positive such value
$z-2^h q$, $q=\lfloor(z-1)/2^h\rfloor$, when this is at most
$2^H$. Its endpoint is $x-Fq$.

### Past restrictions

For a minimum reached by a long step use both coordinates, requiring
$48z_0-5\le 2^b$ and at least $\lceil d/2\rceil$ earlier steps
before its predecessor. The possible residues of that predecessor
modulo $3^d$ lie in
$$
 C_d=P(C_{d-2})\cup R_c(C_{d-3})\pmod{3^d},\qquad
 C_i=\{0\}\quad(i\le0).
$$
Use modular inverses of powers of two. Each last letter erases
two or three digits of the required precision, so the available
past suffices. Computing throughout modulo the final $3^d$ changes
no required digit.

Now the integer parameter in the arrival must be $v+2^h t$ with
$t\ge0$. It is at most $T=\lfloor(2^b+5-48A)/1296\rfloor$.
Skip $v>T$. Otherwise sort $2^{-H-7}C_d$ modulo $3^d$ once and
scan from
$$
       y=2^{-H-7}(V+128v)\bmod3^d
$$
in cyclic order. Every allowed lift has a key at forward displacement
$D=2^{h-H}t$ from $y$, since the predecessor changes by $128\cdot2^h t$.
Stop at $D>(T-v)/2^H$, a bound below $3^d$. Retain displacements
divisible by $2^{h-H}$ and test the endpoint $x+27Ft$.

Both searches try the two exact domains from their endpoints until
the first failure. A continuation through 64 further steps would
fail the calculation. The columns below count unrestricted endpoints
for $c=11$, then keys inspected before the divisibility test and
endpoints retained after it for each translation. The last column
is the maximum further length in **each** of the three searches.

| $H$ | $d$ | $b$ | Keys per translation | Leaves per translation | Unrestricted | Inspected, $11$ | Retained, $11$ | Inspected, $1$ | Retained, $1$ | Most further |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 156 | 30 | 200 | 5842 | 3750 | 2388 | 1396 | 902 | 1449 | 910 | 4 |
| 275 | 51 | 345 | 2143648 | 7947554 | 5934817 | 7206357 | 5382494 | 7208971 | 5384177 | 8 |

The second row suffices for all claims. Every infinite path has
a least future value, so the unrestricted test gives $w>2^{275}$
throughout $A_0$.

Take an infinite path from index zero and any $i\ge134$. Choose
the first $j\ge i$ giving the minimum from $i$ onwards. If $j>i$,
its arrival is long. It has at least 26 steps before its predecessor,
so $48z_j-5>2^{345}$. If $j=i$, trace the consecutive short steps
back to the last long arrival at $l$, or to zero if none. Then
$z_l$ is a minimum from $l$ onwards. If $l\ge27$ the same test
applies. Otherwise $i-l\ge108$, so $9^{108}\mid z_i$ and
$48\cdot9^{108}-5>2^{345}$. Thus $48z_i-5>2^{345}$ in all cases.
This proves both assertions for $A_{134}$, including the stronger
one on multiples of eleven. Every tiled cycle has unlimited past,
and its minimum is at a pair start.

## Balanced schedules at every period

This argument uses neither the minimum calculation nor
a bound on $r$. The schedule of $P,R$ on a least period
is primitive. Otherwise the sites of a shorter repeated
block would form a periodic orbit under its strictly
increasing affine map, hence all coincide. The deterministic
gaps would repeat at a smaller odd period. A constant
schedule is impossible since $P$ increases and $R$ fixes
only $11/101$.

Write $n$ for the number of pairs and $k$ for the number of
$R$ steps. Then $r=2n+k$, $s=3n+4k$. A schedule acts by
$w\mapsto(3^r w+N)/2^s$. Integer closure requires
$D=2^s-3^r$ to divide $N$, where $D>0$ follows from
multiplying the actual positive odd return equations.
Now
$$
   P(R(w))=(243w+99)/1024,\qquad
   R(P(w))=(243w+88)/1024.
$$
Two schedules differing only by an adjacent exchange
have numerators differing by eleven times powers of two
and three. For an exchange across the cut, rotate both
schedules first. Since $D$ is prime to six, simultaneous
integer closure requires $D\mid11$. This is impossible
because $D$ is five or seven modulo eight.

Suppose the schedule is cyclically balanced. If
$c=\gcd(n,k)>1$, then intervals of length $n/c$ have
integer average count $k/c$. Balance forces all these
counts to coincide. Subtracting consecutive counts gives
period $n/c$, a contradiction. Otherwise take
$1\le h<n$ with $kh\equiv1\bmod n$. The mean count over
length $h$ has fractional part $1/n$. Exactly one interval
has count one above all the others. Subtracting consecutive
counts shows that rotation by $h$ changes just two adjacent
letters. The two schedules come from the same integer
cycle, contradicting the exchange calculation.
