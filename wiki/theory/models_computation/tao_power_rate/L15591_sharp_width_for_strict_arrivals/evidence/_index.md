---
name: theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/evidence
desc: |
  Recover binned counts and reciprocal masses from the signed
  rows and compare with forward iteration. Check spacing
  records by integer arithmetic.
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/evidence

[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_index|..]]

[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the repository
tools. Each mode takes under a second here and runs 15 checks.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/evidence/main.py --quick
~~~

**Signed rows.** Both $12$ and $13$ first visit $5$ after
three steps. Only $13$ gives a strict visit. For each of
$z=1,2,3,5,8,17$ traverse the inverse tree through time
$13$ and form the rows of
[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_proof|§1]].
The earlier site $v$ at distance $i$ must pass
$v^{16}>2^iz^{16}$. From each cut $n=0,6$ propagate the
initial row and all subsequent signed errors as in §2.
There are negative terms in every test.

At each resulting time $t$ and count $h$, retain the offset
$U$ and bin the ratio $r=2^t3^{-h}(1-U/z)$ using left-closed
bins with edges $1,2,3,4,6,8,12,16,24,32$. For weight $a$,
accumulate $a/(1-U/z)$ and $ra/(1-U/z)$. Compare the two
entire tables after cancellation with the reciprocal masses
and counts from forward iteration of every $z\le x<32z$,
stopping at the first visit and checking the previous sites.
Quick mode uses time $7$ and cuts $0,3$.

**Spacing.** For $1\le k\le512$ take $b$ one less than the
bit length of $3^k$. Then
$$
 q_k=\min(3^k/2^b,2^{b+1}/3^k)=2^{\|k\log_2 3\|}.
$$
The successive strict minima occur at $1,2,5,12,41,53,306$.
Check $q_k^k<2$ at each record. These give examples of
$\sqrt L\|k\theta\|<1$ at $L=k^2$ in §5. Quick mode stops
at $24$. The examples test finite identities and do not
certify the limiting estimates.
