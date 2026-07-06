"""Smoke tests for MyUncle (run: python -m pytest tests/ or python tests/test_myuncle.py)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from MyUncle_core import Bridge, Config, MeanField, MC, grid_size


def test_bridge_exact_identity():
    # dS/dU = -kappa exactly
    assert float(Bridge.dS_dU(3.0)) == -3.0
    # A(kappa) monotone increasing, bounded in (0,1)
    assert 0 < float(Bridge.A(1.0)) < float(Bridge.A(5.0)) < 1


def test_meanfield_bistable_window():
    c = Config(L=16, n_seeds=1, equil_sweeps=30, meas_sweeps=30)
    win = MeanField(c).bistable_window()
    assert win is not None
    lo, hi = win
    assert abs(lo - 3.92) < 0.1 and abs(hi - 11.30) < 0.1
    assert abs(MeanField(c).I_star_linear(rho=1.0) - 0.5) < 1e-12


def test_ness_runs_and_balances():
    c = Config(L=16, n_seeds=1, equil_sweeps=30, meas_sweeps=30)
    r = MC(c).run_ness()
    assert 0.0 <= r["U"] <= 1.0
    assert r["J_kill"] >= 0 and r["J_rep"] >= 0


def test_grid_size():
    assert grid_size() == 6000


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"{name}: OK")
    print("ALL TESTS PASSED")
