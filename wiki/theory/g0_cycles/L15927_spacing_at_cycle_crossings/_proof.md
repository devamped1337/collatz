---
name: theory/g0_cycles/L15927_spacing_at_cycle_crossings/_proof
desc: |
  Compare the mean and range of odd lag corrections.
  Intersect inverse residues with forward binary classes
  and sum the spans of two and three consecutive gaps.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15927_spacing_at_cycle_crossings/_proof

***

Use the notation of the [statement](_index.md) and
binary logs. Only Sections 3 to 5 use the finite checks.

## 1. Identifying all crossings

Write $x_i$ for the odd sites in cyclic order. If $A_i(q)$
counts the shortcuts for $q$ odd returns starting at $x_i$,
then for $1\le q<K$ put
$$
 F_i(q)=A_i(q)+\log(x_{i+q}/x_i)
       =q\log 3+\sum_{j=0}^{q-1}\epsilon(x_{i+j}).
$$
This follows by multiplying $2^{A_i(1)}x_{i+1}=3x_i+1$.
Distinct odd sites cannot have a power of two as ratio,
so none of the $F_i(q)$ is integral. Their mean over $i$
is $qN/K$. Write $P=K/g$. Each of the $g-1$ nonzero
multiples of $P$ below $K$ gives an integral mean strictly
between the extremes.

Let $B$ count labels $(q,b)$ for which the integer $b$
is strictly between the extremes of $F_i(q)$. Each
label has a cyclic downcrossing $F_i(q)>b>F_{i+1}(q)$.
For $x=x_i$, $y=x_{i+q}$ and $h=b-A_i(q)$ these two
inequalities are equivalent to
$$
                 0<y-2^h x<(2^h-1)/3.                         \tag{1}
$$
Indeed $F_{i+1}(q)-F_i(q)=\epsilon(y)-\epsilon(x)$.
The right endpoint forces $h>0$, then integrality
forces $h\ge3$. As $y\le16M$, we have $h=3$ and
the positive odd difference must be one.

Conversely $y=8x+1$ gives (1) with $h=3$ and determines
a unique triple $(i,q,b)$ since the period is least.
Thus $J$ counts all downcrossings, including repeated
occurrences of a label. In particular $J\ge B\ge g-1$.
From $8x+1$ the next two odd sites are $6x+1$ and
$z=9x+2$ after two and one shortcuts respectively.
Consequently
$$
                      M\le x\le(X-2)/9 .                        \tag{2}
$$

When $J=1$, also $B=1$. Complementary arcs satisfy
$F_{i+q}(K-q)=N-F_i(q)$, so $(K-q,N-b)$ is also a
label. Uniqueness forces $q=K/2$, $b=N/2$. Hence
$g\ge2$ and $J\ge g-1$ gives $g=2$. Since $h=3$,
the time to $8x+1$ is $N/2-3$, and $T^{N/2}x=9x+2$.

## 2. A test for equality

Suppose $J>0$. Subtract the mean correction on the
complementary arc from that on the arc of length $q$.
Multiplying by $q(K-q)/K$ gives $F_i(q)-qN/K$. Thus
$$
 |F_i(q)-qN/K|\le
 \frac{q(K-q)}K(\epsilon(M)-\epsilon(X))\le W .
$$
If $a+W<1/P$, every crossed integer equals the mean,
since the mean belongs to $P^{-1}\mathbb Z$. Thus the
indices of each pair agree modulo $P$. Also any two odd
sites at absolute log ratio at most $a$ have indices
congruent modulo $P$. For distinct sites the corresponding
mean differs from the integer $A_i(q)$ by at most $a+W$,
so it equals $A_i(q)$.

By (2) every lower site shares the class of $M$, hence
so does its partner. The lower sites are below $16M/9$
and the partners exceed $8M$. This gives $2J\le g$
because each class has $g$ places. Together with
$J\ge g-1$ and $J>0$ this forces $g=2$ and $J=1$.
The lower site is $M$ since $M$ cannot be its partner.

Now $X/(9M+2)\le(X-2)/(9M)$ by $X\ge9M+2$. So $X$
shares the class of $9M+2$. The only other member is
the second odd successor of $M$, since the partners
are $K/2$ odd steps apart. It is at most $(9M+5)/4$,
which is smaller than $9M+2$. This proves the assertion.
Under strict excess use $a\ge g/K-W$,
$2^a-1\ge a\ln2$ and $W\le K/(12M\ln2)$ to obtain (b).

Conversely if $X=9M+2$, its incoming odd gap $e$ is
odd since $2^e X\equiv1\bmod3$. A gap at least three
makes the odd predecessor exceed $X$, so it is $6M+1$
at gap one. The latter needs an even incoming gap, and
a gap at least four would again give a site above $X$.
Thus its predecessor is $8M+1$ at gap two. This gives
a pair, unique by (2). Section 1 finishes the converse.

## 3. Restrictions on two inverse paths

Assume $8X\le75M$ and $J>0$. Every odd positive integer
below 870 reaches one within 511 shortcuts by
[enumeration](evidence/main.py). The cycle through one
has no pair, so $M\ge870$. Every gap is at most four
because $32M>3X+1$. Every odd site is a unit modulo
three by its incoming equation. By (2), $x<25M/24$.
Also $x\equiv3\bmod4$, since otherwise $9x+2$ has
odd successor $(27x+7)/2>X$.

