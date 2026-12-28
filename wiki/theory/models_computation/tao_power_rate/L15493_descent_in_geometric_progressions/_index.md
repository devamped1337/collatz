---
name: theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions
desc: |
  On r q^n+b with q congruent to 3 or 5 modulo eight, few
  exponents survive a descent test. Local parity frequencies
  approach the fair law over more steps than the number of
  bits needed to index the sample. Longer ranges use Korobov.
tags: []
sources:
  - "N. M. Korobov, On the distribution of digits in periodic fractions, Math. USSR-Sb. 18 (1972), 659–676, Theorem 4"
id: L15493
statement: |
  Set T(2u)=u, T(2u+1)=3u+2. Let J_i count odd departures before i.
  Use binary logs, theta=log 3, gamma=1-theta/2, p=1/theta,
  h=H_2(p) for binary entropy, z=p/(1-p), a=1/4+h/2,
  D=1-h+a, beta=a/D. Let I be N>=4 consecutive nonnegative
  integers, A=log N, q>=3 an integer equal to 3 or 5 mod 8,
  x_n=r q^n+b for a positive odd integer r and integer b.
  (a) For v>=0 real and t=floor((A-log A)/D), the count
  of n in I with x_n>0 and T^i x_n>=2^(-v)x_n for every
  1<=i<=t is O((1+v) 2^(v log_3 z) N^beta/A^(beta+1/2))
  with an absolute constant.
  (b) Take integer H,L by flooring A log A/32, sqrt A
  respectively. Assuming Korobov Theorem 4 one can instead
  floor A^(3/2-eta), 10^(-10) A^(2 eta) for fixed 0<eta<1/2.
  Put R=floor(2^sqrt(L)), k=floor((1-delta) log L) for fixed
  0<delta<1, E=sqrt(k 2^k/(L-k+1)), U=L^(-1/8).
  For all sufficiently large N, given q and any set of at most
  R choices of r, outside <=N 2^(-L^(3/5)) indices in I,
  simultaneously for these r and all |b|<=R with x_n>0,
  each L-letter block of departure parities starting at any
  date 0<=i<=H has its empirical law of all overlapping k-words
  within E/2+U of uniform in total variation.
  Put F_i=(E+U+k/L)i+L. Then J_i(x_n)=i/2+O(F_i)
  for 0<=i<=H and, for n>=N in this good set,
  log(T^i x_n/x_n)=-gamma i+O(F_i).
  (c) Assuming the same theorem, for integer L with
  log A=o(L), L=o(A), take H=floor(10^(-5) A^(3/2)/sqrt L),
  k=1, U=L^(-1/8)+(log A/L)^(1/4). Then (b) holds with
  these parameters and <=N exp(-c sqrt(L log A)) exceptions
  for some absolute c>0. In (b) and (c) the errors are uniform in
  q, I, and the choices of r and b. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_proof|_proof]]: At each character conductor split the parity word in half.
Bound the first block by survival from the starting height and
the reversed second block by survival from its ending height.
Average the character on a smoothed interval of exponents.

[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/evidence/_index|evidence/]]: Compare the split character arguments with direct iteration.
Check the half-period identity and the floor correction at
each record of the shortcut multiplier.

[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/windows|windows]]: Bound middle digits of powers by differencing or Korobov's
sum estimate. Test the next parity block at each running
minimum of the multiplier, where the accumulated offset is small.

***

**Few powers in any translated geometric progression of the indicated
type avoid descent, and most have nearly fair parity frequencies in
every short interval up to a longer horizon.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$. Each step records the parity of
its input. Let $J_i$ count the ones among the first $i$ letters. Write
$\log=\log_2$ and put
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 p=1/\theta,\quad h=H_2(p),\quad z=p/(1-p),
$$
where $H_2$ is binary entropy. Put
$$
 a=\tfrac14+\tfrac12 h,\qquad D=1-h+a,\qquad
 \beta=a/D=0.93542833939...
$$
Let $I$ consist of $N\ge4$ consecutive nonnegative integers,
$A=\log N$, and $q\ge3$ be an integer congruent to $3$ or $5$
modulo $8$. For odd positive $r$ and integer $b$ use
$x_n=rq^n+b$.

**(a) Descent.** Fix $v\ge0$ and put $t=\lfloor(A-\log A)/D\rfloor$.
The number of $n\in I$ with $x_n>0$ and
$T^i x_n\ge2^{-v}x_n$ at every $1\le i\le t$ is
$$
 \ll (1+v)2^{v\log_3 z}\frac{N^\beta}{A^{\beta+1/2}}
$$
with an absolute implied constant.

**(b) Local words.** Take
$$
 H=\lfloor A\log A/32\rfloor,\qquad L=\lfloor\sqrt A\rfloor.
$$
Assuming Korobov's Theorem 4, one can instead fix
$0<\eta<1/2$ and take
$$
 H=\lfloor A^{3/2-\eta}\rfloor,\qquad
 L=\lfloor10^{-10} A^{2\eta}\rfloor.
