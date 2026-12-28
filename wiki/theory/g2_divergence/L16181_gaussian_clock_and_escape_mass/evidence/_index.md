---
name: theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/evidence
desc: |
  Check the record arithmetic, word and terminal counts, prefix
  survival and the second differences of the two tapers.
tags: []
sources: []
created: 2026-12-27T10:46:21Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/evidence

[[theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/_index|..]]

[[theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers, exact
fractions, the repository checker, `scripts/collatz_controls.py`
and `odd_paths.py` from the evidence utility directory of L16179.
Use `--quick` for the smaller ranges below.

**Record arithmetic.** Integer powers check the tilt
inequalities, the entropy estimate at $94/149$, the exponent
sum in the trit recursion, and the finite inequalities for the
strip and density constants. From every binary word through
length 11, including the empty word, recover the start modulo
the corresponding power of two. Check the departure bits,
affine numerator, terminal residue modulo the corresponding
power of three, mean normalized offset and binomial counts.
Quick mode takes lengths through seven.

The program tracks the maximum of
$(1-2^{-14})t-J_t\log_2 3$ through entrance into
$[1,2^{24}]$ from the 4096 starts immediately above the
floor. It compares dates by rational slope brackets and
uses integer powers when the brackets do not decide the
comparison. Every sample must enter within 200 steps.
The largest maximizing date is 132. Quick mode uses 256
starts and checks the upper bound only.

**Surviving prefixes.** At each date $i$ add the two
possible predecessor counts for each odd count $j$.
Discard a cell when $2^{16383i}>3^{16384j}$. The program
checks the recurrence against direct iteration on all
starts in $[2^i,2^{i+1})$ through $i=12$ (seven in quick
mode). Both modes check the full row totals 12771274,
263841377 and 6402835000 at dates 30, 35 and 40.
These totals precede any deletion of bounded sites.

**Tapers.** Multiply the first taper by its scale $h$ and
the second by $k=\lceil\sqrt h\rceil$. The absolute sums
of second differences must both be four. The first ranges
over $1\le h\le128$ and the second over $9\le h\le1024$.
Quick mode ends these ranges at 16 and 128. At lengths
10 and 11 the short ramps meet below full height.

The finite observations do not establish the Gaussian
limit, its independence from the terminal site, convergence
of either fading test or the absence of escape. The power
bound on density is vacuous at the checked floor.
