---
name: theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/affine_pairs
desc: |
  Track both dates and odd counts across sparse changes of the rule.
  On surviving fair pairs identify the law of the absolute gap.
  Transfer to the integers, project off the cycle, and take the
  distance from the distinguished offset.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/affine_pairs

***

We prove the affine and rational parts of [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]] using
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] for the fair tail, the delayed comparisons from
`paper/parts/p02_two_starts/pair_law.tex`, and
[separation of scales](separated_scales.md). Throughout,
$J_j$ without a superscript counts odd departures for $T$.

## 1. Labels, readings, and sparse visits

The first $T$ hit of $E$, or the tagged $T$ component on avoidance,
defines $L_E$. This label can change only at a site of $E$.
Its law through $X$ tends in total variation to $\mu$ by
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]], since in octave $a$ the square root of the defect
fraction is $O(2^{-(1-\eta)a/2})$. Subtracting two initial
segments gives the same limit on octaves. On replacing $E$ by
$E\cap[1,K]$ a label can change only if its first hit of $E$
exceeds $K$. The probability tends to zero as $K$ grows after
taking the upper limit in the height. This approximation applies
also to any marginal already shown to have the natural label law.
A label determines the $W$ component. A hit determines a common
site, and on avoidance two paths in one $T$ component meet
without encountering any change of rule. The same argument
shows that the label determines every mark invariant off $E$.

Consider either rule. On intersecting forward paths the set
$\mathcal R(x,y)$ of offsets is nonempty. Once realized, an
offset persists at every later choice of first date. Two offsets
can be compared at a common late date. A nonzero date difference
forces periodicity, and then it is a multiple of the least period
$p$, with the same multiple of the cycle odd count $q$ in the
second coordinate. Conversely each such multiple can be added
by waiting until both points are on the cycle. Thus the set is
a coset of $\Gamma_C=\mathbb Z(p,q)$, or a singleton on a
nonperiodic component where $\Gamma_C=\{0\}$. Advancing $x,y$
by dates $s,t$ with counts $A,B$ translates the set by
$(s-t,A-B)$. For a fixed reference $z_C$ in each component let
$R_C(x)$ be the offset in $\mathcal R(z_C,x)$ modulo
$\Gamma_C$. Then
$$
 \mathcal R(x,y)=R_C(y)-R_C(x),\qquad
 R_C(x)=R_C(W^s x)+(s,J_s^W(x))\pmod{\Gamma_C}
 \tag{1}
$$
on that component for rule $W$. To subtract readings choose the
same late reference date. The identical relations hold for $T$.

For any integer row of maximum atom $2^{-v+o(v)}$ and size
at most $2^{v+o(v)}$, the probability of a hit of $E$ through
$2\rho v$ dates is exponentially small in $v$. Choose a fixed
$0<\rho<1/20$ with $4(1+\eta)\rho<1-\eta$.
Indeed at date $i$ the possible sites are at most $2^{v+i+o(v)}$
in size, and each has at most $2^i$ preimages under $T^i$.
Multiply by the sparse count and the maximum atom and sum.
This bound concerns the first hit, so it protects both rules.
It applies also to shorter intervals of dates when started
afresh from a row with the stated atom and size bounds.

We need one more marginal fact for $x=\lfloor2^v U\rfloor$,
$U$ uniform on $[1,2)$. In the $T$ orbit stop at the earlier
of the first hit of $E$ and the earliest minimum date $t$
of $2^{i/16}T^i x$. Write $s$ for this stop, $z=T^s x$,
$j=J_s(x)$. Then
$$
 z=O_{\Pr}(1),\qquad s=v/\gamma+O_{\Pr}(\sqrt v),\qquad
 \theta j=s-v+O_{\Pr}(1).
 \tag{2}
$$
The minimizing site and the first-hit label are tight by
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]] and the label law. The minimizing date has the
required tightness by [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]], by domination from an initial
segment of log height $v+1$. For $i\le t$,
$T^i x\ge2^{(t-i)/16}T^t x$, so $0\le t-s\le16\log_2 z$.
The sum of $\log_2(1+1/(3T^i x))$ over odd departures before
$s$ is bounded by an absolute geometric sum. Taking logs of
the orbit formula now proves (2). Both rules share this path
through the stop. On $z\le K$ select fixed representatives of
the finitely many $R_C(z)$. Formula (1) gives a representative
of $R_C(x)$ equal to
$(v/\gamma,v/(2\gamma))+O_{\Pr}(\sqrt v)$ under either rule.

