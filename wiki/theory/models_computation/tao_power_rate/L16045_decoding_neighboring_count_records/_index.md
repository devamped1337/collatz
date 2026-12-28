---
name: theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records
desc: |
  For two neighbors still apart, observing counts and intercepts
  at spacings much larger than the square root of log height
  gives the fair law. At bounded multiples of that scale the
  records can determine both paths. Two observations suffice
  near descent. Label and prediction bounds have a stated input.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16045
statement: |
  Use T(2u)=u, T(2u+1)=3u+2, J_t the odd count before date t
  and binary logs. For each p>0 there is c>0 such that for
  integer d,b>=0,I with d+b+log(2+abs(I))<=cn and z uniform
  on integers of any interval of length >=2^(2n), prescribing
  any class of z mod 3^b costs O_p(n^(-p)) in total variation
  of both sites and counts at n from 3^d z+I,z.
  For x uniform on integers in [X,2X), X tending to infinity,
  put B=log X, gamma=1-(log 3)/2, N=floor(B/gamma),
  m=2 floor((B-B^.98)/(2 gamma)). At t record both J_t on x,x+1
  and I=Y-3^g y with Y,y the sites in decreasing count order
  (x first on ties), g the absolute count gap. Fair records use
  common fair low bits. In each experiment condition on A, meaning
  (g,I)!=(0,0) at m. Both probabilities are asymptotic to
  2L/sqrt(pi N), L the limiting fair mean gap. For a deterministic
  grid from 0 to m, the record laws differ by o(1) in total
  variation for minimum spacing divided by sqrt(B) tending
  to infinity. For minimum spacing >=D sqrt(B), D>=1 fixed,
  the upper limit is at most C exp(-c D^2). For maximum spacing <=D sqrt(B), D>=1 fixed,
  the lower limit is at least c exp(-C D^2), and on a record
  event of at least this limiting lower probability the actual
  sites at the first grid date >=N/4 are determined. Both bounds
  become one for maximum spacing o(sqrt(B)). Also with conditional
  probability tending to one, at the first s>=m where the smaller
  B-t+(log 3)J_t is <=h/3, h=ceil((log B)^2), s/N tends to one in probability
  and the dated records at s,s+h recover both sites at s,
  using the second intercept only mod 3^h.
  For the following assume the finite-place rational Subspace
  Theorem at infinity, 2 and 3. Put R(y)=3y+2^v_2(y),
  b_j=2+floor(log R^j)-floor(log R^(j+1)),
  P=(b_(N-3)(x)-b_(N-3)(x+1))(b_(N-1)(x)-b_(N-1)(x+1)).
  For minimum spacing >=D sqrt(B) the limiting upper variation
  error is O(exp(-c D^2)) also comparing the joint law with P
  to fair records times the true conditional P law, or with
  H(x),H(x+1) to fair records times two independent natural
  H laws for a fixed finite label satisfying H(Ty)=sigma^(y mod 2) H(y)
  above a fixed cutoff, sigma a permutation. The same upper bound
  holds for the variance of the conditional mean of P given the
  grid under A. For maximum spacing <=D sqrt(B) its lower limit
  is >=c_* exp(-C D^2) for c_*>0 depending on the density
  visiting one if any start misses one. If all visit, the
  variance tends to zero for every grid. Both site recoveries
  give P with at most o(1) further conditional error.
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L13795, L14135, L15406, L15409, L15410]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/_proof|_proof]]: Average the digit deficit over possible changes of the
gap. Remove residues before the next observation. Decode
parity blocks from two records and count preimages at
record lows for the last two observations.

[[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/evidence/_index|evidence/]]: On complete periods check mean squared trit bias. Decode
the two starting residues from a final reduced intercept.

***

**A gap in odd counts can expose all the intervening parities
through two integer intercepts.**

## Statement

Use binary logs, $T(2u)=u$, $T(2u+1)=3u+2$, and let $J_t$
count the odd sites before date $t$.

**Residue estimate.** Fix $p>0$. There is $c_p>0$ such that
for integral $d,b\ge0,I$ with
$$
 d+b+\log(2+|I|)\le c_p n,
$$
prescribing any one residue of $z$ modulo $3^b$ costs
$O_p(n^{-p})$ in total variation of the pair of final sites
and odd counts at $n$ from $3^dz+I,z$. Here $z$ is uniform
among the integers of any interval of length at least $2^{2n}$.
Only this assertion uses $T$ on all integers.

**Grid.** Take $x$ uniform among the integers of $[X,2X)$,
$X\to\infty$. Put
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad B=\log X,\quad
 N=\lfloor B/\gamma\rfloor,\quad
 m=2\lfloor(B-B^{0.98})/(2\gamma)\rfloor .
$$
On $x,x+1$ record both counts at $t$ and the intercept
$I_t=Y_t-3^{g_t}y_t$, with $g_t$ the absolute count gap and
$Y_t,y_t$ the sites in decreasing count order, $x$ first at
ties. Write $\mathcal R$ for these records on a deterministic
integer grid including $0,m$ and contained between them. Hats
use common independent fair low bits in place of $x$.
Write $A=\{(g_m,I_m)\ne(0,0)\}$. Then
$$
 \Pr(A)\sim\Pr(\widehat A)\sim 2L/\sqrt{\pi N},
 \qquad L=\lim_{t\to\infty}\mathbb E\widehat g_t\in(0,\infty).
