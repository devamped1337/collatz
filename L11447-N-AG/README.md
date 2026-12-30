# L11447 · Ten-row candidate restrictions

**Research snapshot, stages N–AG · 30 December 2026**  
[Latest mathematical note](Collatz-L11447-AG.md) · [Earlier notes](prior/) · [Earlier C–M submission](https://github.com/plasma-ai/collatz/pull/64) · [Original problem](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index.md)

L11447 remains open. These are author-reported necessary conditions on a hypothetical ten-term dependence under the large-cutoff and lifting assumptions stated in the notes. The argument awaits independent mathematical review and has no Lean certification. The computations check finite consequences of the assumptions. They do not establish ten-row independence, full rank or the Collatz conjecture.

## Results

| Stage | Zero-drift denominators left | Removed in stage |
|---|---:|---:|
| [AD](prior/Collatz-L11447-AD.md) | 824,133 | — |
| AE · compatible component sizes | 820,664 | 3,469 |
| AF · odd-prime bound of 6/19 | 806,873 | 13,791 |
| AG · separate tree slots for the two groups | **789,165** | **17,708** |

AE–AG exclude 34,968 further denominators. The maximum remaining denominator is 22,223,199,398,400. The nonzero-drift list stays at 44,535, with maximum 20,756,736,000. The lists may overlap.

**Correction.** AG uses the bound that the required split fraction is at most twice the available weight. A preliminary calculation used half the weight and overstated the exclusions. The corrected calculation includes a positive control at the previous maximum. The separate exact check tests the partitions directly.

## Reproduce the snapshot

This branch is a standalone evidence distribution on the fork. It leaves the upstream wiki, claim standing and earlier PR unchanged. All 229 files are covered by [the manifest](manifest.json). The notes are readable here. The [evidence archives](evidence/) contain programs, tables, masks, exclusion records, certificates and expected outputs. The largest certificate is divided into numbered parts. The assembly script restores them in order and verifies every file.

From a fresh directory, with Git and Python 3.10 or later, run

```sh
git clone --depth 1 --single-branch --branch artifacts/l11447-n-ag --filter=blob:none --sparse https://github.com/devamped1337/collatz.git collatz-snapshot
cd collatz-snapshot
git sparse-checkout set L11447-N-AG
cd L11447-N-AG
python -B assemble.py
cd L11447-replay
python -B replayAG.py
python -B listAG.py zero 558938592597
python -B listAG.py zero 22223199398400
```

The lookups should print `excluded` and `survives`. The quick replay checks mask transitions and worked examples. For the full rejection checks and forward regeneration, see [section 6 of the AG note](Collatz-L11447-AG.md). The C# programs use PowerShell 7.5 or later. Keep Python assertions enabled.
