---
name: research/g2_divergence/ks_mass_closing_composite_l565/routes/st_free_charge_financing
desc: |
  The proposed linear bound on chained runs fails in the finite
  census at j = 10 and j = 16–30. On one distinct orbit L14637(e)
  controls the sum of run counts in all down-windows. The census
  over all exits and the charges of up-windows remain separate.
tags: []
sources: []
status: open
created: 2026-07-31T09:20:00Z
updated: 2026-12-26T05:00:01Z
---

# research/g2_divergence/ks_mass_closing_composite_l565/routes/st_free_charge_financing

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/_index|..]]

***

**Status: open.** Recorded by its author; tier 0. Lead language throughout:
navigation, never standing.

**Independent verification.** The independent verification cycle that
adjudicated this route (three of its six verdicts concern this route) is
preserved at
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/_index|evidence/verify/]]:
the report of record, the README recording all six verdicts, and the runnable
legs behind the corrections this page carries (the exact slope gap, the
corrected scopes, and the `j = 100000` crossing cell). Every verdict there is
refuted-as-stated, and the record moves no tier.

**The defect this route repairs.** The composite's ST-free charge route
(hypothesis (2)(ii): O(j^2) per window) charges each window the tier-0
per-run cap 2L\*(j)-1
([[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)) times a
"chain factor ~0.66j" — and that factor is UNSOURCED: it occurs only inside
L565/L416's own statements, evidence docstrings, and the two G3 doors, and
no filed row states a per-window run-multiplicity bound of any shape. Its
two candidate sources both fail at scope level: L535's sharing constant
S_j = g\*(j)+G_eps(j)+1 is an unexpanded source object (an open row, g\*-laden —
not ST-free in any scope-relevant sense), and the definitional bound
runs per window ≤ gap gives a linear bound on windows of bounded
gap relative to $j$. For the longer gaps the ceiling in
[[theory/g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]](v)
and [[theory/g2_divergence/div/L341_spray_window_census/_index|L341]]
allows order $j^{3+\epsilon}$ runs per window. Multiplying this
ceiling by a count bound of order $2^j/j^4$ and a per-run price of
order $j$ would not prove summability. For down-windows on one orbit,
Section 4 of the [[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_proof|proof of L14637]]
instead sums the lengths before pricing the runs. The charge of
an unrestricted up-exit window and the
[[research/g2_divergence/ks_mass_closing_composite_l565/leads/lemma_st_statement_absence/_index|scope of Lemma ST]]
still require separate arguments.

**The sliver.** Three distinct threshold functions ride one 0.66j-shaped
display: the far-band gap threshold r(j)+1 ~ j/log2(3) = 0.6309j
([[theory/g2_divergence/div/L538_far_band_window_cap/_index|L538]]), the charged
class's boundary Theta_eps(j) = j/1.50658 = 0.6637j (L341(vi), T3a), and
the charge's own constant g\*(j) ~ j/h_inf = 0.6642j (L341's
capacity-crossing erratum; L536(i)'s evidence certifies 1/h_inf in
(0.6641, 0.6642)). The slope gap is exactly 1/1.5056439 - 1/1.50658 =
468050000/1134186493431 ~ 0.00041267 (the decimal is a truncation), so the band (Theta_eps(j), g\*(j)) — beyond-threshold, non-dipping
eligible, below the capacity crossing — holds ~0.95 integer gap values at
j = 2311 and grows without bound. On that sliver the chain factor IS
definitionally financed (runs <= gap <= g\*(j)), so the per-window charge
(2L\*(j)-1)(g\*(j)+1) ~ 0.88j^2 rides L343(a) plus definitions.

**One orbit and the census over all starts.** Give the pinned Lemma-ST
class priority. On its complement let $c(W)$ count the maximal
constant-block segments strictly after the exit through the first
return, and put $C_j=\lfloor(66j+100)/100\rfloor$. On a single
distinct orbit the number of down-windows with $c(W)\le C_j$ is at
most $2^j/j^4$ for $j\ge862$. For the others, and even for the union
of the two classes, L14637(e) gives
$$
          \sum_W c(W)\le\sum_W g(W)<17.43\cdot 2^{hj},
                 \qquad h=0.9499555\ldots.
