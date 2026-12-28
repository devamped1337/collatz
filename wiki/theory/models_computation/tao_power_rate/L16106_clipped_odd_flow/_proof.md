---
name: theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof
desc: |
  Control repeated clipping by maxima on short intervals of a
  stationary chain. Transfer the limit to high integer levels,
  then compare optimal cuts with a family of terminal values.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|L16106]]. Sections 1–3 give the constant
in the ternary problem. Sections 4–6 pass to positive integers,
keeping track of the root mass and the depth of each cut.

## 1. Ternary mixing and clipping

Write $m$ for Haar probability on $\mathbb Z_3$. For $g\ge1$ put
$r_g=3\cdot2^{-g}$, and write
$$
 L_g f(z)=r_g f((2^gz-1)/3)\mathbf1_{2^gz\equiv1\bmod3},
 \qquad L=\sum_{g\ge1}L_g,\quad Af=\min(1,Lf),
$$
omitting inadmissible terms. The integral-preserving operator $L$
moves densities under $z\mapsto(3z+1)/2^g$ with independent gaps
of probability $2^{-g}$, by change of variables. Both $L$ and $A$
contract $L^1$ distances on nonnegative inputs. Put $R_k=L^k1$.
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]], $R_k\to R$ in $L^1$,
$$
 m(R>u)\sim K_0/u^2,\qquad m(\sup_k R_k>u)\ll u^{-2}
$$
with $0<K_0<\infty$. Thus $LR=R$. The first $k$ trits after
$k$ steps depend only on the gaps, with a uniform remaining tail
for Haar input. Consequently $R_k$ is the conditional mean of $R$
given those trits. Also $R_k\le 2^k$, by summing even or odd gaps.

For each $B>0$ and some $\eta_B>0$ we have
$$
 \|L^l f-R\textstyle\int f\,dm\|_1\ll_B l^{-B}\|f\|_1
       \quad(f\text{ depending on at most }\eta_B l
                         \text{ initial trits}).                 \tag{1}
$$
Indeed from a uniform start in one class $a$ modulo $3^k$ the
output is uniform past trit $l+k$, and its residue there is
$$
 \sum_{i=1}^l3^{i-1}2^{-G_i}+3^l 2^{-G_l}a,
 \qquad G_i=g_1+\cdots+g_i
$$
in reversed gap order. Use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_proof|L13897, proof (5)]]
with auxiliary modulus one and exponent $B+2$. Given the total
and lower trits, replacing trit $l+e$ of the sum by an independent
uniform trit costs $O_B(l^{-B-2})$ in expected sum distance, for
$1\le e\le k\le\eta_B l$. Replace from the top down. The shift
preserves the resulting uniform law past trit $l$, giving $R_l$.
To get $\|R_l-R\|_1\ll_B l^{-B}$ apply the same comparison
with just one extra trit to an independent stationary start
at each length $j\ge l$. The first $j+1$ output trits then
have density $R_{j+1}$, so
$\|R_{j+1}-R_j\|_1\ll_B j^{-B-2}$, then sum.
Linear combination proves (1).

We first bound $a_i=\int A^i1\,dm$. Start with density one,
advance by the independent gaps and retain each path at the
new point with probability equal to capped divided by incoming
density, using independent uniforms. A survivor at date $i$
with current density $u=(A^i1)(z)>0$ starts a test. Run the
fresh product $P_j=\prod_{k=1}^j r_{g_k}$ from one until it
falls below $1/2$ or reaches $2/u$, even if the path dies.
The duration has a uniform exponential tail since
$q=\mathbb E\sqrt{r_g}<1$. Bounded stopping followed by dominated
convergence gives mean one at exit, as the product is at most
$3/u$. The upper exit has probability at least $u/6$. On this
exit survival through the test has conditional probability at
most $1/(uP_j)\le1/2$ given the initial point and gap list.
Indeed that one list contributes $uP_j$ times its retention
probability to a density bounded by one.

Begin tests for all survivors at date $i_0$ and restart each
surviving path at each exit. If $s_i$ is the density starting
tests at $i$, with mass $b_i$, the expected mass killed in
those tests is at least
$\int s_i A^i1\,dm/12\ge b_i^2/12$, since $s_i\le A^i1$.
In $l$ dates from $i_0$, deaths in tests begun there, even
later deaths, total at most $a_{i_0}$. The mass summed over
those dates is at least $l a_{i_0+l}$ and at most $C\sum b_i$
by the duration bound. Hence $l a_{i_0+l}^2\ll a_{i_0}$
by Cauchy–Schwarz. Taking $i_0=\lfloor n/2\rfloor$ and
$l=n-i_0$ gives $a_n\ll(1+n)^{-1}$ by induction.