$$
Use the respective conditional laws given $A,\widehat A$
throughout the following comparisons.

For fixed $D\ge1$, if the minimum spacing is at least
$D\sqrt B$, the upper limit of the total variation distance
of the record laws is at most $C\exp(-cD^2)$ for absolute
positive $c,C$. Thus a minimum spacing of order $\omega(\sqrt B)$
gives distance tending to zero. If the maximum spacing is at
most $D\sqrt B$, the lower limit is at least $c\exp(-CD^2)$.
On a grid event of at least this limiting lower probability
in the integer sample the records determine both actual sites
at the first grid date at or after $N/4$. Both lower bounds
become one for maximum spacing $o(\sqrt B)$.

**Two dated observations.** Set $h=\lceil(\log B)^2\rceil$.
Let $s$ be the first $t\ge m$ with
$\min_{u=x,x+1}(B-t+\theta J_t(u))\le h/3$, infinite on failure.
With probability tending to one $s$ is finite and the records
at $s,s+h$ with their dates determine both sites at $s$,
even reducing the second intercept modulo $3^h$. We have
$s/N\to1$ in probability. Both decoders also determine the
product below on their success events, with a further $o(1)$
exception allowed for the two dated observations.

**Prediction.** Assume the finite-place rational Subspace
Theorem at infinity, two, and three for this part. Write
$$
 R(u)=3u+2^{v_2(u)},\qquad
 b_j(u)=2+\lfloor\log R^j(u)\rfloor-\lfloor\log R^{j+1}(u)\rfloor,
 \qquad P=\prod_{j\in\{N-3,N-1\}}(b_j(x)-b_j(x+1)).
$$
Here $v_2$ is the binary valuation. Let $H$ be any fixed
finite label satisfying $H(Tu)=\sigma^{u\bmod2}H(u)$ for
all sufficiently large $u$ and some permutation $\sigma$.
It has a natural law $\nu$. With minimum spacing at least
$D\sqrt B$, the upper limit of each variation distance in
the following comparisons is $O(\exp(-cD^2))$.
$$
 \begin{aligned}
 (\mathcal R,H(x),H(x+1))&\quad\text{against}\quad
 \mathcal L(\widehat{\mathcal R})\otimes\nu\otimes\nu,\\
 (\mathcal R,P)&\quad\text{against}\quad
 \mathcal L(\widehat{\mathcal R})\otimes\mathcal L(P).
 \end{aligned}
$$
The same upper bound holds for
$V_X=\operatorname{Var}(\mathbb E[P\mid\mathcal R,A]\mid A)$.
For maximum spacing at most $D\sqrt B$, if any positive
start misses one, $\liminf V_X\ge c_*\exp(-CD^2)$ with
$c_*>0$ depending on the density visiting one. If all visit,
$V_X\to0$ for every grid.

## What it says

For grids with bounded ratio of largest to smallest spacing
the square root scale is sharp for replacing the entire
record list by fair data. The small record near descent
uses a date chosen from the count path.

## What it does not give

The list does not include the actual sites as observations.
The late decoder needs the true second intercept. Continuing
the earlier intercept with fresh bits can place almost all
mass outside the possible range of the smaller site.
There is no bound tending to zero for the variance at a fixed
multiple of the square root spacing.

## What was on file and what is new

The [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations|observation argument of L15410]]
allows spacings $B^{0.76}$ for bounded families. The change
here is a linear range of gaps in the two-row digit argument
of `paper/parts/p07_machinery/two_paths_common_bits.tex`,
“One more digit for two tracks”. That argument credits
[[../library/leen_2026_tilted_3_adic_syracuse_laws/_index|Leen's ternary entropy method]]
for one offset. We derive the digit estimate used here.
L15487 treats neighboring lengths and L16009 uses five
signed products. Neither comparison requires decoding sites
from the grid. These comparisons concern the indicated texts.

## Standing

The card author (GPT-6) reconstructed the argument from
working notes on neighboring records. The author derived
the linear digit range, the conditioned estimates, and the
decoders, taking the following inputs as given. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
supplies the intercept drift. The fair part of
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
supplies survival and the signed meander.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
compares translated terminal sites.
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
supplies the separated scale and bounded visit estimates for
prediction. This uses the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem as stated by Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, two, and three for fixed
dimensions at least two and $\epsilon=1/12$, read at statement
level. [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives positive densities for nonempty components.

## How to verify

In the [proof](_proof.md) check the range of possible gaps
when averaging over block lengths, the delay before the next
observation, and the restriction to integer record lists.
The [[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/evidence/_index|finite checks]]
compare the decoded residues to direct iteration.

## Roadmap

Obtaining vanishing prediction variance on a grid with
maximum spacing $O(\sqrt B)$ would settle universal visitation
under the stated input. The large-spacing estimate leaves this open.
