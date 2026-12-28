---
name: theory/g2_divergence/L16172_two_windows_for_escape
desc: |
  Two short phase intervals prescribe bits at odd departures.
  A positive start escapes exactly when no prescribed bit
  ever fails. A weighted contrast tends to the total escape
  mass. Its vanishing is open.
tags: []
sources: []
id: L16172
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, lg=log_2,
  theta=lg 3. From x let t_j list all dates t>=0 with T^t x odd,
  indexed from zero. Put K(t)=t+floor(lg(T^t x/9)),
  D_j(x)=K(t_(j+1))-K(t_j)-1, u_j(x)=frac(lg(x/9)+j theta),
  I_b=[b/2,b/2+1/64) for b=0,1.
  (a) D_j is binary. T^t x tends to infinity iff for both b
  and all j>=0, u_j(x) in I_b implies D_j(x)=b. After entry
  into a cycle with p odd sites a failure occurs within O(p^63)
  further odd steps with absolute constant.
  (b) As positive integers m tend to infinity,
  (64/m) sum_(x=1..m) sum_(j=0..m-1)
  D_j(x) ([u_j(x) in I_1]-[u_j(x) in I_0])/(x(x+1))
  tends to sum_(x escaping) 1/(x(x+1)). Zero limit is
  equivalent to absence of escape.
  (c) In any escaping interval of t shortcuts from x to x'
  with j odd departures and b increments of K equal to two,
  -1<b-(theta-1)j<1.386 and 0<=lg(x'/x)-theta j+t<0.386.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16170, L16171]
created: 2026-12-27T10:47:38Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16172_two_windows_for_escape

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16172_two_windows_for_escape/_proof|_proof]]: On an escape the total logarithmic correction is small
enough to force two bits on separate phase intervals. Every lap
contradicts one of them by irrational rotation. Edited orbits
show which exact edge hypotheses the test requires.

[[theory/g2_divergence/L16172_two_windows_for_escape/evidence/_index|evidence/]]: Check two forced bits below the correction cap, seven
control families and chains of congruence-preserving edits.

***

**A positive start escapes exactly when its odd departures pass two prescribed phase tests forever.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write $\lg=\log_2$, $\theta=\lg 3$, $\beta=\theta-1$. From $x$ list all odd departure dates $t_0<t_1<\cdots$, including zero if $x$ is odd. Put

$$
 K(t)=t+\lfloor\lg(T^tx/9)\rfloor,\qquad
 D_j(x)=K(t_{j+1})-K(t_j)-1,\qquad
 u_j(x)=\{\lg(x/9)+j\theta\},
$$

where braces denote fractional part. For $b=0,1$ take $I_b=[b/2,b/2+1/64)$.

**(a)** Each $D_j$ is binary. The orbit tends to infinity if and only if

$$
 \forall b\in\{0,1\},\ \forall j\ge0,\qquad
 u_j(x)\in I_b\ \Longrightarrow\ D_j(x)=b.
$$

After entry into a cycle with $p$ odd sites a failure occurs within $O(p^{63})$ further odd steps, with absolute constant.

**(b)** The following limit vanishes exactly when no positive start escapes.

$$
 \lim_{m\to\infty}\frac{64}{m}
 \sum_{x=1}^{m}\frac{1}{x(x+1)}
 \sum_{j=0}^{m-1}D_j(x)
 \left({\bf1}_{I_1}(u_j(x))-{\bf1}_{I_0}(u_j(x))\right)
 =\sum_{x\ {\rm escaping}}\frac{1}{x(x+1)}.
$$

**(c)** In any interval on an escape, take $t$ shortcuts from $x$ to $x'$ with $j$ odd departures and $b$ increments of $K$ equal to two. Then

$$
 -1<b-\beta j<1.386,\qquad
 0\le\lg(x'/x)-\theta j+t<0.386.
$$

## What it says

On an escape the logarithmic correction stays small enough that the next floor is forced in each interval. On a cycle each residue of the odd period gives a constant bit. The irrational rotation visits both intervals equally often in that residue, forcing disagreement and zero limiting contrast. The [proof](_proof.md) bounds the omitted tail beyond start $X$ by $64/(X+1)$, uniformly in the observation length.

For an escaping prefix with $J_t$ odd departures, $\theta J_t-t$ tends to infinity. Along any subsequence with $\lg(T^t x/x)/t\to v$ we have $0\le v\le\beta$, $J_t/t\to(1+v)/\theta$ and $b/t\to\beta(1+v)/\theta$.

## What it does not give

There is no deadline here for entry into a cycle. The weights give positive mass to each integer and make no assertion about natural density. A finite success does not certify escape. Even infinite success for a changed rule does not establish escape for $T$.

For example, fix $Q=2^s w$ with $s\ge0$ integral and $w$ positive odd divisible by three. On a selected chain of odd units modulo three with $x+1=2^{s+1}u$, replace $Tx$ by $Tx+Q{\bf1}_{u\ {\rm odd}}$. At sufficiently large initial sites this chain grows by at least a factor $4/3$ per step and passes both tests despite infinitely many changed edges. Each edit violates $2Tx=3x+1$.

## What was on file and what is new

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]] already gives more than the required first moment bound. Here the correction controls two specified windows at every odd index and yields a diagonal limit using only the clock and initial phases.

## Standing

Proved, tier 0. The statement and proof adapt internal notes on binary clock windows and modified shortcut rules. The card author derived the floor implications, rotation test, weighted limit and edited-chain induction at the two cited inputs. A GPT-6.3 Astra reader independent of the source writer and card author read the source argument and control code. The reading involved no replay or review of the adapted text.

**Dependency roles.** [[theory/g2_divergence/L16170_excess_over_all_components/_index|L16170]] bounds every escaping correction by less than $0.386$. The distance estimate in [[theory/g2_divergence/L16171_complexity_of_carry_words/_index|L16171]] gives the quantitative deadline on a lap.

## How to verify

Check both endpoints of each half-open window, then restrict rotation to one residue class of an odd period. Check the order of the finite-head and infinite-tail limits. Run the [finite checks](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16172_two_windows_for_escape/evidence/main.py
~~~

Compare phases by raising normalized rational numbers to the 64th power. Check the exact odd edge law and integer membership separately in the controls. The edited prefixes test the construction, while growth and recurring edits follow by induction.

## Roadmap

For [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] it remains to force one wrong bit at a prescribed phase for each start, or to prove that the contrast tends to zero. A cycle of any period contributes zero, so the limit cannot exclude extra cycles.
