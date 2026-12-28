---
name: theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/_proof
desc: |
  Control Fourier tails up to one lattice period of a record
  cell. Pass from exact integer equalities to a measure on
  a hyperplane and fill the prescribed marginal by symmetric
  restrictions. Analyze the support using endpoints of gaps.
tags: []
sources: []
created: 2026-12-27T06:33:54Z
updated: 2026-12-27T06:33:54Z
---

# theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/_proof

***

We prove the [claim](_index.md) using the joint residue bound of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
and the meeting estimate of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
We use Plancherel, weak compactness of finite measures of bounded mass on compact
spaces, and ordinary measure and probability theory. Sections 3 to 10 establish the
analytic estimates used below. Sections 15 to 20 treat the geometry and regularity
of the marginal. Sections 21 and 22 construct the joinings.

## 1. Scope and notation

Let $T(2n)=n,\ T(2n+1)=3n+2$. A component $B$ consists of all positive integers
whose futures meet a chosen future, possibly at unequal times. In a cyclic component
stop at the least odd cycle member, before departure. On a simple infinite future
run forever. Write
$$
 \alpha(x)=\begin{cases}3x/(3x+1)&x\text{ odd},\\1&x\text{ even},\end{cases}
 \quad A(x)=\prod_{\text{departures from }x}\alpha,\quad s(x)=x/A(x),
 \quad \nu_B=\lim_{X\to\infty}\frac1X\sum_{\substack{x\le X,\ x\in B\\x\ {\rm odd}}}\delta_{A(x)}.
$$
The limit is weak. Write $P_B=\nu_B/\|\nu_B\|$. Use $\lg=\log_2$, $\theta=\lg3$,
$\delta=\theta-1$, $\gamma=1-\theta/2$, $\kappa=2\gamma\ln2=\ln(4/3)$,
$e(t)=\exp(2\pi i t)$. A unit is an odd integer prime to three. On a native odd
departure the odd return is $Sx=(3x+1)/2^{g_x}$ with $g_x=v_2(3x+1)$. All
independent draws below use the probability normalization, possibly from different
components.

In the native case we use only the stop 1 or a simple future. Full membership means
the entire equivalence class under eventual meeting. Indeed meeting is transitive by
following the two meeting dates to the later one on the shared trajectory. Every
predecessor belongs. On the component of 1 the forward orbit after a meeting with
the lap hits 1, so first arrival is finite. On an escaping path any repeat would
force a bounded lap, and a simple positive integral path leaves every finite set.
Every path in its class eventually shares that tail. Initial halvings do not change
the mark. In particular neither restricting to one thin ray nor continuing the
product around a lap computes this law.

## 2. Distinguishing the map from nearby examples

On an odd edge $x\to y$ of duration $g$ record
$$
 c=2^g y-3x,\quad \beta=3x/(2^g y),\quad b=\beta/\alpha(x)=(3x+1)/(3x+c).
$$
A native positive integral edge passes $c=1$, with its unique odd output. A native
population must also include all predecessors, satisfy the stopping convention, and
have the indicated component membership. Unroll cycles before testing their edges. A
trap is not evidence of divergence.

| Control | Result before use of any native implication |
|---|---|
| $3x-1$ at $1,5,17$ | $c=-1$, slope too large. At 1 the ratio 2 is a power of two. |
| $3x+5$ at 19 | $c=5$, slope too small. |
| $3x+7$ at 5 | $c=7$, first ratio $8/11$, despite the match modulo six. |
| $1/17,19/5$ | Actual rational clocks pass the equation. On the numerator layers $c=17,5$ respectively. The integral population and residue sampling fail for the rational interpretation. |
| $5x+1$ at $1,13,17$ and 7 | $c=2x+1$, wrong slope and $1-\lg(5)/2<0$. The probe at 7 is finite only. |
| 445 | $(167,3)$ is native. $(83,4),(41,5)$ have $c=-7,-23$ and ratios $167/166,167/164$. Each alternative closes in 17 odd steps with duration 27. Their union is not a map. |
| $T_M$, $M=10^{12}+3$ | The fixed edge has $c=-M$, $\beta=3/2$. Stopping there hides the edit. Unrestricted slope products grow. |
| Growing rays | Signed ready changes have $c=-1$. Positive changes on ready rays have $c=1+2Q$ for $Q=2^s q$, positive odd $q$ divisible by three, at $x\equiv-1\bmod 2^{s+1}$. Finite links may have other offsets. |

For the last comparison fix an integer $s\ge0$. A ready site satisfies $2^{s+1}\mid x+1$. Take a
sufficiently large unit seed with this property and use one shortcut step, always
with odd output. For the signed ray take $s=0$ and subtract one from $(3x+1)/2$ when
that value is even. For the positive version add $Q$ exactly when $(3x+1)/2$ is not
ready. Since $T(x)+1=3(x+1)/2$ here, this restores readiness. Off the chosen rays
and finitely many linking odd departures use the native map. Require consistent
overlapping arrows, unit outputs at every edited odd return, a fixed finite
family of rays with their
offsets fixed, and a full component whose paths eventually follow one of these
growing rays. In the fixed trap comparison change just the odd departure from $M$ to
the shortcut self-loop.

**Native inputs.** The native affine, record, support and transport arguments
require the literal hypotheses above. No failing control is treated as a native
component. The odd cycles give finite empirical laps, for which finite images are
still discrete. The $5x+1$ probe supplies no limiting law. The two 445 policies must
be checked separately.

**Sparse changes.** The binary meeting test at large scales, and the positive
boundary for a bounded slowly changing mark, tolerate defects of power-saving count.
This includes $T_M$ and fixed ray edits. Thus those estimates alone cannot test the
exact edge law. The polynomial smoothing argument uses the stated measure estimates
on its two inputs. The distributional implications of those estimates are abstract
implications on the law, independent of its origin. They do not apply to a signed
correction regarded as a probability or turn finite laps into continuous laws.

**Signs.** To see the distinction on a manufactured end, follow the odd one of
$(3x\pm1)/2$, or add $0$ or $Q$ to $(3x+1)/2$ to retain readiness. These rules keep
unit outputs and grow by at least $4/3$ above the fixed initial cutoff. Unchanged
steps consume one factor of two of $x+1$, so changes recur infinitely. On a path
with actual clock values $p_x=A(x)=\alpha(x) A(y)$, telescoping $f(p_x)-\beta
f(A(y))$ instead of $f(p_x)-\alpha f(A(y))$ adds
$$
                    (\alpha(x)-\beta)\widetilde V(x)\delta_{A(y)}
$$
after weighting by incoming slope mass $\widetilde V(x)$. This is negative on a
signed change and positive on a positive change. The arrival values strictly
increase along the common tail and tend to 1. Finitely many rays in one component
eventually agree, so finite links cannot cancel infinitely many such charges. We
justify positive incident rows in §6. The actual survival variable uses $\alpha$
throughout. No slope charge occurs natively. The end coefficient at 1 cannot absorb
a charge below 1. Section 14 shows that the law for the ray edits passes the
smoothing tests despite these slope charges.

## 3. Elementary words, clock floor and digit mixing

A chronological parity word of length $n$ and count $j$ acts as $z\mapsto z/R+U$,
$R=2^n/3^j$, by composing $f_i(z)=(3^iz+i)/2$ for $i=0,1$. The parity map bijects
residues modulo $2^n$ with words by lifting a fresh bit at each step. A given
integer $y$ lifts to $x=R(y-U)$ precisely on $y\equiv U\bmod3^j$ (dyadic
denominators are units there). Integrality forces the parity word by reduction
modulo $2^n$. At fixed count compatible offsets are distinct, spaced by multiples of
$1/R$. For fair bits the real recursion gives
$$
 \mathbb E U=n/4,\qquad \mathbb E\sqrt U\le(2\sqrt2)^{-1}/(1-\rho),\qquad
 \rho=(1+\sqrt3)/(2\sqrt2)<99/100 .
$$
Before stopping, $s(Tx)=3^{x\bmod2}s(x)/2$ and $A(x)=A(y)(1-U/y)$ over a segment
ending at $y$.

For convergence, in $[2^l,2^{l+1})$ the number with more than $3l/5$ ones in $l$
steps is at most $r_0^l$, $r_0=(5/2)(3/2)^{-3/5}<2$, by exponential weighting. All
other outputs after $l$ steps are at most $3\cdot3^{3l/5}$ by the affine formula. On
a simple path those outputs are distinct, with at most $l$ omitted final sites. Thus
$$
 a_*=\exp\left(-\sum_{l\ge0}\frac{r_0^l+3\cdot3^{3l/5}+l}{3\cdot2^l}\right)
 \le A(x)\le1
$$
by $-\ln\alpha(x)\le1/(3x)$. The logarithmic loss above a cutoff tends uniformly to
zero. A segment through a cycle stopped on first arrival is simple.

**Digit mixing lemma.** On a consecutive block of $2^n$ integers, $x\bmod3^h$ may be
replaced by an independent uniform residue in any test of $(T^nx,j,x\bmod3^h)$
bounded by one, at cost $O_{D,\eta}(n^{-D})$ in the mean, for $h\le n^{1-\eta}$, any
fixed $\eta>0,D>0$. All occurrences of arbitrary inverse powers below permit the
constants to depend on the power.

This is the joint-distance bound of L13897 with step one, length $2^n$, time $n$,
and modulus $3^h$. For each fixed error power the modulus is eventually within the
permitted fixed power of the length. For blocks extending below one, translate by a
sufficiently large multiple of $2^n3^h$. The count and residue are unchanged and the
output translates by a known integer depending only on the count. Thus the test
pulls back without extra cost.

## 4. Record cuts and supply

Fix $b=1/128$ unless otherwise indicated. Put $W_i=i-\theta J_i$ for count $J_i$. A
record ending at $y$ has $W_i>bi$ on every nonempty suffix of length $i$, with its
own count. It includes the empty path. Summing the odd contributions $1/(3R_i)$ at
suffix distance $i$ gives
$$
                 0\le y-x/R\le C_b=1/(3(2^b-1)).
$$
Let $L_y(t,j)$ count the integral lifts at fixed length and count, divided by
$R$. Put $P L(t,j)=(L(t-1,j)+L(t-1,j-1))/2$, and $G(t,j)=2^{-t}\binom tj$ on its
triangle, zero elsewhere. Count integral lifts of either sign here,
even when the component applications below use only positive lifts.
This convention makes the ternary averages exact.

We give the needed uniform record estimates for any fixed $0<b<\gamma$. The starting
residues modulo three in a record cell have normalized discrepancy
$O_D((1+t)^{-D})$. To prove this, restrict to the displayed interval for $x$, impose
the endpoint, count, full inequality and comparisons $W_t-bt>W_i-bi$ for $i\ge
r=\lfloor bt/4\rfloor$, $i<t$. These tests are determined by $(T^rx,J_r)$ after the
interval restriction. Apply §3, with two partial blocks costing $O(2^r/R)$. A false
inclusion at some $i<r$ requires $W_i-bi\ge W_{2r}-2br$. That subword has odd
fraction at least $(1-b)/\theta>1/2$, exponentially unlikely on complete $2^{2r}$
blocks, with exponentially small normalized remainder. Cells failing the full
inequality are empty.

Prepending an even letter costs $1/2$, an odd letter $3/2$ on class two. Thus on
surviving cells $L_y=P L_y$ up to rapid errors, with killing at $t>0,\ W_t\le bt$. A
positive majorant is $G$ convolved with a unit source at zero plus $C_D(1+t)^{-D-4}$
on the triangle. It has bounded row sums and bounded masses on unit $W$ strips.
Indeed the fair walk after a first visit has exponentially small chance of returning
after $l$ steps for large $l$, by positive drift. On the killed boundary only cells
within one of $bt$ receive a contribution from surviving cells. For source dates
$\le\epsilon t$ the majorant there is exponentially small by positive tilted drift,
for sufficiently small $\epsilon$, and later sources cost arbitrary powers.
Consequently the signed source $L_y-P L_y$ has rapidly decreasing row norms. These
estimates imply

* the number of positive starts through $X$ with a record to $y\ge1$ is $O_b(X/y)$,
  by summing $R L_y$ on strips through $R\le2X/y$ for $y>2C_b$, and the trivial
  bound otherwise,
* $\sum_{|j-t/2|>t^{1/2+\epsilon}} L_y(t,j)\ll_{\epsilon,D}(1+t)^{-D}$, by splitting
  source dates at $t^{1/3}$ and applying the fair binomial tail,
* the row sums tend uniformly to $h_b(y)$, the sum of the signed source, and on
  $j=t/2+O(\sqrt t)$ one has $L_y(t,j)=G(t,j)(h_b(y)+o(1))$ uniformly. For the
  latter, convolve with $G$, use the factorial ratios on each fixed source
  translate, bound dates through $t/2$ by $O(t^{-1/2})$ per unit source, and use
  rapid tails beyond.

