---
name: theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/evidence
desc: |
  Compare direct first meetings with the difference of
  two weighted path counts. Test the zero-based trial
  shift and the two successive clock convolutions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/evidence

[[theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/_index|..]]

[[theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/evidence/main.py
```

Allow a few seconds. Use every ordered pair of odd
starts through $127$ ($63$ with `--quick`), stopping at
first arrival at one, including starts there. Compare
the weighted first-meeting table with the subtraction
of shared children, retaining both depths and both
clocks. Enumerate binary trial strings through length
$12$ ($8$ with `--quick`) to check $P_i$, then compare
the two exact convolutions for combined orders through
$12$ ($8$) and sums through $24$ ($16$). Arithmetic
uses integers and fractions. The tests concern finite
identities. They do not check limiting distributions
or the determinant sign.
