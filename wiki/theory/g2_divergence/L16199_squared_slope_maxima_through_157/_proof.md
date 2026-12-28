---
name: theory/g2_divergence/L16199_squared_slope_maxima_through_157/_proof
desc: |
  Bound all rivals of one by their first arrival dates and their
  routes through 53. Control the omitted sources by parity counts
  and thirteen rounded inverse rows.
tags: []
sources: []
created: 2026-12-27T11:47:20Z
updated: 2026-12-27T11:47:59Z
---

# theory/g2_divergence/L16199_squared_slope_maxima_through_157/_proof

***

For
[[theory/g2_divergence/L16199_squared_slope_maxima_through_157/_index|L16199]]
we use the native mass identity (2), its tail bound and the parity coding
in
[[theory/g2_divergence/L16197_reverse_competition_and_path_length/_proof|L16197, §§1 and 2]].
All references to §2 are to that proof. The
[[theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence/_index|finite computation]]
compares the enumerated mass at 1 with an upper bound for every rival. Its
analytic error bound covers all other sources, even those that never enter
the enumerated range.

All logarithms are binary except $\ln$. On the positive integers the
shortcut $T$ halves even $x$ and sends odd $x$ to $(3x+1)/2$. Write $X$ for
the positive odds, $g(x)=v_2(3x+1)$, $Fx=T^{g(x)}x$, $\theta=\log 3$ and
$\beta=\theta-1$. Use the standalone operator
$$
 T_2 f(y)=\sum_{g\ge1:\ 2^gy\equiv1\ (3)}9\,4^{-g}f((2^gy-1)/3),\qquad
 B_m=T_2^m1,\qquad P_m(y)=B_m(y)/y^2.
$$

Use $G_m$ for the sum of gaps through $m$ odd departures and $A_m$ for the
corresponding product of $a(x)=3x/(3x+1)$. Each source $x$ contributes
$A_m^2/x^2$ at $F^mx$.

## 9. Exact maxima and the omitted mass

For an exact value formula at the winning label $y_m$, set $B_0=1$ and for
$i\ge1$, $d=3^{i-1}$ use
$$
 B_i(y)=\frac{9}{1-4^{-2d}}\sum_{\substack{1\le g\le 2d\\2^gy\equiv1\pmod3}}
 4^{-g}B_{i-1}((2^gy-1)/3).
$$
Then the maximum is $B_m(y_m)/y_m^2$. Indeed $2^{2d}\equiv1\pmod{3d}$ by
successive cubing starting with $4\equiv1\pmod3$. Corresponding parents
agree modulo $d$, so §2 gives this geometric summation. The verifier
compares values by rigorous bounds and does not expand these large rational
numbers.

For depths 1 through 46, propagate all odd starts through 8191, storing
current odd site and total gap. At each site sum $9^m/(4^{G_m}y^2)$ over
its arrivals. The exact comparison gives a gap greater than $1/16382$
between the claimed partial winner and every rival, covering the whole
omitted mass by §2. The winner is 1 at 1 through 13 and 41 through 46. At
14 through 40 it is $F^m(27)$, including 445 and 167 at dates 17 and 18,
and 5 at 40. At depth 85 the same computation with starts through 32767
makes 53 a maximizer of the truncated mass, strictly beating 1. The omitted
mass matters there.

### 9.1. First arrivals

Set $C=7\cdot2^{29}-1=3758096383$. For each odd start through $C$ store the
first odd date $t$ at 1, its shortcut duration $g$, and a bit for passage
through 53 including the initial label. At 1 use the zero record. The low
six bits hold $g-\lfloor101t/64\rfloor$, nine bits hold $t$, and the
highest bit holds the flag. Every field is checked before storage. The
compression makes no assumption about convergence times.

Through 65535 do ordinary odd steps until the first drop below the start
and concatenate the earlier record. For larger starts use consecutive
batches of odd indices $i$ for $x=2i+1$. With initial batch index $L$,
iterate each until its index is below $L$, then concatenate the earlier
record. The flag is inherited in these batches. Here is why no interior
passage through 53 or 1 is lost.

For odd $b<2^{16}$ iterate shortcuts from $b$, storing the current $v$, odd
count, time $s$ and multiplier numerator $a=3^{J_s}$. Stop when $s=15$ or
the state is odd and $a<2^s$. On a large input $y$ of this residue the
result is
$$
 v+(a\,2^{16-s})\lfloor y/2^{16}\rfloor
$$
by §2. Each odd departure before the stop has $a\ge 2^s$ at its own date,
so its actual state is at least $y$ by positivity. Strip any remaining
factors of two at the output. The next odd state is inspected or covered by
the cached record. In the scalar fallback at or above the vector cutoff,
all odd departures are at least $2L+1$. Thus first arrival and the bit are
correct by induction. The odd count cap forces failure on unresolved
descent.

