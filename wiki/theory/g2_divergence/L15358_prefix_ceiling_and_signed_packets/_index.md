---
name: theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets
desc: |
  Taking absolute values after conditioning on the first third
  limits the exponent to less than 0.149. A signed reduction detects
  pairs within J/(25|B|) despite all other terms in their class.
  The upper bound on the signed sum remains open.
tags: []
sources: []
id: L15358
statement: |
  For n>=4 take N=8^(n-1) and the chart A of base-9 logarithms
  modulo 8^n of (1+sum_(1<=i<n) (o_i+e_i)(8/9)^i)/9, with
  fixed o_i in {0,2,4,6} and binary e_i. Write e(u)=exp(2 pi i u).
  For 2<=m<n, at each fixed prefix e_1,...,e_(m-1), the modulus
  of the mean of e(t a/N) over completions a has average over
  t=3 mod 8 modulo N at least cos(pi/8) gamma^(n-m-1),
  gamma=cot(pi/16)/8. At m=ceil(n/3), a bound O(N^-sigma)
  uniform over this frequency class for the sum over prefixes
  of the moduli of the inner sums divided by the total word count
  forces sigma<=-2 log(gamma)/(3 log 8)<1/6. This ceiling also
  holds deleting words constant in e_i from floor(n/2) onward
  and normalizing by the retained count.
  Take any nonempty set B modulo N, any subset of A x B, and
  positive integers R,J with RJ=N. Let C_d count selected pairs
  with a-b=d mod N, -N/2<=d<N/2. For 0<=c<J sum over d=c mod J
  to form Z_c=sum C_d D_R(d), D_R(d)=mean_(0<=t<R) e(t d/N).
  Let W_0=C_0 and for c>0 put W_c=J sin(pi c/J)/pi times
  sum C_d/d in that class. The Euclidean distance from
  (e(-c/(2J)) Z_c)_c to W is at most (1+2/pi) sum_d C_d/R.
  If L=C_d>=1 and |d|<=J/(25|B|), both |Z_c| and |W_c|
  exceed 7L/8 in its class. Two such pairs force both squared
  norms above one. [map: binary digits of the 9/8 recurrence]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T05:30:34Z
updated: 2026-12-26T05:30:34Z
---

# theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/_proof|_proof]]: Average the last free octal frequency digit at each branch.
In a packet, count the differences on the opposite side of
zero by fixing successive blocks of three binary digits.

[[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence/_index|evidence/]]: Direct prefix averages at the third split and signed geometric
sums for targets with a prescribed close difference.

***

**A very close difference survives even if all opposing terms in its
class are retained.**

## Statement

Let $n\ge4$, $N=8^{n-1}$, and $e(u)=\exp(2\pi i u)$. For binary
choices $e_i$ and fixed offsets $o_i\in\{0,2,4,6\}$ put
$$
 a=\log_9\left(\frac{1+\sum_{1\le i<n}(o_i+e_i)(8/9)^i}{9}\right)
 \pmod N.
$$
The argument is taken modulo $8^n$. The set of all $a$ is $A$.
Zero offsets give the odd legal residues of
$8M_{i+1}=9M_i-e_i$ with $e_0=1$, in logarithmic coordinates.

**Prefix bound.** For $2\le m<n$ let $P$ specify the bits at
indices 1 through $m-1$. Set $k=n-m$, $\gamma=\cot(\pi/16)/8$,
and define
$$
 U_P(t)=2^{-k}\sum_{a\text{ extending }P} e(ta/N),
 \qquad T_m(t)=2^{1-m}\sum_P |U_P(t)|.
$$
At every $P$ the mean of $|U_P(t)|$ over $t\equiv3\bmod8$
modulo $N$ is at least $\cos(\pi/8)\gamma^{k-1}$. Consequently,
for $m=\lceil n/3\rceil$, if $T_m(t)\le C N^{-\sigma}$ for
all these $t$ along any unbounded sequence of lengths, with fixed
$C,\sigma$, then
$$
 \sigma\le\frac{-2\log\gamma}{3\log8}=0.14893441859...<1/6.
$$
The same exponent ceiling holds if each inner sum omits the
words with $e_i$ constant from index $\lfloor n/2\rfloor$
onward and the sum of the moduli of these unnormalized sums
is divided by the total number of retained words.

**Signed packets.** Choose positive integers $R,J$ with $RJ=N$, a nonempty
set $B$ modulo $N$, and any subset of $A\times B$. Let $C_d$ count
its pairs with $a-b\equiv d\bmod N$, $-N/2\le d<N/2$.
For $0\le c<J$ put
$$
 D_R(d)=\frac1R\sum_{t=0}^{R-1} e(td/N),
 \qquad Z_c=\sum_{d\equiv c\bmod J} C_dD_R(d).
