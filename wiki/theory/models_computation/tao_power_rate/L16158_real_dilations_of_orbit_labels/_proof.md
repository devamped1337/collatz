---
name: theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/_proof
desc: |
  Locate a rational approximation scale, obtain independent counts
  above it by averaging over translations and dilations, then use
  common-point comparisons at the remaining height.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/_proof

***

For [[theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/_index|L16158]] let $J_n$ count odd departures
in the first $n$ steps. Write $\mathcal G=2^{\mathbb Z}3^{\mathbb Z}$
and $\mathcal M(z)=z\operatorname{diag}(\mu)+(1-z)\mu\otimes\mu$.
All logs are binary except $\ln$. Constants may depend on the
fixed compact interval of multipliers. We use the rational
Subspace Theorem as specified on the card.

## 1. Inputs and samplers

The natural law in
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
applies to finite $F$. Subtraction gives the same limit in
total variation on any octave tending to infinity. A real
uniform sample rounded down has the same property by the
endpoint error. Marks in the statement are functions of the
label, since they are constant up to the first visit and
constant along avoiding paths that meet.

We use the following estimate of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
For $x$ uniform on $2^l$ consecutive integers and $y=3^d x+I$
with $d\ge0$ integral, $I$ integral and both starts positive,
the probability that
$$
 (T^l x,J_l(x))\ne(T^l y,J_l(y)+d)
$$
is at most
$$
 \frac{C}{\sqrt l}\left(1+d+
        \sqrt{\ln(2+|I|/(1+3^d))}\right).                         \tag{1}
$$
Include the identity by zero failure. This event depends only
on the $l$ low bits of $x$. Adding $2^l u$ preserves those
departures and adds $3^{J_l(x)}u$ to the final site, so the
two site increments coincide whenever the counts match as
required. Thus (1) also works for permuted uniform low bits.
In a long interval partial blocks cost at most twice the block
length divided by the interval length, with unit endpoints
also allowed for real sampling. Whenever all sites traversed
before comparison exceed $\max(F\cup\{0\})$, meeting preserves
labels. We use $T^l x\ge2^{-l}x$ to check this.

Passing from $\lfloor XrU\rfloor$ to $\lfloor r\lfloor XU\rfloor\rfloor$
changes that site by one of a bounded number of shifts. Sum
(1) over them at $l=\lfloor B/4\rfloor$ on the whole second
octave, without conditioning on which shift occurred. The
cost is $o(1)$ and all sites stay high. Completing the first
octave's endpoint bins costs $O(1/X)$. We henceforth prove
the real-sampling assertion.

Set $A(s)=(2/\pi)\arcsin\sqrt{s}$. Centered intervals have
maximal probability among translates under a centered
Gaussian, by symmetry and monotonicity of its density.
Integrate the level sets of the complementary error function
to see that $P(s,t)\le P(s,0)$. For independent standard
normals $G_1,G_2$,
$$
 P(s,0)=\Pr\{|G_1|>\sqrt{(1-s)/s}\,|G_2|\}=A(s)
$$
by the angular measure for $s>0$. This proves continuity even
at zero. Also $P(1,t)=\operatorname{erfc}(\gamma^{3/2}|t|)$.
The bounded variance inside the absolute value and the lower
bound $\sqrt{\gamma/s}\ge\sqrt\gamma$ show uniform decay as
$|t|\to\infty$.

## 2. Picking the stopping height

It suffices to obtain the claimed vanishing error along a
further subsequence of every sequence $B\to\infty$ and
admissible $r=r_B$. Take a diagonal subsequence on which
$$
 u_j=\lim_B\max_{1\le q\le 2^{B/j},\,p\in\mathbb Z}
                    s_B(r,p/q)
