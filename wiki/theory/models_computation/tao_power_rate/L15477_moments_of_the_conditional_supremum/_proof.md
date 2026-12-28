---
name: theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_proof
desc: |
  A new frequency forces a nonzero first carry. To bound a
  supremum, compare the largest possible ratio of log norm to
  label divergence on a string with the ratio on its pieces.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_proof

***

For [[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_index|L15477]]. Use the
[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths|path sums and inequalities (1)–(3)]]
under the stated Subspace Theorem hypothesis. The Fourier
argument reads words in reverse order. We specify when a
cut refers to the original order.

## 1. The cost of a new frequency

For (a) choose the softening in (1) with $\beta>\alpha$.
Take $\alpha<\beta'<\beta$ and
$0<\tau<1/\alpha-1/\beta'$. Use (2) and (3) at one fixed
sufficiently large cutoff. For any joint law of labels and
paths this gives some $c>0$ with

$$
 S-C-\eta B_*-K/\alpha\le O(1)-c(B+K).                            \tag{4}
$$

Let $s_n$ here count ones through the first $n$ words in original
order, with $s_0=0$. For the rescaled offset of the path argument
take characters of exact order $3^u$ with $s_{n-1}<u\le s_n$.
In reverse the first lift has order $3^{u-s_{n-1}}$, while older
characters start with the zero lift. Since $3\nmid M$, these
new characters give exactly the paths with $e_0\ne0$.
Their squared Fourier mass is bounded by $Z_n^+$, the restriction
of $Z_n$ to such paths.

Tilt the label law by $(Z_n^+)^\alpha$, normalizing to mass
one. Given the labels sample paths proportionally to their
terms in $Z_n^+$. If the normalizer vanishes, the bound is
immediate. Otherwise the entropy identities give

$$
 \begin{aligned}
 S-C-\eta B_*&=\mathbb E\ln Z_n^+,\\
 K&=\alpha\mathbb E\ln Z_n^+-\ln\mathbb E_\Pi(Z_n^+)^\alpha .
 \end{aligned}
$$

For laws supported on paths with $e_0\ne0$,

$$
 \frac{B+K}{\ln n}\longrightarrow\infty
$$

uniformly. Call the labels regular if every subinterval of
length at least $n^{1/3}$ has sum of $a(D_i)$ at least $a_0/2$
times its length. Under the reference product law, irregularity
has probability $O(n^2 e^{-c' n^{1/3}})$ by bounded independent
increments and the union bound. If the changed law gives it
probability at least $1/2$, binary relative entropy gives
$K\gg n^{1/3}$.

Otherwise at least half the paths have regular labels. The
initial date on each of them is active with $x_0=0$, so has
depth $n$ in `ph_many_carries` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
That estimate with the common drift bound gives more than
any fixed multiple of $\ln n$ nonzero carries for sufficiently
large $n$. Indeed at each dyadic scale between $n^{2/3}$ and
$n$ the argument gives arbitrarily many occupied subintervals
in an annulus with fixed inner to outer ratio, once $n$ is
large in terms of their number. The annuli overlap boundedly
independently of that number. Each nonzero carry needs a
projection of magnitude at least $1/(P+3^t)$ on one side.
This gives the assertion for $B$.

It follows from (4) that $\mathbb E_\Pi(Z_n^+)^\alpha$ decays
faster than every inverse power of $n$. Almost surely $s_n$
tends to infinity. Above depth $d$ only $n>d/t$ contribute.

Sum by Minkowski for $\alpha\ge1$ and by subadditivity for
$\alpha<1$. Multiplication of the rescaled offset by $3^e$
gives each character $3^e$ preimages, lowering depths above
$e$ by $e$. For $d\ge e$ this costs the factor $3^e$ on the
squared tail at $d-e$ before taking powers. For $d<e$ use
the same bound with the full sum including the constant
character. Translation does not affect magnitudes. This
proves (a).

## 2. Splitting a word

For (b), fixed counts mean that the scale preceding each word
is fixed given the labels. The numerator identity makes the
offset a translate of the sum of the independent group
offsets conditional on those labels. By
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]]
the group laws almost surely have square integrable densities.
Cauchy–Schwarz on Fourier coefficients gives a continuous
density $f$ with absolutely summable Fourier coefficients.

