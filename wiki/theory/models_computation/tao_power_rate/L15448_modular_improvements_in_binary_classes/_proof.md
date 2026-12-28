---
name: theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_proof
desc: |
  The true path determines the weight. Split off a parity word,
  then count suffixes below a ceiling depending on the word
  and on the rescaled label. Small labels require a separate
  uniform bound.
tags: []
sources: []
created: 2026-12-26T08:14:43Z
updated: 2026-12-26T08:14:43Z
---

# theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_index|the improvement counts]]. The modular formula
and its bounds come from [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]]. We use the elementary
estimate of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] on the pre-hit path and the
visitor laws and walk measure of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]] on its suffix.

## 1. The exact test and the limiting root

For a visitor $y$, write $M(y)=\max_{0\le i\le H(y)}D_i(y)$
and $Z(y)=P_{H(y)}(y)$. For an infinite walk $M$ is the
all-time maximum and $Z$ is the infinite sum of powers.

On a visitor $d\ge2$ set $x_i=T^id$, and $b_i=x_i-1$ on odd
departures and $b_i=3x_i$ on even ones. By L14438,
$$
 dW_q(d)=\min\left(1,\frac dB\left(C_H+
           \sum_{i<H}\frac{a_iC_i}{1+b_i/B}\right)\right).
$$
A miss is capped. Improvement at $d\ge3$ requires
$$
 B>d(1+3P_H/2),\qquad B>3d\max_{i\le H}C_i.
$$
We use the identity $a_i C_i=5 C_i-2 C_{i+1}$, whence
$C_H+\sum_{i<H}a_i C_i=2+3P_H-C_H$. The pre-hit sites
are distinct, so the elementary occupation bound in L14150 gives
$\sum_{i<H}1/x_i\ll1$ by dyadic summation. Multiplication of
the odd factors $1+1/(3x_i)$ therefore gives, uniformly through
the hit,
$$
 x_i\ll d\lambda_i,\qquad
 \lambda_i=2^{-\gamma i}C_i^{\theta/2}
     \le C_i^{\theta-1}\quad\text{and}\quad\lambda_i\le C_i.
$$
The last two inequalities use $J_i\le i$ and $3\le4$.

On a walk with $Z<\infty$ and maximum $M$, the visits from
zero to $M$ and descent through all lower levels give
$Z\ge3\cdot2^M-1$. The telescoping identity gives
$\sum a_i C_i=2+3Z$. Thus $F$ is continuous and strictly
increasing on $[0,1]$, and $F(1)>1$ by bounding each
denominator above by $1+3\cdot2^M$. At its unique root
$$
 \frac1{3Z+2}\le U\le\frac1{3Z+2-3\cdot2^M}\le\frac1{2Z+1}.
$$
Consequently $0<I_0<\infty$ since each maximum has mass one.
For any $\nu$ of length $k$, the restriction of $\mu$ to
that prefix has suffix measure $2^{-k}\mu$. Indeed impose a
ceiling $K$ above the prefix maximum, obtaining the suffix
measure $2^{-k}\mu_{K-D_k}$ from the cylinder formula, then
let $K$ increase. On the concatenation $Z=P+CZ(\omega)$.
For $k\ge1$, $1\le P<2^k$, $C\le2P$, and the root bounds yield
$$
 \mathcal H(r)/4\le PI(\nu)\le\mathcal H(r)/2,\qquad
 PI(\nu)=\frac{\mathcal H(r)}3(1+O(P^{\theta-2})).
$$
In fact $\max_i\lambda_i\le Z^{\theta-1}$, so all denominator
corrections at $U$ are $O(Z^{\theta-2})$.

The function $\mathcal H$ is positive and continuous on $r>0$
by domination on compact sets, summing the geometric bound
$r2^{-M}$. For $r\ge1$ put $j=\lfloor\log r\rfloor$.
The part $M>j$ contributes at most two. The deficit from
$j+1$ on $M\le j$ is at most $r^{-1}\int Z\,d\mu_j\le24$.
Thus
$$
 \mathcal H(r)=\log r+O(1)\quad(r\ge1),\qquad
 E(r,w)\asymp\min(1,(1+\log^+r)/\sqrt w)\quad(r\ge1/2).
$$

## 2. The sampled suffix and small starts

For $k\ge1$ take $u=dP/B$ and $y=T^k d$. For the empty prefix
only, take $P=1$ for this change of scale, $u=d/B$, $y=d$,
$w=v$, and $r=1$. Discard $d\le\max(2^k,2)$, at most two
terms before multiplication by $3^\ell$. For the remaining
terms $H(d)>k$. Use $B/(2^kP)$ as the unit for counts,
including the ternary multiplier. Choose $\eta$ so small
that $w\asymp v$, $J_k+\ell\le\epsilon w/2$, and
$2^kP3^\ell/B$ is exponentially small. For example any
$\eta\le\min(1/64,\epsilon/16)$ suffices.

