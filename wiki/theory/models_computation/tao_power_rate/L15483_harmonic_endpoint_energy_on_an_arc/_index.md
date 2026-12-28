---
name: theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc
desc: |
  On every open arc the reciprocal endpoint series detects
  extra cycles at scale N and escape at scale sqrt(N) after
  fitting periodic frequencies. A finite two-date calculation
  recovers the sorted densities of escaping components in the
  limit. Whether any of these densities is positive remains
  undecided.
tags: []
sources: []
id: L15483
statement: |
  On positive integers take T(2x)=x and T(2x+1)=3x+2. Set
  mu_n(y)=sum_(T^n x=y) 1/x, e(t)=exp(2 pi i t), c=ln(4/3)/2,
  F_n=sum_(y>=1) mu_n(y)e(yt) in L^2 of the circle with measure dt.
  Let d_C be natural component densities for meetings at possibly
  unequal dates, Z the components with extra cycles of periods P_C,
  E the escaping components, d the total density missing one.
  For any fixed nonempty open arc I or the circle let V_N and W_N
  be L^2(I) distances of F_N to the span of e(yt) for y in {1,2}
  and for all y of period <=N, respectively. Then V_N/N tends
  to a limit comparable to c(sum_Z d_C^2/P_C)^(1/2), and
  W_N/sqrt(N) has lower and upper limits comparable to
  c(sum_E d_C^2)^(1/2), with equality for all three limits on
  the circle. The same statements hold multiplying each term
  at y by exp(-y(2/3)^N). A least miss m implies
  liminf V_N/sqrt(N) >>_I 1/m.
  For 1<=q<infinity set
  U_N(y)=[y<=3^(2N)] max(2mu_(3N)(y)-mu_(4N)(y)-mu_(2N)(y),0).
  Then N^(-1/q)||U_N||_q tends to c(sum_E d_C^q)^(1/q).
  Both lower and upper limits are comparable to this value
  using the l^q norm of the Fourier coefficients of
  phi sum_y U_N(y)e(yt) for any fixed nonzero smooth phi
  supported in I. For q=2 the same holds with the L^2(I)
  norm of the polynomial. Sort max(2mu_N(y)-mu_(2N)(y),0)
  for 1<=y<=3^N decreasingly, keeping floor(N^(3/2)) entries
  and padding with zeros. The entry at rank ceil(tN) tends
  to c times the ceil(t)-th largest escaping component density
  (padded with zeros) in L^1(t>0) and for every nonintegral t>0.
  For G_n=F_n-F_(n-1) let R_(n,j) be its L^j(I) distance
  to the first two frequencies for j=1,2. If m exists both
  liminfs are >>_I 1/m. After subtracting any fit on the first
  two frequencies from G_n, multiply by phi, take the l^1 norm
  of Fourier coefficients at abs(k)<=(3/2)^n and take the infimum
  over the fits. Both lower and upper limits are comparable to d,
  as are those of B_N/N from L15479. For 0<p<1 with
  sum_heads v^(-p)<infinity at some tilt as in L15482,
  d << min((liminf R_(n,1))^(1-p), (liminf R_(n,2))^a,
  (liminf V_N/sqrt(N))^a), a=2(1-p)/(2-p).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13901, L15479, L15482]
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_proof|_proof]]: Fit the periodic frequencies in the endpoint series.
Strict arrivals give a positive sum of path blocks and
a bounded error. A set of sites that never meet at equal
times admits uniform coefficient estimates on any arc.

[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/escape|escape]]: The positive part of the difference between earlier and
later visit counts recovers the masses of escaping components.
The two-date version needs only the largest entries for
the total mass.

[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/evidence/_index|evidence/]]: Compare affine period words with direct returns, test
earlier visit surpluses across cycle entry, and compute
the two finite reciprocal formulas by different routes.

[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/increments|increments]]: Every fixed open arc detects the signed change forced by a
miss, even after fitting the ordinary cycle. The first norm
of localized Fourier coefficients detects all missed mass.

***

**The harmonic endpoint series on any open arc separates
extra cycles from escape, even if both occur. Two rows of
finite reciprocal sums recover the entire decreasing list of
escaping component densities in the limit.**

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Write
$e(t)=\exp(2\pi i t)$, $c=\tfrac12\ln(4/3)$, and
$$
 \mu_n(y)=\sum_{T^n x=y}1/x,\qquad F_n(t)=\sum_{y\ge1}\mu_n(y)e(yt)
              \quad(n\ge0).