For positive supply take $b'=1/8$. Averaging the row over $y\bmod3^t$ gives the fair
probability of the suffix inequalities by lifting. This stays positive uniformly. In
reverse order start with sufficiently many zeros, then the sum of the probabilities
of falling below the boundary is less than half by a small negative exponential
moment of the tilted step. Uniform convergence of periodic rows gives a fixed
ternary cylinder of positive lower bound on $h_{b'}$. It is a unit cylinder since
multiples of three allow only the all-even word. For any odd unit $z$ take bounded
$g$ with $y=2^g z$ in that cylinder and $2^g-C_{b'}>2^{(g+1)/16}$. Such $g$ exist
uniformly since $v_3(4^{3^i}-1)=1+i$ by cubing, so two generates all ternary unit
groups. Append $g$ halvings. Every site at distance $i\ge1$ before $y$ exceeds
$2^{i/8}(y-C_{b'})>2^{(i+g)/16}z$. Thus arrivals at $z$ are strict at rate $1/16$.

With $H=\lg(X/y)$ take $|j-H/(2\gamma)|\le\sqrt H$ and $t=\lfloor H+\theta
j\rfloor$. At $(t-1,j-1)$ class two supplies one third up to rapid error. Prepend
the odd letter, whose full record inequality holds for large $H$. Central binomial
bounds give $\gg 2^H/\sqrt H$ starts per cell, positive and at most $X$. Strict
first arrival prevents duplication. Thus $\gg X/z$ odd starts reach $z$ strictly for
large $X/z$. For the stopped component take $z$ above the stop or the stop itself.
Every component has arbitrarily large units, by taking parents $(2^g z-1)/3$ with
$2^g z\equiv4\bmod9$ of a unit on its future.

**Root labels.** Cut at the first maximum of $W_i-bi$ on the entire path, now with
$b=1/128$. It exists since $2^{W_i}\le x/a_*$. The cut $u$ is odd since a further
even step increases the score. The prefix is a record. The label $u(x)$ is unchanged
after one step unless $x$ itself is eligible as a cut. In octave $l$, the number of
eligible sites is $O_B(2^{(1-d)l})$ with $d=1/25$. Indeed if the next $l$ steps
occur, the first $l$ bits must have odd fraction at least $(1-b)/\theta>5/8$, whose
binomial exponent in base two is below $24/25$ by weighting with $(5/3)^j$. If the
stop is reached sooner, fix length $r$ and count. Summing $R_i T^i
u-R_{i-1}T^{i-1}u=R_i/2$ at odd departures and zero at even departures (with prefix
through step $i$) gives $0\le R_r z-u\ll_b2^{br}$ for terminal $z$ since $W_i\le
bi$. This gives $O_B((l+1)^2 2^{bl})$ sites. In particular the fraction through $X$
cut at $u\ge Y$ is $O_B(Y^{-d})$ by the record bound. Every union of root labels
therefore gives a mark invariant off the same sparse set. Even starts inherit the
odd-part label.

## 5. Meetings with growing shifts

For a random residue modulo $2^m$, let $E_m(d')$ denote failure of $x,x+d'$ to meet
by date $m$ with equal odd counts at the same date. For every integer displacement,
$$
            \Pr E_m(d')\ll (1+\lg(2+|d'|))\ln(2+m)/\sqrt m.             \tag{1}
$$

Indeed this event depends only on the residue, since lifting by $2^m$ preserves both
words and changes both endpoints by the same amount when the counts agree.
Equal-count meeting persists. Apply L14135 with initial count offset zero and
intercept $d'$ on a sufficiently high positive block. Its bound
$O((1+\sqrt{\ln(2+|d'|)})/\sqrt m)$ suffices. At zero shift there is no failure.

We also need formal equal-length words merging $u,u+k$ for integer $k\ne0$. For even
$k$ use both even letters to halve it. For odd $|k|>1$ use $01,10$ or the reverse to
take the integral choice $(3k\pm1)/4$, strictly decreasing its absolute value. At
$k=1$ the words $001,100$ give the same numerator $3u+4$ over eight. Reverse at
$-1$. These are identities of affine maps.

## 6. A positive boundary for moving tests

Let $H(x)=1_{x\in B}1_{u(x)\in J} f(A(x))$ for any root list $J$ (including all),
$|f|\le1$ and Lipschitz constant $K$. The following argument also works, with the
difference constant enlarged to at least one, whenever $|H|\le1$, $|H(Tx)-H(x)|\le
K/x$ off $O(2^{(1-c)l})$ sites per octave for some fixed $c>0$, and $H(2x)=H(x)$ up
to errors negligible in density. Implicit constants can depend on that uniform
exceptional bound. First, for fixed $H$, the Cesaro mean exists as shown below.
Write $D_o(H)=\lim_{X\to\infty}X^{-1}\sum_{x\le X,\ x\text{ odd}}H(x)$.
This normalization keeps the odd contribution to the all-start mean. Put
$$
 \psi(t)=e^{-|t|/10}/20,\quad
 B(t)=\tfrac12\left(\int_t^{t+1}\psi(v)\,dv-\int_{t-\delta}^t\psi(v)\,dv\right).
$$
Here $B(t)$ denotes a real kernel, distinguished by its argument from the component.
It has integral $\gamma$, is positive and comparable to $\psi(t)$ since $\delta
e^{(1+\delta)/10}<1$, and has derivative bounded by a constant times $\psi$. For
$l-\lg(2+K)=H_0\ge 2$,
$$
              \sum_{x\ge1}B(\lg x-l)\frac{H(x)}x
                       =\kappa D_o(H)+O_D(H_0^{-D}).                  \tag{2}
$$

To prove this, write $Q(I)=\sum_{\lg x\in I}H(x)/x$. Fix $0<c'<\min(c/8,1/8)$,
decreasing $c$ to at most one if necessary. On any interval of length at most 4 near
$v$ with $h=v-\lg(2+K)$ large, one may insert an independent uniform starting
residue modulo $3^a$ in any bounded residue test for $a\le n^{1-\eta}$, where
$n=\lfloor c'h\rfloor$. Replace $H(x)$ by $H(T^nx)$. The ordinary errors cost $O(n
K2^{n-v})$. Images lie below $2^{v+n+O(1)}$ and the inverse multiplicity is at most
$2^i$ at date $i$, hence the total exceptional cost is exponentially small. Apply §3
and partial summation, with incomplete blocks costing $O(2^{n-v})$. The resulting
error is $O_D(h^{-D})$. This applies to any interval endpoints and to log weights of
uniformly bounded variation on that band.

Invert one step on a unit interval $I$ or subinterval. Even parents cost $1/(2y)$
and odd parents $(2y-1)/3$ cost $3/(2y)+O(y^{-2})$ on residue two. The real endpoint
shift costs $O(2^{-v})$. Removing that residue restriction gives
$$
                Q(I)=\tfrac12 Q(I-1)+\tfrac12 Q(I+\delta)+O_D(h^{-D}).
$$
Thus $F(v)=[Q((v-1,v])-Q((v,v+\delta])]/2$ differs between any two points at
distance at most one by $O_D(h^{-D})$, by subtracting cumulative sums. Telescoping
to infinity gives a limit with arbitrary inverse-power accuracy. Integrating $F(v)$
against $\psi(v-l)$ gives exactly the left side of (2). The region $|v-l|>H_0/2$
costs exponentially little by the uniform octave bound.

For existence at fixed $H$, (1) with fixed shift first and any fixed number of steps
shows $\sum_{x\le X}|H(x+d')-H(x)|=o(X)$ by sending the step bound to infinity. The
accumulated step errors for fixed times have zero mean by bounded multiplicity.
Doubling follows directly, and tripling follows from $T(2x+1)=3x+2$ and
translations. On any subsequence of scales $X$ take a further one where the
primitives of $H(\lceil Xt\rceil)$ converge locally uniformly by boundedness. Their
limit $P$ satisfies $P(at)=aP(t)$ for $a=2,3$ by these identities and replacing
subprogressions by full intervals via fixed translations. Density of $2^{\mathbb
Z}3^{\mathbb Z}$ gives $P(t)=Ct$. Partial summation along this subsequence gives
$F(\lg X)\to\gamma\ln(2)C$. Its already established unique limit fixes $C$ on every
subsequence. Even starts contribute half, giving (2). In particular the weak laws
for all root lists exist by continuous approximation. The uniform cut tail proves
countable additivity in the labels. The supply in §4 proves positive mass.

**Incident rows on the ray edits.** Here are details for the interpretation in §2. A
strict path to $z$ at rate $1/16$ visiting $v>z$ earlier costs
$O((X/z)(v/z)^{-1/40})$ starts. Cut the prefix to $v$ at the first maximum with tilt
$1/256$, site $w$, and let $r$ steps remain to $v$. Strictness gives
$r\le16\lg(w/z)$ and $v\le 2^r w$. The passing part gives $0\le R_r v-w\ll
2^{r/256}$ as in §4. On $2^j\le w/z<2^{j+1}$ this allows $O((1+j)^2 2^{(j+1)/16})$
choices after specifying length and count. Multiply by $O(X/w)$ and sum from
$j\ge(\lg(v/z))/17-1$. On finitely many geometric rays, changed sites above $Cz$
therefore remove less than half the supply for fixed sufficiently large $C$.

At any fixed unit $y$ take more candidate parents $z=(2^g y-1)/3$ with $2^g
y\equiv4\bmod9$ than there are rays, at large exponents separated by a fixed
multiple of six. An obstructing edit in $[z,Cz]$ must reach $z$ natively in at most
$m=\lceil16\lg C\rceil$ steps. Choose spacing so large that a ray between two such
windows takes more than $m$ steps, using eventual growth at most two. If one ray
obstructs two candidates arbitrarily far out, pass to a subsequence of fixed
intervening ray length $l>m$ (bounded by geometric growth) and fixed native words of
lengths $t_i\le m$, counts $j_i$. The candidate ratio tends both to a power of two
and to $(3/2)^l3^{j_2-j_1}2^{t_1-t_2}$, impossible. Thus a clean parent and positive
clean supply exist.

For clarity, existence of fixed incoming slope limits on these ends follows by first
stopping at a prescribed odd target $y$ before any edit. Use the clean first-hit
partial product times hit indicator as $H$ (allow the target itself). In $(t,j)$
coordinates of actual time and odd count to $y$ let $Q(t,j)$ sum $H(x)/x$ over all
integer starts. Then $E=Q-PQ$ is absolutely summable. Indeed on a strip $l\le
t-\theta j<l+1$ hits have $x\asymp_y 2^l$ by the simple clock bound. The residue
replacement of §6 applies even with arbitrary bounded tests of $(t,j)$ by carrying
these labels from date $n$ with shift $(n,J_n)$, treating early edits or the target
as exceptions, and $n$ a small fixed fraction of $l$. The same inversion by parents
gives arbitrary inverse powers of $l$ in first norm by testing signs on all cells.
The finitely many rays have $O(1+l)$ edited sites in the relevant multiplicative
ranges through date $n$, and their inverse multiplicities through that date sum to
$O((1+l)2^n)$, negligible on this strip. Low strips have finite mass since sites are
bounded there, and there is a floor. Thus $Q=G*E$ by triangular recursion, and
$\sum_t Q(t,j)\to 2\sum E$ since $\sum_t G(t,j)=2$ by the binomial series. The
factor two accounts for initial doublings for $j>0$. We also have $\sum E=\kappa
D_o(H)$. Indeed summing $E$ up to $t-\theta j\le L$ gives the signed half-difference
of the two adjacent strips as for $F$. Its long Cesaro average in $L$ is $\gamma$
times the logarithmic mass per unit length, unchanged by replacing $t-\theta j$ by
$\lg x$ up to bounded displacement, hence $\kappa D_o(H)$. Clean supply and the
clock floor make this positive at unit targets. For an edited end split first hits
by their first changed departure strictly before the target, or by no change. Only
finitely many such sites precede a fixed target on the finitely many eventually
coalescing growing rays and finite links. Append the fixed continuations with their
positive weights and shift the odd index. This proves the claimed existence and
positivity and proves the incident row assertion.

## 7. Uniform cancellation on spatial intervals

Take a large parameter $L$, any $0<\epsilon<1/10$, and a nonnegative Lipschitz
partition of unity $\chi_i$ on the mark range, supported on intervals of length
$O(2^{-17L/20})$ with bounded overlap, and $\sum_i|\chi_i(a)-\chi_i(b)|\ll
2^{17L/20}|a-b|$. Triangular hats suffice. Use a finite partition at each $L$. For
the submeasure $\sigma$ of **any** root list,
$$
 \sum_i\ \sup_{c_0 2^L\le|\xi|\le C_0 2^{21L/20}}
       \left|\int\chi_i(u)e(\xi u)\,d\sigma(u)\right|
                          \ll_{\epsilon,c_0,C_0} L^{-1/2+\epsilon}.     \tag{3}
$$
Here $0<c_0<C_0$ are fixed. The same holds with a fixed bounded Lipschitz
multiplier, including in the refinement in §9 where mass refers to the original
list. Indeed one can normalize the multiplier to have modulus at most one and freeze
it with the hats. We give the details of summation inside the estimate.

Choose one frequency and an aligning complex scalar of modulus one per hat. Group hats
by frequency octave $[2^j,2^{j+1})$ in absolute value. Write $f_j$ for the resulting
sum of modulated hats and $g_j$ for the corresponding sum of unmodulated hats. Then
$|f_j|\le g_j,\ \sum g_j=1$, with Lipschitz constants $O(2^j)$ and $O(2^{17L/20})$
respectively. Put $r=L^{\epsilon/4}$ and use (2) for $f_j$ at $l=j+r$. Errors are
arbitrary inverse powers of $L$ even after summing $O(L)$ groups. On the boundary
truncate to $|\lg x-l|\le r/4$, at exponentially small cost in $r$.

Average the boundary over shifts $0\le d'<D_0=\lceil2^{2r}\rceil$, changing
variables in the integer sum and keeping the weight and truncation unshifted. This
costs $O((1+r)D_0 2^{-l+r/4})$ by the kernel derivative and endpoints. Take
$m=\lfloor L^{1-\epsilon/2}\rfloor$. Outside $E_m(d')$ and visits by either path to
an exceptional site in the first $m$ steps, membership and root agree. The latter
visits cost exponentially little in $L$ as in §6 since $m=o(L)$. Equal counts give
the exact identity
$$
               s(x+d')=s(x),\qquad A(x+d')=A(x)+d'/s(x).
$$
Freeze the hats at $A(x)$, extending them in a neighborhood if needed. This costs
$O(2^{17L/20} D_0 2^{-l+r/4})$ using total variation of the partition. In the
predicted expression averaged over **all** shifts, each individual geometric average
has magnitude at most $1/(2D_0\|\xi/s(x)\|_{\mathbb R/\mathbb Z})\ll_B 2^{-3r/4}$
since
$a_*2^{-5r/4}\le|\xi|/s(x)\le 2^{1-3r/4}$. Thus it remains to bound the failures
against the corresponding $g_j$ at either endpoint. Counting the failures separately
by their unweighted total in each octave would lose a factor of order $L$.

**Removal of a binary event.** For either sign of the displacement let $E$ be the
applicable failure cylinder, of probability $p_E$. For $H_j=1_B1_{\{u(x)\in
J\}}g_j(A(x))$, on a unit log band $v\le\lg x<v+1$ in the truncated range, we claim
$$
                   \sum_{x\in E\ {\rm in\ band}} H_j(x)/x
              \ll p_E D_o(H_j)+O_D(L^{-D}).                           \tag{4}
$$
First pass $m$ steps to $y=T^m x$. The cost of replacing the mark is exponentially
small by its coarse Lipschitz constant and the sparse-exception estimate. Retain
words with $J_m\le3m/5,\ U\le L^M$ for a sufficiently large fixed $M=M(D)$, losing
arbitrary powers by parity blocks, the first moment and exponential tails. Fix count
$a$ and $R=2^m/3^a\ge1$. Then $y$ lies in a band of bounded width about $v-\lg R$
and $1/x\le 2/(R y)$. Extend the band for an upper bound. The periodic weight
$$
          W_a(y)=R^{-1}\sum_{\text{retained words in }E,\ J_m=a}
                                  1_{\{y\equiv U\bmod3^a\}}
$$
has supremum at most $1+L^M$ by spacing, and mean the fair probability of its list.
The residue replacement in §6 at $y$ applies because the log margin above the coarse
Lipschitz constant is $\gg L$ and $a\le m\le(c'L/10)^{1-\epsilon/4}$ for large $L$.
Choose the power to pay for the polynomial supremum and the count sum. The remaining
unweighted band sum of $H_j(y)/y$ is $O(D_o(H_j))+O_D(L^{-D})$ by positivity of the
kernel in (2) centered on that band. Summing the list probabilities proves (4).

For the translated error substitute $x'=x+d'$ and use $E_m(-d')$, enlarging the band
by a bounded amount. Summing (4) with the exponentially decreasing kernel costs a
bounded factor. Now (1) is $O_\epsilon(L^{-1/2+\epsilon})$ uniformly in these
displacements and $\sum_jD_o(H_j)\le1$. This proves (3). In particular the ordinary
Fourier bound holds for every root union by summing the partition at a common
frequency.

**Logarithmic version.** Uniformly for root lists we also have
$$
                       \left|\int e(\lambda\ln u)\,d\sigma(u)\right|
                                  \ll_D(\lg|\lambda|)^{-D}.          \tag{5}
$$
Here is a direct boundary proof using (2). Take $\lambda>0$, $L=\lg\lambda,\
n=\lfloor L/10\rfloor,\ l=L+n/40$. Truncate to unit bands $v$ with $|v-l|\le
n/100+2$, at exponentially small cost. Retain forward words with $|j-n/2|\le
n^{51/100}$ and $U\le H=2^{n/100}$, losing arbitrary powers. We must transfer root
membership through these steps. If the cut is before date $n$, some site there is an
eligible cut. For this particular choice of $n$, use the global root tail of §4.
Every such cut is $\ge 2^{v-n}$, so its fraction in the band is exponentially small.
If the cut is at or after $n$, the endpoint has that same root. Thus using the
endpoint label on the entire retained list costs only this small error.

For each count $R\ge2^{n/6}$ eventually. Put $Y=2^v/R$. Replace $1/x$ by $1/(R y)$,
and $\lg x$ in the kernel and cutoff by $\lg(R y)$. Relative and smooth errors are
$O(H/Y)$ and the band endpoints cost $O((1+2^n H)/2^v)$ by counting the original
integers. Taylor expansion gives
$$
 \lambda\ln A(x)=\lambda\ln A(y)-\lambda U/y+O(\lambda H^2/Y^2).
$$
On grouping at $y$ and taking absolute values it suffices, up to bounded factors, to
estimate
$$
 \sum_{Y\le y\le2Y}|K_j(y,\lambda/y)|/y,\qquad
 K_j(a,t)=\sum_{w} b_w(a)e(-tU_w),\quad b_w(a)=R^{-1}1_{\{a\equiv U_w\bmod3^j\}}.
$$
Here the list is all retained words at that count. Every compatible lift is present
before removing the common endpoint mark, by fullness and positivity at these
heights. Replace the sum by $\int_Y^{2Y}\mathbb E_a|K_j(a,\lambda/z)|\,dz/z$ with
uniform residues. Freezing on blocks of length $3^j$ costs
$O((1+H)(3^j/Y)(1+H\lambda/Y))$ by spacing and the phase derivative. This is
exponentially small since $Y\ge 2^{9n-O(1)}$, $\lambda/Y\le 2^{n+O(1)}$.
Substitution $t=\lambda/z$ gives an interval of length below $R$ with $1/t\le
2^{(1/40+1/100)n+O(1)}/R$. Grid orthogonality gives $\int_0^R |K_j|^2dt=R\sum
b_w^2$, with residue average the fair list probability, and $|K_j|^2$ is periodic.
Cauchy-Schwarz with $dt/t$ is exponentially saving. Sum bands and counts and apply
(2). Conjugation gives the other sign.

## 8. Energy at a single root

Write $\sigma_u$ for the root-$u$ measure, of mass $m_u\ll 1/u$. Uniformly in $u$,
for $T\ge2$ and any $\epsilon>0$,
$$
            \int_{-T}^{T}|\widehat{\sigma_u}(\xi)|^2\,d\xi
                       \ll_\epsilon u^{-1}(1+\lg T)^{1/2+\epsilon}.     \tag{6}
$$
The same holds in logarithmic coordinates and for the **sum** of energies of
restrictions to any partition by nonnegative weights summing to one. We prove a pair
estimate giving these statements.

Let $r=2^{-h}$, $h$ large. If $u\ge 1/r$ the crude mass bound suffices. Otherwise
put $Q=1/(ru)$. Drop starts below $1/r$ in taking the limit. Write $P_i$ for the
ratio $2^i3^{-J_i}$ of the last $i$ steps to $u$ on the record prefix. Its final
(longest) ratio is at least $Q$ since $x\le P_n u$. Take $i$ just after the last
suffix index with $P_i<Q$, so $Q\le P_i<2Q$ and $P_l\ge Q$ thereafter. On the prefix
ending $i$ steps before $u$, recut at the first maximum with tilt $b/2$. Let $w$ be
this site, $l$ its distance to $u$. Then
$$
 \lg P_l-(b/2)l\le \lg P_i-(b/2)i,\quad
 (b/2)l\le\lg(2Q),\qquad
 0\le w-P_l u A(x)/A(u)\le C_{b/2}.
$$
The first inequality compares the two forward scores and the second uses the
original record. In particular $l\le 2(h+1)/b$. For an interval of length $r$, each
pair $(l,J_l)$ permits $O(1+rP_lu)$ integers $w$, each costing $O(X/w)$ by the new
record, with $w\ge a_*P_l u$. Thus the whole root has interval bound $O(r(1+h)^2)$
in the limit.

Except on a part of mass $O_D(u^{-1} h^{-D})$, the number of pairs required is
$O_\epsilon(h^{1/2+\epsilon})$. We give the uniformity argument. Pairs with $l\le
h^{1/8}$ already cost $O(h^{1/4})$ in number. For larger $l$ exclude
$|J_l-l/2|>l^{1/2+\epsilon/4}$ using §4, since counting $w$ by the original suffix
record gives cost $O(X L_u(l,J_l)/u)$. Also exclude $l-i\ge d_0=\lceil C_D\ln
h\rceil$. In that case the first $d_0$ steps from $w$ have nonpositive score at tilt
$b/2$, hence odd fraction at least $(1-b/2)/\theta>1/2$.

To bound this last exclusion, split the suffix to $u$ after $d_0$ letters. The
remaining word is still a record. At each remaining count, its starting residues
modulo $3^{d_0}$ have normalized first-norm discrepancy smaller than any power of
$h^{-1}$, by the record-cell proof in §4 with the digit lemma for $d_0$ trits (use
arbitrary residue tests). The removed initial word $v$ with count $j_v$ lifts on one
class modulo $3^{j_v}$ and costs the additional factor $R_v^{-1}$ in normalized
counts. Thus its mean cost multiplier is $2^{-d_0}$. Summed over the failed words
this is exponentially small in $d_0$ by the fair tail. The errors cost at most
$2^{d_0}$ times an arbitrary inverse power, using $\sum_v R_v^{-1}=2^{d_0}$. Choose
$C_D$ first to pay for all $O(h)$ lengths and the desired power, then the
discrepancy power to pay for the polynomial losses including all counts. This
controls the whole union since the remaining record row sums are bounded uniformly.
Multiplication by $O(X/u)$ as above proves the exclusion bound.

Now $\lg Q\le\lg P_l\le\lg Q+1+d_0$, by the crossing and the maximum possible log
increase per letter. Hence $l=\lg Q/\gamma+O_\epsilon(h^{1/2+\epsilon/4}+\ln h)$,
with $O(1+\ln h)$ counts per length. This proves the claimed count. For each fixed
$r,u$ take weak subsequences of the good and bad parts. The interval bounds pass by
using open intervals and enlarging by a fixed factor (the cell count works for any
fixed multiple of $r$). Integrating the good bound against the whole measure and the
crude bound against the bad part gives
$$
          (\sigma_u\otimes\sigma_u)\{|x-y|\le r\}
                  \ll_\epsilon u^{-1} r(1+h)^{1/2+\epsilon}.
$$
For logarithms the event only shrinks. For a partition the sum of pair weights is at
most one. Majorize the frequency interval by $e^\pi\exp(-\pi(\xi/T)^2)$, transform
the Gaussian and sum the pair bound on distance bands of width $1/T$. This proves
(6). The crude root bound also implies no atoms and dimension one for every nonzero
submeasure, by covering sets of dimension less than one and summing over roots.

## 9. Linear, multiplicative, and curved smoothing

One refinement of (3) is important. Its proof in fact gives
$$
       \sum_i\sup_\xi|\widehat{\chi_i\sigma}(\xi)|
           \ll_{\epsilon,D} \|\sigma\| L^{-1/2+\epsilon}+O_{\epsilon,D}(L^{-D}).
$$
Indeed the sum of the failure terms in (4) uses $\sum_j D_o(H_j)=\|\sigma\|$, and
the geometric and other errors are rapid. Also the left side is at most
$\|\sigma\|$. Interpolation of the error with this trivial estimate yields for every
$\eta>0$ small an upper bound $O_{\epsilon,\eta}(\|\sigma\|^{1-\eta}
L^{-1/2+\epsilon})$. By (5) the analogous **single-frequency** log bound has any
inverse power, with the same mass factor. Constants may be scaled for fixed nonzero
coefficients.

First use one specified root $u$ and $k-1$ root lists of masses $M_j$ on the other
inputs. For the linear image, on $2^L\le|\xi|\le 2^{21L/20}$ the Fourier $L^2$ norm
of the resulting measure is at most
$$
         C_{\epsilon,\eta} u^{-1/2}
          \prod_{j=2}^k M_j^{1-\eta}
            L^{1/4-(k-1)/2+\epsilon},                               \tag{7}
$$
by (6) on one factor and the refined estimate on each other factor, reducing the
individual epsilons. For log sums the power may be arbitrarily negative. Bounded
frequencies satisfy the same bound without the power by the mass estimate. Summing
squared estimates with $L$ increasing geometrically by ratio $21/20$ gives a density
in $L^2$ by Plancherel (identify it on smooth test functions), even with Fourier
weight $(1+\lg(2+|\xi|))^s$ in the norm for $s<(k-1)/2-1/4$, or any $s$ in log
coordinates. This is the decisive strict inequality already at $k=2$.

For two active variables let $F(x,y)$ be $C^2$ on a rectangle with both partials
bounded away from zero. Work with nonnegative fixed Lipschitz cutoffs supported
inside the respective coordinate intervals, using the list for $x$ and root $u$ for
$y$. We prove (7) for $k=2$. Use triangular hats at mesh $a=2^{-17L/20}$ on both
axes and linearize $F$ at each pair of centers $(x_i,y_j)$. The error in Fourier
$L^2$ on the band is at most
$$
               C\,2^{(3/2)(21L/20)} a^2\, M_2 m_u ,
$$
exponentially small by Taylor's formula and the frequency length. Extend the band by
fixed factors using a smooth cutoff in frequency equal to one on the band and
vanishing below half the lower endpoint and above twice the upper endpoint, in
absolute value. Its square has inverse transform bounded at $t\ne0$ by
$C_N 2^{21L/20}(1+2^L|t|)^{-N}$ by differentiating the two rescaled cutoffs and
integrating by parts.

Fix $i$. Linearized images lie in intervals of radius $O(a)$ around $F(x_i,y_j)$,
whose centers separate by at least $c a|j-j'|$. In expanding the squared norm for
this $i$, pairs $|j-j'|\le C$ cost a bounded multiple of the sum of diagonal norms
squared by Cauchy-Schwarz. All other pairs have supports separated by at least $c'a$
for large enough fixed $C$. By the kernel bound their total costs
$O_N(2^{21L/20}(1+2^L a)^{-N})$ times the squared mass for this $i$. This error
stays exponentially small after square roots and summing in $i$, since the masses
sum to at most $M_2 m_u$.

Each diagonal Fourier transform is a unit phase times the two localized transforms
at the partial derivatives times frequency. Bound the first by its supremum on the
enlarged band in (3). The sum over $j$ of the squared second transforms integrated
on the band is $\ll_\epsilon u^{-1} L^{1/2+\epsilon}$ by change of variable with
bounded inverse derivative and the partition version of (6). Take square roots and
sum in $i$ using the refined (3). This proves (7). The argument also permits fixed
bounded smooth multipliers on the hats, as the same variation and domination
estimates apply.

**Global summation.** Partition tuples by the smallest root octave $l$ and the first
index attaining it. That input has a specified root $u\in[2^l,2^{l+1})$, all others
have list thresholds $2^l$ or $2^{l+1}$. Sum (7) and its weighted version by the
triangle inequality, using at most $O(2^{(1-d)l})$ eligible roots and the list
masses $O(2^{-dl})$. The octave density has $L^1$ norm $O(2^{-kdl})$ and weighted
Fourier $L^2$ norm
$$
                      O_{s,\eta}(2^{[1/2-kd+(k-1)d\eta]l}).
$$
For $1/p=1-\alpha/2$, $0\le\alpha\le1$, interpolation and summation work exactly
when the resulting exponent is negative for sufficiently small $\eta$, as ensured by
$1-1/p<kd$. The guaranteed global finite-order modulus from these estimates is
$$
 \|\Delta_h f\|_p\ll (1+\lg(1/|h|))^{-s},\qquad
 0<s<\min(1,2kd)\big((k-1)/2-1/4\big)
$$
for linear sums, and for the local two-variable theorem with $k=2$. Indeed
interpolate the **whole difference** with parameter $\alpha'$ strictly below $2kd$,
at most one, and at least $2(1-1/p)$, using the trivial first norm and the weighted
second norm times the logarithmic gain (split at $|h|^{-1/2}$). Then use compact
support to lower the resulting Lebesgue exponent to $p$. When $2kd>1$ use
$\alpha'=1$. For log sums the order remains arbitrary. Exponentiation on the fixed
compact interval preserves that modulus. To see this, smooth the log density by a
compactly supported smooth approximate identity at scale $\sqrt{|h|}$. The $L^p$
smoothing error has the claimed order by averaging translations. The smoothed
density has derivative norm $O(|h|^{-1/2})$, and change of variables under the
exponential with its smooth bounded Jacobian on the enlarged interval preserves
these bounds up to constants. The derivative estimate handles the remaining
translation. These are logarithmic Besov-type bounds in the explicit difference
convention just displayed.

Finally cover the open set of two active partials by countably many interior boxes
with both derivatives bounded away from zero, using positive smooth product cutoffs.
Condition on any remaining inputs, apply the two-variable result and integrate
against null-set indicators. For polynomials a nonzero polynomial vanishes with
probability zero under independent atomless inputs, by induction on variables using
a nonzero coefficient and the finite univariate root bound. A nonconstant univariate
polynomial is Lipschitz on compact intervals with finite fibres. Thus once nullity
of the single support is shown, the classification is complete.

## 10. Why the single support is null

We give the supporting argument to make clear which singularity is used. On
$\mathcal P=\mathbb R\times\mathbb Z_3$ apply $f_0,f_1$ diagonally with fair
letters. Here $\mathbb Z_p$ is the compact inverse limit of residues with uniform
Haar probability. The stationary law $\Lambda$ is the law of the convergent series
obtained by composing outermost independent letters first, since the products
$3^{J_n}/2^n$ contract exponentially in both coordinates almost surely by the law of
large numbers. Reversing finite iid lists proves attraction from any fixed starting
point. The real coordinate has finite square-root moment by §3.

Given a stationary output, the conditional entropy of its first $n$ outer letters is
$O(\ln(n+1))$. Indeed also give the count and the integer part of the independent
stationary real tail. The output fixes the offset modulo $3^j$ and puts it in a
half-open real interval of length $1/R$. Spacing leaves at most one word. The tail
integer has finite entropy by comparison to probabilities proportional to
$(1+m)^{-2}$ and the moment bound. By the chain rule this conditional entropy equals
$n$ times the one-letter conditional entropy, since after revealing each outer
letter one can undo it and the remaining tail is independent of the revealed
letters. Thus the address is determined almost surely, so distinct equal-length word
images of $\Lambda$ are mutually singular.

For any $D\ge0,k\in\mathbb Z$, other than $(0,0)$, two distinct chronological
equal-length words merge inputs $z,3^Dz+k$. At zero difference use the prescriptions
of §5. At positive difference halve nonzero even $k$ by $0,0$, replace zero by
$(1-3^D)/2$ by $1,1$, and at odd $k$ use $1,0$ to reach $(D-1,(k-3^{D-1})/2)$. These
identities imply mutual singularity of $\Lambda$ and its image by $3^Dz+k$ by
pushing a hypothetical common part through the second word. A positive-density set
of a nonzero absolutely continuous part relative to real length times ternary Haar
would consequently have pairwise disjoint copies under $3^i z+k$ for
$i\ge0,k\in\mathbb Z$ modulo null sets. Indeed at an intersection the translation
difference is divisible by the smaller ternary power and one can cancel that
dilation. Each dilation preserves product volume. Cutting all dilates into real unit
strips and translating diagonally into $[0,1)\times\mathbb Z_3$ would pack infinite
volume into volume one. Thus $\Lambda$ is singular.

On $\mathcal P\times\mathbb Z_2$ apply the same map in all three coordinates
selected by the low bit of the last coordinate. This continuous proper map admits no
nonzero finite invariant density for product volume. From a product law with binary
Haar conditioned on any finite parity cylinder, all later bits are iid fair and the
projected law tends to $\Lambda$. Approximate a density in first norm by finite sums
of such products. An invariant density would therefore project to a multiple of
$\Lambda$, impossible.

Fix $u$ and inverse histories $u_0=u,\ Tu_i=u_{i-1}$ with $W_i=\lg R_i\ge bi-C$ on
each suffix to $u$. The possible limits $z=\lim u_i/R_i$ form a compact set by
finite branching and the uniform geometric offset tail. If this set had positive
length, choose the first history in lexicographic order per limit (cylinder images
are compact) with normalized length. Average the laws through $0\le i<N$ of
$$
                     (u_i-R_i z,\ u_i\text{ in }\mathbb Z_3,\ u_i\text{ in }\mathbb Z_2).
$$
These states map backwards by the preceding map. A positive fraction stay in a fixed
compact set. Indeed the future minimum of $W_i-bi/2$ rises by at most one per date
and at least $bN/2-C$ overall. At a rise it is attained at the current date, so the
remaining offset is at most $C_{b/2}$. A vague subsequential limit is nonzero,
finite and invariant by telescoping against compactly supported tests and
properness.

For nonperiodic $u$, an integer $v=u_i$ has just one possible date and determines
$R_i$. A real interval $I$ costs original length at most $|I|/R_i\le u|I|/v$. Two
residue conditions combine into $a\bmod Q$, $Q=2^h3^k$. Before normalizing length,
the averaged cost is at most
$$
           \frac{u|I|}N\sum_{v\le2^Nu,\ v\equiv a\bmod Q}1/v
                      \le u|I|(\ln2/Q+o(1)).
$$
Open rectangles and countable covers force a density, a contradiction. At a periodic
target separate the one history staying on the lap and countably many first reverse
departures. Each remaining target is nonperiodic, and the fixed prefix rescales the
limit and changes the constant $C$. This proves nullity. At each fixed root $u$,
unbounded starts have unbounded record lengths, and $A(x)=A(u)x/(uR_n)$. Compactness
and the tail bound place the limiting measure on a scaled inverse limit set.
Countably many roots give singularity.

In fact
$$
 K_B=\operatorname{supp}\nu_B=\overline{\{A(y):y\in B,\ y\text{ a unit}\}},\qquad
               \nu_B([t-r,t+r])\gg_B r\quad(t\in K_B,\ 0<r<r_B).     \tag{8}
$$
For each unit $y$, $0<r\le1/y$ sufficiently small, choose a unit parent $z=(2^g
y-1)/3$ with $C/r\le z\le 100C/r$ using the class $2^g y\equiv4\bmod9$. Take $C$
larger than $(1+\sum_{i\ge1}2^{-i/16})/3$ and $z$ above any stop. The strict supply
of §4 including the departure at $z$ loses at most $r$ in clock value, giving mass
$\gg r$ on $[A(y)-r,A(y)]$ by the closed-set limit inequality. Conversely every
large odd start is within $1/(3x)$ of its unit successor in clock value. This proves
the closure formula.

If $1-A(y)\ge r/2$, cover the next $r/4$ in values along consecutive odd steps,
shortening the last one. Their lengths are at most $A(v)/(3v)$ from site $v$.
Reflect each used interval to the left at its start and select disjoint reflected
intervals in decreasing length order, discarding intersections. Their fivefold
centered enlargements cover the original right intervals, so selected length is at
least $r/20$, all inside the centered ball. Apply the preceding one-sided bound. At
1 use the stop, or on escape follow a fixed unit ray to the first crossing of
$1-r/2$. Consecutive lengths have ratio $2^{g_v}/3\ge2/3$, so the remaining distance
there lies between $r/5$ and $r/2$. Apply the centered bound there with radius that
distance. Centers closer than $r/2$ to 1 use the endpoint result at half radius, and
closure gives (8) with another halving. Differentiation of a singular measure gives
zero symmetric density at length-almost every point, proving $|K_B|=0$. No atom
means no isolated point. This finishes the independent smoothing theorem.

## 11. Two ceilings

**Regularity ceilings.** For iid draws, a bounded density of $X-Y$ would imply
$\sum_I P(I)^2=O(r)$ for grid cells of length $r$. Their piecewise constant average
densities would be uniformly bounded in $L^2$ and converge weakly as measures to
$P$, contradicting singularity by weak compactness. Apply the same argument to log
differences and the smooth change of variables to exclude bounded density for $X/Y$.

For sums with arbitrary nonzero coefficients the endpoint lower bound (8) gives mass
$\gg r^k$ within $r$ of the upper support endpoint, by choosing the corresponding
endpoint for each term and restricting all distances to $\le r/(k\max |c_i|)$. The
same holds for products of fixed powers by smoothness on the compact range. If the
density belongs to $H^{k-1/2}$, its $(k-1)$st weak derivative $g$ belongs to
$H^{1/2}$ and vanishes beyond the endpoint. Plancherel on differences and $\int
|e(t)-1|^2/t^2\,dt<\infty$ give finiteness of $\iint |g(x)-g(y)|^2/|x-y|^2\,dx\,dy$.
The cross term with the exterior gives $\int_0^r |g|^2/t\,dt=o(1)$ in inward
distance. Thus $\int_0^r|g|=o(r)$ by Cauchy-Schwarz. Integrating back $k-1$ times
with zero exterior traces gives $o(r^k)$ density mass, impossible. This also
excludes $C^{k-1}$ densities by Taylor's formula and vanishing exterior derivatives.

## 12. Conventions for the remaining arguments

By a density we mean a Radon-Nikodym derivative with respect to length. Support
refers to closed topological support. We use $\widehat\lambda(\xi)=\int e(\xi
x)\,d\lambda(x)$ and write $\check\lambda$ for reflection. Energy bounds on a
frequency band use Lebesgue measure in this normalization. For a signed sum of
independent variables, nonzero coefficients can be absorbed by dilation of each
input. In log coordinates exponentiation back to a positive compact interval
preserves all finite $L^p$ ranges, boundedness and integer differentiability orders
by the change of variables formula and smooth positive Jacobian. We distinguish
exact tests for membership from the numerical evaluation of such tests.

## 13. What integer arithmetic actually couples

Use full integer starts for the additive experiments. For each fixed component and
Lipschitz mark $H=1_B f(A)$ its all-start mean is $p_H=2\nu_B(f)$. The next
arguments also apply to unions of component indicators, including $U=\mathbb
N\setminus B_1$, since their edge errors vanish. The proofs use just the order-two
Fourier consequence of additive uniformity, which we establish directly.

For fixed integers $b_i$ and $a_i=2^{j_i}3^{l_i}$ with nonnegative exponents, the
vectors at $a_i n+b_i$ have the same limiting component tests and marks as copies at
$n$, with invalid nonpositive arguments dropped. Indeed §6 gives vanishing mean
absolute differences by successive translations and dilations. This includes
$x+1,2x,3x+1$ even without imposing odd parity. On odd $x$ the last identity is
exact before stopping in the form
$$
                    A(3x+1)=A(x)(1+1/(3x)),\qquad A(2x)=A(x).
$$
For adjacent starts with equal-count meeting before the stop, $A(x+1)/A(x)=(x+1)/x$
exactly. The probability of failure on a macroscopic band tends to zero by (1),
taking a small fixed fraction of its binary length. Fixed congruence restrictions
keep these zero-density conclusions and the same single-mark means by translation.
Thus equal-component diagonal sampling sends a continuous function of the marks to
its restriction to the diagonal. For a polynomial this gives one effective variable
or a constant. Even two active partials off that diagonal do not imply absolute
continuity here.

For freely varying summands there is a different conclusion. We claim
$$
         \sup_{\xi\in\mathbb R}\left|\sum_{n\le N}(H(n)-p_H)e(\xi n)\right|=o(N).
                                                                         \tag{12}
$$
Suppose a subsequence gives magnitude $\ge\varepsilon N$, normalizing so that
$|H-p_H|\le2$. If $\xi$ is within $O(1/N)$ of a fixed rational modulo one on a
further subsequence, split into its residue classes and use partial summation with
the bounded slow phase, since every fixed progression has centered sums $o(N)$
uniformly on prefixes by translation invariance in mean. Otherwise we can take
$N\|q\xi\|\to\infty$ for each fixed positive integer $q$. Choose arbitrarily many
fixed distinct $d_i=2^a3^b$ with nonnegative exponents in $[(1-\varepsilon/20)D,D]$
by density of signed powers and clearing denominators. Put $M=\lfloor N/D\rfloor$.
For each $i$ split the first $d_i M$ terms over $d_i n+b$, $1-d_i\le b\le0$. One
progression retains normalized correlation at least $\varepsilon/2$. On it replace
$H(d_i n+b)$ by $H(n)$ with $o(1)$ loss. The vectors $e(\xi d_i n)$ on $[M]$ are
asymptotically orthonormal for this fixed list by the geometric sum. Cauchy-Schwarz
on their sum with phases aligned bounds the sum of correlations by
$(2+o(1))\sqrt{\#\{i\}}$, impossible. This proves (12).

For $H_i$ of this kind the following limits hold even across components.
$$
 \begin{aligned}
 \sum_{x+y+z=N} H_1(x)H_2(y)H_3(z)
    &=\binom{N-1}{2}\prod_{i=1}^3 p_{H_i}+o(N^2),\\
 \sum_{1\le x,y\le N} H_1(x)H_2(y)H_3(x+y)
    &=N^2\prod_{i=1}^3 p_{H_i}+o(N^2).
 \end{aligned}                                                         \tag{13}
$$
All summands are positive integers. Telescope one centered factor at a time. Fourier
inversion on the circle, (12) for one factor and Parseval with Cauchy-Schwarz for
the other two give the errors. With any fixed $k\ge2$ independent summands in $[N]$
and one mark on their sum, use the same three bounds and trivial $O_k(N)$ for each
additional factor. Also the fixed-target pair convolution of two $[N]$ inputs
differs from the triangular count times the product of the means by $o(N^{3/2})$ in
counting $L^2$ over targets, by Parseval and (12). This only gives a typical-target
pair assertion. No pointwise two-summand basis claim follows.

By §4 every fixed component has positive proportion. Thus any three prescribed
components supply all sufficiently large targets. By product approximation on
compact boxes, conditioning on the prescribed memberships in (13) gives independent
limiting marks. In the second experiment, and for any fixed number of independent
summands, this includes the output integer. In the first, the output is fixed and
its mark can vary with $N$. The normalized input limit is the same on every
subsequence. These conclusions also explain why an additive basis of order three in
a nonempty complement does not force the output to share its summands' labels.

**Obstruction.** For a fixed output component $C$ and any polynomial $F$ with at
least two effective variables, the probability in either experiment that the input
image lies within $\varepsilon_N\to0$ of $K_C$ tends to zero. Use closed
neighborhoods of fixed radius, then (8) and the independent smoothing theorem. This
excludes even approximate identities with an output mark in $C$ on a positive
limiting fraction of representations. In the fixed-target case it suffices to
restrict to the subsequence with target in $C$. More abstractly, if a joining $\Pi$
of the input marks sends $F$ into $K_C$ with probability one, it must be singular
relative to the product. Indeed $F^{-1}(K_C)$ is product-null. Even with only a
fraction $p$ there the singular part must weigh at least $p$, and this bound is
attained for equal marginals and $F=(X+Y)/2$ by mixing the diagonal with the
product. Pairwise independence alone at higher order is not used as a substitute for
the full product law.

For the native escape boundary, with $E$ a fixed escaping component, the Mellin
identity illustrates the distinction. Let $C_y$ denote the odd starts hitting odd
$y$ and put $V_y=\kappa D_o(1_{C_y}A(x)/A(y))$ (extend by the odd part). These are
actual incoming rows by the clean argument in §6. For $M(z)=\int u^z d\nu_E(u)$,
entire by the floor, and $v=\kappa M(1)$,
$$
 \kappa M(z)=v+\sum_{y\in E\ {\rm odd}} V_y A(Sy)^z
                           (\alpha(y)^z-\alpha(y)).                  \tag{14}
$$
Telescope $f(A(x))$ with the product accumulated before each departure, using
terminal $f(1)=1$. The residual product tends to $A(x)$ and the sum at sites above
any cutoff is uniformly small on compact $z$ sets by §3. First take the finite-cut
density limit and then increase the cutoff. This proves (14), including absolute
locally uniform convergence by the same tail bound applied to moduli. Equivalently
for $\mu=\kappa u\,d\nu_E$ one has
$$
            \mu((0,t])=\sum_{A(y)\le t<A(Sy)} A(y)V_y,\qquad t<1.
$$
For fixed $t$ each start with $A(x)\le t$ eventually crosses exactly once, with
weight $A(x)$. The sum over any finite set of crossing sites is at most the left
side by disjointness. For the reverse inequality use any finite set of starting
**roots** carrying all but $\epsilon$ of the limiting population. For a fixed root
$u$, the forward tail from $u$ crosses at a fixed site if $A(u)\le t$. Otherwise
every crossing is on the prefix before $u$. A site at suffix distance $i$ there is
at least $a_* u 2^{bi}$ by the record and clock floor. If the crossing is at
unbounded distance before $u$, all earlier sites, including that site, have
uniformly vanishing total log loss by the geometric bound. Hence $A(x)$ lies
arbitrarily close to $t$, of vanishing limiting mass by atomlessness. Bounded suffix
distances give only finitely many possible sites by finite branching. Let the
distance and then the root cutoff increase. This proves the pointwise formula.

In particular $v>0$ under the escape hypothesis by supply and the clock floor.
Neither (14) nor the crossing equation replaces its linear incoming weights by
independent products. The ray construction already supplies actual escape with the
reciprocal clock and has the extra signed atoms under the slope prescription. The
positive diagonal coupling, the independent additive experiments and this linear
transport yield no extinction theorem. They neither rule out another integer cycle
nor exclude a native escape.

## 14. The manufactured escape also smooths

Take a fixed family of ray edits as in §2 with finitely many links and finitely many
ready rays, and the full component of one of its manufactured growing ends. Use the
**actual** $\alpha$ even at edited departures. The independent smoothing bounds, the
support conclusions and the limiting diagonal and additive alternatives hold there
as well. They can even be used in the independent-input conclusions together with
native components. The signed slope correction persists. We detail the transfer to
separate this assertion from inference based just on sampled prefixes.

* After the first edit, all continuations in this component have a common positive
  clock floor. Indeed finitely many exceptional links have fixed escaping
  continuations, and edited sites sufficiently far out on each of the finitely many
  escaping rays follow the geometrically growing tail. The sum of reciprocal sites
  above $R$ on these continuations tends uniformly to zero, by geometric growth and
  the finitely many fixed initial segments. Before the first edit use §3. A path
  with no edits uses §3 throughout. Thus the new $A$ still has a positive floor and
  a uniform tail. It is legitimate to telescope with the actual clock. The
  power-saving exception condition for (2) holds since the changed set through $X$
  has size $O(1+\lg X)$.
* Take the first maximum only on the native prefix through arrival at the first
  changed departure, or on the full future if none. The cut label is invariant until
  the cut and the cut is odd. The short terminal case in §4 now allows $O(l+1)$
  possible edited terminals below $2^{2l+1}$, which costs only a polynomial on the
  $2^{bl}$ bound. For a specified terminal and word length and count, use the same
  passing estimate. The long case is unchanged. All records to that cut, including
  the recuts of §8, are native. Thus the root estimates and (6) hold with the new
  floor. The singularity argument of §10 uses only these prefixes.
* In §7 discard starts hitting any edit through the initial segment used for
  comparison, for either translated start when applicable. Through $n$ steps from a
  log band $v$ this costs $O((1+v+n)2^{n-v})$ in harmonic weight, by counting the
  first such visit via native inverse words. This is exponentially small both at
  $m=o(L)$ and at $n=\lfloor L/10\rfloor$. Thus one can use the whole native list
  for oscillation with the endpoint mark, including on a miss of the edited
  component, charging the same exceptional bound. A cut before the end of the
  segment in the component is covered by the sparse estimate or the cut tail as
  appropriate. There is no claim of a global height lattice on edited paths. The
  localized estimate uses the common endpoint and the two **native** prefixes only.
  The additive argument needs just the mean step condition.
* For the one-sided supply in (8), choose the candidates of §6 with first exponent
  large enough that $z\ge C'/r$ for a fixed large $C'$ and $2^g y\equiv4\bmod9$. For
  $r\le1/y$ the first parent can be bounded above by $100C'/r$, and the further
  fixed spacings still give $z=O(1/r)$. The separation argument there is uniform as
  $r\to0$, even for varying $y$. The limiting candidate ratios are the same powers
  of two since the products $2^g y$ tend to infinity. A clean parent has positive
  strict supply with a uniform constant. Appending its native departure gives the
  same one-sided lower bound. Consecutive odd clock lengths now have ratio
  $(3x+1)/(3F x)$ with $F$ the edited odd return. This has a positive lower bound
  $c$ by bounded offsets and finitely many links. In the crossing argument replace
  $r/5$ by $cr/(2(1+c))$. Closure and nullity follow as before.
* The actual-clock version of (14) uses $F$ and the actual incoming masses. The root
  proof of the crossing formula is unchanged. For the slope version the finite path
  telescoping identity from §2 passes to the limit on such an end. In detail,
  partial products of both weights are uniformly bounded since they agree until the
  first change and $\beta/\alpha=1+O(1/x)$ on a growing tail. Their infinite end
  products differ from those at a fixed high cutoff by a uniformly small tail in the
  sum over high sites. The signed series is absolutely summable by the same bound
  and the clean-row decomposition in §6. A change of coefficient at 1 leaves
  infinitely many separate nonzero atoms at the arrival values. The abstract
  smoothing conclusions concern the actual survival law alone.

This comparison gives a real escaping example for the smoothing, singularity and
additive assertions. It fails the native slope identity. A native extinction
argument would need additional information that couples that exact identity to the
escape boundary.

## 15. Gap endpoints and local rational rigidity

Here and through §22 take the full basin stopped at 1 or a full component
with a simple infinite future. The second case assumes such a future
exists. Every unit predecessor belongs to the component and we can
follow every unit forward to the stop or indefinitely. We use both
directions.

Write $P=P_B$, $K=K_B$, $a=\min K$, $w=1-a$. We have $1=\max K$ by (8) and
the terminal or limiting mark. A gap means a component $(l,r)$ of
$[a,1]\setminus K$, of length $g=r-l$. Both ends are interior to the hull by
perfectness. Every nonempty relatively open piece of $K$ has Hausdorff
dimension one. Indeed it carries positive mass on at least one root of §8,
whose interval estimate implies zero mass on sets of dimension less than
one, by covering. Both types of gap endpoints are dense by perfectness and
empty interior.

**Exposed marks.** Each $l$ is $A(v)$ for a unique unit $v$, with
$$
                 g\le L_v=A(Sv)-A(v)=A(v)/(3v).
                 \tag{15}
$$
Take unit marks tending to $l$ from the left, allowing equality, using the
closure assertion in §10. On each such future the marks increase to 1, so a
single odd return crosses the gap. Its starting site is a unit since odd
returns preserve nondivisibility by three, and is at most $1/(3g)$. Its mark
is between the chosen mark and $l$. Finiteness gives (15). This argument
uses a full future up to 1 or up to escape, and the fact that all these
subsequent unit marks lie in $K$.

Fix a reference odd unit $z$ in this component, equal to 1 when stopped.
Write $c=1/s(z)$. For a unit $v$ use a common odd meeting point, and take
the odd count and duration on the route from $v$ minus those on the route
from $z$. Denote the signed differences by $j(v),t(v)$. In the stopped case
use 1 for the meeting. The height identity gives
$$
                 X_v=A(v)/c=v\,3^{j(v)}2^{-t(v)}.                    \tag{16}
$$
The valuations at 3 and 2 are $j(v)$ and $-t(v)$. Removing these primes
recovers $v$, proving uniqueness. Along an allowed odd step $j$ decreases by
one.

For every integer $J$, the closure of the marks with $j(v)\le J$ is
countable. In fact, on a converging sequence either the minimum future odd
site tends to infinity along a subsequence, giving limit 1 by §3 (only odd
losses matter), or we may fix a visited odd site $y$ on a subsequence. The
number of odd returns to it is at most $J-j(y)$, so fix that number too. If all
the finitely many reverse exponents are bounded, take a constant
subsequence. Otherwise read backwards from $y$, fixing exponents until the
first one tending to infinity on a subsequence. That parent tends to
infinity, and so do all remaining ancestors in the bounded number of steps,
since an odd parent is at least $(2y'-1)/3$ at target $y'$. Thus the
limiting mark equals the last fixed mark. This also proves the claim when
escape indices can be negative. The bounded-index closure is nowhere dense
in $K$ by the local dimension property.

**Theorem 15.1.** Let $f:I\to f(I)$ be a strictly increasing rational
function with real coefficients on an open interval. Suppose
$f(I\cap K_B)=f(I)\cap K_C\ne\varnothing$. Then
$$
                         f(x)=(c_C/c_B)q x,\qquad q\in\mathbb Q_{>0}.
$$
In one component if $q$ has no primes other than 2 and 3, $f$ is the
identity. The hypothesis requires local equality.

**Proof.** Avoid the finitely many zeros of the derivative by shrinking
about a support point. Restrict to a smaller interval with closure inside
the domain, meeting $K_B$ and missing both the source and pulled-back target
closures for $j\le0$, using the preceding countability. We can further
restrict as needed. Gaps with closure inside correspond to gaps. In
normalized coordinates $X=x/c_B$ the function $F(X)=f(c_B X)/c_C$ takes
rational values at infinitely many rational points by (15)-(16). It has
rational coefficients after common rescaling. Indeed, bounds on numerator and
denominator degrees from a reduced expression give linear interpolation
equations over the rationals. More points than the sum of these degrees
force any solution to represent the same function by cross multiplication,
and a nonzero solution has nonzero denominator polynomial. Choose a rational
one.

Along distinct exposed marks in these intervals the input and output
denominators are powers $2^t,2^{t'}$ tending to infinity by boundedness and
$j,j'>0$. Write $F=P_0/Q_0$ with coprime integral polynomials over
$\mathbb Q$, of degrees $d,e$. At such inputs $v_2(P_0(X))=-dt+O(1)$ by
dominance of the leading term in the 2-adic valuation, and likewise for
$Q_0$. Thus $t'=(d-e)t+O(1)$. In ordinary reduced fractions the denominator
is comparable to $2^{t\max(d,e)}$ on a closed subinterval avoiding poles. To
see this, homogenize both forms to degree $\max(d,e)$ at the coprime pair
$(p,2^t)$ representing $X$. They have no common projective zero. The
Euclidean algorithm in each affine chart, clearing denominators and
homogenizing, bounds their gcd by a common fixed integer, since it divides
fixed multiples of powers of $p$ and of $2^t$. The denominator form has the
stated size. Comparing $t'=\max(d,e)t+O(1)$ with the valuation formula
forces $e=0$.

For a polynomial, one can choose endpoints with $j,j'$ both tending to
infinity by successively avoiding the two closed countable sets at each
bound. Hence $F(0)=0$ by 3-adic continuity. If $m$ is its order there,
$j'=mj+O(1)$ for $j$ sufficiently large. Shrink the interval once more to
avoid all smaller indices. Then for all but finitely many internal gaps in
it,
$$
     v'\asymp 2^{dt}3^{-mj}\asymp v^d 3^{(d-m)j}\gg v^d .
$$
The derivative has a positive lower bound here. By (15) each such source gap
has length $O(v^{-d})$. For $d>1$ this forces upper box dimension at most
$1/d$ on a smaller nonempty piece. Indeed take endpoints of a closed
subinterval in $K_B$ with nonempty relative interior there. The length of
the $\epsilon$ neighborhood of that part is at most
$2\epsilon+\sum_g\min(g,2\epsilon)$ by nullity, which is
$O(\epsilon^{1-1/d})$ by summation over distinct integers $v$, splitting at
$v=\epsilon^{-1/d}$. A maximal $\epsilon$-separated set gives the dimension
bound, a contradiction. Thus $d=1$. For a ratio in the group generated by 2
and 3, (16) gives $v'=v$, hence equality in a single component. This proves
the theorem.

In particular no two nonempty relatively open pieces agree by a nonzero
translation, even when the pieces are allowed to lie in different
components. Indeed any such agreement restricts around a matched pair of
points to equality in open intervals. For a local ratio $q$ in one component
write $q=2^i3^j b/d$ in lowest remaining terms with $b,d$ prime to six. At
every corresponding exposed site $d\mid v$ and $v'=bv/d$. This gives a
specific additional divisibility test. We have not proved that all remaining
ratios are impossible.

## 16. Classical and Mellin factors

Consider a representation of $P$ as the law of a sum of two independent real
variables. Given compact sum support, fix a point of one support to see that
the other is compact. The sum of supports equals the support of the sum by
independence and compactness. Each support is contained in a translate of
$K$, hence null. Neither factor has any absolutely continuous part, and at
most one has atoms. For a product equal in law to $P$, no zero is allowed in
either support and independence forces constant matching signs. After taking
absolute values both supports are bounded and separated from zero by fixing
points as before. Logs reduce this problem to addition with support $\ln K$,
also null. These observations include mixed laws. They alone exclude neither
two singular continuous factors nor an atomic law paired with a continuous
one.

### 16.1. Finite factors

**Theorem 16.1.** No nonpoint finite additive factor exists if the
differences of its sites span a space of dimension at most two over
$\mathbb Q$. This covers arbitrary positive weights, two or three sites
anywhere, and any finite subset of an arithmetic progression. For a finite
multiplicative factor with differences of the logs of its absolute sites of
rank at most two, every site ratio must be rational and no two distinct
sites may have ratio in $2^{\mathbb Z}3^{\mathbb Z}$. In particular this
excludes all such geometric progressions with ratio 2 or 3 and all two-point
factors with irrational ratio.

**Proof.** Here is a general lemma. Let $D$ be a finite set, $E$ a nonempty
compact null set and $H=E+D$. In the graph on $E$ allow steps in $D-D$. If
even one connected component $V$ is finite, there is a nonempty local piece
of $H$ that occurs identically at offsets given by all of $D$.

Indeed, for every $v\in V$ and $d,d'\in D$, $v+d-d'$ either belongs to $V$
or has positive distance from $E$. Choose $\epsilon>0$ smaller than all
these positive distances. In $(-\epsilon,\epsilon)$ consider the finite
closed family (relative to this interval) $E-v$, $v\in V$, with union $U$.
Each relative boundary in $U$ is closed with empty interior. By successively
shrinking away from those boundaries we obtain an open interval $J$ meeting
$U$ on which every member of the family is either empty or agrees with $U$.
Choose $v$ for which the latter holds. For every $d\in D$,
$$
                   (H-v-d)\cap J= U\cap J .
$$
The reverse inclusion uses $E-v$ and the forward inclusion uses the choice
of $\epsilon$. This proves the lemma, including the possibility of one-sided
containment among the original translates.

In rank zero there is only one site in $D$. In rank one all components are
finite by discreteness. In rank two write each allowed step $m\alpha+n\beta$
with integers of bounded magnitude, $\alpha>0$, $\beta/\alpha$ irrational,
clearing fixed denominators. From an infinite component one can walk from a
base point $x$ to points with unbounded positive or unbounded negative
second coordinate $n$, since $E$ is bounded. Thus the realized second
coordinates meet every block of some fixed length along one half-line, by
bounded increments. Modulo $\alpha$, finitely many translates of the compact
projection of $E$ by multiples of $\beta$ would contain an entire irrational
half-orbit from $x$. This orbit is dense by the pigeonhole approximation of
an irrational rotation (arbitrarily small nonzero rotation steps give
arbitrarily fine nets). A finite union of compact null projections cannot
contain it. This proves finiteness. Apply the lemma to $K$ or $\ln K$, and
Theorem 15.1 to the resulting translations or dilations. This proves Theorem 16.1.

For any finite nonpoint additive factor, regardless of rank, **every**
component of this graph would have to be infinite.
For example if for even one $e\in E$ the set
$E\cap(e+\langle D-D\rangle_{\mathbb Z})$ is finite, the decomposition
fails. For a countable discrete factor its closed support may be
uncountable. The finite graph argument does not apply by passing to the
closure of a sequence of finite subsets.

Another necessary condition applies even to continuous factors. Shift both
minima to zero in either coordinate. If the smaller factor has width $d$ and
the translated total support has a gap $(l,r)$ with $r-l>d$, then $l-d$ and
$r+d$ belong to that support. In any representation of $l$ the small summand
must equal its maximum, since replacing it by the maximum would otherwise
land in the gap. Replacing that maximum by zero gives $l-d$. At $r$ the
small summand must be zero, and replacing it by its maximum gives $r+d$. The
possible smaller widths thus form a length-null set already by
$d\in H-\min H$ with $H=K$ or $\ln K$. The simultaneous tests use all larger
gaps. For a representation by $n$ independent, identically distributed
summands in either coordinate, each input has diameter
$\operatorname{diam}(H)/n$. Thus one needs
$n\le \operatorname{diam}(H)^2/(4\operatorname{Var})$, with variance in the
chosen coordinate, by centering each input at the midpoint of its support.
This excludes infinite divisibility.

The rigidity arguments use local support equality. The product-volume
singularity of §10 is an assertion on a different space. Projecting mutual
singularity to the real coordinate, or treating it as disjointness of
arbitrary real translates of $P$, would not be justified.

### 16.2. An obstruction on every vertical arithmetic progression

For the entire Laplace transform $L(z)=\int e^{zx}\,dP(x)$, every
$z_0\in\mathbb C$ and every real $b'\ne0$ satisfy
$$
                \sum_{n\ge0}|L(z_0+in b')|^2=\infty .
$$
In particular the zero set cannot contain even a one-sided infinite
arithmetic progression of this form. The same obstruction applies to every
additive convolution factor because the other compact factor has bounded
transform on that vertical line. For the Mellin transform $\int x^z\,dP(x)$
and the corresponding factors it holds if no $\exp(2\pi m/|b'|)$, $m$ a
positive integer, is a rational with a prime outside $\{2,3\}$ in reduced
numerator or denominator.

To prove this, project $K$ modulo $p=2\pi/|b'|$ to a circle. Some nonempty
relatively open part of the projection has exactly one lift locally. Indeed
take an open arc meeting the projection and write the support above it in
finitely many closed sheets relative to the arc. Shrink as in the finite
graph lemma so membership in every sheet is constant on the projected
support there. Two nonempty sheets would give locally equal translates by a
nonzero multiple of $p$, excluded by Theorem 15.1. For the Mellin assertion
do this for $\ln K$, using the indicated condition and the dilation
conclusion of that theorem.

The projected complex measure of $e^{z_0x}dP(x)$, using angle $b'x$, has the
stated samples as Fourier coefficients, with a fixed choice of sign. If they
were square summable on one half-line, the same would hold after
multiplication by any smooth cutoff on the circle. Indeed convolution of the
Fourier coefficients with a rapidly decreasing sequence preserves the
square-summable half by the triangle inequality, and leakage from the
bounded opposite half is bounded by a rapidly decreasing tail. In the
single-sheet arc use a nonnegative smooth bump positive at a projected
support point, multiplied by $e^{-z_0x}$ in the local lift coordinate and
extended by zero. This multiplier is smooth since the bump has compact
support inside the arc. The result is a nonzero real positive singular
measure. Symmetry gives square summability on both halves, forcing an $L^2$
density by completeness of the Fourier basis and uniqueness on trigonometric
tests. This contradiction proves the assertion, with the same argument in
log coordinates. There is also the elementary zero-free open strip
$|\operatorname{Im}z|<\pi/w$ for $L$ by rotating the integrand by the
midpoint phase. Replace $w$ by $-\ln a$ for the Mellin transform. Neither
statement implies absence of isolated zeros.

## 17. Uniform spacing, dimension, porosity, and uncertainty

**Theorem 17.1.** In $K$ any two gaps of lengths at least $h$ are separated
by at least $h/16$, and the two exterior distances to the ends of the hull
are at least $h/16$ for every such gap. In $\ln K$ the same holds with 32 in
place of 16. Hence
$$
        kK=[ka,k]\quad(k\ge17),\qquad
        \{x_1\cdots x_k:x_i\in K\}=[a^k,1]\quad(k\ge33).
$$
Here $kK$ is the $k$-fold sumset. These counts suffice. Minimality remains open.

At a unit $v$, possible unit parents $u=(2^m v-1)/3$ occur when
$2^m v\bmod 9$ is 4 or 7. Modulo six on exponents, these are two of the
three classes of a given parity, so the first positive choice is at most 4
and consecutive choices differ by at most 4. For $v=1$ discard the lap
parent at $m=2$, leaving first choice 4. For other $v$ no parent is the
stop. The identity $A(u)=3uA(v)/(3u+1)$ gives backward differences
$A(v)/(2^m v)$. At a left gap end $A(v)$ the first difference is at least
$3L_v/16$ by (15). The differences decrease to zero by factors of at most
16. Thus for any $0<h\le g$ a parent lies at distance between $h/16$ and $h$
to the left, by taking the first difference at most $h$. It cannot be inside
a preceding open gap of length at least $h$, and cannot skip that gap since
the gap ends are distinct. This proves the left and middle separations. At 1
for the stopped law use first difference $1/16$ and $h\le1$. For an escape
the step over the gap in (15) has a next step of length
$2^{g_v}L_v/3\ge2L_v/3$, giving the exterior bound.

In log coordinates the forward jump is $\ln(1+1/(3v))\le1/(3v)$ and the
reverse difference is $-\ln(1-1/(2^m v))$, between the argument $1/(2^m v)$
and twice that argument. Hence consecutive reverse distances decrease by a
factor at most 32. At the stopped maximum a log gap has length at most
$\ln(4/3)<1$ by the forward bound. On escape use $Sv\le(3v+1)/2$. The ratio
of successive log jumps is bounded below by
$$
        \frac{1/(3Sv+1)}{1/(3v)}\ge\frac{6v}{9v+5}>\frac1{32}.
$$
Only this last lower bound is needed.

For interval filling, start with $k$ copies of the full hull and a point in
their interval sum. Split the copy containing a largest remaining gap at
that gap, keeping a child whose interval sum still contains the point. This
is possible because every other interval has length at least the gap length
divided by the separation constant (16 or 32). Its boundaries are hull ends
or cuts at gaps at least as large. The sum of other lengths covers the
removed gap. Gaps used in sequence are nonincreasing, and only finitely many
can exceed any positive size. Nested compact intervals therefore shrink to
points of the support, since any nondegenerate limit interval would still
contain a gap. This proves the claims. Compactness and independence identify
these sets with the convolution supports.

**Theorem 17.2.** For $0<r<R\le w$ and $x\in K$, the number of length $r$
intervals needed to cover $K\cap[x-R,x+R]$ satisfies
$$
        c_B \frac{R/r}{(1+\lg(R/r))^2}\ \le\ N_r\ \le\ 1+2R/r .       \tag{17}
$$
Here and below constants with subscripts in inequalities are positive
bounds, independent of the scales. Thus the lower Assouad dimension
(supremum of uniform lower power exponents), Assouad dimension (infimum of
upper exponents), both box dimensions, packing dimension, and Hausdorff
dimension are all one. All dimension conclusions hold after taking logs by
bi-Lipschitz equivalence.

We give the details of uniformity. At a gap of length $g$ and left end
$A(v)$ one can put inside $[A(v)-g/4,A(v)]$ a submeasure of $\nu_B$ of mass
$\gg_B g$ with interval mass at length $r\le g$ bounded by
$$
                         O_B(r(1+\lg(g/r))^2).                        \tag{18}
$$
Choose a unit parent $u$ with $C/g\le u\le 100C/g$ as in §10, possible by
(15), taking $C>100(1+C_b)$ fixed. Use only record paths to $u$ with tilt
$b=1/128$. The record condition implies that all sites before $u$ are larger
than $u$ once $C$ is sufficiently large. Indeed for long suffixes use
$2^{bi}(u-C_b)$, and for short suffixes the same bound works already at
$i=1$ if $C>C_b/(1-2^{-b})$ (enlarge $C$ accordingly). The finite measures
on these odd starts, with normalization $1/X$ up to $X$, have subsequential
limits dominated by $\nu_B$. Strict supply in §4 actually gives record
arrivals, since each suffix ratio is at least the starting-site ratio to the
target. The mass is $\gg 1/u$. The offset identity gives loss at most
$C_b/u$ through arrival at $u$ and the last jump costs at most $1/(3u)$.
Their sum is below $g/4$. The crude second cut in §8 applies to any such
record, without requiring that the final root be $u$. For $ru<1$ its length
bound is $2(1+\lg(1/(ru)))/b$, directly from comparison to $2Q$ for $Q=1/(ru)$. At each
pair of length and count the possible intermediate sites number $O(1+rP_lu)$
and each costs $O(1/(P_lu))$. Since $P_l\ge Q$ this costs $O(r)$ per pair,
giving (18). For $ru\ge1$ use the total mass bound. This proves (18) also
when the parent or gap varies.

Partition the hull at all gaps of length at least $R/4$. The closed interval
containing $x$ among the remnants has length at least $R/64$ by Theorem 17.1. In one
direction from $x$ it reaches at least $R/128$. Take a point of
$K$ in that direction at distance between $R/128$ and $R/128+R/4$, using the
bound on interior gaps. The intervening segment has endpoints in $K$ and is
filled up to a null set by whole gaps. If gaps shorter than $r$ account for
half the length, enlarging a cover of $K$ in the ball by $r$ on both sides
must cover those gaps. This gives the bound. Otherwise the finitely many
remaining gaps have total length $\gg R$. Place the left intervals of (18)
at them. Greedily retain disjoint intervals in decreasing length order. The
original gaps are covered by the elevenfold centered enlargements of the
retained intervals (a discarded left interval meets a selected one at least
as long and the rightward gap has four times its length). Thus the selected
lengths sum to $\gg R$. These intervals lie in the original ball and have
lengths at least $r/4$. A length $r$ interval meets at most six of their
interiors, with at most two more for endpoint conventions. Sum (18) over the
selected measures to prove (17). The dimension statements follow from (17),
ambient dimension, and the root lower bound on Hausdorff dimension in §15.

**Porosity.** Define the relative hole size at $(x,r)$ by the supremum of
the radii of disjoint-from-$K$ open intervals inside $[x-r,x+r]$, divided by
$r$. Its supremum over centers in $K$ is $1/2$ at every scale by hull
endpoints. The uniform lower bound over all centers and all sufficiently
small scales is zero. More precisely, for $P$-almost every $x$, and for each
$\epsilon>0$, the indices $n$ with hole size greater than $\epsilon$ at
$r=2^{-n}$ have natural density zero.

Here is a direct counting proof. Use the three dyadic grids translated by
$0,1/3,2/3$. At depth $n-4\ge0$ the endpoints of these grids are separated
across grids by at least $2^{4-n}/3$. One grid cell contains the whole ball
in its interior. A hole of the stated size then omits a whole descendant at
a fixed depth $m$ further down, where $16\cdot2^{-m}<\epsilon/2$. Call a
cell deficient when some such descendant misses $K$. In each grid fix a
residue of the depth modulo $m$. Starting in any of finitely many initial
cells meeting $K$, distribute mass equally on the children meeting $K$ at
the next sampled depth, with half-open cells used consistently. A terminal
cell reached in $N$ divisions with $b'$ deficient ancestors has mass at
least $2^{-mN}(1-2^{-m})^{-b'}$. Thus cells with $b'\ge\eta N$ have total
length exponentially small in $N$, for each $\eta>0$. Their $P$-mass on each
fixed root is summable by the crude polynomial-in-depth interval bound of
§8. Apply Borel-Cantelli on each root for every grid, residue class, and
positive rational threshold. Taking the countable union of the exceptional
sets proves the assertion. In particular no positive uniform porosity or
uniform positive proportion of porous scales holds. This does not prescribe
the upper porosity of every individual point.

**Power fractal uncertainty fails.** Let $K_h$ be the closed $h$ neighborhood and
$$
 \mathcal F_h f(\xi)=(2\pi h)^{-1/2}\int e^{-ix\xi/h} f(x)\,dx .
$$
For any nonempty target $Y$, any $\eta>0$ and small $h$,
$$
 \|\mathbf1_{Y_h}\mathcal F_h\mathbf1_{K_h}\|_{2\to2}
 \ \ge\ \frac{\cos(1/2)}{\sqrt{2\pi}}|K_h|^{1/2}
 \ \gg_{B,\eta}\ (1+\lg(1/h))^{-1/4-\eta}.                            \tag{19}
$$
For $\xi_0\in Y$ use $|K_h|^{-1/2}e^{ix\xi_0/h}\mathbf1_{K_h}(x)$ and
integrate the squared output over $|\xi-\xi_0|\le h/2$. Centering the input
hull before estimating the phase costs only a unimodular factor, since the
hull of $K_h$ has radius at most 1. The remaining phase has magnitude at
most $1/2$, so its cosine is at least $\cos(1/2)$. For the second inequality
take any positive root and use the pair bound of §8 on the length $h$ grid.
Cauchy-Schwarz forces at least $\gg h^{-1}(1+\lg(1/h))^{-1/2-2\eta}$
occupied cells, contained up to endpoints in $K_h$. This rules out every
$O(h^\beta)$, $\beta>0$, in particular for $Y=K$. It leaves qualitative norm
decay open. The statement concerns this neighborhood convention. The
Fourier dimension is the supremum of $s\in[0,1]$
for which some supported probability has transform $O((1+|\xi|)^{-s/2})$.
Neither (19) nor the logarithmic decay of the particular probability $P$
determines that dimension.

## 18. Exact arithmetic sections and sharp tests at all orders

The next construction replaces the unknown limiting masses at a given
resolution by a list of ordinary integers with reciprocal weights. It does
not require any bounds on convergence times to the stop.

Fix $b=1/128$ and an integer $H$ sufficiently large, for instance
$H>2+C_b/(1-2^{-b})$. At a start $x\ge H$ look at the dates that are strict
new maxima of $W_i-bi$, including zero. Among these dates at sites at least
$H$ take the last one. It exists by the clock floor. Write $y$ for its site.
Define
$$
 D_H=\{y\in B:y\ge H,\ 3\nmid y,\quad
       \text{no positive strict record from }y\text{ has site }\ge H\}.
$$
Here a positive strict record means a new maximum at a positive date, taken
only up to the stopping time when applicable. The score increments add under
concatenation. After a record at $y$ the later records are exactly the new
positive records measured from $y$. All record prefixes to $y$ are therefore
allowed if $y$ passes the future test. They stay above $y$ before landing,
by the choice of $H$ and the geometric bound in §4. There can be no earlier
stop or repetition. For a site already known to belong to $B$, the test
needs only dates $i<b^{-1}\lg(y/(a_*H))$, since at a qualifying record
$2^{bi}<s(y)/s(T^i y)\le y/(a_*H)$. Multiples of three only have all-even
incoming paths, a negligible set for each fixed target. Even sites prime to
three must be retained.

**Theorem 18.1.** There is a simultaneous decomposition at each $H$,
$$
 \nu_B=\sum_{y\in D_H}\sigma_{H,y},\qquad
 \operatorname{supp}\sigma_{H,y}\subset [A(y)-C_b/y,A(y)],\qquad
 \kappa\int t\,d\sigma_{H,y}(t)=\frac{A(y)}{y} h_b(y).                \tag{20}
$$
Here $h_b(y)$ is the uniform row limit of §4. It is bounded above and
bounded away from zero on $3\nmid y$. Also
$$
 \sum_{y\in D_H,\ y\ge Y}1/y\ll (H/Y)^{1/25}\qquad(Y\ge H).           \tag{21}
$$

For (21), on $[U,2U)$ with $U\ge H$ take $n=\lfloor\lg(U/H)\rfloor$. Each
site through $n$ steps is at least $H$ because every step is at least a
halving. Thus no stop occurs and $W_n\le bn$. The full-block fair count
bound of §4 and at most two partial blocks (bound each by the number of
favorable residues on the full block) give $O(U2^{-n/25})$ choices. Sum over
doubled $U$ starting at $Y$. The record count $O(X/y)$ gives uniform
tightness in the labels for limiting averages of starts, including before
discarding multiples of three by the same counting proof.

For (20), take harmonic averages over odd $x\le X$ with weights
$1/(x\ln X)$. By partial summation the marginal tends to $\nu_B$. Take
simultaneous weak subsequential limits of the labeled terms. The estimate
$O(X/y)$ gives the same $O(1/y)$ mass bound after partial summation. Thus
(21), also for the enlarged list allowing multiples of three, prevents loss
of mass. At each fixed multiple of three there is no contribution from odd
starts $x\ge H$ except possibly $x=y$. The offset identity gives the
indicated interval. For the weighted integral use first all starts, since
doubling preserves the last qualifying label for $x\ge H$ and $A(2x)=A(x)$.
The even contribution is asymptotically half the full value by replacing $X$
by $X/2$ at bounded harmonic cost before normalization. At a fixed $y$ the
sum of $A(x)/x$ gets exactly $A(y)/y$ times the sum of $1/R$ over the
allowed record lifts. By §4 the latter through $X$ is
$$
                  (h_b(y)/\gamma+o(1))\lg X.
$$
Indeed $R(y-C_b)\le x\le Ry$, dates run to $O_y(\lg X)$ by the record
condition, and outside $|j-t/2|\le t^{3/4}$ the row tails are summable. Thus
dates below $(1-\epsilon)\lg X/\gamma$ include the central cells for large
$X$, those above $(1+\epsilon)\lg X/\gamma$ exclude them, and the
intervening rows cost $O(\epsilon\lg X+1)$ by boundedness. Let $\epsilon$
decrease. The full contribution divided by $\ln X$ therefore tends to
$A(y)h_b(y)/(y\gamma\ln 2)$. Taking half gives (20) since
$\kappa=2\gamma\ln 2$. The uniform lower bound follows by appending the
bounded string of halvings from §4 to the positive cylinder at tilt $1/8$,
which costs a factor $2^{-g}$ in the normalized row and preserves the weaker
record. That cylinder argument needs only $3\nmid y$, since the inequality
compares sites to $y$ and uses powers of two modulo powers of three. This
proves the theorem. No choice of the individual subsequential limits will
affect the tests below.

Use the finite list
$$
                      D^0_H=D_H\cap[H,H^{101}]
$$
and for $k$ iid inputs and $F=\sum_i x_i$ or $\prod_i x_i$ put
$$
 b_{H,n}=\sum_{\substack{y_1,\ldots,y_k\in D^0_H\\
             n\le H F(A(y_1),\ldots,A(y_k))<n+1}}
                       \frac1{y_1\cdots y_k}.                       \tag{22}
$$
Write $D$ for the output law of $F$ under $P^{\otimes k}$. The same
construction works with any fixed Lipschitz $F$ on the support box,
including linear combinations or log sums.

**Theorem 18.2.** For $1<p\le\infty$ put
$B_p(H)=H^{1-1/p}\|(b_{H,n})_n\|_{\ell^p}$. Then
$$
          D\text{ has an }L^p\text{ density}
            \quad\Longleftrightarrow\quad \sup_{m\gg1} B_p(2^m)<\infty. \tag{23}
$$
This includes the equality case for every exponent. In particular the first
$L^2$ count is the least $k$ with uniformly bounded
$$
              H\!\!\sum_{\lfloor HF(A(\mathbf y))\rfloor=
                         \lfloor HF(A(\mathbf z))\rfloor}
                               \prod_{i=1}^k(y_i z_i)^{-1}
$$
and the first essentially bounded count is the least $k$ with
$\sup_{H,n} H b_{H,n}<\infty$, along dyadic $H$. In either coordinate higher
powers preserve membership by convolution, using logs for products. The
terms are purely arithmetic for stopped marks with known membership. The
norms $H^{1-1/p}\|(D([n/H,(n+1)/H)))_n\|_{\ell^p}$ are comparable to
$B_p(H)$ up to a vanishing additive error, so their log growth exponents
agree as well.

Indeed (20) gives two-sided bounds by fixed multiples of $1/y$ for the
masses, with mark displacement at most $C_b/H$. Each tuple therefore
contributes to cells within a fixed integer distance of its cell in (22).
Conversely, for each center bin the
sum of its tuple masses is at most the actual mass in the enlarged bin. Taking
sequence norms costs a fixed factor by the
triangle inequality. Terms omitted in (21) cost $O_k(H^{-4})$ in total mass
and at most $O_k(H^{-3})$ after the norm scaling. The actual histogram has
norm at most the density norm by Jensen. Conversely bounded norms give an
$L^p$ density by weak compactness (weak-star at infinity), since the
histograms converge as measures. The $p=1$ question itself is covered by §§8
to 10 for the two operations.

There is an exact continuity and derivative test using the same lists. For a
nonnegative integer $j$ set $H_m=2^{(j+3)m}$ and in (22) use at each site
the weight
$$
                     w_m(y)=y^{-1}\sum_i L_y(H_m,i).
$$
For large $m$ normalize the site weights to a probability and form the
atomic output $D_m$ on the exact values of $F$, without binning. Let
$\rho_j$ be the $(j+3)$-fold convolution of the uniform probability density
on $[0,1]$ and set $R_m(t)=2^m\rho_j(2^m t)$. Then
$$
 D\text{ has a zero-extended } C^j\text{ density}
 \quad\Longleftrightarrow\quad
         \big(R_m^{(j)}*D_m\big)_m\text{ is uniformly Cauchy on }\mathbb R .
                                                                         \tag{24}
$$
These tests use finite rows at every comparison, including the degree-zero
case. To verify (24), (20) gives
$\|\sigma_{H,y}\|=h_b(y)/(\kappa y)+O_B(1/y^2)$ by the clock floor. By §4
the row error in $\sum_i L_y(H_m,i)$ is uniformly $O_D(H_m^{-D})$ for every
$D>0$, since the sum of the signed source after that row has this bound. Its
weighted sum is of the same order by (21). The leading weights have total
mass tending to $\kappa\|\nu_B\|>0$. Thus normalization, the omitted tail
and the mark displacements give an error bounded by
$O_{B,F,k}(H_m^{-1})(\|f\|_\infty+\operatorname{Lip}(f))$ against any
bounded Lipschitz output test, by telescoping the product. The spline is
$C^{j+1}$ with bounded derivatives through that order by iterating
$g\mapsto\int_{t-1}^t g(u)\,du$ starting with the triangular second
convolution. Thus the sum of the supremum norm and Lipschitz constant of any
translate of $R_m^{(j)}$ is $O_j(2^{(j+2)m})$. Replacing $D_m$ by $D$ costs
$O(2^{-m})$ uniformly. Exact mollifications converge uniformly on the stated
derivative if it is continuous. Conversely the uniform limit represents the
distributional derivative of $D$ by testing smooth compactly supported
functions. Alternatively integrate the uniformly converging derivatives
successively from a common point to the left of all supports, obtaining
uniform convergence through order $j$ on the common compact interval. The
undifferentiated limit represents $D$. This proves (24). The splines for
stopped sums and products are piecewise polynomial with rational data.

These are criteria on the native tree, not algorithms deciding basin
membership. Even for the stopped basin the finite window of possible sites
may contain inputs whose membership is unknown. Verifying a finite prefix
never establishes the uniform bound or the Cauchy condition. Unlike a moment
test for an unspecified marginal, (23) uses no limiting weights, and only
one finite window of reciprocal counts per scale.

## 19. Locating possible loss of square integrability

Use either $Z=X$ or $Z=\ln X$ and write $\mu$ for its law. Work now with the
original fixed roots of §4. For $U=2^l$ let $\mathcal R_U$ consist of the
odd units $u\in B\cap[U,2U)$ at which the root is $u$ itself. A root
divisible by three has zero limiting mass because it has only all-even
incoming paths. Write $z_u=A(u)$ or $\ln A(u)$ in the two cases. Let $\mu_U$
be the corresponding submeasure, normalized by the **whole** mass. For all
large $U$, every root in that list has mass between $c_B'/U$ and $C_B'/U$
and support within $C_B'/U$ of $z_u$. The upper bound and localization
follow from §§4 and 8. Every record to $u$ gives this root by addition of
scores, and for large $u$ all such prefixes avoid the stop. The strict
supply gives the lower bound. In particular $\#\mathcal R_U\ll_B U^{1-d}$,
$d=1/25$.

For $k\ge2$ define the integer
$$
 E_k(U)=\sum_{n\in\mathbb Z}\left(
  \#\left\{(u_1,\ldots,u_k)\in\mathcal R_U^k:
               \left\lfloor U\sum_i z_{u_i}\right\rfloor=n\right\}\right)^2.
$$

**Theorem 19.1.** For every $\epsilon>0$ and all sufficiently large dyadic $U$,
$$
 c_{B,k} U^{1-2k}E_k(U)
 \ \le\ \|\mu_U^{*k}\|_2^2
 \ \le\ C_{B,k,\epsilon}U^{1-2k+\epsilon}E_k(U).                      \tag{25}
$$
In particular a necessary condition for $L^2$ is
$\sum_U U^{1-2k}E_k(U)<\infty$. A sufficient one is
$E_k(U)=O(U^{2k-1-\epsilon})$ for some $\epsilon>0$. Thus a failure at any
given $k$ requires, for every $\epsilon>0$, arbitrarily large dyadic scales
with more than $U^{2k-1-\epsilon}$ such ordered coincidences, wholly within
a single octave. At the critical exponent use (23).

For the upper bound apply (7) at $k=2$ to one specified root and one
singleton list. Summing over the indicated geometric sequence of log bands
gives $L^2$ norm $O_{B,\eta}(U^{-3/2+\eta})$ for their convolution, for
arbitrarily small $\eta>0$ in either coordinate. Each additional root costs
$O(1/U)$ in first norm. Group the densities by their center bin, use the
triangle inequality in that bin and use bounded overlap of the enlarged bins
in the squared norm. This gives the upper bound. In each bin the summed
density has mass at least a constant times the count times $U^{-k}$ and
support length at most a constant times $U^{-1}$. Cauchy-Schwarz gives the
lower bound after summing, since cross terms are nonnegative. The necessary
summability follows by the same positivity in the whole convolution. For
sufficiency, the $L^{2k}$ norms of the individual octave transforms equal
the $k$-th roots of the corresponding $L^2$ density norms, by Plancherel.
They sum geometrically with $\epsilon$ in (25) taken smaller than the saving
in the hypothesis. Finitely many low octaves have the required norms by (7).
The triangle inequality and Plancherel prove sufficiency, including mixed
octaves.

**A stronger consequence of sparse multiplicities.** Define $M_U$ as the
maximum number of centers in an interval of length $1/U$. Suppose
$$
                   \sum_U \sqrt{M_U\,\#\mathcal R_U/U}<\infty .       \tag{26}
$$
A sufficient hypothesis is $M_U=O(U^{d-\epsilon})$ for some $\epsilon>0$,
since $\#\mathcal R_U\ll_B U^{1-d}$. Under (26) two iid draws already give
an $L^2$ sum and product, the least possible number. Four iid draws give a
bounded continuous sum density and three give a bounded continuous product
density. A failure of square integrability for either pair therefore
requires multiplicities of at least $U^{d-o(1)}$ along some subsequence in
both coordinates, as the two multiplicities are comparable by the
bi-Lipschitz change on $[a,1]$.

Indeed the pair bound of §8 summed over roots, using localization, gives
$$
             \int_{-T}^T|\widehat\mu|^2
                      \ll_{B,\epsilon} (1+\lg T)^{1/2+\epsilon}
                                                                    \tag{27}
$$
under (26). In detail, for one octave and pair radius $r\le1/U$, at most
$O_B(M_U)$ roots can interact with a given root. Two different ones have
pair mass at most a constant times the geometric mean of the two individual
radius-$r$ bounds, by using cells of length $r$, their two neighbors, and
Cauchy-Schwarz. For $r>1/U$, at most $O_B(rUM_U)$ roots can interact. Bound each
pair by the product of its masses. This gives total pair bound
$O_{B,\epsilon}(r(1+\lg(1/r))^{1/2+\epsilon}M_U\#\mathcal R_U/U)$ for
$0<r<1$. The Gaussian estimate of §8 and the triangle inequality with (26)
give (27). On geometric log bands use the supremum bound from (3) twice more
or that from (5) once more to see that $\widehat\mu$ is in $L^4$ in the real
case and in $L^3\cap L^4$ in the log case. For example the fourth power
costs $O_\epsilon(L^{-1/2+3\epsilon})$ on a band. This proves the claims by
Plancherel and Fourier inversion, with the smooth positive change of
variables for products.

One concrete sufficient input for the stopped case would be a bound
$O(U^{d-\epsilon})$ on the number of different odd stopping counts of just
the roots in that octave. For a fixed count $j$ the duration $t$ has only
$O_B(1)$ choices by (16) and the clock floor, and each pair $(j,t)$ has
$O_B(1)$ sites per bin by grid spacing. Even logarithmic stopping time for
those roots would suffice. We have no such estimate. Equations (25) and (26)
locate a possible obstruction in multiplicities across many different
clocks. A single root cannot cause it.


## 20. Balanced convolutions and thresholds

For either coordinate let $n_2$ be the first $k$ with an $L^2$ density of
$\mu^{*k}$. Define $n_\infty,n_{C^0}$ similarly for bounded and continuous
densities. Nullity gives the lower bound below. For the upper bound use
(7) and §9 at $k=13$, where $1/2-13/25=-1/50$ leaves room for the loss.
$$
                            2\le n_2\le13.
$$
For any $k\ge1$, the law of the difference of two independent $k$-sums has an
essentially bounded density if and only if $k\ge n_2$. This is also exactly when it
has a continuous density. In the positive coordinate obtained from the log
difference the result is for the quotient of the two products. For a general compact
law $\lambda$, if $\lambda*\check\lambda$ has a bounded density, $\check\lambda$
denoting reflection and $f$ that density, then
$\sum_I\lambda(I)^2\le2r\|f\|_\infty$ on the length $r$ grid. Indeed two
draws in the same cell differ by at most $r$. The histogram argument of §18 forces an $L^2$ density. Conversely $L^2$ gives
a continuous autocorrelation by translation continuity in $L^2$, with exact maximum
$\|d\lambda/dx\|_2^2$ at zero. Take $\lambda=\mu^{*k}$. In particular the threshold
for boundedness of balanced even powers is exactly twice the unbalanced
$L^2$ threshold. For positive sums or products
$$
              n_2\le n_\infty\le n_{C^0}\le 2n_2\le26 .
$$
For the last implication use two $L^2$ densities. Here a continuous version always
means continuous on the entire line after zero extension.

More generally, for integer $j\ge0$ the balanced density is $C^{2j}$ exactly when
$\mu^{*k}$ has an $H^j$ density. Here $f$ denotes the difference density in the
chosen coordinate, before any quotient change of variables. When these
conditions hold the value at zero of $(-1)^j f^{(2j)}$ is
$$
                 \int (2\pi\xi)^{2j}|\widehat\mu(\xi)|^{2k}\,d\xi .
$$
For the converse start with continuity, which already gives integrability of the
nonnegative spectrum. Apply $j$ copies of the operator $(2f(x)-f(x+h)-f(x-h))/h^2$
at zero. The resulting numbers are bounded by the $2j$-th derivative norm by
iterating the triangular average formula for the central difference. The Fourier
integrand is nonnegative with additional factor $(4\sin^2(\pi h\xi)/h^2)^j$. Fatou
gives finiteness of the displayed moment. Direct inversion proves sufficiency and
the formula. Logs and exponentiation preserve $C^j$ membership for these compactly
supported laws away from zero in the positive coordinate, including the Jacobian.

There is also a qualitative dichotomy across **all** powers. Some positive
convolution power in the chosen coordinate has a $C^1$ density if and only if this
particular $\mu$ has a power Fourier bound. Indeed integration by parts gives
$|\widehat\mu(\xi)|=O(|\xi|^{-1/k})$ from such a $k$-fold power, while any bound
$O(|\xi|^{-\alpha})$, $\alpha>0$, gives $C^j$ as soon as $k\alpha>j+1$ by inversion.
Thus either every finite order eventually occurs, or even the first derivative fails
in every power. Section 11 forbids $C^{k-1}$ for the positive $k$-fold outputs.
Section 18 gives separate tests at the intermediate integers. The power bound for
the specified law would imply positive Fourier dimension of its support in that
coordinate. The reverse implication does not follow from the definition.

## 21. Singular joinings and integer selections

Write $Q=\bigotimes_{i=1}^m P_i$ for the product of prescribed component
probabilities and $\mathcal J$ for probabilities with those marginals. A joining
here imposes no stationarity in an additional time variable. For a closed relation
$R\subset\prod K_i$ (for example $F(\mathbf x)\in K_C$, or $F(\mathbf x)=x_m$ with
the output included), the following is an exact criterion.

### 21.1. Optimization over all joinings

**Theorem 21.1.** Partition each compact support by intervals of mesh tending to
zero, in nested finite partitions with endpoints outside the support except for the
exterior cutoff. Use nonempty cells. Such partitions exist by nullity. At level $n$
assign a nonnegative table to product cells, with all one-coordinate sums prescribed
by the marginal cell masses. Let $q_n$ be the maximum total table mass on cells
meeting $R$. Then
$$
              \max_{\pi\in\mathcal J}\pi(R)=\lim_n q_n .               \tag{28}
$$
In particular full feasibility is equivalent to $q_n=1$ at every stage. All the
joinings satisfying the relation are exactly the consistent such tables carried by
the meeting cells at every stage. When $Q(R)=0$, every joining places at least its
mass on $R$ in its singular part. Equation (28) includes relations for which even a
completely singular joining cannot work.

Indeed these are clopen partitions of the supports, so meeting-cell unions are
decreasing closed neighborhoods relative to the product with intersection $R$.
Maxima exist by finite compactness. Each table lifts to a joining by using
conditional products in its cells, which have strictly positive individual marginal
masses. Compactness gives a weak subsequential limit of maximizing lifts. On each
fixed earlier clopen union it has at least the limiting value. Continuity from above
proves equality, since the reverse inequality holds for any joining. The same
argument for consistent tables gives existence and uniqueness by uniform
approximation of continuous tests. For two marginals full feasibility also says that
every finite union of first cells has mass at most the second mass of its neighbors.
To see sufficiency maximize the mass shipped on permitted pairs subject to row and
column capacities. From unsaturated rows traverse permitted edges forward and edges
with positive flow backwards. Reaching an unsaturated column allows a positive
augmentation along a simple path. Otherwise all neighbors of reachable rows are
saturated and receive only flow from those rows, contradicting the inequality if any
row is unsaturated.

Some explicit cases distinguish law from support. For identical marginals,
$F=tX+(1-t)Y$, $0<t<1$, has the original law only on the diagonal, by
$$
          \mathbb E X^2-\mathbb E F^2=t(1-t)\mathbb E(X-Y)^2.
$$
The same holds for a weighted geometric mean by logs and for positive-weight means
of any finite number by summing pair differences. In the support-only problem a
diagonal always works for these means. For $F=X+Y$ a full support-only joining is
impossible. On $X>1-a$ the sum exceeds 1 regardless of $Y$, and this event has
positive probability. For the product take $X,Y$ with equal marginals and suppose
$XY\ge a$ almost surely. Then for every $b'\in(a,1)$ one needs $P([a,b'])\le
P([a/b',1])$. This last condition requires a separate test.

**Precise product test.** In fact these inequalities at all $b'$ are necessary and
sufficient for *the hull constraint* $XY\ge a$. Put $U=-\ln X$, $V=-\ln Y$, $L=-\ln
a$. The constraint becomes $U\le L-V$. The inequalities are exactly stochastic
ordering of these two continuous distributions, also at thresholds approached from
either side. Coupling their quantile functions at a common uniform argument realizes
the order, since the larger cumulative function attains each probability first. This
proves the equivalence. Full membership $XY\in K$ requires the additional gaps in
(28). No product support impossibility is inferred from the lower endpoint alone. If
the product must have precisely law $P$, the log first moment already gives a
contradiction.

### 21.2. Exact non-diagonal couplings with smooth lower projections

**Theorem 21.2.** In each native component as above, for every $h\ge2$ there exists
a joining of $2h$ copies of $P$ on
$$
                    X_1+\cdots+X_h=X_{h+1}+\cdots+X_{2h}              \tag{29}
$$
such that **every projection on at most $2h-2$ coordinates is absolutely continuous
relative to the corresponding independent product**. The joint law is singular
relative to the independent product, and every projection on $2h-1$ coordinates is
singular too. There is a separate joining with the identical statements for equality
of products.

Thus already $X+Y-Z$ can have precisely the original law on a singular three-input
joining with all pair laws absolutely continuous relative to independence. The
analogous operation is $XY/Z$. Almost surely no two coordinates coincide. This
construction excludes a diagnosis of all exceptional joinings by diagonal
coincidences or by their proper pair projections.

**Proof.** Work in either additive coordinate, with marginal $\mu$. Every nonzero
positive remainder $\lambda\le\mu$ contains a nonzero submeasure whose normalization
$\rho$ has an $L^2$ convolution square. Indeed multiply a positive root piece by
$d\lambda/d\mu$, choosing the piece to retain positive mass, and use domination and
(7) for the root square. Also $\rho*\check\rho$ is in $L^2$ by Plancherel, since
both squared transform moduli coincide. Every signed sum of two or more independent
$\rho$ draws with coefficients $\pm1$ therefore has an $L^2$ density.

On the $2h$-fold product of $\rho$, weight by $(2\epsilon)^{-1}$ times the indicator
that the absolute difference in (29) is at most $\epsilon$. These finite measures
have masses tending to $\|\rho^{*h}\|_2^2>0$ by $L^2$ translation continuity. A weak
subsequential limit is concentrated on equality. For any projection retaining $2h-2$
coordinates write $s$ for their signed sum. The projected weights are the interval
averages at $-s$ of the omitted signed pair density $g$. These averages converge in
$L^2$ of length to $g$ by translation continuity. Since the distribution of $s$ has
an $L^2$ density, the weights converge in first norm against the retained product by
Cauchy-Schwarz. Thus the claimed absolute continuity holds for the limit on those
projections and hence on all smaller ones. It holds relative to powers of $\mu$ as
well.

The limit is invariant under permutations within sides and interchange of sides. Its
identical one-coordinate marginals have a finite almost everywhere density against
$\lambda$. Restrict all coordinates to where this density is at most $M$ and divide
the measure by $M$ for sufficiently large finite $M$. This gives a nonzero symmetric
subjoining with common marginal at most $\lambda$ and the indicated absolute
continuity. To fill all the mass start with $\lambda=\mu$, at each stage taking such
a subjoining of at least half the supremal possible mass among measures with these
properties, and subtract its common marginal. If the decreasing remainders had a
nonzero limit, the preceding construction on that limit would give a fixed positive
lower bound on the suprema. This contradicts summability. The countable sum is the
required joining. The full product assigns probability zero to equality by
atomlessness, and each $2h-1$ projection lies where a sum with at least two
effective variables belongs to the null marginal support, a product-null event by
§§9 to 10. For the log coordinate this uses (5)-(7) and nullity of $\ln K$.
Exponentiate. This completes the proof.

### 21.3. Exact price in arithmetic sampling

Suppose a finite experiment has distinct indexed outcomes with uniform weights and a
vector of marks whose empirical law tends weakly to $Q$. Assume the sample sizes
tend to infinity. Then **every** probability $\pi$ carried by $\operatorname{supp}Q$
is attainable as a weak limit on subsets of outcomes with sizes tending to infinity
and fractions tending to zero. Among selections converging to such a $\pi$, the
greatest possible limiting fraction is
$$
 \begin{cases}
  1/\|d\pi/dQ\|_\infty &\text{if }\pi\ll Q\text{ with bounded density},\\
  0&\text{otherwise}.
 \end{cases}                                                         \tag{30}
$$
For necessity test a putative limiting fraction $c$ on nonnegative continuous
functions to obtain $c\pi\le Q$. For sufficiency use the finite interval boxes of
(28), extending the intervals across the full range of empirical marks with
endpoints of zero $Q$ boundary mass. At a fixed resolution every box of positive
$\pi$ mass has positive limiting supply. For any $c'$ strictly below a positive
bound in (30), choose $\lfloor c' N\pi(I)\rfloor$ indices per box out of $N$
outcomes. For fraction zero use instead $\lfloor \sqrt N\pi(I)\rfloor$. At a fixed
resolution all choices work eventually. Increase resolution slowly, requiring the
rounding losses divided by selected size to go to zero, and take $c'$ up to the
bound when positive. This proves both statements. For closed relations carried by
the limit one can choose boxes so that every selected mark vector has distance
tending to zero from that relation.

Apply this to the two experiments in (13), conditioned on the indicated components.
For fixed-target triples this allows any prescribed joining of the **three inputs**,
for all sufficiently large targets along the limiting construction, irrespective of
the behavior of the target mark. In particular a vanishing fraction can realize the
three-input law from (29). For the free sum experiment the output mark can be
included. For equality of integer sums one can go further. Sample all tuples in
$[1,N]^{2h}$ with
$$
                        n_1+\cdots+n_h=n_{h+1}+\cdots+n_{2h}.
$$
The unconditioned count is between $N^{2h}/(hN)$ and $N^{2h-1}$ by Cauchy-Schwarz on
representation counts and solving for one coordinate. For component marks telescope
one centered factor at a time and apply (12), Parseval on two other factors and the
trivial bound on the remaining $2h-3$ factors. The error is $o(N^{2h-1})$. By
conditioning on the prescribed components, all with positive means, the limiting law
is the independent product. Thus (29) can be realized in the limit while the integer
equation holds **exactly** at every sample size. Every such realization has limiting
fraction zero. This does not assert exact mark equality at finite size.

### 21.4. Finite equality and fixed trajectories

There is also a finite valuation constraint. For unit sites in one native class
replace $A(v_i)$ by (16) after dividing by $c$. For nonzero integer coefficients
$b_i$, the relation $\sum b_i A(v_i)=0$ requires the minimum of $v_3(b_i)+j(v_i)$
and separately the minimum of $v_2(b_i)-t(v_i)$ to occur at least twice, by
reduction after clearing the minimum valuation. Exactly, put $J=\min j(v_i),
T_0=\max t(v_i)$. The remaining integer test is
$$
                  \sum_i b_i v_i\,3^{j(v_i)-J}2^{T_0-t(v_i)}=0.
$$
In particular if numbers and marks satisfy the same three-term relation, and two
heights $s$ agree, all three heights agree, by subtracting the scaled equations.
Equal heights are exactly equal pairs $(j,t)$ by (16), hence simultaneous
equal-count meetings at a common odd site before or at the stop, or on the common
escaping tail. The converse follows by substitution. For the four-site equation
equal heights likewise suffice. This concerns units, with prime factors of
coefficients included. Merely sharing a basin is insufficient.

For comparison, fixed translates and $2,3$ dilations have diagonal limiting marks by
§13. In any subselection of positive limiting fraction the empirical difference
still tends to zero in probability, although the common marginal can be biased. On a
native odd departure $x$ the exact mark at $3x+1$ exceeds $A(x)$ by $A(x)/(3x)$, and
the mark at $2x$ agrees exactly. A fixed finite string of forward steps changes the
mark by a quantity tending to zero at large starts, since the sites are bounded
below by repeated halvings. These experiments cannot realize the distinct-coordinate
joining in Theorem 21.2 at positive density.

The arithmetic sampling and optimization statements apply whenever their stated
marginal and independent-limit hypotheses hold, in particular to the actual-clock
comparison of §14 for the relevant experiments. The existence proof in 21.2 only
uses the positive decomposition, square smoothing and null marginal support. The
finite valuation constraints instead require the native height identity. No step
replaces the incident weights in (14) by a product of independent survival measures.
A hypothetical native escape has positive component mass by §4, and both the special
joinings and the restrictions on typical samples would hold there. The edited rays
retain the separate slope charges of §2. None of these couplings establishes an
extinction identity.

## 22. Realizing both equalities exactly on native integers

In (30) the finite marks need only approach a relation. For the balanced relation
one can do better. The main point is to control frequencies **up to the lattice
period of a single record cell**, including frequencies moving with the cell. A weak
limit alone would not imply the conclusion.

**Theorem 22.1.** The additive joining of Theorem 21.2 can be chosen as a limit on
sets of distinct ordered tuples of native positive integers in $B$, of cardinality
tending to infinity and with minimum coordinate tending to infinity. Each tuple has
pairwise distinct coordinates and satisfies
$$
 \sum_{i\le h} n_i=\sum_{i>h} n_i,\qquad
 \sum_{i\le h} A(n_i)=\sum_{i>h} A(n_i),\qquad
                         s(n_1)=\cdots=s(n_{2h}).                      \tag{31}
$$
All coordinates in each tuple meet at one site at equal time and equal odd count.
Starts can all be required to be $1\bmod6$. Their limiting marginal is exactly the
probability normalization of the odd-start law. The selections have zero limiting
fraction among unrestricted balanced representations in expanding boxes containing
them. This result uses the native arithmetic before the common site. It makes no
assertion of simultaneous exact integer product identities.

### 22.1. A uniform estimate for one row and count

Fix a target $v\in D_{H_0}$ for one fixed sufficiently large $H_0$ as in §18. Thus
no stop or repetition is possible on record arrivals at $v$. Use the coordinate
$z=x/R$ for these arrivals, so $A(x)=z/s(v)$. For length $n$ and count $j$ put
$$
 C_{n,j}(\xi)=\frac1R\sum_{x\text{ record to }v}e(\xi x/R),
                 \quad R=2^n/3^j,\quad W=\lg R,
$$
with zero on impossible cells. Thus $C_{n,j}(0)=L_v(n,j)$. In this subsection take
even $N\to\infty$, $J=N/2$, $R_N=2^{\gamma N}$. Let $\rho_N$ be the probability in
$z$ from that cell, so its transform is $C_{N,J}(\xi)/L_v(N,J)$. By §4 the
denominator is $\asymp_v N^{-1/2}$. We prove, for every sufficiently small
$\epsilon>0$,
$$
 \begin{aligned}
 |\widehat\rho_N(\xi)| &\ll_{v,\epsilon} (1+\lg|\xi|)^{-1/2+\epsilon}
                   &&(2\le|\xi|\le 3R_N/5),\\
 \int_{-T}^T|\widehat\rho_N|^2
       &\ll_{v,\epsilon}(1+\lg T)^{1/2+\epsilon}
                   &&(2\le T\le R_N).
 \end{aligned}                                                         \tag{32}
$$
We include details about normalization, since a loss of $\sqrt N$ in the first
estimate would defeat its use here.

In this subsection only, reuse $\delta$ for a small positive exponent. Let
$L=\lg|\xi|$ be large and $r=L^\delta$ with $0<\delta<\epsilon/10$. In surviving
cells with $L\le W\le L+r$ and $|\xi|/R\le 3/5$ we have
$$
                         |C_{n,j}(\xi)|\ll_{v,\epsilon} L^{-1+\epsilon/2}.
                                                                         \tag{33}
$$
Here $L\le n\le (L+r)/b$. Outside $|j-n/2|\le n^{1/2+\delta}$ use the rapid tail of
§4. Inside that range the total score $W-bn$ exceeds $c n$ for an absolute $c>0$ for
large $L$. Translate starting sites by each $d'=0,\ldots,\lceil2^{2r}\rceil-1$,
using the first $m=\lfloor n^{1-\delta}\rfloor$ bits for meetings. If two translates
meet with equal counts there, their cell indicators agree. Indeed comparisons of the
terminal score with dates before $m$ hold automatically, and later comparisons use
the same endpoint data. Parity cylinders are exact, and all relevant starts are
positive even after the small shifts by the localization $R(v-C_b)\le x\le Rv$.

We need the normalized number of **cell members** in a failure cylinder $E=E_m(\pm
d')$. We claim the bound
$$
                O_v(n^{-1/2}\Pr E)+O_{v,D}(n^{-D}).                  \tag{34}
$$
Discard first-block offsets $U>n^M$ for a sufficiently large fixed $M$, by the fair
first moment on the localization interval, with incomplete blocks costing
$O(2^m/R)$. For a given first-block count $q$ and ratio $R_0=2^m/3^q$, the remaining
start $y$ is a record in cell $(n-m,j-q)$. Upper bound by all such lifts with weight
$$
          R_0^{-1}\sum_{\text{retained first words in }E,\ J_m=q}
                              1_{y\equiv U\bmod 3^q}.
$$
Both the localization and the normalization are as in (4), except that the second
list is now a record cell. The weight has mean the fair probability of this first
list and supremum at most $n^M+1/R_0$ by spacing. Discard also $q>3m/5$ in the
original interval at exponentially small cost, so $R_0\ge1$. Apply the record
residue estimate of §4 for $q$ trits. Its proof works verbatim for $q\le m$ by §3
with exponent $\delta/2$ in the trit range, since the segment used there has length
comparable to $n$. The normalized error summed over counts is rapid after paying the
polynomial supremum. The residual cell mass is $O(n^{-1/2})$ uniformly by the fair
majorant. This gives (34).

In the full integer sum for $C_{n,j}$ replace its shifted indicators by the original
ones. The two errors are bounded by (34), once with each displacement sign. By (1)
their cost is $O_v(n^{-1/2}(1+r)\ln(2+m)/\sqrt m)+O_D(n^{-D})$. The resulting
geometric average costs $O(2^{-r})$ since $\|\xi/R\|\gg2^{-r}$. This proves (33).

For higher surviving cells $W>L+r$ there is the recursion
$$
              C_{n,j}=(C_{n-1,j}+C_{n-1,j-1})/2+e_{n,j},\qquad
                       |e_{n,j}|\ll_{v,D}(W-L)^{-D}.                 \tag{35}
$$
Indeed prepend one letter to the two shorter record lists. The odd parent on class
two changes $z$ by $-1/(2R')$ where $R'=2^{n-1}/3^{j-1}$ is the shorter ratio. Its
phase error is $O(2^{L-W})$. For removal of the residue restriction use the record
proof of §4 with initial segment $m'=\lfloor b(W-L)/16\rfloor$ on the shorter cell.
The phase in $y/R'$ on its localization interval can be frozen on blocks of $2^{m'}$
consecutive integers at cost $O(2^{m'+L}/R')$ per bounded normalized interval
length. The complete-block digit errors are arbitrary powers of $m'^{-1}$ by §3. A
failed early comparison is still bounded by the fair tail between the comparison
date and $2m'$ as in §4. Partial blocks cost $O(2^{2m'}/R')$. This proves (35)
uniformly also for counts near the killing line. An empty shorter list contributes
zero.

Iterate the fair recursion backwards, stopping on leaving the triangle, hitting a
killed cell or reaching $W\le L+r$. The only nonzero boundary terms are in
$L+r-1<W\le L+r$, since one downward step costs at most one. A given cell at date
$n$ is visited with probability at most $G(N-n,J-j)$, by dropping the stopping rule.
For $n\le N/2$ this is $O(N^{-1/2})$. In the boundary strip $n=O_b(L)$, there are
$O_\delta(L^{1/2+\delta})$ central cells, since $W=\gamma n+O(n^{1/2+\delta})$ and
the strip allows boundedly many counts per date. Others have rapid tails. For
$n>N/2$ in that strip we have $N=O_b(L)$ and use total stopping probability at most
one. Thus (33) gives the required first bound after multiplying by $O_v(\sqrt N)$.
If the initial cell itself has $W\le L+r$, use (33) directly.

For clarity, the accumulated errors in (35) are rapid in $L$ after the same
normalization. In each unit strip of $W>L+r$ there are $O_b(1+W)$ surviving cells,
since $n<W/b$ and counts are spaced by $\theta$. At $n\le N/2$ the normalization is
paid by the visit probability, and at $n>N/2$ it is at most $O_b(\sqrt W)$. Sum
$(1+W)^{3/2}(W-L)^{-D}$ over the strips, increasing $D$ as needed. This finishes the
first bound.

### 22.2. Energy and comparison to the full law

Let $\sigma_v=\sigma_{H_0,v}$ in (20), expressed in the $z$ coordinate by
multiplication by $s(v)$. It satisfies the pair estimate of §8 with constants
allowed to depend on $v$. Indeed for each record start to $v$ the global cut is at
$v$ or later, with root equal to that of $v$, by score addition. Harmonic
subsequential limits of those starts are dominated by the corresponding root measure
by §6 and partial summation.

For $H>v$ split a cell approaching $v$ at the last record at site at least $H$, as
in §18. For all large $N$ the initial sites of the central cell exceed $H$ when $\lg
H\le bN/4$, since $x\ge(v-C_b)2^{\gamma N}$. Call the intermediate target $y$. Its
suffix to $v$ is itself a record of some length $l$ and count $q$. These are
determined by $y$, by first arrival, and $R_l=2^l/3^q\asymp_v y$. Define $\mathcal
Y_H$ to consist of those $y\in D_H$ having a record to $v$. All record starts to
such a $y$ give both labels $y$ at height $H$ and $v$ at $H_0$, by concatenation and
the two future tests. Conversely these are the only possible intermediate labels
prime to three. Multiples of three have only the even prefix and will be handled
separately.

For each $y\in\mathcal Y_H$ the central probability assigned to it is exactly
$$
          \frac{L_y(N-l,J-q)}{R_l L_v(N,J)}                            \tag{36}
$$
when $l\le N$, with impossible cells zero. If $l\le N/2$ this is $O_v(1/y)$ by the
majorant. If $l>N/2$ it is $O_v(\sqrt N/y)$ and $y\ge(v-C_b)2^{bN/2}$. Thus by (21)
the latter total is exponentially small, uniformly for $\lg H\le bN/4$. The counting
proof of (21) also bounds these long terms with $3\mid y$. Short terms with $3\mid
y$ cost only $O_v(\sqrt N 2^{-N/2})$ in total by (21) and the unique even prefix of
length $N-l$, or directly by (36) with its all-even row.

Take simultaneous subsequential limits at $H_0$ and all integer $H>v$ in (20). They
assign $\asymp_B1/y$ mass to each intermediate $y\in\mathcal Y_H$ inside $\sigma_v$,
by the label equivalence. Their sum exhausts $\sigma_v$ by tightness. Both the
central and limiting pieces at a given $y$ have $z$ within $O_v(1/H)$ of $s(v)A(y)$.
In particular, with $H=\lceil T\rceil$ and $T$ sufficiently large, pair mass at
distance $1/T$ in the central probability is bounded by a constant times the pair
mass of $\sigma_v$ at distance $C_v/T$ plus the exceptional mass just estimated. To
absorb that error into $O_v(1/T)$ restrict first to $\lg T\le bN/400$, since
$d=1/25$ in (21). This gives the §8 pair estimate at these scales. For larger $T\le
R_N$ the raw grid spacing $1/R_N$ and equal atom weights $O_v(\sqrt N/R_N)$ give the
same bound $O_v(\sqrt{1+\lg T}/T)$ directly, with the harmless extra log power
allowed. Bounded $T$ use total mass. The Gaussian argument of §8 yields the second
assertion of (32) (for distances below $1/T$ use the bound at $1/T$ itself).

In fact the whole sequence converges to
$$
                   d\rho(z)=\frac{\kappa z}{h_b(v)}\,d\sigma_v(z).
                                                                         \tag{37}
$$
Indeed for fixed $H$ and $y\in\mathcal Y_H$, (36) tends to $h_b(y)/(R_l h_b(v))$ by
the fixed-translate central binomial ratio. This is exactly the mass assigned to
that label on the right of (37), since (20) weights by the mark, $z=s(v)A(x)$ and
$R_l=s(y)/s(v)$. The preceding estimates give tightness in $y$ for each $H$. Test
any continuous function on the common compact range by freezing it at each
$s(v)A(y)$, with error bounded by its modulus at $O_v(1/H)$ times bounded total
mass. First pass $N$ to infinity and then let $H$ increase. This proves (37),
including independence of the harmonic subsequence. In particular $\rho$ is atomless
and equivalent to $\sigma_v$ with densities bounded above and below.

### 22.3. From the grid to exact identities

It follows from (32) that
$$
 \lim_{M\to\infty}\limsup_{N\to\infty}
 \int_{M\le|\xi|\le 3R_N/5}|\widehat\rho_N(\xi)|^{2h}\,d\xi=0
                   \qquad(h\ge2).
$$
Indeed use the second estimate and two factors of the first on bands with log
endpoints $L,2L$ truncated at the upper limit, and sum $O(L^{-1/2+3\epsilon})$ over
doubled $L$. The same tail conclusion holds on $[-R_N/2,R_N/2]$ for products of $2h$
transforms at arguments $\pm\xi+\lambda_i$ with fixed real shifts, by Hölder and the
extra margin in (32).

On the $2h$-fold central product give weight $R_N$ to exact solutions of (29) in
coordinate $z$ and zero to all others. For the test $\prod_i e(\lambda_i z_i)$ its
integral is precisely
$$
             \int_{-R_N/2}^{R_N/2}
                      \prod_i\widehat\rho_N(\lambda_i+\epsilon_i\xi)\,d\xi,
           \qquad \epsilon_i=1\ (i\le h),\quad \epsilon_i=-1\ (i>h),
$$
using the positive Fourier sign. This is exact orthogonality on the grid
$R_N^{-1}\mathbb Z$. The integral tends to the corresponding whole-line integral for
$\rho$, by compact frequency convergence and the tail estimate. That integral is
exactly the limiting hyperplane measure of §21.2 constructed from $\rho$ with the
same tests. Indeed the two weighted side sums have $L^2$ densities by domination by
$\rho^{*h}$, and interval averaging converges by translation continuity. Plancherel
gives the displayed whole-line formula. The limiting mass is $\|\rho^{*h}\|_2^2>0$.
Finite linear combinations of the tests are dense on the compact coordinate box by
trigonometric approximation on a larger periodic box. Hence the discrete measures
converge weakly to that finite measure, denoted $\Pi_v$ after returning to the mark
coordinate. Exact grid equality is (31) because every input comes from the same
$(N,J,v)$ with height $R_N s(v)$.

We explain why full marginals can still be prescribed. Write $\rho'$ for the law
$\rho$ in the mark coordinate. For every Borel set $D$ of positive $\rho'$ measure,
$\Pi_v(D^{2h})>0$. For continuous weights between zero and one on all coordinates
the side-density calculation just given computes the resulting mass as the squared
$L^2$ norm of the weighted $h$-fold sum in the original $z$ coordinate when the same
weight is used on each. For an indicator approximate by continuous weights in
$L^1(\rho')$ with a subsequence converging almost everywhere. The left side
converges by absolute continuity of the projections of $\Pi_v$. The weighted side
densities converge in $L^1$ by telescoping, and in $L^2$ by domination by the
unweighted $L^2$ density (truncate that density first). The limit has positive
integral, proving the assertion.

For any nonzero remainder $\lambda\le P$, the decomposition at $H_0$ and the
equivalence just proved give a $v$ and a set $D$ of positive $\rho'$ measure on
which $\lambda$ dominates a positive multiple of $\rho'|_D$. For example use a
positive level set of $d\lambda/dP$ charged by the selected piece. Restrict $\Pi_v$
to $D^{2h}$, then truncate its common marginal density and rescale as in §21.2. The
greedy filling argument there now gives a full joining, a countable sum of measures
absolutely continuous with respect to the $\Pi_v$. Its projections have all the
stated properties.

Finally, each point in the support of any $\Pi_v$ has arbitrarily many exact tuples
in every open neighborhood at arbitrarily large minimum coordinate. The finite
weighted measures put positive mass there in the limit inferior, each tuple has
weight $R_N/(R_N L_v(N,J))^{2h}\to0$, and all starts grow. One may avoid
coincidences by first restricting the neighborhood to distinct coordinates, since
pairs have absolutely continuous projections. Approximate the full joining by finite
empirical tables on boxes of decreasing mesh with null boundaries. In each positive
box choose the required number of distinct tuples from these supplies, beyond any
prescribed increasing lower bound on all coordinates. This proves convergence on
actual sets without repetition. The limiting fraction is zero by (30) and
singularity. This proves the unrestricted-start version.

**Restriction to one unit class.** Repeat the construction with the cell restricted
to $x\equiv1\pmod6$. Denote the unnormalized transform with this restriction by
$C^*_{n,j}$. For a restricted start in a surviving cell of positive length the first
step is odd and corresponds bijectively to shorter starts $y\equiv2\pmod9$.
Therefore, writing $R'=3R/2$,
$$
 C^*_{n,j}(\xi)=\frac32 e(-\xi/(2R'))\frac1{R'}
              \sum_{y\equiv2\bmod9}e(\xi y/R')
$$
where the sum is in the shorter cell $(n-1,j-1)$. In particular its mass at a fixed
central translate is asymptotic to one sixth of the unrestricted mass by §4, with
the same conclusion at every fixed intermediate target prime to three. This uses
$G(n-1,j-1)/G(n,j)=2j/n\to1$. Hence (36) for each fixed label has the same limit
after restriction and normalization. The global energy and tightness bounds persist
by domination. For $W>L+r$ apply the proof of (35) with two trits. The result is
$C_{n-1,j-1}(\xi)/6$ plus a rapid error in $W-L$, after which all recursion is
unrestricted. For an initial central cell in $L\le W\le L+r$ use shifts $6d'$ in
(33)-(34). They preserve the residue and the phase step now has distance $\gg2^{-r}$
from the integers throughout this strip for $|\xi|\le R_N/10$. The meeting estimate
pays only a fixed additional constant in the logarithm. Thus (32) holds on that
smaller frequency band for the restricted probabilities, with the same energy bound.
Finally the signed sum of the $2h$ sites is a multiple of six. Integrate over
$[-R_N/12,R_N/12]$ and give weight $R_N/6$ to equality. The band margin still
handles every fixed shift, and the preceding convergence, filling, and selection
proof is unchanged. This proves Theorem 22.1.

**Exact asymptotic count.** In the restricted cell let $D_N$ count ordered exact
solutions with all $2h$ sites distinct. The restricted cell size is asymptotic to
$R_N G(N,J)h_b(v)/6$. The preceding measure convergence gives
$$
 D_N\sim 6^{1-2h} R_N^{2h-1} \big(G(N,J)h_b(v)\big)^{2h}
                           \|\rho^{*h}\|_2^2 .
$$
Indeed the limiting measure gives zero mass to the closed coincidence diagonals by
the pair statement. Equivalently, for cell size $m$ the normalized mass
$R_N D_N/(6m^{2h})$ tends to $\|\rho^{*h}\|_2^2$. Here $\rho=\rho_v$
is in the $z$ coordinate of (37), as required in (c). Thus the method
gives a positive leading coefficient within a single cell even though the fraction
in the full experiment vanishes.

For a small exact illustration, $419+409=421+407=828$. All four stops have
$(j,t)=(12,28)$, so the same equality holds on marks. Permuting within sides and
exchanging sides gives identical marginals on this finite example. The limiting
proof above is needed for the non-atomic marginal. A single restricted central cell
at $v=32770$, $N=48$, $J=24$ also gives
$32658697+32658595=32658607+32658685$ with all four sites $1\bmod6$.
