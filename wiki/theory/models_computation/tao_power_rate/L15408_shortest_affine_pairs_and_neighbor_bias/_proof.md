---
name: theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/_proof
desc: |
  Locate the last possible state before agreement and use
  an eleven-step triple for strictness. After one odd-center
  step the two directional costs add to twice the translation
  length. Three separated records have smaller probability.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/_index|L15408]]. Use the metric,
pair restart, and departure identity of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Section 1]].
Sections 1–2 are on fair binary inputs. Section 3 uses L14401
for the two affine pairs and L15410 for the integer family,
Section 4 uses L15413 for individual lengths and L13795 for
positivity. The comparison at primes is conditional in Section 5.

## 1. The minimum and the two directions

Let $T(2x)=x,\ T(2x+1)=3x+2$ and let $J_t$ count odd inputs
before $t$. At a prefix order the sites by adjusted count, so
the lower site is Haar $u$ and the higher is $3^d u+b$ with
initial counts $0,d$, $d\ge0$, $b\in\mathbb Z[1/3]$.
Write $\psi(d,b)$ for the limiting mean absolute difference
of adjusted counts and $L(b)=\psi(0,b)$. At ties one may
exchange the sites. Conditioning on the lower parity gives
the mean of the two child distances. Substitution of $2z$ and
$2z+1$ and reordering gives the following states.

| State | Even | Odd |
|---|---|---|
| $(0,1)$ | $(1,2)$ | $(1,-1)$ |
| $(1,2)$ | $(1,1)$ | $(1,2)$ |
| $(1,1)$ | $(2,2)$ | $(0,0)$ |
| $(1,0)$ | $(1,0)$ | $(1,-1)$ |
| $(1,-1)$ | $(2,-1)$ | $(0,-1)$ |
| $(2,2)$ | $(2,1)$ | $(2,-1)$ |
| $(2,1)$ | $(3,2)$ | $(1,-1)$ |

Put $A=\psi(1,-1)=\psi(1,0)$ and $C=\psi(1,2)=\psi(1,1)$.
Then $2L(1)=A+C$. At an odd shift $b$ from a tie the children
have degree one and intercepts $(1+3b)/2,(1-3b)/2$, so
$L(1/3)=(A+C)/2$ as well.

Only $(1,1)$ can reach the identity in a single step from a
nonidentity state. At gap zero a nonzero shift cannot vanish on
equal parities, while unequal parities move away from a tie. At
gap one only an odd lower site and even higher site can close
the gap, giving intercept $(b-1)/2$. Larger gaps cannot close
in one step. By almost sure coalescence the first visit to
$(1,1)$ is finite almost surely from every nonidentity state.
Let $M$ count departures from zero strictly before this visit.
The expected total departures are $\psi(d,b)-d$. Starting at
the visit the remaining expected departures are $C-1$, by
conditioning on each possible finite prefix there. Hence
$$
 \psi(d,b)=C+d-1+\mathbb E M .
 \tag{1}
$$
This splits a nonnegative count and requires no equality for
the stopped distance. At gap zero $M\ge1$. Thus every nonzero
distance is at least $C$.

For gap one any odd $b\ne1$ has a gap-two child of length at
least $C+1$ and no absorbed child, so has length above $C$.
For nonzero even $b$ follow even lower inputs, halving $b$
until it becomes odd. This excludes all remaining values except
powers $b=2^e$, $e\ge1$. For $e\ge2$ an odd lower input gives
the odd intercept $3\cdot2^{e-1}-1>1$. The state $(1,0)$ has
the child $(1,-1)$. At gap zero first halve along even inputs
until $b$ is odd. The two children above have intercepts summing
to one, so at least one lies outside $\{1,2\}$. Each prescribed
finite path has positive probability, and intermediate siblings
in these exclusions are nonabsorbed. Higher gaps are excluded
by (1). Inverting handles negative degrees. This proves the
minimum and classifies all minimizers.

The table yields
$$
 \psi(2,2)=2C,\quad \psi(2,-1)=2A-L(1),\quad
 2\psi(2,1)=9C-3A,\quad \psi(3,2)=9C-4A .
$$
The last is at least $C+2$ by (1), hence $A\le2C-1/2$.

