---
name: theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_proof
desc: |
  A compressed walk record survives the replacement of input
  trits. A restart at a low height and a killed walk estimate
  then give the joint law at a fixed or growing ceiling.
tags: []
sources: []
created: 2026-12-26T08:13:38Z
updated: 2026-12-26T09:12:48Z
---

# theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|the upper occupation law]]. We use
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] for the visitor density and [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]] for
the late finite visits at the restart. The digit comparison
uses the gap method of [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|the terminal valuation proof]]
with a larger walk record.

## 1. Keeping the upper occupations in a comparison of input classes

Use bits one and zero for increments $+1$ and $-1$ of a walk
$S$ started at zero and write $R_n=\max_{i\le n} S_i$.
For parameters $h,L\ge0$ retain
$$
 \mathcal S(\nu)=\left(n,S_n,R_n,
    (\#\{0\le i<n:S_i=R_n-j\})_{0\le j\le h},
    \text{first }\min(n,L)\text{ bits}\right)
$$
on a word $\nu$ of length $n$. The records of two successive
words determine the record of the whole. Translate the second
word by the end level of the first, take the larger maximum,
and add the counts at the desired levels. No level omitted
from a record can be needed. The shared boundary date is
counted only as a departure from the second word.

For $A>0$ take $d$ large and $h+L\le 2d^{1/3}$. On any interval
$(b,b+X]$, $b\ge0$, $X\ge2^{2d}$, comparing uniform positive
integers with those in a prescribed class modulo $3^\ell$,
the difference in total variation for the record through $d$
departures jointly with $T^d y$ is $O_A(d^{-A})$ for some
absolute range $\ell\le\epsilon_A d$ depending only on $A$.

Initial parity words of length $d$ correspond bijectively to
classes modulo $2^d$. Indeed displacing the start by $2^d$
preserves the first $d$ parities and displaces the $i$th site
by $2^{d-i}3^{J_i}$ through $d$, so the two lifts to the next
precision have opposite next parities. With $p$ ones at positions
$s_1<\cdots<s_p$ counting from the right starting at one,
composition gives
$$
 T^d y=3^p2^{-d}y+Y_p,\qquad
 Y_p=\sum_{i=1}^p3^{i-1}2^{-s_i},\qquad 0\le Y_p<3^p.
$$

First take independent gaps $g_i$ with masses $2^{-g_i}$ for
$g_i\ge1$, $s_i=g_1+\cdots+g_i$. Use the record of the word of
length $s_p$ with those ones. In base three, invert powers of two
and number the units digit one. Let $I_j(p)$ be the expectation
of $|\sum_{t=0}^2 q_t e^{2\pi it/3}|^2$, with $q$ the conditional
law of digit $j$ of $Y_p$ given its lower digits and the record.
For $1\le a<\min(j,p)$,
$$
 I_j(p)\le I_j(a) I_{j-a}(p-a).
$$
In fact $Y_p=Y_a+3^a2^{-s_a}Y'_{p-a}$. Reveal the records of
both blocks and the first $j-1$ and $j-a-1$ digits of the two
respective sums. The blocks concatenate in reverse block order,
so the information determines the previous conditioning and
the carry. The next digits are conditionally independent and
combine by addition with unit factors modulo three and a known
translation. Their squared Fourier magnitudes therefore multiply,
also in expectation by block independence. Forgetting information
can only reduce the expected square. Taking $a=1$ shows
$I_{p+t}(p)$ decreases weakly with $p$ for each $t\ge1$.

Write $l=\lceil s_p/\theta\rceil$ and
$Q=\lfloor 2^{s_p}Y_p/3^l\rfloor$. The record, $Q$, and the
first $l$ digits of $Y_p$ determine the gap list. They give
$B_p=2^{s_p}Y_p$ exactly, and $B_i$ is odd with $B_1=1$ and
$B_i=3^{i-1}+2^{g_i}B_{i-1}$ for $i\ge2$. Subtract and read
the binary valuation to recover each gap back to $g_2$, then
use the total for $g_1$. Here $Q\le Y_p$ and
$\mathbb E Y_p=p/3$ since $\mathbb E2^{-g_i}=1/3$.
Each integer record component has absolute mean at most $2p$
apart from the stored bits, which cost at most $L$ bits given
the length. An integer variable $W$ has entropy
$O(1+\log(1+\mathbb E|W|))$ by comparison to probabilities
proportional to $(1+|W|)^{-2}$ and Jensen's inequality.
The entropy of $Q$ and the record is thus
$O((1+h+L)\log(2p))$. The entropy of the list is
$\mathbb E s_p$, within $\theta$ of $\theta\mathbb E l$.
By recovery, the entropy deficit of the $l$ digits given the
record is at most this same order. Apply the chain rule with
$l$ known. Each three-point deficit dominates a third of the
squared Fourier magnitude by Taylor's bound for $x\log x$ and
$|\sum q_t e^{2\pi it/3}|^2=(3/2)\sum(q_t-1/3)^2$.

Take $p=10u$. Since $25\theta/2<20$ and $s_p$ has mean and
variance $20u$, the chance $l<\lfloor25u/2\rfloor$ is $O(1/u)$.
Removing the restriction $j\le l$ from the deficit sum over
$11u<j\le\lfloor25u/2\rfloor$ costs $O(1)$. For $1\le t\le u$
and $11u+t\le j\le\lfloor23u/2\rfloor+t$,
$$
 I_{12u+t}(12u)\le I_j(j-t)
 \le I_j(10u)I_{j-10u}(j-t-10u)
 \le I_j(10u)I_{u+t}(u).
$$
Average over these $j$ to get a factor
$O((1+h+L)\log(2u)/u)$ on $I_{u+t}(u)$. For $p\ge d/4$,
iterate $b_0=\lceil3(A+4)\rceil$ times starting from
$u_0=\lfloor p/12^{b_0}\rfloor$, keeping $h,L,t$ fixed. By
monotonicity this bounds $I_{p+t}(p)$ by
$O_A((d^{-2/3}\log d)^{b_0})$ for $p\le d$, $1\le t\le u_0$.
Thus one can take $\epsilon_A=1/(16\cdot12^{b_0})$. Replacing
the next $\ell$ digits above the first $p$ by independent
uniform digits, highest first, costs at most
$\sum_{t=1}^{\ell}\sqrt{2I_{p+t}(p)}$ in summed absolute
masses by Cauchy–Schwarz, keeping the record and low digits.

For a fair word of length $d$ the part with exactly $p$ ones
has the gap law weighted by $[s_p\le d]2^{s_p-d}$, a factor
at most one determined by the record. Prepend $d-s_p$ zeros.
The fraction with $p<d/4$ is exponentially small. In class
$u\bmod3^\ell$ the endpoints of one word are precisely the
integers in $3^p2^{-d}(b,b+X]+Y_p$ congruent to
$Y_p+3^p2^{-d}u\bmod 3^{p+\ell}$, by the displacement formula.
Removing $Y_p$ from the interval alone costs at most two points.
Use mass $3^\ell/X$ per input, which incurs total rounding
$O(3^\ell/X)$. Relative to the fair word weight, the resulting
endpoint measure has mass at most $1+2^d3^\ell/X$, and all the
interval changes together cost $O(2^d3^\ell/X)$. After uniform
replacement the measure averaged over words is independent of
$u$ because its shift permutes the high digits. The preceding
errors summed over $p$ are $O_A(d^{-A})$. Average over the
classes with their actual proportions for the comparison.

## 2. Coupling through a first visit

Set $r=w^{1/8}$, $h=\lceil3\log w\rceil$ and take fixed $L$.
With fair increments define $w_i=w-\gamma i+\theta S_i/2$
and stop at $\tau=\min\{i:w_i\le r\}$. We can couple $y$
with the walk and a restart $y'$ uniform through $2^{w_\tau}$
given the walk. Except on probability $O(w^{-3})$, visiting
one agrees and, on a visit, the full record before the first
hit from $y$ is that of the $\tau$ fair bits followed by the
pre-hit word of $y'$.

First erase the input class by the comparison at
$d=\lfloor w/2\rfloor$, $A=64$, taking $\epsilon=\epsilon_{64}/4$.
Couple the two records and endpoints by matching their common
mass. A visit by $d$ requires the input to be at most $2^d$,
an exponentially small fraction with or without the class.
Thus the records extend through the first visit, if any.

At general height $b>r$ compare a uniform input through $2^b$
with a fair bit $\xi$ followed by a uniform input through
$2^{b'}$, $b'=b-1+\theta\xi$. The parity cost is $O(2^{-b})$.
The even branch has the desired child law. The odd branch is
uniform in class two modulo three through $2^{b'}+1/2$.
Drop the half unit at cost $O(2^{-b'})$ and compare this class
with unrestricted input using $d=\lfloor b'/2\rfloor$ and
$A=64$. Here $h+L\le 2d^{1/3}$ for all sufficiently large $w$.
Exclude an initial hit at one and hits during the delay as
before. This replaces the pre-hit record by one bit and the
new pre-hit record with failure probability $O(b^{-64})$.

Draw each pair of bit and new input from this coupling given
the old input. Inductively, conditional on the generated bits
the current input is uniform at its designated height before
imposing success. Append independent fair bits after stopping.
The stop has $r-1<w_\tau\le r$ and $\mathbb E\tau\ll w$ by
negative drift, applying the mean identity first to
$\tau\wedge n$. Thus all replacements together fail with
probability $O(wr^{-64})$, and concatenation gives the claim.
By L13856 and the visitor deadline of L14131, conditional on
the walk, $\Pr(H(y')<\infty)=\rho+o(1)$ and
$\Pr(6r<H(y')<\infty)=o(1)$ uniformly. No rate on these last
errors is required.

## 3. Walk limits

On infinite walks take $\mu_K$ with masses
$2^{-n}[R_n\le K]\,(K+1-S_n)$ on initial words of length $n$.
These masses agree under extension by the two children, and
$\mu_K$ has total $K+1$. For $j\le K$ nonnegative, restricting
to paths never above $j$ gives $\mu_j$. From any prefix below
that ceiling ending at $s$, the fraction ever reaching $j+1$
is $(K-j)/(K+1-s)$ by summing first-hit masses and fair
recurrence. The increasing limit $\mu$ thus gives mass one to
each nonnegative integer all-time maximum. Furthermore
$$
 2^{-K}\int Z\,d\mu_K
 =2\sum_{j\ge0}2^{-j}(j+1)(1+\min(j,K))\le24.
$$
In fact $K-S_i$ under the fair law starts at $K$ and is killed
below zero. Starting at $j$ the probability of killing before
return is $1/(2(j+1))$ by gambler's ruin. The probability of
reaching $j$ from $K$ is $\min(1,(K+1)/(j+1))$. Multiply the
resulting mean visits by $j+1$ for the cylinder mass. In
particular $S_i\to-\infty$ almost everywhere under $\mu$.

Reflection gives $\Pr(R_n\le K)=\Pr(-K\le S_n\le K+1)$,
asymptotic to $\sqrt{2/(\pi n)}(K+1)$ for $K=o(\sqrt n)$
by the central binomial estimate, and always
$\ll(K+1)/\sqrt{n+1}$. On fixed prefixes use the same estimate
at the translated ceiling. Take
$n_\pm=\lfloor w/\gamma\pm w^{3/4}\rfloor$. Outside an error
smaller than every inverse power, $\tau\in[n_-,n_+]$ and the
walk moves at most $w^{7/16}$ from $S_{n_-}$ in that interval.
Both follow by binomial tails and union bounds. Survival to
$\tau$ is sandwiched by the two deterministic survivals.

The fair kernel in $i$ steps from $a\ge0$ to $b\ge0$ killed
below zero is $\ll(a+1)(b+1)/(i+1)^{3/2}$. Split into thirds,
use survival from either end by symmetry, and the binomial
peak in the middle. With $n=n_-$ this gives
$$
 \Pr(R_n\le K,S_n>-w^{15/32})
 \ll (K+1)(K+w^{15/32}+1)^2w^{-3/2}
 =o((K+1)/\sqrt w).
$$
Hence, except for relative $o(1)$ on survival, the walk stays
below $-w^{15/32}/2$ between $n$ and $\tau$. A restart lasting
at most $6r$ cannot change the maximum or contribute appreciably
to $Z$ or $C_H$. Late finite hits cost $o(1)$ times the survival
probability by conditioning on the walk. Conversely, a visitor
below the ceiling must have survived on the fair segment on
coupling success. This gives the probability and prefix limits.

For $0\le i\le n$ the same kernel and survival bound give
$$
 \mathbb E(2^{S_i-K}[R_n\le K])
 \ll\frac{K+1}{(i+1)^{3/2}\sqrt{n-i+1}}
       \sum_{j\ge0}2^{-j}(j+1)^2 .
$$
Summing from $L$ to $n$ in two halves and dividing by the
survival probability gives $O((L+1)^{-1/2})$. On retained
paths $H\ll w$ and the records approximate $2^{-K}Z$ on
either side with total error at most $2H2^{-h}$. The first
$L$ bits and the final excess match exactly once the word has
length at least $L$. First keep $L$ fixed and then increase it.
This proves the joint weak limit and the vanishing for growing
$K$, when every fixed initial part vanishes after scaling.
Without the ceiling the restart changes the maximum by at most
$6r=o(\sqrt w)$ on the retained visitors. Reflection, the
central limit theorem, and the same restart probabilities give
the half-normal limit and $H\le n_++6r\le6w$ except on a
vanishing visitor mass.
