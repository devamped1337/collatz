---
name: theory/g2_divergence/L16205_density_of_visits_to_odd_sites/_proof
desc: |
  Bound the density of visitors using overlapping inverse word counts
  and an entropy argument for reaching marked residues. Control the mass
  of a limiting record site and sum a ballot estimate over possible
  escaping labels. Treat sparse edits by stopping before the first
  changed departure.
tags: []
sources: []
created: 2026-12-27T11:48:01Z
updated: 2026-12-27T11:48:01Z
---

# theory/g2_divergence/L16205_density_of_visits_to_odd_sites/_proof

***

For [[theory/g2_divergence/L16205_density_of_visits_to_odd_sites/_index|L16205]]
we use the parity formula (1) and edited examples in the
[[theory/g2_divergence/L16203_visibility_of_reflected_phases/_proof|proof of L16203]]
and Sections 6 to 7.2 in the
[[theory/g2_divergence/L16204_frequency_gaps_and_observation_times/_proof|proof of L16204]].
We retain their numbering outside the appendices. Appendix A derives the
inverse counting estimate for a set of marked residues. Appendix B constructs
a path to one of these residues from every positive odd target coprime to
three. The argument uses the binary cancellation and additive construction of
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
and *Binary cancellation in the Collatz inverse tree*. We give the needed
estimates here. The quantitative lower bound concerns visits without a
prescribed first entrance date.

Write $T$ for the shortcut with even branch $x/2$ and odd branch $(3x+1)/2$,
$b_i=T^i x\bmod 2$, $J_t=\sum_{i<t} b_i$, $\log=\log_2$ and $\ln$ for natural
logarithms. Set

$$
\theta=\log 3,\quad \gamma=1-\theta/2,\quad \sigma=\theta/(2\gamma^{3/2}).
$$

Thus $W_t=t-\theta J_t$, $R_t=2^{W_t}$ and $T^t x=x/R_t+U_t$ with
$R_t U_t=\sum_{i<t} b_i R_i/3$ by (1).

Set $A=2^{24}$ and $\beta=2^{-14}$, $C_0=2^{14}$. At date $t$ a record means
that $D_t=W_t-\beta t$ strictly exceeds every earlier score, including the
empty comparison when $t=0$. For fixed terminal $y$ and $J_t=j$, let
$L_y(t,j)$ count integer starts of such records divided by $2^{t-\theta j}$.
Write $h_y$ for the limiting sum over $j$ as in (18). The partition (23) uses
$x>A$ and the maximizing record through the first entrance into $[1,A]$
inclusive, or over all dates without entrance. Its terminal $y_x$ has
limiting law $\pi$. Write $\rho$ for the escape density and $B_1$ for the
basin of 1. A unit here is coprime to three, with oddness specified
separately.

## 7. Density from record labels

### 7.3. Components

A component is defined by meeting at possibly unequal times. This is an
equivalence relation by determinism, and component membership is invariant in
both directions. Every nonempty invariant set contains an odd unit, by
stripping factors of two, taking an odd shortcut and stripping factors of two
again. The bound proved in the appendices therefore gives

$$
\rho=0\quad\Longleftrightarrow\quad\text{no positive orbit escapes}.
\tag{24}
$$

In the implication to the right, even one escape would give a component of
positive density. Likewise equality $\rho=1-d(B_1)$ would exclude every
additional plus cycle.

**Visitors.** For each fixed positive integer $z$, the set
$V_z=\{x:T^i x=z\text{ for some }i\ge0\}$ has a natural density. In Section
7.2 enlarge the fixed $A$ to a power of two greater than $2z$ if necessary.
The proof applies with $l=j-1-\log A$ in the tightness estimate, and the
suffix bound still holds since $A\ge2^{24}$. Before the chosen record every
site is above $A$, except that starts at most $A$ can be ignored. Hence
$x\in V_z$ exactly when the record label lies in $V_z$. This proves existence
by (23) without requiring two-way invariance of the visitor set. Appendices A
and B prove $d(V_z)>2^{-2920000000}/z$ for odd units. In particular
$V_1=B_1$ and

$$
\rho\le1-d(B_1)<1-2^{-2920000000}.
$$

Joining an escaping path after its minimum need not entail visiting that
minimum. Every visitor to a fixed escaping site escapes with
minimum bounded by that site. A sum charging one path per component cannot
simply be reused over all starts. The single charge at a visited odd unit
would occur once per visitor, and even their reciprocal sum diverges by the
density bound below.

For the next estimate we use the consequence of Section 10 that
$h_y\le2^{52}$. By (21), $\gamma\ln2>1/8$ and $y>A/2$, we have
$\pi(y)\le 2^{56}/y$. This bound is for limiting mass.

A different estimate uses any floor $F\ge A$ through which all positive
starts are certified bounded. On an escape $y=y_x>F$ and $D_i(y)\le0$
forever, as there is no entrance. For $j\ge J=\lfloor\log F\rfloor$ let
$N_j(F)$ count integers $F<y\in[2^j,2^{j+1})$ with $D_i(y)\le0$ for
$1\le i\le j$. One can remove any further certified bounded sites. By the
limiting mass bound, parity coding on a full $j$-bit block and (13), for
every $K\ge J$

$$
\rho\le 2^{56}\left(\sum_{j=J}^{K-1}2^{-j}N_j(F)+64\,2^{-K/20}\right)
\le 2^{63}F^{-1/20}.                                       \tag{25}
$$

For the second bound use the geometric series with ratio $2^{-1/20}<63/64$ on
the entire range including the replaced tail, and
$2^{-J/20}\le2^{1/20}F^{-1/20}$. The plain power estimate becomes useful only
above $2^{1260}$. At $F=2^{30}-1$ even the refinement below exceeds one. No
extension of a verified floor to infinity is assumed.

### 7.4. An extra logarithmic factor from the full prefix test

There is a sharper version of (25). Put

$$
B(j)=\min(1,4096\,j^{-3/2}).
$$

For $j\ge24$, $2^{-j}N_j(F)\le B(j)2^{-j/20}$. Consequently the tail term in
parentheses in (25) can be multiplied by $B(K)$, and the final upper bound by
$B(J)$.

To prove it, relax the survival requirement to $J_i\ge p_*i$ for every
$1\le i\le j$, with $p_*=94/149$. Give the bits independent success
probability $p_*$. Then $S_i=J_i-p_*i$ has centered increments bounded by one
in modulus and variance $v=p_*(1-p_*)>1/5$. On a word with $S_j=u\ge0$, the
ratio of fair probability to this tilted probability is

$$
\left( \frac{1+\lambda}{2}\lambda^{-p_*}\right)^j\lambda^{-u}
\le 2^{-j/20}\lambda^{-u},\qquad \lambda=94/55.
$$

We use two elementary bounds for $m$ such steps. First, for either sign of
the centered increments, the probability of staying at least $-a$ through $m$
steps, $a\ge0$, is at most $6(a+1)/\sqrt m$. This is trivial for $m\le16$.
Otherwise stop the walk upon first going below $-a$ or reaching
$L=\sqrt m/2$, and cap the stopping time at $m$. Its final position $X$ has
mean zero and second moment $v$ times the expected capped time by expanding
one increment at a time, since the decision to take it uses the past only. As
$-a-1\le X\le L+1$, averaging $(X+a+1)(L+1-X)\ge0$ gives
$\mathbb E X^2\le(a+1)(L+1)$. The probability of an upper exit is at most
$(a+1)/L$ by the mean. The probability of no exit is at most
$(a+1)(L+1)/(vm)$. Adding gives the bound.

Second, a specified endpoint has probability at most $2/\sqrt m$. Fourier
inversion of the binomial polynomial bounds an atom by the integral over
$[-1/2,1/2]$ of
$(1-4v\sin^2(\pi t))^{m/2}\le\exp(-8vmt^2)$, giving the assertion by Gaussian
integration.

Take the first and last $m=\lfloor j/3\rfloor$ steps separately. The first
must stay nonnegative. For a given endpoint $u$, the reversed last increments
must have all partial sums at most $u$, since all earlier positions were
nonnegative. Given both end blocks the middle must hit an exact endpoint.
Independence and the two bounds show that the tilted probability of survival
with this endpoint is at most
$72(u+1)m^{-3/2}\le576(u+1)j^{-3/2}$.
Possible nonnegative $u$ are spaced by one. If the first fractional part is
$\xi\in[0,1)$, then

$$
\sum_{i\ge0}(i+1+\xi)\lambda^{-i-\xi}
=\frac{\lambda^{-\xi}(1+(1-\lambda^{-1})\xi)}{(1-\lambda^{-1})^2}
\le (94/39)^2<6
$$

by $\ln\lambda\ge 1-\lambda^{-1}$. This proves the claimed improvement, also
using (13) when it is stronger.

### 7.5. Escape density and minima for deterministic sparse edits

Let $\widetilde T$ be any map of positive integers to positive integers
agreeing with the shortcut $T$ off a fixed set $S$ with

$$
\#(S\cap[1,Y])\le C Y^\nu,\qquad 0\le\nu<1 .
$$

Every set invariant in both directions for $\widetilde T$ has natural and
logarithmic density, including its escape set. Its orbit minima are tight
under uniform sampling through $X$. For every $f(x)\to\infty$ the set with
minimum above $f(x)$ has natural and logarithmic density zero. Indeed first
bound the minimum by a fixed large cutoff outside a uniformly small fraction,
then discard the finitely many starts for which $f$ is below this cutoff.
Apply partial summation. This also holds relatively inside any
positive-density component or escape set. The native map corresponds to
$S=\varnothing$. All estimates of prefixes in this proof concern the
**native** path ending at or before the first edited departure.

Stop at $[1,A]\cup S$, using the same maximum and endpoint convention as in
Section 7.2, still allowing no stop. The record exists by (22). Denote its
label by $w$. The edited path visits $w$ because no earlier departure is
edited. To show tightness put $Y=2^j$, $l=\lfloor a j\rfloor$ with
$0<a<(1-\nu)/(1+\nu)$. From $w\in[Y,2Y)$ the next $l$ native steps stay above
$A$ for large $j$. Either $D_l(w)\le0$, accounting for at most $Y2^{-l/20}$
choices by (13), or a native site from date zero through $l$ belongs to $S$.
Such a site is at most $2^{l+1}Y$. Each site has at most two native
predecessors. Thus the second case accounts for at most
$2^{l+1}C(2^{l+1}Y)^\nu$ labels. Multiplying by $2^{157}/Y$ from (17) gives a
summable bound on probabilities over these octaves. This proves tightness,
and also bounds the edited minimum by a tight variable.

For finite $S$ the proof of (23) applies to this stop. Indeed the lower bound
$2^{\beta i}(w-C_0)$ for the height $i$ dates before a record eventually
exceeds every stopping site. Thus excluding earlier stops is a fixed suffix
test for each label. The future test is deterministic from that label. For
infinite $S$ compare with stopping only on $[1,A]\cup(S\cap[1,K])$. For each
fixed bound $B$ on the **original** label, look from every $w\le B$ for the
first native hit of $[1,A]\cup S$ including date zero. The finitely many hits
which exist have a finite maximum height. For $K$ above it, all starts with
original label at most $B$ have exactly the same stop, record and label in
both constructions, including paths without a stop. This comparison keeps
$\widetilde T$ unchanged, varying only the native prefix used for sampling.
Consequently label probabilities, even for arbitrary sets of labels, converge
by approximation with a uniform error tending to zero as $B\to\infty$. Indeed
the upper and lower limits differ by at most twice the tight tail bound. For
invariant membership just test the label under the full edited law. Partial
summation gives the logarithmic statement.

Suppose that the orbit of a positive odd unit $z$ under $\widetilde T$
is strictly increasing and contains every changed site. A native visitor to
$z$ follows its original trajectory until the first change or until reaching
$z$. Both cases put it on that increasing orbit. The visitor bound therefore
gives the claimed strict lower bound for the escape density.