Keep any one choice at the first label. Its contribution to
$f$ equals the tail density evaluated at the inverse argument
and multiplied by $R_D$. As the root varies through the allowed
residue class, the inverse argument covers $\mathbb Z_3$.
Consequently

$$
 \|f\|_\infty\ge R_D\|f_{\rm tail}\|_\infty .
$$

By independence of the first label and the tail, a finite
$v$-moment requires $\mathbb E_\Pi R_D^v\le1$, with equality
forcing equality in the displayed bound almost surely. There
is a label with $R_D<1$ by the log assumptions. Repeating it
sufficiently often before a tail of bounded norm has positive
probability. Under equality this forces the full norm below
one, contradicting mass one. Thus the test is strict.

For sufficiency assume $\mathbb E_\Pi R_D^v<1$. With a single
possible label the continuous density is deterministic, so the
claim already holds. In what follows assume at least two labels.

## 3. Positive rows and scarce choices

For a finite string of $n$ labels in original order write $Y_n$
for the offset using its words. Set

$$
 X_n=\sup_y 3^{s_n}\Pr(Y_n\equiv y\bmod 3^{s_n}\mid
                \text{labels}),\qquad X_0=1.
$$

It is at least one by averaging. At each cut it is at most the
product of the two corresponding maxima. Indeed, after a compatible
prefix of length $j$, the remaining row is evaluated at
$P^j(y-Y_j)/3^{s_j}$. Also by Fourier inversion and Cauchy–Schwarz,

$$
 \ln X_n\le C_0+\tfrac12(\ln Z_{n,1}+\ln Z_{n,2}).                 \tag{5}
$$

Use the path sums from §1 of
[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths|the entropy argument]]
for the two groups on reversed strings. The two squared Fourier
masses through depth $s_n$ cost at most the corresponding path
sums times fixed powers of three from the two digit rescalings.
Choose separate softenings as in (1) there, needing just the
negative log means, with no prescribed $\beta$.

For either group let $d$ be its softened log surplus in (1).
For some $c>0$ and all sufficiently large $n$,

$$
 \mathbb E_\Pi[X_n^v\mathbf1_{\sum d(D_i)<0}]\le e^{-cn}.           \tag{6}
$$

To see this, take $\lambda>0$ small enough that both

$$
 \sup_\Pi\mathbb E_\Pi e^{-\lambda d}<1,\qquad
 \sup_\Pi\mathbb E_\Pi R_D^v e^{-\lambda d}<1
$$

hold by the strict tests and compactness. Here $R_D$ uses the
full set of choices.

Group consecutive labels in strings of $k$, with at most one
shorter end. Apply the maximum estimate of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
to the uniform full choices at these fixed labels, reading
$0$ as $E$ and $1$ as $EO$. There are no consecutive $O$'s,
the $O$ count in a string is at most $kt$, and the choices
are distinct. The total expanded length is between $nt$ and
$2nt$. Normalizing by $3^{s_n}$ and taking the $v$th power
gives

$$
 X_n^v\le\exp(o_k(n))
             \prod_{\text{strings }J}
                    \max\left(1,\prod_{i\in J}R_{D_i}^v\right).
$$

On the event in (6) we can multiply the bound by
$\exp(-\lambda\sum d(D_i))$. Independence bounds the expected
factor of each complete string by the sum of the $k$th powers
of the two displayed strict bounds. Take $k$ large and fixed
so that this sum is below one. The remaining string costs a
bounded factor. The single overall error is subexponential at
this fixed $k$, proving (6).

## 4. Choosing the worst label law