## 2. Stationary peaks

Let $Z_i$ follow the gap chain from $\sigma=R\,dm$ and put
$X_i=R(Z_i)$. Then
$$
 \Pr(X_i>u)\sim 2K_0/u,\qquad
 X_i=r_{g_i}X_{i-1}+E_i,\qquad
 E_i\ge0,\quad\mathbb E E_i^{1+\xi}<\infty                      \tag{2}
$$
for some $\xi>0$. The tail follows by integration. Given
$Z_i=z$, the incoming gap has probabilities $p_g=B_g/R$,
where $B_g=L_g R$. Thus $E_i=R-B_{g_i}$ at $z$. Write
$D=\sum_{g\ne h} B_g B_h$ over ordered pairs. We claim
$\int D R^\xi\,dm<\infty$, which bounds the required moment
by averaging over $p_g$. Indeed with $B=B_1$, $H=R(2z)/2$
we have $R=B+H$ and $D(z)=2BH+D(2z)/4$.
By [[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]] we may take $\xi>0$ with
$\int BH R^\xi\,dm<\infty$. For $B>H$ use $D(2z)/4\le H^2\le BH$.
Else $R(z)\le R(2z)$. Applying these bounds first to pairs of
gaps at most $N$, the doubled argument has cutoff $N-1$. Doubling
preserves $m$, so a geometric sum gives the claim uniformly in $N$.

There exist $0<a<d$ with
$$
 \Pr(X_0>u,\ X_l>u)\ll
 \begin{cases}
 q^l/u+u^{-1-d},&1\le l\le u^a,\\
 u^{-2},&l>u^a .
 \end{cases}                                                    \tag{3}
$$
Choose $e>0$ small with $(1-e)(1+\xi)>1+4e$,
$a<e/10$ positive, and $d=e/3$. In the short range exclude
any $E_i>u^{1-e}$ through $l$, costing $O(u^{-1-4e+a})$.
Also exclude a product ending at $l$ above $u^{e/2}$. These
reversed products form a mean-one martingale independent of
$X_0$, so intersecting with $X_0>u$ costs $O(u^{-1-e/2})$
by the maximum inequality. The additives then sum to
$O(l u^{1-e/2})=o(u)$ after propagation. The remaining event
has probability $O(u^{-1}\mathbb E\min(1,2P_l))\ll q^l/u$.
For larger $l$, $R_l(Z_l)$ uses only fresh gaps and under
$\sigma$ exceeds $u/2$ with probability $O(1/u)$ by the
conditional mean identity. Replacing $X_l$ at tolerance
$u/2$ costs $O(u^{-3})$ by (1), Markov's inequality, and
$\sigma(S)\ll\sqrt{m(S)}$ from the Haar tail.

For a fixed positive integer $J$ put
$d_J=\mathbb E\max_{0\le i<J}P_i$ with $P_0=1$. We obtain
$$
 \mathbb E(1-u/\max_{1\le i\le J}X_i)_+
          \sim K_0 d_J/u,\qquad d_J/J\longrightarrow
 \theta=\mathbb E(1-\sup_{i\ge1}P_i)_+>0 .                      \tag{4}
$$
Starting at $X_1$, replacing subsequent values by products
times $X_1$ changes the maximum by at most $C_J\sum_{i=2}^J E_i$.
For fixed $\epsilon>0$ this exceeds $\epsilon v$ with probability
$o(1/v)$. The products are bounded for fixed $J$ and independent
of $X_1$, so squeezing and letting $\epsilon\downarrow0$ gives
tail $2K_0 d_J/v$ asymptotically. Integrate against $u\,dv/v^2$
for $v\ge u$. Removing the initial one from the maximum of
products up to time $J$ leaves expectation $d_J$ by independence
and $\mathbb E r_g=1$. Thus $d_{J+1}-d_J$ tends to $\theta$.
The latter is positive since a small first factor can be followed
with positive probability by a fresh product never exceeding two.

## 3. The loss under successive caps

Set $Qf=L(Rf)/R$ on the stationary support. This is conditional
expectation of the preceding value given the new point. Starting
at $R/u$ without an initial cap, define
$$
 D_i=1-u A^i(R/u)/R,\qquad D_0=0,\qquad
 D_i=\max(d,QD_{i-1}),\quad d=(1-u/R)_+ .
