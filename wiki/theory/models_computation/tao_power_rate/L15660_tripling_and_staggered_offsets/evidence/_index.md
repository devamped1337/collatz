---
name: theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence
desc: |
  Check all twelve affine classes, both phases of the cycle of
  one, the negative offset, and the common endpoints through
  twelve generations of offsets.
tags: []
sources: []
created: 2026-12-26T19:32:13Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence

[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_index|..]]

[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence/main.py --quick
~~~

Both modes use integer arithmetic and the repository tools. Each takes
a few seconds or less.

## Reduction table

In both modes use $x=12t+r$ with $t\ge0$ and $2\le r\le13$. This
covers all $x\ge2$. Store each affine expression as its slope and
intercept. Require even slope before using the intercept to choose
the shortcut branch. Check the forward or inverse identities in the
first three rows, the odd factor of three in the fourth, and the two
orbit relations for $a=(2x+1)/3$ in the fifth. Check $0<5y\le4x$
coefficient by coefficient. The numbers of classes reaching the
five rows in order are $6,3,1,1,1$.

## Matched paths

For $0\le j\le12$, $1\le n\le32$, and $1\le s\le256$, follow $s$
for $2j$ steps. If it ends at one or two, follow both positive
offset starts to their respective dates and check each endpoint and
odd count against the formula. This gives $31136$ pairs including
$15872$ with $T^{2j}s=2$. For $s=1$ and odd $n$ also check the
common next step with $3^j n$. For each $j,n$ check the two negative
offset starts, giving another $416$ pairs. This includes $n=1,j=0$.

The quick run takes $j\le4$, $n\le4$, and $s\le32$, giving $184$
positive pairs, $92$ ending the path from $s$ at two, and $20$
negative pairs.

## Inverse construction

Start at one and construct the sets through $k=12$, checking each
six-step path back to its parent. Require $S_1=\{16,20\}$, the
size $2^k$ at each level, disjoint levels, $3^k s<64^k$, and the
endpoint one with $k$ odd departures at date $6k$. For each such
offset take $j=3k,3k+1$ and $n=1,7$. Check both actual paths against
the common endpoint and odd counts. Check its next step against that
of $3^{j-2k}n$. There are $8190$ offsets and $32760$ pairs. The quick
run takes $k\le5$, giving $62$ offsets and $248$ pairs.

These checks use no hypothetical label assignments. The
[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_proof|proof]]
derives the consequences of a miss and handles all lengths.