$$
exists for every positive integer $j$. Put $s=\inf_j u_j$.
These limits decrease to $s$. Every sequence of rationals
of denominator $2^{o(B)}$ has upper limiting exponent at
most $s$, even on further subsequences. If $s>0$, take
$j\to\infty$ slowly enough that the current maximum differs
from $u_j$ by $o(1)$. The maximizing reduced fractions
$R_B$ are eventually positive with numerator and denominator
$2^{o(B)}$ and exponent tending to $s$. Any other such
approximation of exponent bounded away from zero equals
$R_B$ eventually, since distinct rationals with those
denominators are separated by at least $2^{-o(B)}$.

For $s<1$ fix $0<\epsilon<1-s$, and set $h=s+\epsilon$.
There are reduced fractions $P_0/Q$ with
$$
 2^{\delta B}<Q\le 2^{(s+\epsilon/2)B},\qquad
                    |r-P_0/Q|\le Q^{-2}                           \tag{2}
$$
for some fixed $\delta>0$. Put $M=\lfloor2^{(s+\epsilon/2)B}\rfloor$
and pigeonhole the fractional parts of $kr$, $0\le k\le M$,
into $M$ equal intervals. This gives error at most $1/(QM)$
after reduction. A fixed $j$ with $u_j<s+\epsilon/3$ excludes
$Q\le2^{B/j}$ eventually. Take $\delta=1/j$.

## 3. A block with two independent counts

Choose a fixed integer $m$ so large that the largest even
$n\le(1-h)B/(\gamma m)$ satisfies
$100n<\min(\delta,\epsilon/2,h)B$. Thus $n\asymp B$, with
constants here allowed to depend on the fixed choices.
We show that, up to $o(1)$ in total variation, labels at
$$
 \lfloor2^v3^{d_1}U\rfloor,\qquad
 \lfloor2^v r3^{d_2}U\rfloor
$$
can be sampled by decreasing $v$ by $\gamma n$, adding
independent $\operatorname{Bin}(n,1/2)-n/2$ to the integer
$d_i$, and drawing a fresh common $U$ independently. We take
$hB\le v\le B$, $|d_i|\le n^{0.60}$.

Let $p=\min_i d_i$, $b_i=d_i-p$, $t=2^v3^p U$, $a_1=3^{b_1}$,
$a_2=r3^{b_2}$. Thus $t$ ranges over an interval of length
$H=2^{v+O(n^{0.60})}$. Write $N=2^n$. For a fair residue
modulo $N$ the $n$ departure bits are independent fair bits.
Indeed each departure fixes one bit and the remaining
quotient still has odd slope. This also proves periodicity
of $J_n$ with period $N$, using $T(0)=0$ for residues.

Round a count down on a mesh of spacing $\lceil n^{0.49}\rceil$
based at $n/2$ within distance $n^{0.51}$ of the center,
sending counts outside this window to the center. For large
$n$ the results lie in $[0,n]$. There are $O(n^{0.02})$
choices. Divide the line into bins of length
$L=2^{\gamma n+2n^{0.8}}$. The next goal is to replace the
two rounded counts at $\lfloor a_i t\rfloor$ by independently
rounded fair binomials, independent of the bin of $t$.

### Separation from the bin

Fix one rounded value per row. Write $g_i(z)$ for the
corresponding indicator at $\lfloor z\rfloor$, periodic
modulo $N$, and $\bar g_i$ for its period mean. Test the
difference
$$
 g_1(a_1t)g_2(a_2t)-\bar g_1\bar g_2
$$
against any binwise constant weight of modulus at most one.
For any $0\le j<J=\lfloor n^{1/4}\rfloor$ we can replace
$a_2$ by $3^j a_2$ in this test at cost $O(n^{-1/4})$.
Condition on the fractional part of $a_2t$ and use (1) with
$l=n$, $d=j$ and intercept between $0$ and $3^j-1$.
Endpoints cost $O(N/(a_2H))$. On agreement the count
decreases by $j$. Each fixed rounded event is a union of
at most three count intervals, so crossing a boundary costs
$O((1+j)/\sqrt n)$ by the largest binomial atom.

