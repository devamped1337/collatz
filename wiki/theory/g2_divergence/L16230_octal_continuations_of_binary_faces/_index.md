---
name: theory/g2_divergence/L16230_octal_continuations_of_binary_faces
desc: |
  After an arbitrary prefix and a long free binary
  suffix, every prescribed short octal continuation
  has its uniform share of the marked starts. No
  independence assumption on the map is needed.
tags: []
sources: []
id: L16230
statement: |
  Let f(x)=x+floor(x/8) and read the digits f^i(x) mod 8.
  In [0,8^(a+m)), fix the first a digits arbitrarily and
  allow each of the next m digits to be 0 or 1. Among
  these 2^m starts, as m tends to infinity, the fraction
  having any given next h octal digits is
  8^(-h)(1+O(exp(-c(ln l)^(3/2)))) for l=m+h and
  1<=h<=l exp(-100000 sqrt(ln l))/ln 8. The error is
  uniform in a, the prefix, h, and the prescribed digits.
  For fixed h the relative error is O(exp(-c(ln l)^2)).
  For h tending to infinity with h=o(m) the fraction is
  at most 8^(-h)exp(o(h)). [map: 9/8 followers]
status: proved
tier: 0
depends_on:
- L14334
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16230_octal_continuations_of_binary_faces

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16230_octal_continuations_of_binary_faces/_proof|_proof]]: The Fourier product with its first h phases removed.
Count carries on a common set of later dates.

***

**The first unread digit becomes uniform when the final
run of free binary positions tends to infinity.**
This holds jointly for a growing number of unread dates.

## Statement

Let $d_i=f^i(x)\bmod8$ for $f(x)=x+\lfloor x/8\rfloor$.
In $[0,8^{a+m})$ fix any $a\ge0$ octal digits at dates
$0,\ldots,a-1$ and require $d_a,\ldots,d_{a+m-1}$ to
be binary. Choose uniformly among these $2^m$ marks.
For a prescribed octal string $z$ of length $h\ge1$,
put
$$
 p_z=\Pr((d_{a+m},\ldots,d_{a+m+h-1})=z),\quad
 l=m+h,\quad W(l)=l\exp(-10^5\sqrt{\ln l}).
$$
For an absolute $c>0$, as $m\to\infty$,
$$
 \begin{aligned}
 h\ln8\le W(l)&\quad\Longrightarrow\quad
 p_z=8^{-h}\left(1+O(\exp(-c(\ln l)^{3/2}))\right),\\
 h\to\infty,\ h=o(m)&\quad\Longrightarrow\quad
 p_z\le 8^{-h}\exp(o(h)).
 \end{aligned}
$$
The estimates are uniform in the prefix, its length,
and the continuation. In the first estimate for fixed
$h$ one may use exponent $2$ in place of $3/2$.

In particular, on every first-change face of the
[[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_index|cost test]]
with $m$ free bits, the fraction with zero cost for the
next $h$ dates is $4^{-h}$ with the same relative error
in the first range. Thus the test of positivity itself
fails there for large $m$.

## What was on file and what is new

In [issue 63](https://github.com/plasma-ai/collatz/issues/63)
r0c0y asks about marked digit correlations and points out
the strong bias at 24 bits. This result covers a prescribed
continuation after any fixed prefix and a free binary
suffix. Fixing the continuation removes the first $h$
cosines from the Fourier product for binary followers.
The proof counts only the carries of the remaining factors.

## Standing

Proved, tier 0. We use the weighted interval lemma of
[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof|L14334, §1]]
on phases and on differences of phases. For summation
we adapt the subset count in
[[theory/models_computation/L15364_local_counts_for_confined_powers/_proof|L15364, §4]]
and give that step in full. An independent mathematical
reader (GPT-6) checked both estimates and the application
of the interval lemma.

## What it does not give

The estimates give no useful threshold at 24 bits and
do not reach $h$ comparable to $m$. In particular they
give no estimate at the exponential horizons in the
variance test.

## How to verify

Check the starting denominator at each application of the
weighted interval lemma. The same denominator condition
is needed for the difference of any two frequencies.

## Roadmap

Summing over unspecified digits covers any subset of
the first $h$ unread dates. Even a single much later
date lies outside the estimate.
