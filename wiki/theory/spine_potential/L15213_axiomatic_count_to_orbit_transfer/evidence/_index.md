---
name: theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/evidence
desc: |
  Exact checks of the finite steps of the proof: the axioms for three odd
  maps, the lemma of the earliest maximum, the dictionary with L13523,
  the construction in a model system and on planted lists, and the core
  count of 3x + 1 on small shells. No upper exponent is tested.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/evidence

[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_index|..]]

[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/evidence/main.py

Exit status 0 means that every check passed. All arithmetic is in
integers and fractions, and nothing is random. The run takes under a
minute on an idle machine. With `--quick` the ranges are smaller and it
takes under fifteen seconds.

1. **The axioms.** For $3x+1$ and $3x-1$ with the constants $(1,6,2)$
   and for $5x+1$ with $(2,12,3)$: (G), (Br) and (M) on every element of
   the target set below 20000, with (M) at eight sizes up to $2^{34}$.
   The list of parents used by the program misses no parent. For
   elements $u<1000$ of the target set, no two of the parents of (Br)
   return to themselves within 200 steps.
2. **The earliest maximum.** The lemma of section 1 on every word of 8
   charges from $0,1/2,1$, at four slopes.
3. **The dictionary with L13523.** For every $n<800$ and every time
   before the first repeat, if an odd term occurs then $O_t-aN_t$
   is the score less $a$. Otherwise $O_t=N_t=0$. For odd $n$ the
   odd terms are distinct exactly when no state repeats. The test
   $16\,G\le7j$ is the margin $1/64$ at the slope $9/4$.
4. **The construction in a model system.** On the positive integers an
   arithmetic progression climbs by 4 at each step and one of its terms
   in ten is charged, so every slope below 10 fails. Every other $x$
   goes to $\lfloor x/4\rfloor$, or to 1 when $x<4$, and has a charge
   $0$, $1/2$ or $1$. The axioms hold with $(1,2,7)$. At
   $(A,\varepsilon,L,\tau)=(9/4,1/64,16,1/2)$, with the failing slope 9
   and with $K$, $C$ and $\mu$ as in (2) of the proof, the program takes
   a list of $K\,b(y)$ terms, builds the side branch, moves the root and
   collects the predecessors of the last root. Finite ladders added to
   the model make the root move down once and twice. Each start is
   tested against the definition of the count: distinct terms, every
   suffix, the margin, the length and the floor. One shell holds its
   share of the starts. Two controls fail as they should: a charged path
   that is too long breaks the margin, and a parent that is its own
   preimage is caught as a repeat.
5. **The construction on real orbits.** For each of the three odd maps,
   three planted lists of several hundred odd terms, at three choices of
   $(A,\varepsilon,L)$ with horizons $3/4$, $1/2$ and $2/5$, with
   sampled predecessors as long as (11) of the proof allows, less five
   steps. The same five properties are tested for each start.
6. **The core count on small shells.** For $3x+1$ and shells of 6 to 10
   bits, $D_\tau(h)$ is computed from its definition at 24 choices of
   $(A,\varepsilon,L)$ and three floors. It never increases with $A$,
   $\varepsilon$ or $L$, and for $L<1$ it is at least
   $2^{h-1-\lceil Lh\rceil}$. The terms behind that bound are checked up
   to 60 bits.
7. **Constants.** The number of odd integers below $2^k$ prime to 3, the
   values $16/7$ and $7/3$ of $A/(1-\varepsilon)$, and $27<32$.

**What the run does not show.** The upper exponents in clauses (a) and
(b) are proved on paper only. For $3x+1$ no slope is known to fail, so
no instance of (b) is tested. The input L13795 is taken as stated. The
upper bound for the profile is a double count in which each start meets
one term at each clock; only its number of targets is checked.
