---
name: theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run
desc: |
  A least miss would force two distinct odd hits whose
  triples miss. One lies below the least miss and the other
  in a set of relative odd density 22/243. Tripling the
  least miss itself gives a hit.
tags: []
sources: []
id: L16010
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Let H be
  the starts reaching one. For odd z=2^h v-1 with v odd,
  G(z) means 3^h v=3 mod 4. Let E consist of positive odd q
  satisfying any row below (u odd positive, 3 does not divide u).
  q=3u, u=7 mod 8, u!=8 mod 9, G((9u-1)/2);
  q=9u, u=1 mod 4, u!=4 mod 9, G((27u-1)/2);
  q=9u, u=3 mod 16, u!=2 mod 9;
  27 divides q, q!=7 mod 8;
  b=v_3(4q+1)>=3, G(3q), and if b=3 then 3q=3 mod 4;
  243 divides 8q+1.
  E has relative natural density 22/243 among odds.
  Suppose m is the least positive integer outside H. Let M
  be the starts meeting its orbit, allowing different dates.
  Write m=2^k u-1 with u odd. Then k>=2 and 3 does not
  divide u. Call an odd x in H with 3x outside H a witness.
  There are distinct witnesses p,q with p=m/3 if 3 divides
  m and (2m+1)/3 otherwise, p=1 mod 4, 3p in M, 9p in H
  in the first case and M in the second. Also q in E,
  m<=3q<=3^k u<=(m+1)^(log_2 3), 3q+1 in H. If 3 divides
  q and G(3q) holds then 3q-1 in H. If 3 divides q and
  G(3q) fails then 3q-1 and 3q in M. If 3 does not divide
  q then 3q in M. The first max(1,k-2) orbit sites starting
  at m are odd misses with triples in H. For k>=12 at least
  2k-23 witnesses x>m with 3x in M are -57 mod 2^20.
  For k>=22 at least 2k-43 such x are -409 mod 2^34.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_proof|_proof]]: Track the components of the endpoints of odd runs. Exchange
the last step using the lift test, then count the resulting
classes and the transfers from negative offsets.

[[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/evidence/_index|evidence/]]: Check the local meetings for both tripling witnesses,
the two lists of offsets and the six residue counts.

***

**If a least miss exists, tripling it gives a hit. Tripling
two distinct odd hits gives misses.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
A hit reaches one, a miss never does. Let $H$ be the hits.
A witness is an odd hit $x$ with $3x$ a miss. For odd
$z=2^h v-1$ with $v$ odd write
$$
 G(z)\quad\Longleftrightarrow\quad 3^h v\equiv3\pmod4 .
$$
Define $E$ by the following disjoint rows of positive odd
$q$, using positive odd $u$ prime to three in the first
three rows. Its relative natural density among the odds
is $22/243$.

| Form | Additional restrictions | Relative density among odds |
| --- | --- | --- |
| $q=3u$ | $u\equiv7\bmod8$, $u\not\equiv8\bmod9$, $G((9u-1)/2)$ | $5/216$ |
| $q=9u$ | $u\equiv1\bmod4$, $u\not\equiv4\bmod9$, $G((27u-1)/2)$ | $5/324$ |
| $q=9u$ | $u\equiv3\bmod16$, $u\not\equiv2\bmod9$ | $5/648$ |
| $27\mid q$ | $q\not\equiv7\bmod8$ | $1/36$ |
| $b=v_3(4q+1)\ge3$ | $G(3q)$ and, for $b=3$, $3q\equiv3\bmod4$ | $1/81$ |
| $v_3(8q+1)\ge5$ | None | $1/243$ |

Assume a least miss $m$ exists. Let $M$ denote its meeting
component, allowing different dates. Write $m=2^k u-1$ with
$u$ odd. Then $k\ge2$ and $3\nmid u$.

**Two witnesses.** There are distinct witnesses $p,q$ with
$$
 p=\begin{cases}m/3&3\mid m,\\(2m+1)/3&3\nmid m,\end{cases}
 \qquad q\in E,\quad m\le3q\le3^k u\le(m+1)^{\log_2 3}.
$$
Here $p\equiv1\pmod4$, $m/3\le p\le(2m+1)/3<m$ and
$3p\in M$. Also $9p\in H$ if $3\mid m$ and $9p\in M$
otherwise. Always $3q+1\in H$. If $3\nmid q$, then
$3q\in M$. If $3\mid q$, the following alternatives hold.

- When $G(3q)$ holds, $3q-1\in H$.
- When it fails, both $3q-1$ and $3q$ belong to $M$.

**Reverse witnesses.** The first $\max(1,k-2)$ sites starting
with $m$ are odd misses whose triples hit.

**Long runs.** For $k\ge12$ at least $2k-23$ witnesses
$x>m$ with $3x\in M$ satisfy $x\equiv-57\bmod 2^{20}$.
For $k\ge22$ at least $2k-43$ witnesses $x>m$ with
$3x\in M$ satisfy $x\equiv-409\bmod 2^{34}$.

## What it says

Convergence is equivalent to tripling preserving hits on
$E$ alone. The same holds for the class $1\bmod4$ alone.

## What it does not give

The two test sets may overlap. The hit of $3m$ gives no
rule for passing hits through division by three. The proof
establishes neither preservation property.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_index|L15660]]
gives a witness between $m/3$ and $2m+1$ and matches offsets
at different exponents. Here the initial run gives a pair
of witnesses, one below $m$, and reverse witnesses.
[[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_index|L13850]]
uses the lift test to partition odd starts. Only the elementary
meeting property is needed here and is proved directly.
This comparison is limited to those two statements.

## Standing

Proved at tier 0. The card author (GPT-6) read the two
working arguments, reconstructed the meetings and density
calculation, and checked the negative offsets by iteration.
No other claim is required. No independent verification
record is filed.
A separate GPT-6 reader checked the working argument at its
stated scope. This reading confers no tier.

## How to verify

In the [proof](_proof.md), check $k=2$ separately and
distinguish the first failed tripling from the endpoint
of the run. The [[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/evidence/_index|finite checks]]
test the transfers and count the six rows with a valuation
cutoff.

## Roadmap

The witness implications are proved. It remains open
whether tripling preserves hits on $E$.