$$
All identities here are $\sigma$-almost everywhere. For fixed $J$,
$$
             \int D_J\,d\sigma=K_0 d_J/u+o_J(1/u).              \tag{5}
$$
In fact $D_i(Z_i)\le\mathbb E(W_i\mid Z_i)$ for
$W_i=\max_{1\le j\le i}d(Z_j)$, $W_0=0$, by the Markov
property and convexity. The increase of the integrated
difference at step $i$ is at most
$$
 \mathbb E\big(\mathbf1_{X_i>u}
 |W_{i-1}-\mathbb E(W_{i-1}\mid Z_i)|\big)
$$
by the Lipschitz property of the maximum and its linearity
for $d=0$ on nonnegative inputs. Sample a second independent
past given $Z_i$. Jensen bounds this display by the probability
of $X_i>u$ and a disagreement in the last $i$ steps. Outside
a set of probability $O_J(u^{-1-\xi})$, (2) implies that on
$X_i>u$ all earlier $X_j$ on the first past are at least
$2^{-J-1}u$ for $i\le J$. Indeed all amplified errors then
sum to at most $u/2$ and the products are at most $(3/2)^J$.
Until the first disagreement, the probability of choosing a
different predecessor at date $j$ given the first past is
$E_j/X_j$. Its expectation on $X_j\ge2^{-J-1}u$ is
$\int_{R\ge2^{-J-1}u}D/R\,dm=O_J(u^{-1-\xi})$, using Section 2's
pair sum $D$. Summing and using (4) proves (5).

Split $l$ dates into blocks of $J$ and a possible shorter
remainder. Restart each block's deficit at zero and transport
its final deficit to date $l$ by $Q$ alone. The sum $D^*$ of
these outputs dominates $D_l$. Its integrated excess is bounded
by the sum of $\Pr(X_i>u,X_j>u)$ over $i<j$ in different blocks.
Indeed if the preceding transported parts at a step are $v$
from older blocks and $w$ from the current block, replacing
$\max(d,v+w)$ by $v+\max(d,w)$ costs at most $v\mathbf1_{R>u}$.
Older errors propagate by at most $Q$, and $v$ is bounded by
the conditional expected count of high dates in earlier blocks.
At separation $r$ there are at most $l\min(1,r/J)$ pairs.
Thus (3) bounds the integrated error by
$$
           O(l/(uJ))+o(l/u)+O((l/u)^2).                         \tag{6}
$$

Each full block transported at least $u^a$ further steps
contributes $R\int D_J\,d\sigma+o_J(1/u)$ to $R D^*$ in
$L^1(m)$. Indeed $RQ^r f=L^r(Rf)$. In
$R D_J=R-u A^J(R/u)$ replace both occurrences on the right
by $R_k$ for $k=\lfloor u^{a/2}\rfloor$, with error smaller
than any power of $1/u$ by (1) and contraction. The resulting
function uses at most $k+J$ trits, so (1) applies again.
The remaining blocks cost $O((u^a+J)/u)$ in norm by the union
bound. For $l/u\to v\in(0,1]$, (5) and (6), followed by
$J\to\infty$, yield with $c=K_0\theta$
$$
 \limsup\|u A^l(R/u)-(1-cv)R\|_1\le C v^2                       \tag{7}
$$
with an absolute $C$.

For $l/n\to t>0$ and fixed $b>0$ it follows that
$$
 n A^l(bR/n)\longrightarrow V_t(b)R,\quad
 V_t(b)=\frac b{1+cbt},\qquad
 n A^l1\longrightarrow V_t(\infty)R,\quad
 V_t(\infty)=\frac1{ct}                                         \tag{8}
$$
in $L^1(m)$. For the first limit split the times into $p$
nearly equal pieces and restart piece $j+1$ at $b_jR/n$
where $b_j=V_{jt/p}(b)$, $0\le j<p$. For large fixed $p$
use (7) at $u=n/b_j$, so $v=b_jt/p\le1$. Taylor expansion
of $b_{j+1}$ gives limiting upper error $O_{b,t}(p^{-2})$
per piece after multiplying by $n$. Contraction adds these
errors, and $p\to\infty$ gives the result. Clipping the input
initially costs $O_b(n^{-2})$ before scaling by the Haar tail.
Thus comparison with one bounds the limiting negative part
in the second limit by $1/(ct)-V_t(b)$ in integral.

