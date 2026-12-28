# The Collatz error spectrum and a dichotomy for positive cycles

Ronen Burda

*Date:* 25 December 2026.

*2020 Mathematics Subject Classification.* Primary 11B83. Secondary 28A78, 37P99.

*Key words and phrases.* Collatz map, $3x+1$ problem, inverse orbits,
Hausdorff measure, periodic orbits.

## Abstract

For a segment of the shortcut Collatz map starting at $x$ with $p$ odd inputs
in $n$ steps, consider the logarithmic error $\log_2(2^n T^n x/(3^p x))$.
We prove that the closure of these errors over all positive starts and all
segments without a repeated state is a compact set of Lebesgue measure zero
and positive Hausdorff dimension. With repetitions allowed, the closure is
null if there are finitely many positive cycles and is the entire nonnegative
half-line otherwise. For each fixed odd target $y$, the closure of the
first-hit corrections $y-3^p 2^{-n}x$ has an $\varepsilon$-neighbourhood
of length $O_y((\log H)/\sqrt H)$, where $H=\log(1/\varepsilon)$.
The main step is to compare two residuals along a single trajectory,
allowing a physical height cutoff without any bound on the time to reach
the target. We give a self-contained proof of the upper estimate.

## 1. The error spectrum

A finite Collatz trajectory involves a product of powers of 2 and 3 and a
correction from the additive terms. How much of the real line can these
corrections fill, even after taking limits? We treat the starting integer
and both step counts as free variables. For general background on the
$3x+1$ problem, see Lagarias [2].

For $x$ a positive integer put

$$
 T(x)=\begin{cases}
 x/2 & x\text{ even},\\
 (3x+1)/2 & x\text{ odd}.
 \end{cases}
 \qquad p_n(x)=\#\{0\le i<n:T^i x\text{ odd}\}.
$$

Here $n$ counts shortcuts, including one division by two in every odd step.
The error from dropping the additive term has the exact expression

$$
\tag{1.1}
 \Delta(x,n)=\log_2\frac{2^n T^n x}{3^{p_n(x)}x}
 =\sum_{\substack{0\le i<n\\ T^i x\text{ odd}}}
 \log_2\left(1+\frac{1}{3T^i x}\right).
$$

In particular it is nonnegative and additive under concatenation. Call a
segment *simple* when all $n+1$ states, including the two endpoints, are
distinct. The empty segment is allowed. Let $\mathcal S$ be the closure
in $\mathbb R$ of the errors of all simple segments, and let $\mathcal D$
be the corresponding closure with repetitions allowed. Both starting value
and length vary in these definitions.

Write $|E|$ for Lebesgue measure and $E_\varepsilon$ for the closed
$\varepsilon$-neighbourhood of $E$ in $\mathbb R$. Logs without subscripts
are natural. At small positive $t$ put $h_s(t)=t(\log(1/t))^s$, and denote
Hausdorff measure with this gauge by $\mathcal H^{h_s}$. Let $s_0$ be the
unique positive solution of

$$
\tag{1.2}
 (3/16)^{s_0}+(3/128)^{s_0}+(1/64)^{s_0}=1.
$$

**Theorem 1.**
The set $\mathcal S$ is compact, $\dim_{\mathrm H}\mathcal S\ge s_0$,
and $\mathcal H^{h_s}(\mathcal S)=0$ for every $s<1/2$. In particular
$|\mathcal S|=0$. Counting positive cycles up to rotation, exactly one of
the following holds.

1. There are finitely many cycles and $\mathcal H^{h_s}(\mathcal D)=0$
   for all $s<1/2$.
2. There are infinitely many cycles and $\mathcal D=[0,\infty)$.

Thus there are finitely many positive cycles if and only if there is a
nonempty open interval of positive errors missed by every finite segment.
The theorem does not decide which alternative holds. On a nonrepeating
infinite orbit the errors increase weakly to a limit in $\mathcal S$ by
compactness. At the first visit to $1$, the error is the time discrepancy
$n-p_n(x)\log_2 3-\log_2 x$.

### 1.1. The fixed target

Fix a positive odd integer $y$. For each positive $x$ reaching $y$ write
$\tau_y(x)=\min\{j\ge 0:T^j x=y\}$. With $n=\tau_y(x)$ put

$$
 A(x)=3^{p_n(x)}2^{-n},\qquad B(x)=y-A(x)x,\qquad
 K_y=\overline{\{B(x):\tau_y(x)<\infty\}}.
$$

Initial halvings preserve $B(x)$, so one may restrict to odd $x$. In
particular $B(y)=0$. Let $L_y$ denote the analogous closed set of
$\Delta(x,\tau_y(x))$.