For fixed $0<t\le1$, the labels with $0<u\le t$ map to
one class modulo $3^{J_k+\ell}$ through $t2^w$ up to
$O(1)$ changes. The affine offset is in $[0,3^{J_k})$
and successive endpoints differ by $3^{J_k+\ell}$.
This gives $t+O(2^kP3^\ell/B)$ units. Apply the visitor
laws at height $w+\log t$ and subtract initial intervals.
On compact subintervals of $(0,1]$ the limits of the suffix
statistics then hold jointly with Lebesgue measure in $u$.
To see this first use a fixed partition, then refine it,
using tightness from the initial interval. For a ceiling
$K=o(\sqrt w)$ this argument also works after division by
$(K+1)/\sqrt w$, since $w+\log t\sim w$ at every fixed
positive endpoint.

Improvement requires $u<2/3$ and
$$
 2^{M(y)}<r/(3u).
$$
For $k=0$ the same bounds follow from $P_H\ge1$. With $b$ now denoting a cutoff,
for fixed integer $b\ge1$ the range $u\le2^{-b}$ contributes at most
$$
 O((b+1)2^{-b} E(r,w))+o(E(r,w))
$$
in these units. Indeed for $b\le j\le\lfloor w/4\rfloor$
split into $2^{-j-1}<u\le2^{-j}$. There are
$\asymp 2^{w-j}/3^{J_k+\ell}$ endpoints with odd spacing.
Their residues modulo $2^{\lfloor w/4\rfloor}$ are uniform
to exponentially small total variation error by complete
periods. Thus the first $\lfloor w/4\rfloor$ parities are
fair to this accuracy. No visit occurs by then since
$y\ge\lambda_k d>2^{w-j-1}$. The walk survival upper bound
at height $\lfloor\log r\rfloor+j+2$ bounds the contribution
by $O(2^{-j}\min(1,(1+j+\log^+r)/\sqrt w))$. Sum these
bounds and use the trivial count on the still smaller range.
The discarded initial labels are negligible at this scale.

## 3. Empty and fixed prefixes

For $k=0$ first restrict to $2^{-b}\le u\le1$. A fixed
ceiling on $M(y)$ covers all improvements and, increased if
necessary, all walks with $F(u)<1$ by the root bounds. Under
the visitor law at this ceiling with counts multiplied by
$\sqrt v$, the first $L$ terms of the test before clipping
converge jointly with $u$ to the corresponding terms of
$F(u)$ with measure $\rho c\,du\,d\mu_K$. For $i<L$ this
uses $b_i/B=\beta_i u\lambda_i+O_L(1/B)$. The last term
$u C_H$ vanishes in probability. The other omitted terms
are bounded by $4\sum_{L\le i<H}C_i$, negligible in
probability as $L$ increases by the upper occupation proof.
Equivalently subtract the first $L$ terms from the joint
limit of $Z$ and the prefix. Equality $F(u)=1$ is null by
strict increase and integration over $u$.

Remove the lower cutoff using the small-start estimate and
integrability of $U$. This yields the joint weak limit of
$(d/B,dW_q(d))$ on improvements, in units $B/\sqrt v$,
as the image of
$\rho c [F(u)<1]\,du\,d\mu$ on $0<u\le1$ by $(u,F(u))$.
Its mass is $\rho c_*$. Retaining an additional fixed length
$k$ parity prefix $\nu$ gives mass $\rho c\,2^{-k}I(\nu)$
by the suffix formula. This implies the relative estimate for
bounded $k$ since $w=v+O_k(1)$ and
$E(r,w)\sim c\mathcal H(r)/\sqrt w$.

## 4. Growing prefixes

For $k\to\infty$ put
$$
 A_\nu(u)=\sum_{i<k}\frac{a_i(u/P)C_i}{1+\beta_i(u/P)\lambda_i}.
$$
Its derivative lies between $1/16$ and $4$ on $[0,1]$, since
$\lambda_i\le C_i\le P$ for $i<k$. Pass to a subsequence
where $A_\nu$ tends uniformly to $A$ and $r$ has a limit in
$[1/2,\infty]$. The same two bounds hold for the secant
slopes of $A$.

On $2^{-b}\le u\le1$ and visitors with $2^{M(y)}\ll_b r$,
the test before clipping is, to relative error $o_b(1)$,
$$
 A_\nu(u)+\frac u r(2+3Z(y)-C_{H(y)}(y)).