## 2. Reduction of large gaps and rational slopes

For the integer affine pair let
$P=\operatorname{erf}(L(d,I)\sqrt{\gamma/b})$ denote the
predicted failure probability. If $d/\sqrt b\to\infty$
and $d=o(b)$, write the integer affine
input in its prescribed class as $x=3^\ell m+j$ with
$0\le j<3^\ell$. Compare $x,3^dx+I$ with the two floors at
$3^\ell(m+\phi),3^{\ell+d}(m+\phi)$ for an independent uniform
$\phi\in[0,1)$. For fixed $\phi$ the shifts have size $2^{o(b)}$.
Each original slope in $m$ is odd, so the low
$\lfloor\rho b\rfloor$ bits are uniform up to exponentially
small error from endpoints. By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] each row meets its
replacement with equal count at this date except with probability
$o(1)$. Visits to $E$ cost exponentially little by Section 1.
Thus labels and both readings are preserved. The real intervals
can be completed to full octaves at exponentially small cost.
Apply [separation of scales](separated_scales.md) with base
height $b-\theta\ell$. This gives product labels and rules out
any prescribed square including the distinguished point. Here
$P\to1$ since $L(d,I)\ge d$.

For $y=\lfloor px/q\rfloor+h$ outside the multiplicative
group in the statement, fix $j=x\bmod q$ in $[0,q)$ and write
$x=qm+j$. Let $q=2^{s_1}a_1$, $p=2^{s_2}a_2$ with odd $a_i$.
The two sites are $2^{s_i}a_i m+v_i$ where
$v_1=j$, $v_2=\lfloor pj/q\rfloor+h$. Advance row $i$ for
$s_i$ dates. Its count $J_i^0$ is fixed, and the result is
$$
 c_i m+T^{s_i}v_i,\qquad c_i=a_i3^{J_i^0}.
$$
For computing intercepts alone the two parity branches make
sense on all integers. The advances avoid $E$ except with
exponentially small probability by injectivity in $m$ and
$s_i=o(b)$. Both new slopes are odd, their ratio is outside
$3^{\mathbb Z}$, and their logs and the logs of two plus the
absolute intercepts are $o(b)$. Use the same shift comparison
to floors of $c_i(m+\phi)$ at base height $b-\log_2 q$.
The translations of square centers in (1) are deterministic at
fixed $j$. Separation again proves both conclusions, uniformly
over residues.

## 3. A surviving fair gap

Now $d=O(\sqrt b)$. On fair low bits for $x$ put
$$
 D_i=d+J_i(3^dx+I)-J_i(x),\quad g_i=|D_i|,\qquad
 p_i=\Pr(\tau>i)
$$
where $\tau$ is the first simultaneous equality of the sites
and adjusted counts. Order by the adjusted counts at each
date, breaking ties consistently. The two sites have the
form $u,3^{g_i}u+I_i$ with integral $I_i$ fixed by the exposed
bits. Write $G_i=\sqrt{|I_i|/(1+3^{g_i})}$. By Section 1 of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|the fair tail proof]] and [[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]],
$$
 \mathbb E g_i\uparrow L(d,I),\qquad
 \max(1,d)\le L(d,I)\le d+C\sqrt{\ln(2+G_0^2)},\qquad
 \mathbb E G_{i+1}\le\kappa\mathbb E G_i+1
 \tag{3}
$$
with $\kappa<1$ for nonidentical maps. We use the same upper
bound at identity with $L(0,0)=0$.

Take $n\sim b/\gamma$. By [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]],
$p_n\sim\operatorname{erf}(L/\sqrt n)\asymp L/\sqrt n$.
If $d/\sqrt n\to a$, then conditional on $\tau>n$,
$$
 g_n/\sqrt n\ \Longrightarrow\ Z_a,\qquad
 f_a(z)=
 \begin{cases}
 \dfrac{e^{-(z-a)^2}-e^{-(z+a)^2}}{\sqrt\pi\,\operatorname{erf}(a)}
                   &a>0,\\
 2ze^{-z^2}         &a=0
 \end{cases}
 \quad(z>0).
 \tag{4}