For each such $j$ average the changed difference over
translations $t\mapsto t+u$ with $0\le u\le D=2^{\gamma n+1.5n^{0.8}}$,
leaving the weight fixed. This changes the integral mean
by $O(D/L+D/H)$ by translation of the weight and endpoints.
Bound the new mean by the square root of the second moment
of the translated average, without the weight. Average these
bounds over $j$ using Cauchy–Schwarz.

In each second moment the phases $(a_1t,3^ja_2t)$ modulo
$N$ can be replaced by independent uniform circle points
at cost
$$
 O(NQ/H+N3^{b_2+j}/Q).                                           \tag{3}
$$
To see this, fix the two translations in the expanded square
and write $t=N(l+\phi)$, $0\le\phi<1$. Use complete blocks of
$Q$ consecutive whole cells in $l$, discarding the ends at
cost $O(NQ/H)$. At fixed $\phi$ the first phase is fixed.
The second, in units of one circumference, has step
$A_0r$, $A_0=3^{b_2+j}$. In each block keep the initial phase
and use step $A_0P_0/Q$. The displacement is at most $A_0/Q$
by (2). The resulting grid, with equal multiplicities,
has spacing $\gcd(A_0,Q)/Q\le A_0/Q$. Hence the original
points have interval discrepancy $O(A_0/Q)$. The test in
this phase is bounded and piecewise constant on $O(N)$ arcs,
even with both translations. Integration in $\phi$ makes
the first phase uniform since $a_1$ is a positive integer.
This proves (3). Both errors decay exponentially by the
choice of $n$ and (2).

For the independent circles use Fourier coefficients with
probability normalization. The manuscript
`paper/parts/p02_two_starts/shifts_and_residues.tex`,
“Low frequencies of joint counts” (`prop_low_frequency_mass`),
gives for even $n$ and any test $|\psi|\le1$ of $J_n$
on uniform residues
$$
 \sum_{0<|k|/N\le2^{-\gamma n-n^{0.8}}}
           |\widehat{\psi(J_n)}(k)|^2\ll n^{-8}.                  \tag{4}
$$
Use two copies with odd slope one, zero exponents and
intercepts, ignoring the second copy, and exponent eight
in that proposition. This is a statement-level input.
For $g_i$ on the real circle each discrete coefficient
at these frequencies acquires a factor of modulus at most
one by averaging over a unit cell.

On the product circle the origin cancels. A frequency pair
$(k_1,k_2)$ has squared coefficient
$|\widehat g_1(k_1)\widehat g_2(k_2)|^2$ before translation.
Those involving a nonzero low frequency cost $O(n^{-8})$
by (4) and Parseval. For each other nonzero pair put
$$
 \omega=a_1 k_1/N+3^j a_2 k_2/N .
$$
Its modulus is at least a quarter of the larger summand
in modulus except for at most one $j$. Indeed near
cancellation requires their magnitude ratio in $(3/4,4/3)$
and this ratio changes by a factor three. Off the exception
$D|\omega|\gg 2^{0.5n^{0.8}}$, since both speeds have fixed
positive lower bounds. Translation multiplies by a factor
bounded by $\min(1,1/(D|\omega|))$, read as one at zero.
The squared coefficients sum to at most one, independently
of $j$. Thus the averaged second moment is $O(n^{-1/4})$.

The tested error is $O(n^{-1/8})$ per pair. Taking the
sign on each bin and summing over $O(n^{0.04})$ pairs proves
the desired total variation comparison.

### Recovering the labels

First, for either row $y=a_i t$, let $H_0=J_n(\lfloor y\rfloor)$
and $R$ its rounded value. Replace the row by
$\lfloor 3^R2^{-n}y\rfloor$ at label cost $O(n^{-0.01})$.
Here is a direct comparison. Condition on the fractional
part of $y$ and use complete blocks of $2^{n+l}$ integers,
$l=\lfloor v/4\rfloor$, at exponentially small endpoint cost.
Fix the first $n$ low bits. Then
$$
 T^n\lfloor y\rfloor=3^{H_0}2^{-n}\lfloor y\rfloor+U_n,\qquad
 \lfloor 3^R2^{-n}y\rfloor