For the upper comparison reserve $\lfloor\epsilon n\rfloor$
initial dates with $0<\epsilon<t$. Cap for $k=\lfloor\delta
\epsilon n\rfloor$ dates and drop caps for the rest of the
reserved time. For sufficiently small $\delta>0$, (1) compares
this upper bound with $a_k R$ to error $o(1/n)$, since $A^k1$
uses $k$ trits. By Section 1, $a_k\le C_\epsilon/n$ for fixed
$\delta$. Use the first limit with this upper coefficient
on the remaining dates. The limiting coefficient is at most
$1/(c(t-\epsilon))$. Sending $\epsilon\downarrow0$ and
$b\to\infty$ proves (8).

## 4. The reference measure on each integer level

Use the tree and notation of the statement. Put $w(y)=1/y$,
$P f(y)=\sum_{Ux=y,\ x>1} f(x)$, so $wKf=P(wf)$.
By [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|L16023, proof Section 1]], $P^j w\to F$
in sum norm on each fixed level, $PF=F$, $H(y)=yF(y)\gg1$
on units, and $F=0$ on leaves. In particular the level mass
$B_i=\sum_{D_i}w$ tends to $M=F(1)>0$.
By [[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169 with the whole real interval]],
$F(y)=\kappa d(y)$ for each odd unit in the tree. Every arrival
counted here is a first visit to $y$, since the only cycle vertex
in the odd tree is the root and we removed its loop. Multiples
of three are visited only from their doubles and themselves, so
this identity extends to leaves. Write $\nu$ for the finite ray
measure with cylinder masses $F(y)$, and $Y_i$ for its site
at depth $i$. Its total is $M=\kappa d(1)$.

Fix $\alpha=1/1000$ and call $y\in D_i$ high if
$y\ge2^{\alpha i}$. We need the following three comparisons.

First, for any nonnegative function $f$ of $k\le\eta i$ trits,
with sufficiently small fixed $\eta>0$,
$$
      \sum_{y\in D_i\ {\rm high}} f(y)/y\ll\int f\,dm .           \tag{9}
$$
In fact for any subset $E$ of a level $D_j$, $0\le j\le i$,
restrict to descendants of $E$ (including $E$ when $i=j$).
Within the sum, prescribing one trit class modulo $3^k$ replaces
the unrestricted reciprocal mass of those high descendants by
$3^{-k}$ times that mass with additive error $O(3^{-k}i^{-8})$
provided no visit to level $j$ occurs during the short initial
test below. We use this refinement only when $j$ is fixed with
$E$ a single fixed vertex, or $i-j\ge c_0 i$ for fixed $c_0>0$.
In the latter case $\eta$ may depend on $c_0$.

Here are details. For the whole level, and also a fixed target
$z\in D_j$, take octaves of index $h=\lfloor\log_2 y\rfloor$
above the cutoff including the initial partial octave. In
each full octave use blocks of $2^l$ consecutive odds,
$l=\lfloor h/8\rfloor$. The pair $(T^l y,J_l(y))$ with odd
count $J_l$ decides the test, since there is no earlier hit of
one or of $z$ for large $i$. For a moving $E$ truncate first
at $h\le C i$ and take $l=\lfloor c_1 h\rfloor$ with $c_1$
small enough that $l<i-j$ and $l\le h/8$. Apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]] with exponent twelve, progression
step two, and modulus $3^k$. The step times modulus is below
the permitted power of $2^l$ for small enough $\eta$.
The prescribed trit class is one class of the progression
index. Its proportion is $3^{-k}(1+O(3^k2^{-l}))$.
Freezing $1/y$ costs relative error $O(2^{l-h})$.
A partial block costs $O(3^{-k}2^{l-h})$ for the prescribed
sum by counting, including rounding. These errors sum over
octaves as claimed. For the moving test the discarded mass
is $O(2^{-Ci/2}C_2^i)$ since
$\sum_{D_i}y^{-1/2}\le C_2^i$ by $y/x\le4\cdot2^{-g}$ on an
edge of gap $g$. Choose $C$ large first. This proves the
comparisons, using boundedness of $B_i$ for (9).

Second, as $i\to\infty$, for any $i^{1/3}\le k\le\eta i$
(decrease $\eta$ below $\alpha/2$),
$$
 \sum_{D_i\ {\rm high}} |F(y)-w(y)R_k(y)|=o(1),\qquad
 \sum_{D_i\ {\rm low}} F(y)=o(1).                               \tag{10}