$$
Set $W_0=C_0$ and
$$
 W_c=\frac{J\sin(\pi c/J)}{\pi}
       \sum_{d\equiv c\bmod J}\frac{C_d}{d}
 \quad(0<c<J).
$$
Then
$$
 \left\|\big(e(-c/(2J))Z_c\big)_c-W\right\|_2
 \le \frac{1+2/\pi}{R}\sum_d C_d.
$$
If $C_d=L\ge1$ and $|d|\le J/(25|B|)$, both class magnitudes
exceed $7L/8$. Two such pairs force both squared norms above
one. Even one pair with $|d|=o(J/|B|)$ rules out a fixed margin
below one along that sequence.

## What it says

In [[research/kills_and_linear_floor/open_leads|the base-nine packet test in item 10]],
$R=2^{\lfloor401n/200\rfloor}$ and $B$ consists of the logarithms
of the integers $x\equiv1\bmod8$ with $|x|\le2^{\lfloor\sqrt n\rfloor}$
and $x\ne1$. For large $n$ the error above is $o(1)$ since at most
$2^{n-1}|B|$ pairs enter. This applies to the full pruned test
or to a specified truncation. In particular any cutoff on $|d|$
can be imposed before replacing the kernel by its signed pole.
In this application the squared norms also differ by $o(1)$.
Write $M=\sum_d C_d$. Both norms are at most $M$ since
$|D_R(d)|\le1$ and $J\sin(\pi c/J)\le\pi|d|$ for $d\equiv c\bmod J$.
The absolute error in the squares is therefore at most
$2(1+2/\pi)M^2/R=o(1)$ by $M\le2^{n-1}|B|$ and
$\log_2|B|\le\sqrt n$.

## What it does not give

The ceiling concerns a bound on $T_m$ itself. The full transform
can have cancellation across prefixes. The close-pair estimate
does not exclude a single nonzero difference under a strict
norm bound with no fixed margin. Neither estimate bounds the
remaining signed sum from above or proves eventual exit of every
ordinary integer greater than one from the binary alphabet.

## What was on file and what is new

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722(c) gives the same cosine constant for a linear digit product]]
over all frequencies. Here the two child sums can have different
magnitudes, and one low frequency digit is fixed.
[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_index|L15045 gives a class energy obstruction at exponent 1/6]]
for the full logarithmic transform. The stricter bound here
applies after taking prefix absolute values. Item 10 already
gives the packet identity and a pair of gaps at an unpruned
rational point. The close-pair estimate allows arbitrary target
sets and controls all other terms in the same class.

**The search behind "new".** The repository Markdown search on
2026-12-26 covered the ledger, theory, research and library cards for the
base-nine chart, packet identity, cosine constant, and exponents
`1/148.93` and `0.14893`. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The supplied material
attributes the working argument to Astra and a separate reading
of the prefix and packet arguments to Fable. The reading reports
no computational replay. Independence of that reading from both
the writer and the card author is unverified. The card author
rederived the estimates, extended the ceiling to the deletion,
and counted only adverse terms to obtain 25 in place of the
working bound 128. A second Astra reader checked both arguments.
No proof step rests on the reading alone.

**Dependency roles.** The proof is self-contained. The two
theory results above serve only for comparison.

## How to verify

Read [[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/_proof|the frequency average and signed class estimates]].
The [[theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence/_index|finite checks]]
evaluate the conditional means and compare geometric sums with
their signed approximations. From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence/main.py
```

## Roadmap

For the native offsets and the actual targets in item 10, bound
the norm of $W$ below one by a fixed margin for arbitrarily large
lengths, retaining zero and the signs of the nonzero differences.
Any such estimate must distinguish the translated schedule
through 9, where the planted target contributes to class zero
whenever its word survives deletion.

For integer exit alone a strict bound $\|W\|_2<1$ on arbitrarily
large lengths suffices without a fixed margin. Indeed $W_0=C_0$
is an integer. If some fixed $M\ge2$ stays legal forever, take
$x=M$ or $1-M$ congruent to 1 modulo 8. The map
$f(y)=y+\lfloor y/8\rfloor$ satisfies $f(1-y)=1-f(y)$
for legal $y$, with complementary digits. At
$h=\lfloor n/2\rfloor$ one has
$2\le f^h(M)\le(9/8)^h M<8^{n-h}$ for large $n$.
A constant tail would force $f^h(M)$ to be 0 or 1 modulo
$8^{n-h}$ by the digit recurrence, which is impossible.
Thus $x$ survives the deletion and belongs to the target range,
so $C_0\ge1$. The same test applies to any truncation retaining
all zero differences.