$$
Indeed (3) gives tightness by the first moment, and $G_n>n^3$
has probability $O(n^{-3})$ before conditioning since
$\ln(2+|I|)=o(n)$. Given the first $n$ bits the current smaller
slope is odd in the unread quotient. Apply [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] for
$\lfloor vn\rfloor$ further dates, $v>0$, on a compact range
of $g_n/\sqrt n$ with $G_n\le n^3$. Uniformity follows by
subsequences. For any subsequential limit $Z$ on survival,
$$
 \mathbb E\operatorname{erf}(Z/\sqrt v)
 =\lim\frac{p_{n+\lfloor vn\rfloor}}{p_n}
 =
 \begin{cases}
 \operatorname{erf}(a/\sqrt{1+v})/\operatorname{erf}(a)&a>0,\\
 (1+v)^{-1/2}&a=0 .
 \end{cases}
$$
The last step uses (3) and the relative fair tail at both dates.
For $a>0$ integrating the proposed density against the odd
error function reduces to an integral over the whole line
against the $N(a,1/2)$ density. Adding an independent $N(0,v/2)$
and taking the expected sign gives the displayed value after
normalization. At zero take $a\downarrow0$ by dominated
convergence. Uniqueness follows by differentiating in
$1/\sqrt v$ to recover $\mathbb E Z e^{-tZ^2}$ for $t>0$.
For example the values at positive integers determine all
moments of the finite measure weighted by $Ze^{-Z^2}$ on
$e^{-Z^2}\in[0,1]$. Polynomial approximation determines that
measure and hence the law off zero. The remaining mass is fixed
by normalization. This proves (4).

## 4. Sparse visits through the delayed cutoff

Put $B=\lfloor b\rfloor$, $n=\lfloor(B-B^{0.90})/\gamma\rfloor$,
$r=\lfloor B^{0.84}\rfloor$. For each deterministic
$\lceil\rho B\rceil\le m\le n$ compare the two $T$ sites and
counts at date $m+r$ with the following experiment. Generate a
fair prefix of length $m$ with counts $A_1,A_2$ and resulting
ordered state $g_m,I_m$. On discarded fair histories defined
below, set the test to zero before drawing any new sites.
On retained histories start the smaller slope afresh from
a uniform integer on the octave of log height
$$
 v=b-m+\theta\min(A_1,d+A_2).
$$
Use its affine partner with this state. Run both for $r$
further dates, adding the original counts in the original
order. The error on bounded tests is $O(B^{-0.68})$.

Here are details for the earlier starting point of the
comparison. Follow `pair_long_intercept` and `pair_law_cutoff`
in `paper/parts/p02_two_starts/pair_law.tex`. Retain fair
histories with each count within $B^{0.54}$ of half its date
at all dates, and with $G_i\le B^{10}$ for
$$
 j=\left\lceil\sqrt{B(1+\ln(2+|I|))}\right\rceil\le i\le m .
$$
Their complement costs $O(B^{-9})$ by the binomial bound and
(3), since $j=o(B)$ and $\kappa^j G_0=o(1)$. The first $j$
bits cost $O(3^\ell 2^{j-b})$ to make fair. Given these bits
the new smaller slope runs through one ternary class of
exponent $\ell+\min(A_1(j),d+A_2(j))=o(B)$ in a translated
octave. The translation is $2^{o(B)}$, by iterating at most
$j$ multipliers of size at most $3/2$ with additions at most
$1/2$. Removing it at fixed residue costs $2^{-B+o(B)}$.
Apply `tracks_erasing_residue` there with delay
$s=\lfloor\rho B/4\rfloor$. Twice this delay fits within the
log length, $j+s<m+r$, and the state obeys
$g_j+\log_2(2+|I_j|)=O(B^{0.54})\le s^{7/10}$.
This costs $O(B^{-2})$ or zero at exponent zero.

At each remaining step apply `tracks_restart` at delay $r$,
testing the pair with its prefix counts at the fixed final
date. The log length stays at least $B^{0.90}/2$.
Both the current state and either one-step child have gap plus
log intercept $O(B^{0.54})\le r^{7/10}$ by the retained
bounds and the affine step. At a step the smaller slope is
rescaled by $3^e/2$ where $e$ is the increase of the minimum
adjusted count. The accumulated error is
$O(B(r^{-2}+2^{-B^{0.90}/2+O(B^{0.54})}))=O(B^{-0.68})$.
These are successive comparisons of unconditional tests.
They do not identify a conditional law of the original sites
given a proposed fair history.