$$
It uses disjoint dates. For the separate census over all possible
exits, distinct windows can share a tail. L341(iii) does not yield
the weighted estimate by the proposed summation below. The (DECAY)
test concerns this stronger census. Neither finite proxy pins the
exact threshold or the class of Lemma ST.

**What follows.** [[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_index|L14637]]
(tier 0) supplies the counts of L565(2)(ii) and (iii) for these
down-windows. With the assumed per-run charge, the total cost at
level $j$ after multiplication by $2^{-j}$ is $O(j2^{-(1-h)j})$.
The identification of the convention, the charging rules, the
up-windows, and dominance over the target sum are separate steps.

**First probe (cheap, decisive both ways).** Extend the L341-style
exhaustive orbit-free census (j = 10/12/14, exact integers, minutes of
runtime) to tabulate per level (i) the maximum runs chained by a returned
non-dipping beyond-threshold window and (ii) the gap-weighted count
Sigma_g g W_j(g) over gap > Theta_eps(j), against the 0.66j display and the
2^j/j^3 shape. Shape-consistent output validates the mint and re-poses
hypothesis (2)(ii) on it; a small-j window chaining more than ~0.66j runs
forces the citable form to demote the ST-free route to the
sliver-plus-corridor classes. Either outcome sharpens this claim's
charge financing in citable form.

**Delivered-form note (the sentence above is the pre-registered wording,
kept in place; superseded as delivered, citable never relied on — the
L416–L419 shape).** The probe fired the failure branch, and the delivered
citable form differs from the pre-registration in two honest respects:
(a) a finite shape-consistent output could only ever have supported the
finite shape, never validated an asymptotic mint; and (b) the delivered
split does not demote the ST-free route to the sliver-plus-corridor
classes — it exposes a separate high-chain weighted residue (clause (iii)
on the claim page), a weaker consequence than the pre-registered demotion
and honest to what the census actually forces.

**First-probe record (integer-exact; lead language).** The j <= 14
exhaustive census ran at j = 10/12/14 under two rounded threshold
proxies — exact Theta_eps is unpinned per the three-constant display
above, so evidence/FORMULATION.md registers the proxies, the eps = 1
non-dipping predicate, and an exact post-exit chained-run convention
before enumeration (evidence/: probe.py, verdict.json, table.txt,
replay_witness.py, first_failure_replay.txt). The sweep is exhaustive
over every odd down-exit in B_j: 103/251/1,088 returned windows at
j = 10/12/14, positive-carry pin and no-skip return checked on every
retained window. First registered display failure: j = 10, exit 1029
(first return 1079, gap 29, valuation sum E = 46), chaining 18
post-exit run segments — 18 > 0.66·10 + 1 = 7.6 by exact
cross-multiplication, independently replayed value-by-value; both
proxies also show violations at j = 14 (max chained runs 20 at j = 10).
The census fires the pre-registered failure branch: the 0.66j-shaped
chained-run display fails as instantiated. The delivered citable form
retains a high-chain residue rather than charging every window at O(j^2)
— a weaker consequence than the pre-registered demotion wording (the
delivered-form note above records the difference). The normalized gap-weighted
coefficients are exact and highly nonmonotone (Q_10 = 129375/128,
Q_12 = 999/16, Q_14 = 489461/2048 under proxy A), so the three small
levels alone do not decide an eventual bound of order $2^j/j^3$ for
the census. They test the rounded thresholds, exponent slack one, and
post-exit segments. They do not decide other threshold or segment
conventions. L14637(e) uses the actual dates on one orbit, information
absent from the census.

**Citable three-way split forced by the probe (tier-0 candidate
composition).** For each pinned level j, define disjoint classes in priority
order:

1. `ST_j`: windows in the eventual source-verified Lemma-ST scope;
2. `LOW_j`: windows outside `ST_j` with `100c(W)<=66j+100`;
3. `HIGH_j`: windows outside `ST_j` with `100c(W)>66j+100`.

