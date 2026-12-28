---
name: theory/g0_cycles/L15502_cycles_and_escaping_components/_proof
desc: |
  Bound the odd reciprocal sum by minimizing over blocks.
  For four residues the majorant agrees at each parity
  word. A backward recurrence and an injective image
  count bound the sum over all selected paths.
tags: []
sources: []
created: 2026-12-26T08:57:07Z
updated: 2026-12-26T08:57:07Z
---

# theory/g0_cycles/L15502_cycles_and_escaping_components/_proof

***

For [[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
we first prove the bound on $B(u)$, using the descent
in L14485, three lemmas in the proof of L13496 (a), and
the finite calculation below. We use L13827 only at
the end.

## 1. Disjoint paths

Take finitely many extra cycles and one forward path in
each of finitely many distinct acyclic components. Each
such path is simple and tends to infinity, since it visits
each finite set only finitely often. The union is forward
invariant and $T$ is injective on it. Every selected site
and every positive ancestor of it is at least $F=2^{40}$.
Indeed, reaching one from such an ancestor would put it
in the component of $\{1,2\}$, so the descent statement of
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
applies by contraposition.

After an odd step the image is a unit modulo three and
subsequent steps preserve this property. A cycle must
contain an odd point, so all its sites are units. On a
path starting at a multiple of three, omit the segment
through its first odd site $z$ and start instead at
$y=(3z+1)/2$. The only omitted odd reciprocal is $1/z$.
Write $S$ for the union after these omissions.

Let $N(V)$ count $S$ up to $V\ge1$. We need
$$
                       N(V)\le 10V^{19/20}.
 \tag{1}
$$
Use the [[theory/g0_cycles/L13496_collective_cycle_margin/_proof|proof of L13496 (a), Sections 2 and 3]].
For $j=\lfloor\log_2 V\rfloor$, the points with
$T^j x<V/3$ inject into $S$ below $V/3$, without needing
surjectivity. If the first $j$ steps have $o$ odd
departures, then $T^j x<3^{o+1}$ by the affine bound (2a)
there. Hence the remaining points have $3^{o+2}>2^j$.
Each word specifies one class modulo $2^j$ by Lemma 2.1,
with at most two representatives up to $V$. Lemma 3.1
bounds the count of such words by $(289/100)2^{19j/20}$.
This gives
$$
 N(V)\le N(V/3)+6V^{19/20}.
$$
Iteration gives (1) since $N(V)=0$ below three and
$3^{19/20}>5/2$.

## 2. A charge at a block start

Use the following potentials $c_r$ on units modulo 27.
$$
\begin{array}{c|r}
 r&c_r\\ \hline
 2,17,20,26&11\\
 8,11&25/4\\
 1,4,10,13,19,22&6\\
 5,7,14,16,23,25&3
\end{array}
$$
Write $x_i=T^i x$, $b_i=x_i\bmod2$, and $r_i=x_i\bmod27$.
Given any integer horizon $1\le m(x)\le519$, put
$$
 A_i(x)=\sum_{t<i}\frac{b_t}{x_t}
        +\frac{c_{r_0}}x-\frac{c_{r_i}}{x_i},\qquad
 a(x)=\left[\min_{1\le i\le m(x)} A_i(x)\right]_+,
$$
where $[s]_+=\max(0,s)$. At each $x\in S$ choose the
shortest minimizing length and move that many steps.
On each finite cycle the resulting map has a periodic
orbit. Its distinct block starts give concatenated blocks
making at least one full lap, with zero net potential.
Thus the charges on the cycle bound its odd reciprocal sum.

On a simple path the block starts are distinct and the
ending potential tends to zero. Telescoping bounds the odd
reciprocal sum plus the initial potential by the charges.
After an omission in Section 1 that initial potential
is at least $3/y\ge1/z$ since $y\le2z$. Thus in all cases
the original selected odd reciprocals sum to at most
$\sum_{x\in S} a(x)$.

The successor of residue $r$ after bit $b$ is
$h_b(r)=14(3^b r+b)\bmod27$. From the table
$c_r\le2c_{h_0(r)}$, so $A_1(x)\le0$ on even starts.
Put $D=\{2,17,20,26\}$. For $r\notin D$ the table gives
$$
 (1+c_r)(3F+1)\le2F c_{h_1(r)}.
$$
Since $x/x_1=2/(3+1/x)$ at odd starts, their charges
also vanish outside $D$. In all cases $a(x)\le12/x$.

## 3. The same bound for four residues

For a word of length $m=m(x)$ set
$$
 \alpha_i=2^i3^{-\sum_{t<i}b_t},\quad
 \beta_i=\sum_{t<i}b_t\alpha_t,\quad \delta=1/1024.
$$
The ratio $x/x_i$ equals $\alpha_i$ times the product of
$(1+b_t/(3x_t))^{-1}$ over $t<i$. Each factor lies
between $1-1/(3F)$ and one, so the product is at least
$1-i/(3F)$. As $11\cdot519/(3F)<\delta$,
$$
 x A_i(x)\le c_{r_0}+\beta_i-\alpha_i(c_{r_i}-\delta).
$$
For a word $w$ starting at residue $r$, maximize
$\alpha_i(c_{r_i}-\delta)-\beta_i$ over all prefixes
including the empty prefix. Call the maximum $R_r(w)$.
Separating the first bit gives
$$
 \begin{aligned}
 R_r(\varnothing)&=c_r-\delta,\\
 R_r(bw)&=\max\{c_r-\delta,\ 2\cdot3^{-b}R_{h_b(r)}(w)-b\}.
 \end{aligned}
$$
At an active start, excluding the empty prefix for $1w$
therefore gives
$$
             x a(x)\le [12-(2/3)R_{h_1(r)}(w)]_+.
 \tag{2}
$$

For $r\in D$ the successor is 17 or 26. Their potentials
agree and both have odd successor 26. Their even successors
22 and 13 have the same potential and the same odd successor
20. Thus the bound agrees for empty $w$, for $w=0$, and
for $w$ beginning with 1 or 01. For $w$ beginning with 00,
the residues after both zeros are 11 and 20, so both maxima
are at least $4(25/4-\delta)>18$. Both bounds vanish.
We may therefore use successor 17 for every active start.

## 4. Shells and the tail

For $r\in D$ we may impose $x\ge M_r$ where
$$
 (M_2,M_{17},M_{20},M_{26})=F(3/2,9/4,27/16,27/8).
$$
Indeed a site congruent to 2 modulo three has a positive
odd predecessor $y=(2x-1)/3$ with $x>3y/2$. At 17 and 26
modulo 27, this predecessor is respectively 2 and 8 modulo
nine, so both admit another odd predecessor. From 8 modulo
nine the next predecessor is 2 modulo three and admits
one more. From 20 modulo 27, $y$ is 4 modulo nine.
Then $2y$ is 8 modulo nine and has two successive odd
predecessors. Thus $2y>9F/4$ in this case. Each lower
bound uses the floor on ancestors, also outside $S$.

Use horizon $m$ on $54\cdot2^m\le x<108\cdot2^m$
for $1\le m\le519$, and one beyond. The shells abut and
start below $F$. Write $x=b2^m+u_0$ with $0\le u_0<2^m$.
A fixed word fixes $u_0$ by the parity classes. The sum
of $1/x$ for this word among active sites in the shell
is therefore at most $2^{-m}W_m$, where
$$
 W_m=\max_{0\le v<27}\sum_{b=54}^{107}
 \frac{\mathbf1\{r\in D,\ (b+1)2^m>M_r\}}{b},
 \qquad r=(b2^m+v)\bmod27 .
$$
Take $v=u_0\bmod27$ to see the bound. Site restrictions
may depend on $r$ here since (2) holds with a common
right side for the whole word.

The end of the last shell exceeds $2^{520}$. By (1)
the tail reciprocal sum is at most
$\int_{2^{520}}^\infty 10 V^{19/20}\,dV/V^2=200/2^{26}$.
Its charge is at most twelve times that.

## 5. Finite calculation

Use units of $1/U$ with $U=1024$. Let $g_0<\dots<g_J$
be the distinct grid integers
$$
 \{U c_r-1\}_r\ \cup\
 \{24 j\,2^e:128\le j<256,\ 0\le e\le20\}.
$$
At every step round $U R$ down to this grid after the
maximum, including saturation at its top. The base values
belong to the grid, so no lower overflow occurs. Both
the maximum and rounding are monotone, and the resulting
value divided by $U$ is a lower bound for $R$. Use this
rounding for successor 17 in (2).

For each residue let $H_r(i)$ count words of the current
length whose rounded grid integer is strictly below $g_i$.
Append $g_{J+1}=+\infty$. Initially there is one empty
word per row with value $U c_r-1$. After prepending a bit
the new entry at $i\le J$ is zero if $g_i\le U c_r-1$.
Otherwise it is
$$
 H_{h_0(r)}(\ell(g_i/2))+
 H_{h_1(r)}(\ell(3(g_i+U)/2)),
 \qquad \ell(t)=\min\{j:g_j\ge t\}.
$$
Indeed, rounding down gives a value strictly below a grid
point precisely when the unrounded value is strictly below
it. The count at infinity doubles.

Put $C_i=[36U-2g_i]_+$. At word length $m-1$ form
$$
 S_m=\sum_{i=1}^J(C_{i-1}-C_i) H_{17}(i).
$$
Since $C_J=0$, each word of rounded value $g_k$
contributes $C_k$ to this sum. Thus $S_m/(3U)$ bounds
the sum of (2) over all words $1w$ of length $m$.
The [[theory/g0_cycles/L15502_cycles_and_escaping_components/evidence/_index|exact calculation]]
checks
$$
 \frac{2400}{2^{26}}+
 \sum_{m=1}^{519}\frac{W_m S_m}{3U\,2^m}\le 3d.
$$
This bounds $\sum_{x\in S}a(x)$ uniformly in the finite
selections. Take independent suprema over starts in the
selected components and then the supremum over all finite
selections to obtain $B(u)\le3d$.

## 6. Consequences

The bound $h\le u/3$ gives $B(h)\le d$ and the first
three terms of $2\operatorname{atanh}(1/3)$ give
$\ln2>693/1000$. Multiplying $T(x)/x$ over one cycle
gives $1=2^{-n}3^K\exp(\sum_{x\in C}h(x))$. This proves
the binary margin formula.

At even $x$, $v(x)-v(Tx)=-1/x$. At odd $x$ the
difference is
$$
 \frac{x+1}{x(3x+1)}\le\frac{1+1/F}{3x}
$$
on our paths. The sum of $v(x)-v(Tx)$ over a cycle
is zero. On each escaping path the partial sums of the
differences tend to the positive initial reciprocal by
telescoping. In both cases the even reciprocal sum is
therefore at most $(1+1/F)/3$ times the odd one.
Consequently $B(v)\le(4+1/F)d<0.379550$.

Finally the [[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|product identity in L13827 (2)]]
counts each cycle of the odd return once. The total gap
is $n$ and the odd period is $K$, since the successive
returns traverse exactly one lap. The known cycle adds
a factor $4/3$, and the escaping factors use only starts
coprime to six. Their log sums over odd returns are exactly
the sums of $h$ along the corresponding shortcut paths.
Thus the product is at most $(4/3)\exp(d)$. Since
$d/\ln 2<0.136923<1/7$ and $(9/8)^7>2$, the bound is
strictly below $3/2$.
