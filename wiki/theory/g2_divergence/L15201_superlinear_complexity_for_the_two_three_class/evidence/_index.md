---
name: theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/evidence
desc: |
  Exact checks of the finite steps of the proof on segments of
  histories of seven systems: piece identities, arc generators, the
  maximization over s', repeats, the graph of words with x_t rebuilt
  from one generator per arc, laps and the corollary reductions.
  No check reaches the limit or the integral sum lemma.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/evidence

[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_index|..]]

[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/evidence/main.py
~~~

The full run takes about one minute of processor time. At low priority
the elapsed time depends on the load and can reach several minutes.
With `--quick` the histories have 400 in place of 1500
letters, fewer random pieces, graph lengths and small starts are
tested, and the run takes a few seconds. The program uses Python
integers, `fractions.Fraction` and the repository checker. A seeded
generator picks the letters of histories whose branches overlap and
the random pieces.

**Systems.** The shortcut map $T$, the maps $3x-1$, $3x+5$ and $3x-7$,
the map $\lceil3x/2\rceil$, the block system of $\{0,1,10\}$, which is
not a code, and a six-letter system with signed offsets and
overlapping classes. Starts of about 1600 bits are used for the maps
$3x+k$ and the block system, so that the segments have distinct
states. The orbits of $\lceil3x/2\rceil$ start at $1$ and $-2$, and
the six-letter histories at integers of about 130 and 190 bits.

**What is checked.** On each segment, with the
[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_proof|proof]]'s
notation:

- the increment of $S=\rho x$ over random pieces equals
  $\rho_\tau C_u/A_u$, and equals $\rho_{\tau+j^*}c_\pi$;
- each arc generator satisfies $|c_\pi|\le c^*|\pi|$, its denominator
  divides $2^{\ell(\pi[0,j^*))}3^{\alpha(\pi[j^*,|\pi|))}$, and that
  product is at most the product of $\max(2^{\ell_e},3^{\alpha_e})$
  over the letters, the exact form of the cost bound;
- the binary encoding gives $B_{\sigma(\tau)}=\rho_\tau$;
- for random times $s\le t$ the maximizing $s'$ has
  $\rho_{s'}\ge\rho_s$ and $|x_{s'}|\le|S_t|/\rho_{s'}+c^*(t-s')$;
- $|x_{\tau+1}|+K_0\le R(|x_\tau|+K_0)$ at every step;
- every repeat of a factor $u$ of length $m\le14$ has
  $2^{\ell(u)}\mid x_{\tau'}-x_\tau$, and at most $p(m)$ times have
  $|x_\tau|<2^{m-1}$. On these long segments the count has content
  only for $\lceil3x/2\rceil$, since the other states stay far above
  $2^{13}$;
- on segments of at most $60$ letters from every start in
  $[-300,300]$, cut before the first repeated state, the times with
  $|x_\tau|<2^{m-1}$ have pairwise distinct factors of length $m$, for
  $m\le14$. Every system has starts and lengths with two or more such
  times;
- for $l\in\{5,8,11,14\}$ and a random time $t$, marked, the graph of
  words has at most $2E+4$ special or end vertices, its arcs partition
  the edges, there are at most $|\mathcal A|(2E+4)$ arcs of total length
  $p_N(l+1)$, the walk to $t$ is a sequence of arc traversals, and
  $x_t$ is rebuilt exactly from $x_0$ and one generator per distinct
  arc;
- for random laps, the fixed point has odd nonzero denominator and a
  power of the lap adds $(\rho_b-\rho_a)z_L$ exactly;
- numerators of rational starts follow the twisted map; orbits of
  $3x+k$ are $k$ times the $T$-orbits of $x/k$ with equal parities and
  keep their sign once $|x|>|k|/3$; orbits of $\lceil3x/2\rceil$ are
  strictly monotone off $\{0,-1\}$; block boundary states of $T$-orbits
  form a history of the block system; and the Thue–Morse and
  period-doubling words obey $p(m)\le(r+1)^2b^k$ for $m\le64$;
- for the integers $m_n$ nearest to $(3/2)^n$, $n\le1500$
  ($300$ with `--quick`), the word
  $t_n=2m_{n+1}-3m_n$ has letters in $\{-2,\ldots,2\}$, the $m_n$ and
  $t_n$ form a history of the system with letters $(1,1,t)$, and the
  $m_n$ increase strictly from $n=2$ on.

**What is not checked.** The limit $p(m)/m\to\infty$ cannot be tested
by a finite run, and no instance of clause 1 is tested. The integral
sum lemma of L13796, the decomposition into a bounded number of pieces
and the final count are proved on paper only. The laps of the graph
decomposition are tested on random words, not inside the walk of an
actual history.
