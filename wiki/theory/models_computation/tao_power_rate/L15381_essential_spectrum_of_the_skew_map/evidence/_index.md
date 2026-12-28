---
name: theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence
desc: |
  Check the radius inequalities, conjugate phases, paired integer
  chains and characteristic polynomials of two residue operators.
created: 2026-12-26T10:19:08Z
updated: 2026-12-26T10:19:08Z
---

# theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence

[[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_index|..]]

[[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence/main.py --quick
```

Both modes run all cases. Allow a few seconds. The checker uses
the repository tools package, Python integers and fractions, and
python-flint for exact integer characteristic polynomials.

**Radii.** For $A=3,5$ bracket the square roots of $2,A$ between
successive thousandths by integer squares. Bound $2^{1/128}$
by $129/128$ and $A^{1/128}$ by $64/63$ using integer powers.
These bounds cover the substrip $\delta=1/2$, $|\sigma|\le1/128$
in the
[[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_proof|proof of the disk]].
Check that both diagonal bounds $B,C$ lie below $R$ and that
$R<1$ for three and $R>1$ for five. Also check $B,C<R$ at
$\delta=1,\sigma=0$. In both regimes check the overlap of the
inner disk and outer annulus via
$(\sqrt2-1)2^{1+\sigma+\delta}<2$.

**Right inverse.** For $A=3,5$ and $c=2-A,1,A$, take
$\delta=1/2$ and $p=i\pi/(2\ln2)$. Remove the common phase
and its inverse, leaving $(-i)^g$ in the transfer and $i^g$
in the right inverse. Represent the quarter turns by integer
pairs. Use the test $x\mapsto(x\bmod32)-12$. Compute its inverse
by the valuation and forward step modulo $2^{13}$ for gaps
through eight. Apply the transfer using the inverse branches
to every odd residue modulo 32. The two magnitudes multiply
to $3/4^g$. After scaling by $4^8$, the omitted geometric tail
contributes the original test. Check that the composition
recovers the test. Using the same phase twice instead gives
the alternating series with sum $-3/5$ times the test.

**Integer atoms.** For the same $(A,c)$ take $k=1,2,3$ unit
gaps, then one gap $G=k+2$. Build a second chain to the same
successor with final gap $G+(A-1)A^k$. Check the gaps, strict
rises, disjoint supports and shifted height bound directly.
For $t=0$ and $\lambda=1/2$, put coefficients $2^j$ and
$-2^j$ on the two chains at dates $0\le j\le k$. Check that
twice the residual has only the two initial terms.

**Precision matrices.** For $A=3,c=1$, use precisions $k=1,2$
and $p=0,2$. Form the matrices of the coupled compression
and the ternary test compression in residue coordinates.
Beyond gap $k$ the binary pullback is constant and the ternary
map repeats with period $P=2\cdot3^{k-1}$. With $s=1+p$,
sum each tail exactly by clearing the common denominator
$2^{sk}(2^{sP}-1)$.

Check that the coupled output drops one binary digit and that
a difference of ternary inputs agreeing through $k-1$ digits
vanishes at this precision. An input restricted to $3\bmod4$
forces gap one, so check its mass and final trit together.
For dimensions $N=6^k,3^k$ respectively, check the full
characteristic polynomial of the denominator-cleared matrix.
It is $\lambda^{N-1}(\lambda-Dm)$ for the denominator $D$
above and $m=M_3(p),3M_3(p)$ respectively.

The checks do not establish the infinite spectra, convergence
in operator norm, trace class or the boundary of continuation.
