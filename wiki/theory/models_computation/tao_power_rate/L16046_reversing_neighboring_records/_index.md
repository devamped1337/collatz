---
name: theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records
desc: |
  The unused mean growth of the odd count gap determines
  the optimal fraction of surviving neighbors that can be
  matched to identical records in reverse order while keeping
  a binary prefix. One rule works at every deadline.
tags: []
sources: []
id: L16046
statement: |
  Use T(2u)=u, T(2u+1)=3u+2, J_t the odd count before t,
  Z_t(x)=(T^t x,J_t(x)), D_t(x)=(Z_t(x),Z_t(x+1)),
  A_t the event of distinct entries, G_t=J_t(x+1)-J_t(x).
  On common fair low bits let L=lim E abs(G_t),
  W_t=L-E abs(G_t). Then W_t is comparable to (1+t)^(-1/2).
  For integer B tending to infinity sample x uniformly on
  integers in [2^(2B),2^(2B+1)). Take any event E determined
  by the unordered D_B and contained in A_(2B). Let r be the
  maximal fraction of the octave covered by disjoint pairs
  x,z in E congruent mod 2^t with D_B(z) the reverse of
  D_B(x). Uniformly for t=o(B) and all E,
  r=(W_t/L)Pr(E)+o(1/sqrt(B(1+t))). For E=A_(2B),
  r is comparable to 1/sqrt(B(1+t)) through t<=cB for some
  absolute c>0, with the upper bound through B. For each t
  a nested sequence of partial involutions on the low b bits
  keeps all higher bits, reverses D_b and attains the displayed
  asymptotic after restriction to E whenever b tends to infinity,
  b<=B, t=o(b). At t=0 the fraction missed conditional on
  A_(2B) is O(1/b) for 1<=b<=B.
  The upper order on A_(2B) also holds for asynchronous affine
  reversals with two common positive slopes and deadlines
  <=(2-epsilon)B as specified below, with epsilon fixed in (0,1].
  For ordinary order on [2^b,2^(b+1)), let K_+,K_- count
  larger and smaller partners keeping t low bits and both
  Z records in order at respective deadlines m_i. Put
  d=min(b,min_i max_(0<=s<=m_i)(s-log_2(3) J_s(x+i))).
  For fixed A,C>0 some H gives K_+<=b^H 2^(d-t) always and
  1+min(K_+,K_-)>=b^(-H) 2^max(0,d-t) except with probability
  O(b^(-A)), simultaneously for t<=b and m_i<=b^C.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14401, L14552, L15406, L15410, L16045]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/_proof|_proof]]: Charge reversals to the first live tie. Couple exact records
after that tie, keep the later survival weights, and match
opposite multiplicities. A weighted triple bound gives the
rate when no prefix is required.

[[theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/evidence/_index|evidence/]]: Compare the nested matching to the exact maximum at each
deadline and charge full-octave matches to count ties.

***

**The price of reversing both records is the fraction of
the expected absolute count gap still to be gained.**

## Statement

On positive integers use $T(2u)=u$, $T(2u+1)=3u+2$.
Let $J_t$ count odd departures before date $t$,
$Z_t(x)=(T^t x,J_t(x))$, and put
$$
 D_t(x)=(Z_t(x),Z_t(x+1)),\qquad
 G_t(x)=J_t(x+1)-J_t(x).
$$
A star interchanges the two entries. Write $A_t$ for the
event of distinct entries. On fair low bits of $x$, put
$$
 L=\lim_{t\to\infty}\mathbb E|G_t|\in(0,\infty),\qquad
 W_t=L-\mathbb E|G_t|\asymp (1+t)^{-1/2}.
$$

For positive integral $B$ take $x$ uniform on the integers
of $[2^{2B},2^{2B+1})$. Let $E\subseteq A_{2B}$ be any
event determined by $D_B$ up to interchange, including
$A_{2B}$ itself. For $0\le t\le B$ define $r_B(t,E)$ as
the largest fraction of the **whole octave** covered by
disjoint pairs of distinct points $x,z$ in $E$ satisfying
$$
            x\equiv z\bmod 2^t,\qquad D_B(x)=D_B(z)^* .