$$
Indeed [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|L16023, proof Section 1, (7) and the height bound]] gives $P^k w(Y_i)/F(Y_i)\to1$ almost surely
for each such deterministic sequence, and $Y_i\ge2^{i/32}$
eventually almost surely. Convergence in sum norm on the
moving level follows by integrating the bounded negative
part of the ratio difference and using total masses
$B_{i+k}\to M$. Leaves have zero on both sides. On high sites,
$K^k1$ differs from $R_k$ by relative $O(k2^{k-\alpha i})$.
Indeed every inverse site is at least $y/2^k$ since $Ux\le2x$,
and admissibility is exactly the trit test with no root loop
encountered. Each weight gains the factor $1+1/(3x)$ for child
$x$. This proves (10) and also $H(Y_i)/R_k(Y_i)\to1$ almost
surely. Low sites have reciprocal mass $o(1)$ as well. For
units use $F\gg w$ and the stronger almost sure height bound.
For leaves use $Ux\le2x$ and $K1\le4$ at the preceding level.

Consequently for any $\epsilon>0$ there is a set $E$ of rays
of mass at least $M-\epsilon$ with all its sites high from a
common index onward and
$$
       \nu(E\cap\{H(Y_i)>u\})\ll_E 1/u
                \quad(u\ge1,\ i\ge0).                           \tag{11}
$$
Require $H\le2R_{\lfloor\eta i\rfloor}$ along these rays
from that index and keep finitely many earlier prefixes.
Use (9) and the integrated finite-density tail of Section 1.

Third, any flow bounded by $n/y$ up to depth $i\asymp n$
has mass $o(1)$ on low sites there. Call an odd vertex bad
if small or if the first $k=\lfloor(\log_2 y)/4\rfloor$
shortcut steps contain more than $11k/20$ odd departures.
Bad vertices have finite total reciprocal sum. Indeed each
$k$-bit parity word occurs once per $2^k$ starts by the
odd multiplier after lifting a prefix by $2^j$ at date $j$.
Use a fair binomial bound on each octave. From a good site
take $k$ steps and strip remaining twos. No earlier hit of
one occurs, and the binary log falls by at least $k/10$ by
$T^k y\le 3^{11k/20}(2^{-k}y+1)$, summing the odd additions.
From a bad site take one odd step, increasing log height by
at most one. Partitioning the path to one this way, a low
site at depth $i$ forces $\gg i$ distinct bad sites. For
fixed $J$, all but at most $J$ of these exceed $J$. Integrate
the count using capacities $n/y$, divide by $i$, and then
let $J\to\infty$. This proves the assertion uniformly.

## 5. Transferring a finite horizon

Take capacities $n/y$ to depth $m'$ with terminal cap also
bounded by $bF(y)$ when $b<\infty$. Set
$$
 v_{m'}=\min(n,bH)\quad(b<\infty),\qquad v_{m'}=n\quad(b=\infty),
 \qquad v_i=\min(n,Kv_{i+1}).
$$
The maximum mass through a subtree at $y\in D_i$ is $v_i(y)/y$.
The same recursion gives the minimum cost of a separating cut
with the indicated terminal costs. Indeed take the site or the
union of optimal child cuts. For flow, split proportionally to
the child maxima if their sum is positive. All sums are finite
by $K1\le4$, even with countably many children.

For $m'/n\to t>0$, $i/n\to s\in(0,t)$,
$$
        \sum_{D_i\ {\rm high}}
       |v_i(y)/y-V_{t-s}(b)F(y)|\longrightarrow0 .              \tag{12}
$$
Put $k=\lfloor\sqrt n\rfloor$ and split the length $m'-i$
into a large fixed number $p$ of blocks of asymptotically
equal lengths $l\sim n(t-s)/p$, with $l+k\le\eta i$.
At an output depth $j\ge i$ on high sites the recursion over
one such block with a common nonnegative input differs from
the trit recursion with cap $n$ by at most
$O(n l2^{l-\alpha j})$ pointwise, by the weight comparison
in Section 4. Minima preserve a multiplicative comparison.

For the first block the input model is $n$ for $b=\infty$,
or $\min(n,bR_k)$ otherwise. For later blocks take
$V_r(b)R_k$ with $r$ the limiting elapsed length divided by
$n$. By (8), contraction, and the Haar tail, the model output
differs in Haar mean absolute value by $o(1)$ from
$V_{r+(t-s)/p}(b)R_k$, using $r=0$ on the first block.
Both functions use at most $l+k$ trits. Thus (9) transfers
this error to reciprocal mass at the high outputs.