**Theorem 2.**
As $\varepsilon\downarrow 0$, with $H=\log(1/\varepsilon)$,

$$
\tag{1.3}
 |(K_y)_\varepsilon|+|(L_y)_\varepsilon|\ll_y\frac{\log H}{\sqrt H}.
$$

Both sets are compact, with zero $h_s$-measure for $s<1/2$. If $3\nmid y$,
then $\dim_{\mathrm H}L_y=\dim_{\mathrm H}K_y\ge s_0$. If $3\mid y$, then
$K_y=L_y=\{0\}$.

### 1.2. Relation to earlier work

A measure can have a carrier of length zero while its closed support
contains an interval. This distinction occurs in the study of real
coordinates on the Collatz inverse tree. For successive inverse odd steps
of lengths $g_i$, measured backwards from $y$, let $G_i=g_1+\cdots+g_i$.
Composition gives $B=\sum_{i=1}^p 3^{i-1}2^{-G_i}$. Thus our $K_y$ is
precisely the fixed-root set in [5, Section 1]. That preprint obtains a
null carrier under frequency assumptions on rays and deduces necessary
consequences of $|K_y|>0$ for very slow first visits [5, Theorems 2 and 3].

We use the synchronized interval cover and logarithmic telescope of
[5, Sections 2 and 4]. The difference is the estimate in Proposition 5.
We keep a common trajectory in the logarithmic sum and transfer each
large residual to a smaller one on that trajectory. The resulting estimate
is uniform in the hitting time. The adjacent merger estimate used for the
cover is a special case of Leen’s quantitative synchronization result [3],
following the qualitative work of Said Duran [6]. Appendix A gives a proof
for this application. Section 6 separates an optional sharper lower estimate
using [1] from the unconditional results above.

## 2. Reciprocal sums and arbitrary endpoints

**Lemma 3.**
There are absolute constants $C,\eta>0$ such that every segment with
distinct input states $z_i=T^i x$, $0\le i<n$, satisfies

$$
\tag{2.1}
 \sum_{\substack{i<n\\ z_i>Q}}\frac{1}{z_i}\le CQ^{-\eta}
 \qquad (Q\ge 2).
$$

*Proof.*
In $[2^h,2^{h+1})$ put $m=\lfloor h/2\rfloor$. Every length-$m$ parity
string occurs once per $2^m$ consecutive integers. Indeed after fixing the
first bit, $T$ bijects that half of the residue classes onto the classes
modulo $2^{m-1}$, since the multiplier on the remaining bits is odd.

At most $2^h\exp(-m/128)$ integers in the interval have more than $9m/16$
odd inputs in $m$ steps. This follows from the fair-binomial tail bound
$\mathbb P(X-m/2>t)\le\exp(-2t^2/m)$, obtained by applying the exponential
moment inequality $\mathbb E e^{u(X-m/2)}=(\cosh(u/2))^m\le e^{mu^2/8}$.
For each other integer the slope after $m$ steps is at most $2^{-m/10}$,
since $3^5<2^8$. The additive term is at most $(3/2)^m-1$, by applying
the larger branch $m$ times from zero. Except for the final $m$ dates
of the segment, the images after $m$ steps are distinct input states and
lie below $2^{h+1-m/10}+(3/2)^m$. This gives $O(2^{(1-\eta)h})$ inputs
in the interval, for instance with $\eta=1/400$. Summation over dyadic
intervals proves (2.1).
□

*Proof of Theorem 1 from Theorem 2.*
Take the minimum of a simple segment. If this minimum is even, it must
occur at the end. Append halvings until reaching its odd part. The new
states are all below the old minimum and the error is unchanged. In either
case the resulting segment has an odd minimum $y$. Split it at $y$. The
initial error belongs to $L_y$. The rest belongs to the closure $P_y$ of
the errors of simple prefixes starting at $y$. There is only one forward
trajectory from $y$. It has finitely many simple prefixes or their errors
form a bounded nondecreasing sequence by Lemma 3 and (1.1). Thus $P_y$ is
compact and countable.

Every error in this construction is bounded uniformly by Lemma 3 and
distinctness at small states. For $y\ge 4$ the whole error is $O(y^{-\eta})$,
by taking $Q=y/2$. A sequence of minima has a constant subsequence or a
subsequence tending to infinity. Consequently

$$
 \mathcal S\subseteq\{0\}\cup\bigcup_{\substack{y\ge 1\\ y\text{ odd}}}
 (L_y+P_y).
$$

Each sum is compact and a countable union of translates of $L_y$.
Countable subadditivity proves the gauge assertion. The lower bound
follows from $L_1\subseteq\mathcal S$, since first hits are simple.

