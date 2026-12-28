---
name: theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count
desc: |
  Reading a uniform binary word from the low end to
  estimate its odd count needs a sharp triangular profile
  of memory. The matching reader can fail on rare words.
  Correctness on every word requires a larger peak.
tags: []
sources: []
id: L16011
statement: |
  On nonnegative integers use T(2x)=x, T(2x+1)=3x+2.
  For uniform 0<=r<2^n let J_n count odd T^i r for 0<=i<n.
  Read all n bits once from least significant to most.
  Only state S_l survives after l bits. Rules can depend
  on n, position and coins C independent of r, with real
  output from final state and coins. Use binary logs,
  space W_l the log of the number of states at l, and
  e_n mean squared error for J_n. Set a=(log 3)/2,
  b=a/(1+a), g_l=min(a l,n-l). As n grows, e_n=o(n)
  requires H(S_l|C)>=g_l-o(n) uniformly over 0<=l<=n.
  A deterministic reader has W_l<=g_l+o(n) uniformly
  and gives J_n except with probability o(1/n), with
  e_n=o(n). Thus the optimal leading costs at this
  accuracy are b n+o(n) for peak space and
  (b/2+o(1))n^2 for the sum of H(S_l|C). If peak
  space is at most R n+o(n) for fixed 0<=R<b then
  liminf e_n/n >= (b/2) h_2^(-1)(1-R/b), with binary
  entropy inverted on [0,1/2]. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_proof|_proof]]: A shared suffix turns squared count differences into
Hamming distances. This forces the reader to remember
most of a site residue. Trimming atypical counts gives
the matching reader.

[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/evidence/_index|evidence/]]: Test the residue update against direct iteration.
Compare squared count differences with Hamming
distances over every common suffix.

***

**Estimating the odd count to mean squared error $o(n)$
requires peak memory of $bn+o(n)$ bits, where
$b=\log_2(3)/(2+\log_2(3))$.**

## Statement

Let $r$ be uniform among integers $0\le r<2^n$.
On nonnegative integers take $T(2x)=x$, $T(2x+1)=3x+2$
and put
$$
 J_i(r)=\sum_{0\le t<i}(T^t r\bmod 2).
$$
A reader gets all $n$ bits once, least significant
first, including leading zeros. After $\ell$ bits it
retains only a state $S_\ell$ in a finite set of size
$2^{W_\ell}$. Rules can depend on length, position
and coins $C$ independent of the word. Each update
uses the state and next bit. The real output $\widehat J$
uses only final state, length and coins. Count space
at cuts, with no charge for the transition rules.

Use entropy and logarithms in bits. Write
$$
 e_n=\mathbb E(\widehat J-J_n(r))^2,\quad
 a=\tfrac12\log 3,\quad b=\frac a{1+a},\quad
 g_\ell=\min(a\ell,n-\ell).
$$
For every sequence of readers with $e_n=o(n)$ as
$n\to\infty$, uniformly over $0\le\ell\le n$,
$$
 W_\ell\ge H(S_\ell\mid C)\ge g_\ell-o(n).
$$
A deterministic sequence with $e_n=o(n)$ achieves
$W_\ell\le g_\ell+o(n)$ uniformly and gives the exact
count except with probability $o(1/n)$. Thus the
optimal leading costs at this accuracy are $bn+o(n)$
for peak space and $(b/2+o(1))n^2$ for the sum of
conditional state entropies over all cuts.

For fixed $0\le R<b$, any sequence with
$\max_\ell W_\ell\le Rn+o(n)$ satisfies
$$
 \liminf_{n\to\infty} e_n/n
 \ge \frac b2 h_2^{-1}(1-R/b)>0,
$$
where $h_2(p)=-p\log p-(1-p)\log(1-p)$ with
$0\log 0=0$, inverted on $[0,1/2]$.

## What it says

The peak comes near $\ell=n/(1+a)$. Before it, the
site reached from the prefix sets the cost. After it,
only the low $n-\ell$ bits of that site matter besides
the count already accumulated.

## What it does not give

The upper bound permits errors on rare inputs. The
optimal error at each smaller budget is undetermined.
This result gives no prediction theorem for an invariant
Boolean label.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_index|L15550]]
reads Boolean marks exactly from the high end.
[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|L15551]]
prices a message about low digits for predicting a mark.
[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_index|L15471]]
bounds the mass a predictor assigns to a ternary class.
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
treats entropy of stationary source records. Here a
shared unread suffix forces the reader to retain the
entropy of a site residue even for an approximate count.

**The search behind "new".** On 2026-12-27 the ledger,
related theory and research pages and library indexes
were searched for streaming, one-pass readers, memory,
state entropy, odd counts and low-digit messages.
This comparison is internal. No outside literature
search was made.

## Standing

Proved, tier 0. The argument comes from working notes
on estimating odd counts. The card author (Codex, GPT-6)
reconstructed the entropy estimate, conditional variance
identity and reader, and checked the cut and continuation
identities on finite words. No independent verification
record is filed.

**Dependency roles.** The proof uses no other claim.
A separate GPT-6 reader checked the working argument at its
stated scope. This reading confers no tier.

## How to verify

In the [proof](_proof.md) check that conditioning on the
state leaves the suffix fresh, that the two copies have
the same prefix count, and that the residue loses only
one bit per step. The
[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/evidence/_index|finite checks]]
enumerate the updates and compare count differences
with departure disagreements.

## Roadmap

The stated profile is attained.
[[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/_index|L16032]]
determines the least number of states at every cut for
a deterministic reader correct on every word. The peak
is $qn/(1+q)+o(n)$ bits, where $q=h_2(p)=p\log_2 3$
and $1/2<p<1$. Thus $q>a$. The same state minima apply
to probability-one correctness on every word. At each
length one can fix coins that work for all finitely many
words simultaneously.
