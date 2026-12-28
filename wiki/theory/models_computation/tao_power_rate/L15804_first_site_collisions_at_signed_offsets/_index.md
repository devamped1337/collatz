---
name: theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets
desc: |
  For fixed odd offsets of different valuations at three,
  determine the overlap of first-site laws. For pairwise
  distinct valuations find the independent collision
  probability and the conditional clocks using T1.
tags: []
sources: []
id: L15804
statement: |
  For fixed odd signed integers c use T_c(2u)=u,
  T_c(2u+1)=3u+(3+c)/2. Let X,Y be integers with Y,X/Y
  tending to infinity, T=log_2(X/Y), I=(Y/2,Y]. From a
  uniform integer 1<=x<=X write mu_{c,H}(y) for the mass
  of first entries into [1,Y] at y by date H, counting
  only x>Y. Allow nonnegative integral or infinite H.
  For any fixed finite list c_i with at least two distinct
  valuations a_i=v_3(c_i), r=min a_i, H tending to infinity,
  h=min(H,T),
   sum_{y in I} min_i mu_{c_i,H}(y)
     ~ Y h^(r+1)/(2*3^r (r+1)! X),
  with normalized common mass o(1) in total variation
  from uniform on multiples of 3^r in I.
  For d>=2, a_1<...<a_d, assume the T1 residue sum in
  L15322(c). Set gamma=1-(log_2 3)/2 and
  sigma=(log_2 3)/(2 gamma^(3/2)). If (H-T/gamma)/
  (sigma sqrt(T)) tends to finite z or positive infinity,
  the probability of a common positive-time first site for
  independent starts by H is asymptotic to
   2 Phi(z) product_{i<d} T^(a_i+1)/((a_i+1)! X),
  Phi the standard normal distribution function. Given
  agreement, site valuations a_{d-1},a_d each have
  probability tending to 1/2. Given either valuation a_j
  and agreement, the site law differs by o(1) in total
  variation from the conditional entry law for c_j by H.
  The jth standardized clock tends to a standard normal
  truncated above at z, independent in the limit of the
  other paths' ordered odd departure dates and entry dates
  scaled by T. These latter blocks tend jointly to
  independent order statistics of k_i+1 uniform [0,1]
  points, k_i=min(a_i,a_j), with exactly k_i odd departures
  with probability tending to one. [map: shortcut T_c]
status: proved
tier: 0
depends_on: [L15322]
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T05:04:27Z
---

# theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/_proof|_proof]]: Enumerate the words giving a different terminal valuation.
Derive the single clock law after removing powers of three.
Compare the contributions of all site valuations.

[[theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/evidence/_index|evidence/]]: Compare the full forward and inverse tables for short
words and both signs. Check the two leading exponents.

***

**Under the T1 hypothesis and the stated deadline scaling,
agreement at distinct valuations at three selects each of the
two largest valuations with limiting probability one half.
Given agreement and the selected valuation, the matching
trajectory's standardized entry time tends to a standard
normal truncated above at $z$.**

## Statement

Use $T_c(2u)=u$, $T_c(2u+1)=3u+(3+c)/2$ with a fixed odd integer
$c$ of either sign. Write $a(c)=v_3(c)$. Use integers $Y,X$ with
$Y,X/Y\to\infty$ and set
$$
 T=\log_2(X/Y),\qquad I=(Y/2,Y]\cap\mathbb Z.
$$
Give each integer $1\le x\le X$ weight $1/X$. Let $\mu_{c,H}(y)$
be the mass of positive-time first entries into $[1,Y]$ at $y$
by date $H$. Initial visits and misses contribute nothing.
Use $H\in\mathbb Z_{\ge0}\cup\{\infty\}$. All claims about
common sites use independent starts and the same $X,Y$.

For any fixed finite list of offsets with at least two different
valuations, put $r=\min_i a(c_i)$. For $H\to\infty$, set
$h=\min(H,T)$. Then
$$
 \sum_{y\in I}\min_i\mu_{c_i,H}(y)
   \sim \frac{Y h^{r+1}}{2\cdot3^r(r+1)!\,X}.                     \tag{1}
