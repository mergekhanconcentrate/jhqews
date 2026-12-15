# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Hyper-optimization module — grid search and Bayesian (Optuna TPE) SL/TP tuning."""

from .optimizer import run_optimization, run_multi_optimization

__all__ = ["run_optimization", "run_multi_optimization"]