Allow any changed law on $n$ labels of divergence $K$ from
the product reference law. Write $b=\mathbb E\ln X_n^v$.
Take whichever group in (5) has larger expected $\ln Z_{n,u}$
and, given the reversed labels, choose paths proportionally to
their weights. Then $\mathbb E\ln Z_{n,u}=S-C-\eta B_*$.
Taking $\tau=1/(2v)$ in (3) of
[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths|the marked interval bound]] gives, for
each sufficiently large fixed cutoff $s$,

$$
 b\le K/2+v\mathbb E W_s+O_s(1)
    \le K/2+vD_{\max}\mathbb E T+O_s(1),                                \tag{7}
$$

where $D_{\max}$ here is a constant at least one bounding $|d|$
for both groups. By (2) there, $b=O(K+1)$ uniformly. Define

$$
 a_*=\lim_{U\to\infty}
 \sup_{\substack{n,\Pi,\ \text{changed law}\\K\ge U}} b/K.
$$

The supremum is over a nonempty family since deterministic
strings can have arbitrarily large divergence. For every
$\varepsilon>0$ there is $C_\varepsilon\ge1$ such that

$$
 b\le(a_*+\varepsilon)K+C_\varepsilon.                            \tag{8}
$$

Suppose $a_*\ge1$. Take a sequence with $K\to\infty$ and
$b/K\to a_*$. At **each fixed sufficiently large** $s$, (7)
eventually implies $\mathbb E T\ge\kappa K$, with
$\kappa=1/(4vD_{\max})$ independent of $s$.

Choose $\varepsilon<c\kappa/8$, then $\zeta>0$ with
$(a_*+\varepsilon)\zeta<c\kappa/8$. Finally fix $s$ large
enough for (2) at $\zeta$, for (6) at every length at least
$s$, and for $C_\varepsilon/s<c/2$. Condition on the
maximizing interval list $\mathcal L$ from (7). Reverse
its intervals back into original order, cutting at all
their endpoints. Write $K_J$ for the divergence of the
conditional marginal on each interval or intervening gap
from the corresponding product law. Since the reference
factors over the pieces,

$$
 \mathbb E\sum_J K_J\le K+I(\text{labels};\mathcal L)
               \le K+H(\mathcal L).
$$

Indeed at a fixed list the joint divergence dominates the
sum of the marginal divergences by entropy subadditivity.
Averaging the joint divergence adds exactly the mutual
information, even though the list uses exterior labels.

On a selected interval $J$ the conditional law is supported
on the deficit event in (6). By relative entropy,

$$
 \mathbb E(\ln X_{|J|}^v\mid\mathcal L)
   \le K_J+\ln\mathbb E_\Pi[X_{|J|}^v\mathbf1_{\sum d<0}]
   \le K_J-c|J|.
$$

On each gap use (8) on its marginal. There are at most
$1+T/s$ gaps and $a_*+\varepsilon\ge1$. Multiplying the
bounds on the maxima at cuts, then taking mean logs, gives

$$
 \begin{aligned}
 b&\le(a_*+\varepsilon)(K+H(\mathcal L))
             -c\mathbb E T+C_\varepsilon(1+\mathbb E T/s)\\
  &\le(a_*+\varepsilon)(1+\zeta)K-(c/2)\mathbb E T+O(1).
 \end{aligned}
$$

Dividing by $K$ gives upper limit at most $a_*-c\kappa/4$,
a contradiction. It is important that the per-gap cost here
was fixed **before** choosing $s$. The constant in (7) is
paid only once.

Hence $a_*<1$. Take $\varepsilon>0$ with $a_*+\varepsilon<1$
and tilt by $X_n^v$. Then
$\ln\mathbb E_\Pi X_n^v=b-K\le C_\varepsilon$ by (8).
For the infinite label sequence $X_n$ is the norm of the
coset average of $f$ through depth $s_n$. These depths tend
to infinity almost surely, so continuity gives convergence
to $\|f\|_\infty$. Fatou proves (b), with uniform bounds.
