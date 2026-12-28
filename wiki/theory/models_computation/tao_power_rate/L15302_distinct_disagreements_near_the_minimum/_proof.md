---
name: theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/_proof
desc: |
  Replay a binary partition on affine numerators, separate
  all odd departure sites by range or congruence, and keep
  both branches at each permitted strict subtraction.
tags: []
sources: []
created: 2026-12-25T05:55:03Z
updated: 2026-12-25T05:55:03Z
---

# theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/_proof

***

This proves [[theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/_index|L15302]].
The two path constructions use integer and rational inequalities
checked by the [replay](evidence/main.py). A finite descent
input enters only in Section 3.

## 1. Paths on binary classes

Write $T(2u)=u$, $T(2u+1)=3u+2$. Count time in shortcuts $T$.
At a marked time first subtract two, without advancing time,
then apply $T$. A mark is allowed only at an odd site congruent
to five modulo six. Starting with $y$, use the following six
possible marks. A row $(t,d,b)$ prescribes the site
$x=(dy+b)/2^t$ immediately before subtraction. The letters
D and E in this table are labels, separate from the two sets
in the statement.

| Mark | $t$ | $d$ | $b$ |
|---|---:|---:|---:|
| A | 1 | 3 | 1 |
| B | 4 | 27 | 23 |
| C | 4 | 27 | $-13$ |
| D | 7 | 243 | $-5$ |
| E | 12 | 6561 | $-4615$ |
| G | 20 | 1594323 | $-1494181$ |

The certificate in the program lists 43 pairs $(n,a)$,
each prescribing a path through time $n$ on the class
$y\equiv a\bmod 2^n$. The mark lists are empty, A, B, AC, AD,
ACE, and ACEG on respectively 14, 13, 1, 2, 9, 3, and 1 classes.
The empty list includes the even class, which we discard after
checking coverage. Distinct rows differ modulo the smaller
modulus and $\sum 2^{27-n}=2^{27}$, so the rows cover exactly
once.

Here is the finite reduction. Start with $d=1,b=0$. At time
$t<n$ the current expression $(dy+b)/2^t$ differs from its
value at $a$ by a multiple of $d2^{n-t}$. This fixes parity.
At a mark the program checks $3\mid d$, so it fixes the residue
modulo six as well. Check the row against the table, record
its triple, and replace $b$ by $b-2^{t+1}$. This records the
departure for the subtraction. The new value is still odd.
For every odd shortcut record the triple at its input, including
any change just made. Update
$$
 (d,b)\longmapsto(3d,3b+2^t)
$$
on odd inputs, leaving $(d,b)$ alone on even ones, and
increase $t$ by one. These operations prove the formulas on
each entire class by induction. Each subtraction meets (1)
by testing the two affine inequalities at $10^6$ and on their
slopes. In particular the substituted inputs stay positive.

There are at most 17 odd shortcuts per row and at most four
subtractions. In every row the terminal coefficients satisfy
$$
 1000d<963\cdot2^n,\qquad
 0<1000(d\cdot10^6+b)<963\cdot10^6\cdot2^n.
$$
Thus the terminal is below $.963y<m$ for $y\in I$, since
$.963R<1$. If even, continue halving to its odd part.
Each odd shortcut with the following halvings up to the
next odd site is exactly one $S$ move. The recorded triples
therefore list every departure for the two moves on odd sites.

## 2. Separating all departures

There are 64 different recorded triples and no repetition
within a row. For each one put $l=d/2^t$, $e=b/(10^6 2^t)$.
Since $y/m\in[1,R]$ and $m\ge10^6$,
$$
 \frac{x}{m}\in[l+\min(0,e),Rl+\max(0,e)],\qquad
 \frac{x}{y}\le l+\max(0,e).
$$
The second bound is at most $2187/512$. Except for $(0,1,0)$,
the first interval lies strictly above $R$. For example
the triple $(19,531441,-672823)$ has lower endpoint
$(531441-672823/10^6)/2^{19}>1.01364$.

Among the $\binom{64}{2}$ pairs, 1970 have unequal slopes
and the replay checks that their intervals are disjoint.
The other 46 have common $t,d$ with $d\nmid b-b'$ for the
two intercepts. Equality of these two sites would require
$d(y'-y)=b-b'$. Each individual
formula has positive slope. This excludes collisions between
all departure sites, including sites immediately before and
immediately after a subtraction.

## 3. First exits

For $y\in F\cap I$, the terminal lies below $\min F$.
Take the first move leaving $F$ and assign its departure
to $y$. The move gives either a member of $D$ satisfying (1)
or a member of $E$ in the larger range. Section 2 makes the
assignment injective even if the two sets overlap.

If $1\notin F$ and $S(F)\subseteq F$, the
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_proof|descent through one million in L15300]]
gives $m>10^6$. Otherwise the forward path from $m$ would
leave $F$. Here $E$ is empty. For each assigned $x$,
$$
 x<\frac{243}{128}y\le\frac{243R}{128}m<1.9244m,\qquad
 x^{-8/7}>(128/243)^{8/7}y^{-8/7}>.48y^{-8/7}.
$$
The last comparison is $128^8\cdot25^7>243^8\cdot12^7$.
Sum over the nonempty source set to obtain (2).

## 4. Why a strict upper cutoff fails for bounded paths

Use all starts
$$
 y=a+hk,\qquad a=12101446198998951,\qquad h=3\cdot2^{54},
 \qquad k\ge0\ \text{integral}.
$$
At any site $x\equiv5\bmod6$ satisfying $128x<243y-5$,
allow both $T(x)$ and $T(x-2)$. Else allow only $T(x)$.
This covers the two moves on odds. A subtraction cannot
immediately follow a subtraction since $x-2$ is divisible
by three. We also count the intermediate $x-2$ itself when
checking for descent.

Replay the full tree through 54 shortcuts with each current
site represented by a pair $(u,d)$ for $u+dk$. Initially this
is $(a,h)$. At every time before 54, $6\mid d$. For an
eligible residue compare $128u$ with $243a-5$. In the strict
case $128d\le243h$, so the extra branch exists for every $k$.
Otherwise $128d\ge243h$, so it exists for none. At an odd site
the possible next pairs are
$$
 ((3u+1)/2,3d/2),\qquad ((3u-5)/2,3d/2)
$$
with the second subject to the strict test. At an even site
take $(u/2,d/2)$. Identical pairs can be kept just once.

Only times 1 and 4 admit the extra choice. At time 7 one
branch meets the excluded equality. Every site after a move,
including a subtraction, has intercept above $a$ and slope
at least $h$. At time 54
all choices give the same value
$$
 w=33609451403534258+3\cdot50031545098999707k>2y.
$$
These are exactly the finite checks in the second replay.

The coefficient of $k$ in $w$ is odd. For any $H\ge1$ choose
arbitrarily large $k$ giving $w\equiv-1\bmod 2^{H+1}$.
For $0\le i\le H$ the values $(3/2)^i(w+1)-1$ are odd and
at least $w$. No subtraction is allowed there. Since $w$ is
itself odd, no single $S$ move can skip over time 54.
The next $H$ odd returns from $w$ each take just one shortcut.
Thus no path with at most $H$ moves reaches below $y$, as claimed.