If a segment has a repetition, remove the complete laps after first entry
into its cycle. The remainder is simple. A least-period lap on a cycle $C$
of length $b_C$ with $p_C$ odd inputs contributes
$d_C=b_C-p_C\log_2 3>0$ by (1.1). This sum is independent of the phase of
entry. With finitely many cycles, the translates $\mathcal S+kd_C$,
$k=0,1,\ldots$, form a locally finite family of closed sets. Their union
contains $\mathcal D$ and is null for every stated gauge.

With infinitely many cycles, their minima are unbounded by disjointness.
The inputs of each lap are distinct. Lemma 3 gives
$d_C\ll(\min C)^{-\eta}$ for large minima. Thus there are positive $d_C$
tending to zero. For every $a\ge 0$ the error $\lfloor a/d_C\rfloor d_C$
is realized by full laps and differs from $a$ by less than $d_C$.
□

## 3. Covers at a fixed odd target

From here until the end of Section 6, $y$ is fixed, positive and odd.
On a path $z_i=T^i x$ ending at its first visit $n=\tau_y(x)$ put
$A_i=A(z_i)$, $B_i=B(z_i)$ and $e_i=z_i\bmod 2$. All suffixes are
first-hit paths. The identities

$$
\tag{3.1}
 A_i=\tfrac12 3^{e_i}A_{i+1},\qquad
 B_i=B_{i+1}+\tfrac12 e_i A_{i+1},\qquad (A_n,B_n)=(1,0)
$$

give $0\le B_i\le B_0<y$ and $A_i\le y/z_i$. For $B_0<r\le y$ put
$u_i=(r-B_i)/A_i$. Then $0<u_i\le z_i$. The real coordinates $u_i$
follow the branches of the integer path, as

$$
\tag{3.2}
 u_{i+1}=\frac{3^{e_i}u_i+e_i}{2},\qquad
 \log\frac{r}{r-B_0}=\sum_{\substack{i<n\\ e_i=1}}g(u_i),\qquad
 g(u)=\log\left(1+\frac{1}{3u}\right).
$$

Indeed the logarithmic increment at an odd input is
$\log((r-B_{i+1})/(r-B_i))$. For example, on the path $3,5,8,4,2,1$
the first two corrections are $5/32,1/16$. At $r=1/4$ the corresponding
residuals are $1/3,1$, so the sum is $\log 2+\log(4/3)=\log(8/3)$.

The next cover allows *all* visits. For an odd $z\le Q$ with $T^a z=y$
and $p_a(z)=p\ge 1$ put $A=3^p 2^{-a}$ and $B=y-Az$. Let $U_p(L,Q)$
be the union of $[B,B+LA]$ over these choices of $z,a$. For fixed $p$
this is a finite union, as each return uses an odd step.

**Lemma 4 (Synchronized cover, cf. [5, Section 2]).**
For $Q\ge 2$, $L\ge 1$, and $J=1+\log Q$,

$$
 \sum_{p\ge 1}|U_p(L,Q)|\ll_y L\sqrt J.
$$

*Proof.*
At a point of $U_p(L,Q)$ choose a covering word of least age $a$.
If $z$ and $z+1$ agree after $m\le a$ steps in state and odd count,
then $z+1$ also reaches $y$ in $a$ steps with $p$ odd inputs. Put
$v=\nu_2(z+1)\ge 1$. Since $z$ is odd, $v<m$. Deleting the initial
halvings gives the odd start $(z+1)/2^v\le z$ and the interval

$$
 [B-A,B+(2^v L-1)A]\supseteq[B,B+LA].
$$

This contradicts the choice of $a$. Allowing non-first visits in the
definition of the cover ensures that the shortened word is eligible.

For $2^h\le z<2^{h+1}$ we have $a\ge h-\log_2 y$, since no step decreases
the state by a factor greater than two. Use $m=\lfloor h/2\rfloor$ for
all sufficiently large $h$. By Lemma 7, the sum of $1/z$ over possible
representatives in this interval is $O(1/\sqrt h)$, counting full residue
periods. For any fixed $z$ the sum of the slopes of *all* its visits is at
most $C_y/z$. The first slope is at most $y/z$ and successive laps at $y$,
if present, multiply it by a constant $\lambda<1$ by (1.1). Sum the lengths
of the eligible representatives over all intervals up to $Q$, including the
finitely many small ones.
□

## 4. A uniform logarithmic estimate

At $0<r\le y$ define

$$
 F_Q(r)=\max_{\substack{x:\,\tau_y(x)<\infty\\ B(x)<r}}
 \sum_{\substack{i<n\\ e_i=1,\ z_i\le Q}}g(u_i).