The LOW/HIGH proxy census, before any ST removals, records respectively
`8/38, 16/0, 86/17` at j=10/12/14 for proxy A and
`5/38, 10/0, 70/17` for proxy B. The HIGH chain-weighted sums are
`578,0,217` under both proxies at those levels. Removing a future pinned ST
class can only
reallocate some of those windows to the priority class; it cannot justify an
asymptotic cap. LOW has conditional quadratic charge per window. HIGH
requires $\sum_{W\in{\rm HIGH}_j}c(W)=O(2^j/j^3)$, covered by
L14637(e) for down-windows on one orbit. This bound differs from the
bound on the threshold
sliver `Theta_eps<gap<g*`, where `runs<=gap` is definitionally available once
the exact threshold is pinned.

The summability calculation is exact at the big-O interface:
ST gives `O(j)*O(2^j/j^3)*2^-j=O(j^-2)`; LOW gives
`O(j^2)*O(2^j/j^4)*2^-j=O(j^-2)`; HIGH gives
`O(j)*O(2^j/j^3)*2^-j=O(j^-2)` after weighting by `c(W)`. The finite census
does not establish any of the three asymptotic hypotheses. The Lemma-ST
source-level scope check remains cross-horn entry 6's explicit debt.

**The available counting bounds are exhausted on this class (leg (i) GRAVED;
tier 0;
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/census_horizon/_index|census_horizon]]
+
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/_index|extended_levels]]
under L565's evidence).**

The class this route must finance is
`C_j = { non-dipping, cheap, gap g > Theta_eps(j) }` with
`Theta_eps(j) -> j/1.50658` (L341(vi)) and **no upper bound on `g`**, and the
target is the gap-weighted sum
`S_j = sum_{g > Theta_eps(j)} g N_j(g) = O(2^j/j^3)`.

Write, for the tightest honest form of the filed census on this class,

```
B(g,j) = sum_{E=E0}^{E0+2} C(E-1,g-1) (2^{max(j-E,0)} + 1),
E0(g)  = floor(g log2 3)  = (3^g).bit_length() - 1     (exact)
```

— three `E` values only, which is licensed by **L535's D3 weld** (an open row,
quoted with no proof in this tree: excess `>= 2` forces an interior dip, so
non-dipping ⇒ cheap) together with **L341(iv)**
E-confinement. Every statement below is therefore *a fortiori*: the honest
census is at least `B`.

**(A) The census's financing horizon lies below the class's own threshold.**
Bisecting `{g : B(g,j) j^3 <= 2^j}` exactly:

| `j` | low edge | `38.3 floor(log2 j)` | high edge | `Theta_eps(j)` | high − `Theta` | capacity | cap/`j` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 500 | 297 | 306 | 315 | 332 | −17 | 334 | 0.66800 |
| 1000 | 333 | 345 | 646 | 664 | −18 | 666 | 0.66600 |
| 2000 | 369 | 383 | 1307 | 1328 | −21 | 1330 | 0.66500 |
| 5000 | 417 | 460 | 3298 | 3319 | −21 | 3324 | 0.66480 |
| 10000 | 456 | 498 | 6617 | 6638 | −21 | 6645 | 0.66450 |
| 20000 | 492 | 536 | 13257 | 13276 | −19 | 13287 | 0.66435 |
| 40000 | 528 | 574 | 26539 | 26551 | −12 | 26570 | 0.66425 |

The table is self-validating against two filed facts before its verdict: the
low edge tracks L341(vi)'s recorded `G_eps(j) ~ 12.76(2+eps) log2 j`, and
capacity/`j` → `0.6642`, reproducing L341's errata capacity crossing (entropy
`1.50563`). **The high edge is below `Theta_eps(j)` at every level checked**: a
weighted summation of L341(iii) finances *no part* of this class. The `j^-4`
shape that clause (2)(ii) demands of the LOW count fails by a wider margin
(high − `Theta` = −22…−30 at `j = 1000…40000`). Asymptotically
high − `Theta ~ 0.000418 j − 1.993 log2 j`, first positive near `j ~ 7·10^4`
and then only a sliver of width `~0.0004 j` at the bottom of an unbounded
class. Computational evidence at the tested levels; the asymptotic line is a
display, not a theorem.

