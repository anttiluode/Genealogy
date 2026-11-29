# Signal2Noise — 29 November 2026

Source pinned at [turn 016 commit](https://github.com/anttiluode/Signal2Noise/tree/c7ddd1fe3b4357cf837666422915083dd94bd22a). The handoff protocol alternates models under human activation, not autonomous background agents. Claims and corrections are tracked separately in the [ledger](https://github.com/anttiluode/Signal2Noise/blob/c7ddd1fe3b4357cf837666422915083dd94bd22a/LEDGER.md).

## What survives

- Temporal acquisition: mixed-seed reruns 138/144, no accepted controls; code/clock recovery, state tracking and alignment repair are distinct.
- Coded XOR closure does not extend to componentwise AND. Operator inference restricted to 104 Boolean/lag hypotheses; 45/48 exact across two sets; no wrong accepted real operators. Changing-gate holdout 576/576 accepted correct blocks with supplied pilots.
- Original depth prediction failed; accumulated unregenerated edge samples caused late clock failures. Boundary repair yielded the prospective 13.9 vs 14/24 result, with wide uncertainty and sender clustering. Strict one-hop teaching survives; original effect size was inflated.
- Rank sampling reaches n=63 in a low-noise regime, not general polynomial code reconstruction. The compositional-prior result is modest and the filter failure important.
- B016 fresh sequential-pilot holdout: 111552 vs 268800 pilot bits, 53664768 vs 58545152 trellis transitions, 479/480 correct vs 480/480. One erased block, no wrong accepts. C40 is author-run, not independently verified yet.

## Boundaries

Prior art documented in THEORY. No general novelty, arbitrary program induction, biological model or P=NP claim. The coded computation uses supplied aligned pilots and reset episodes. Told-decode remains more reliable at high noise; full end-to-end communication cost and latency unmeasured. Genealogy edges are conceptual, not source-code inheritance.
