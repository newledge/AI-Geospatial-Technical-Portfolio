# Evaluation and responsible release

| Layer | Record | Avoid claiming |
| --- | --- | --- |
| Dataset | Geographic grouping, valid coverage, acquisition and label versions | Random tile splits establish geographic transfer |
| Segmentation | Class IoU, precision, recall and support | Pixel scores establish object identity |
| Objects | Matching definition, duplicates, merges and splits | External-map agreement is independent ground truth |
| Temporal change | Common alignment, gain/loss, missing observations | Every predicted change occurred physically |
| Label review | Frozen predictions, original and revised references | Revised reference agreement is algorithm improvement |
| Transfer | Independent region and resolution | In-domain accuracy generalizes automatically |
| Engineering | Interface, regression tests, latency and error handling | Deployment establishes acceptance |
| Oversight | Source version, review decisions and approved outputs | AI provides legal decisions |

For a future municipal pilot, separately evaluate extraction, provenance, spatial matching and staff review time using locally reviewed references. Targets remain prospective until measured.

Release only original synthetic demonstrations, authorized public references and approved high-level experience descriptions. Do not release institutional data, models, benchmarks, screenshots or unpublished patent mechanisms without authorization. No active competition questions, answers, prompts, solver code or submission artifacts are included.
