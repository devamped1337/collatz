---
name: theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_proof
desc: |
  Bound the inverse sum on the larger row. Lift a pair
  of rational words and choose two further inverse steps
  to put many terminating paths in each octave.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_proof

***

Use the notation of the [claim](_index.md). Every odd
site $u$ returns to an odd site after $v_2(3u+1)$ steps.
Since $R(2^a u)=2^a(3u+1)$ for odd $u$,
$$
                 R^i(y)=2^{h_i(y)}u_i(y).
$$
In particular equality at the common date gives equality
of all subsequent lifted sites.

## 1. The sum at a common date

At date $h$ each odd departure at date $h-H_j$ has
contributed $3^{j-1}2^{-H_j}$ from its additive term.
The initial halvings are included in the coefficient of
the input. Thus
$$
 u_n(y)=w y+Y(y),\quad
 w=3^n2^{-h},\qquad Y(y)=\sum_{j=1}^n3^{j-1}2^{-H_j(y)}.
$$
On a row with all the strict inequalities put
$A_j=\lfloor7j/4\rfloor+1$. Then $H_j\ge A_j$ and
$h\ge A_n$. Since $A_{n+i}\le A_n+2i$, the tail beyond
$n$ of the series below is at least
$3^n2^{-A_n}\sum_{i\ge1}3^{i-1}4^{-i}\ge w$. Grouping
into blocks of four gives
$$
 w+Y(y)\le\sum_{j\ge1}3^{j-1}2^{-A_j}
   =\frac{64+48+36+27}{256(1-81/128)}
   =\frac{175}{94}<2.
$$
If this is the larger row, the difference of endpoints
is at most $w+Y(y)$. Distinct odd integers differ by
at least two. This proves (1). With weak inequalities
the same computation using $\lceil7j/4\rceil$ in place
of $A_j$ gives $101/47$, as the fourth numerator doubles.

## 2. Two words on the boundary

For a rational with odd denominator use its parity
modulo two. For denominator $47$, halve an even numerator
$p$ and replace an odd one by $(3p+47)/2$. Here is the
whole computation through date $54$, listing the odd dates
before that date.

~~~text
3232 to 101
5 6 8 10 12 13 15 17 19 20 22 24 26 27 29 31 33 34 36 38 40 41 43 45 47 48 50 52
3279 to 7
0 2 4 5 6 8 11 13 14 16 17 19 21 22 23 24 26 28 30 31 33 34 35 36 40 41 45 49
~~~

Both lists have $28$ entries. Subtract each list in reverse
order from $54$ to obtain the $H_j$. Their minimum slacks
$4H_j-7j$ are $0$ and $13$, attained at $j=4$ and $1$,
respectively. The two initial values differ by one, and
the first terminal value exceeds the second by two.

For $n=28+\ell$, start instead at
$$
      x_* = 1+4^\ell(3232/47-1)/3^\ell,\qquad x_*+1 .
$$
Two steps take $1+4v,2+4v$ to $1+3v,2+3v$ with
departure words $10,01$. Applying this $\ell$ times
puts the displayed lists after $2\ell$ steps. Thus
$h=54+2\ell=2n-2$. For $j=28+i$, $1\le i\le\ell$,
the durations are $54+2i,53+2i$ and the respective slacks
are $20+i,16+i$. Neither minimum changes.

For the first word set $C=2^hY(x_*)\in\mathbb Z$.
Define
$$
       \rho_n\equiv 2^{-h}C\pmod{3^n},\qquad
       x=\frac{2^h z-C}{3^n}.                                  \tag{4}
$$
An odd $z$ in that class makes $x$ integral, positive
for large $z$. The rational calculation gives
$x-x_*=2^h(z-101/47)/3^n$, divisible by $2^{h+1}$
in the ring of rationals of odd denominator. Both starts
therefore have the prescribed parities through date $h$,
since each shortcut loses just one power of two from a
nonzero difference of inputs of the same parity. The two
slopes agree, so the endpoints are $z,z-2$.

## 3. Counting paths to five

Set $\theta=\log 3$. Starting at $v=5$ take all children
$$
       v'=(2^g v-1)/3,\quad 1\le g\le32,\quad
              2^g v\bmod9\in\{4,7\}.
$$
They are positive odd integers prime to three. Their next
odd return is $v$ after exactly $g$ steps. Assign cost
$g-7/12$ and stop each branch the first time its cumulative
cost reaches $L>0$. Each step costs at least $5/12$.
The leaves $t$ are distinct even across different depths
$d$, since the forward gaps are unique and the next odd
return from $5$ is $1$, which stays at $1$ on odd returns.
In particular every leaf is at least $5$. Using
$3^{12}>2^{19}$ gives
$$
       \log t\le\log 5+\sum(g-\theta)
                    \le\log 5+L+32-d .                        \tag{5}