$$
Take the series in $L^2(\mathbb R/\mathbb Z)$ with measure
$dt$ of total mass one. Use the same measure on any fixed
nonempty open arc $I$, allowing the entire circle. Let
$\mathcal V(J)$ denote the complex span of the frequencies
$e(yt)$ for $y\in J$. Distances are infima over this span
at the given date. Write $\underline L$ and $\overline L$
for lower and upper limits as the date tends to infinity.

Components $C$ group starts whose paths meet, allowing
unequal dates. Write $d_C$ for their natural densities,
$\mathcal E$ for the escaping components, and $\mathcal Z$
for the components with a cycle other than $\{1,2\}$.
Write $P_C$ for its least period and $Z_C$ for that cycle.
Let $d$ be the total density of starts missing one. Use zero
for empty sums.

### Two distances on the arc

Let $\Lambda_N$ be the set of all periodic sites of least
period at most $N$. Define
$$
 V_N=\operatorname{dist}_{L^2(I)}(F_N,\mathcal V(\{1,2\})),
 \qquad
 W_N=\operatorname{dist}_{L^2(I)}(F_N,\mathcal V(\Lambda_N)).
$$
Then
$$
 \begin{aligned}
 \lim_N V_N/N
      &\asymp_I c\left(\sum_{C\in\mathcal Z} d_C^2/P_C\right)^{1/2},\\
 \underline L(W_N/\sqrt N)&\asymp_I \overline L(W_N/\sqrt N)
     \asymp_I c\left(\sum_{C\in\mathcal E} d_C^2\right)^{1/2}.
 \end{aligned}                                                   \tag{A}
$$
On the entire circle all comparisons in (A) are equalities.
The conclusions still hold at the interior radius
$\exp(-(2/3)^N)$, multiplying each term at $y$ by
$\exp(-y(2/3)^N)$. If a least miss $m$ exists, then
$\underline L(V_N/\sqrt N)\gg_I1/m$.

### Finite formulas for the escaping masses

For $1\le q<\infty$ let
$D_q=(\sum_{C\in\mathcal E} d_C^q)^{1/q}$.
Use $r_+=\max(r,0)$ and put
$$
 \begin{aligned}
 U_N(y)&=[y\le3^{2N}]
          (2\mu_{3N}(y)-\mu_{4N}(y)-\mu_{2N}(y))_+,\\
 \mathcal U_N(t)&=\sum_y U_N(y)e(yt).
 \end{aligned}
$$
In counting measure on sites,
$$
                   \lim_N\frac{\|U_N\|_q}{N^{1/q}}=cD_q .       \tag{B}
$$

In particular $D_1$ is the natural density of all escapes.
For any fixed nonzero smooth function $\varphi$ on the
circle supported in $I$, replace the norm in (B) by
$\|\widehat{\varphi\mathcal U_N}\|_{\ell^q(\mathbb Z)}$.
Here $\widehat f(k)=\int f(t)e(-kt)\,dt$. The resulting
lower and upper limits are comparable to $cD_q$, with
constants depending on $\varphi,q$. For $q=2$ both limits
are also comparable to $cD_2$ using
$\|\mathcal U_N\|_{L^2(I)}$ with constants depending on $I$.

For a formula requiring only two dates take
$$
        A_N(y)=[y\le3^N](2\mu_N(y)-\mu_{2N}(y))_+ .
$$
Let $A_N^*(k)$ list its largest $\lfloor N^{3/2}\rfloor$
entries in decreasing order, counting ties, then zeros.
Let $b_1\ge b_2\ge\cdots$ be the decreasing list of
escaping component densities, padded by zeros. Then
$$
                 A_N^*(\lceil tN\rceil)
                      \longrightarrow c b_{\lceil t\rceil}     \tag{C}
$$
in $L^1(0,\infty)$ and for every nonintegral $t>0$.
In particular $\sum_k A_N^*(k)/N\to cD_1$.

### One increment

Write $G_n=F_n-F_{n-1}$ for $n\ge1$ and set
$$
 R_{n,j}(I)=\operatorname{dist}_{L^j(I)}(G_n,\mathcal V(\{1,2\}))
                  \qquad(j=1,2).
