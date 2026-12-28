---
name: theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence
desc: |
  Count exits, runs and visits at every level on finite segments of
  distinct values, and show with two controls that repeated values
  and pairs of windows escape the bound.
tags: []
sources: []
created: 2026-12-24T09:53:53Z
updated: 2026-12-26T05:00:01Z
---

# theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence

[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_index|..]]

[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence/main.py
~~~

Allow half a minute. With `--quick` there are fewer starts and the run
takes a few seconds. The program uses Python integers and the repository
checker and needs no external data.

No divergent orbit is known, so no instance of the claim can be tested.
The program tests Sections 1 and 4 of the
[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_proof|proof]]
on finite segments, each followed until its first repeated value. The
starts are all integers below $2^{16}$ and $200$ seeded integers of up to
$400$ bits. At every level it checks:

* the exits of both types together number at most the visits to the block;
* they equal the completed runs of odd points in the block, counted by a
  separate pass;
* a down-window that closes inside the segment returns to the block
  without passing over it;
* the down-windows of a fixed level, truncated at the segment end, use
  disjoint odd dates after the exit through the return, and all those
  values lie below the upper edge of the block.

It also compares the segment from $27$ with counts recorded in the
program. At level $5$ there are $8$ visits, three down-exits and one
up-exit.

Two controls show where the argument stops. The odd values
$17,25,37,55,41,61,91$ form a cycle of the odd-part map
$x\mapsto(3x-1)/2^{v_2(3x-1)}$, and
$2000$ laps have $2000$ down-windows at level $6$, more than
$17.43\cdot2^6$. On the segment from $199$ the windows at level $7$ form
$15$ pairs, and there are $14$ visits. So the bound does not pass to
objects that share a visit.

The program also checks in integers that $2^{0.94996j+4.13}$ is at most
$2^j/j^4$ at $j=863$ and not at $j=862$. The proof uses the first of these
for the display of L537.

The other numerical bounds and their levels are certified by the program of
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence/_index|L14636]].
The comparison with the ranges of L537 and L538 is in the proof.