For the opposite bound start at $u,3u,9u+1$ with counts $0,1,2$.
Their consecutive distances are $A,C$ since $3u$ is Haar.
At each date subtract the absolute difference of endpoint
counts from the sum of the two adjacent absolute differences,
using adjusted counts throughout. This excess is nonnegative
and its mean tends to $A+C-\psi(2,1)$. For
$u=948+2048w$ the sites after eleven steps are
$$
 (38+3^4w,\quad338+3^6w,\quad38+3^4w)
$$
with adjusted counts $(4,6,4)$. The endpoints agree thereafter.
The conditional limiting excess is $2\psi(2,-4)$ because the
common endpoint is Haar and $338-9\cdot38=-4$. This residue
class contributes at least $2(C+1)/2048$ by (1). Thus
$$
 5A-7C\ge (C+1)/512,\qquad
 \frac75<\frac AC<2,\qquad
 \frac76<\frac A{L(1)}<\frac43,\qquad
 \frac13<\frac{A-C}{L(1)}<\frac23 .
 \tag{2}
$$

## 2. Extensions of the metric

Write $G$ for the group of these affine maps with arbitrary
integral degree, and $M$ here for the monoid of nonnegative
degrees and integral intercepts. Let $w(g)$ be the infimum
of the sums of $\psi$ over words in $MM^{-1}$ representing
$g$. These letters generate $G$, since for $s(x)=x+1$ and
$t(x)=3x$ we have $(a,n/3^b)=t^{-b}s^nt^{a+b}$.
Reversing and inverting words gives symmetry and concatenation
gives subadditivity. By the triangle inequality $w\ge\psi$,
with equality on each letter. Thus $w(gh^{-1})$ is a
right-invariant metric agreeing with the original on
$M\times M$.

A letter of degree zero has integral intercept. Hence translation
by $1/3$ requires at least two nonidentity letters and has
$w\ge2C$. Its original length $(A+C)/2$ is strictly smaller.
The length $\max(\psi,\min(w,2C))$ is again symmetric and
subadditive by the triangle inequality for truncation and
maximum. Convex combinations of this length with $\psi$,
with weight $\lambda>0$ on the maximum, give distinct metrics
agreeing on the monoid. Their uniform difference from the
original is at most $2C\lambda$, and domination of $\psi$
gives finite balls by L15406. They change the length of
translation by $1/3$ while preserving the lengths of its two
children, so each violates that particular restart equation.

## 3. The three records at an odd center

Now let $x$ be uniform on odd integers in $(X,2X]$. Write
$B=\log_2 X$, $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$N=\lfloor B/\gamma\rfloor$ and $m=\lfloor(B-B^{0.90})/\gamma\rfloor$.
For a positive odd integer $k$ with $\log_2 k=o(B)$ consider
$y_-=x-k,y_0=x,y_+=x+k$. Take $x=2z+k$. One step gives
$$
 z,\quad 3z+(3k+1)/2,\quad z+k
$$
with odd counts $0,1,0$. The right comparison uses lower site
$z+k$ and intercept $(1-3k)/2$. Put
$$
 A_\pm(k)=\psi(1,(1\mp3k)/2),\qquad
 u=\frac{L(k)}{\sqrt{\pi N}} .
$$
The two adjacent constants sum to $2L(k)$ by the odd-shift
restart. The outer constant is $L(k)$. Also
$$
 |A_+(k)-A_-(k)|\le2\psi(1,0)+L(1).
 \tag{3}
$$
Indeed $\psi(1,b)$ differs from $L(b)$ by at most $\psi(1,0)$
by composing on the right with $(1,0)$ or its inverse, and the
two intercepts sum to one. Use $L(-b)=L(b)$ and the triangle
inequality. Thus $A_\pm(k)/L(k)\to1$ if $k\to\infty$, by
properness. At $k=1$ these constants are $A,C$ respectively.

For permanent disagreement use
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
at the three affine pairs just identified. The degree is zero
or one, all intercepts are integral with logarithmic magnitude
$o(B)$, and the empty finite target set gives component labels.
The pair bound in L15406 gives $L(k)=o(\sqrt N)$, so all three
error functions linearize. Subtract the initial segments at
$X$ and $X/2$ for the lower input. Changing endpoints, discarding
possible nonpositive starts, and shifting to the actual octave
cost $O((1+k)/X)=o(u)$ since $L(k)\ge1$. The two logarithms
of the segment endpoints differ by one, so both relative main
terms have the same leading constant. Consequently the three
permanent disagreement probabilities, ordered as right, left,
and outer, are
$$
 \frac{2}{\sqrt{\pi N}}\big(A_+(k),A_-(k),L(k)\big)+o(u).
 \tag{4}
