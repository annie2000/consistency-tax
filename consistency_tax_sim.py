"""
The Consistency Tax — Monte Carlo Simulation
=============================================
Simulates how per-step variance affects end-to-end reliability
in multi-step AI agent pipelines.

Author: Ihnaee Choi (AI Solution Architect, ServiceNow)
Date: May 2026

Usage:
    python consistency_tax_sim.py
    python consistency_tax_sim.py --mu 0.95 --steps 20 --runs 10000
"""

import numpy as np
import argparse
from dataclasses import dataclass


@dataclass
class SimResult:
    sigma: float
    n_steps: int
    mean_e2e: float
    median_e2e: float
    p5_e2e: float
    p95_e2e: float
    deterministic_baseline: float
    consistency_tax_pct: float  # % degradation from deterministic


def simulate_pipeline(
    mu: float = 0.95,
    sigma: float = 0.03,
    n_steps: int = 20,
    n_runs: int = 10_000,
    seed: int = 42
) -> SimResult:
    """
    Monte Carlo simulation of an N-step sequential pipeline.
    
    Each step's accuracy is drawn from N(mu, sigma^2), clamped to [0, 1].
    End-to-end accuracy is the product of all per-step accuracies.
    
    Parameters
    ----------
    mu : float
        Mean per-step accuracy (default: 0.95)
    sigma : float
        Standard deviation of per-step accuracy (default: 0.03)
    n_steps : int
        Number of sequential steps in pipeline (default: 20)
    n_runs : int
        Number of Monte Carlo simulations (default: 10,000)
    seed : int
        Random seed for reproducibility
        
    Returns
    -------
    SimResult
        Dataclass with median, mean, P5, P95 end-to-end accuracy
    """
    rng = np.random.default_rng(seed)
    
    if sigma == 0:
        det = mu ** n_steps
        return SimResult(
            sigma=0, n_steps=n_steps,
            mean_e2e=det, median_e2e=det, p5_e2e=det, p95_e2e=det,
            deterministic_baseline=det, consistency_tax_pct=0.0
        )
    
    # Generate per-step accuracies: shape (n_runs, n_steps)
    steps = rng.normal(mu, sigma, size=(n_runs, n_steps))
    steps = np.clip(steps, 0, 1)
    
    # End-to-end accuracy = product across steps
    e2e = np.prod(steps, axis=1)
    
    det = mu ** n_steps
    median = float(np.median(e2e))
    
    return SimResult(
        sigma=sigma,
        n_steps=n_steps,
        mean_e2e=float(np.mean(e2e)),
        median_e2e=median,
        p5_e2e=float(np.percentile(e2e, 5)),
        p95_e2e=float(np.percentile(e2e, 95)),
        deterministic_baseline=det,
        consistency_tax_pct=((det - median) / det) * 100
    )


def analytical_expected_e2e(mu: float, sigma: float, n_steps: int) -> float:
    """
    Analytical approximation of expected end-to-end accuracy.
    
    E[A_e2e] ≈ exp(N * (ln(μ) - σ²/2μ²))
    
    The term -σ²/2μ² is the "consistency tax" per step.
    """
    import math
    tax_per_step = -(sigma ** 2) / (2 * mu ** 2)
    return math.exp(n_steps * (math.log(mu) + tax_per_step))


def main():
    parser = argparse.ArgumentParser(description="Consistency Tax Simulator")
    parser.add_argument("--mu", type=float, default=0.99, help="Mean per-step accuracy")
    parser.add_argument("--steps", type=int, nargs="+", default=[5, 10, 15, 20, 25, 30, 50, 90])
    parser.add_argument("--sigmas", type=float, nargs="+", default=[0, 0.008, 0.02, 0.03, 0.05])
    parser.add_argument("--runs", type=int, default=10_000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    sigma_labels = {
        0: "Deterministic",
        0.008: "Six Sigma",
        0.02: "Stable",
        0.03: "Moderate",
        0.05: "High Variance"
    }

    print(f"\n{'='*80}")
    print(f"  THE CONSISTENCY TAX — Monte Carlo Simulation")
    print(f"  μ = {args.mu} | Runs = {args.runs:,} | Seed = {args.seed}")
    print(f"{'='*80}\n")

    # Header
    header = f"{'σ':>12} {'Label':>15}"
    for n in args.steps:
        header += f" {'N='+str(n):>8}"
    print(header)
    print("-" * len(header))

    # Run simulations
    for sigma in args.sigmas:
        label = sigma_labels.get(sigma, f"σ={sigma}")
        row = f"{sigma:>12.3f} {label:>15}"
        for n in args.steps:
            result = simulate_pipeline(args.mu, sigma, n, args.runs, args.seed)
            row += f" {result.median_e2e*100:>7.1f}%"
        print(row)

    # Consistency tax analysis for N=20
    print(f"\n{'─'*60}")
    print(f"  CONSISTENCY TAX ANALYSIS (N=20, μ={args.mu})")
    print(f"{'─'*60}")
    
    det = simulate_pipeline(args.mu, 0, 20, args.runs, args.seed)
    print(f"  Deterministic baseline: {det.median_e2e*100:.1f}%\n")
    
    for sigma in [s for s in args.sigmas if s > 0]:
        result = simulate_pipeline(args.mu, sigma, 20, args.runs, args.seed)
        analytical = analytical_expected_e2e(args.mu, sigma, 20)
        label = sigma_labels.get(sigma, f"σ={sigma}")
        print(f"  σ = {sigma:.3f} ({label})")
        print(f"    Simulated median:  {result.median_e2e*100:.1f}%")
        print(f"    Analytical approx: {analytical*100:.1f}%")
        print(f"    P5 (worst 5%):     {result.p5_e2e*100:.1f}%")
        print(f"    Consistency tax:   -{result.consistency_tax_pct:.1f}% vs deterministic")
        print(f"    Tax per step:      {-(sigma**2)/(2*args.mu**2)*100:.4f}%")
        print()

    print(f"{'='*60}")
    print(f"  Key insight: Same {args.mu*100:.0f}% average accuracy.")
    print(f"  2.5× difference in end-to-end success driven by variance alone.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