All vector work is integral on a 64-bit NumPy installation. The table is
used for $y<2^{53}$. Since $T(z)+1\le(3/2)(z+1)$ for both parities, the
output is below $2^{62}$ using $(3/2)^{15}<512$. The positive intermediate
product fits too. For positive output $v$ the low bit $v\mathbin{\&}(-v)$
determines the valuation by a lookup modulo 67 with distinctness checked
through exponent 62. Each block uses at least one odd step and at most
$15+62$ shortcut steps. Before the count cap can trigger, at most 512
blocks have been taken, so the accumulated duration fits the 16 low bits of
the temporary code. The high fields are accumulated in signed 64-bit
integers. Larger starting states of blocks use Python integers. The final
histogram has at most $(C+1)/2$ counts in any bin. All additions to entry
totals below are guarded by integer bounds.

The full enumeration gives $1879048192$ starts in 8771 nonempty bins with
maximum first date 394. Write $H_t$ for the sum of $9^t4^{-g}$ at date $t$
and $J_t$ for its flagged part, zero outside the histogram. Thus the
enumerated root mass is
$$
 R_{-1}=0,\qquad R_m=H_m+(9/16)R_{m-1}
$$
by the gap-two return. All symbols in this section are local.

### 9.2. Splitting rival paths by their last branch

If an enumerated start arrives at $y\ne1$ at date $m\ge1$, let $r$ be the
positive remaining odd time from $y$ to 1. Its first date is $t=m+r$.
Undoing the remaining clock multiplies its contribution to $H_t$ by
$A_r(y)^{-2}$. All remaining departures are distinct odd units modulo three
greater than 1, since any odd output is a unit, and repetition would
prevent first arrival. Let $K_r$ be the product of $a(u)^{-2}$ for the $r$
smallest such units $5,7,11,13,\ldots$. This bounds the multiplier since
$a$ increases.