High input errors in reciprocal mass cost at most their sum
since $wKf=P(wf)$ and $P$ contracts sum norm. Initially this
error is $o(1)$ by (10), then by induction. A low input $x$
at depth $j+l$ feeding a high output at depth $j$ must have
$$
 2^{\alpha j-l}\le x<2^{\alpha(j+l)},\qquad
 G_l\le(\log_2 3+\alpha)l+o(1).
$$
The second bound follows by multiplying the $l$ exact weights,
since $x/U^l x\le2^{\alpha l}$. Thus at least $l$ of the first
$\lceil 17l/10\rceil$ shortcut departures are odd. Take $p$
large enough that this parity length is less than
$\alpha j-l-2$. The binomial bound on whole octaves gives
exponentially small reciprocal mass even after summing over
$O(n)$ octaves and multiplying by $n+O_b(2^k)$, bounding the
possible input error (with a fixed constant for $b=\infty$
after its first block). This proves the induction and (12)
by (10).

We now have
$$
                      v_0(1)/M\longrightarrow V_t(b).           \tag{13}
$$
At $i=\lfloor sn\rfloor$, use (12) and the third comparison
of Section 4 on an optimal flow. The upper limit is at most
$V_{t-s}(b)$. For the reverse bound send $V_{t-s}(b)\nu$
restricted to $E$ of (11), deleting paths on which
$V_{t-s}(b)H>n$ anywhere through depth $i$. For $s<t/2$
this loses $O_{E,t}(s)+o(1)$ mass by (11). At $i$ all remaining
sites are high. Reduce arrivals to at most $v_i/y$ there,
reducing earlier mass accordingly. This costs $o(1)$ by (12),
and what remains extends to the terminal level. First send
$s\downarrow0$, then exhaust $E$. This proves (13).

## 6. Minimum cuts

Write $F_n(1)$ for the original maximum with capacities $1/y$,
so (13) gives $nF_n(1)/M\to1/c$. For any minimum cut to $D_n$
let $\tau$ be its crossing depth on a ray, and put
$$
 W_j=\frac nM\sum_{\text{cut sites of depth }<j}1/y,\qquad
 S_j=\nu\{\tau\ge j\}/M .
$$
There are no redundant sites since each capacity is positive.
Every surviving subtree has a minimizing continuation and
every maximum flow saturates all cut sites by equality of
the total costs. For $j/n\to s\in(0,1)$, (12), the low-site
bound for this maximizing flow scaled by $n$, and (10) give
$$
           nF_n(1)/M=W_j+S_j/(c(1-s))+o(1).                    \tag{14}
$$
Indeed the continuation cost on each surviving depth-$j$
site is its maximum feasible mass from that site.

Terminate instead at $j$ with the finite reward $bF$ and
the cap $n/y$. The earlier cut sites and all surviving
depth-$j$ sites give a cut, so (13) implies that any limits
$(w,p)$ of $(W_j,S_j)$ satisfy
$$
               w+bp\ge b/(1+csb) \quad(b>0).
$$
By (14) equality holds at $b=1/(c(1-s))$. Differentiation
gives $p=(1-s)^2$ and $w=s/c$. Boundedness and uniqueness
give convergence, also at the endpoints by monotonicity
and total masses. This proves both depth laws.

Finally let $P_{n,j}$ be the depth-$j$ probability of any
flow carrying $(1-o(1))F_n(1)$ to depth $n$, and
$V_j=\nu(Y_j\in\cdot)/M$. For $j/n\to t<1$, (12) and the
low-site estimate give uniformly in subsets $E\subseteq D_j$
$$
              P_{n,j}(E)\le V_j(E)/(1-t)+o(1)
$$
when $t>0$. At $t=0$ use a later depth $\lfloor sn\rfloor$
on descendants of $E$ and send $s\downarrow0$. Thus the
upper limit of the total variation distance is at most $t$,
also trivially at $t=1$. At any fixed $s<t$ the event of
crossing before $sn$ is visible at $j$. Its two probabilities
tend to $s$ and $2s-s^2$, since even a nearly maximizing flow
has total slack $o(F_n(1))$ on the cut. Taking the supremum
over $s<t$ proves the lower bound.