**(B) No `g`-nondecreasing per-gap bound can close the class WITHOUT a
support estimate (corrected scope).** At each fixed level the supported
`g`-range is finite — exits lie in the finite block `B_j`, so only finitely
many gaps carry returned windows; what is true is that **no filed row carries
a usable support bound**, not that the `g`-range is unbounded. Summing a
formal majorant `N_j(g) <= f(g,j)` with `f >= 1` nondecreasing in `g` over
all `g` diverges, but that neither proves the actual supported sum diverges
nor excludes closure by a nondecreasing bound combined with a support
estimate. Measured: `B(g+1,j)/B(g,j) = 4.284 / 4.293 / 4.294` at
`j = 1000 / 5000 / 20000` — strictly increasing, `~2^{2.1}` per gap-step.
Absent a support estimate, closure through this census needs a bound that
**decays** in `g`; no stronger "dead at any constants" conclusion is carried.

**(C) A decay statement on a filed row SUFFICES for the residue (sufficiency
only; the asserted equivalence is refuted).** Sufficiency:
with `N_j(g) <= 2^{j-cg}` on the class, `S_j <= 2^j T(c,j)` with
`T(c,j) = sum_{g>Theta} g 2^{-cg}`, and at `c = 0.07839` — L341(v)'s own decay
exponent, `log2 3 - 1.50658 >= 0.07838` bits per gap-step — `T(c,j) j^3 <= 1`
exactly at `j = 1000, 5000, 20000, 100000`, with
`T ~ 2^{-38}, 2^{-244}, 2^{-1023}, 2^{-5183}`: an exponential margin, not a
constant one. Necessity FAILS, by countermodel: put `g_j = j^2`,
`N_j(g_j) = floor(2^j/j^5)`, and `N_j(g) = 0` otherwise; then
`sum_g g N_j(g) <= 2^j/j^3`, yet for every fixed `c > 0` eventually
`j - c j^2 < 0` while `N_j(j^2) >= 1`, so `N_j(j^2) > 2^{j-cj^2}` — clause
(iii)'s shape holds and (DECAY) fails. Clause (iii) is therefore implied by,
not equivalent in shape to

> **(DECAY)** there are `c > 0`, `j_0` with
> `N_j(g, non-dipping, cheap) <= 2^{j - c g}` for every `g > Theta_eps(j)` and
> `j >= j_0`

and (DECAY) says precisely that **L341(v)'s Chernoff branch
`2^{2.768 + j - 0.07839 g}` continues to hold above the capacity crossing** —
equivalently that its second, growing term `2^{4.768 + 1.50658 g}` can be
deleted on the corridor channel. Recorded as a **sufficient condition** riding
a filed row's exponent — not an equivalent formulation (the countermodel above)
and not a reduction to a more tractable problem.

**(D) The exit-per-word factor is already saturated on the whole class; no
universal word-census exclusion follows from that alone (corrected scope).**
L341(ii) caps exits per valuation word at `2^{max(j-E,0)} + 1`, which
is exactly `2` once `E >= j`. On this class the cap is saturated everywhere:

| `j` | `Theta_eps(j)` | `E0(Theta_eps)` | `E0 − j` | exit cap | `g` where `E = j` |
|---:|---:|---:|---:|---:|---:|
| 1000 | 664 | 1052 | +52 | 2 | 631 |
| 10000 | 6638 | 10520 | +520 | 2 | 6310 |
| 100000 | 66376 | 105203 | +5203 | 2 | 63093 |