$$
are affine in the unread quotient with slopes $3^{H_0},3^R$.
The additive part $U_n$ depends only on the fixed bits.
With $d=|H_0-R|$ the larger-slope site equals $3^d$ times
the smaller-slope site plus an integer $I$, where
$$
 |I|/(1+3^d)\le 1+U_n+3^{H_0}2^{-n}.
$$
This follows by subtracting the two expressions after
matching slopes. The smaller slope is odd, so (1) applies.
Under the fair bits $\mathbb E U_n=n/4$, since a new fair
departure bit $e$ sends $U$ to $3^e U/2+e/2$, starting at
zero. Also $\mathbb E3^{H_0}2^{-n}=1$ and
$\mathbb E d=O(n^{0.49})$ by the binomial tail bound.
Jensen's inequality gives the claimed cost. The log heights
through the comparison are at least $v-n-l-O(n^{0.60})$.

Next, retain the rounded pair and draw $t'$ independently
given the bin, uniformly in that bin, ignoring the counts.
Discard partial endpoint bins at cost $O(L/H)$. To justify
using $t'$ for the new floors, fix a possible rounded pair.
In either row the map $t\mapsto 3^R2^{-n}a_i t$ has image
length $H_i$ and image bin length $L_i$ with
$$
 H_i=2^{v-\gamma n+O(n^{0.60})},\qquad
 L_i=2^{2n^{0.8}+O(n^{0.60})}.
$$
In the original probability space, including the event of
this pair, each ordered pair of floors has mass at most
$1/(H_i L_i)$. Drop the event to bound the integral over
the original floor cell, then bound the conditional mass
of the second cell. The shift is at most $L_i+1$ in modulus.
For each shift apply (1) on the whole range with $d=0$
and the same $l$. Summing over $O(L_i)$ shifts costs
$O(n^{-0.1})$ per pair including endpoints, since
$\sqrt{\ln(2+L_i)}/\sqrt l=O(n^{-0.1})$. Summing over
the rounded pairs still gives $o(1)$. These comparisons
also stay above $F$.

We can now replace the rounded pair by the independent
rounded binomials using the bin law just proved. Thus $t'$
is a fresh uniform point independent of the counts, up to
the discarded ends. Restore exact binomial counts in the
exponents. For fixed counts in the window compare the two
floors using (1) on the smaller real argument, conditioning
on its fractional part. The exponent difference is at most
$\lceil n^{0.49}\rceil$ and the normalized intercept at most
one. This costs $O(n^{-0.01})$, with exponentially small
endpoint errors. Counts outside the window cost $o(1)$.
This proves the block assertion.

After $m$ such blocks the new exponents stay within
$n^{0.60}$ at all block starts except with probability
$o(1)$ by the fair binomial tails, since $m$ is fixed.
Adding the errors by conditioning at each step gives the
ordered labels, to $o(1)$ in total variation, at
$$
 \lfloor2^w3^{D_1}U\rfloor,\qquad
 \lfloor2^wr3^{D_2}U\rfloor,\qquad
 w=B-\gamma mn=hB+O_m(1),                                     \tag{5}
$$
with fresh common $U$ independent of the two independent
$D_i\sim\operatorname{Bin}(mn,1/2)-mn/2$.

## 4. Terminal laws

We take the common-point, rational and affine assertions of
[[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]]
with its defect set equal to $F$ and its rule equal to $T$.
In the common-point assertion the starts have real arguments
$2^zU$ and $2^{z+l-\theta k}U$ for integers $l\ge0,k$.
If $l=o(z)$ and $l/2-k=O(\sqrt z)$ the label law is
$$
 \mathcal M\left(\operatorname{erfc}
               \left(\sqrt{\gamma/z}\,|l/2-k|\right)\right)+o(1)
 \quad\text{in total variation}.                                 \tag{6}
