---
name: theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency
desc: |
  When the prescribed odd frequency tends to zero fast enough,
  every allowed odd residue class has more odd than even inputs
  below a height cutoff. The excess is asymptotic to the number
  removed in that class. A stronger range gives the count at
  every real mantissa. The scaled cutoff grows without bound.
tags: []
sources: []
id: L15666
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 and U(x)=(3x+2^v_2(x))/2 on
  positive integers. Let m,b be positive integers, 1<=rho<2,
  Y=rho 2^b, n=m+b, p=m/n, X=(2/3)^m Y. In class a modulo
  odd q>=1 let L_a(b) count x<=X with U^m(x)>Y and Phi_a(Y)
  count odd minus even x with U^m(x)<=Y. Let L(b) sum L_a(b)
  over the q classes. There is an absolute C>0 and for each
  0<epsilon<1 a c_epsilon>0 as follows. As m tends to infinity
  with b/m>=exp(C sqrt(ln ln(m+3))), take q=3^h q', h>=0,
  3 not dividing q', q<=p^(-1+epsilon) and
  ln q'<=c_epsilon sqrt(min(m,ln(1/p))). Uniformly in all
  such data and a, Phi_a(Y) ~ L_a(b) ~ L(b)/q, eventually
  positive. For rho=1 or along sequences with ln(1/p)=o(m),
  each fixed length-l word with k ones has probability
  (1+o(1))p^k(1-p)^(l-k) as the initial T departure parities
  of a uniform start counted by L_a(b). Then
  L_(2^(-1)a)(b-1)/L_a(b)=1-p+o(p) at the same rho with
  inverse modulo q, and Phi_a(Y)/L_a(b)=1-2p+o(p).
  If b/m>=exp(C sqrt(ln(m+2))), uniformly for all rho,
  L_a(b) ~ 3^(1-m)/(2q) times the sum of
  3^d binom(n-r,m-d) over 1<=d<=4, d<=r<=b+d for which
  z=rho 2^r/3^d has floor odd and prime to three and
  z-floor(z)<1/3. For rho=1 in this stronger range,
  L_a(b) ~ 3p 3^(-m) binom(n,m)/(2q). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T23:17:12Z
updated: 2026-12-26T23:17:12Z
---

# theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/_proof|_proof]]: Locate each removed start by the first odd step crossing
the scaled cutoff. Compare legal gap totals with a geometric
law, mix the final inverse block over exponent residues, and
condition on half the gaps repeatedly for the wider range.

[[theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence/_index|evidence/]]: Compare the crossing and class identities with direct
iteration. Test both endpoints, all short initial words,
unit periods and exact cancellations at mixed orders.
The checks concern finite identities only.

***

**Every allowed odd residue class has a positive odd minus even
excess at every sufficiently large cutoff in the stated range.**

## Statement

On positive integers put
$$
 T(2u)=u,\qquad T(2u+1)=3u+2,\qquad
 U(x)=\frac{3x+2^{v_2(x)}}2 .
$$
Here $v_2$ is the exponent of two in $x$. For positive integers
$m,b$ and a real $1\le\rho<2$ write
$$
     Y=\rho 2^b,\qquad n=m+b,\qquad p=m/n,\qquad X=(2/3)^m Y.
$$
In class $a\bmod q$ define
$$
 \begin{aligned}
 L_a(b)&=\#\{1\le x\le X:x\equiv a\bmod q,\ U^m(x)>Y\},\\
 L(b)&=\sum_{a\bmod q} L_a(b),\\
 \Phi_a(Y)&=\sum_{\substack{x\equiv a\bmod q\\U^m(x)\le Y}}
                                           (-1)^{x+1}.
 \end{aligned}
$$
Thus $L_a(b)$ counts the starts removed from the original
interval by the height test.

There is an absolute $C>0$ and, for each fixed $0<\epsilon<1$,
a $c_\epsilon>0$ with the following properties. Take $m\to\infty$
and
$$
        b/m\ge\exp\big(C\sqrt{\ln\ln(m+3)}\big).
$$
Use any positive odd modulus $q=3^h q'$ with $h\ge0$,
$3\nmid q'$ and
$$
 q\le p^{-1+\epsilon},\qquad
       \ln q'\le c_\epsilon\sqrt{\min(m,\ln(1/p))}.
$$
Uniformly over these parameters, all $a$ and all $\rho$,
$$
             \Phi_a(Y)\sim L_a(b)\sim L(b)/q ,                \tag{1}
$$
and these quantities are eventually strictly positive.

