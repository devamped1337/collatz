---
name: theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights
desc: |
  For words in three integer alphabets, unequal probabilities
  of changing letters force repeated signed records. Eleven
  numerical bounds cover the rates used for half-turns.
tags: []
sources: []
id: L15650
statement: |
  Use base-two logs. Let theta=log 3, r=2-theta, s=2theta-3,
  d=log(S/4)-theta/2 and (u3,u8,u30)=(r-d,2s-d,d-s).
  Use integer alphabets I3,I8,I30 obtained by taking dot
  products with (3,2), (9,12,8), (81,108,72,96,64), respectively.
  For I3 use (2,2), (2,4), (4,4). For I8 and I30 start with
  2 or 4, then append one or two pairs (b,c), respectively.
  Each pair has b in {1,2,4}, c in {2,4}, b<=c and preceding
  entry <=2b. As t tends to infinity take N distinct words
  with u_q t+o(t) coordinates in each I_q and log N =
  (2theta/beta)t+o(t). Let mu be the maximum number of ordered
  pairs with one fixed nonzero vector of integer differences.
  For S=8.16 take consecutive closed beta intervals with
  endpoints 3.015,4.2,4.8,5,5.05,5.08,5.10,5.11,5.12.
  Respectively liminf log_N mu exceeds .669039, .396647,
  .304166, .280929, .266965, .257639, .252983, .248307.
  For S=8.08 take consecutive closed intervals with endpoints
  5.12,5.14,5.15,98/19. Respectively liminf log_N mu exceeds
  .253277, .248666, .245027.
  [map: integer differences in products of finite alphabets]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T23:08:19Z
updated: 2026-12-26T23:08:19Z
---

# theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/_proof|_proof]]: Pair words using a kernel built from unequal probabilities of
letter changes. Bound the entropy of the resulting signed
differences and certify the numerical rates.

[[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/evidence/_index|evidence/]]: Exact costs, entropy bounds and multiplicity exponents for
eleven products of three integer alphabets.

***

**For each specified product and rate, a single nonzero
vector of signed differences occurs in more than
$N^{.245027}$ ordered pairs of words for large $N$.**

## Statement

Form each integer letter by taking the dot product of an
allowed list with its row of weights.

| Alphabet | Allowed lists | Weights |
| --- | --- | --- |
| $I_3$ | $(2,2),(2,4),(4,4)$ | $(3,2)$ |
| $I_8$ | Start at 2 or 4 and append one pair | $(9,12,8)$ |
| $I_{30}$ | Start at 2 or 4 and append two pairs | $(81,108,72,96,64)$ |

Each appended pair $(b,c)$ has $b\in\{1,2,4\}$, $c\in\{2,4\}$,
$b\le c$ and the preceding entry at most $2b$. Use base-two logs
and put
$$
 \theta=\log3,\quad r=2-\theta,\quad s=2\theta-3,\quad
 d=\log(S/4)-\theta/2,\quad (u_3,u_8,u_{30})=(r-d,2s-d,d-s).
$$
For fixed $S,\beta$ in the table take $t\to\infty$ and
$N$ distinct words in the product of $b_q=u_qt+o(t)$
copies of $I_q$ for each $q=3,8,30$. Suppose
$\log N=(2\theta/\beta)t+o(t)$. An ordered pair $(x,y)$
has record $x-y$ as a vector of integers. Write
$\mu=\max_{v\ne0}\#\{(x,y):x-y=v\}$. The following lower
bounds hold throughout each closed interval.

| $S$ | $\beta$ | $\liminf\log_N\mu>$ |
| ---: | ---: | ---: |
| 8.16 | $[3.015,4.2]$ | .669039 |
| 8.16 | $[4.2,4.8]$ | .396647 |
| 8.16 | $[4.8,5]$ | .304166 |
| 8.16 | $[5,5.05]$ | .280929 |
| 8.16 | $[5.05,5.08]$ | .266965 |
| 8.16 | $[5.08,5.10]$ | .257639 |
| 8.16 | $[5.10,5.11]$ | .252983 |
| 8.16 | $[5.11,5.12]$ | .248307 |
| 8.08 | $[5.12,5.14]$ | .253277 |
| 8.08 | $[5.14,5.15]$ | .248666 |
| 8.08 | $[5.15,98/19]$ | .245027 |

## What it says

The three alphabets have 6, 40 and 428 possible nonzero
integer differences. The multiplicities within an alphabet
vary with the difference. The [proof](_proof.md) chooses a
different distribution of changes for each starting letter
in the two larger alphabets and bounds the entropy of the
signed record under a probability on word pairs. The lengths
and weights are those of blocks of two, three and five
odd dates in
[[theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/_index|L15651]].

## What it does not give

The repeated record need not be specified in advance. It need
not determine the ordered letters or their underlying marks.
The result assumes the stated product and rates. It makes
no assertion that words of a given rate arise from a cycle.
If $2\theta/\beta>\sum_q u_q\log q$, the ambient product
already has too few words for the hypothesis to hold.

## What was on file and what is new

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
bounds cycle counts under spread constraints.
Here the object counted is an ordered pair giving a common
signed record. The bound uses the actual multiplicities
of integer differences, with a cost on pairs of letters.

**The search behind "new".** On 2026-12-26 I checked the
claim ledger, cycle theory and research, frontiers, library
indexes and pending claim guides for repeated differences,
signed records, Hamming kernels and marked alphabets. I
found related estimates for differences of labels and no
such bound for these three alphabets. This comparison is
internal and makes no priority claim.

## Standing

Author-recorded at tier 0. The GPT-6 card author developed
the unequal probabilities, cost estimate and numerical
bounds using an earlier GPT-6 working argument for the
squared character kernel. The author derived all three
kernel estimates here and wrote the [certificate](evidence/_index.md).
A separate GPT-6 reader working on periods read the source
argument independently of the writers. The reader had
used related entropy arguments on sums of labels.
No independent verification record is filed.

**Dependency roles.** The proof derives the kernel and
entropy estimates directly. The linked claims provide
context and an application only.

## How to verify

In Section 1 keep the rounded counts fixed within each
source word before applying the positive semidefinite
bound. In Section 3 remove the diagonal only after using
$D<R$. Check that the mean cost inequality gives an upper
bound with the sign of the exponent in (A). The
[exact checks](evidence/_index.md) verify the row entropies,
negative type and the eleven strict comparisons.

## Roadmap

The cost construction applies to other finite integer
alphabets. Each new alphabet requires its own rate and
negative type checks.