$$
Uniformly along $B\to\infty$, $t=o(B)$, and all these events,
$$
 r_B(t,E)=\frac{W_t}{L}\Pr(E)+o\left(\frac1{\sqrt{B(1+t)}}\right).
 \tag{1}
$$
In particular $r_B(t,A_{2B})\sim2W_t/\sqrt{2\pi B}$ there.
It is comparable to $1/\sqrt{B(1+t)}$ throughout $t\le cB$
for some absolute $c>0$, with the upper bound through $B$.

For each fixed prefix length $t$ there is one sequence of
partial involutions on the low $b$ bits, $b\ge t$. Retain
the same higher bits on both sides. The rule preserves the
prefix and reverses $D_b$ exactly. Each pair once made
remains paired on all lifts. These rules attain (1) after
restricting to $E$ for any $b\to\infty$, $b\le B$, $t=o(b)$,
using the sequence for the specified $t$. At $t=0$ the
missed fraction conditional on $A_{2B}$ is $O(1/b)$
uniformly for $1\le b\le B$.

**Asynchronous reversals.** The upper bound for $A_{2B}$
through $t=B$ holds with constant depending on fixed
$0<\epsilon\le1$ if the record reversal is replaced by
$$
 T^{a_i}(x+i+Mh)=T^{b_i}(z+1-i+Nh)
 \quad(i=0,1,\quad h=0,1).
$$
Per pair take positive integer slopes $M,N$ common to both
identities and any nonnegative dates $a_i,b_i\le(2-\epsilon)B$.
On each side of each identity the parity word up to its date
must be the same at $h=0,1$.

**Keeping the order.** Instead take an integer $x$ uniformly
in $[2^b,2^{b+1})$. Let $K_+,K_-$ count larger and smaller
integers $z$ respectively in that octave congruent to $x$
modulo $2^t$, with $Z_{m_i}(z+i)=Z_{m_i}(x+i)$ for $i=0,1$.
Use binary logs and put
$$
 d=\min\left(b,\min_{i=0,1}\max_{0\le s\le m_i}
                    (s-(\log 3)J_s(x+i))\right).
$$
For fixed $A,C>0$ there is $H$ such that
$$
 K_+\le b^H 2^{d-t},\qquad
 1+\min(K_+,K_-)\ge b^{-H}2^{(d-t)_+}.
 \tag{2}
$$
The upper bound is deterministic for large $b$. The lower
bound holds outside probability $O(b^{-A})$ simultaneously
for integers $0\le t\le b$ and $0\le m_i\le b^C$.

## What it says

The leading fraction of survivors matched drops from one
at $t=0$ to $1-1/L$ at $t=1$, and tends to zero as more
bits are fixed. In the original order many alternatives
remain whenever both rows have contracted by enough.

## What it does not give

Permitting reuse of partners changes the counting problem.
Reversing both records preserves a product of two signed
differences. It cannot by itself force cancellation of that
product. Formula (2) counts partners separately for each
start and imposes no disjointness.

## What was on file and what is new

The signed change bound of L14552 already controls the
imbalance at $t=0$ by taking $Z_B$ as the label on the
octave of exponent $2B$ and removing the reciprocal weight
by partial summation. L15534 prescribes a binary prefix
for merger within an affine family. The comparison here
retains the prefix across two inputs, reverses both exact
records, and makes the substitutions compatible on lifts.
The fair pair estimates behind L14401 concern the chance
of survival for one pair. These comparisons are limited to
the indicated texts.

## Standing

The card author (GPT-6) read two working arguments about
reversed records, derived the stopped estimates and matching
bounds, and recovered the signed joint endpoint by restarting
the two walks at a fixed fraction of the deadline. The
following results are inputs. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
gives the intercept drift, wait estimates, and move count.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failures of counted agreement.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the fair leading constant, and
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
gives the fair signed path.
[[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/_index|L16045]]
removes a linear number of trits for a pair.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
supplies the fair triple moment bound for the rate at zero
retained bits. No integer label law is needed.

## How to verify

In the [proof](_proof.md) check that weighting by later
survival retains the precision of the record comparison.
Check the two different optimizations on the low residues
and on the full octave. The
[[theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/evidence/_index|finite checks]]
enumerate reversal partners and test the lifted rules.

## Roadmap

The optimal leading constant for a positive limiting ratio
$t/B$ is open.
