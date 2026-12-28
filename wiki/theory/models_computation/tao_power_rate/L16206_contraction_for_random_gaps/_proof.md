---
name: theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/_proof
desc: |
  Reduce contraction to pairs of rows by fixing a score and its mean.
  Two constant likelihood ratios on the circle give the exact maximum.
tags: []
sources: []
created: 2026-12-27T11:47:09Z
updated: 2026-12-27T11:48:42Z
---

# theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/_proof

***

For [[theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/_index|L16206]]
we compute three sharp coefficients for a random gap.
Take $k\ge1$, $m=3^{k-1}$ and $\lg=\log_2$. From the departure $x\bmod m$,
the arrival is $(3x+1)2^{-g}\bmod 3^k$. Division by two here
and throughout the residue calculation uses its modular inverse.

## The reference channel and its sharp contraction

At a uniformly random odd binary input, meaning the consistent uniform laws on odd
residues modulo $2^l$, the gap has law $2^{-g}$ for $g\ge1$. Indeed
$3x+1=2^g\bmod 2^{g+1}$ specifies one odd residue among $2^g$. This remains true
with an independent ternary residue fixed. One can also sample on a complete joint
period, since adding $2^{g+1}$ cycles through all classes modulo $m$. The real
coordinate of the true step is $(3x+1)2^{-g}$.

Let $L=2m$. Index the units modulo $3^k$ by $y=2^{-t}$ with $t$ modulo $L$. These
are all distinct. An exponent giving 1 must be even by reduction modulo 3.
Starting at $4=1+3$, cubing a number $1+3^a u$, $3\nmid u$, $a\ge1$, raises the
order of its difference from 1 at three by exactly one by expansion. Raising to a
power prime to three preserves that order by the geometric sum. This proves the
order $L$, the number of units. The position $u$ of $(3x+1)/2$ is odd, and
$x\bmod m$ runs bijectively over these $m$ entry positions by subtraction and
counting. Gap $g$ ends at $u+g-1$. The reference channel has rows
$$
 K(u,t)=2^{-1-[t-u]_L}/(1-2^{-L})
$$
where brackets mean least nonnegative residue. The unbounded gap is retained in
the path version.

For probability vectors define total variation as half the sum of absolute
differences, $D(P\|Q)=\sum P\lg(P/Q)$, and $\chi^2(P\|Q)=\sum(P-Q)^2/Q$. Omit
common zeros and consider positive finite input divergences. Conditional entropy
means the average entropy of the conditional laws. Each contraction coefficient is
the supremum of output divided by input divergence, set to zero for a single
possible input.

**Sharp values.** Write $a=\lfloor m/2\rfloor$, $b=m-a$ and $V=(4^a-1)(4^b-1)$.
The total variation coefficient is $V/(4^m-1)$ and both other coefficients equal
$V/(2^m+1)^2$.

### Reduction to pairs of rows

Total variation reduces to pairs of rows by normalizing the positive and negative
parts of the input difference and expanding the two mixtures as an average of row
differences. Point masses attain the pair bound.

For the other two comparisons we may assume $m>1$, since all formulas vanish at
$m=1$. At input law $\nu$, a perturbation with density $1+\epsilon f$ for centered
$f$ gives chi-squared ratio
$$
    \mathrm{Var}(\mathbb E[f(X)\mid Y])/\mathrm{Var}(f(X))
$$
under the joint law $\nu K$. All directions on the support are allowed by taking
$\epsilon$ small. Conversely any change of law of finite chi-squared type is such
a direction. The same supremum for fixed $\nu$ is obtained with $X,Y$
interchanged. Indeed both are the supremum of squared covariance divided by the
two variances over pairs of nonconstant functions. For a fixed function on one
side, centering and Cauchy-Schwarz give this assertion, with the conditional
expectation attaining the maximum if nonconstant.

Fix a nonconstant output score. With row means $z_i$ and row variances $v_i>0$,
the reverse ratio is
$$
 \frac{\mathrm{Var}_\nu z}{\mathrm{Var}_\nu z+\sum\nu_i v_i}.
$$
Keeping the mean of $z$ fixed, both numerator and denominator are affine. At three
or more positive entries there is a nonzero direction preserving total probability
and mean. Moving to either boundary of its allowed interval gives two laws whose
mixture is the original. At least one has ratio no smaller, since denominators are
positive. Repetition leaves at most two rows.

For Kullback-Leibler divergence (KL), along the segment $Q_t=(1-t)Q+tP$, the
second derivative of $D(Q_t\|Q)$ is $\sum(P-Q)^2/Q_t$ divided by $\ln 2$. The
output second derivative obeys the chi-squared bound by using the same direction
at $Q_t$ for $0\le t<1$. Integrate twice from zero where both values and first
derivatives vanish, then take the continuous limit to the endpoint. Small
perturbations give the reverse supremum by the second derivative at zero.

### Optimal pair

Compare a row with its shift by $2j$, $1\le j<m$. There are only two likelihood
ratios, $4^{m-j}$ on the first $2j$ positions relative to the first entry, and
$4^{-j}$ elsewhere. The probabilities of the first region in the two rows are
$$
 P=\frac{4^m-4^{m-j}}{4^m-1},\qquad Q=\frac{4^j-1}{4^m-1}.
$$
Within either region the conditional law is identical, so aggregation preserves
the ratios. Variation is $P-Q$. For input weight $s$ on the first row the
quadratic ratio is $s(1-s)(P-Q)^2/[w(1-w)]$ with $w=sP+(1-s)Q$. Dividing $w(1-w)$
by $s(1-s)$ gives
$$
 P(1-Q)+Q(1-P)+\frac{s}{1-s}P(1-P)+\frac{1-s}{s}Q(1-Q).
$$
The last two terms have minimum twice their geometric mean, attained by equalizing
them. Hence the optimum ratio is $(\sqrt{P(1-Q)}-\sqrt{Q(1-P)})^2$. Substitution
gives the stated formulas with $j,m-j$ in place of $a,b$. Both maximize at the
middle since $4^j+4^{m-j}$ is minimized there by consecutive differences. This
proves both sharp formulas.

For $q=2^m$, odd $m$ gives $4^a=q/2$ and $4^b=2q$.
Thus the complements of the variation and quadratic coefficients are
$$
 \frac{5q-4}{2(q^2-1)},\qquad \frac{9q}{2(q+1)^2}.
$$
Both decrease strictly to zero for $q\ge2$, by differentiation.
At $k=2$ the coefficients themselves are $5/7$ and $5/9$.

### Scope of the random law

This kernel refreshes the gap. On the actual integer graph an indexed source fixes
its gap. For example, under the true trivial cycle the source 1 always supplies
gap 2. Applying a strict contraction around a deterministic lap would change its
law. Also $1-\eta_k$ tends to zero exponentially in $m$. These coefficients are
unchanged by any odd unit adder prime to three in place of 1, up to row and column
permutations, since the entry positions still form one parity class. Indeed for
adder $c$ the first images $(3x+c)/2$ are distinct
and all congruent to $c/2$ modulo three, so a rotation suffices.
Also $3x+c\equiv2^g\bmod 2^{g+1}$ again selects one odd class.
An edit on a set of zero natural density changes none of the
limiting fixed-residue frequencies because its contribution to
any such frequency is bounded by the fraction of edited inputs. No separation is
claimed for these constants alone.
