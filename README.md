# MyUncle

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21223570.svg)](https://doi.org/10.5281/zenodo.21223570)

**A compact maintenance-lattice simulation framework** — one discipline-independent physical question, answered with publication-ready numerics and figures:

> *A directionally ordered medium is eroded by a state-dependent flux and restored by repair — when does order persist?*

The same mathematics describes XY magnets under site dilution, polymer photodegradation, liquid-crystal ordering, chiral molecular scaffolds in early life, magnetic storage decay, and superconducting order under pair-breaking — so MyUncle ships as **one ~450-line Python file** with discipline presets rather than six separate codebases.

## Why it exists (and how I use it)

I use MyUncle to build the **simulation and figure suites that support my manuscripts prior to submission to Springer Nature journals** — every analysis a referee expects from a maintenance/degradation study, reproducible from a single file and a single command. What normally takes a bespoke codebase per paper becomes:

```python
from MyUncle_core import reproduce_paper
reproduce_paper("Information Maintenance in Rotational Lattices",
                "an order-entropy bridge and its mean-field reduction",
                preset="chiral_scaffold_biology")
```

…which emits the full figure suite (entropy bridge, bifurcation diagram, dimensionless collapse, entropy production, finite-size scaling) plus a Markdown manuscript skeleton with front matter and captions, ready for `pandoc` → journal-style `.docx`.

## Advantages

- **One file, no infrastructure.** `numpy` + `scipy` + `matplotlib`. Runs anywhere, including modest laptops — every published result of mine from this framework was computed on consumer hardware.
- **Analytics and simulation cross-check each other.** Closed-form results (von Mises order–entropy bridge with exact `dS/dU = −κ`; mean-field fixed points and saddle-node bifurcation windows) sit beside a site-diluted XY kinetic Monte Carlo — a referee can verify the theory against the lattice in the same file.
- **Discipline presets.** Six parameterizations (`magnetism_xy`, `polymer_photodegradation`, `liquid_crystal`, `chiral_scaffold_biology`, `magnetic_storage_decay`, `superconducting_scaffold`) share one engine, making cross-domain claims literal rather than rhetorical.
- **A 6,000-point reference grid.** `full_parameter_grid()` sweeps T × R × G × u_s × β × h (5·6·5·4·5·2 = 6000 configurations) for landscape studies and method benchmarking. This grid also serves as a test landscape for the companion evolutionary-search framework [GaaR](https://github.com/sandlerleon/GaaR), which locates the grid's global optimum in a median of 18 evaluations (0.3 % of exhaustive cost).
- **Manuscript-first outputs.** Everything renders straight into the figure/caption structure journals want; the one-call `reproduce_paper()` makes the entire supporting-simulation package regenerable by reviewers and readers.

## The mathematics (headline results)

- **Order–entropy bridge** (von Mises): `U_χ = I₁(κ)/I₀(κ)`, `S(κ) = ln(2π I₀) − κU_χ`, with the exact identity `dS/dU_χ = −κ` (monotonicity proven via a Turán inequality).
- **Mean-field reduction**: `dI/dτ = μ(I)(1−I) − ρI` with a single controlling group `ρ = R / (kG(1−s·u_s))`; linear case collapses universally to `I* = 1/(1+ρ)`; Hill-feedback `μ(I)` opens a bistable window (ρ ≈ 3.9–11.3 at h=6, K=0.5, β=20) with saddle-node bifurcations and hysteresis.
- **Non-equilibrium steady state**: kinetic Monte Carlo with disorder-dependent kill rates and stochastic repair; kill/repair current balance; strictly positive Schnakenberg entropy production.
- **Field-free limit**: BKT physics recovered via helicity-modulus crossing `2T/π`, with site-dilution percolation at `1 − p_c ≈ 0.407`.

## Quickstart

```bash
pip install numpy scipy matplotlib
python MyUncle_core.py --demo          # self-test: analytics, lattice NESS, EPR, paper build
python MyUncle_core.py --grid-size     # -> 6000
python MyUncle_core.py --preset liquid_crystal --analysis bifurcation
python MyUncle_core.py --reproduce --title "My Title" --subtitle "my subtitle" --preset magnetism_xy
```

## Invoking it via Claude (or another AI assistant)

MyUncle is deliberately AI-assistant-friendly: it's a single self-contained file with a stable one-call API, so an assistant that can run code needs no setup beyond the repo itself.

**With Claude Code / Claude Desktop** (anything that can read files and run Python):

1. Clone the repo (or just drop `MyUncle_core.py` in your project).
2. Ask in plain language, for example:
   - *“Use MyUncle to generate a draft paper on liquid-crystal order maintenance”* → the assistant calls `reproduce_paper(title, subtitle, preset="liquid_crystal")` and hands you the figure suite + manuscript skeleton.
   - *“Run MyUncle's finite-size scaling for the magnetism preset and explain the helicity crossing”* → it runs the analysis and interprets the output.
   - *“Sweep MyUncle's 6000-point grid and find where maintenance efficiency peaks”* → it drives `full_parameter_grid()` (pairs naturally with [GaaR](https://github.com/sandlerleon/GaaR) for search instead of exhaustion).
3. The convention I use across my own Claude sessions: the phrase **“use MyUncle to …”** is the entire interface — the assistant reads this README plus the module docstring and knows the presets, the analyses, and the one-call entry point.

Two design choices make this work well: every capability is reachable from one importable file (no package install, no config), and results log to plain SQLite/PNG/Markdown artifacts that an assistant can read back and reason about in the same conversation.

## Companion project

[**GaaR — Goal-Aware Adaptive Regulation**](https://github.com/sandlerleon/GaaR): evolutionary architecture/parameter search on consumer hardware. MyUncle's 6000-point grid is one of GaaR's benchmark landscapes; the pairing (a physics engine that defines fitness landscapes + a search engine that navigates them) is used across my manuscripts.

[**GaaR-Studio / GaarQA**](https://github.com/sandlerleon/GaaR-Studio): the production-side sibling — the same regulate/evolve loop applied to a live media pipeline, and, as **GaarQA**, used for quality control: each generated artifact is an individual, a judge scores it against a written canon/spec, failures are regenerated with targeted mutations, and stubborn cases escalate instead of looping. It follows the same design contract as MyUncle (one SQLite DB as the only state; resumable, auditable, assistant-friendly) and is invoked the same way — *"use GaarQA to …"*.

## Citation

If you use MyUncle in academic work, please cite the Zenodo software archive:

```
Sandler, L. (2026). MyUncle: a compact maintenance-lattice framework for
order-persistence simulations across disciplines (v1.0.0). Zenodo.
https://doi.org/10.5281/zenodo.21223570
```

(Version DOI: `10.5281/zenodo.21223570` · all-versions DOI: `10.5281/zenodo.21223569`)

— Leon Sandler, Independent Researcher
