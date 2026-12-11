# PCCE - Product Configuration & Compatibility Engine

Offline starter for deterministic industrial product configuration. Python 3.12 target, standard library only. All sample components are fictional; this is not an electrical design or safety certification tool.

## Run
From the repository root:

```sh
python -m unittest discover -s tests -v
python -m pcce samples/catalogue.json samples/valid.json
python -m pcce samples/catalogue.json samples/invalid.json
```

Exit codes: 0 valid, 1 incompatible, 2 invalid input. JSON catalogue components have unique IDs, categories, integer cost (synthetic currency units), power (W), and width (mounting units). Rules support requires and excludes. Configuration files contain positive integer quantities and optional aggregate limits in the limits object. Totals count quantities. Validation is deterministic and read-only.

Expected valid totals: cost 68000, power 132, width 9. Invalid example violates cost, power, width and BACnet dependency.

## Roadmap
D00 starter validator. S01 catalogue versioning and compatibility DSL; S02 compiler and propagation; S03 exact budgeted search; S04 independent reference verifier; S05 optimization; S06 conflict explanations; S07 minimum-change repair; S08 scale testing; optional UI.

## Limitations
No search, DSL, optimization, persistence, availability, category cardinality, electrical safety checks, or actual hardware compatibility claims. Aggregate limits are user supplied, not derived from selected equipment. A valid result means only that the supplied starter rules pass. Scale targets remain untested.
