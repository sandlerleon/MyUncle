# Contributing

Issues and pull requests are welcome at https://github.com/sandlerleon/MyUncle.
Please: (1) keep the single-file design of `MyUncle_core.py` — new analyses belong
as methods on `Analyses`, new systems as entries in `PRESETS`; (2) run
`python tests/test_myuncle.py` and `python MyUncle_core.py --demo` before submitting;
(3) for scientific extensions, include the closed-form check alongside the
simulation where one exists. Questions: open a GitHub issue.