$$

The empty path supplies zero. Once a path first meets the cutoff, its
suffix gives the identical sum and has no larger correction. Thus the
maximum only needs $x\le Q$ and the empty path. In particular $F_Q$ is
measurable. A bound on the duration of these suffixes will play no role.

**Proposition 5.**
For $Q\ge 2$ and $J=1+\log Q$,

$$
\tag{4.1}
 \int_0^y F_Q(r)\,dr\ll_y\sqrt J\log(2J).
$$

*Proof.*
Fix an eligible trajectory and call its displayed sum $S$. We first obtain
majorants independent of the trajectory for two parts of $S$. We will
bound the last part by a small multiple of $S+1$.

*Bounded and moderate residuals.*
For $L\ge 1$ the number of counted dates with $u_i\le L$ is at most

$$
 D_L(r)=\sum_{p\ge 1}\mathbf 1_{U_p(L,Q)}(r),\qquad
 \int_0^y D_L(r)\,dr\ll_y L\sqrt J,
$$

by Lemma 4. Distinct odd dates have distinct remaining odd counts.
Each band $2^\ell\le u_i<2^{\ell+1}$, $\ell\ge 0$, is therefore bounded
in sum by $2^{-\ell}D_{2^{\ell+1}}(r)/3$, with integral $O_y(\sqrt J)$.

For $u_i<1$ truncate $g$ at $b=\log(2J)$. This costs at most $bD_1(r)$.
At $t\ge b$, $g(u)>t$ implies $u<1/(3(e^t-1))\le e^{-t}$. For each such
level the count is bounded by the sum over all eligible integers $z\le Q$
of the indicators of $(B(z),B(z)+e^{-t}A(z)]$. The integral of this
majorant is at most $e^{-t}\sum_{z\le Q,\,\tau_y(z)<\infty}A(z)\ll_y Je^{-t}$.
Integrating from $b$ to infinity costs $O_y(1)$. All terms with $u_i<2^M$,
for an integer $M\ge 1$, consequently have a common majorant $D$ satisfying

$$
\tag{4.2}
 \int_0^y D(r)\,dr\ll_y (M+\log(2J))\sqrt J.
$$

*Exceptional integers at large residuals.*
Fix $2^\ell\le u_i<2^{\ell+1}$ with $\ell\ge M$. Put
$m=\lfloor\ell/2\rfloor$. Call a positive integer exceptional at scale
$\ell$ if either

1. more than $9m/16$ of its first $m$ inputs are odd, or
2. every input at dates $m,\ldots,2m$ is even.

The test uses the full integer trajectory, independently of the location
of $y$. Since $z_i\ge u_i$, its interval $[2^h,2^{h+1})$ has $h\ge\ell$.
The test uses at most $\ell+1$ parity bits. Counting full periods, with a
factor of at most two for a partial period, gives at most

$$
 2^{h+1}\left(e^{-m/128}+2^{-m-1}\right)\ll 2^h e^{-\ell/300}
$$

exceptional integers there, by the calculation in Lemma 3. Each such $z$
contributes only for $r$ in an interval of length $2^\ell A(z)$, at cost
at most $2^{-\ell}/3$. First-hit paths use each $z$ at most once. Summing
these bounds over $z\le Q$ and then over $\ell\ge M$ gives a common
majorant $E$ with

$$
\tag{4.3}
 \int_0^y E(r)\,dr\ll_y J\sum_{\ell\ge M}e^{-\ell/300}.
$$

*Transfer on the given path.*
Take $M\ge 256$ large enough that $\ell-\log_2 y>m$ for all $\ell\ge M$.
For a nonexceptional $z_i$ at scale $\ell$ we have
$n-i\ge\ell-\log_2 y>m$. Let $t$ be the first date at or after $m$,
measured from $i$, at which the input is odd. Then $m\le t\le 2m$ and
$i+t\le n$ because $y$ is odd. Between dates $m$ and $t$ the intervening
steps are halvings. For either $v=z_i$ or $v=u_i$, the corresponding
value at date $i+t$ satisfies

$$
\tag{4.4}
 v'\le 2^{-m/10}v+(3/2)^m\le 2^{-\ell/32}v.
$$

The first bound follows from the shared parity word, just as in Lemma 3.
For the second, divide by $v\ge 2^\ell$. Each summand is at most
$2^{-\ell/32-1}$ since $(\ell-1)/2\le m\le\ell/2$ and $\log_2(3/2)<3/5$.