The class begins at `Theta_eps(j) ~ 0.6638 j`, above the saturation point
`j/log2 3 ~ 0.6309 j`, by the fixed ratio `log2 3 / 1.50658 = 1.0520...`
(rational proxy `79248/75329`) — a 5.2% margin at every level, not an
asymptotic accident. What saturation yields, exactly: the exits-per-word factor
contributes a constant `2` throughout the class, so any decay a census of the
shape *(admissible words) x (exits per word)* delivers must come entirely from
the admissible-word factor. Saturation does NOT make that factor nondecreasing
in `g` — a restricted word language can shrink with `g` — so no universal
"no census of that shape yields (DECAY)" conclusion is carried; the missing
object is an admissible-word count theorem. (A strip-confined refinement was
considered: non-dipping
confines the walk `S_t = t log2 3 - E_t` to a strip of width `O(log j)`, cutting
the word rate by a spectral-gap factor `2^{-Theta(g/log^2 j)}`. The assertion
that the refined rate is still `> 1` carries neither proof nor test here — it
is precisely the missing admissible-word theorem, not a consequence of
saturation.)

**Consequence for the route.** Leg (i) — "mint the gap-weighted per-level count
cap by weighted summation of L341(iii)" — is **graved**. The walling brick is
exact computation at the levels checked on the tier-0 row L341 and the open
row L535, not a prose judgment:
L341(i)+(ii)+(iii)+(iv) with L535's D3 weld, plus L341's own capacity-crossing
errata. Leg (ii) (L535's D3 weld) does not empty
the high-chain class either: D3 constrains the excess, never the gap, and the
registered `c(W) = 1 + #{level changes}` obeys only `c(W) <= g`. With the exit
cap pinned at `2`, the exits-per-word factor has nothing further to give;
whether a word census can still carry decay through its admissible-word factor
is exactly (D)'s open admissible-word question.

**(E) The route's replacement leg: the exit-side confinement census.** By the
Terras/Lemma-T correspondence each odd residue class mod `2^E` carries exactly
one valuation word, and `#{compositions of E} = 2^{E-1} = #{odd residues mod
2^E}`; hence the census counts `W_j(g,E)` **partition** the `2^{j-1}` odd exits
of `B_j`. L341(iii) discards exactly that structure when it multiplies a word
count by a per-word cap — which is why the word side runs past `2^j` while the
exit side cannot. So pose instead:

> **(EXIT-SIDE CENSUS)** bound the number of odd `x in B_j` whose forward
> Syracuse excursion below `2^j` stays above `2^{j-K}` for at least `T` steps
> before returning, `K = ceil(4 log2 j)`, `T > Theta_eps(j)`; the target needs a
> `j^{-4}` fraction of the `2^{j-1}` exits.

(D)'s saturation cannot bite here: nothing is counted per word. Measured
(`wiki/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/census_horizon/exit_side_survival.py`,
deterministic seeds, tail fit with the transient dropped), the
confined-excursion survival decays **geometrically**:

| `j` | `K` | dip floor | samples | fitted range | cost/step | L341(v)'s constant |
|---:|---:|---:|---:|---:|---:|---:|
| 60 | 24 | `2^36` | 40000 | T 40→59 | 0.0532 bits | 0.0784 |
| 100 | 27 | `2^73` | 40000 | T 67→99 | 0.0650 bits | 0.0784 |
| 200 | 31 | `2^169` | 20000 | T 80→119 | 0.0651 bits | 0.0784 |

within 17% of L341(v)'s certified entropy drift and rising with `j` toward it,
as the mechanism predicts (the wall penalty fades as the strip widens and the
pure drift cost dominates). With cost `c` the survival at `Theta_eps(j)` is
`2^{-0.664 c j}` against a requirement of `4 log2 j` bits: at the measured
`c = 0.065` the crossover is near `j ~ 900` and the margin then grows
exponentially against a polynomial, so **any proved `c > 0` suffices**. Sampled
rate measurement, explicitly not an asymptotic and not a proof.

**What the route owes, as one claim-sized object:** a first-passage /
confinement estimate for the Terras walk in a strip of width `Theta(log j)` over
`Theta(j)` steps against negative drift, with any per-step cost `c > 0`. The
constant is already certified on the *unconfined* walk (L341(v)); what is owed is
the transfer to the confined excursion. Adjacent live carriers for the
realizability side, if the confinement estimate is approached word-first
instead: L568's zero-run dictionary and two-prime coset minimum, L596's
least-representative floor.

**Threshold note (why leg (i) was the wrong instrument by construction).** For
`j > 271`, `Theta_eps(j) ~ 0.6637 j > 0.66 j + 1 = C_j` (the probe's own
`slope_A` threshold is `0.6637 j`), so *every* window in the class already
satisfies `g > C_j`. The condition `c(W) > C_j` therefore carries **no** gap
information: it is purely a level-oscillation-count condition. A gap-weighted
census leg must read it as a gap condition, and there is none to read.

**Scope of the split.** L341(iii) alone supplies neither count.
L14637 supplies the LOW count, and L14637(e) supplies the HIGH
weighted count for actual down-windows of one orbit with distinct
values. The argument gives no such bounds for a census across all
exits of the block.

**(F) Scope of the forcing evidence — what the census can and cannot test.**
The probe's non-dipping filter (`dip_floor = 2^(j - ceil(4 log2 j))`, `None`
when the exponent is negative) is vacuous BY REGISTRATION at the first-probe
levels (FORMULATION.md discloses it: at j = 10, 12, 14 the exponent is
negative), and vacuous IN EFFECT at every feasibly enumerable level: the
extended census (j = 16…30, exhaustive, two agreeing instruments sharing one
forward-enumeration core, so not independent of each other; a disjoint reverse
sample in the verification record reproduces j = 16, 18, 20) measures the per-level global interior minimum at
703 / 1,819 / 4,255 / 14,495 / 26,623 / 69,535 / 77,671 / 159,487 against
dip floors 1 / 2 / 4 / 16 / 32 / 128 / 256 / 1,024 — the filter excludes
nothing at the levels tested. The interior must return to the block.
Its measured minima include the peak records 703, 4255, and 26623.
The ratios of minimum to floor at the last four levels are about
832, 543, 303, and 156. Extrapolating a halving every two levels
would place the crossing near levels 44–46. The data do not establish
such an extrapolation.

