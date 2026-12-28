---
name: theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs
desc: |
  A cutoff a growing distance below the input width keeps
  component masses in their natural proportions. At exponential
  cutoffs there is extra mass on odd terminals, including in the
  basin of one. This does not determine that basin's density.
tags: []
sources: []
id: L15870
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2 and let p be the eventual
  fixed point of P fixing odd x and sending even x to
  (3x+2^(v_2(x)))/4. Group starts whose T paths meet at
  possibly different dates into components C of natural
  densities d_C. Write C(x) for the component of x, E_B for
  summation over positive x through 2^B with weight 2^(-B),
  gamma=1-(log_2 3)/2, N=B/gamma and c0=sqrt(2/pi).
  For real B,L with g=B-L tending to infinity and
  L/sqrt(g) tending to infinity, the component vector
  sqrt(g/gamma) E_B [p(x)<=2^L] delta_C(x) tends in l1
  to c0 (d_C), also with strict cutoff. For every fixed
  continuous f compactly supported in (0,1), extended by
  zero, sqrt(N) E_B f(log_2(p(x))/B) delta_C(x) tends
  in l1 to (d_C) times the integral of
  f(a) c0/(2(1-a)^(3/2)) over (0,1). For fixed 0<c<1,
  A=B^(2/3), the component vector of odd terminals in
  (2^A,2^(cB)] with weights sqrt(N) E_B tends in l1 to
  c0 ((1-c)^(-1/2)-1) (d_C). The same limit holds with
  E_B replaced there by the average of E_b over
  [B,B+2 gamma], keeping A,N,cB fixed.
  [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13778, L13856]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_proof|_proof]]: Stop the upper comparison at a width above the cutoff.
For the lower comparison insist on survival to a fixed
date, then fit every retained input below the cutoff.

[[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/evidence/_index|evidence/]]: Check terminal descent at both cutoff conventions, the
early crossing bound, the represented size, and the
reflected live mass by exact integer counts.

***

**The mass gained by raising a terminal cutoff to a fixed
power of the input bound has the same component proportions
as the starts.**

## Statement

On positive integers put $T(2u)=u$, $T(2u+1)=3u+2$.
Let $P$ fix odd $x$ and take even $x$ to
$(3x+2^{v_2(x)})/4$. Write $p(x)$ for its eventual fixed
point, called the terminal. Two starts are in the same
component if their $T$ paths meet at possibly different
dates. Write $C(x)$ for the component of $x$ and $d_C$
for the natural density of $C$. Let $\delta_C$ be unit
mass at $C$. The first norm sums absolute masses. Write
$$
 E_B F=2^{-B}\sum_{1\le x\le2^B}F(x),\qquad
 \gamma=1-\tfrac12\log_2 3,\quad N=B/\gamma,\quad c_0=\sqrt{2/\pi}.
$$
Let $g=B-L\to\infty$ and $L/\sqrt g\to\infty$ with
$B,L$ real. Then
$$
 \sqrt{g/\gamma}\ E_B\big([p(x)\le2^L]\delta_{C(x)}\big)
        \longrightarrow c_0 (d_C)_C
                  \quad\text{in }\ell^1.                        \tag{1}
$$
This holds also for $p(x)<2^L$.

For each fixed continuous $f$ compactly supported in
$(0,1)$ and extended by zero, we have in first norm
$$
 \sqrt N\ E_B\big(f(\log_2(p(x))/B)\delta_{C(x)}\big)
 \longrightarrow (d_C)_C\int_0^1 f(a)\frac{c_0\,da}{2(1-a)^{3/2}}.
                                                                  \tag{2}
$$
For fixed $0<c<1$ put $A=B^{2/3}$. In first norm,
$$
 \begin{aligned}
 &\sqrt N\ E_B\big([2^A<p(x)\le 2^{cB},\ p(x)\text{ odd}]
                                                \delta_{C(x)}\big)\\
 &\qquad\longrightarrow c_0\big((1-c)^{-1/2}-1\big)(d_C)_C.
 \end{aligned}                                                    \tag{3}
$$
In (3) one may replace $E_B$ by the average of $E_b$ over
$B\le b\le B+2\gamma$ with $A,N,cB$ fixed.

## What it says

When $L=cB$ the total in (1) with the larger normalization
$\sqrt N$ tends to $c_0/\sqrt{1-c}$. The part through
$2^A$ has limit $c_0$. The extra mass includes the full
density share of the basin of one. The limit in (2) is
uniform against component weights of absolute value at
most one for each fixed $f$.

## What it does not give

There is no first-norm convergence to a continuous law
in the logarithmic coordinate. The component proportions
leave open the total density outside the basin of one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
studies the power of two dividing the terminal.
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]]
fixes a power of two under reciprocal weighting. Here the
cutoff on the terminal itself may have logarithm comparable
to $B$, even with $B-L$ tending to infinity arbitrarily
slowly. The law uses ordinary counts without averaging.

**The search behind "new".** On 2026-12-27 a search of the
ledger, related theory and research pages, and library cards
covered decreasing map, terminal valuation, large odd terminal,
and decreasing terminal. This is a corpus comparison only.

## Standing

Proved, tier 0. The statement and argument come from
Codex (GPT-6) working notes on terminal cutoffs. The
Codex (GPT-6) card author read the argument and derived
both transfer bounds and their component limits. No
independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** The author read the two statements
and used the following tier 0 estimates without deriving
them.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
removes the input trit with the maximum and endpoint
retained. Its bounded mean terminal valuation removes
the large powers of two in (3).
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a),(b)]]
gives the limiting law of the first tilted minimum and
identifies its component masses with the natural densities.

## How to verify

In the [proof](_proof.md) check the error at an early
crossing in the upper bound and the loss at small widths
in the lower bound. The
[[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/evidence/_index|finite checks]]
compare the killed recursion with direct descent and
test the size and reflection bounds.

## Roadmap

The cutoff law is proved.
[[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/_index|The law of the individual large odd roots]]
resolves the extra mass in (3).
