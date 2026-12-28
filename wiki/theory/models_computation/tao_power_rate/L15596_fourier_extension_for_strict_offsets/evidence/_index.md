---
name: theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence
desc: |
  Compare visits computed forwards and by exact splitting.
  Check parity characters at every primitive denominator
  and count bases in two projection examples.
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence

[[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_index|..]]

[[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and repository
tools. Both modes took under a second here. The full run
has 20 checks and quick mode has 11.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence/main.py --quick
~~~

**Exact split before residue removal.** In
[[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_proof|§4]]
take $z=65$, $s=1/16$, $h=l/2$, $d=\lfloor m/2\rfloor$.
For $(l,m)=(22,4),(26,5),(32,6)$ there are respectively
$4,8,12$ strict starts, with $1529,1531,1534,1535$ in the
first case. Enumerate all positive starts through
$\lfloor z2^l/3^h\rfloor$ by forward steps and compare
the whole list with lifts from shorter inverse rows.
Strictness at distance $i$ is $v^{16}>2^iz^{16}$.
Quick mode takes the first case.

For an initial class $r\bmod 2^m$ let $v=T^m r$,
$q=J_m(r)$ and $C=2^m v-3^q r$. Shorter starts
$y\equiv v\bmod3^q$ of count $h-q$ lift to
$x=r+2^m(y-v)/3^q$. For every lift compare the full
and shorter scaled offsets $U=2^l z-3^h x$,
$U'=2^{l-m} z-3^{h-q}y$ by
$$
 U-2^mU'=3^{h-q}C,\qquad U\equiv2^l z-3^h r\bmod 2^d3^h.
$$
The congruence checks the center phase including its sign.

**Characters.** For $m=14$, $d=m/2$ enumerate one positive
period of length $2^m$. Quick mode takes $m=8$. For each
count $q$ and $1\le k\le d$ let $n_k(r)$ count starts
with that $q$ and residue $r\bmod2^k$. Check the opposite
sign pairs at $r,r+2^{k-1}$ against the two adjacent binomial
tail counts in §5, and every $n_d(r)$ against
$\binom{m-d}{q-J_d(r)}$. Sum the energies by primitive
denominator, including the zero character separately.
Orthogonality on the odd numerators gives the integer check
$$
 \binom mq^2+
 \sum_{k=1}^d2^{k-1}\sum_{r=0}^{2^{k-1}-1}
        (n_k(r)-n_k(r+2^{k-1}))^2
     =2^d\sum_{r=0}^{2^d-1}n_d(r)^2 .
$$

**Bases.** Append $(-1,-1,-1)$ or $(-1,-1,0)$ to the
three standard columns. Compute all maximal minors. Each
column occurs in three of four bases in the first case.
The second has three bases and column three occurs in all
three. These examples test both sides of the criterion
in §8. The finite checks do not establish any norm bound
or limiting statement.
