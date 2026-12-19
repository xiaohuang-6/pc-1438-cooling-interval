# PC-1438 · A cooling-rate interval from isothermal kinetics and one reheating scan

For continuous homogeneous nucleation and growth, I derive the exact interval of fresh cooling thresholds compatible with an entire isothermal transformation curve and a reheating threshold after finite-rate preparation. Both endpoints can be realized even at fixed total integrated growth in the bulk model. Erasing preparatory nuclei removes the finite upper bound.

At the nominal AMZ4 rates reported by [Sohrabi et al.](https://www.sciencedirect.com/science/article/pii/S135964622100141X), a model that retains preparatory nuclei and assumes equal detectable transformed fractions must have the integral of inverse isothermal transformation time below 5805 K/s. This is a conditional consistency test. The paper does not calibrate equal cutoffs. The comparison of particular interaction models with experiment remains open.

Read [proof.md](proof.md) for definitions, assumptions, inverse construction, protocol choices and finite-volume limitations. The search and verification record is in [log.md](log.md).

Run in this directory with standard Python 3.8 or newer.

~~~sh
python3 -B verify.py
~~~

The program checks the change of variables against independent time integration, verifies four strict bounds with integer arithmetic and computes illustrative interval endpoints by quadrature. Only the strict ceilings are numerically certified. No external files or downloads are needed.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Some earlier batch commands cover several problems. Earlier screening results need not be part of the proof. Event names beginning with C refer to Codex, A to Antigravity. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