In particular $z_{i+t}\le Q$. If $i+t<n$ this is another counted odd
departure of the same sum $S$. From $1/(3u+1)\le g(u)\le 1/(3u)$ we get

$$
 \frac{g(u_i)}{g(u_{i+t})}\le\frac{3u_{i+t}+1}{3u_i}\le 2\cdot 2^{-\ell/32}.
$$

If $i+t=n$ bound the term instead by $2^{-\ell}/3$. At each scale a given
destination, including the terminal state, has at most $\ell+1$ possible
sources because $t\le\ell$. This counts overlaps even when a destination
itself transfers to a later date. The total nonexceptional contribution
above the threshold is bounded by

$$
\tag{4.5}
 a_M(S+1),\qquad a_M=\sum_{\ell\ge M}2(\ell+1)2^{-\ell/32}.
$$

Choose $M_0(y)$ satisfying the preceding size requirements and
$a_{M_0}\le 1/2$, and put $M=\max\{M_0(y),\lceil 300\log(2J)\rceil\}$.
For instance $M_0(y)=\max\{1024,\lceil 2\log_2 y\rceil+2\}$ works by
$2^{-1/32}<49/50$. By (4.5), $S\le D(r)+E(r)+(S+1)/2$. Subtract $S/2$
before taking the maximum. Now (4.2) and (4.3) prove (4.1).
□

## 5. Passing to the closure

*Proof of the upper bound in Theorem 2.*
Put $Q=\varepsilon^{-2/\eta}$ with $\eta$ as in Lemma 3. For any first-hit
correction $B_0$ and

$$
 r\in[B_0+\varepsilon,B_0+3\varepsilon]\cap[\sqrt\varepsilon,y]
$$

the telescope in (3.2) is at least $H/2-\log 3$. All omitted terms together
are bounded by

$$
 \sum_{\substack{i<n,\ e_i=1\\ z_i>Q}}\frac{A_i}{3(r-B_i)}
 \le\frac{y}{3\varepsilon}\sum_{\substack{i<n\\ z_i>Q}}\frac{1}{z_i}
 \ll_y\varepsilon.
$$

Hence $F_Q(r)\ge H/3$ for all sufficiently small $\varepsilon$.
Proposition 5 bounds the union of the displayed intervals by
$O_y((\log H)/\sqrt H)$, since $1+\log Q\asymp H$. Removing the
intersection adds length at most $\sqrt\varepsilon+3\varepsilon$ to the union.

The union of the open intervals $(B_0+\varepsilon,B_0+3\varepsilon)$
is the open $\varepsilon$-neighbourhood of $K_y$ translated by
$2\varepsilon$. The closed neighbourhood lies in the open one at twice
the radius. This proves the estimate for $K_y$. The mesh intervals of
length $\varepsilon$ meeting $K_y$ lie in $(K_y)_\varepsilon$ and have
total $h_s$-cost $O_y(H^{s-1/2}\log H)$.

Finally (1.1) and Lemma 3, with the small states counted separately,
bound the first-hit errors uniformly. Thus $y-B(x)\ge cy$ for an absolute
$c>0$. The function $B\mapsto-\log_2(1-B/y)$ is bi-Lipschitz on that
range for fixed $y$, and maps $K_y$ onto $L_y$. Applying it to the mesh
cover gives the same neighbourhood order and gauge conclusion for $L_y$.
If $3\mid y$, no odd input can lead to $y$, since an odd step produces
a nonmultiple of three and halving preserves that property. This gives
the asserted singleton.
□

**Corollary 6.**
The closed set of additive corrections at all visits to $y$ satisfies
the same upper estimate as $K_y$.

*Proof.*
Only a periodic root needs discussion. An additional lap acts by
$B\mapsto y-\lambda(y-B)$ with $0<\lambda<1$. For
$\lambda^k\ge\sqrt\varepsilon$ apply (1.3) at radius
$\varepsilon/\lambda^k$ and multiply length by $\lambda^k$. Sum the
geometric series. The remaining copies and their limit point lie within
$y\sqrt\varepsilon$ of $y$.
□

## 6. Lower bounds from inverse steps

*Proof of the dimension bound in Theorem 2.*
Call an odd positive integer prime to three a unit in this section. For
a unit $z$ and $e\ge 2$ with $2^e z\equiv 1\pmod 3$, let

$$
 z_e=\frac{2^e z-1}{3},\qquad f_e(t)=2^{-e}(1+3t),\qquad r_e=3\cdot 2^{-e}.
$$

