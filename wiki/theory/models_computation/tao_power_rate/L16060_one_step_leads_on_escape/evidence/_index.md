---
name: theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/evidence
desc: |
  Count strict suffixes forward and backward, check
  the residue test after removing a prefix, and compare
  disjoint first entries on a segment starting at 27.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/evidence

[[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/_index|..]]

[[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/evidence/main.py
```
or add `--quick`. Both modes use exact integer and fraction
arithmetic with the repository evidence tools and take
a few seconds or less.

For the [[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/_proof|strict words in Sections 2 and 4]],
take every duration $0\le h\le11$ and target $1\le z\le9$.
Quick mode takes $h\le7$. Every eligible start is at most
$9\cdot2^h$ since each step at worst halves the site.
Iterate those starts and test whether the last tilted
count exceeds every earlier one. Compare the full lists
of starts and odd counts to the inverse tree with the
strictness test on each added suffix. Remove the first
$p$ letters for $1\le p\le\min(3,h)$. Recover the site
at $p$ from the binary class representative and the affine
increment, and check membership at the remaining length
and count.

For Section 6 use the first 19 steps from 27, or 13 in
quick mode. Check distinctness on this segment. At every
date $n\ge2$ in it following an odd departure, take all
strict inverse paths of length $n-1$. Test that their
starts are disjoint, the last departures are even, and
the first entries occur at the designated sites and
dates. There are 380 starts, or 71 in quick mode.
Compare the normalized heights of the two paths at the
last site of the segment, using their respective elapsed
times and counts. The ratio must be $3^q/2$.

No escaping start is known here. The finite segment
checks neither an infinite completed height nor a
counting asymptotic, residue estimate, or density.
