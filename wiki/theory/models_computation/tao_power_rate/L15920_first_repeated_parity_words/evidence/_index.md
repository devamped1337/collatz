---
name: theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence
desc: |
  Compare finite incoming maximization with prefix survival.
  Check the earliest eligible second start for overlapping
  blocks and the forests for pairs of unequal shifts.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence

[[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/_index|..]]

[[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
Allow ten seconds. Both modes use only integers.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence/main.py --quick
~~~

The 18 full checks or 12 quick checks concern finite identities
in the [[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/_proof|proof]].
They do not prove a limiting probability, a comparison of
integer samples or a Hausdorff dimension.

## Incoming words

Use depth $D=7$ or $4$ in quick mode. For each length $j$
through $D$ form every affine branch $(3^J x+B)/2^j$. Check
that the initial binary classes from integral endpoints are
all distinct and that ordinary iteration at their least
residues gives the same endpoints. For each ternary terminal
residue modulo $3^D$ find the greatest compatible pair
$2^{D-j}(3^J,B)$, retaining maxima at every cutoff.

For each $0\le n\le D$ branch forward from every ternary
input residue. At prefix length $j$ allow incoming lengths
through $D-n+j$. This lets each competitor append the rest
of the reference word and still fit at $n$. Stop a branch
on the first violation. Compare the number surviving through
$n$ with the sum of $3^J$ over terminal residues whose winning
word has length $n$. This is (12) with the finite cutoff and
unit test after clearing the probability denominators.

## Matching runs

On every tape of length $s=13$ or $8$ in quick mode, test
lengths $2,3,4$ with second-start limits $s-2$ minus the
corresponding entries of $(2,3,4),(3,3,3),(4,2,3),(3,4,2)$.
Find the first repeat separately for each length by recording
seen words. Compare the earliest of these with the first run
start at the shortest eligible length, testing predecessors.
There are 32768 full cases or 1024 quick cases.

For $1\le m\le12$ or $5$ in quick mode take every pair of
unequal shifts in $[-m,m]$. Build both size-$m$ matchings on
two separate rows and count graph components by traversal.
Vertices minus components must equal $2m$. This checks the
forest calculation in (11) in 2756 full or 250 quick cases.