$$

We prove there are $\gg 2^{12L/25}$ leaves. Here are the
finite data for the inequality, with a
[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence/_index|replay by integer arithmetic]].
Take $Q=10^6$, $M=3^6$, and
$$
       a_g=\max\{a\in\mathbb Z_{\ge0}:2^{12g-7}a^{25}\le Q^{25}\}.
$$
Start $f_0(v)=Q$ on the units modulo $M$. With $0\le v<M$
let
$$
 f_{i+1}(v)=\left\lfloor\frac1Q
 \min_{0\le b\le2}\,
 \sum_{\substack{1\le g\le32\\
  2^g(v+bM)\bmod9\in\{4,7\}}}
 a_g f_i\left(\frac{2^g(v+bM)-1}{3}\bmod M\right)\right\rfloor .
$$
Here $b$ is integral. The table over the $486$ units gives
$$
 \min f_{12}=516906,\quad \max f_{12}=2261009,\quad
                  \min(f_{13}-f_{12})=4314.                   \tag{6}
$$
To reproduce it, for each $0\le w<3M$ prime to three,
sum over all $32$ candidate gaps, omitting the forbidden
ones. Take the minimum over the three lifts before integer
division by $Q$. Repeat thirteen times with the entire
preceding row fixed.

Every actual parent selects one of these lifts, which
determines all child residues modulo $M$. Since
$a_g/Q\le2^{-(12/25)(g-7/12)}$, the function $f=f_{12}$
extended periodically satisfies
$$
       \sum_{v'}2^{-(12/25)(g-7/12)}f(v')\ge f(v).
$$
Give a node of cost $s$ weight $2^{-12s/25}f(v)$, with
$s$ cumulative. Replacing parents by children never lowers
total weight. At the stopping depth each leaf contributes
at most $2261009\cdot2^{-12L/25}$ and the root contributes
at least $516906$. This proves the count.

Choose $0<\eta<1/100$ and $L=(1-\eta)B$. Discard leaves
with $d\le13B/100$. At each parent the gap has fixed
parity, since $2^gv\equiv1\bmod3$. Thus the successive
values $k=\lceil g/2\rceil$ determine the path from the
root. At the discarded depths
$$
       \sum k\le (L+32+19d/12)/2\le604B/1000
$$
for large $B$. Recording partial sums bounds the number
at depth $d$ by $\binom{\lfloor604B/1000\rfloor}{d}$.
For $p=130/604$ this is at most
$2^{(604/1000)B H_2(p)}$ by weighting the binomial
expansion by $p$ and $1-p$, with $H_2$ binary entropy.
The exponent is below $455B/1000$, since
$604^{604}<2^{455}130^{130}474^{474}$. Summing over
the discarded depths still costs $o(2^{12L/25})$.

## 4. Two more inverse steps

For each retained leaf choose positive integers $g,a$ with
sum $A$ and set
$$
       t'=(2^g t-1)/3,\qquad z=(2^a t'-1)/3 .
$$
Both are odd integers with $z$ in the class of (4) if
$$
                  2^{A-g}\equiv 2^A t-3-9\rho_n\pmod{3^{n+2}}. \tag{7}
$$
Indeed reduction modulo three first ensures $t'$ is integral.
The right hand side is a unit. The order of two modulo
$3^{n+2}$ is $P=2\cdot3^{n+1}$, since $4^{3^j}-1$ has
exactly $j+1$ factors of three by induction using cubing.
This is the number of units. At fixed $A$ one can therefore
solve for $g$ in any $P$ consecutive positions, using
inverse powers in the congruence if necessary.

Set $\lambda=2^h/3^{n+2}$ and $D=\lambda(3+9C/2^h)$.
The weak envelope in Section 1 gives $0<D<23\lambda$.
Equation (4) reads
$$
                  x=\lambda 2^A t-\lambda 2^{A-g}-D .          \tag{8}
$$
Take the integer $A$ for which $X\le\lambda 2^A t<2X$.
By (5), $A\ge d+\eta B-O(n+1)$. In the full allowed range
$n=O(\log B)$ and $P\le6\sqrt B$. First solve (7) with
$P<g\le2P$. If $x<X$, switch to $A+1$ and solve with
$1\le g'\le P$. The new value $x'$ exceeds $X$ since
$$
       x'\ge 2X(1-1/(2t))-D,\qquad t\ge5,\quad D=o(X).