Start two chains at $u_0=x,8x+1$ with constant terms
$\delta=0,1$ respectively. Read successive odd predecessors
$u_j=(2^{e_j}u_{j-1}-1)/3$. For the leading coefficient
$A$ of $u_i$ as a function of $x$, multiplication gives
$$
 Ax=u_i(1-\delta/u_0)
             \prod_{j=1}^i(1+1/(3u_j)).
$$
The initial factor $8x/(8x+1)$ exceeds $9M/(9M+2)$.
Include also coefficient nine since $9x=z-2$ and
$z=9x+2$. Thus through depth 25 the ratio of the
largest to the smallest coefficient is at most
$$
 \frac XM D_{25}(M),\qquad
 D_l(M)=\frac{1+2/(9M)}{1-l/(3M)} .                           \tag{3}
$$
Here $(1+s)^l\le1/(1-ls)$ for $s\ge0$, $ls<1$,
by the binomial expansion.

For a ratio limit $H$ compute a set $V(H)$ of residues
modulo $3^{26}$. At depth $i$ keep $x=r+3^i t$ and
the two current forms $at+b$, initially $t,8t+1$.
Keep the slope extremes in the original variable $x$,
starting at one and nine. Try each common digit $j=0,1,2$
by writing $t=3t'+j$. For each form require
$u=aj+b$ prime to three. At depth 25 retain
$r+3^{25}j$ without another step. Otherwise try all
$1\le e\le4$ with $2^e u\equiv1\bmod3$ on each path
independently. The new form is
$$
                 2^e a t'+(2^e u-1)/3 .
$$
Its slope in $x$ is $2^e a/3^{i+1}$. Update the extremes
with both slopes and require their ratio to be at most
$H$. The next residue is $r+3^i j$. This retains every
actual pair for which (3) is at most $H$.

Initially $(75/8)D_{25}(870)<9.47$. Project $V(9.47)$
modulo $3^{25}$ and intersect with $3\bmod4$. There
are 2326 classes of least representative $4379077991$.
Thus $M>24x/25>4\cdot10^9$. For this range (3) is
less than $X/M+10^{-6}$.

## 4. Forward restrictions and joint lists

Apply 16 shortcuts simultaneously to $x$ and $9x+2$.
Every shortcut site is at least $M$ since any even site
eventually halves to an odd one. At each depth through
16, with slope $A$ in $x$ and either initial value $u$,
$$
 Ax\le T^i u\le Ax D_{16}(M)
$$
by the same product estimate, now including the initial
factor at most $1+2/(9M)$. For $X/M\le c$, (2) gives
$A\ge 9/(c D_{16}(M))$ and at odd departures $A\le c$.
Use the following lower and upper limits $L,H$. The
upper limit also works for the inverse test.

| List | $c$ | $L$ | $H$ |
|---|---:|---:|---:|
| Broad | 9.375 | 0.959999 | 9.375001 |
| Narrow | 9.015 | 0.998 | 9.015001 |

For each row compute $U(L,H)$ modulo $2^{16}$. At depth
$i$ write $x=r+2^i t$, starting with forms $t,9t+2$.
For the common digit $j=0,1$ substitute $t=2t'+j$,
requiring $j=1$ initially. For each form $at+b$ the
intercept $u=aj+b$ determines parity. For odd $u$
require $a/2^i\le H$. After the shortcut the new form is
$$
 \begin{cases}
 a t'+u/2 & u\text{ even},\\
 3a t'+(3u+1)/2 & u\text{ odd}.
 \end{cases}
$$
Require both new slopes in $x$ at least $L$. Discard
identical new forms because the two distinct starting
sites cannot merge on a cycle. Continue on $r+2^i j$.
All these tests are necessary, so each actual $x$ is
retained in the appropriate joint list
$$
 \{v\bmod m:v\bmod3^{26}\in V(H),\ v\bmod2^{16}\in U(L,H)\},
 \qquad m=2^{16}3^{26}.
$$

## 5. From periodic lists to a peak bound

Sort representatives from zero as $v_0<\cdots<v_{n-1}$
and set $v_{i+n}=v_i+m$. The [finite checks](evidence/main.py)
give the following minima of $v_{i+j}-v_i$.

| List | $n$ | $j=1$ | $j=2$ | $j=3$ |
|---|---:|---:|---:|---:|
| Broad | 145860 | 57106944 | 4383797760 | 30613311072 |
| Narrow | 91052 | 119042784 | | |

The broad list has $v_0=123577226471$ and
$v_1\ge1014199767426$. With $k=J-1$, the actual
lower sites span at least $v_{i+k}-v_i$ if the first
is $v_i$. This allows both skipped classes and repeated
classes at different periods of the list. For even $k$
sum the two-gap bound $k/2$ times. For odd $k\ge3$ use
one three-gap bound and $(k-3)/2$ two-gap bounds.
The three-gap bound exceeds $4383797760+119042784$.

For $k=1$, the second actual site is at least $v_1$,
so $M>9\cdot10^{11}$. If $X>9.015M$ then
$X-9M-2>0.015M-2>1071385056$ directly. Otherwise the
narrow list gives spacing at least $119042784$.
Finally the least actual site is at least $M$ and the
greatest gives $9x+2\le X$. Multiplying the span bounds
by nine yields (a). The right side is nondecreasing in
$k$, which also proves the substitution using $g$.