$$
This describes the common mass on actual landing sites. It does
not include agreement on missing the cutoff. Its normalized law
is within $o(1)$ in total variation of the uniform law on the
multiples of $3^r$ in $I$.

For the next part use the residue sum T1 of the paper
in the form of [[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]](c). Take $d\ge2$ offsets with **pairwise distinct** valuations
$a_1<\cdots<a_d$ in that order. Use $H=\infty$, or a common
deadline with
$$
 \frac{H-T/\gamma}{\sigma_t\sqrt T}\to z\in(-\infty,\infty],
 \qquad
 \gamma=1-(\log_2 3)/2,\qquad
 \sigma_t=\frac{\log_2 3}{2\gamma^{3/2}} .
$$
For no deadline use $z=\infty$. Write $\Phi$ for the standard
normal distribution function. The probability of a positive-time
common first site satisfies
$$
 \sum_{y\in I}\prod_{i=1}^d\mu_{c_i,H}(y)
   \sim 2\Phi(z)\prod_{i=1}^{d-1}
             \frac{T^{a_i+1}}{(a_i+1)!\,X} .                      \tag{2}
$$
Conditionally on the event, the site valuation is $a_{d-1}$ or
$a_d$ with probabilities approaching $1/2$ each.
All other valuations together have conditional
probability tending to zero. Given either
valuation $a_j$, its site law differs by $o(1)$ in total variation
from the ordinary single-orbit law at offset $c_j$ conditional on
a positive-time entry by $H$.

Given this choice of $j$, the clock of start $j$, centered by
$T/\gamma$ and divided by $\sigma_t\sqrt T$, tends to a standard
normal conditioned to be at most $z$. Each other start $i$ makes
exactly $k_i=\min(a_i,a_j)$ odd departures with probability
tending to one. The successive dates of those departures and its
entry date, divided by $T$, converge jointly to the order
statistics of $k_i+1$ independent uniform points in $[0,1]$.
Conditional on the choice of $j$, these limiting blocks,
including the normal clock, are independent. In particular the entry date on a shallow block has
distribution function $u^{k_i+1}$ on $0\le u\le1$.

Here and below $v_3$ is the exponent of three in the
absolute value of a nonzero integer. Write $\Phi(\infty)=1$.

## What it says

The minimum in (1) measures how much mass the first-site
laws share. The product in (2) measures how often independent
starts end their first entrance at the same site. For
offsets $1,3,9$ and no deadline these are asymptotic to
$YT/(2X)$ and $T^3/X^2$ respectively. On the latter
event the selected valuation is one or two with equal
limiting probabilities.

## What it does not give

The collision formula requires pairwise distinct
valuations. It concerns independent starts, with one
sample per offset. Immediate entries are discarded
because even a small mass there can affect a rare event.
The cutoffs can grow at arbitrary relative rates subject
to the displayed assumptions. There is no statement about
continued agreement under the different maps.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]] gives a joint local limit for the ordinary
first site and its clocks. [[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719]] treats first-hit
laws for odd offsets prime to three and their dependence
on the size of a target set. [[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213]] counts signed
arrivals with prescribed residues at a unit target.
Here both the offsets and the final site may be divisible
by three. The different valuations give an exact cutoff
on the odd counts of all but one member in each of the
leading terms of the collision probability.

The search covered first visits for signed offsets,
simultaneous arrivals, collision laws, residue classes
and sites in growing targets. The proof counts the
short lists of odd departures directly, including the
first-entry restrictions.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
valuation enumeration and collision weights in the original
argument independently of the writers and the card author. The
card author derived the argument in full, including the
revisions. No step rests solely on a reading report.

**Dependency roles.** Formula (1) and the uniform
enumeration (3) in the proof are elementary. Formula
(2) and the conditional limits use the residue estimate
in [[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]](c), hence T1, for the single-trajectory
clock after removing powers of three. The argument
includes the transfer to signed offsets. No joint
local limit is assumed under conditioning on the rare
collision.

## How to verify

Read the [proof](_proof.md). Check the number of final
halvings imposed in (3), the normalization by $X$ and
the two leading terms of (5). From the repository
root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