Take $Q=2^s q$ as in Section 2 of the proof of L16203, with $s\ge0$
integral and $q$ a positive odd multiple of three. For the growing ray
starting from a positive odd unit $z>3$ in
the class $-1\bmod 2^{s+1}$ and choosing between $(3x+1)/2$ and $(3x+1)/2+Q$
to restore this class, with changes only along that ray, every native visitor
to $z$ escapes in the edited map. It reaches either an earlier edit on the
ray or $z$ itself. Thus the edited escape density exceeds
$2^{-2920000000}/z$, while for every $f(x)\to\infty$ its escaping starts with
minimum above $f(x)$ have relative density zero. This is an unconditional
example for a different law. The same existence and tightness argument covers
the 217 switch, the trap and the signed determinant pairs, since finite
unions of the growing rays and finite bands have $O(1+\log Y)$ sites through
$Y$. The two switch laws have nested escape sets since only 217 changes, from
a bounded to an escaping future. The same inclusion holds for the band pairs
by their prescribed futures. These inclusions alone give no strict gap
between their densities. The argument makes no density claim for branching,
different lattices or offsets changed throughout a positive proportion of
sites.

## 10. A bound on the limiting record mass

Here $C_0$ is the record offset bound. In this section use the gap notation
$Y_j,H_j$ and the comparison (11) of Appendix A. Fix $y$. Read record words
in reverse. At each gap endpoint $i$ they satisfy $H_i>\theta i/(1-\beta)$
and $Y_i\le C_0$ by (12) of Section 6. A compatible gap prefix of length $p$
has $v=2^{H_p}(y-Y_p)/3^p$ integral and weight $w=3^p2^{-H_p}$. Denote the
sum of weights obeying these constraints through $p$ gaps by $D(p)$. For
$M(p,d)$ impose the constraints only for the first $p$ gaps and integrality
through $p+d$. Thus

$$
M(p,d)=\sum w R_d(v),\qquad R_d(v)=3^d\Pr(Y_d\equiv v\bmod 3^d)
$$

with the sum over admissible prefixes. Integrality at the end forces
integrality of intermediate inverse moves by reducing the expanded equation.

Use $p_0=2^{32}$, $p_{i+1}=p_i+\lceil p_i/65536\rceil$,
$q_i=\lceil p_i/32768\rceil$ and $x_i=p_i/p_0$. Then
$q_i\le d\le p_{i+1}-p_i+q_{i+1}$ implies $d<.00005p_i$. For $p=p_i$ and
fixed $H=H_p\le8p$, in each residue class of $v\bmod3^d$ there are at most
$1+C_0\,2^H/3^{p+d}$ prefixes, since $2^H Y_p$ are distinct integers in
$[0,C_0 2^H]$ spaced by $3^{p+d}$. Also $H>\theta(p+d)$. Hence the weighted
sum against any nonnegative residue function is at most $2^{50}x_i$ times its
uniform mean, using $8p(C_0+1)<2^{50}x_i$. For $H>8p$ even charging the
maximum suffix weight $3^d$ costs at most $3^d 9^p(3/2)^{-8p}<2^{-p}$ by the
moment $\mathbb E(3/2)^{H_p}=3^p$.

Apply (11) of Appendix A with constant test, taking the $L^1$ bound also on
its square integrable part. The projection is $R_{q_i}$. We get

$$
|M(p_i,d)-M(p_i,q_i)|\le
2^{50}x_i\big(.0014(4x_i)^{-4}+1.12\cdot10^{-9}x_i^{-2.5}\big)+2^{1-p_i}.
$$

The sum over $i$ is below $2^{49}$ by $x_i\ge(1+1/65536)^i$ and geometric
sums bounded by 23000 and 50000 respectively. The initial mass $M(p_0,q_0)$
is at most $2^{50}+1$ by the same spacing and unit mean. Taking the largest
$d$ at each step and imposing the additional prefix constraints only reduces
the weight. Thus $D(j)\le 2^{51}$ for every $j\ge p_0+q_0$ by covering all
intermediate dates.

For a fixed odd count $j$ sum $L_y(t,j)$ over $t$. Any trailing zeros of the
reversed word cost the sum of weights $\sum_{s\ge0}2^{-s}=2$. Thus the sum is
at most $2D(j)$, with $D(0)=1$. Earlier fixed $j$ have finite sums since
$D(j)\le3^j$. Through row $t=T$ only $j\le T$ occur. Divide by $T+1$ and let
$T\to\infty$, using (18) to get $h_y\le2^{52}$. This proves the limiting
bound used in (25).

## Appendix A. Positive component mass by overlapping inverse counts

Sections A.1 to A.5 use the
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
binary cancellation proof and initial guard computation. The schedule
starting in A.6 is different. In particular the lookahead is longer than the
distance to the next comparison. Only mass, with no prescribed final date, is
needed for the new application. In the appendix $t$ denotes an odd inverse
target. The words are read from that target backwards.

### A.1. Gaps, words and residues

Set $\theta=\log_2 3\in(1.584,1.585)$ and $\nu=2-\theta$.
In independent fair bits let $H_j$ be the position of the
$j$-th one, starting at position one. Put $H_0=0$ and

$$
g_j=H_j-H_{j-1},\qquad
Y_j=\sum_{i=1}^j3^{i-1}2^{-H_i}.
$$

The gaps are independent with $\Pr(g_j=k)=2^{-k}$ for $k\ge1$.
Successive substitutions $v\mapsto(2^{g_i}v-1)/3$ from $t$
give $2^{H_j}(t-Y_j)/3^j$ after $j$ gaps. We use both the real
offset $Y_j$ and its residues, inverting two modulo powers of three.

For a bit word of length $L$ and count $c$ of ones write
$y=Y_c$ for its offset and $\lambda=3^c2^{-L}$. Appending a
word of offset $y'$ gives $y+\lambda y'$. At fixed $L,c$ the
integer $2^Ly$ recovers the word. Its parity gives the last
bit. Subtract $3^{c-1}$ and decrement $c$ if the bit is one,
then halve and repeat. Also $0\le Y_j\le(3/2)^j-1$, by
$H_i\ge i$.

On $L$ fair bits $\mathbb E y=L/4$, and

$$
\Pr(y>x)\le 4/(x+2)\qquad(x\ge0).              \tag{1}
$$

Indeed the first bit gives $y'/2$ or $(1+3y')/2$ for the
remaining offset $y'$. This proves the mean by induction.
For $x>2$ the induction for the tail uses
$1/(x+1)+6/(2x+5)\le4/(x+2)$. The bound passes to the
increasing limit $Y_\infty$ and applies also at every $Y_j$.
For the count $c$ the upper and lower tails at distance $a\ge0$
from $L/2$ are each at most $\exp(-2a^2/L)$, by the centered
moment $\cosh(u/2)^L\le\exp(Lu^2/8)$ at $|u|=4a/L$.
Here $\ln\cosh v\le v^2/2$ since its second derivative
is at most one.

We will use

$$
\frac{1}{\sqrt{\pi(m+1/2)}}\le4^{-m}\binom{2m}m
\le\frac{1}{\sqrt{\pi m}}\qquad(m\ge1).               \tag{2}
$$

Let $I_k$ be the integral of $\sin^k v$ on $[0,\pi/2]$.
By integration by parts
$I_k=(k-1)I_{k-2}/k$ for $k\ge2$, so with $C=4^{-m}\binom{2m}m$
the inequality $I_{2m+1}\le I_{2m}\le I_{2m-1}$ reads
$1/((2m+1)C)\le\pi C/2\le1/(2mC)$.

All decimal bounds below can be checked by rational arithmetic.
Reduce logarithms by powers of two to $1\le x\le2$ and put
$w=(x-1)/(x+1)$. Sum $2w^{2j+1}/(2j+1)$ for $0\le j<40$
with remainder at most $2w^{81}/(81(1-w^2))$. For exponentials
use reciprocals and repeated squaring to reduce to $[0,1]$,
where degree 40 leaves remainder at most $3/41!$. Square roots
may be enclosed by squaring endpoints on the grid $10^{-24}$.
The bounds $3.14159<\pi<3.14160$ follow by the alternating
series through degree 11 in $16\arctan(1/5)-4\arctan(1/239)$,
which equals $\pi$ by the tangent addition formula.

### A.2. Cancellation with a test of the total

Write $\mathrm e(x)=\exp(2\pi i x)$ and
$\chi_{s,A}(y)=\mathrm e((Ay\bmod3^s)/3^s)$. On residues
modulo $D$ take the Fourier coefficient of $F$ at $a$ to
be the uniform mean of $F(x)\mathrm e(ax/D)$. For a mass
function use its density $D$ times that function. The sum
of squared moduli of the coefficients is the uniform mean of
$|F|^2$ by expanding and summing the geometric series in $a$.
Likewise for a polynomial on the unit circle the mean squared
modulus is the sum of squared coefficients, by integration
of the cross terms.

Put

$$
K(v)=
\begin{cases}
0& v\le50,\\
.013(v-50)&50<v\le240,\\
2.47+3.12\ln(v/240)+.23\ln^2(v/240)&v>240 .
\end{cases}
$$

For $s\ge1$, $3\nmid A$ and every complex $f$ with $|f|\le1$,
we claim

$$
|\mathbb E f(H_s)\chi_{s,A}(Y_s)|\le e^{-K(s)}.       \tag{3}
$$

This holds also with $H_d,Y_d$ in place of $H_s,Y_s$ for
$d\ge s$. Indeed $Y_d\equiv Y_s\bmod3^s$ and we can average
$f$ over the independent remaining gaps.

If (3) fails, take the largest quotient of its left side by
its right side through a failing level, over all numerators
and tests. This maximum $M>1$ exists by aligning the phases
separately at each total. Fix a maximizing choice. Then $s>50$.
Take $|A|<3^s/2$ and write $A=2^{m-1}a$ with $a$ odd, so
$m<1.585s$.

Read $N=m-1+p$ bits for an integer $p\ge1$. At count $c<s$
the continuation has numerator $2^{-N}A$ modulo $3^{s-c}$
and test $f(N+\cdot)$ on the remaining $s-c$ gaps. Thus after
normalization by $Me^{-K(s)}$ the contribution is the mean
of $\chi_{s,A}(y)$ times a function of $c$ alone, bounded by

$$
U(c)=e^{K(s)-K(s-c)}\le e^{.013c}.
$$

This includes $c=0$ by maximality. Here $K$ has slopes at
most $.013$ and is concave on $[50,\infty)$ by differentiation.
Set the function to zero for $c\ge s$, charging this event
separately. Its normalized cost is at most
$e^{K(s)}\Pr(c\ge s)$. For $N\le\gamma m$ and
$1.585\gamma<2$ the tail bound in Section A.1 gives at most

$$
\exp\left(-.65+s\left(.013-
\frac{2(1-1.585\gamma/2)^2}{1.585\gamma}\right)\right).
\tag{4}
$$

Indeed $(s-N/2)^2/N$ decreases up to $N=2s$.

With $V=2^Ny$ and $B$ an inverse of $3^s$ modulo $2^p$,
the exact phase splits as

$$
\chi_{s,A}(y)=
\mathrm e\left(\frac{A}{3^s}y\right)
\mathrm e\left(\frac{-aBV}{2^p}\right).                \tag{5}
$$

The first factor uses the real value of $y$. To check (5)
combine the two fractions and use that $(1-3^sB)/2^p$ is
an integer representing $2^{-p}$ modulo $3^s$.

For $m=1$ use $N=2$. The two words of count one have a phase
difference of $(A/3^s+k)/4$ turns with $k$ odd, by (5).
The distance to an integer is at least $1/8$. The normalized
bound is therefore at most
$e^{.026}(1+\cos(\pi/8))/2<.99$, with no discard.