The original two rows have the atom and size bounds of Section 1
at $b$. Charge their sparse visits up through
$\lceil\rho B\rceil+r$ directly. For later dates use windows
$[m+r,m+2r]$ at spacing $r$ up to $n+r$. At each comparison the
fresh rows have the bounds of Section 1 at $v$, since their gap
and log intercept are $O(B^{0.54})=o(v)$. They avoid $E$
through $2r$ dates except at exponentially small cost in $v$.
The window test uses only sites at $m+r$ and their future.
Summing $O(B^{0.16})$ errors costs $O(B^{-0.52})=o(p_n)$.

It follows that bounded tests of labels and both readings at
the start can use the $T$ data at $n+r$ with their prefix
adjustments. After the comparison at $n$ we can also remove the
last $r$ dates by (1), since the fresh rows avoid $E$ there.
An absorbed fair prefix now gives identical labels and the
distinguished offset for both rules.

## 5. Offsets on the surviving mass

By (4), apart from $o(p_n)$ mass we need only retain
$B^{0.48}\le g_n\le B^{0.53}$ on survival. The lower height
$v\sim B^{0.90}$ then satisfies $g_n/\sqrt v\to\infty$ and
$g_n=o(v)$. Couple the fresh integer pair to common real
floors as in Section 2. The shifted upper intercept has log size
$O(g_n+\log B)$, so the cost given each retained history is
$O(\sqrt{(1+g_n+\log B)/v})+o(1)=o(1)$.
Thus the ordered labels have product law up to uniform $o(1)$
on these histories by [separation of scales](separated_scales.md).
They determine the two components and in the comparison
experiment converge jointly with $g_n/\sqrt n$ to independent
draws, also independent of $Z_a$.

Write $D=D_n$ with its sign in original row order. At the two
fresh rows apply (2), with log heights differing by $\theta D$.
Use stops $s_i$, counts $j_i$, and sites $z_i$. Formula (1)
gives, after subtracting $(0,-d)$ from the original offset set,
$$
 (s_2-s_1,D+j_2-j_1)+\mathcal R_W(z_1,z_2)
 =\frac D\gamma(\theta,1)+O_{\Pr}(B^{0.45})
                       +\mathcal R_W(z_1,z_2).
 \tag{5}
$$
The same holds for $T$. Restrict to $z_i\le K$ at arbitrarily
small conditional cost. There are finitely many possible last
sets, empty or fixed translates of the respective groups.
A prescribed square of radius $o(\sqrt b)$ can intersect (5)
only if $g_n/\sqrt n$ lies in finitely many moving intervals of
vanishing length, outside a vanishing error from cutting the
tight term at $B^{0.47}$. Indeed, take the first coordinate
for a singleton and apply $(t,j)\mapsto pj-qt$ for a cycle,
whose value at $(\theta,1)$ is nonzero. Allow both signs of
$D$. Formula (4) rules out the intervals. Increase $K$ to
finish the square estimate. In particular survival implies
failure at the distinguished point up to $o(p_n)$ mass for
each rule. This proves all the relative conclusions since
$p_n\sim P$.

On retained $z_i$ the difference in distances to a nonempty
last set and its real linear direction is bounded by a constant
depending on $K,W$, by removing its fixed translate and rounding
to the nearest lattice point on a line. Empty sets give
infinity. Divide (5) by $\sqrt b$ and use (4),
$n\sim b/\gamma$, and the joint product limit to obtain the
claimed distance law. Use bounded continuous tests on
$[0,\infty]$ throughout, first on a finite list of components
and then by tightness. The transfer only concerns functions of
the original labels and offset sets.

Finally, for initial segments keep the top
$\lceil2\log_2 b\rceil$ octaves, discarding $O(b^{-2})$ mass
including endpoint and positivity errors. Each has log height
$b+O(\log b)$, so the estimates are uniform there by subsequences.
The error function of a nonnegative argument changes by at most
a relative $o(1)$ on multiplying its argument by $1+o(1)$,
by concavity and its value at zero. All normalizations on
these octaves are therefore equivalent. This proves both
integer sampling assertions.
