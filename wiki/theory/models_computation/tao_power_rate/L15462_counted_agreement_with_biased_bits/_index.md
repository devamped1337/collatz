---
name: theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits
desc: |
  For a pair at a fixed integer displacement, counted disagreement
  by date n costs at most a constant times the sum of conditional
  input biases divided by sqrt n, plus the fair-bit error scale.
  The linear cost is sharp. Real dilations of words with prescribed
  bits have a bound independent of the ambient digit length.
tags: []
sources: []
id: L15462
statement: |
  For T(2x)=x, T(2x+1)=3x+2 on positive integers let J_t count
  odd departures before date t. Take any law of the n low bits
  b_0,...,b_(n-1) of x, n>=1, numbering from zero lowest. Put
  K=sum_j E |2 Pr(b_j=1 given bits below j)-1|. For every integer
  h choose any positive representatives x with x+h positive.
  The probability that (T^n x,J_n(x)) and (T^n(x+h),J_n(x+h))
  differ is independent of the representatives and at most
  C (sqrt(1+ln(2+|h|))+K)/sqrt n with C absolute. One may use
  instead for K the expected number of interventions when each
  step either uses a fresh fair bit or intervenes arbitrarily,
  deciding before the draw with access to the preceding history
  and independent randomization. For h=1 with the lowest k bits
  forced to ones, 1<=k<=n, others independent fair, K=k and
  the probability is at least c_0 min(1,k/sqrt n) for c_0>0 absolute.
  Fix c>0. As N grows take integers 1<=m<=N, 0<=k<=m,
  k log N=o(N). Let Z be uniform real in [0,2^m) subject to
  prescribing any k positions of its integer part. Take b real,
  lambda>0 with B=m+log_2 lambda>=cN and integer 0<=q<=cN/8.
  The law of floor(b+lambda Z) mod 2^q has K on its q bits
  bounded by O_c(k sqrt(ln(2+k))+2^(-delta N)) for delta=delta(c)>0.
  For each fixed A>0 it is within O_(A,c)(N^(-A)) in total variation
  of a law fair given lower bits outside a fixed set of at most
  O_(A,c)(k log N) positions. Both conclusions persist under odd
  integral affine maps of the residue. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135]
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/_proof|_proof]]: Generate conditional biases by predictable interventions.
Charge nonzero levels to moves, bound large ties by a
logarithmic potential, and count trials interrupted at small ties.

[[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/dilation|dilation]]: Smooth groups of prescribed digits on their own scales.
Distinct dyadic denominator exponents give distinct subset
sums, which bounds the number of biased bits. Entropy
controls the large biases.

[[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/evidence/_index|evidence/]]: Direct iteration checks forced prefixes, short tie words,
hold lengths, and the residue criterion. Rational dilations
test conditional bias sums including an odd affine change.

***

**The sum of expected conditional biases controls counted
disagreement even when a bit is forced in response to earlier
draws. Consecutive forced ones attain the linear cost.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers and
$J_t$ count odd departures before date $t$. Take any law
of the $n\ge1$ lowest bits of $x$, numbered from zero
at the low end. Define
$$
 K=\sum_{j=0}^{n-1}\mathbb E
     |2\Pr(b_j=1\mid b_0,\ldots,b_{j-1})-1|.
$$
For any integer $h$ choose positive representatives $x$
with $x+h>0$. The probability below is independent of those
choices, and for an absolute constant $C$
$$
 \Pr\big((T^n x,J_n(x))\ne(T^n(x+h),J_n(x+h))\big)
      \le C\frac{\sqrt{1+\ln(2+|h|)}+K}{\sqrt n}.
$$
One may use instead for $K$ the expected number of interventions
when each bit is fresh and fair except at interventions.
Decide before the next draw, using the past and independent
randomization. At an intervention the bit may be arbitrary.
For $h=1$ with the first $1\le k\le n$ bits forced to ones
and the rest independent fair, $K=k$ and the failure
probability is $\gg\min(1,k/\sqrt n)$.

For the dilation assertion fix $c>0$. As $N\to\infty$
take integers $1\le m\le N$, $0\le k\le m$ with
$k\log N=o(N)$. Let $Z$ be uniform real on $[0,2^m)$
subject to prescribing any $k$ bits of its integer part.
For arbitrary real $b$, $\lambda>0$ and integer $q$ with
$$
 B=m+\log_2\lambda\ge cN,\qquad 0\le q\le cN/8 ,
$$
the $q$ low bits of $\lfloor b+\lambda Z\rfloor$ satisfy
$$
 K\ll_c k\sqrt{\ln(2+k)}+2^{-\delta N}
$$
for some $\delta=\delta(c)>0$. For every fixed $A>0$ the
residue law is within $O_{A,c}(N^{-A})$ in total variation
of a law fair conditional on the preceding lower bits outside
a fixed set of $O_{A,c}(k\log N)$ positions. Within this
set the conditional laws may be arbitrary. Both conclusions
persist on multiplying the residue by an odd integer and
adding an integer.

## What it says

Earlier agreement persists, so testing at a single date tests
for having agreed by then. Even highly dependent input bits
can be used when their expected conditional biases have small
sum. For the stated dilation and $q\ge1$ the resulting cost
in the numerator is $O_c(k\sqrt{\ln(2+k)}+2^{-\delta N})$.
It does not grow with the number of free digits at fixed $k$.

## What it does not give

The estimate is one-sided for general input laws. It does not
identify a leading coefficient for small bias or give a
conditional law of the eventual components. The dilation
result uses a uniform real fractional part and a fixed set
of prescribed positions on the input side.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] controls coalescence on a fair block, including
general affine partners. [[theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_index|L14382]] changes one departure
parity, while [[theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history/_index|L15087]] treats prescribed observations after
an inverse cut. Here the bias is in the low digits of the
ordinary starting integer. The upper bound allows an
expected number of adaptive interventions. The dilation
estimate uses groups of prescribed digits and counts distinct
dyadic denominator exponents without requiring a rational
dilation factor.

**The search behind "new".** On 2026-12-26 the card author
searched the ledger, theory, research, and library pages
for prescribed input bits, exceptional digits, conditional
biases, predictable interventions, real dilations, and fair
bits with restrictions. The comparison included the fair
pair argument in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
This is a local search with no claim of outside priority.

## Standing

Proved, tier 0. An Astra writer supplied the working
arguments for exceptional positions, expected interventions,
and the dilation. A separate Astra reader independent of the
writer and card author checked these arguments including the
interrupted trials and the bias count. The Astra card author
read both texts and derived the estimates here, including
the drift bounds, group smoothing, and entropy calculation.
The lower example uses the following input as stated. Its
proof was not rederived for this card. The readings confer
no verification tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] supplies the fair lower bound
after the forced prefix, with an initial count offset and
integer intercept. The upper and dilation bounds are proved
directly here.

## How to verify

In [the pair proof](_proof.md) check conditioning before
the next bit, the two bounds on level exits, and the charge
for interrupted trials. In [the dilation proof](dilation.md)
check preservation of total mass and the order of replacement
of the conditional laws. The
[[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/evidence/_index|finite checks]] cover the residue
test, short tie words, and conditional biases.

## Roadmap

The total-bias bound and its linear dependence are proved.
The dilation estimate is an upper bound. It does not assert
optimality of its dependence on the number of prescribed digits.
