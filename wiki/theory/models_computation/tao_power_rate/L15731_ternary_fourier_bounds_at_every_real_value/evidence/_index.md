---
name: theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/evidence
desc: |
  Test both phase signs at every proper gap split, exchange
  mixed parity pairs and reconstruct rational grid paths
  from terminal numerators.
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/evidence

[[theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/_index|..]]

[[theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and repository
tools. Both modes run nine checks in under two seconds here.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/evidence/main.py --quick
~~~

**Signs at every split.** Apply the shortcut to each odd
$X$ in $[1,2^H)$ through $H$ steps for $2\le H\le10$,
or through length seven in quick mode. Write $x=T^H X$,
$n$ for the odd count and $B$ for the offset numerator
computed from the one positions. Check $2^H x=3^n X+B$.
At each proper split immediately before a one, let $i$
be the initial length and $j$ its odd count. This initial
part is the last $j$ gaps in the inverse order of the
[[theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/_proof|proof, §4]].

For $\eta=-3/2^j,1/2^j$ and $a=2^H\eta+3^j$ check that
the remaining character sees only the outer gaps. Compare
the full ternary phase with the sum of the remaining phase,
$2^H\eta x/3^n-\eta X$ and the binary phase in (11).
Check equality modulo one using fractions. Reversing the
binary sign must change at least one answer. Full mode
tests 8,194 signed phases and quick mode 642.

**Parity exchanges.** Enumerate all residues modulo $2^k$
for $4\le k\le11$, or through seven in quick mode. Recover
the starting residue for every parity word. Changing the
last bit changes the residue by $2^{k-1}$ modulo $2^k$.
For each mixed pair among the first $\lfloor k/4\rfloor$
pairs read backwards before the last bit, exchange its
letters and compare the actual change of residue with
the signed expression in §5. Full mode covers 3,960
exchanges and quick mode 120.

**Rational samples.** For $q=1,3,5,9$ and $1\le n\le4$
take every positive odd numerator $a<256$, or $a<32$ in
quick mode. Starting with $a/(q3^n)$ recover the unique
preceding numerators and gaps by the valuation in §8.
Starting at the recovered value $x=b/q$, reconstruct the
terminal rational directly as $2^{H_n}(x-U_n)/3^n$.
There are 2,048 paths in full mode and 256 in quick mode,
including reducible fractions.

These are exact checks of finite identities. They do
not establish the frequency alternatives, the analytic
bounds or singularity.