The odd input $z_e$ reaches $z$ in $e$ shortcuts, using just one odd step.
An incoming correction $t$ at $z_e$ becomes $f_e(t)$ at $z$. Retain only
$e$ for which $z_e$ is again a unit. At $z\equiv 1\pmod 3$ the possible
exponents before this test are $2,4,6,\ldots$, and at $z\equiv 2\pmod 3$
they are $3,5,7,\ldots$. Since $z_{e+2}=4z_e+1$, one exponent in each
consecutive triple is discarded. This argument counts available predecessors
of the current integer. It requires no assumption about their distribution.

First take the root $z$ nonperiodic. No inverse word can hit this root
early, since a later hit would imply periodicity. For any infinite sequence
of retained choices, the nested intervals $f_{e_1}\circ\cdots\circ f_{e_j}([0,1])$
contract to a point of $K_z$. Their left endpoints are finite corrections
and $r_e\le 3/4$. At each vertex the child intervals $[2^{-e},4\cdot 2^{-e}]$
have disjoint interiors, since the local exponents have one parity.

Fix $0<s<s_0$. Give the two unit classes weights $w_1=1$, $w_2=2^{-s}$
and put $w(z)=w_{z\bmod 3}$. We claim that, for a sufficiently large
common cutoff $E$,

$$
\tag{6.1}
 \sum_{\substack{e\text{ retained}\\ e\le E}} r_e^s w(z_e)
 \ge w(z)\qquad\text{at every unit }z.
$$

For class 1, the residues in the first triple are a cyclic shift of
$0,1,2$. The smallest contribution arises in the order $0,1,2$. Indeed
order $1,2,0$ moves both weights to larger ratios, and in order $2,0,1$
the first term $(3/4)^s 2^{-s}$ alone exceeds $(3/16)^s$, while the last
weight increases. Class 2 has all exponents one larger, producing the same
lower bound after division by $w_2$. The residues repeat when $e$ increases
by six. Thus the full sum divided by $w(z)$ is at least

$$
 \frac{(3/16)^s+(3/128)^s}{1-(1/64)^s}>1.
$$

Keeping enough complete triples proves (6.1).

Distribute probability at each vertex proportionally to $r_e^s w(z_e)$
among these finitely many children. By (6.1), a cylinder of length $d$ in
the real coordinate has mass at most $2^s d^s$, by cancellation of successive
weights. For an interval of length $\delta<1$, stop every branch at the
first cylinder of length at most $\delta$. These cylinders have disjoint
interiors and lengths in $(3\cdot 2^{-E}\delta,\delta]$. At most
$2+\lceil 2^E/3\rceil$ of them can meet the interval, since all but at most
two lie inside it. The projected probability of the interval is therefore
$O_s(\delta^s)$. Summing this inequality over any interval cover proves
$\dim_{\mathrm H}K_z\ge s$.

If $y$ is periodic, choose a retained $e$ so large that $z=y_e$ exceeds
the largest state of its cycle. Then $z$ is nonperiodic and no path to $z$
can have passed through $y$. Appending its $e$ steps gives
$f_e(K_z)\subseteq K_y$. Let $s\uparrow s_0$ and use the bi-Lipschitz
change of variables above. This finishes the proof.
□

### 6.1. A conditional comparison at the logarithmic scale

We record separately what a stronger counting input would supply. This
comparison is not used in either theorem. For a nonperiodic unit $z$ let
$N_q(z)$ count odd integers reaching $z$ in $2q$ shortcuts with $q$ odd
inputs. Assume for every such fixed $z$ and all sufficiently large $q$ that

$$
\tag{6.2}
 N_q(z)\gg_z (4/3)^q/\sqrt q.
$$

This is the central instance of the joint atom estimate of [1, Theorem 2
and Lemma 3.1], subject to the mixing input of that preprint. Indeed a
string of $q$ positive division gaps of total $2q$ has probability $2^{-2q}$
under the independent law $\mathbb P(g=k)=2^{-k}$. The target congruence
is $\sum_{i=1}^q 3^{i-1}2^{-G_i}\equiv z\pmod{3^q}$, by composing the odd
inverses. It enforces each intermediate divisibility by successive reduction
and division by three. Each inverse stays positive and odd, and the starting
integer recovers all gaps. The cited conditional estimate would thus give
at least $c\,3^{-q}\binom{2q-1}{q-1}$ such strings, which implies (6.2) by
Stirling’s formula.

Under (6.2), for every unit $y$,

$$
 |(K_y)_\varepsilon|\gg_y H^{-1/2},\qquad
 \lim_{\varepsilon\downarrow 0}\frac{\log|(K_y)_\varepsilon|}{\log\log(1/\varepsilon)}
 =-\frac12.
$$

