---
name: theory/g2_divergence/L16101_many_odd_runs_before_contact
desc: |
  Many starts climb before any smaller start can meet
  them. At each selected high site every path from the
  entire starting range needs logarithmically many odd
  runs. The terminating version uses strict arrivals.
tags: []
sources: []
id: L16101
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2 and binary
  logs. For each epsilon>0 some c>0 works for all sufficiently
  large X. Put I=floor(log X). At least X^(1-epsilon) distinct
  odd m in (X^(49/50),X] have T^I m<m and a date 0<s<I
  with y=T^s m>X^(1+c) satisfying both conditions below.
  No 1<=v<m reaches any T^i m, 0<=i<=s, at any date.
  For every 1<=w<=X and t>=0 integral with T^t w=y, the
  parity word of the t departures from w contains at least
  c log X maximal nonempty runs of ones. In addition, using
  the strict arrival estimate L13814 (1) at target 1 and
  binary exponent zero, all the selected m can be required
  to reach 1 with y reaching 1 in at most 128 log y steps.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16101_many_odd_runs_before_contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16101_many_odd_runs_before_contact/_proof|_proof]]: Encode terminal residues by blocks of length one or two.
Exclude every short or long approach with few odd runs.
Count distinct least starts by marking later sites or
requiring a strict arrival at one.

[[theory/g2_divergence/L16101_many_odd_runs_before_contact/evidence/_index|evidence/]]: Compare the encoded blocks with direct iteration,
enumerate all paths from two finite starting ranges,
and check the marked sites of the least sources.

***

**For many starts a high site precedes any contact with a
smaller orbit, and every path to that site from the whole
starting range needs many runs of odd departures.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and
binary logarithms. A run of ones is a maximal nonempty
block of consecutive odd departures in a finite word.
Write $r_t(w)$ for their number in the parities of
$T^i w$ for $0\le i<t$.

For every $\epsilon>0$ there is $c>0$ such that for all
sufficiently large $X$, with $I=\lfloor\log X\rfloor$,
at least $X^{1-\epsilon}$ distinct odd integers
$m\in(X^{49/50},X]$ satisfy $T^I m<m$ and admit a date
$0<s<I$ with $y=T^s m>X^{1+c}$ such that
$$
 \begin{aligned}
 T^j v&\ne T^i m
       &&(1\le v<m,\ j\ge0,\ 0\le i\le s),\\
 r_t(w)&\ge c\log X
       &&(1\le w\le X,\ t\ge0,\ T^t w=y).
 \end{aligned}                                                 \tag{1}
$$
All dates and starts are integers. There is no bound on
$j$ or $t$.

**Terminating version.** Using the strict arrival estimate
of L13814 (1) at target one with binary exponent zero, one
can also require all the selected starts to reach one and
their respective $y$ to reach one within $128\log y$ steps.

## What it says

The first condition in (1) keeps every smaller orbit away
from the full prefix, including its last site. The second
applies also to the path of $m$ itself and to any path
from a larger start through $X$. In particular, allowing
a different start through $X$ to supply the same endpoint
cannot reduce the number of odd runs below the stated bound.

## What it does not give

The condition on runs concerns paths ending at the selected
site. There is no condition on every prefix of such a path.
The constants can deteriorate with $\epsilon$, and the
count gives no positive fraction of all starts.

## What was on file and what is new

[[theory/g2_divergence/L11813_least_ancestor_clean_rises/_index|L11813]]
uses the least positive start visiting a power of two.
[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_index|L14059]]
counts rises before contact and gives typical block
frequencies up to the crossing. These frequencies already
give many runs on the rising path itself. Here one
simultaneously excludes every path with few runs from
any positive start through $X$, irrespective of length.
A separate count places the endpoint in the basin of one.

**Scope of comparison.** The comparison covered the ledger,
least ancestor and first contact claims, research pages,
and library indexes on odd runs. It makes no claim of
outside priority.

## Standing

Author-recorded, tier 0. A working argument supplied the
use of distinct terminal residues, the separation by
word length, and the selection of terminating targets.
The card author (GPT-6) derived the proof, applying the
marking argument of L14059 to count distinct least starts
in the elementary case. No independent verification record
is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The [proof](_proof.md) gives the
first count directly. The terminating version alone uses
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
at tier 0 to count odd targets in one class modulo
$2\cdot3^{2h}$ at a time. Its proof is not repeated.

## How to verify

Check that the last blocks distinguish terminal residues,
and that a long incoming path with few runs has only
boundedly many visits per run to the target interval.
Check why two marked sites cannot coincide. For the
terminating version apply the uniform estimate before
summing over the classes.
The [[theory/g2_divergence/L16101_many_odd_runs_before_contact/evidence/_index|finite checks]]
compare the word construction with actual trajectories.

## Roadmap

The two counts have the stated scope. Neither controls
starts that fail to descend by the binary length of the
sampling interval.