$$
The same formula for a pair with its two labels tested against
any bounded function of magnitude at most one multiplies the
main term by the expectation under two independent natural
component labels. The total variation error is $o(u)$ before
normalizing by the pair probability. Here and below use the
finite-place rational Subspace Theorem for the label and family
laws.

Use [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]] first on all integer
starts at shifts $0,k,2k$. This is the bounded family range.
Its constant is $L(k)+L(2k)/2\le2L(k)$, since the range of
three real numbers is half the sum of the three pairwise
absolute differences. Thus at $m$ the probability of three
distinct site and count records is $o(u)$. For each of the
three pairs the probability of survival to $m$ followed by
finite agreement is $o(u)$, by subtracting the two asymptotics
at $m$ and infinity. Restricting to the desired parity costs
a bounded factor for these errors and moving the endpoints
costs $O((1+k)/X)$. Agreement persists. Thus the partitions at
$N$ and under eventual agreement differ with probability $o(u)$,
and three distinct classes have probability $o(u)$ for both.

For either partition let $B_{ij}$ indicate different classes,
$F$ three distinct classes, $S$ at least two classes, and $I_i$
the event that the two other indices agree and differ from $i$.
The identities
$$
 2\mathbf1_S=B_{-0}+B_{0+}+B_{-+}-\mathbf1_F,\qquad
 2\mathbf1_{I_0}=B_{-0}+B_{0+}-B_{-+}-\mathbf1_F
$$
and their permutations give
$$
 \Pr(S)\sim3u,\quad\Pr(I_0\mid S)\to1/3,\quad
 \Pr(I_\pm\mid S)=\frac{2A_\pm(k)/L(k)-1}{3}+o(1).
 \tag{5}
$$
At $k=1$ the two limiting fractions lie in $(4/9,5/9)$ and
$(1/9,2/9)$ respectively by (2). At $k\to\infty$ both tend to
$1/3$ by (3). For $k=1$ comparison with the unrestricted
integer pair at shift one also gives a right disagreement
ratio tending to $A/L(1)$ by L14401.

## 4. Binary lengths and a single bit

For positive $y$ write
$$
 \mathcal R(y)=3y+2^{v_2(y)},\qquad
 \ell_j(y)=\lfloor\log_2\mathcal R^j(y)\rfloor,\qquad
 H_X(y)=\mathbf1_{\{20\ell_N(y)\ge39N\}}.
$$
For $j\ge J_t(y)$ we have
$$
 \mathcal R^j(y)=2^t\mathcal R^{j-J_t(y)}(T^t y).
 \tag{6}
$$
At an even step use homogeneity under powers of two and at an
odd step use $\mathcal R(y)=2Ty$. Iterate to obtain (6). Hence
agreement of the site and odd count by date $N$ makes the
lengths at index $N$ equal. Also $\mathcal R(y)\le4y$ gives
a uniform bound on $\ell_N(y)/N$ for the rows under study.

Write $C(y)$ for the component under meeting at possibly
different dates and $d_E$ for the natural density of a component
$E$. Put $d=d_{C(1)}$. On a cycle with shortest shortcut lap
of length $p_E$ containing $q_E$ odd steps put
$a_E=(p_E/q_E-\theta)/(2\gamma)$ and set $a_E=0$ on escape.
By [[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]] at index $N$, on pair
survival to $m$ each row has
$$
 \ell_N(y)/N=2-\gamma+\gamma a_{C(y)}+o_{\Pr}(1).
 \tag{7}
$$
Use this on unrestricted integers at shifts $k$ or $2k$.
The survival mass is $O(u)$ by L15410, so the error at any
fixed positive tolerance has unconditional probability $o(u)$.
Restrict these errors by parity and move the octave endpoints
as in Section 3. For a pair $i,j$ let $P_{ij}$ be its permanent
disagreement probability. Subtract the profiles, use the bounded
length ratios, (6) on early agreements, the $o(u)$ finite tail,
and the label form of (4). This gives
$$
 \mathbb E\sqrt{\frac{|\ell_N(y_i)-\ell_N(y_j)|}{N}}
 =P_{ij}\sqrt\gamma\sum_{E,F}d_Ed_F\sqrt{|a_E-a_F|}+o(u).
 \tag{8}
