---
name: theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts
desc: |
  Reset the odd excess at deterministic cuts with no common
  grid required. Both record histories and every level count
  on all pieces together follow a fair walk before the
  critical time. To retain the final site use a short
  shortcut orbit at the end of the comparison.
tags: []
sources: []
id: L15872
statement: |
  On positive integers take T(2u)=u and T(2u+1)=3u+2.
  Read one as a step +1 and zero as a step -1,
  using the parities of departure sites for T. For any
  partition of a word into consecutive pieces reset the
  walk to zero on each piece. Record on each piece the
  full running maximum and minimum histories including
  date zero, the endpoint sum, and occupation counts at
  all integer levels counting only departure times.
  Write F for the ordered list of these observations.
  Fix 0<eps<1/2, eta>0, theta=log_2 3, gamma=1-theta/2,
  n=floor(B/gamma-B^(1/2+eps)), K=floor(B^min(eta/2,1/8)),
  t=n-K. As real B tends to infinity take x uniform among
  positive integers through 2^B. Uniformly for deterministic
  partitions of n steps whose distinct internal cuts are
  at least B^eta steps apart, the l1 distance of the law
  of F on the first n T steps from the law on n independent
  fair bits is O_(eps,eta,H)(B^(-H)) for each H>0. The
  same bound compares the joint law of F and T^n x with
  the following subprobability. Use t independent fair
  bits with sums S_i, put w_i=B-gamma i+theta S_i/2,
  and discard paths with some w_i<gamma B^(1/2+eps)/2
  through t. On each retained prefix sample every positive
  y through 2^w_t with weight 2^(-w_t), append the K
  departure bits from y, and return F and T^K y.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13856]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/_proof|_proof]]: Use two conditional digit statistics, with and without
a cut. For a cut in the right block reveal that block,
and otherwise keep its uncut observations. An entropy
estimate iterated over scales removes the input trit.

[[theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/evidence/_index|evidence/]]: Recover the two marks across a split and compare
conditional digit statistics before and after revealing
one gap. Test the ternary carry at every gap split.

***

**The cuts can be irregular, with arbitrarily short first
and last pieces.**

## Statement

For positive integers put $T(2u)=u$, $T(2u+1)=3u+2$.
Use the bits of a word as steps, one for $+1$ and zero
for $-1$. On an orbit the bits are the departure parities.
On a piece of length $l$ let $D_i$ be the sum of its
first $i$ steps, starting anew with $D_0=0$. Keep
$$
 \left(
   \left(\max_{0\le j\le i}D_j,\min_{0\le j\le i}D_j\right)_{0\le i\le l},
   D_l,\ \left(\sum_{i=0}^{l-1}[D_i=h]\right)_{h\in\mathbb Z}
 \right).
$$
For a partition into consecutive pieces let $F$ be the
ordered list of all these data, with the reset on every
piece. Denote the first $l$ orbit bits from $x$ by $W_l(x)$.

Fix $0<\epsilon<1/2$ and $\eta>0$. Set
$$
 \begin{gathered}
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 R=B^{1/2+\epsilon},\quad n=\lfloor B/\gamma-R\rfloor,\\
 K=\lfloor B^{\min(\eta/2,1/8)}\rfloor,\qquad t=n-K.
 \end{gathered}
$$
Take $x$ uniform among the positive integers through $2^B$.
Let $V_l$ be a word of $l$ independent fair bits. As real
$B\to\infty$, uniformly for deterministic partitions of
$n$ steps with distinct **internal** cuts at least $B^\eta$
steps apart, for every $H>0$,
$$
 \|\mathcal L(F(W_n(x)))-\mathcal L(F(V_n))\|_1
                        \ll_{\epsilon,\eta,H}B^{-H}.             \tag{1}
$$
The norm sums absolute masses.

To keep the final site as well, write $S_i$ for the
partial sums of $V_t$, $w_i=B-\gamma i+\theta S_i/2$,
and $E_w f=2^{-w}\sum_{1\le y\le2^w}f(y)$. Put
$$
 \nu=\mathbb E\left[
   [\min_{0\le i\le t} w_i\ge\gamma R/2]\
      E_{w_t}\delta_{(F(V_t W_K(y)),\,T^K y)}
                 \right],
$$
where juxtaposition joins two words before applying the
partition. Then
$$
 \|\mathcal L(F(W_n(x)),T^n x)-\nu\|_1
                         \ll_{\epsilon,\eta,H} B^{-H}.           \tag{2}
$$

## What it says

One comparison controls arbitrary tests of the entire
list for the chosen partition. For instance the allowed
levels may differ on every piece, and any collection of
occupation counts may be tested at once. Formula (2)
permits deterministic continuation from the actual final
site in the comparison.

## What it does not give

There is no assertion for adaptively selected cuts or
for observing many partitions jointly. In (1) the fair
walk has no final shortcut site attached. The estimate
concerns absolute errors and need not resolve probabilities
smaller than its error.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
retains one maximum with an excess and a site.
Here a single arbitrary cut inside a short comparison
allows two sets of records and level counts. Consequently
the long comparison needs no common spacing. For example,
three internal dates with successive gaps $l,l+1$ need
not belong to any one residue class with modulus greater
than one.

**The search behind "new".** On 2026-12-27 the ledger,
related theory and research pages, and library cards were
searched for irregular cuts, irregular partitions, running
extrema, record histories, and level occupation. This
comparison is confined to the corpus.

## Standing

Proved, tier 0. The argument comes from Codex (GPT-6)
working notes on record histories. The Codex (GPT-6)
card author read the source, derived the split at a
prescribed cut and its entropy bound, and derived the
two comparisons. No independent verification record
is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
is tier 0. The author read
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|its proof, Sections 1–3]]
and uses the endpoint progression (5) and the recovery
of the gap list in Section 2. The enlarged conditional
digit estimate is proved here.

## How to verify

In the [proof](_proof.md) check which block decides
the position of the cut, the conditioning used for
multiplication of the character moduli, and the leading
zeros of a fixed-length word. The
[[theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/evidence/_index|finite checks]]
test the splits and the conditional digit inequalities.

## Roadmap

The comparison for the stated deterministic partitions
is proved. The spacing hypothesis ensures at most one
internal cut in each short comparison.
