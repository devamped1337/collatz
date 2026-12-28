---
name: theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/dilation
desc: |
  Smooth groups of prescribed digits on their own scales.
  Distinct dyadic denominator exponents give distinct subset
  sums, which bounds the number of biased bits. Entropy
  controls the large biases.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/dilation

***

This part of [[theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/_index|L15462]] proves the exceptional-position and
total-bias bounds for a real dilation. Take the parameters
of the card and write $Y=b+\lambda Z$. For $q=0$ there is
nothing to show. With $k=0$ the residue law differs from
uniform in total variation by $O(2^{q-B})$, by removing
incomplete periods. Each mean absolute conditional bias
is at most four times this error, as shown below. Thus the
bias sum is exponentially small in $N$. Take $q,k\ge1$
in the sequel.

## 1. Smoothing grouped restrictions

Let $L$ be a positive integer of order at most $\log N$.
Order the prescribed positions and split groups at consecutive
differences greater than $L+1$. Write $[a_i,b_i]$ for the
span of group $i$, $d_i=b_i-a_i+1$ and $k_i$ for the
number of prescriptions in it. We have
$\sum_i d_i\le k(L+1)$, and the groups are separated by
at least $L$ free bits. The condition for group $i$ is
$M_i(Z/2^{b_i+1})=1$, with $M_i$ the periodic indicator
of a union of $2^{d_i-k_i}$ cells of length $2^{-d_i}$.
Replace $M_i$ by its convolution $F_i$ with
$$
 H_i^{-1}\left|\sum_{j=0}^{H_i-1}e^{2\pi i jx}\right|^2,
 \qquad H_i=2^{d_i+2L}.
$$
This Fejér kernel has integral one and mass
$O(1/(H_i t))$ at distance at least $t$ from zero by
the geometric sum. Each $F_i$ takes values in $[0,1]$
and has degree less than $H_i$.

Under unrestricted uniform $Z$, the two products of the
$M_i$ and of the $F_i$, with their indicated arguments,
both have mean $2^{-k}$. In fact each translate of the
$2^{-d_i}$ grid has average $2^{-k_i}$ for $M_i$ by
half-open cells, hence also for $F_i$ by convolution.
Average the bits of the highest group at fixed lower bits
and fractional part. This gives just such a translated grid,
with lower factors unchanged. Repeat downwards.

Under the prescribed law the fraction $\{Z/2^{a_i}\}$
lies within $2^{-L}$ of an integer with probability
$O(2^{-L})$. Use the $L$ free bits immediately below the
group, or uniformity of the whole lower part for the
first group if fewer positions precede it. Outside this
exception the argument of $M_i$ is at distance at least
$2^{-d_i-L}$ from the endpoints of its selected cell.
Hence $F_i\ge1-O(2^{-L})$ there. The mean loss in the
product on the prescribed set is $O(k2^{-L})$. By equality
of total masses the smoothed law with density
$2^k\prod_i F_i$ against the unrestricted law has total
variation distance $O(k2^{-L})$ from the prescribed law.

## 2. Counting significant denominators

The smoothed density of $Y$ on its interval of length $2^B$
is $2^{-B}$ times an exponential sum with frequencies in
$$
 \Xi=\left\{\sum_i\frac{h_i}{\lambda 2^{b_i+1}}:
                   h_i\in\mathbb Z,\ |h_i|\le H_i\right\}.
$$
Each group coefficient has modulus at most one. The sum of
absolute coefficients is bounded by
$2^k\prod_i(2H_i+1)=2^{O(kL)}$. Let $\nu$ be the smoothed
law of $\lfloor Y\rfloor\bmod2^q$. Call an integer
$0<l<2^q$ resonant if some $\xi\in\Xi$ differs from
$l/2^q$ modulo one by at most $2^{-B/2}$. Otherwise
$$
 \left|\mathbb E_\nu e^{-2\pi i l\lfloor Y\rfloor/2^q}\right|
          \le2^{-B/2+O(kL)} .
$$
Indeed integrate each exponential on unit intervals. On
complete cells the fractional part gives a factor bounded
by one and the remaining geometric sum has magnitude
$O(2^{B/2})$. Two partial cells contribute at most two
before normalization.

