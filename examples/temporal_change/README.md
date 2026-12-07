# Synthetic temporal mask audit

Standalone standard-library Python example using invented binary grids. No actual location, imagery, institutional or competition material is included.

From repository root:

```bash
python3 examples/temporal_change/temporal_change_audit.py
python3 -m unittest discover -s examples/temporal_change -p 'test_*.py' -v
```

| Cell | Before | After | Valid | Result |
| --- | --- | --- | --- | --- |
| A | 0 | 1 | yes | Gained |
| B | 1 | 1 | yes | Stable foreground |
| C | 1 | 0 | yes | Lost |
| D | 0 | 0 | yes | Stable background |
| E | 1 | 0 | no | Excluded |
| F | Unknown | 1 | yes | Unknown |

Assumed cell area: 4 square metres. Expected gain 4 m², loss 4 m², net 0 m²; comparable coverage 4/6 (66.7%). Net zero does not imply no change. Five tests cover the example, absent comparable observations, malformed grids, invalid area and invalid mask values.

The caller must establish common alignment and constant metric cell area. No reprojection, segmentation or physical change validation is performed.
