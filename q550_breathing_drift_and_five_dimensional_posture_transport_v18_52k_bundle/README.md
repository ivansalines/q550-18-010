# Q550 — v18.52k: Radial Breathing Drift & Five-Dimensional Posture Transport Audit

## Purpose

Continue the **same nonlinear physical 10D model** from the authenticated v18.52j
endpoint at **global xi = 6.4** to **xi = 12.8** (default). No modifications to
forcing, model coefficients, kinetic Cartesian 5D embedding or midpoint kappa.
Restart the physical reference and four physical kicks per seed separately,
then compare their physical 5D differences at *matched material time tau*.

The j sendback established 2 additional D minima and 2 D maxima per kick over
xi=3.2..6.4, plus changing radial baselines and evolving physical orientation.
It did not establish exact periodicity, stability, material memory or closure.

## Server command

```bash
cd /root/elab1/hysteresis
unzip /root/Downloads/q550_breathing_drift_and_five_dimensional_posture_transport_v18_52k_bundle.zip
cd q550_breathing_drift_and_five_dimensional_posture_transport_v18_52k_bundle
OPENBLAS_NUM_THREADS=1 PYTHON_BIN=python3.13 \
  bash run_on_server.sh --xi-end 12.8 --samples 32769 --refine \
  2>&1 | tee ../v18_52k_server.log
```

Historical external v18.51s archive must be present at its original server path
and SHA-256 `553775d6f46c613b6be384fb39abef81a5ab429a3188f691c125200a185d2c8b`.
Override with `--source-s-path /absolute/path/to/valid/archive.zip` if needed.

For a shorter diagnostic first, `--xi-end 9.6 --samples 16385 --refine`. Full
default is 12.8; safety cap 19.2. Keep `--refine` for scientific comparisons.

## Traceability

- Full original authenticated j server sendback in `inputs/` (includes i/h/g/f/e/d).
- Byte-identical j generator in `reference/`.
- Actual new k generator and test scripts in `scripts/` and `tests/`.
- 11D (10D+clock) states for nominal/refined reference and kicks, matched-time
  scalar traces, actual relative physical 5D vectors, event extrema, CSV ledgers,
  summary and diagnostic PNGs.
- Parent source/output manifests authenticated before nonlinear execution.
- Output and source SHA-256 manifests + fully packed k server sendback.

## Primary questions

1. Do repeated minima/maxima persist? How do their spacings vary in material time?
2. Is the baseline between successive minima drifting, and by how much?
3. At successive D minima, do full 5D directions, radii and positions recur?
4. Does the accumulated angular path differ from the final angle to the fixed h seam?
5. Does drive-clock mismatch remain numerically controlled?

**No closure conclusion follows from scalar D minima or near-overlap in any 2D projection.**
All roots are finite-grid bracketed numerical events, checked against refined
DOP853 when `--refine` is active, not interval-certified exhaustive roots.