$$
Indeed the square-root error at tolerance $\epsilon$ on both
lengths is at most $\sqrt{2\epsilon}$ times the survival mass
in expectation. Let $\epsilon$ decrease to zero.

The profile for the component of one is $2$. For any other
component $a_E\le\log_2(10/9)/(2\gamma)$ by the lap bound of
L15413. Thus the profile is bounded by
$2-\gamma+\tfrac12\log_2(10/9)$, which equals
$\gamma+\log_2(\sqrt{10})$ and is below
$\gamma+\log_2(10/3)<39/20$. The last inequality follows from
$10^{20}<2^{19}3^{30}$. Consequently (7) and the same error
argument give
$$
 \Pr(H_X(y_i)\ne H_X(y_j))=2d(1-d)P_{ij}+o(u).
 \tag{9}
$$
The bit version of the second partition identity in Section 3
has no term for three distinct values. A bit difference implies
$S$ at date $N$ by (6), and $S$ for the eventual partition
fails on an additional set of mass at most $o(u)$. Therefore
(4), (5), and (9) yield
$$
 \Pr(H_X(y_-)=H_X(y_+)\ne H_X(y_0)\mid S)
      \longrightarrow 2d(1-d)/3 .
 \tag{10}
$$

Put $K=2\sqrt{\gamma/\pi}\sum_{E,F} d_Ed_F\sqrt{|a_E-a_F|}$.
For unit spacing set $D_\pm(x)=\sqrt{|\ell_N(x\pm1)-\ell_N(x)|}$.
Equations (4), (8), and (9) give on odd centers
$$
 \mathbb E D_+(x)\to KA,\quad \mathbb E D_-(x)\to KC,\quad
 \sqrt N\,\Pr(H_X(x)\ne H_X(x\pm1))
 \to 4A_\pm(1)d(1-d)/\sqrt\pi .
$$
Thus $\mathbb E(D_+-D_-)\to K(A-C)$. For the alternating sum
over all integers, translating the even centers by one makes
their right variation the left variation on odd centers. The
endpoint and normalization errors are $O(\sqrt N/X)$ by the
uniform bound, so
$$
 \frac1X\sum_{X<x\le2X}(-1)^{x+1}D_+(x)\to\tfrac12 K(A-C).
 \tag{11}
$$

For any component $E$, its minimum $y$ is odd since an even
minimum would have a smaller successor. The odd part $z$ of
$3y+1$ is prime to three, belongs to $E$, and is at most $2y$.
Use [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]] at exponent zero for this
fixed target and sufficiently large $X$. All counted first visits
are in $E$, so $d_E\ge c_*/y$ where $c_*=2^{-3750000001}$.
Hence $d>0$ and $1-d>0$ if any positive start misses one.
The separated slopes then make $K>0$. Conversely, if every
positive start reaches one, the only component has density one
and $K=0$. By (2) the signed limits and (10) vanish exactly in
this case, as do both scaled mismatch limits. If the least
counterexample is $y_*$, the limit in (10) is at least
$2c_*^2/(3y_*)$.

## 5. Conditional transfer of the triple tests

Assume the prefix comparison on the card. At the indicated
prefix length $r$ let $E$ be the event that some pair still
disagrees. This is decided by $x\bmod 2^r$, since joint equality
of sites and counts for translations at a fixed date is
determined by their parity words via (1) of L15406. Under
the odd law its mass $\mu_E$ is comparable to $u$. Indeed
$r/N$ tends to a positive constant, and for fair odd inputs
the same three first-step pairs as in Section 3 admit L14401
at $r-1$ steps. Their degrees are bounded and log intercepts
are $o(r)$, so their probabilities linearize as in (4) with
$N$ replaced by $r$. Use the outer pair for a lower bound
and all three for the upper bound. The change to uniform odd
integers in the octave costs $O(2^r/X)=o(u)$ by counting each
odd residue. Thus $\mu_E\ge B^{-1}$ eventually.

The prefix event contains all the disagreement, splitting, and
isolation events at $N$ or under eventual agreement. It also
contains the bit isolation event by (6). Their indicators are
tests of the record at $n_0<N$ and the prefix. Agreement
persists, so one can decide future agreement from these records,
and (6) recovers the lengths. Hence the comparison transfers each
unnormalized mass with error $o(\mu_E)=o(u)$. In particular
the denominators in (5) and (10) have the required relative
asymptotic. This proves the conditional prime assertions.