Keep one representative $l_j$ and its approximating
$\xi_j$ for each distinct exponent $j=q-\nu_2(l)$ of
a resonant frequency. Write $\mathcal J$ for this set of
exponents and $s=|\mathcal J|$. All subset sums of $l_j/2^q$
are distinct modulo one. In a nontrivial difference the
largest denominator gives an odd numerator after clearing
denominators. The separation is at least $2^{-q}$. Since
$2q\,2^{-B/2}<2^{-q}$ for large $N$, all subset sums of
the corresponding $\xi_j$ are also distinct modulo one.
Their coordinates in the defining expression for $\Xi$
have magnitudes at most $s H_i$. Thus
$$
 2^s\le\prod_i(2sH_i+1),\qquad
 s\ll k(L+\log(2+s))\ll k(L+\log(2+k)).
$$
For the last inequality divide by $k$ and absorb the
logarithm of $2+s/k$ when $s/k$ is large. This argument
uses no arithmetic assumption on $\lambda$.

## 3. Replacement by fair bits

For a law $\omega$ of $q$ bits let $\omega_j$ denote the
projection to the first $j$ low bits. The mean absolute
bias of bit $j-1$ is
$$
 a_j(\omega)=2\|\omega_j-\omega_{j-1}\otimes
                         \operatorname{Bern}(1/2)\|_{\rm TV}.
 \tag{1}
$$
This follows by summing the two absolute deviations at
each prefix. In particular $a_j$ changes by at most four
times the total variation distance of the full laws.

For $\omega=\nu$ the difference inside (1) has only
frequencies of exact denominator $2^j$, since all lower
orders agree. For $j\notin\mathcal J$ Fourier inversion
therefore bounds $a_j(\nu)$ by
$2^{q-B/2+O(kL)}$, exponentially small because
$k\log N=o(N)$ and $q\le cN/8$. Replace each such conditional
law by a fair bit in decreasing order of $j$. At each change
the prefix law is the original one. The remaining kernels
do not increase total variation, extending them arbitrarily
on unused prefixes. Thus the total cost is exponentially
small even after summation. Taking
$L=\lceil(A+4)\log_2 N\rceil$ in Section 1 proves the
approximation with at most $O_{A,c}(k\log N)$ exceptional
positions and total variation error $O_{A,c}(N^{-A})$.

## 4. Total bias for the original law

Let $a_j$ denote (1) for the original residue law. For
$N^{-2}\le t\le1$ take
$L=\lceil\log_2(C_1 k/t)\rceil$ with $C_1$ a sufficiently
large absolute constant. The smoothing cost is at most
$t/16$. By (1) and Section 2,
$$
 \#\{j:a_j>t\}\ll_c k\log(2k/t)
$$
since the other errors are exponentially small uniformly
in this range.

The density of the original residue law relative to the
uniform law is at most $2^k(1+O(2^{q-B}))$ by comparison
with unrestricted $Z$. Thus the relative entropy in nats
is at most $k\ln2+O(2^{q-B})$. Factor each prefix probability
into conditional probabilities to express the entropy as
the sum of the expected conditional binary divergences
from fairness. For signed bias $x$ the divergence
$$
 \tfrac12((1+x)\ln(1+x)+(1-x)\ln(1-x))
$$
is at least $x^2/2$ by the second derivative bound on
$(-1,1)$ and continuity. Jensen therefore yields
$\sum_j a_j^2\ll k+2^{q-B}$.

Take $t_0=1/\sqrt{\ln(2+k)}$. Above $t_0$ use
Cauchy–Schwarz with the count and squared-bias bounds.
Below it the contribution is at most
$$
 qN^{-2}+O_c\left(k\int_0^{t_0}\ln(2k/t)\,dt\right).
$$
Each part is $O_c(k\sqrt{\ln(2+k)})$, proving the result.
Multiplying the residue by an odd integer and adding an
integer permutes every prefix and the two extensions of
each prefix. It preserves (1), the exceptional positions,
and the approximation error.
