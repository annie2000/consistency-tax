# The Consistency Tax

**Why "99% accurate" is the most dangerous number in enterprise AI.**

The 1% failure you dismiss in your mental playground compounds into 40% failure across a 20-step enterprise pipeline.

📄 [Read the Interactive Paper](https://annie2000.github.io/consistency-tax/) · 🧮 [Run the Simulator](https://annie2000.github.io/consistency-tax/#sim-section)

---

## TL;DR

A 99% accurate AI model sounds nearly perfect. But real AI isn't 99% every time — it swings between runs. Some runs hit 100%, others drop to 88%. Average is 99%, but consistency varies.

When this model traverses a 20-step enterprise workflow:

| Consistency | σ | 20-Step E2E Success |
|---|---|---|
| Deterministic (exactly 99% every time) | 0 | 81.8% |
| Five Sigma (97–101% range) | 0.008 | 81.1% |
| Moderate variance (93–105% range) | 0.02 | 75.5% |
| High variance (84–114% range) | 0.05 | **59.6%** |

Same 99% average. **22-percentage-point gap** driven entirely by inconsistency.

The math: end-to-end accuracy includes a structural penalty **−σ²/2μ²** per step — the *consistency tax*.

## What's in This Repo

```
consistency-tax/
├── index.html                              # Interactive paper + simulator (GitHub Pages)
├── consistency_tax_sim.py                  # Python Monte Carlo simulation
├── paper/
│   ├── The_Consistency_Tax_Paper_EN.docx   # English paper
│   └── The_Consistency_Tax_Paper_KR.docx   # Korean paper (한글 논문)
├── LICENSE                                 # MIT
└── README.md
```

## Quick Start

### Interactive (Browser)
Visit **[annie2000.github.io/consistency-tax/](https://annie2000.github.io/consistency-tax/)** — read the full paper and run Monte Carlo simulations directly in your browser.

### Python
```bash
python consistency_tax_sim.py
python consistency_tax_sim.py --mu 0.99 --steps 5 10 20 30 90 --runs 50000
```

## Two Key Contributions

### 1. The Mental Playground
The unexamined cognitive space where users form implicit expectations about AI outputs without conscious probabilistic reasoning.

When you hear "99% accurate," you consciously know it's 99%. But operationally, your mental playground processes it as 100%. Discovering this gap is extraordinarily difficult — precisely because you "know" the number.

Grounded in:
- **Probability Neglect** — Sunstein (2002): people respond to possibilities, not probabilities
- **Base Rate Neglect** — Kahneman & Tversky (1973): salient information overrides statistical base rates

### 2. The Consistency Tax
The structural mathematical penalty **−σ²/2μ²** per step that:
- Is **always negative** when variance exists
- **Compounds linearly** with pipeline length
- Scales **quadratically** with σ
- Is a property of sequential stochastic processes, not a model-specific bug

## Key Results (μ = 0.99, N = 20, 50,000 runs)

| σ | Quality Level | Median E2E | P5 (worst 5%) | Consistency Tax |
|---|---|---|---|---|
| 0 | Deterministic | 81.8% | — | — |
| 0.008 | Five Sigma | 81.1% | 76.7% | −0.8% |
| 0.02 | Two Sigma | 75.5% | 67.0% | −7.7% |
| 0.03 | 1.3 Sigma | 70.0% | 59.1% | −14.4% |
| 0.05 | <1 Sigma | 59.6% | 45.4% | −27.1% |

At N = 90 (AgencyBench average), the high-variance model collapses to **9.5%**.

## Empirical Anchoring

Pipeline lengths anchored in peer-reviewed benchmarks:
- **AgencyBench** (ACL 2026 Main): avg. 90 tool calls per real-world scenario
- **BPI Challenge 2018** (TU Eindhoven/IEEE): avg. 57 events per case, 14 activities
- **BPI Challenge 2014**: 466,737 events across 46,616 traces, 39 activities

## The Core Insight

> Average accuracy is the most dangerous metric in enterprise AI.
> The question is not "how accurate?" — it's **"how consistent?"**

The mental playground explains **why** organizations ignore variance.
The consistency tax explains **what happens** when variance is ignored.

Together, they create a *dual blindness*: not knowing the problem exists while the problem worsens — a primary driver of the gap between enterprise AI adoption (88%) and performance (6% high performers).

## Citation

```bibtex
@article{choi2026consistency,
  title={The Consistency Tax: How Probability Neglect and Per-Step Variance 
         Compound to Undermine Enterprise AI Pipelines},
  author={Choi, Ihnaee},
  year={2026},
  note={Working Paper}
}
```

## License

MIT License. Share freely with attribution.

---

*Ihnaee Choi · AI Solution Architect, ServiceNow · May 2026*
