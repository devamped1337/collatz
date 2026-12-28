---
name: theory/models_computation/L16218_longest_chains_of_two_blocks/_proof
desc: |
  Follow the least start, and count its visits exactly when
  it survives forever.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16218_longest_chains_of_two_blocks/_proof

[[theory/models_computation/L16218_longest_chains_of_two_blocks/_index|..]]

***

For [[theory/models_computation/L16218_longest_chains_of_two_blocks/_index|L16218]]
work on the positive integers. Each allowed digit is forced
by reduction modulo $q$, and the incoming digit by reduction
modulo $p$. There is at most one predecessor and it is
strictly smaller. Hence every height has a unique root.
Also $rh\le h'$ and $h'+1\le r(h+1)$.
The word of $n$ zeros from $q^n$ works, so $M_n$ exists.
It is a root, since a predecessor would be smaller and
admit one more step.

## Finite comparison

Write $n=n_m$, $L=L_m$. The visits counted on any chain
are an initial interval beginning at the root. Its $i$th
height has $n$ steps left if and only if the root admits
$n+i$ steps. Thus for $L>0$ the maximizing root is at least
$M_{n+L-1}$ and
$$
                     r^{L-1}M_{n+L-1}<B^m .
$$
On the other hand if $M_{n+L}+1<R_m$ the chain of this
minimum is retained. Its $L$th successor exists and has
$n$ steps left. It must be at least $B^m$, since otherwise
we have $L+1$ visits. Thus $r^L(M_{n+L}+1)\ge B^m+1$.
If $M_{n+L}+1\ge R_m$ the desired bound holds directly.
Increasing $L$ to the total can only decrease the left
side of the first inequality and increase the right.

For unfiltered rows this comparison has an exact form.
For each $l\ge1$,
$$
 L_m\ge l\quad\Longleftrightarrow\quad
 h_{l-1}(M_{n+l-1})<B^m,
$$
where $h_i(x)$ is the $i$th site from $x$. Indeed, every
step on its domain is strictly increasing in the initial
height, since $rh+(r-1)<r(h+1)$. The minimum therefore
gives the least possible last site for these $l$ visits.

## Limiting alternative

The minima are nondecreasing. If bounded they eventually
equal one height $a$ admitting arbitrarily long paths. The
digits are forced, so $a$ starts an infinite path. Conversely
an infinite start bounds every minimum, and the eventual
value is the least infinite start.

If the deficit is bounded above along a subsequence, $L_m$
tends to infinity there. The finite comparison gives bounded
minima at unbounded depths, hence an infinite path.

In the presence of an infinite path, the fixed root $a$ is
eventually retained. Its count tends to infinity regardless
of the depth. Every smaller root contributes a bounded count,
and every larger root gives at most the count from $a$ by
strict order. Along the path from $a$,
$$
  \eta=\lim_{i\to\infty}r^{-i}h_i
    =a+(1-r^{-1})\sum_{j\ge0}r^{-j}s_j,\qquad
            0<\eta r^i-h_i<1 .
$$
The endpoints would give a constant tail $s_j=b$ from $i$
onwards. Then $h_{i+k}+b=r^k(h_i+b)$ for all $k$, forcing
$q^k\mid h_i+b$ for all $k$, which is impossible. Thus
$h_i=\lfloor\eta r^i\rfloor$ and the integer cutoff gives
exactly the indices $0\le i<\beta m-\log_r\eta$. Their count
is the claimed ceiling for large $m$.

If the deficit tends to infinity, from any given row it
eventually increases by more than one. In the other case
subtract two of the ceiling formulas. The deviation from the
predicted increase has absolute value strictly less than one
for every pair of late rows. For the indicated base,
$9^{35}<64\cdot8^{35}$ and $9^{36}>64\cdot8^{36}$.

## Shortcut interpretation

At an odd block boundary put $x=2h-5$. For the next boundary
to be odd, substitution gives
$$
 \begin{array}{c|c|c|c}
  \text{word}&h\bmod8&T^3x&h'\\ \hline
 110&0&(9h-20)/4&9h/8\\
 101&7&(9h-19)/4&(9h+1)/8 .
 \end{array}
$$
Indeed the first iterate is $3h-7$. In the first row the
second is $(9h-20)/2$ and in the second it is $(3h-7)/2$.
The residues force the indicated parities and conversely.
Neither height one nor height two admits even one step,
so the positive paths have exactly the required starts.