When $r\ge2$, the bit is common to all arrivals at $y$ since $53\to5\to1$
forces its date to be $t-2$. For a flagged trajectory use instead $K'_r$,
the factors for 5 and 53 times the product over the $r-2$ smallest other
units greater than 1 visiting 53 before 1. These units are read from the
small cache and their supply through 65535 is checked. Thus a valid bound
$W_{m,t}$ is $H_tK_1$ at lag one and otherwise
$$
 W_{m,t}=\max\{(H_t-J_t)K_r,\ J_t K'_r\}.
$$
Use zero if $H_t=0$. For $41\le m<139$ we add the entire bound $1/(2C)$ to
the maximum of $W_{m,t}$ over $t>m$.

### 9.3. A survival bound beyond the cutoff

For $m\ge139$ split omitted starts $x>C$ by whether they enter $[1,C]$ at
an odd date $1\le j\le k=13$. On failure to enter, use all shortcut
parities of length $l=26$ beginning with one. For each word let
$$
 u=\min_{0\le i\le l:\ J_i\le k} 3^{J_i}2^{-i}.
$$
At every tested date the state exceeds $C$. Indeed if even it is followed
by an odd state no larger, at odd index $J_i$ (the number of odd departures
so far). By the affine formula it is less than $3^{J_i}(x2^{-i}+1)$. For
instance each offset term after dividing by $2^i$ is at most
$3^{J_i}2^{s-i}$ for some $s<i$, and the geometric sum is less than
$3^{J_i}$. Hence $x>(C-3^k)/u$. These starts belong to a progression of
spacing $2^l$ by §2. Over such a progression above $B>0$ the reciprocal
squares sum to at most $B^{-2}+2^{-l}/B$ by separating the first term and
integrating. Therefore the surviving mass is bounded by
$$
 S=\sum_{\rm words}\left(\frac{u^2}{(C-3^k)^2}+\frac{u}{2^l(C-3^k)}\right).
$$
The verifier counts prefixes by the pair $(\min(J_i,k+1),u)$ using the
running minimum. It starts with $(0,1)$ and forces the initial parity.
Counts add on equal pairs. Later transport only decreases weights.
Equivalently, setting $v=2^{26}u$ gives $\sum v=320861957613828$ and
$\sum v^2=13110829555472659406736$ over the words. Thus
$S=(D\sum v+\sum v^2)/(2^{52}D^2)$ for $D=C-3^{13}$.

### 9.4. Entry charged to a single date

For the other starts introduce the auxiliary first-power row
$$
 D_0=1,\qquad D_j(z)=\sum_{g\ge1:\ 2^gz\equiv1\ (3)}3\,2^{-g}D_{j-1}((2^gz-1)/3).
$$
This depends only on the residue modulo $3^j$ and extends by that recursion
to all integer residues, including even arguments. For positive odd targets
it is the sum of slope products on the reverse fiber by induction.
Immediately before first entry into $z\le C$ at odd date $j$, let the
parent be $v>C$ with gap $g$. From starts $x>C$ its mass is at most
$D_{j-1}(v)/(Cv)$, since $x^{-2}A_{j-1}^2\le A_{j-1}/(Cx)$ and $A_{j-1}/x$
is the slope product divided by $v$. The next transport costs at most
$a(v)=3v/(2^g z)$. Thus in units of $C^{-2}$ the bound for this parent is
$$
 \frac{3C}{2^gz}D_{j-1}(v).
$$
Let $g_0$ be least positive with $2^{g_0}z>3C$ and let $w=2^{g_0-1}z$.
Every actual $g\ge g_0$. Replace the coefficient by $2^{g_0-g}$ and sum all
compatible gaps. By shifting the index to $g-g_0+1$ this gives $2D_j(w)/3$.
Allowing redundant paths only increases the bound.

If these starts reach a nonroot rival at $m$, the first date to 1 is again
a single $t=m+r$, and the cached first date $t(z)$ from $z$ equals $t-j$.
Therefore charge that rival at most
$$
 E_t=\frac2{3C^2}\sum_{j=1}^{13}\ \sum_{z\le C,\ z\in X:\ t(z)=t-j}\widehat D_j(w(z))
$$
with any upper tables $\widehat D_j\ge D_j$. A rival not reaching 1 has no
such contribution. Only $t>m\ge139$ is used, so only $t(z)\ge127$ need be
included. In the implementation the totals at smaller dates may be
incomplete and are unused. All dates with nonzero relevant entries are at
most $394+13$.

For clarity, at modulus $d=3^j$ let $f(s)=3\widehat D_{j-1}((s-1)/3)$ if
$s\equiv1\pmod3$, zero otherwise. Starting at the constant $\max f$, repeat
40 times the update
$$
 R(s)\gets\tfrac12\big(f(2s\bmod d)+R(2s\bmod d)\big)
$$
rounded **up** to multiples of $2^{-18}$. The geometric sum
$\sum_{g\ge1}2^{-g}f(2^gs\bmod d)$ satisfies the same unrounded recursion
and is bounded above at initialization. Monotonicity gives the upper table
by induction from $\widehat D_0=1$. This needs no convergence tolerance.
Scaled entries never exceed $2^{18}3^{13}$. The doubling of $z$ stops with
$w\le3C$, and the program checks that even adding the largest scaled charge
for every retained label to the largest accumulated total fits signed 64
bits. The thirteen upper tables are independent of the source batch. One
can form them once and add the charges in batches, using the same overflow
check per addition.

### 9.5. Exact comparisons

For $139\le m\le157$ the certified rival bound is
$$
 S+\max_{t>m}(W_{m,t}+E_t).
$$
It includes absent rivals by taking zero for the maximum term if needed.
The ceilings in units of $10^{-15}$ of $S$ and of the largest computed
entry table total are 19173 and 2225 respectively. Thus even their separate
upper bounds sum to less than $1/(2C)$. For comparison the one-step
survival term $3/(8C)$ alone exceeds $99000$ such units. The computed
maximum of the entry bound occurs at $t=140$ and equals
$2059378104009/925583830149869252706304$. The table need only be complete
for $t\ge140$.

| Depth | Floor of enumerated root | Ceiling of rival bound including tail | Lag attaining bound | Floor of difference |
|---:|---:|---:|---:|---:|
| 85 | 122240150 | 109324094 | 2 | 12916056 |
| 123 | 2369974 | 920529 | 2 | 1449446 |
| 124 | 1931097 | 1140938 | 1 | 790159 |
| 140 | 292666 | 155789 | 1 | 136878 |
| 149 | 98017 | 83809 | 1 | 14209 |
| 153 | 71443 | 51857 | 11 | 19587 |
| 155 | 62412 | 51269 | 9 | 11143 |
| 156 | 61457 | 50928 | 8 | 10530 |
| 157 | 56443 | 50553 | 7 | 5890 |

For each $41\le m\le157$ compare $R_m$ with the stated rival bound.
It suffices to maximize over $m<t\le407$ because all subsequent
$W_{m,t}$ and $E_t$ vanish. Any source omitted from $R_m$ only adds
nonnegative mass at 1 if it arrives there. All comparisons use the exact
fractions before display rounding. The
minimum certified difference over 41 to 157 occurs at 157. The lag in the
table belongs to an upper bound and does not identify the actual runner-up.

Thus 1 is the unique global maximizer at every depth from 41 through 157,
including the reversal at 85. The first comparison covers depths 1 through
40. The certificate gives no conclusion about maxima beyond 157.
