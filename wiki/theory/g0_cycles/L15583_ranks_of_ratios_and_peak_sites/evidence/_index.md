---
name: theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence
desc: |
  Test ratio recovery and the trace on signed laps.
  Check the power series on three paths, including a
  square start with a zero row modulo two.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence

[[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/_index|..]]

[[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence/main.py --quick
~~~

Allow a few seconds per mode. The program uses exact arithmetic
and the shared tools package.

## Ratios on laps

Take primitive words up to rotation on gaps $1,2,3$ with
$p<S\le2p$, for $2\le p\le7$ in full mode and $p\le5$ in
quick mode. For each lag reconstruct every site from the two
successive ratios in
[[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/_proof|the proof]].
Compute the rational rank by elimination. Check (4) after
exponentiating both sides with the actual maximum row sum.
Full mode has 240 positive and 60 negative laps, with 1610
lags. Quick mode has 38 positive and 9 negative laps, with
161 lags. These are small examples. Separately the numerical
bounds (7) and (8) give the required rank at $H=256k^2$
for $8\le k\le64$ by integer comparison.

## Power tests on paths

Use eight returns to a terminal peak with $n=8$.

- For an integer start take the square of a root just above
  $2^{4096}$, congruent to 11 modulo $2^{13}$. The gaps are
  $2,1,2,1,1,2,1,1$. Congruences on the root modulo squares
  of eight distinct primes force one prime of valuation one
  on each later date, dividing no other site. The program
  checks each valuation directly. These eight columns and
  the constant column give determinant of magnitude one.
  Without the extra columns the binary rank is exactly eight
  because the first site is a square.
- Start at $(2^{8194}-7)/7$. The initial numerator is divisible
  by three. This tests the scaling identity before restricting
  to incoming odd sites.
- Start at $-(2^{8194}+251)/251$ for negative offsets and
  a denominator close to $2^8$.

Reconstruct the signed nodes and check the exact scaled site
formula and binary orders. For each of $\ell=2,3,5,251$ use
all pairs of nodes carrying exponents $\ell-1,1$ in index
order. Also take eight exponents $\ell-1$ followed by the
residue of eight modulo $\ell$. At two full mode uses every
nonzero binary list of even weight. There are 366 lists per
path in full mode and 148 in quick mode. At each list compute
the degree $t$ chosen in Section 5. Independent integer
convolution computes $\ell^h h! c_h$ through that degree.
Check that $\ell^{2h} c_h$ is integral and that $c_t\ne0$.

The asymptotic rank estimates and the general power test
are proved on paper. No extra positive integer cycle is
used in these checks.
