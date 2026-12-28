---
name: theory/g2_divergence/L16171_complexity_of_carry_words
desc: |
  At integer resolution r, the clock read at odd departures
  has O(r N^2 log(2rN)) words of length N across all positive
  starts, including repetitions. A common small set of odd
  sites meets all simple departures giving words outside
  the rotation language.
tags: []
sources: []
id: L16171
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, lg=log_2,
  theta=lg 3. From x let t_j be the successive odd departure
  dates, starting with j=0. For integers r,N>=1 put
  K_r(t)=rt+floor(r lg(T^t x/9)), omega=r theta,
  d=min_(1<=q<=N) dist(q omega,Z), L=1+max(0,lg(1/(Nd))).
  Read K_r(t_(j+1))-K_r(t_j) for 0<=j<N. A mechanical word
  is floor(u+(j+1)omega)-floor(u+j omega) for a common real u.
  (a) One set of O(r N L) odd integers meets the N departure
  sites of every nonmechanical word whose N departures are
  distinct, excluding the terminal site from the list.
  On pairwise disjoint infinite simple rays there are altogether
  O(r N^2 L) odd positions starting nonmechanical words.
  (b) Across all x including repetitions and mergers the number
  of distinct words is O(r N^2 L). For all integers k>=1,
  dist(k theta,Z) is at least an absolute positive constant
  times k^(-62). Thus L=O(lg(2rN)), and at each r there are
  infinitely many N with L absolutely bounded. All implied
  constants so far are absolute. Given N,r and message boundaries,
  valid words admit effective descriptions in at most
  2 lg N + lg lg(2N) + O_r(1) bits.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T10:46:58Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16171_complexity_of_carry_words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16171_complexity_of_carry_words/_proof|_proof]]: Assign short paths a weight according to phase and growth.
A single set of odd sites meets all simple nonmechanical paths.
Rotation floors determine prefixes up to one change, and a common
rational slope bounds the possibilities on repeated laps.

[[theory/g2_divergence/L16171_complexity_of_carry_words/evidence/_index|evidence/]]: Bound a rational function on 20,000 closed cells. Check
carry words, suffix witnesses and date allocations.

***

**The clock read between odd departures has a nearly quadratic upper bound on word growth in the window length at each fixed resolution.**

## Statement

On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$. Put $\lg=\log_2$ and $\theta=\lg 3$. Given $x$, let $t_0<t_1<\cdots$ list all $t\ge0$ with $T^tx$ odd. For integers $r,N\ge1$ put

$$
 K_r(t)=rt+\lfloor r\lg(T^tx/9)\rfloor,\qquad
 \omega=r\theta,\qquad
 d_N=\min_{1\le q\le N}\|q\omega\|_{\mathbb R/\mathbb Z},
 \qquad L_N=1+\max(0,\lg(1/(Nd_N))).
$$

Read the $N$ increments $K_r(t_{j+1})-K_r(t_j)$ for $0\le j<N$. A word is mechanical if for a common $u\in\mathbb R$ its entries are $\lfloor u+(j+1)\omega\rfloor-\lfloor u+j\omega\rfloor$.

**(a)** One set of $O(rN L_N)$ odd integers meets the departures of every nonmechanical word with distinct departure sites. The list consists of $T^{t_j}x$ for $0\le j<N$, excluding the terminal arrival. Over any family of disjoint infinite simple rays, the combined number of odd positions starting nonmechanical words is $O(rN^2 L_N)$.

**(b)** Across all positive integer starts, allowing mergers and arbitrary repetitions, there are $O(rN^2 L_N)$ different words. For every integer $k\ge1$,

$$
 \|k\theta\|_{\mathbb R/\mathbb Z}\gg k^{-62}.
$$

Thus $L_N=O(\lg(2rN))$. For each $r$ it is absolutely bounded along infinitely many $N$. All constants so far are absolute. Given $N,r$ and message boundaries, a word admits an effective description in $2\lg N+\lg\lg(2N)+O_r(1)$ bits.

## What it says

The [proof](_proof.md) assigns weight to short paths where the logarithmic correction could change the rotation floors. Cutting one edge per cycle and rounding the weights gives a common set of sites. At the first hit, the prefix is mechanical and the site fixes the suffix. Repetitions that avoid this set have a common rational slope on the repeated laps.

At fixed $r$ let $m(x)$ be the first nonmechanical length at each odd position on disjoint simple rays. Failure persists under extension. Grouping the finite $m(x)$ by powers of two gives, for every $\epsilon>0$,

$$
 \sum_{x:\ m(x)<\infty}
 \frac{1}{m(x)^2(\lg(2m(x)))^{2+\epsilon}}<\infty.
$$

## What it does not give

The word omits the intervening halving lengths. Numbering words by first appearance gives no time bound for decoding and no termination promise for invalid indices. The estimate on distinct words need not bound the number of starts giving those words.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]] compares binary lengths at neighboring starts in mean under a Subspace Theorem input. This count ranges over every start and every integer resolution. [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies stronger separation using a named irrationality measure. The weaker exponent here has its own elementary certificate.

## Standing

Proved, tier 0. The statement and proof come from internal notes on carry words and logarithmic separation. The card author derived the path covering, floor count, repeated-lap bound and separation argument at the supplied mesh inequalities, without independently enumerating the mesh. A GPT-6.3 Astra source reader independent of the source writer and card author examined the arguments and code. This reading covered the source only and carries no review tier.

**Dependency roles.** None. The proof includes the parity lift and the separation argument.

## How to verify

Track the final overhang in the date count, the half-unit spacing after cutting a lap and the terminal phase in the floor comparison. For repeated laps check uniqueness of the reduced slope before counting possible words. Run the [finite checks](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16171_complexity_of_carry_words/evidence/main.py
~~~

The mesh inequalities supply finite inputs to Appendix B. The sampled mechanical words and date counts check examples. The uniform bounds require the summation and covering arguments.

## Roadmap

[[theory/g2_divergence/L16172_two_windows_for_escape/_index|L16172]] uses separation to bound the wait for a contradictory bit after entry into a cycle. The word count here also applies if every orbit eventually repeats.