For $2\le m<300$ use $N=m$. By (4) with $\gamma=1$ and
$s\ge51$ the discard costs less than $.065$. The second
factor in (5) is the sign given by the last bit. To
bound the cost at fixed count absorb $e^{.013c}$ into the
law of the bits. The normalizer is at most $e^{.006522m}$
since $\ln\cosh(.0065)\le .0065^2/2$. The bits now have
success probability $v=e^{.013}/(1+e^{.013})<.50325$,
and the expectation of $\sqrt\lambda$ per bit is
$(1-v+v\sqrt3)/\sqrt2<.968$.

Through $m=84$ pair the endings $10$ and $01$. At prefix
slope $\lambda$ the real offsets differ by $\lambda/4$.
The mean of the two phases has modulus at most
$\min(1,\pi\lambda/8)\le\sqrt{\pi\lambda/8}$ by the opposite
signs. The equal-bit cases have probability below $.500022$.
Since $2v(1-v)\sqrt{\pi/8}<.314$, the result before
discards is at most

$$
e^{.006522m}(.500022+.314(.968)^{m-2})<.904 .
$$

The expression is convex and its endpoint values are below
$.825$ and $.903$.

For the remaining short cuts use an even suffix length $h$.
At each suffix count pair as many endings of opposite sign
as possible. At count $j$ the unpaired number is
$|\binom{h-1}j-\binom{h-1}{j-1}|$, symmetric about $h/2$.
Summing by telescoping gives $\binom h{h/2}$. The tilted
unpaired mass is at most its fair mass times $\cosh(.013h/2)$,
by pairing symmetric counts and using the centered normalizer
$\cosh(.0065)^h\ge1$.

