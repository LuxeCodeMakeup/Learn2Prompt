# Project B · Verification record

**Date** — 2026-12-11  
**Environment tested** — Linux, POSIX shell, Python 3.12.14, Matplotlib 3.10.8  
**Input SHA-256** — `c16158fee5e5d6a412c27c2b6b1a094ac82b16bfaf42ecd42210133006c3cb64`

| Check | Observed outcome |
|---|---|
| Clean setup | Executed the shell blocks from each of the three READMEs from separate fresh project copies. Installed the pinned requirements in fresh virtual environments for the two report walkthroughs. |
| Starter | `python3 -m unittest discover -s starter/tests -v` ran 4 tests, all passed. Covers the CLI, units/header, empty files, measured zero, malformed rows, duplicate keys, non-finite numbers and missingness. |
| Complete edition | `.venv/bin/python -m unittest discover -s solution/tests -v` ran 7 tests, all passed. Covers reordering, positions found only in one treatment, no pairs, export contents, validation failures and existing output protection. |
| Reproduction | Each clean report matched the archived CSV, interpretation and PNG byte for byte on this configuration. |
| Figure inspection | Opened the exported PNG. Confirmed axis units, synthetic label, legend, uncertainties and the missing pair at 4 mm. |
| Regression | In a temporary faulty copy, the 2 mm assertion failed with `AssertionError: -20.0 != -30`. Restored the position lookup. The same test passed, followed by all 7 report tests. |

## Independent arithmetic

| Position (mm) | Before (MPa) | After (MPa) | After − before (MPa) |
|---:|---:|---:|---:|
| 0 | 148 | 112 | −36 |
| 2 | 132 | 102 | −30 |
| 4 | 115 | missing | — |
| 6 | 88 | 93 | +5 |
| 8 | 84 | 70 | −14 |
| 10 | 72 | 64 | −8 |

The five signed differences sum to −83 MPa. The equal-weight mean is −83 / 5 = −16.6 MPa. Both numbers describe this synthetic fixture.

[Clean-run commands](../README.md) · [Failure and fix commands](../prompt-trace.md) · [Generated comparison](../report/comparison.csv) · [Figure](../report/stress.png)

**Untested configurations** — Windows, macOS and other Python or dependency versions.