1. **At the enumerated levels** both registered proxies give the
   same violations of the chained-run bound. They occur at level 10
   and at every even level from 16 through 30. In the latter range
   25–40% of qualifying exits violate it, with maxima of 29–92
   segments against bounds of 11.6–20.8. These exits need not belong
   to an orbit with distinct values.
2. **The corridor restriction is inactive in this census.**
   These samples cannot distinguish the filtered counts from the
   unfiltered counts. The exit-side confinement estimate concerns
   levels outside that observation.

The shape data at the same levels: LOW's normalized count
(`|LOW| j^4/2^j`) rises monotonically 78 → 1326 over j = 10…30, and HIGH's
normalized weighted sum (`(Σ_W c(W)) j^3/2^j`) rises 163 → 404 over
j = 20…30 (the 26–30 aggregates taken from the same instrument's
completed run). These data decide no asymptotic count over all exits.
For actual down-windows, the corresponding bounds follow from
L14637(e).

**Scope.** These are obstructions to *instruments*, not orbit claims. They
consume L341(i)'s pin `2^{E+1} > 3^g` — the `3x+1`-positive datum, which
reverses on the `3x-1` twin and changes the admissible `E` set — and touch no
separator (L260/L261/L321 are not consumed). No almost-all, genericity or
measure step occurs: every statement bounds one level's exact finite count.
Nothing here asserts an orbit kill, so the constant-stride ghost is not engaged.

**Sign-site.** The charged identity's +1s form a quartet, and the split
must respect it: one convention +1 (the charge/share endpoint — G4's
convention pin, movable only coherently with L535's sharing constant) and
three theorem +1s that cannot move (the census pin's exponent
2^{E+1} > 3^g, strict because the affine carry is positive — the +1 of
3x+1 itself; the crossing surplus #up = #down + 1 of L330(c); the carry's
positivity). No kill is claimed anywhere on this route: it finances a
CONDITIONAL cashing schema (this claim's own scoping), never an
unconditional DIV closure.

**Fences.** The recorded dead terrain beside the kill shell
(forced_window_reduction) is not consumed or contradicted here; the
L585 (tier 1) regular-variation fence stands as the prosecution check on any
weight-design shortcut attempted in place of the mint.