**Initial words.** Suppose in addition that $\rho=1$ or
$\ln(1/p)=o(m)$. Choose a uniform start among the $L_a(b)$
removed in one class. Each fixed word $w$ of length $l$
with $k$ ones satisfies
$$
 \begin{aligned}
 \Pr\big((T^i x\bmod2)_{0\le i<l}=w\big)
        &=(1+o(1))p^k(1-p)^{l-k},\\
 \frac{L_{2^{-1}a}(b-1)}{L_a(b)}
        &=1-p+o(p),\\
 \frac{\Phi_a(Y)}{L_a(b)}
        &=1-2p+o(p).
 \end{aligned}                                                \tag{2}
$$
Keep $\rho,m,q$ fixed in passing from $b$ to $b-1$ and
take $2^{-1}$ modulo $q$. The estimates are uniform for
fixed $w$ in the dyadic case and along every sequence in
the other stated range.

**Explicit counts.** Now require
$b/m\ge\exp(C\sqrt{\ln(m+2)})$. Write $z_{d,r}=\rho 2^r/3^d$
and let $E_{d,r}$ indicate that $\lfloor z_{d,r}\rfloor$
is odd and prime to three and that
$z_{d,r}-\lfloor z_{d,r}\rfloor<1/3$. Uniformly including
all $\rho$,
$$
      L_a(b)\sim
      \frac{3^{1-m}}{2q}
        \sum_{d=1}^4 3^d \sum_{r=d}^{b+d} E_{d,r}
                                \binom{n-r}{m-d}.             \tag{3}
$$
In particular, at $\rho=1$ in this stronger range,
$$
               L_a(b)\sim\frac{3p}{2q}\,3^{-m}\binom nm .     \tag{4}
$$

## What it says

The two modulus bounds admit every fixed odd modulus. The
prime factors away from three may also vary. The parity of
the removed starts is strongly biased toward even inputs.
The proof estimates the conditional probability of a particular
initial word even when that probability tends to zero. At a
dyadic threshold the depth $d=1$ in (3) contributes nothing
and the main contribution comes from $d=2$. At real thresholds
a different depth can contribute first. The strict inequality
in $E_{d,r}$ decides ties.

## What it does not give

The result gives no sign at a fixed positive ratio $m/n$
or at bounded $X$. In particular it gives no exclusion of
escape or of further cycles. The initial word has fixed
length. For arbitrary real mantissas the extra size condition
in (2) cannot be dropped by the tail estimate used here.
The weaker growth assumption in (1) alone does not supply
the explicit equivalent (3).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
controls pattern frequencies for inverse counts on compact
positive bias intervals with a size restriction on the target.
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_index|L15433]]
gives a relative law for an initial word and a class near
the central count under its target hypotheses.
[[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505]]
treats prescribed residues for strict arrivals with bounded
gaps under a rational Subspace Theorem hypothesis.
[[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_index|L15535]]
uses such a hypothesis for simultaneous visits with a fixed
set of odd primes. Here the odd frequency vanishes, the
target in the inverse estimate may be any odd positive
integer prime to three, and the class estimate persists
after summing over crossings of the real height threshold.

**The search behind "new".** On 2026-12-26 a targeted search
of the ledger, theory and research pages on inverse growth
and ternary residues, and library indexes and cards used
the terms vanishing bias, small bias, inverse counts,
long gaps, prescribed residues, mixed odd moduli, initial
word, odd minus even and height cutoff, and the formulas
$U^m(x)$ and $3^{-m}\binom nm$. This comparison concerns
the corpus. No outside literature search was made.

## Standing

Proved, tier 0. A GPT-6 researcher supplied the working
arguments for the long gaps, class estimates and height
cutoffs. A separate GPT-6 reader, independent of that
writer and the card author, read and rederived the selected
arguments. That reader had developed a related argument
on inverse lists and successive halvings. The overlap
provides no separate check of that method. The reader
checked the mixed characters, crossing sum and conditional
word law. The GPT-6 card author independently obtained
the dyadic crossing identity, read the full selected
arguments and derived every estimate here, using a direct
comparison with the unrestricted binomial count in the
local calculation. No independent verification record is
filed.

**Dependency roles.** The proof uses no other claim as a
premise. It uses elementary character orthogonality, the
geometric series and Stirling's formula. The comparisons
above are contextual.

## How to verify

In the [proof](_proof.md), check the unique first crossing,
the final inverse gap where a multiple of three is allowed,
and the comparison of interval masses at the geometric
scale. Check the cancellation at each mixed character
order and the probability of discarding a prefix relative
to the probability of the prescribed word. The dyadic and
general lower bounds differ in the estimates for late
crossings.

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence/main.py
```
or add `--quick`. The
[[theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence/_index|finite checks]]
compare the integer crossing rule, the class after an
initial word, the unit periods and mixed character lifts.

## Roadmap

The proof stops at a growing mean duration per odd step.
The accumulated error in Section 7 is controlled by the
lower bound on $\ln(1/p)$. Extending this method to fixed
positive frequency would require new control over that
iteration.