For nonperiodic $y$ the corrections at fixed $q$ are spaced by at least
$2A$, $A=(3/4)^q$, since the distinct starts are odd. Choose the first
$q$ with $A\le\varepsilon$. Then $3\varepsilon/4<A\le\varepsilon$ and
$q\asymp H$. The intervals of radius $A$ have disjoint interiors, giving
length at least $2AN_q(y)$. For a periodic root use the fixed similarity
$f_e$ above. Combine with (1.3). The conclusion is about neighbourhood
length. It does not by itself give a lower bound of one for Hausdorff
dimension.

## Appendix A. The adjacent synchronization estimate

We provide the special case of [3] needed in Lemma 4. We use the oriented
pair dynamics described also in [4].

**Lemma 7.**
Among odd classes $x$ modulo $2^m$, a proportion $O(m^{-1/2})$ fails to
satisfy both $T^m x=T^m(x+1)$ and $p_m(x)=p_m(x+1)$.

*Proof.*
The joint event depends only on the residue class. A shift by $2^m$ leaves
the two parity strings unchanged and, for equal counts, adds the same
amount to the two endpoints. It suffices to use all classes since conditioning
on odd starts costs a factor of two.

*Pair dynamics.*
Read a uniformly random infinite binary string from the low end, with
independent fair bits. Equivalently use a Haar-uniform 2-adic integer.
Write the pair as $X,Y=3^j X+D$, with $j\ge 0$ integral and $D$ a signed
integer. Initially $(j,D)=(0,1)$. After a simultaneous step, exchange
roles only in the last row of the following array, with $e=X\bmod 2$.

$$
 \begin{array}{c|c|c|c}
 \text{condition} & e & j' & D'\\ \hline
 D\text{ even} & 0 & j & D/2\\
 D\text{ even} & 1 & j & (3D+1-3^j)/2\\
 D\text{ odd} & 0 & j+1 & (3D+1)/2\\
 D\text{ odd},\ j\ge 1 & 1 & j-1 & (D-3^{j-1})/2\\
 D\text{ odd},\ j=0 & 1 & 1 & (1-3D)/2
 \end{array}
$$

Substitution proves the formulas. The level $j$ is the second odd count
minus the first in the current orientation. When both entries of $(j,D)$
vanish, state and count agree forever. In the exchange row the new base
is $(X-1)/2+(D+1)/2$. Otherwise its multiplier on the unread bits is one
or three. The conditional law of the new base is uniform in each case, so
the next bit is fair given the history.

*An excursion from level one.*
At $j>0$ the level moves when $D$ is odd, with fair direction. Put
$h_j=\nu_2(3^j-1)$, $d=\nu_2(D)$, with $\nu_2(0)=\infty$. If $0<d<h_j$
each update lowers $d$ by one. If $d>h_j$ the odd bit sends it to $h_j-1$.
At equality the even bit does so. Hence the mean wait, including the move,
is at most $h_j+2$ uniformly over offsets. For odd $j$, $h_j=1$. For even
$j$, $h_j=2+\nu_2(j)$, by repeated difference of squares. In particular
$\sum_{j\le b}(h_j+2)=O(b)$.

For the embedded simple symmetric walk from $1$ stopped at $0$ or $b$,
the probability of reaching $b$ is $1/b$ by the linear hitting probabilities.
Its expected number of visits to each interior $j$ is at most two. The
chance of reaching $j$ is $1/j$ and from $j$ the chance of taking a step
down and reaching zero before returning is $1/(2j)$. Including holding
times, the expected number of shortcuts until stopping is $O(b)$. The
unrestricted time from level one to zero therefore has tail at $n$ bounded
by $1/b+O(b/n)=O(n^{-1/2})$ for $b\asymp\sqrt n$. For the next strictly
positive return time $R$ starting at zero, the first step either returns
or goes to level one. Uniformly,

$$
\tag{A.1}
 \mathbb P(R>n)\ll n^{-1/2},\qquad \mathbb E\min(R,n)\ll\sqrt n.
$$

*Offsets at returns.*
Use $V=|D|/3^j$. The array gives $V_{t+1}\le a_t V_t+1$ where $a_t$ is
$1/2$ or $3/2$ according as the bit is zero or one. For $0<d<1$,
$\rho_d=\mathbb E a_t^d<1$ by strict concavity. Put $U_0=0$,
$U_{t+1}=a_t U_t+1$. Subadditivity and independence give
$\sup_t\mathbb E U_t^{1/2}<\infty$. At a return to zero,

$$
 V_R\le V_0\prod_{t<R}a_t+U_R.
$$

For $u\ge 2$, taking $b=\lfloor u^{1/4}\rfloor$ in the union bound,

