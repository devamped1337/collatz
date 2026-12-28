---
name: theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/neighboring_lengths
desc: |
  Comparing only prefixes where agreement has failed gives
  the relative precision needed for the two prime neighbors.
  Bounded visits on surviving integer pairs determine both
  lifted lengths to first order.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/neighboring_lengths

***

This proves the neighbor assertions of
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]].
Write $O$ for uniform odd integers in $(X,2X]$ and $P$ for
uniform primes there. Put $N=\log_2 X$, $M=\lfloor N/\gamma\rfloor$,
$\theta=\log_2 3$, and $\gamma=1-\theta/2$. Let $\tau_\pm$
be the first date when $x,x\pm1$ have the same site and the
same cumulative odd count, infinity if none.

## 1. The two orientations

For the right pair put $x=2z-1$, and for the left put
$x=2z+1$. The two rows after one step, in order of increasing
count, are $z,3z+I$ with $I=-1,2$, respectively, and
counts $0,1$. Thus put $A_+=L_{1,-1}$ and $A_-=L_{1,2}$ in
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]].
For the odd law the interval of $z$ differs by $O(1)$ points
from $[X/2,X)$. The error in any probability is $O(1/X)$.

Use $u=\lfloor N/100000\rfloor$. For either sign
$E_\pm=\{\tau_\pm>u\}$ on odd inputs is a union of classes
modulo $2^u$. At a tie the two sites change by the same
amount under lifting, and agreement persists. The first
$u-1$ bits of $z$ are uniform up to $O(2^u/X)$, so the fair
tail in L14311 gives
$$
             \Pr_O(E_\pm)\sim\frac{2A_\pm}{\sqrt{\pi u}}.          \tag{1}
$$
For permanent failure that result gives
$$
 \Pr_O(\tau_\pm=\infty)\sim\frac{2A_\pm}{\sqrt{\pi M}},\qquad
 \mathcal L_O(C(x),C(x\pm1)\mid \tau_\pm=\infty)
       \longrightarrow \mu\otimes\mu                             \tag{2}
$$
in total variation. Here $C$ groups forward paths meeting
at possibly different dates and $\mu$ is the law of their
natural densities. The label result uses the finite-place
rational Subspace Theorem. The interval version follows
directly from Sections 3–5 of the proof of L14311, or by
subtracting its initial-segment formulas at $X$ and $X/2$.

## 2. The delayed comparison on integers

We spell out the precision needed from
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof|Sections 3 and 4 of the proof of L14311]].
Write $w=\log_2(X/2)$, $b=\lfloor w\rfloor$ and
$$
        m=\lfloor(b-b^{9/10})/\gamma\rfloor,\qquad
        r=\lfloor b^{21/25}\rfloor,\qquad t_0=1+m+r<M .
$$
On the odd sample,
$$
       \Pr_O(t_0<\tau_\pm<\infty)=o(M^{-1/2}).                    \tag{3}
$$
For every $\delta>0$ there is also a fixed $K_\delta$ such
that on $\{\tau_\pm>t_0\}$, outside a subset of probability
at most $\delta M^{-1/2}$ for large $X$, both rows $y$ have
visits satisfying
$$
 t\ge t_0,\qquad T^t y\le K_\delta,\qquad
 |t-M|+|J_t(y)-M/2|\le M^{19/20}.                                \tag{4}
$$
The dates of the two visits may differ.

Indeed use (5) of that proof, the lemma
`pair_law_cutoff` in `paper/parts/p02_two_starts/pair_law.tex`.
The initial offsets are fixed, $|w-b|\le1$, and the comparison
of unconditional bounded tests from date $t_0$ costs
$O(b^{-17/25})=o(M^{-1/2})$. Among generated histories only
fair survivors to $m$ can contribute to failure at $t_0$.
Their mass is asymptotic to $2A_\pm/\sqrt{\pi M}$ by L14311.
This upper bound and (2) give (3).

For (4), on retained histories the sites at the restart
after $m$ steps of the affine pair are $Y$ uniform on a
binary interval $[2^v,2^{v+1})$ and $3^gY+I_m$ in some
order. Here $v=b^{9/10}+O(b^{27/50})$, $g=O(b^{27/50})$,
$\log_2(2+|I_m|)=O(b^{27/50})$, and both adjusted counts
are $m/2+O(b^{27/50})$. As in Section 4 of that proof
replace $I_m$ by an independent uniform integer in
$[0,3^g)$. This makes the second marginal uniform on the
octave of log height $v+\theta g$ up to $O(2^{-v})$.
By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
the two versions agree in site and count within
$\lfloor v/3\rfloor$ more steps except with probability
$O(2^{-2v/3}+b^{27/100}/\sqrt v)=o(1)$, since the
multiplying slope is odd.