$$
Also $x<X$ gives
$$
       x'<2X+D+\lambda(2^{A+1-g}-2^{A+1-g'})<2X,
$$
using $g'<g$ and $A-2P\to\infty$. In either case
$d+\eta B/2\le a\le B+O(1)$ for large $B$, since
$\lambda=(4/3)^n/36$ is bounded below. All estimates
are uniform over the retained leaves and allowed $n$.
Formula (4) applies directly since (8) puts $x$ in the
desired positive range. The first two odd returns from
$z$ recover $a,g$ and then $t$. This proves injectivity
for each fixed $n$.

## 5. Separation after the common date

On the first row the odd site at index $k=n+2+d+1$ is
one. This is its first such site because it passes through
five just before it. On the second row the odd site at
$n$ is $z-2$, followed at $n+j$ by
$$
 \begin{cases}
    2^{a-1}t'-3,&j=1,\\
    3^{j-1}2^{a-j-2}t'-1,&2\le j\le a-3 .
 \end{cases}
$$
Indeed the first two return gaps are one and three,
and then the displayed values follow by one step each.
All these sites including $z-2$ are $\gg2^a$. All
earlier odd sites on the second row are at least
$X2^{-h}$. Put $m=n+a-3$. Then
$$
           r<k<m<N,\qquad m-k\ge\eta B/2-6 .
$$

We first bound cancellation before $k$. On any segment
of distinct shortcut sites the sum of their reciprocals
over sites above $K$ is $O(K^{-\beta})$ for some absolute
$\beta>0$. To see this, consider a shell $[W,2W)$ and
$q=\lfloor\log W\rfloor$. Discard the last $q$ sites
of the segment. Among starts in the shell at most
$O(2^{qH_2(3/5)})$ have more than $3q/5$ odd departures
in $q$ steps. Each parity word corresponds to one residue
modulo $2^q$, since adding $2^i$ preserves the first $i$
bits of the word and toggles the next by an odd multiplier.
Each residue occurs $O(1)$ times in the shell. The binomial
bound follows by weighting with $3/5$ as in Section 3.
The remaining $q$-step images are distinct and bounded by
$3^{3q/5}(2W+2^q)2^{-q}$ by the affine expansion.
Both $H_2(3/5)$ and $3\theta/5$ are strictly below one.
This proves the assertion by summing over dyadic shells.

Write $F_i(y)=\log(R^i(y)/(3^iy))$. Its increments
are $\log(1+1/(3u_i(y)))$. The high second row gives
$F_m(x+1)=o(1)$. On the first row the shortcut sites
through the first visit to one are distinct by determinism.
Until the first odd site at most $K$, including the
correction accumulated on arrival, $F_i(x)<1/32$
for a sufficiently large fixed $K$ by the reciprocal
estimate. After that entrance only $O_K(1)$ odd returns
remain to $k$, since the entering site is among finitely
many sites at most $K$ that reach one.

Put $p_i=\log x+i\theta$ and
$e_i(y)=\log(y/x)+F_i(y)$. Then
$$
 b_i(y)=\lfloor p_i+e_i(y)\rfloor
               -\lfloor p_i-c+e_{i+1}(y)\rfloor .
$$
While both corrections on both rows are between zero and
$1/16$, a nonzero $V_i$ requires $p_i$ modulo one to be
within $1/16$ to the left of $0$ or $c$. Translation
by $2\theta$ misses both intervals from either one, since
$19/12<\theta<8/5$ gives $1/6<2\theta-3<1/5$
and $2/5<c<5/12$. Thus every lag-two product before
$k$ vanishes except for $O_K(1)$ terms. All $b_i$ are
bits, since the growth factor of $R$ belongs to $(3,4]$.
From $k$ onward $b_i(x)=0$, so every product is
nonnegative.

On $[k,m)$ the second row has $c(m-k)+O(1)$ ones
by telescoping the floors. No two are consecutive,
because the two-step growth exceeds eight. Every
triple contains one, since on this interval the
three-step growth is below $32$ for large $B$.
The sum of the three bits therefore equals one plus
the product of the first and last. Summing over triples,
$$
        \sum_{i=r}^{N-3}V_iV_{i+2}
           \ge (3c-1)(m-k)-O_K(1)\gg_\eta N .
$$
Finally choose $\eta$ so small that
$(12/25)(1-\eta)>12/25-\epsilon$. The leaf count and
injectivity give the claim.