$$
If there is a least miss $m$, then for each $j=1,2$ one has
$\underline L(R_{n,j}(I))\gg_I1/m$.
Define the localized norm
$$
 C_n(\varphi)=
 \inf_{P\in\mathcal V(\{1,2\})}
     \sum_{|k|\le(3/2)^n}|\widehat{\varphi(G_n-P)}(k)|.
$$
Use the harmonic parity sum
$B_N=\sum_{x\ge1}(2[T^Nx\text{ odd}]-1)/x$ in increasing
order of $x$. Then
$$
 \underline L(C_n(\varphi))\asymp_\varphi\overline L(C_n(\varphi))
  \asymp_\varphi d\asymp\underline L(B_N/N)\asymp\overline L(B_N/N).
                                                                  \tag{D}
$$
For $0<p<1$ with $\sum_{v\in\mathcal H}v^{-p}<\infty$ at
some tilt in L15482, set $a=2(1-p)/(2-p)$. Then
$$
 d\ll\min\left\{
    \underline L(R_{n,1}(I))^{1-p},
    \underline L(R_{n,2}(I))^a,\,
    \underline L(V_N/\sqrt N)^a
 \right\}                                                       \tag{E}
$$
with constants allowed to depend on the arc, tilt, and $p$.

## What it says

At scale $N$ after fitting only the ordinary cycle, an
extra cycle gives a positive limit. If none exists,
$W_N=V_N$ for $N\ge2$. Then the scale $\sqrt N$ gives
a positive lower limit exactly when some start escapes.
The larger finite fit in (A) still detects escape when
extra cycles are present. The tests (B) and (C) require
no cycle search. A positive part taken **after** comparing
the two blocks handles transients of arbitrary length.

## What it does not give

The comparisons give no decay on an arc along any
subsequence, no rate in (C), and no decision whether
either kind of miss occurs. The constants for a fixed
arc need not remain bounded on shrinking arcs.

## What was on file and what is new

L13902 counts returns to obtain the power sums for all
components together. L14361 distinguishes the cyclic
contributions by period through increments of a square
weighted by returns. Here (C) recovers only the escaping
components, from two ordinary reciprocal endpoint rows
and no return counts. L14040 uses maxima on restricted
sites. L14367 and L14426 study arc energy in the starting
variable of a finite miss, whereas the frequencies in
(A) are the endpoints themselves.

**The search behind “new”.** A search on 2026-12-26 of the
ledger, theory, research, and library Markdown used L13901,
reciprocal arrivals, harmonic endpoints, $\mu_{2N}$,
$\mu_{3N}$, $\mu_{4N}$, differences of consecutive blocks,
open arcs, boundary arcs, and localized Fourier coefficients.
It found the comparisons above and no matching arc law or
two-date ranking formula. No outside literature search
was made.

## Standing

Proved, tier 0, recorded by Plasma AI. A working argument
by an Astra writer gave the arc interpolation, cyclic limit,
escape law in the absence of extra cycles, and increment
bounds. A separate Astra reader, distinct from that writer
and this card's author, checked the whole argument. That
reader supplied the fit by periods through $N$ and the
two-date ranking argument. The Astra card author supplied
the positive part estimate (B), which the same reader
checked. The card author read the whole argument and
derived all parts including the extensions. No step rests
on a reading alone. No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (2)–(6)]]
gives the periodic numerator bounds, transported source
identity, and moments used in (A)–(D).
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_index|L15482]]
gives the positive mixture via its proof (7), the totals
by component, and the signed class comparisons for (A)–(E).
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]]
gives the comparison of harmonic parity with mean truncated
delay in (D). All inputs are used at their recorded standing.

## How to verify

In the [main proof](_proof.md) check the frequency count
uniformly in the location of the interval, then include all
fitted frequencies before applying the interpolation bound.
In the [finite escape tests](escape.md), check the sign when
cycle entry falls between the blocks, and the order of the
norms before and after sorting. For the [increment bounds](increments.md)
check the frequency gap before truncating the smoothed
coefficients. Run the [finite checks](evidence/_index.md).

## Roadmap

A vanishing lower limit of $V_N/\sqrt N$ on one fixed
arc would imply that all positive starts reach one.
The same conclusion would follow from a vanishing lower
limit of $R_{n,1}(I)$. Neither estimate is proved here.
