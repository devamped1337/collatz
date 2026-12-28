---
name: theory/g2_divergence/L16160_automatic_value_sets/evidence
desc: |
  Check the odd-base loops modulo powers of two, the parity and
  endpoint bounds on finite intervals, and the digit representation
  of the four terms in the predecessor identity.
tags: []
sources: []
created: 2026-12-27T09:58:00Z
updated: 2026-12-27T09:59:25Z
---

# theory/g2_divergence/L16160_automatic_value_sets/evidence

[[theory/g2_divergence/L16160_automatic_value_sets/_index|..]]

[[theory/g2_divergence/L16160_automatic_value_sets/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16160_automatic_value_sets/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and the
repository checker. The smaller ranges below apply with `--quick`.

**(a) Odd bases.** In bases $b=3,5,7,9,15$, start with the digit 1,
repeat a block of length $l$ an even number of times, and end with
the digit $b-1$. Take $1\le l\le4$ (through 2 in quick mode).
Put $M=b^l$. The block represents $v=0,1,M-1$, padded to length $l$.
The coefficient of $M^{2j}$ for $2j$ copies is
$A=b(M-1+v)/(M-1)$. Put $h=v_2(M^2-1)+v_2(A)$.

For $r=9$ (5 in quick mode), the program appends the blocks directly
for $0\le j<2^r$. Their values modulo $2^{h+r}$ must fill exactly
the class of $2b-1$ modulo $2^h$. Applying $T^h$ to the least
nonnegative representatives must give every class modulo $2^r$.

**(b) Injective sets.** For every $1\le n\le13$ (through 7 in quick
mode) use all starts $1\le x\le 2^n$. The departure words must
exhaust the binary words of length $n$ with the binomial counts by
weight. Adding $2^n$ to a start must preserve its word and increase
the endpoint by $3^j$ for a word of weight $j$. The program checks
$$
 0\le 2^n T^n x-3^j x\le 3^n-2^n
$$
for every start. This gives the endpoint estimate on the part with
$5j\le3n$. For the number $C$ of remaining starts the entropy bound
is checked as $C^5(3^3 2^2)^n\le5^{5n}$.

**(c) Digit representation.** The test language accepts the positive
canonical numerals without two consecutive zeros. Its four states
are the start, the two possibilities for the last digit being zero
or nonzero, and a dead state. For padded words the program drops the
dead state and uses a new start to skip zeros. For $2x-dy=e$ with
$(d,e)=(1,0),(3,1)$ it sums the paths over output digits, keeping
only the integer remainders strictly between $-2$ and $d$. An extra
initial zero on the input allows overflow. The path counts are
compared with direct division and a test for consecutive zeros
starting at the low digits. The program compares the four terms
separately, including the original indicator and the singleton
with digits 101, to catch errors that could cancel after subtraction.

The test takes every word from the empty word through lengths
10, 7, 5, 4 and 4 in bases 2, 3, 5, 6 and 10 respectively (through
length 3 in every base in quick mode).

**Scope.** No escaping positive orbit is known. The test language
exercises the representation without assuming the predecessor
identity holds for it. These finite checks do not establish the
translation lemma, the limiting or density arguments, the span
argument for arbitrary automata or the state bound for an escape.
