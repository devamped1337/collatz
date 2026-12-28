---
name: theory/g2_divergence/L16199_squared_slope_maxima_through_157
desc: |
  The squared slope mass has a unique maximum at each return
  depth from one through 157. The orbit of 27 supplies the
  maximizing sites from depth 14 through 40. One wins at all
  other depths in the range. A bound for each rival controls
  the omitted starts.
tags: []
sources: []
id: L16199
statement: |
  For positive odd x let g(x)=v_2(3x+1), F(x)=(3x+1)/2^(g(x))
  and G_m(x)=sum_{i<m} g(F^i x). For each positive odd y put
  P_m(y)=sum_{F^m x=y} 9^m/(4^(G_m(x)) y^2).
  (a) The unique maximizing y among all positive odds is 1
  for 1<=m<=13, F^m(27) for 14<=m<=40 and 1 for 41<=m<=157.
  For 41<=m<=157 its lead over every other site is at least
  5890 times 10^(-15). Restricting to starts x<=32767 makes 53
  a maximizer beating 1 at m=85.
  (b) Set B_0(y)=1. For i>=1, d=3^(i-1), take B_i(y) equal to
  9/(1-4^(-2d)) times the sum of 4^(-g) B_(i-1)((2^g y-1)/3)
  over 1<=g<=2d with 2^g y=1 mod 3. Then P_m(y)=B_m(y)/y^2.
  (c) For C=7*2^29-1 all 1879048192 positive odd starts through C
  hit 1. The maximum first date in odd returns is 394, counting
  date zero for x=1. For every m>=139 and y!=1 the contribution
  from x>C to P_m(y) is at most 21398 times 10^(-15).
  [map: odd return F]
status: proved
tier: 0
depends_on: [L16197]
created: 2026-12-27T11:50:07Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16199_squared_slope_maxima_through_157

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16199_squared_slope_maxima_through_157/_proof|_proof]]: Bound all rivals of one by their first arrival dates and their
routes through 53. Control the omitted sources by parity counts
and thirteen rounded inverse rows.

[[theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence/_index|evidence/]]: Check the moving maximum through depth 46 and the lead at one
through depth 157 by a first-hit census with upward rounded charges.

***

**One wins every comparison from depth 41 through 157. At depth
85, stopping the sum at 32767 instead puts 53 above one.**

## Statement

Use positive odd starts and endpoints. Put $g(x)=v_2(3x+1)$,
$F(x)=(3x+1)/2^{g(x)}$, $G_m(x)=\sum_{i<m}g(F^i x)$ and
$$
 P_m(y)=\sum_{F^m x=y}\frac{9^m}{4^{G_m(x)}y^2}.
$$

**(a) Maxima.** The unique maximizer over all positive odd $y$
is given by the following table.

| Odd returns $m$ | Maximizing site |
|---|---|
| $1\le m\le13$ | $1$ |
| $14\le m\le40$ | $F^m(27)$ |
| $41\le m\le157$ | $1$ |

In the last range $P_m(1)-P_m(y)\ge5890\cdot10^{-15}$ for every
$y\ne1$. In the sum restricted to $x\le32767$ at $m=85$, the site
$53$ is a maximizer and beats $1$.

**(b) Values.** Put $B_0(y)=1$. For $i\ge1$ set $d=3^{i-1}$ and
$$
 B_i(y)=\frac{9}{1-4^{-2d}}
 \sum_{\substack{1\le g\le2d\\2^g y\equiv1\pmod3}}
 4^{-g}B_{i-1}((2^g y-1)/3).
$$
Then $P_m(y)=B_m(y)/y^2$, in particular at the sites in (a).

**(c) Omitted mass.** Set $C=7\cdot2^{29}-1$. All $1879048192$
positive odd starts through $C$ hit one. The largest first date
in odd returns is $394$, using date zero at one. For every
$m\ge139$ and $y\ne1$,
$$
 \sum_{\substack{x>C\\ F^m x=y}}\frac{9^m}{4^{G_m(x)}y^2}
 \le21398\cdot10^{-15}.
$$

## What it says

In units of $10^{-15}$, at most $19173$ comes from starts that
stay above the cutoff for thirteen odd returns. For the other
starts a single rival fixes a common first date $t>m$ at one,
if it ever gets there. First entry at date $j\le13$ leaves a
date of $t-j\ge127$ in the table. The rounded upper charge of
$2225$ uses only these records and covers every required $t\ge140$.
The proof combines charges at each date before maximizing.

## What it does not give

The smallest certified margin occurs at depth 157. Its floor of
5890 in units of $10^{-15}$ bounds the true gap from below. The
lag seven there maximizes an upper bound on competing mass and
does not identify the runner-up.
The comparison stops at depth 157 and gives no eventual leader
or general convergence result.

## What was on file and what is new

[[theory/g2_divergence/L14076_merger_mass_and_first_meetings/_index|L14076]]
bounds peak variation for transported masses with deletions under
its stated hypotheses. The present calculation singles out the
maximizing sites for the squared weights. Its per-rival tail
estimate extends the comparison through depths 124 to 157.

## Standing

Proved, tier 0. The [proof](_proof.md) develops working notes on
squared slope maxima. It derives the survival estimate from
26 shortcut letters and the entry charge from thirteen inverse
rows. A GPT-6.3 Astra reader independent of the source and card
writers examined the source proof and code, taking the census
and exact numerical comparisons as inputs. No independent
verification record or formal proof is filed.

**Dependency roles.**
[[theory/g2_divergence/L16197_reverse_competition_and_path_length/_index|L16197]]
in sections 1 and 2 of its proof supplies the squared weight
identity, the total tail bound and the shortcut parity coding.

## How to verify

Check that jumps cannot skip one or 53. Check the route split
at all lags of at least two, the integer field sizes and the
cutoff on first dates in the entry table. From the repository
root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence/main.py
~~~

The [finite checks](evidence/_index.md) use exact comparisons before
display rounding. The full census needs 64-bit NumPy, a 3.5 GiB cache and
additional working memory. Allow 5 GiB in all. The quick mode
checks depths through 46, the partial sum at 85, the survival
bound and a small census. It cannot certify the last range.

## Roadmap

To extend the table, sharpen the bound on each rival or enlarge
the census. For [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]]
the criterion in L16197 requires decay of the maxima over unbounded
depths.