$$
For fixed $0<\delta<1$, set
$$
 R=\lfloor2^{\sqrt L}\rfloor,\quad k=\lfloor(1-\delta)\log L\rfloor,
 \quad E=\sqrt{\frac{k2^k}{L-k+1}},\quad U=L^{-1/8}.
$$
For all sufficiently large $N$ and any preselected set of at most
$R$ multipliers $r$, discard at most $N2^{-L^{3/5}}$ exponents in
$I$. At every remaining exponent the following holds simultaneously
for these $r$ and all $|b|\le R$ with $x_n>0$.

For every $0\le i\le H$ the $L$ parities starting at $T^i x_n$
contain $L-k+1$ overlapping words of length $k$, counting occurrences.
Their empirical distribution has total variation distance at most
$E/2+U=o(1)$ from the fair law. With $F_i=(E+U+k/L)i+L$,
$$
 J_i(x_n)=i/2+O(F_i),\qquad
 \log(T^i x_n/x_n)=-\gamma i+O(F_i)\quad(n\ge N).
$$
Only the second estimate requires $n\ge N$.

**(c) Single letters.** Assume Korobov's Theorem 4. For any integer
$L$ with $\log A=o(L)$ and $L=o(A)$ take
$$
 H=\lfloor10^{-5}A^{3/2}/\sqrt L\rfloor,\qquad
 k=1,\qquad U=L^{-1/8}+(\log A/L)^{1/4}.
$$
Then (b) holds with these substitutions, including in $E,F_i$,
and with at most $N\exp(-c\sqrt{L\log A})$ exceptions for an
absolute $c>0$. The bounds in (b) and (c) are uniform in $q$,
$I$, and the choices of $r,b$.

## What it says

At $v=0$ part (a) bounds the number of possible component minima
among these starts, since such a minimum never descends. Here a
component consists of all positive integers whose orbits meet a
given orbit. The parameters $q,r,b$ are chosen before counting.

At a retained $n\ge N$ in (b), the second estimate at $i=H$
gives a ratio smaller than any fixed inverse power of $N$ for
large $N$. One application is the portion of the orbit after
$T^n(2^n r-1)=3^n r-1$ for $n\ge1$. The identity follows by
inducting on the number of consecutive odd departures. The estimates
for powers of three also allow exponents $m+dn$ with $m\ge0$ and
positive odd $d$. Absorb $3^m$ into $r$ and take $q=3^d$.

## What it does not give

The estimate in (a) allows individual exceptions. Descent reduces
the convergence question to a smaller site. For $2^n r-1$ the
initial rise can exceed the whole subsequent saving in (b). The
$H$-letter law on $N$ inputs has support of size at most $N$,
a vanishing fraction of $2^H$. The local word estimate does not
make that law uniform.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent/_index|L14184]]
counts strict parity survival over all binary words.
[[theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words/_index|L14185]]
also treats a frequency on arithmetic progressions with step a
power of three.
[[theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input/_index|L14103]]
uses one uniform input multiplied by consecutive powers of three.
[[theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_index|L14141]]
treats marks at almost every real multiplier. Here each multiplier
is a specified odd integer and the sampling variable is the
exponent. The character estimate retains the survival constraint
on both sides of the split. The local laws use the digits of the
power only at running minima of the orbit multiplier.

**The search behind “new”.** On 2026-12-26 the search covered the
ledger, theory, research, and library in all areas for geometric
progressions, powers of three or 3 near parity or descent,
$r3^n+b$, $3^n r+b$, and `935428`. Other searches included
ballot words, consecutive exponents, and Korobov. The paper's
`paper/parts/p02_two_starts/geometric_progressions.tex` treats the
mark question. The search found no matching pair of bounds. No
outside literature search or claim of priority is made.

## Standing

Proved, tier 0. An Astra writer supplied the argument for descent
and local parity words in working notes. A separate Astra reader
independent of that writer and this card's author examined the
argument through the extensions to other bases and checked the
parameters in the exponential sum. The Astra card author read the
same sections in full and derived both proofs here, including the
common exceptional set for a preselected multiplier list. This
reading carries no verification tier.

**Dependency roles.** The [descent proof](_proof.md) and the first
choice of $H,L$ in the [local word proof](windows.md) use no
claim or external estimate. Only the longer ranges of (b) and (c)
assume
[[../library/korobov_1972_sbornik/theorem_4|Korobov's Theorem 4]].
For the prime two, base $q$, conductor $2^d$, and block length
$\lfloor\sqrt N\rfloor$ it bounds a Fourier sum over an exponent
interval. The library checked the statement and did not verify
the proof. This argument takes that statement as given.

## How to verify

Check the weights at the two block boundaries in the character
estimate. In the local law check the order of the union bound and
the choice of the date where the slope is minimal. Run the
[finite checks](evidence/_index.md) from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/evidence/main.py
```

## Roadmap

The estimates stop short of detecting the eventual component of
a prescribed power. One further target is a local frequency
law through a fixed positive fraction of the initial bit length.
