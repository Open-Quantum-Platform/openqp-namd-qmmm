# openqp-namd-qmmm

Nonadiabatic molecular dynamics (**NAMD / SOC-NAMD**) and **ESPF QM/MM** embedding for
[OpenQP](https://github.com/Open-Quantum-Platform/openqp).

> **Status: scaffold / work in progress.** This repository is the future home of OpenQP's
> dynamics + QM/MM layer, currently being extracted from the main `openqp` package. **No
> functional code has been moved yet** — this is package structure only. The full extraction
> plan lives in `openqp` at
> [`pyoqp/docs/openqp-namd-qmmm-split-plan.md`](https://github.com/Open-Quantum-Platform/openqp/blob/main/pyoqp/docs/openqp-namd-qmmm-split-plan.md).

## What this will be

A **pure-Python** package on top of a compiled OpenQP core (the compute-intensive
electronic-structure and surface-hopping kernels stay in `liboqp`):

- **`openqp_namd_qmmm.dynamics`** — Tully fewest-switches surface hopping, SOC/ISC hopping,
  energy-based decoherence, TDC/NAC finite differences, velocity-Verlet propagation
  (from `oqp.library.namd`).
- **`openqp_namd_qmmm.qmmm`** — ESPF electrostatic QM/MM with a general **`MMBackend`**
  interface (OpenMM is the reference backend), plus ground-state QM/MM MD
  (from `oqp.library.qmmm_*`).

OpenMM is an **optional extra** — gas-phase NAMD/SOC-NAMD does not require it:

```bash
pip install openqp-namd-qmmm            # gas-phase NAMD / SOC-NAMD
pip install "openqp-namd-qmmm[openmm]"  # adds ESPF QM/MM
```

## Requires

A core built with the dynamics kernels compiled in (the defaults):

```bash
pip install openqp    # built with -DENABLE_NAMD=ON -DENABLE_QMMM=ON
```

If the core was built with those `OFF`, importing this package's features raises an
actionable error telling you to rebuild.

## Extraction status

| Step | Where | State |
| --- | --- | --- |
| 1. Compile-time gating of native NAMD/QM-MM kernels | `openqp` core | ✅ PR open (#264) |
| 2. General `MMBackend` interface refactor | `openqp` core | ⏳ planned |
| 3. Break the runtype dispatch seam (entry points) | `openqp` core | ⏳ planned |
| 4. Move `dynamics/` + `qmmm/` into this repo | this repo | ⏳ planned |

## License

Released under GPLv3, the same license as OpenQP.
