---
title: 'MyUncle: a compact maintenance-lattice framework for order-persistence simulations across disciplines'
tags:
  - Python
  - statistical physics
  - kinetic Monte Carlo
  - directional statistics
  - non-equilibrium steady states
  - reproducible research
authors:
  - name: Leon Sandler
    orcid: 0000-0000-0000-0000
    affiliation: 1
affiliations:
  - name: Independent Researcher, Northbrook, Illinois, United States
    index: 1
date: 6 July 2026
bibliography: paper.bib
---

# Summary

Many physically distinct systems share one mathematical skeleton: a directionally
ordered medium is eroded by a state-dependent damage flux and restored by repair,
and the scientific question is when — and how much — order persists. The same
skeleton underlies XY magnets under site dilution, polymer photodegradation,
liquid-crystal ordering, chiral molecular scaffolds in origin-of-life chemistry,
magnetic storage decay, and pair-breaking in superconducting order.

`MyUncle` implements this skeleton once, as a single ~450-line Python module, and
exposes it at three mutually cross-checking levels: (i) closed-form analytics — a
von Mises order–entropy bridge with the exact identity $dS/dU_\chi=-\kappa$, whose
monotonicity follows from a Turán-type inequality for modified Bessel functions
[@mardia2000]; (ii) a mean-field reduction $dI/d\tau=\mu(I)(1-I)-\rho I$ with a
single controlling group $\rho$, exhibiting universal collapse $I^*=1/(1+\rho)$ in
the linear case and saddle-node bistability under Hill feedback; and (iii) a
site-diluted XY kinetic Monte Carlo with disorder-dependent kill rates and
stochastic repair, whose non-equilibrium steady states carry strictly positive
Schnakenberg entropy production [@schnakenberg1976] and whose field-free limit
recovers Berezinskii–Kosterlitz–Thouless behaviour via the helicity-modulus
crossing $2T/\pi$ [@kosterlitz1973].

Six discipline presets share the one engine, a 6{,}000-point reference grid
supports landscape studies, and a one-call `reproduce_paper()` entry point emits
the complete figure suite plus a manuscript skeleton, making every supporting
simulation regenerable by referees and readers.

# Statement of need

Researchers studying maintenance-versus-degradation questions typically write
bespoke simulation code per paper and per discipline, which referees cannot easily
re-run and successors cannot reuse. General-purpose lattice packages exist, but
they neither couple erosion/repair kinetics to directional order out of the box
nor produce publication-structured outputs.

`MyUncle` was built to support manuscripts submitted to statistical-physics and
interdisciplinary journals: the author's submissions use it as the single source
of every supporting figure, and its analytics/lattice duality lets a reviewer
verify theory against simulation inside one file with only `numpy`, `scipy`, and
`matplotlib` as dependencies. All documented results were computed on consumer
hardware. Validation is scripted: `--demo` reproduces the analytic bistable window
$(\rho \approx 3.92$–$11.30)$ against the mean-field solver, confirms positive
entropy production, and exercises every analysis path. At screening fidelity
($L=24$, 120 sweeps) a full 6{,}000-point grid sweep takes roughly seven minutes
on one desktop CPU (about 0.07 s per configuration), which also makes the grid a
practical benchmark landscape for optimization research: the companion
evolutionary-search framework `GaaR` [@sandler2026gaar] locates the grid's global
optimum in a median of 18 evaluations (0.3% of exhaustive cost) across 20 repeats.

The framework is deliberately friendly to AI-assisted research workflows: a
single importable file, a stable one-call API, and plain SQLite/PNG/Markdown
artifacts allow code-running assistants to drive analyses and read results back
within one conversation.

# Acknowledgements

The author thanks the maintainers of NumPy, SciPy, and Matplotlib.

# References