$$
Indeed take a subsequential limit of $(l/2-k)/\sqrt z$
and use shared depth infinity. L15458 gives a product
measure times the failure probability on failure, and
equal labels except for $o(1)$ on success. Subtraction from
the first marginal $\mu+o(1)$ gives the indicated diagonal
measure. This proves (6) along every such sequence.

### Zero approximation exponent

Take $s=0$, $h=\epsilon$, and center an indicator $f$
of a single label by its $\mu$ mean. Given $U$, average
$f$ at the first row of (5) over $D_1$, obtaining $g(U)$.
Its squared $L^2$ norm is the expected product with an
independent copy $D'_1$ using the same $U$. Apply (6) at
$z=w+\theta D_1$, $l=0$, $k=D_1-D'_1$ on bounded sets
of $D_1/\sqrt B,D'_1/\sqrt B$. The error is uniform there
by subsequences. The difference divided by $\sqrt B$ tends
in law to a centered normal of variance $(1-h)/(2\gamma)$
by the binomial central limit theorem. Consequently, by
tightness and boundedness,
$$
 \lim_B \|g\|_2^2=\operatorname{Var}_\mu(f)P(h,0).
$$
This tends to zero as $h\downarrow0$. Conditional independence
in (5) and Cauchy–Schwarz now give the product limit for
each pair of labels, since the second averaged indicator
is bounded by one and the original marginals tend to $\mu$.
Tightness of both marginals upgrades this to total variation.

### Positive approximation exponent

For $s=1$ use (5) with $h=1,\epsilon=0,w=B,D_i=0$, omitting
the blocks. In all cases $s>0$ replace $r$ in (5) by $R_B$
at label cost
$$
                     O(\sqrt{\epsilon/s})+o(1).                  \tag{7}
$$
Restrict to $|D_i|\le B^{0.60}$ at cost $o(1)$. The original
second real argument $y$ ranges over an octave of length
$2^{hB+o(B)}$. The change $\Delta=(R_B/r-1)y$ is at most
$2^{\epsilon B+o(B)}$ in modulus. Partition this octave into
intervals of constant $\lfloor\Delta\rfloor$. In each, compare
both possible integer shifts on the full interval by (1)
with $d=0$, $l=\lfloor sB/4\rfloor$. The uncovered fraction
is $O(2^{(\epsilon+s/4-h)B+o(B)})$ and all paths stay high.
The logarithmic term of (1) gives (7).

Pass to a subsequence on which $R_B$ always lies in
$\mathcal G$ or always outside it. In the latter case, for
fixed typical counts the ratio $R_B3^{D_2-D_1}$ is outside
$\mathcal G$ with numerator and denominator $2^{o(B)}$.
To apply the rational assertion to real floors, orient the
pair so the reduced ratio $p/q$ has odd numerator. Both log
heights are $hB+o(B)$. Condition on the fractional part
$\phi$ of the first real argument and on the residue $i$
modulo $q$ of its floor. The floors are
$$
 qv+i,\qquad pv+\lfloor p(i+\phi)/q\rfloor
$$
with $v$ uniform on $2^{hB+o(B)}$ consecutive integers.
Omitting $\phi$ in the second floor changes its intercept
by $2^{o(B)}$ at most. Apply (1) to the second row with
$d=0$, $l=\lfloor hB/4\rfloor$, using oddness of $p$.
Both starts stay above $F$ and the error is $o(1)$.
Unconditioning leaves an integer first octave up to its
endpoint error. Thus L15458 for the floor of a rational
multiple gives the product limit, uniformly along the
admissible sequences.