$$
For the prefix the error in each denominator is $O(3^k/B)$
by the affine formula. After the prefix, $C_i(d)\ll_b P$,
so $b_i/B\ll_b 2^{-\gamma k}P^{\theta/2-1}$. Compare the
positive sums before telescoping. The same approximation
for $F(u/P)$ on $\nu\omega$ holds with $Z(\omega)$ and
without the terminal subtraction if $2^{M(\omega)}\ll_b r$.
This condition is necessary for $F(u/P)<1$ on the truncated
interval by the root bounds. In fact
$$
 PI(\nu)=\int_0^1\!\!\int [F_{\nu\omega}(u/P)<1]\,d\mu(\omega)\,du
$$
since $PU\le1$, and the integrand after integration in
$\omega$ is $O(1+\log^+ r+|\log u|)$ by counting possible
maxima. Removing $u<2^{-b}$ therefore costs
$O((1+b)2^{-b}\mathcal H(r))$ in this expression.

If $r\to r_0<\infty$, a fixed ceiling covers both tests on
the truncated interval. The sampled count in units
$\rho c B/(2^kP\sqrt w)$ and $PI(\nu)$ both tend, after
letting $b$ increase, to
$$
 \int_0^1\!\!\int
 [ A(u)+(u/r_0)(2+3Z(\omega))<1 ]\,d\mu(\omega)\,du .
$$
The boundary is null by strict monotonicity. The limiting
test itself bounds $2^{M(\omega)}$ by $r_0/(3u)$, so no
mass outside the chosen ceiling was needed. The lower bound
on $PI(\nu)$ ensures a positive limit. This proves the
relative law in this case.

Suppose now $L=\log r\to\infty$. On the truncated interval
take ceiling $K=\lfloor L\rfloor+b+2$. Under $\mu_K$ divided
by its mass $K+1\sim\mathcal H(r)$, $Z/r\to0$ in probability
by the integral bound on $Z$. Hence
$$
 PI(\nu)/\mathcal H(r)\to\int_0^1 [A(u)<1]\,du>0
$$
using $A(u)\le4u$. For the sampled count, pass further to a
limit of $L/\sqrt w$. If it is zero, visitor mass per unit
length of $u$ below this ceiling is asymptotic to
$\rho c L/\sqrt w\sim\rho E(r,w)$. Both suffix terms divided
by $r$ vanish in conditional probability by the growing
ceiling result. If the ratio tends to a positive number or
infinity, the half-normal limit shows that the smaller ceiling
$L-w^{1/4}$ gives visitor mass asymptotic to $\rho E(r,w)$,
and the band up to $K$ contributes $o(1)$. On the smaller
event, except for vanishing mass, $H(y)\le6w$ and the suffix
terms divided by $r$ are $O(w2^{-w^{1/4}})$. Thus in both
regimes the sampled count in units $\rho BE(r,w)/(2^kP)$
has the same limit $\int_0^1[A(u)<1]\,du$ by strict increase
and the small-start bound. The subsequence argument proves
uniformity.

## 5. First improving modulus and distance to the cap

Write $q_d$ for the first admissible improving modulus, or
infinity. For fixed $0<z\le1$ monotonicity from L14438
identifies the count with $q_d\le zq$ with the improved count
at the largest odd $q'\le zq$. For $k+\ell\le\eta v/2$ both
asymptotics apply. The same prefix factors cancel, and $w$
changes by $O_z(1)$. The ratio of the two $E$ factors tends
to one uniformly by concavity and vanishing at zero of
$2\Phi(t)-1$ for $t\ge0$. This proves the uniform limit law
for $q_d/q$.

Suppose also $P\to\infty$. Omit the one possible $d\le2^k$,
negligible by the bounds above. On the remaining improvements
let $U_d=2+3P_H-C_H$, a positive sum giving $U_d\ge P$ and
$U_d\ge\max C_i$. Let $B_d$ be the positive real threshold
in L14438. Positivity gives
$$
 dU_d-\max b_i\le B_d\le dU_d,\qquad
 \max b_i\ll d U_d^{\theta-1}.
$$
Thus $B_d/d\to\infty$ uniformly and $q_d=B_d+O(1)$. Use the
same denominator bounds at $B>B_d$ to get
$dW_q(d)=(q_d/q)(1+O(P^{\theta-2}))$. This proves the
second uniform law, including the fraction $\varepsilon$
in the strip $1-\varepsilon\le dW_q(d)<1$ for fixed
$0<\varepsilon<1$.