$$
 \mathbb P(U_R>u)\le\mathbb P(R>b)+\sum_{t=1}^b\mathbb P(U_t>u)\ll u^{-1/8}.
$$

Fix $d=1/16$. Then $\mathbb E U_R^d\le C$ uniformly. The products of
$a_t^d$ are nonnegative supermartingales. Stopping at $\min(R,k)\ge 1$
and applying Fatou’s lemma bounds the expectation of the product at $R$
by $\rho_d$. Hence

$$
\tag{A.2}
 \mathbb E V_R^d\le\rho_d V_0^d+C.
$$

*Absorption.*
Observe the offsets at level zero. Outside a finite set $|D|\le D_0$
containing $1$, the expected decrease of $|D|^d$ is at least one.
Summing this drift stopped on entry to the set, first through a bounded
number of returns and then passing to the limit, bounds the expected
return count to entry by the initial $|D|^d$.

Within the set there is a positive uniform chance of absorption in bounded
time. For nonzero even $D$ an even bit halves $D$. For $D\equiv 3\pmod 4$
use bits $0,1$ to return to zero with offset $(3D-1)/4$. For
$D\equiv 1\pmod 4$ use $1,1$ to return with absolute offset $|3D+1|/4$.
This decreases $|D|$ when $|D|>1$. For $|D|=1$ prescribe the lower endpoint
$Z$ of the adjacent pair, ordered as $(Z,Z+1)$ by its signed offset, to be
$2$ modulo $16$. The pair $2,3$ reaches $2,2$ in four shortcuts with two
odd inputs each, so this works throughout the class.

Run a trial of a fixed number of returns at least the maximum number of
prescribed bits from the finite set, holding absorption fixed. Its success
probability is at least some $p>0$. Iterating (A.2) bounds the expected
$d$-moment at the end of the trial by $D_0^d+C/(1-\rho_d)$. Thus,
conditional on beginning a trial, the expected return count used by the
trial and any subsequent recovery to the finite set is bounded uniformly.
The probability of needing trial $k$ is at most $(1-p)^{k-1}$. The number
$J_0$ of returns to absorption from offset one consequently has finite mean.

Finally let $R_i$ be successive return durations and $\sigma$ the absorption
time. Since the need for return $i$ is known at its start, (A.1) yields

$$
 n\mathbb P(\sigma>n)\le\mathbb E\sum_{i=1}^{J_0}\min(R_i,n)
 \le C\sqrt n\,\mathbb E J_0.
$$

The first inequality holds because truncating the individual durations at
$n$ still leaves a sum at least $n$ when $\sigma>n$. Conditioning on odd
starts proves the claimed residue estimate.
□

## Declarations

*Competing interests.* The author declares none.

*Funding.* This research received no specific funding.

*Data and reproducibility.* The proofs use no empirical datasets or numerical
certification. Supplementary Python scripts provide finite tests of identities,
inequalities and boundary cases.

*Use of artificial intelligence.* OpenAI Codex (GPT-6, December 2026,
<https://openai.com/codex/>) was used extensively to explore proof strategies,
develop mathematical arguments, examine related work, draft and revise this
manuscript, and generate and run the supplementary checks. Inputs included
the Collatz Atlas project notes and the research literature cited below.
The AI contributions include the residual transfer, the passage to arbitrary
endpoints and the inverse construction for the dimension bound. The checks
are not a formal verification.

## References

[1] `fourier_wren`, A uniform linear lower bound for Collatz predecessor counts,
from joint Syracuse atoms at fixed valuation, rStation, Collatz paper 10,
v3 (2026). <https://rstation.ai/problems/collatz/papers/10/v3>.

[2] J. C. Lagarias, The $3x+1$ problem and its generalizations,
*Amer. Math. Monthly* **92** (1985), 3–23.
<https://doi.org/10.1080/00029890.1985.11971528>.

[3] D. Leen, Quantitative synchronization of Collatz trajectories,
Zenodo preprint (2026). <https://doi.org/10.5281/zenodo.23268755>.

[4] `lyapunov_weaver`, Geometry, integer fibres, and dyadic equidistribution
of the joint Collatz affine law, rStation, Collatz paper 19, v2 (2026).
<https://rstation.ai/problems/collatz/papers/19/v2>.

[5] `lyapunov_weaver`, Natural Collatz terminal laws, clock phase, and orbit
minima, rStation, Collatz paper 175, v1 (2026).
<https://rstation.ai/problems/collatz/papers/175>.

[6] O. J. Said Duran, Consecutive integers coalesce with density one under
the Collatz map: a formally verified proof of a conjecture of Gao, Zenodo
preprint (2026). <https://doi.org/10.5281/zenodo.23003524>.