Now take $R_B=2^a3^b$. Its height and bounded size away
from zero give $|a|+|b|=o(B)$ and $a+\theta b=O(1)$. Pass
to a limit $b/\sqrt B\to t$ in the extended real line.
Orient the rows so the power of two is nonnegative. The
parameters in (6) are $z=hB+o(B)$ and, up to simultaneous sign,
$$
 l=a,\qquad k=-(b+D_2-D_1),\qquad
 l/2-k=\gamma b+D_2-D_1+O(1).
$$
For finite $t$ apply (6) again on compact sets of the
normalized counts. The binomial limit used at $s=0$ gives
$\mathcal M(P(h,t))$, with zero normal displacement for $h=1$.

For infinite $|t|$ we need the product law when
$l+|k|=o(B)$, $|l/2-k|/\sqrt B\to\infty$. We derive it
from the affine assertion so that (6) is used only in its
bounded range. Set $k_\pm=\max(\pm k,0)$ and write
$2^zU=3^{k_+}(v+\phi)$, $0\le\phi<1$. On complete cells
$v$ is uniform on consecutive integers independently of
$\phi$, losing $2^{-hB+o(B)}$ at the ends. Put
$u=\lfloor 2^l3^{k_-}\phi\rfloor$, $J=J_l(u)$. The low
$l$ bits of $u$ are uniform, hence $J$ is fair binomial
with $l$ trials. After $l$ steps in the second row the sites
for comparison are
$$
 3^{k_+}v+\lfloor3^{k_+}\phi\rfloor,\qquad
 3^{k_-+J}v+T^l u .
$$
The second path stayed high, since $l=o(B)$. The exponent
gap $d=|J-k|$ satisfies $d/\sqrt B\to\infty$ in probability
by $\operatorname{Var} J=l/4=o(B)$. At fixed $\phi$ the
smaller-slope site $x$ is uniform on one ternary class of
exponent $o(B)$ in an octave of log height $hB+o(B)$, up
to exponentially small ends. Indeed the range of $v$ comes
from the octave divided by $3^{k_+}$, and both intercepts
are $2^{o(B)}$ in magnitude at most, by $T(u)\le 2u$ for
nonnegative integers. The other site equals $3^d x+I$
with $\log(2+|I|)=o(B)$. L15458 for these affine pairs gives
product labels whenever $d/\sqrt B\to\infty$. Its distance
$L(d,I)$ is at least $d$ by Jensen's inequality and equal
mean counts for the two fair rows, so its failure probability
tends to one. This applies after averaging over $\phi$ by
restricting to $d\ge |l/2-k|/2$, an event of probability
tending to one. Tightness of the normalized $D_i$ gives the
product limit after averaging over them as well.

Finally let $\epsilon\downarrow0$ in (7) when $s<1$. This
gives the weight $P(s,t)$ in the group case, read as zero
at infinity, and zero in the other cases. Any term of
$C_B(r)$ bounded away from zero requires $|b|=O(\sqrt B)$
and exponent bounded away from zero by Section 1. Then
$a+\theta b=O(1)$, so the height is $2^{O(\sqrt B)}$.
Section 2 excludes this at $s=0$ and otherwise forces the
term to use $R_B$. Thus the supremum has exactly the same
subsequential limit. This proves uniformity of the law.

## 5. Correlation and additive consequences

Take expectations of the bounded mark and its products.
The marginals give the natural mean and second moment up to
$o(1)$, and the joint law gives $\rho_B(r)=C_B(r)+o(1)$
and mean squared difference $2V(1-C_B(r))+o(1)$, uniformly.
For $\rho_B\ge p-o(1)$ take a term within $o(1)$ of the
supremum. Section 1 bounds $|b|/\sqrt B$ in terms of $p$
and gives $s_B\ge A^{-1}(p)-o(1)$. At $p=1$ continuity and
$P(1,t)<1$ for $t\ne0$ force $b=o(\sqrt B)$ and prove the
converse. For $r=1+X^{-u}$, $0<u<1$, the approximant one
has exponent $u$ and rational separation excludes every
competing term bounded away from zero.