At either log height $h=v,v+\theta g$ the estimate
`pair_law_visit` in the same paper file gives, except
with arbitrarily small fixed probability, a visit to a
bounded site at $h/\gamma+O(\sqrt h)$ more steps with half
that many odd departures up to $O(\sqrt h)$. The constants
and bound on the site depend on this probability.
Both visits follow the replacement comparison and the delay
$r$. Adding the initial counts and dates gives (4). A union
bound suffices because the two marginal estimates apply
separately. The conditional costs here multiply the fair
survivor mass $O(M^{-1/2})$ before applying the unconditional
comparison. Choose the fixed probability small relative to
$\delta$. This proves (4) with the order of limits stated.

## 3. The two lifted lengths

Let $R(y)=3y+2^{\nu_2(y)}$ and
$L_j(y)=\lfloor\log_2 R^j(y)\rfloor$. For $J_t(y)\le M$,
$$
              R^M(y)=2^t R^{M-J_t(y)}(T^t y).                    \tag{5}
$$
At an even step $2^t T^t y$ stays fixed. At an odd step
its valuation is $t$ and it is updated by $R$. The map
$R$ commutes with scaling by powers of two, proving (5).
In particular agreement by $t_0$ makes both lifted lengths
equal.

If $C$ has a cycle with least shortcut period $p_C$ and
$q_C$ odd departures per lap, put
$$
     a_C=\frac{p_C/q_C-\theta}{2\gamma},
$$
and put $a_C=0$ off periodic components. For $z\le K$ and
$h\ge0$,
$$
 \log_2 R^h(z)=\log_2 z+h(\theta+2\gamma a_{C(z)})
                                   +O_K(\log(2+h)).              \tag{6}
$$
Indeed at successive odd sites $s$ the increments are
$\theta+\log_2(1+1/(3s))$. In a nonperiodic component
the sites are distinct and the corrections sum to
$O(\log(2+h))$ by the harmonic sum. For an eventually
periodic path remove the finite part and complete laps.
The sum over one lap is $p_C$ by (5), and at fixed $K$
all the finite parts and periods are bounded. In the
component of one, $a_C=1$. Every other cycle has odd
sites at least three, so in every other component
$0\le 2\gamma a_C\le\log_2(10/9)<2\gamma$.

Apply (5) at the visits (4), where $J_t<M$ for large $X$.
Equation (6) gives
$$
             L_M(y)/M=2-\gamma+\gamma a_{C(y)}+o(1)              \tag{7}
$$
for each row on that event at fixed $K_\delta$.
Consequently for every fixed tolerance the probability
of exceeding it in (7) on $\{\tau_\pm>t_0\}$ is
$o(M^{-1/2})$ by sending $\delta$ to zero. On the complement
the lengths agree, regardless of their individual sizes.

## 4. Comparing with primes

The late date $n$ of L15402 is below $M$ for large $X$.
The site and count there determine $L_M$ by (5). They also
determine the two components, agreement by $M$, and eventual
agreement by following the paths, since agreement persists.
So (2) transfers to $P$ by (1) and the comparison restricted
to $E_\pm$, with absolute mass error $o(M^{-1/2})$.
The same holds for (7) tested on permanent failure, and for
$\{M<\tau_\pm<\infty\}$ by (3). In particular failure by
$M$ and permanent failure have the same leading constant.

For either population put
$D_\pm=\sqrt{|L_M(x\pm1)-L_M(x)|}$. On $\{\tau_\pm\le M\}$
these vanish. They are always $O(\sqrt M)$ since $R(y)\le4y$.
Thus the finite tail contributes $o(1)$ to the mean.
On permanent failure the difference between
$D_\pm/\sqrt M$ and
$\sqrt{\gamma|a_{C(x)}-a_{C(x\pm1)}|}$ tends to zero in
conditional probability by (7). Boundedness permits taking
means. Multiplying by the probability in (2) times
$\sqrt M$ gives the stated limits.

For the bit threshold $39/20$, the right side of (7)
is two on the component of one and at most
$2-\gamma+\log_2(10/9)/2\le\gamma+\log_2(10/3)<39/20$
elsewhere. The last inequality
follows by raising to the twentieth power after exponentiating,
using $10^{20}<2^{19}3^{30}$. The bit disagreement on
permanent failure therefore has conditional probability
$2d(1-d)+o(1)$ by (2), where $d$ is the density of the
component of one. This proves the bit assertion.

Every component contains an odd site $z$ prime to three,
by taking the next odd site after an odd departure.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 at ternary precision zero]]
gives positive lower density for starts visiting $z$, hence
positive component density. Thus any second component contributes
strictly positively alongside the component of one in each
criterion. Conversely a single component makes both limits
zero.

Finally the alternating integer average of $D_+$ uses the
right variation at odd centers and the negative left variation
at odd centers obtained by translating the even inputs by one.
The endpoint error is $O(\sqrt M/X)$. This gives half
the difference of the two odd-law limits. The corresponding
prime difference follows by linearity. No joint independence
of the two orientations is used.