For paired suffix offsets $y,y'$ the mean phase has modulus
at most $\sqrt{(\pi/2)\lambda|y-y'|}$ with $\lambda$ the
preceding slope. With each pair weighted by the combined
probability of its two equally likely words, the sum of
$|y-y'|$ is at most twice the tilted suffix mean. By the
first-bit recursion that mean is
$(v/2)\sum_{i=0}^{h-1}(.5+v)^i\le h e^{.004h}/\pi$.
Cauchy-Schwarz thus gives the following bound before discards,
with endpoint checks again sufficient by convexity.

$$
e^{.006522m}\left(2^{-h}\binom h{h/2}\cosh(.013h/2)
+\sqrt h\, e^{.002h}(.968)^{m-h}\right)
$$

| $m$ | $h$ | bound at left | bound at right |
|---:|---:|---:|---:|
| 85–145 | 6 | .876 | .876 |
| 146–220 | 16 | .669 | .854 |
| 221–299 | 44 | .650 | .900 |

Each bound plus the discard is below one. This rules out a
maximizer with $m<300$.

### A.3. A longer binary cut

For $m\ge300$ choose

$$
p=\begin{cases}14&m<3000,\\
\lceil\log_2 m\rceil+3&m\ge3000,\end{cases}\qquad
k=\lceil\min(.7m,.1m+300)\rceil,\qquad L=N-k .
$$

Thus $p\le L<2^{p-2}$, $L\ge90$, and $N\le1.045m$.
The discard (4) costs less than $.008$ using $s\ge300/1.585$.

We first bound the weight $U$ near the mean count. Set

$$
X_*=\max(m/1.585,50+N/2),\quad Y_*=X_*-N/2,\quad
R=e^{K(X_*)-K(Y_*)},\qquad u=\frac{K(Y_*)}{Y_*-50}
$$

with $u=.013$ at $Y_*=50$. Then

$$
U(c)\le R e^{u(c-N/2)_+},\qquad Nu^2<.66.           \tag{6}
$$

If $s<X_*$ then $Y_*=50$ and $K(s)\le\ln R$. Otherwise
concavity bounds the increment of length $N/2$ ending at
$s$ by $\ln R$. Any further increment to the left, ending
at $s-N/2\ge Y_*$, has average slope at most $u$. This
follows by extending to 50 and using concavity, with the
constant part below 50 only decreasing the average.

For $Y_*\le400$ use $u\sqrt{Y_*}\le.013\sqrt{400}=.26$.
For $y\ge400$ the difference
$.26(\sqrt y-50/\sqrt y)-K(y)$ at 400 exceeds $.42$ and
its derivative in $\ln y$ there exceeds $-.44$. Its second
derivative is $.065(\sqrt y-50/\sqrt y)-.46>.67$. Thus the
difference stays positive since $.42>.44^2/(2\cdot.67)$.
Now $N/Y_*\le1.045/(1/1.585-1.045/2)<9.64$ proves (6).

In (5) replace the first factor by its value on the first
$k$ bits. For prefix count $b$ and remaining offset $y'$
the absolute change is at most
$\sqrt{8\cdot3^b2^{-k}y'}$ by $\min(2,\pi x)\le\sqrt{8x}$
for $x\ge0$. After dividing by $R$ the cost is at most

$$
2\sqrt L\left((.966)^k+(.968)^k e^{u^2 L/4}\right)
\le4.5\sqrt L\, (.968)^k .            \tag{7}
$$

Indeed use $e^{uz_+}\le1+e^{uz}$. With the centered exponential
the prefix half moment per bit is
$(e^{-u/2}+\sqrt3 e^{u/2})/(2\sqrt2)<.968$ for
$0\le u\le.013$, and below $.966$ at zero. For the other
$L$ bits use Cauchy-Schwarz with $\mathbb E y'=L/4$ and the
centered count moment at $2u$.

It remains to bound the second factor at each remaining
count $j=c-b$. Put $x=-3^{-c}V\bmod2^p$. Its first $p$
parities under the map

$$
x\longmapsto
\begin{cases}x/2&x\text{ even},\\
(3x+1)/2&x\text{ odd}\end{cases}
$$

are the last $p$ bits in reverse order. Indeed the last bit
is the parity of $V$, and either branch removes that bit from
$-3^{-c}V$, lowering the precision by one. These parities
$\epsilon_1,\ldots,\epsilon_p$ identify $x$ bijectively.
At each step the prescribed branch is invertible from its
image modulo the next lower power of two, since three is odd.
Thus $x$ is uniform and independent of the preceding bits.
At fixed prefix the coefficient of the continuation at $b+j$,
apart from the fixed first factor of (5), is

$$
D_{b,j}=\mathbb E_x\left[
\mathrm e\left(\frac{a3^{b+j-s}x}{2^p}\right)
[z^j]\left(\frac{1+z}2\right)^{L-p}
\prod_{i=1}^p z^{\epsilon_i}\right],        \tag{8}
$$

using modular powers in the numerator. Here the count of
the middle $L-p$ bits has generating function
$((1+z)/2)^{L-p}$ independently of $x$. At a fixed prefix,
sum $D_{b,j}$ times the normalized continuation at $b+j$
over $j$. By (6) the absolute value of this sum is at most
$R\sum_j e^{u(b+j-N/2)_+}|D_{b,j}|$.

Expand each parity factor as
$(1+z)/2+(2\epsilon_i-1)(z-1)/2$. Translation by $2^{p-1}$
fixes the first $p-1$ parities and toggles the last since
each branch has odd numerator slope. At an odd frequency
only products containing the last sign survive. Write $F_r$
for the sum of the products of $r$ signs containing this
sign, and

$$
B_r(j)=[z^j]\left(\frac{1+z}2\right)^{L-r}
\left(\frac{z-1}2\right)^r .
$$

The contribution of order $r$ in (8) is $B_r(j)$ times the
Fourier coefficient of $F_r$ at the displayed frequency.
Independence of the parities gives
$\mathbb E F_r^2=\binom{p-1}{r-1}$. The frequencies at
$0\le j\le L$ are distinct because three has order $2^{p-2}$
modulo $2^p$. Indeed $v_2(3^{2^h}-1)=h+2$ for $h\ge1$ by
successive squaring from $h=1$. No two frequencies are
negatives since powers of three are 1 or 3 modulo eight.
The coefficients of the real $F_r$ at opposite frequencies
have equal absolute value. Parseval therefore bounds the sum
of squared moduli over these $j$ by half the squared norm.
Cauchy-Schwarz gives, for $w(j)\ge0$,

$$
\sum_{j=0}^L w(j)|D_{b,j}|
\le\sum_{r=1}^p\left(\frac12\binom{p-1}{r-1}
\sum_{j=0}^L B_r(j)^2w(j)^2\right)^{1/2}. \tag{9}
$$

Write $C_r=\sum_j B_r(j)^2$. By Parseval on the circle
this is the average of $\sin^{2r}v\cos^{2L-2r}v$ on
$[0,\pi]$. Integration by parts gives

$$
C_0=4^{-L}\binom{2L}L,\qquad
\frac{C_{r+1}}{C_r}=\frac{2r+1}{2L-2r-1}.
$$

Thus at $w=1$ the first term in (9) is
$\sqrt{C_0/(2(2L-1))}$, and successive squared ratios are
bounded by $3(p-1)/(2L-2p+1)$ since
$(p-r)(2r+1)/r\le3(p-1)$.

Use $w(j)=\exp(u(b+j-N/2)_+)$ and average over the prefix.
By Cauchy-Schwarz in $b$ the multiplier on each term of (9)
relative to unit weight is at most

$$
\left(\mathbb E e^{2u Z_+}\right)^{1/2},\qquad
Z=b+j-N/2,\qquad \Pr(j=i)=B_r(i)^2/C_r ,
$$

where $j$ is independent of the binomial $b$.
For the moment of $j-L/2$ at $2u$ use Parseval at radius $e^u$.
After centering, this gives the integral of

$$
(\sin^2 v+w_0)^r(\cos^2 v+w_0)^{L-r},
\qquad w_0=\sinh^2(u/2)
$$

divided by the integral at $w_0=0$. In the expansion choose
$i,h$ factors $w_0$ from the two powers. The ratio of the
remaining integral to the denominator is

$$
\frac{(L)_{i+h}}{(r-1/2)_i(L-r-1/2)_h}
$$

in falling factorials. Indeed reducing the sine exponent
by two multiplies the integral by $L/(r-1/2)$ by integration
by parts, and the cosine reduction is symmetric.
Including both binomial factors bounds this ratio by
$(2L)^{i+h}/(i!h!)$ since $t/(t-1/2)\le2$ for integers
$t\ge1$. Summation gives $e^{4Lw_0}$ as an upper bound.
Hence

$$
\mathbb E e^{2u Z}\le e^{ku^2/2+4Lw_0}
\le e^{1.001Nu^2},\qquad
\mathbb E e^{2u Z_+}\le 1+e^{1.001\cdot.66}<1.72^2 ,
$$

using $4\sinh^2(u/2)\le1.001u^2$ for $0\le u\le.013$.

Combining (2), (6), (7) and (9), the cost before discards
is at most

$$
R\left(4.5\sqrt L\, (.968)^k+
\frac{.66 L^{-3/4}}{1-\sqrt{3(p-1)/(2L-2p+1)}}\right).   \tag{10}
$$

Here we summed the geometric bound on (9), using
$1.72/(2\pi^{1/4}\sqrt{1-1/(2L)})<.66$. The square root
in the denominator is below one by the choices of $p,k$.

For $300\le m<3000$ the following finite bounds use $p=14$
throughout. The functions $k,L,X_*,Y_*$ are nondecreasing.
For each $a=300,330,\ldots,2970$ put $b=a+30$ and use
subscripts for evaluation at the indicated endpoint with
$N=m+13$. The entry bounds (10) on $[a,b)$ by taking the
maximum, over the indicated $a$, of the upper estimates

$$
e^{K(X_{*,b})-K(Y_{*,a})}
\left(4.5\sqrt{L_b}\, (.968)^{k_a}
+\frac{.66 L_a^{-3/4}}{1-\sqrt{39/(2L_a-27)}}\right).
$$

| range of $a$ | maximizing $a$ | upper bound |
|---:|---:|---:|
| 300–570 | 300 | .835 |
| 600–1170 | 1170 | .915 |
| 1200–1770 | 1530 | .961 |
| 1800–2370 | 1800 | .938 |
| 2400–2970 | 2400 | .844 |

For $m\ge3000$ we have $N\le1.005m$, $p\le.0055m$,
$L\ge.8m$ and $k\ge .1m+300$. Indeed
$(\log_2 m+3)/m$ decreases from a value below $.005$,
$p\le\log_2 m+4$ and $N\ge m+1$ while $k<.2m+1$.
In $R$ increase $N$ to $1.005m$. This only increases the
increment since $X_*$ stays at $m/1.585$ and $Y_*$ decreases
to $X_*-.5025m>240$.
The value at 3000 is below 364 and the logarithmic derivative
is $.46\ln(X_*/Y_*)<.74$. Thus
$R\le364(m/3000)^{.74}$. Multiplying the parentheses in
(10) by $m^{3/4}$ gives at most

$$
4.5\sqrt{1.005}\, m^{1.25}(.968)^{.1m+300}
+\frac{.66(.8)^{-.75}}{1-\sqrt{.0165/1.589}}<.89 ,
$$

since the first term decreases from its value at 3000.
Thus (10) is at most $.89\cdot364/3000^{3/4}<.80$ in
this range. In every case (10) plus $.008$ is below one. This
contradicts the normalized maximum and proves (3).

### A.4. Comparison across ternary precisions

For $30000\le q\le d$, $x=q/30000$ and $|f|\le1$ let

$$
R_a^f(v)=3^a\mathbb E\left[f(H_d)
{\bf1}_{Y_d\equiv v\bmod3^a}\right]
\qquad(q\le a\le d).
$$

View these as functions modulo $3^d$ with uniform probability.
We claim a decomposition

$$
R_d^f-R_q^f=g+h,\qquad
\|g\|_2\le .0014x^{-4.1},\qquad
\|h\|_1\le1.12\cdot10^{-9}x^{-2.5}.                            \tag{11}
$$

Starting at $a=q$ take successive endpoints
$b=\min(d,\lfloor1.03a\rfloor)$ until reaching $d$. For the
difference from $a$ to $b$ impose the same selection at both
endpoints. Read $l=\lceil\theta b\rceil-1$ fair bits and keep

$$
|j-l/2|\le\sqrt{2b\ln b},\qquad y\le b^{5/2},
$$

where $j,y$ are the count and offset. By Section A.1 the discarded
probability is at most $2b^{-4/\theta}+4b^{-5/2}\le6b^{-5/2}$.
Its difference costs at most twice this in $L^1$.

On the kept words

$$
a-j\ge a-.7925(1.03a)-\sqrt{2(1.03a)\ln(1.03a)}
\ge4700(a/30000),
$$

by evaluation at 30000 and monotonicity after dividing by $a$.
The retained difference has only characters of exact orders
$3^u$ with $a<u\le b$, because the lower function is the
projection of the upper one. At each such character the
continuation from a fixed $j$ has conductor $3^{u-j}$ and
test $f(l+\cdot)$ on $d-j$ gaps. It depends on the prefix
only through $j$, and by (3) its modulus is at most
$1.03\cdot10^{-6}(a/30000)^{-4.48}$. Indeed
$e^{-K(4700)}<1.03\cdot10^{-6}$ and $vK'(v)>4.48$ for
$v\ge4700$.

Let $\gamma_j(v)$ be the probability of a kept prefix of
count $j$ with offset congruent to $v$ modulo $3^b$.
At fixed $j,v$ the distinct offsets differ by multiples
of $\Delta=3^b2^{-l}\in[1,2]$ by recovery of the word.
Each offset $y$ thus has at most $y/\Delta$ smaller ones.
Counting both orders of each unequal pair at its larger
offset, and counting the diagonal once, gives

$$
\begin{aligned}
3^b\sum_{j,v}\gamma_j(v)^2
&\le\mathbb E[(\Delta+2y){\bf1}_{\rm kept}]\\
&\le2+8\ln(1+b^{5/2}/2)\le22\ln b ,
\end{aligned}
$$

using (1). There are at most $2.84\sqrt{b\ln b}$ kept counts.
A Fourier coefficient of the retained difference in this
range of orders is the sum over $j$ of the Fourier transform
of $\gamma_j$ times its continuation. By Cauchy-Schwarz
over $j$ and Parseval on residues, its contribution summed
in squares over the range is at most

$$
366000(1.03\cdot10^{-6})^2(a/30000)^{-8.31}.
$$

Here $2.84\cdot22\sqrt b(\ln b)^{3/2}$ is below 366000
at $b=30900$ and its logarithmic derivative is below $.65$
thereafter.

The retained differences are orthogonal since their orders
are disjoint. Take their sum for $g$ and the discarded
differences for $h$. Each nonfinal ratio is at least $1.029$,
so the constants for $\|g\|_2$ and $\|h\|_1$ are bounded by

$$
1.03\cdot10^{-6}\sqrt{\frac{366000}{1-1.029^{-8.31}}}
<.0014,\qquad
\frac{12(30000)^{-5/2}}{1-1.029^{-5/2}}<1.12\cdot10^{-9}.
$$

The first sum gives $x^{-4.155}\le x^{-4.1}$, proving (11).

### A.5. Selecting prefixes

We first establish the finite lower bound

$$
3^8\Pr(Y_8\equiv6275\bmod3^8,\ Y_\infty\le3/4)
>.764.                              \tag{12}
$$

Here is an integer recurrence for the calculation. With
integer $b>0$ put $U(t,a,b)=0$ for $a\le0$. For $a>0$ use

$$
\begin{aligned}
U(0,a,b)&=\max\left(0,\left\lfloor4096
\frac{a-2b}{a+2b}\right\rfloor\right),\\
U(t,a,b)&=U(t-1,2a,b)+U(t-1,2a-b,3b)\qquad(t>0).
\end{aligned}
$$

Dividing by $2^{12+t}$ gives a lower bound for
$\Pr(Y_\infty\le a/b)$, first by (1), then by conditioning
on the first bit.

Let $V(r,v,a,b,L)=0$ if $a\le0$ or if $r>0$ and $3\mid v$.
Otherwise set

$$
\begin{aligned}
V(0,v,a,b,L)&=2^L U(8,a,b),\\
V(r,v,a,b,L)&=3\sum_g
V\left(r-1,\frac{2^gv-1}{3}\bmod3^{r-1},
2^ga-b,3b,L-g\right)\qquad(r>0),
\end{aligned}
$$

where $g=3-(v\bmod3),\,5-(v\bmod3),\ldots$ up to $L$.
These are exactly the positive gaps at most $L$ for which
$2^gv\equiv1\bmod3$. Removing the first gap sends the
remaining threshold to $(2^ga-b)/(3b)$ and the residue to
the one displayed. Thus $2^{-20-L}V$ bounds from below
$3^r$ times the probability of the prescribed residue and
real upper bound with $H_r\le L$. The factor $2^{-g}$ is
absorbed by reducing $L$. At $(8,6275,3,4,28)$ the nonzero
contributions by first gap, including the leading factor three,
are as follows.

| $g$ | contribution |
|---:|---:|
| 1 | 45360631254060 |
| 3 | 152719942138992 |
| 7 | 16660656762687 |
| 9 | 330014494620 |
| 15 | 27508016016 |

Adding gives

$$
V(8,6275,3,4,28)=215098752666375>.764\cdot2^{48},
$$

which proves (12).

### A.6. Moving the cut inside the preceding lookahead

Set

$$
p_0=207000,\quad b_i=\lceil p_i/24\rceil,\quad p_{i+1}=p_i+b_i,
\quad q_i=\lceil p_i/6\rceil,\quad x_i=p_i/p_0,\quad Q=p_0+q_0=241500 .
$$

Select the first $p_0$ gaps if $Y_8\equiv6275\bmod 3^8$, $Y_{p_0}\le.75$ and
$|H_{p_0}-2p_0|\le9\sqrt{p_0}$. In each subsequent block of $b_i$ gaps
require its own total to differ from $2b_i$ by at most
$11\sqrt{8625}\,x_i^{.55}$. Write $A_i$ for all tests through $p_i$ gaps.

The centered log moment of a gap is $-u-\ln(2-e^u)$ with second derivative
$2e^u/(2-e^u)^2<2.5$ on $|u|\le.05$. For $r$ gaps and tolerance $a\le r/8$,
apply the exponential bound at $|u|=a/(2.5r)$ for failure at most
$2e^{-a^2/(5r)}$. Thus the initial total test costs below $2\cdot10^{-7}$.
The later tests each cost below $10^{-10} x_i^{-2.4}$ since
$8625x_i\le b_i\le 8626x_i$ and $x^{.1}\ge1+.1\ln x$ for $x\ge1$.

Put $u=25/24$, $v=1.04168$, so $u\le p_{i+1}/p_i\le v$. Selected prefixes satisfy

$$
B_i=100x_i^{.55}-91,\qquad |H_{p_i}-2p_i|\le\sqrt{p_0}B_i,\qquad
H_{p_i}>1.931p_i,\qquad Y_{p_i}<.751 .                        \tag{13}
$$

The tolerances telescope because $100(u^{.55}-1)>11/\sqrt{24}$. The maximum
of $(100x^{.55}-91)/x$ occurs at $x^{.55}=91/45$ and is below 31, giving the
strict time bound. Offset increments are at most
$3^{p_i}2^{-1.931p_i}(3/2)^{b_i}<2^{-.3p_i}$ by A.1. Their sum is less than
$.001$.

For fixed $t$, a compatible selected prefix of $p=p_i$ gaps with total $G$ has

$$
z=2^G(t-Y_p)/3^p\in\mathbb Z,\qquad w=3^p2^{-G}.
$$

For $0\le d\le.216p$, in any one class of $z\bmod3^d$ the integers $2^G Y_p$
are odd, distinct at fixed $G$, and spaced by $2\cdot3^{p+d}$. Hence the sum
of weights per class at fixed $G$ is bounded by
$3^{-d}(.751/2+3^{p+d}2^{-G})<.376\,3^{-d}$ by (13). For every nonnegative
residue function $F$ this yields

$$
\sum_{A_i,\ z\ {\rm integral}} w F(z)\le
\Lambda_i\,\mathbb E_{\rm unif} F,\qquad \Lambda_i=344 B_i , \tag{14}
$$

using $.376(2\sqrt{p_0}B_i+1)\le344 B_i$. Let $D_i$ denote the left side at
$F=1$, and $M_i(d)$ its value at $F=R_d$, the full suffix density of Section 10.
Thus $M_i(d)$ is precisely the weight through $p_i+d$ with tests through
$p_i$ only. Write $Z_i=M_i(q_i)$ and $Z=Z_0$.

Mark the set of extensions of $6275\bmod3^8$ at precision $3^Q$ satisfying

$$
Z-.08(D_0+D_1+D_2+D_3)\ge.40 .              \tag{15}
$$

Indeed $p_3<Q$ by $v^3<7/6$. Averaged over those extensions before marking,
$Z$ and $D_0$ both have mean $3^8\Pr(A_0)>.762$ by (12), since each word
permits one terminal class and the normalization cancels its modulus. The
means of $D_i$, $1\le i\le3$, are no larger, by nested tests. Also $Z\le3096$
by (14) since $R_{q_0}$ has mean one. The marked fraction therefore exceeds

$$
(.68\cdot.762-.40)/3096> e^{-11}.              \tag{16}
$$

For each unit class modulo $3^9$ choose $1\le g\le13122$ with
$2^g u_0\equiv1+3\cdot6275\bmod3^9$. This is possible since
$v_3(4^{3^a}-1)=1+a$ by cubing and further exponentiation by a number prime
to three does not change the valuation, by binomial expansion. Thus two has
full order $2\cdot3^8$. The map $(2^g u-1)/3$ sends the extensions of $u_0$
at precision $Q+1$ bijectively to the extensions at $Q$ by its unit slope in
the free trits. Pulling back the marked set gives a set $\mathcal A$ modulo
$3^{241501}$ of fraction greater than $e^{-11}$ in each unit digit.

### A.7. Paying for four preceding cuts

For $q_i\le d\le.216p_i$, putting

$$
c_i=.0014 (23x_i/20)^{-4}\sqrt{\Lambda_i},\quad
e_i=1.3\cdot10^{-9}\Lambda_i x_i^{-2.4},\quad
E_i=c_i\sqrt{D_i}+e_i ,
$$

we have

$$
|M_i(d)-Z_i|\le E_i,\qquad
|Z_{i+1}-Z_i|\le E_i .                         \tag{17}
$$

Apply (11) with test one at $q_i\ge34500x_i$ to the suffix. The term $g$
costs at most $\sqrt{D_i\Lambda_i}\|g\|_2$ by weighted Cauchy-Schwarz and
(14), and $h$ costs at most $\Lambda_i\|h\|_1$. For the second assertion
choose $d=b_i+q_{i+1}$, in range since $7v/6+1/p_0<1.216$. Discarding
suffixes failing the test on the first $b_i$ costs at most
$\Lambda_i 10^{-10}x_i^{-2.4}$ by (14) applied to the density of the
discarded suffixes. The two small costs fit together inside $e_i$.

Since $u^4>7/6+1/p_0$ and $v^4<1.216$, for $i\ge4$ we have

$$
D_i\le M_{i-4}(p_i-p_{i-4})\le Z_{i-4}+E_{i-4}.             \tag{18}
$$

A one-step estimate by $Z_{i-1}$ would be unjustified because $b_{i-1}<q_{i-1}$.

Here are bounds with a rational recipe for reproduction,

$$
\sum_{i<4} c_i^2<.08(.30)^2,\qquad
\sum_{i\ge4}c_i<.30,\qquad
\sum_i e_i<.001 .
$$

For $i\le100$ take the square root rounded strictly up at nine decimal places of

$$
.0014^2(20/23)^8\cdot344(100\cdot1.0228^i-91)u^{-8i}
$$

since $v^{.55}<1.0228$. Scaling the sum of the first four squares by $10^8$
and taking the floor gives 666223. Sum the next 96 and add 16 times the term
at 100. This gives less than $.292509$. Indeed from index 100 one may drop
the subtraction at cost a factor two, with remaining geometric ratio at most
$7/8$. For $e_i$ drop the subtraction and sum $u^{-1.85i}$ at cost less than
16, already true with exponent $1.8$ by raising to fifth powers.

At a terminal marked by (15), inductively every partial sum of the $E_i$
through index $j$ is below $.94 Z$. By (18) and (17) the previous partial
sums give $D_i\le2Z$ at every $4\le i\le j$. For the initial four use (15)
and Cauchy-Schwarz. The claimed bound follows since

$$
.30\sqrt{Z-.40}+.30\sqrt{2Z}+.001<.94 Z .
$$

Indeed $\sqrt{Z-.40}/Z\le1/(2\sqrt{.40})$, and $\sqrt{.40}>.63$. Thus every
$M_i(d)$ in (17) is at least $.06 Z\ge.024$ by telescoping.

### A.8. From gap mass to visitor density

For every sufficiently large integer $j$ choose $i$ with
$p_i+q_i\le j\le p_{i+1}+q_{i+1}$. Take $d=j-p_i$ and discard suffix totals
above $8d$. The cost is at most $\Lambda_i(3/(3/2)^8)^d=o(1)$ by (14) and the
exponential moment in Section 10. The remaining weight is at least $.02$ and
has $H_j\le 8j$, since $G\le 2.069p_i$ by (13) and its proof. Each compatible
word produces a positive odd integer $x=2^{H_j}(t-Y_j)/3^j$. Indeed the
intermediate inverse substitutions are integral by reducing the final
congruence, positive since $2^g v-1>0$ at positive input, and odd. Its weight
is $(t-Y_j)/x\le t/x$.

Assume $t$ nonperiodic. These $x$ are distinct across words **and across
lengths**, since the forward gap map is deterministic and a second visit
would make $t$ periodic. Summing to length $J$ gives a reciprocal sum at
least $(.02J-O(1))/t$ in $V_t$ through $t2^{8J}$. For a set of natural
density $\delta$ the reciprocal sum through $X$ is $\delta\ln X+o(\ln X)$ by
partial summation. Thus by Section 7.3 the visitor set $V_t$ has density at
least $.02/(8t\ln2)>1/(512t)$. This removes the need for a local limit with a
prescribed total in the lower bound. Appendix B supplies such a target $t$
above every odd unit $z$ in the inverse tree with

$$
512t<2^{2920000000}z .
$$

Since $V_t\subset V_z$ by the inverse construction, the claimed visitor and
component bounds follow.

## Appendix B. Reaching a marked residue

Here $n$ is ternary precision. The construction is the one in
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
with a different schedule in B.9, a smaller starting precision, and a height
calculation in B.11. Starting at any positive odd unit $z$ we will reach an
odd unit in $\mathcal A$ of A.6 by inverse gaps, with a nonperiodic first
predecessor. The required fraction of marks is $e^{-11}$ within each unit
digit at precision 241501. All section and equation references in B.1 through
B.10 are local to this appendix.

We work up from the target in blocks, marking classes that can
reach it by inverse steps. First the marked fraction grows past
one half. Then an estimate for the growth of the complementary
sets in the opposite direction forces very few failures at the
top precision. A separate count of paths from a given integer
will reach more classes than can fail.

### B.1. Blocks and sumsets

For a block of $r$ steps of total valuation $D$, write
$P=3^{n-1}$ and $Q=3^{r+1}$, where $n$ is the lower precision.
Fix a unit $x_0\bmod Q$ and an output digit $y=1$ or $2$.
For each row of exponents $D>b_0>\cdots>b_{r-2}>0$ put

$$
H=3^{r-1}+\sum_{j=0}^{r-2}3^j2^{b_j},\qquad
t=(2^Dx_0-3^ry-H)/Q .
$$

Use integral $t$ only, and let $T$ be their set modulo $P$.
The successive gaps from $D$ through the row to zero take
$x_0+Qv$ to $y+3(2^D v+t)$ by expansion. Every intermediate
denominator divides a power of three by forward substitution
from the start of the row and a power of two by substitution
from the end. Thus it is one. Every intermediate
state is a unit since it admits a further inverse step.

Mark the target classes at the lowest precision. At precision
$n+r$ mark a unit class if this block can take it to a marked
class at precision $n$. The formula works for every positive odd
representative. We use deficits, the negative natural logarithms
of fractions within one unit digit. For upward propagation from
marked higher parts $A$ in $y+3A$ at precision $n$, every slice
$x_0\bmod Q$ at precision $n+r$ has marked higher parts
containing $2^{-D}(A-T)$ modulo $P$. Conversely, for downward
propagation from a digit with failures at $n+r$, take its slice
of largest failure fraction, with failing higher parts $A$.
In each digit at $n$ the failing higher parts contain $2^DA+T$.

In either direction start with a nonempty set. Write $d_0,d_1$
for the old and new digit deficits, taking the slice of smallest
marked fraction in the new digit for the upward comparison.
Use $B=-A$ upward and $B=2^DA$ downward. Choose a nonempty
$B'\subseteq B$ minimizing $g=\ln(|B'+T|/|B'|)$. The sets $T$
will be nonempty by construction. Then

$$
d_0\ge\ln(P/|B|)\ge d_1+g,\qquad
|B'+jT|\le e^{jg}|B'|\quad(j\ge1).                         \tag{1}
$$

Indeed $PQ=3^{n+r}$, so each slice has $P$ higher parts.
The chosen $B$ has fraction at least $e^{-d_0}$ and $B+T$
has fraction at most $e^{-d_1}$ by the inclusions and the
choice of slice. For the last inequality add the translates
$B'+c$ for $c$ in any finite set $C$ one at a time. If the
part already covered corresponds to $Z\subseteq B'$, then
$Z+T+c$ is already covered in the same
ordering of $B'+T+c$. The increase there is at most
$|B'+T|-|Z+T|\le e^g(|B'|-|Z|)$ by minimality. Sum and iterate
with $C=(j-1)T$, starting with $0T=\{0\}$.

### B.2. Realizing binary marks by inverse rows

Take $n\ge241501$ and an integer $k\ge2$. Set

$$
\begin{aligned}
N&=\lceil(1.585n+20)/18\rceil,\qquad m=18N,\\
h&=1+\lceil1585k/34415\rceil,\qquad
r=k+h+3,\qquad D=m+4441+4r .
\end{aligned}
$$

The order of two modulo $3^d$ is $2\cdot3^{d-1}$, since
$v_3(4^{3^i}-1)=i+1$ by successive cubing. In particular the
powers of two run through all units.

Use 36 rows. In descending exponent order their columns are
$1+p$ initializations, $h$ corrections, $k-p$ marking columns
and a termination, where $0\le p\le3$ and $p<k$. We will use
$p=0$ or a fixed amount of padding determined by a grid.
Read positions $19,\ldots,m+18$ in increasing order as $N$
cells of 18 consecutive exponents each. One extra cell is
available at the top. In this order the marking columns have
indices $j=r-3,r-4,\ldots,h+p+1$ in $H$. Each uses consecutive
active cells followed by a filler cell, in disjoint ordered
intervals. There may be no active cells in a column.

Complete the marked positions in a column to six powers in
each unit class modulo nine, with the three lift counts modulo
27 a permutation of $(2,2,2),(3,2,1)$ or $(4,1,1)$. Two marks
per exponent residue modulo 18 fit the first quota. We can
also allow up to five marks per exponent residue modulo six
with at most four per residue modulo 18. Indeed a largest
requirement of four leaves at most one other mark, and three
leaves at most two. For each unused place take the exponent
of the required residue in the filler cell, with repetitions,
by a fixed rule depending only on completed marks. We show
that every such layout can be assigned to the rows.

Start each row at $2^Dx_0-3^ry-3^{r-1}$. Each column updates its
state by $s\mapsto(s-2^b)/3$. In each initialization use a
separate interval of 54 positions just below $D$, highest first.
In each of two groups of 18 rows prescribe the new states modulo
27 to be three copies each of $1,2,4,5,7,8$. Match $s-3s'$ modulo
81 to obtain the desired $s'$ modulo 27. Make these choices
independent of the marks.

After initialization let $\Sigma$ be the state sum, divisible
by 27. Write $r'=r-p$ and index the correction and marking
columns locally by $i=1,\ldots,r'-3$, with power sums $W_i$.
We require

$$
\Sigma-\sum_{i=1}^{r'-3}3^{i-1}W_i
\equiv0\pmod{3^{r'}}.               \tag{2}
$$

For $1\le i\le h$ put $a=m+37$, $a_i=a+36(h-i)$.
Give the first group base exponents $a_i+[0,17]$ and the second
$a_i+[18,35]$. Each may be raised independently by 18. All
positions lie strictly above the marking cells and at most
$m+36h+54$, below initialization since $h\le2+k/20$.
Each group uses every unit residue modulo 27 once, so
$27\mid W_i$. In marking columns $9\mid W_i$, which suffices
for (2) modulo 27 since $i>1$.

Put $M=2^{36}$ and $C=(2^{18}-1)/27=9709$. Raising exponents
changes the sum in (2) by

$$
27C2^a \sum_{i=1}^h M^{h-i}3^{i-1}v_i,\qquad 0\le v_i<M,
$$

where the binary digits of $v_i$ are the choices to raise.
These digit sums contain an interval of width at least $.99M^h$.
At depth one we have $[0,M-1]$. From $[A,B]$ at depth $j$
we get $[MA+3^j(M-1),MB]$ by matching the last digit modulo
$M$ and dividing by $M$. The loss in normalized width is at most
$1/M+\sum_{j\ge1}(3/M)^j<.01$. Since $\log_2 3<1.585$,
the choice of $h$ gives $.99M^h>3^{k+h}\ge3^{r'-3}$.
Restrict to a single fixed interval of $3^{r'-3}$ consecutive
integers. As $3\nmid C$, these meet every required congruence
after division by 27. The contribution of the correction
columns to the difference of any two sums of translations
has magnitude below

$$
3^{p+1}27C2^a3^{r'-3}/Q=C2^a.                  \tag{3}
$$

If $S_i$ is the state sum just before column $i$, subtracting
the earlier columns in (2) and dividing by $3^{i-1}$ gives

$$
S_i-W_i\equiv\sum_{j=i+1}^{r'-3}3^{j-i}W_j
\pmod{3^{r'-i+1}} .
$$

Thus $9\mid S_i-W_i$ at every update, since every $W_j$ is
divisible by three. At $i=r'-3$ the sum is empty and the
modulus is 81, so the last division by three leaves a state
sum divisible by 27. Once the assignments below preserve unit
states, match each pending state modulo 27 in positions $1,\ldots,18$.
This makes every $t$ integral, since the terminal coefficient
in $H$ is $3^{r-2}$. The terminal power sum is divisible by 27.

### B.3. Assigning the correction columns

Call the residue modulo three the sign. For one input sign
$e\in\{1,2\}$ let $n_i$ count the states of class $e+3i\bmod9$,
with indices modulo three. Suppose $\sum n_i=3d$ and we have
$d$ powers of each of these classes. Give $x_i$ rows of class
$i$ powers of class $i-1$ and the rest class $i+1$, yielding
output signs 1 and 2. Call each such part of a power class an
edge. The quotas $x_{i+1}+n_{i-1}-x_{i-1}=d$ are equivalent,
for $M=\sum x_i$, to

$$
3x_i=M+n_i-n_{i+1},\qquad
3(n_i-x_i)=3d-M+n_i-n_{i-1}.
$$

There is one residue of $M$ modulo three for integrality,
since the $n_i$ sum to $3d$. For the two signs together the
sum of the two $M$'s is congruent to minus the state sum after
the update modulo three. Indeed, counting output signs gives
this identity even for formal integral flows with negative
entries. The updated sum is determined by the input and the
prescribed powers.

In each group of 18 maintain nine states of each sign, with
range $\max n_i-\min n_i\le5$. Use $d=3$ and $3\le M\le6$.
Choose the total of the two $M$'s in $\{8,9,10\}$ according to
its residue. Every such total allows all three residues for
the first $M$. Both displayed right sides are at least $-2$,
so the integral flows are nonnegative.

On an edge the next trit above the output sign is $u-v$ plus
a fixed offset modulo three, where $u,v$ are the lift trits
of state and power from modulo nine to modulo 27. Each power
class in the group has all three lifts once. For a split
$1+2$, order two distinct lifts on the pair to give distinct
differences, since at most one order fails. The two triples
of output counts, each centered at its own mean, have combined
squared norm $4/3$. For an unsplit class swap two lifts if all
differences coincide. Its centered counts are zero or a
permutation of $(1,0,-1)$. Adding a constant modulo three to
all power lifts in a class rotates the counts freely.

In each output sign combine the unsplit classes by canceling
opposite cyclic orientations in pairs, then equal orientations
in threes using all three rotations. Two leftovers of the same
orientation can sum to the negative of the unused rotation.
Thus the sum in each sign has squared norm at most two and
can still be rotated as a group. Rotate these groups and the
individual split classes independently and uniformly. One
rotation may be fixed to give one designated row any prescribed
lift in its assigned power class. All other rotated vectors
have mean zero. With $f$ unsplit classes, the expected squared
norm of all six counts centered within their output signs is
at most

$$
2\min(f,2)+(6-f)4/3\le28/3.
$$

A count outside $[1,5]$ differs from its sign mean by at least
$8/3$. Since the three errors sum to zero, this forces squared
norm at least $32/3$. Choose a rotation assignment avoiding it.

Across both groups the number of outputs of sign 1 lies in
$[16,20]$ and is divisible by three by (2), hence equals 18.
If necessary exchange one surplus row each way to restore nine
of each sign per group. Only one count per sign per group
changes by one, giving range at most five. The combined range
within a sign is at most eight.

For strict decrease to the next correction column only a move
from group one to group two can cause a conflict, by the stride 36.
Among the ten rows of the surplus sign in group one choose
a row with exponent at least $a_i+6$, possible since the group
exponents are distinct. In group two next time the first six
base positions cover every power class modulo nine. Even raised
they are at most $a_i-36+18+5+18=a_i+5$. Use the designated
row rule to give the incoming row the corresponding lift.
All other column boundaries outside the correction use disjoint
ordered intervals.

### B.4. Assigning the marking columns

Use all 36 rows together. Maintain 18 of each sign with range
at most ten within each sign. Take $d=6$ and $8\le M\le10$
in the flow equations. The two $M$'s can sum to 18 by (2)
and the flow bounds are again at least $-2$ before division.

Let $e$ now be the size of the edge of a power class giving
sign 1. We can achieve these simultaneous upper bounds for
the two ranges of the output counts contributed by this class,
reversing the pairs for $6-e$. A star denotes a triple with
freely rotatable centered counts zero or a permutation of
$(1,0,-1)$.

| $e$ | Range bounds |
|---:|---|
| 0 | $(0,3)$ |
| 1 | $(1,2)$ |
| 2 | $(2,1)$ or $(1,3)$ |
| 3 | $(*,3)$ or $(3,*)$ |

Any five or six row trits contain a triple equal or all
distinct. Give it all three lifts and all three differences,
using $v=-u$ on distinct trits. For a $1+5$ split first give
the single row a most frequent lift, leaving all three lifts
available. This proves the first two lines. For $2+4$ the
long edge may take quotas $2,1,1$. A triple as above leaves
one row. Otherwise the four consist of two equal pairs of
different trits. Omit a different singleton lift on each
pair, ordering the omissions so the omitted differences differ.
Again the output counts are $2,1,1$ in some order. Alternatively
give the short edge two distinct lifts leaving at least two
different lifts for the long edge, possible for each allowed
quota. On either edge swap two different lifts if necessary
to avoid constant differences. For $3+3$ give the designated
edge all lifts and use the unsplit triple argument of Section B.3.
Rotating the three lifts on this edge alone preserves its
quotas and leaves the other edge unchanged.

Temporarily count stars as zero. The six sizes $e$ sum to 18.
Take $(e,3-e)$ for $e\le3$ and $(e-3,6-e)$ for $e\ge3$.
If at most three sizes are strictly on either side of three,
choose the second formula exactly three times, giving sums
$(9,9)$. If four exceed three, both others are below three
and at least two sizes equal four. The sums are $(6,12)$.
On two fours replace $(1,2)$ by $(3,1)$, giving $(10,10)$.
Four below three follow by symmetry. Five on one side are
impossible. Ranges are subadditive. Restore stars one at a
time, putting the positive error at a unique minimum if one
exists, otherwise the negative at a unique maximum if present.
For integer counts this keeps range at most the larger of
two and the old range, including the all-equal case. This
proves the invariant and completes the row construction.

### B.5. From binary entropy to growth

Write $\mathcal H$ for entropy $-\sum p_i\ln p_i$, with
$0\ln0=0$. Take $X$ uniform on the integers $0\le x<2^m$
with $\pi(x)=2^{19}x\bmod P\in B'$. Put
$\eta=m\ln2-\mathcal H(X)$. Each fiber size differs from
$2^m/P>2^{20}$ by less than one. Hence

$$
|\eta-\ln(P/|B'|)|<10^{-5}.
$$

Allow a random layout of marking columns, keeping $p$ fixed.
Let $J$ be their total contribution to the 36 values of $H$,
including fillers with their original column indices. Define
$0\le Y<2^m$ by

$$
Q(Y-X)\equiv-J/2^{19}\pmod{2^m}.
$$

For $G=\mathcal H(Y)-\mathcal H(X)$ we claim

$$
g\ \ge\ \max\{(G-39)/36,\ (G-.000021)/51\}.            \tag{4}
$$

Fix a reference layout, denoted by a star. Write $w$ for the
sum of the 36 integral translations before reduction modulo
$P$, $W$ for the terminal power sum and $a_*$ for a centered
representative of $J_*/Q$ modulo $2^{m+19}$. In congruences
modulo powers of two division by $Q$ uses its inverse. Then

$$
w-w_* = -(J-J_*)/Q-\Delta-b,\qquad b=(W-W_*)/27,
$$

where the initializations cancel and $\Delta$ is the change
in the correction contribution to the 36 values of $H$,
divided by $Q$. It vanishes modulo $2^{m+19}$ since $Q$ is
odd and all correction powers are above this precision.
Thus for some integer $c$ we have

$$
2^{19}(Y-X)-(w-w_*)+a_*=b+2^{m+19}c .
$$

Here $b$ is even and $|b|<36\cdot2^{18}/27$, so $|b/2|<2^{18}$.
Summing $3^j/Q$ over marking indices $j\le r-3$ gives
$0\le J/Q<36\cdot2^{m+36}/54$. Thus by (3)

$$
|c|<1.5+36\cdot2^{17}/54+C2^{18}<2^{32}.
$$

It follows that $\pi(Y)$ lies in at most $2^{52}$ translates
of $B'+36T$.

To absorb both integers exactly, form the set $U$ of integral
values of

$$
\frac{81\,2^{i_1}+27\,2^{i_2}+9\,2^{i_3}
+3\,2^{i_4}+2^{i_5}-1822}{2187},
\qquad 0\le i_1<\cdots<i_5\le30 .
$$

Then $5U$ contains $[239707,2563334]\cap\mathbb Z$. Here is
a finite integer check. Enumerate the $\binom{31}5$ tuples
and retain distinct integral quotients. There are 160, with
minimum zero, maximum 615654 and sum 39309347. Start with
$B_0=1$ and take $B_{j+1}$ to be the bitwise OR of $2^uB_j$
over $u\in U$, so bit $i$ records membership of $i$ in
$(j+1)U$. The populations from $B_1$ to $B_5$ are
$160,12266,447347,2028729,2842386$. Shifting $B_5$ right by
239707 and retaining its low 2323628 bits gives
$2^{2323628}-1$.

For a shift $v\in\{1,m+19,m+36\}$ use the five exponents
$v+i_j$ as the lowest five positive exponents in a row.
Their contribution to $H$ is $3^{r-6}2^v(1822+2187u)$.
Changing $u\in U$ changes this by a multiple of $Q$.
A common completion works. Subtract these terms from the
initial state, leaving a unit since $r\ge7$. For the first
$r-7$ exponents use four positions each, in descending
intervals. Of two exponents of the required parity their
powers differ modulo nine, so at least one leaves a unit
after division by three. Match the remaining unit modulo
$3^8$ in 4374 positions above $v+30$, since
$Q/3^{r-7}=3^8$. The highest position required is at most
$m+36+30+4374+4(r-7)<D$.

Each translation is a constant minus $2^v u$. For any
$0\le q<2^{21}$ choose five quotients summing to $2563334-q$.
Their translations sum to a constant plus $2^v q$. Use $v=1$
for $b/2+2^{18}$, and $v=m+19,m+36$ for the low 17 and high
16 bits of $c+2^{32}$. Thus $\pi(Y)$ also lies in a single
translate of $B'+51T$.

For a cover by $J_0$ translates of $B'+tT$, (1) and the fiber
bounds give $G\le\ln J_0+tg+2\cdot10^{-5}$, since entropy
is at most log support size by concavity of the logarithm.
The two covers prove (4).

### B.6. Choosing marks from the input bits

We give two lower bounds for $G$ when $\eta\ge z_0>0$.
Read the bits of $X$ from low to high. Bit $i$ corresponds
to exponent $19+i$, starting at $i=0$. Given earlier bits,
let $p_i=(1+x_i)/2$ be the probability of the more likely
bit, breaking ties arbitrarily. Its conditional entropy deficit
is $D_i=d(x_i)$, where

$$
d(x)=\tfrac12[(1+x)\ln(1+x)+(1-x)\ln(1-x)]
=\sum_{j\ge1}\frac{x^{2j}}{2j(2j-1)}.
$$

Integrate $d'(x)=\operatorname{atanh}x$ and use continuity
at one. By the chain rule $\sum_i\mathbb E D_i=\eta$.

The past at a bit includes the grid phase, earlier input bits
and earlier auxiliary coins. Use fresh independent randomness
at each bit. The current column index and whether a cell is
active must be known at its start. Fillers depend only on
completed marks. The past therefore determines all preceding
output bits and the carry flip for this one. A mark here adds
one further flip because $3^j/Q$ is odd modulo two. Later
powers cannot affect this bit. The eventual assignment to
rows does not enter $Y$.

The input law given the past is unchanged from conditioning
on the earlier bits alone. Thus $G$ is at least the sum of the
expected conditional entropy gains given these pasts. Indeed
conditioning on the past can only lower the entropy of the
current output bit given earlier output bits, by concavity
of binary entropy. The chain rule follows by taking logarithms
of products of conditional probabilities and averaging.

### B.7. Adaptive intervals

Use $p=0$ padding and $0<\tau\le.38$. Define $V_i=D_i/p_i$
on the more likely outcome and zero otherwise, on all bits
including fillers. With $B=\sum_i V_i$ we have

$$
0\le V_i\le\ln2,\qquad \mathbb E B=\eta,\qquad
\operatorname{Var}B\le2\eta.
$$

Indeed let $L_i$ be the logarithm of twice the conditional
probability of the actual outcome. Both $L_i,V_i$ have
conditional mean $D_i$, and $D_i/p_i\le\ln(2p_i)$ because
the other log probability ratio is nonpositive. Subtracting
$V_i$ reduces the separation of the two values of $L_i$.
The conditional variance of $L_i$ is
$(1-x_i^2)\operatorname{atanh}^2x_i\le2d(x_i)$, since the
difference of right and left has derivative
$2x_i\operatorname{atanh}^2x_i$ and vanishes at zero.
Use limits at one. The $L_i-V_i$ are pairwise orthogonal by
conditioning and $\sum L_i=\eta$ pointwise by uniformity
of $X$. This proves the variance bound.

Set $B_*=z_0+\sqrt{z_0+16}$ and $I_i={\bf1}_{\sum_{j<i}V_j<B_*}$.
Then $\sum I_iV_i\le B_*+\ln2$ and

$$
\begin{aligned}
\sum_i\mathbb E I_iD_i
&=\sum_i\mathbb E I_iV_i\ge\mathbb E\min(B,B_*)\\
&\ge\tfrac12\big(\eta+B_*-\sqrt{(\eta-B_*)^2+2\eta}\big)\\
&\ge z_0\left(1-\frac1{2\sqrt{z_0+16}}\right).
\end{aligned}                                                  \tag{5}
$$

The inclusion $I_i$ is known before observing the bit, giving
the first equality. Use Cauchy on $\mathbb E|B-B_*|$ for
the next line. The middle bound increases in $\eta$ since
the radicand exceeds $(\eta-B_*+1)^2$.
Substitute $z_0$ and rationalize.

On the more likely outcome with $I_i=1$ set

$$
u_i=\ln\frac{1+x_i}{1+(1-\tau)x_i},
\qquad u_*=-\ln(1-\tau/2).
$$

Otherwise set $u_i=0$. Always $u_i\le u_*$. Count every bit,
including fillers, in the cell weights

$$
w_c=\max_{e\bmod6}
\left(\sum_{i\text{ in cell }c,\ i\equiv e\bmod6}u_i^2
\right)^{1/2},
\qquad W_c=\sum_{j=1}^c w_j.
$$

With $\gamma=.5-\tau$, on a charged bit

$$
u_i\le\frac{\tau x_i}{1+(1-\tau)x_i}
\le\frac{\tau\sqrt{V_i}}{1+\gamma\sqrt{V_i}}.
$$

Indeed $d(x)\ge x^2/2$, so $\sqrt{V_i}\ge x_i/\sqrt{1+x_i}$,
and $\sqrt{1+x_i}\le1+x_i/2$. The increasing functions
$v/(1+\gamma\sqrt v)^2$ and
$\sqrt v/(1+\gamma\sqrt{v/3})$ are concave by differentiation.
Apply Jensen first to the three entries of a maximizing residue,
bounding their total $I_iV_i$ by that of the cell, then to
the cells. This gives

$$
W_{N-1}\le
\frac{\tau\sqrt{(N-1)(B_*+\ln2)}}
{1+\gamma\sqrt{(B_*+\ln2)/(3(N-1))}}.                   \tag{6}
$$

Put $t=\sqrt3\,u_*$ and take $L\ge2t$ and $K=(k-1)L$
between the right side of (6) and $(N-1)t$. Use the clock

$$
C_c=\max\{W_c,K-(N-1-c)t\},\qquad 0\le c\le N-1 .
$$

It goes from zero to $K$ with increments in $[w_c,t]$
since both arguments do. Choose a uniform phase in $(0,L]$
independent of $X$. Close a column after cell $c$ if
$(C_{c-1},C_c]$ contains the phase modulo $L$. Use the next
cell as filler. There are $k-1$ crossings and none consecutive.
Close the last column after cell $N$ with filler $N+1$, even
if cell $N$ was a filler and the last column is empty. Thus
all decisions needed at the start of a cell use only the past.

At every active bit draw a Poisson count of mean $u_i$, even
if capacity has run out. Let $A_i$ indicate that the bit is
active and earlier active counts in its column sum to at
most four in its residue modulo six and at most three in
its residue modulo 18. Mark when $A_i=1$ and the count is
positive. This respects both quotas. Given the past with
$A_iI_i=1$, the probability of a mark is
$p_i(1-e^{-u_i})=\tau x_i/2$, using $u_i$ for the more likely
outcome. The absolute bias is multiplied by $1-\tau$ before
the known flip. The series for $d$ therefore gives

$$
G\ge\tau(2-\tau)\sum_i\mathbb E[D_i I_i A_i].
$$

Only now condition on all of $X$. The clock is fixed and the
phase remains uniform. In cell $c$ let $v\in[0,L)$ be the
distance from the last phase level to $C_{c-1}$, allowing
negative levels. It is uniform. If $v\ge t$ the cell is active,
since a crossing in the preceding cell would give $v<t$.
Earlier active cells in this column have total clock increments
at most $v$, including before the first crossing. By the
triangle inequality their three accumulated means in the
three lifts of the tested residue modulo six have Euclidean
norm at most $v$. Earlier bits in this cell add at most
$2u_*$ to other lifts and nothing to the tested lift.

Conditional on $X$ and the phase the counts are independent.
Their sums are Poisson with the summed means, by multiplying
the generating functions $\exp(u_i(z-1))$. Increase an
untested lift mean to bring the total to
$s=\sqrt3 v+2u_*$, which can only lower eligibility by adding
an independent Poisson count. At total at most four the only
further exclusion is four in the tested lift, of mean at most
$v$. Thus eligibility has probability at least

$$
e^{-s}\left(\sum_{j=0}^4\frac{s^j}{j!}-\frac{v^4}{24}\right)
\ge F'(s),\qquad
F(s)=\frac{44}9-e^{-s}\sum_{j=0}^4(44/9-j)\frac{s^j}{j!},
$$

using $v^4\le s^4/9$. Integrate from $v=t$ to $L$. Since
$D_i I_i$ depends only on $X$, (5) yields

$$
\begin{aligned}
G&\ge\beta z_0\left(1-\frac1{2\sqrt{z_0+16}}\right),\\
\beta&=\frac{\tau(2-\tau)}{\sqrt3 L}
\big[F(\sqrt3 L+2u_*)-F(5u_*)\big].
\end{aligned}                                                  \tag{7}
$$

### B.8. Fixed intervals

Here $N>\ell$ since $n\ge241501$ and $\ell\le33$ in the
schedule below. Choose $\ell$ active cells followed by one
filler cell with a uniform phase modulo $\ell+1$. Use
$k=2+\lceil N/(\ell+1)\rceil$. Keep each interval whose active
cells meet the $N$ cells, clipping at the ends and putting
its filler immediately after the last retained active cell.
A leading filler with no retained interval contributes nothing.
There are between $\lfloor N/(\ell+1)\rfloor$ and
$\lceil N/(\ell+1)\rceil+1$ such columns. Use the difference
from $k$ as padding $p$ in Section B.2. In each column allow two
marks in each exponent residue modulo 18, with one trial per
active cell in that residue. Complete to $(2,2,2)$ in each
power class.

A trial with success probability $b$ while capacity remains
can gain the fraction $1-(1-b)^\alpha$ of the conditional
deficit, where $\alpha=107/20$. Indeed, if the less likely bit
has probability $q$, on a success mark the more likely bit,
thinning independently to raise the smaller probability to
$\min(1/2,q+b(1-q))$ before the carry flip. We use

$$
(1-q)\ln((1-q)/q)\ge\alpha d(1-2q)
\qquad(0<q\le1/2).
$$

With $x=1-2q$ the difference is

$$
(1+(1-\alpha)x)\operatorname{atanh}x
-(\alpha/2)\ln(1-x^2).
$$

Its derivative is $1/(1-x)-(\alpha-1)\operatorname{atanh}x$,
so it is concave then convex with break at $1-2/\alpha$.
At $.78$ the value exceeds $.006$ and the derivative lies
between $-.002$ and zero. The tangent is positive throughout
the convex interval, and the chord from zero suffices on the
concave interval. These and subsequent logarithmic bounds use

$$
\ln y=2\sum_{j=0}^{100}\frac{t^{2j+1}}{2j+1}+R,\qquad
t=\frac{y-1}{y+1},\qquad |R|\le
\frac{2|t|^{203}}{203(1-t^2)}.
$$

Until equalization the derivative of the remaining deficit
in $b$ is therefore at most $-\alpha/(1-b)$ times that
deficit. Integration gives the asserted gain, including
$q=0$ by continuity.

Count every success against capacity, even if unused. At clipped
ranks include dummy trials. The capacity process is independent
of $X$. For $j$ remaining trials and $a$ remaining places let
$V(j,a)$ be the maximum expected sum of gain fractions in one
residue, zero if either argument is zero. With
$v=V(j-1,a)$ and $w=V(j-1,a-1)$, maximize
$1-(1-b)^\alpha+(1-b)v+bw$ over $0\le b\le1$. The maximizer
has $1-b=((v-w)/\alpha)^{1/(\alpha-1)}$, giving

$$
V(j,a)=1+w+(\alpha-1)((v-w)/\alpha)^{107/87}.          \tag{8}
$$

Indeed $0\le v-w\le\alpha$ by induction. The maximization
is increasing in both arguments and commutes with adding a
common constant, so it preserves these difference bounds.
For the first difference use $w=0$ and the value $\alpha$
at $v=\alpha$.

Use a maximizing probability at every trial. Each position
has uniform rank under the phase, including the filler rank.
Thus the average conditional gain in Section B.6 is at least
$\eta V(\ell,2)/(\ell+1)$ by independence of capacities
from the input. Choose a fixed phase attaining at least
this average. This fixes $p$ before applying (4) and gives

$$
G\ge\beta z_0,\qquad
\beta=V(\ell,2)/(\ell+1).                    \tag{9}
$$

### B.9. A schedule for the new marked set

Store an integer $D_0$ representing the deficit threshold $d=D_0/S$ with
$S=10^8$, unrelated to the duration $D$ in B.2. Initialize $n=241501,d=11$.
Build blocks in order of increasing precision. Use the first row repeatedly
until $d\le.678$ for upward propagation of marks. Reset $d=.678$ there. For
the remaining blocks take the first applicable row after the first one, until
$d\ge .177n$. These last blocks will be used in reverse order for propagating
failures.

| Condition | $100\tau$ | $100L$ | $\ell$ | $10^5\beta_0$ |
|---|---:|---:|---:|---:|
| Upward |34|320| |35113|
| $d<6$ |38|300| |38351|
| $d<40$ |34|320| |35113|
| $d<400$ |26|360| |27782|
| $d<3000$ |24|360| |26293|
| $d/n<.007$ |22|400| |22937|
| $d/n<.022$ |18|400| |19682|
| $d/n<.035$ |18|420| |18962|
| $d/n<.055$ | | |29|26650|
| $d/n<.090$ | | |24|30498|
| $d/n<.125$ | | |19|35643|
| $d/n<.177$ | | |15|41185|

In the adaptive rows (7), round $\sqrt3$ and $\sum_{i=1}^{40}(\tau/2)^i/i$
down at 16 decimal places to $\rho_0,u$. The omitted log tail is at most
$.19^{41}/(41(1-.19))<10^{-16}$. Set $x=5(u+2\cdot10^{-16})$,
$y=\rho_0 L+2u$. For the polynomial $P_4$ in $44/9-F(v)=e^{-v}P_4(v)$ and
Taylor polynomial $E_j$ of the exponential at zero the rational lower bound
for $\beta$ used is

$$
\frac{\tau(2-\tau)}{(\rho_0+10^{-16})L}
\left(E_{33}(-x)P_4(x)-P_4(y)/E_{60}(y)\right).
$$

This follows by monotonicity of $F$ and Taylor remainder signs. The displayed
$\beta_0$ rounds it down to five places. For the fixed rows use (9) and
compute (8) scaled by $S_0=10^{12}$, $A=\alpha S_0$, $B=(\alpha-1)S_0$. For
scaled previous $v,w$ use $S_0+w+j$ where $j$ is the largest nonnegative
integer with $j^{87}A^{107}\le B^{87}(v-w)^{107}$. Monotonicity on the domain
in B.8 gives a lower bound at each stage. Divide by $S_0(\ell+1)$ and round
down to five places.

Write $[a]$ for rounding down at eight places, $[a]^+$ for rounding
**strictly** up there. Put $z_0=[.99d]-.0001$ upward and $z_0=d-.0001$
otherwise. In an adaptive row set

$$
b=d+[\sqrt{d+16}]^++.7,\qquad
k=1+\left\lceil\frac{\tau[\sqrt{(N-1)b}]^+}
{L(1+(.5-\tau)[\sqrt{d/(3(N-1))}])}\right\rceil,
\qquad
G_0=\left[\beta_0 z_0\left(1-\frac1{2[\sqrt{z_0+16}]}\right)\right].
$$

Then $d\le z_0+\sqrt{z_0+16}\le b-\ln2$ and this $k$ suffices for (6). The
verifier checks $(k-1)L\le(\sqrt3/2)\tau(N-1)$, which implies the upper
constraint there since $u_*\ge\tau/2$. Also $L\ge2\sqrt3 u_*$. In a fixed row
use $k=2+\lceil N/(\ell+1)\rceil$, $G_0=[\beta_0 z_0]$. For every block set

$$
g_0=\left[\max\{(G_0-39)/36,(G_0-.000021)/51\}\right].
$$

Build $r,D$ as in B.2, add $D$ to the accumulated cost, replace $n$ by $n+r$
and replace $d$ by $d-g_0$ upward, $d+g_0$ otherwise. These operations use
square roots by integer squaring. On every row $k>3$, $g_0,z_0>0$ and on
upward rows $100g_0<d$. The cumulative results are

| Point | Blocks | Precision | Cost | Scaled threshold |
|---|---:|---:|---:|---:|
| Before reset |460|266601|188077104|67732162|
| Final |2708|4802918|2910778002|85326542952000|

To verify propagation, (1) gives $d_0-d_1\ge g$ and
$\eta\ge d_1-10^{-5}$. Upward, if $d_0\le d$ but
$d_1>d-g_0$, then $d_1>.99d$ and hence $\eta\ge z_0$.
This forces $G\ge G_0$ and $g\ge g_0$, a contradiction.
Downward, if $d_0\le d+g_0$ at higher precision but $d_1>d$
at lower precision, again $\eta\ge z_0$ gives a contradiction.
Here $d$ is always the threshold before building the block.

Consequently at $n_*=4802918$ every unit digit has failure
fraction below $e^{-.177n_*}$. Otherwise apply the downward
comparisons in reverse block order. They give failure fraction
at least $e^{-.678}$ at the junction, where the upward part
gives marked fraction at least $e^{-.678}$. This is impossible
since $.678<\ln2$.

### B.10. Reaching a marked class from any unit

First construct probabilities for integral unit steps
$y_a=(2^av-1)/3$ from every positive odd unit $v$, with
$1\le a\le20$. Put $P_0=3^{11}$, $C=10^7$ and $p=.98$.
We need a function $f$ on unit residues modulo $P_0$ with
$148050\le f\le C$ and

$$
\Pr(a\mid v)\le p,\qquad
\Pr(a\mid v)\le (3/2^a)^{21/25}f(y_a)/f(v).                 \tag{10}
$$

Here is an integer certificate. Use weights
$w_a=\lfloor C(3/2^a)^{21/25}\rfloor$, computed by comparing
25th powers. In order they are

$$
\begin{gathered}
14057777,\ 7853286,\ 4387188,\ 2450874,\ 1369165,\\
764875,\ 427292,\ 238704,\ 133350,\ 74495,\\
41616,\ 23248,\ 12987,\ 7255,\ 4053,\\
2264,\ 1264,\ 706,\ 394,\ 220 .
\end{gathered}
$$

Set $f_0=C$ on units and keep all functions zero on nonunits.
For each unit $u\bmod P_0$ use its three lifts $v\bmod3P_0$.
At each lift take the sum $S$ and maximum $H$ of
$w_a f_j(y_a\bmod P_0)$ over even $a$ if $v\equiv1\bmod3$
and odd $a$ otherwise. Take

$$
g_j(u)=\min_{v\equiv u\bmod P_0}
\lfloor\min(S,50(S-H))/C\rfloor,\qquad
f_{j+1}(u)=\left\lfloor
\frac{C g_j(u)}{\max_b g_j(b)}\right\rfloor .
$$

On the unit residues iteration gives

$$
\begin{aligned}
\sum f_{55}&=160268025773,& \sum g_{55}&=161242329213,\\
\min f_{55}&=148050,& \min(g_{55}-f_{55})&=901 .
\end{aligned}
$$

Use $f=f_{55}$. Divide the summands by $Cf(v)$. Their sum
is at least one, with at least $.02$ outside the largest.
Capping each at $.98$ leaves sum at least one even if several
hit the cap. Normalize to obtain (10).

Write $\theta=\log_2 3$, so $1.58496250072<\theta<1.58496250073$
by the log series of Section B.8. Put

$$
M=\lfloor(n_*-1)\theta\rfloor=7612443,\qquad
R=9M,\qquad L=M-1088.
$$

Start at any positive odd unit $v$ and use (10) successively.
With $S_j=\sum_{i=1}^j(a_i-\theta)$ the value at step $j$ is

$$
2^{S_j}v-\frac13\sum_{i=1}^j2^{S_j-S_i}.
$$

At fixed $j$ the endpoint determines the path by forward
iteration. A first crossing of $S_j$ below $-1024$ requires
$j>1700$ and overshoots by less than one. For each $j$ there
is thus at most one possible total valuation. Each summand
is at most one, giving at most $j+1$ integer endpoints.
The probability of this lower crossing is at most

$$
\sum_{j>1700}(j+1)p^j=87550p^{1701}<.001 .
$$

Paths confined to $[-1024,L)$ through step $R$ number at most
$20R(1+R2^{M-64})<2^{M-4}$, counting integer endpoints per
total and using $R<2^{27}$. By convexity the sum of powers
$1.1$ of the conditional probabilities at any step is at most

$$
p^{1.1}+(1-p)^{1.1}<.97803+.01353<.9916<2^{-.012}.
$$

Indeed shifting mass toward the larger of two atoms until one
reaches its bound only increases the sum. The numerical bounds
follow by tenth and 250th powers. Successive conditioning gives
a bound $2^{-.012R}$ on the sum of powers $1.1$ of all path
probabilities at step $R$. By Hölder the confined paths have
mass at most $2^{(.1(M-4)-.012R)/1.1}<.001$.

Thus with probability above $.998$ the sums $S_j$ first reach
or exceed $L$ by step $R$ without a prior lower crossing.
Group these stopped paths by length, total valuation and
output digit. There are at most $42R$
groups since $L\le S_j<L+20$. In each group the endpoints
lie in an interval of length at most $R2^{M-44}<3^{n_*}$,
so are distinct modulo $3^{n_*}$. Each stopped path has
probability at most $(C/148050)2^{-.84L}$ by telescoping
(10). Some group therefore contains at least

$$
\frac{.998\cdot148050}{42RC}2^{.84L}
>3^{n_*-1}e^{-.177n_*}
$$

classes in one unit digit.
Indeed the prefactor exceeds $2^{-39}$, and $.84 L-39>M+1-.255n_*$ while
$.255\ln2<.177$. B.9 gives a marked endpoint in this group. This passage
costs a height factor at most $2^{L+20}$ by the stopped displacement formula.
We never have to pay the full shortcut duration of this part.

### B.11. Starting the path

First take two inverse gaps $37-a,a$ from $z$. Exactly two $1\le a\le36$
satisfy $2^a\equiv2^{37}z-12\bmod27$ by the order of two. Both give
$(2^{37}z-2^a-3)/9\equiv1\bmod3$ at the second site. Their first predecessors
are integral and distinct. At most one can be periodic since on a cycle the
predecessor on that cycle is unique. Choose a nonperiodic first predecessor.
All later inverse sites are nonperiodic too.

Use B.10 from the resulting odd unit and then the blocks in order of
decreasing precision to reach $\mathcal A$. One more inverse gap of size at
most 13122 leads to a target $t$ marked by (15) in Appendix A. Each inverse
gap $g$ increases height by a factor less than $2^g$. Consequently

$$
\log_2(512t/z)<9+37+M+2910778002+13122<2920000000.
$$

Together with A.8 this completes the density proof.

## Finite certificates and scope

The
[[theory/g2_divergence/L16205_density_of_visits_to_odd_sites/evidence/_index|finite certificates]]
cover the arithmetic of the inverse count and the construction of marked
paths. In the cut estimate, fixed-point bounds use the stated log series,
flooring at 18 decimal places with a two-unit upper allowance, and for
exponentials on $[0,20]$ degree 100 with the same rounding allowance. The
omitted tail is below $10^{-18}$ by the geometric ratio bound after term 100.
The remaining decimal inequalities can be checked by the endpoint procedures
in the appendices.
The finite checks support the numerical inputs. Neither the density
bound nor the sparse edits exclude escape for the native map.