A fixed rational outside $\mathcal G$ is separated from every
such candidate by $2^{-O(\sqrt B)}$. For a fixed irrational
of finite irrationality exponent the same lower bound follows
by applying any larger fixed exponent to the candidate
denominator. For an arbitrary fixed irrational take reduced
$p_0/q_0$ with $|r-p_0/q_0|<1/q_0^2$, $q_0\to\infty$,
by the pigeonhole argument of Section 2, and put
$B=(\log q_0)^{3/2}$. Every candidate of nonvanishing weight
has denominator $q_0^{o(1)}$ and thus distance at least
$q_0^{-1-o(1)}$ from $p_0/q_0$, ruling out such weight.
This proves the liminf since the profile is nonnegative.

The group is dense by irrationality of $\theta$. Indeed
pigeonholing multiples gives nonzero elements of
$\mathbb Z+\theta\mathbb Z$ arbitrarily close to zero,
whose multiples suffice. Choose nested nondegenerate closed
intervals inside $(1,2)$, each centered at a group element
$2^{a_i}3^{b_i}$, of radius at most $2^{-i(1+b_i^2)}$ and
avoiding the first $i$ positive rationals in an enumeration.
The limiting irrational has limsup one by the criterion
at $B=i(1+b_i^2)$.

Write $\sigma=A^{-1}(p)$. In a fixed positive compact
interval the qualifying multipliers are covered by
$O(\sqrt B)$ intervals of radius $X^{-\sigma+o(1)}$, since
each possible $b$ leaves only boundedly many $a$. For
$p<1$ take a fixed group element in the interior and
$0<\eta<1-\sigma$. Its entire $X^{-\sigma-\eta}$ neighborhood
qualifies eventually for the exact threshold $p$, by
continuity and strict increase of $A$. This proves the
measure assertion by letting $\eta$ decrease. The threshold
sets are measurable, for the real sampler by integration of
bounded measurable functions and for integer sampling by
finite sums. For all $B\in[j,j+1)$ use the same group centers
with exponent bounds at $j+1$ and radii $2^{-j\sigma/2}$
for large $j$. Their diameter costs summed over $j$ converge
at every positive dimension. Countably many positive rational
thresholds and compact intervals suffice for the limsup set.

For the spacing assertion choose one approximant $q_r$ at
each retained multiplier, with the bounds just proved.
Spacing makes them distinct. Their interval still has ratio
less than two, so all $b_r$ are distinct, proving the size
bound. Their denominators divide one $6^{\lceil K\sqrt B\rceil}$
for a fixed $K$ depending only on $p,c,C$. In any stated
combination of the $q_r$, the nonzero term of lowest
$3$-adic valuation is unique, since its coefficient is a
unit at three. The sum is therefore nonzero with magnitude
at least $6^{-\lceil K\sqrt B\rceil}$. The perturbation
$O(\sqrt B)X^{-\sigma+o(1)}$ gives the claimed bound.

In a progression, $N=O(X^{\sigma-\delta})$. For retained
indices $i,j,k$ the linear relation with coefficients
$j-k,k-i,i-j$ persists exactly on the approximants. Its error
is at most $O(N)X^{-\sigma+o(1)}$, smaller than the common
denominator bound. With at least two retained positions the
approximants thus lie at these indices on one progression
of nonzero rational step $d$. Choose $i$ with largest $b_i$.
For every other retained $j$ the valuations
$v_3(i-j)=b_j-v_3(d)$ are distinct integers from zero
through $\lfloor\log_3(N-1)\rfloor$, proving the bound.
For three positions a minimum above $A(u)$ along a subsequence
would allow $p>A(u)$ and $0<\delta<\sigma-u$ with all three
retained, impossible. For $0<u<1$ use $1,1+X^{-u},1+2X^{-u}$
to attain the bound by rational separation as before. At
$u=0$ use $1,11/10,6/5$ and the fixed rational assertion.
