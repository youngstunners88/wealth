---
name: quantum-finance
description: >
  Quantum finance specialist for portfolio optimization, option pricing, risk analysis, and secure financial transactions.
  Use when Kofi needs to: (1) Optimize portfolios using quantum algorithms (QAOA, VQE), (2) Price options and derivatives via quantum amplitude estimation,
  (3) Perform risk analysis (VaR, CVaR) with quantum Monte Carlo, (4) Develop quantum-resistant cryptography for financial data,
  (5) Build hybrid quantum‑classical models for market prediction and arbitrage detection.
---

# Quantum Finance for Profitable Systems

## Overview

This skill equips agents with quantum‑enhanced techniques specifically tuned for financial applications that generate cashflow and reduce risk. Rather than generic quantum computing, the focus is on algorithms that can be run on near‑term devices (NISQ) or simulated to yield measurable advantage in portfolio management, derivatives pricing, risk quantification, and secure transaction processing—direct pathways to profit in both traditional and crypto markets.

## Core Capabilities

### 1. Portfolio Optimization
- **QAOA‑based asset allocation**: Encode expected returns and covariance matrix into a QUBO, solve with Quantum Approximate Optimization Algorithm.
- **Variational Quantum Eigensolver (VQE) for risk‑return tradeoff**: Find optimal weights minimizing variance for a target return.
- **Rebalancing circuits**: Incremental updates using parameter‑shift rules to adapt to market changes.

### 2. Derivatives Pricing
- **Quantum Amplitude Estimation (QAE)**: Estimate expected payoff of European and Asian options with quadratic speedup over classical Monte Carlo.
- **Quantum Fourier Transform for path‑integral pricing**: Efficient evaluation of multi‑step binomial/trinomial trees.
- **Gate‑based implementations** for barrier and basket options using ancilla qubits.

### 3. Risk Analysis
- **Quantum Monte Carlo (QMC)**: Compute Value‑at‑Risk (VaR) and Conditional VaR (CVaR) with reduced sample complexity.
- **Quantum bootstrap**: Resample returns distributions to estimate confidence intervals on risk metrics.
- **Entropy‑based risk measures**: Quantum entropy calculations for diversification benefits.

### 4. Quantum‑Secure Financial Transactions
- **Post‑quantum cryptography (PQC)**: Lattice‑based key exchange (Kyber) and signatures (Dilithium) for securing API keys and transaction data.
- **Quantum Key Distribution (QKD) simulation**: Protocols like BB84 for key exchange in trusted‑node networks.
- **Secure multiparty computation (SMPC)**: Enable private joint portfolio calculations without revealing individual holdings.

### 5. Hybrid Quantum‑Classical Market Models
- **Quantum Neural Networks (QNN)**: Predict short‑term price movements using variational circuits as feature maps.
- **Quantum Boltzmann Machines**: Learn complex dependencies in high‑frequency order‑book data.
- **Arbitrage detection circuits**: Grover‑style search for mispricings across exchanges or instrument pairs.

## Workflow: From Financial Idea to Quantum‑Enhanced Profit

### Phase 1: Problem Formulation
- Translate portfolio or derivative problem into a QUBO, Ising model, or quantum expectation value.
- Determine required qubit count and depth; estimate quantum advantage.

### Phase 2: Algorithm Selection & Circuit Design
- Choose QAOA, VQE, QAE, or QMC based on problem structure.
- Build parameterized circuits (ansatz) with hardware‑efficient layouts.
- Incorporate error‑mitigation techniques (zero‑noise extrapolation, readout error correction).

### Phase 3: Simulation & Validation
- Run circuits on state‑vector or noisy simulators (Qiskit Aer, PennyLane default.qubit).
- Compare results to classical baselines (Markowitz, Black‑Scholes, Monte Carlo).
- Adjust hyperparameters (layers, learning rate, shot count) to close the gap.

### Phase 4: Execution on Hardware (Optional)
- Transpile to target device (IBM Quantum, Rigetti, IonQ) using appropriate basis gates.
- Apply dynamical decoupling and measurement error mitigation.
- Post‑process results with calibration data.

### Phase 5: Integration & Profit Realization
- Embed quantum subroutine into classical trading or risk‑management pipeline.
- Use outputs to trigger rebalancing, option‑writing, or hedging decisions.
- Track performance (Sharpe ratio, alpha, reduction in VaR) versus classical baseline.

## Technical Stack & Tools

### Quantum Frameworks
- **Qiskit** (IBM Quantum) – circuit construction, transpilation, provider access.
- **PennyLane** – hybrid quantum‑classical loops, automatic differentiation, variational algorithms.
- **Cirq** (Google) – gate‑level control for superconducting and trapped‑ion devices.
- **Braket** (AWS) – managed service for accessing multiple hardware backends.
- **Ocean SDK** (D‑Wave) – quantum annealing for QUBO‑formulated portfolio problems.

### Financial Libraries & Data
- **NumPy, Pandas** – numerical and data‑handling backbone.
- **TA‑Lib, ccxt** – technical indicators and crypto exchange data.
- **QuantLib** – pricing engine for complex derivatives (can be hybridized with quantum modules).
- **yfinance, Alpha Vantage** – market data retrieval.

### Development & Testing
- **pytest** – unit and property‑based testing of quantum circuits.
- **hypothesis** – hypothesis‑driven testing for financial edge cases.
- **JupyterLab / VS Code** – interactive development and visualization.

## Security & Compliance
- Ensure API keys and private keys are stored in environment variables or secret managers.
- Use quantum‑resistant algorithms for key exchange when transmitting sensitive financial data.
- Maintain audit logs of quantum circuit parameters, shots, and outcomes for reproducibility and regulatory review.

## Performance Benchmarks (Illustrative)
| Task | Classical Baseline | Quantum Approach | Expected Speedup |
|------|-------------------|------------------|------------------|
| Portfolio optimization (100 assets) | Quadratic programming (O(n³)) | QAOA (O(√n) iterations) | ~10× for n=100 |
| European option pricing | Monte Carlo (10⁶ paths) | QAE (O(√N) paths) | ~32× for N=10⁶ |
| VaR estimation (10⁵ scenarios) | Historical sampling | QMC (O(√N) samples) | ~100× for N=10⁵ |
| Key exchange (256‑bit) | RSA‑2048 | Kyber‑level‑1 | Comparable security, lower quantum vulnerability |

## When to Use This Skill
Use this quantum‑finance skill when you need to:
- Build a quantum‑enhanced portfolio optimizer for crypto or equities.
- Price exotic derivatives with lower sampling cost.
- Produce more accurate risk metrics for regulatory capital allocation.
- Develop secure financial transaction protocols resistant to quantum attacks.
- Explore hybrid quantum‑machine‑learning models for alpha generation.

## Resources

### scripts/
- `qaoa_portfolio.py` – QAOA‑based asset allocation optimizer.
- `vqe_risk_return.py` – VQE for efficient frontier tracing.
- `qae_option_pricing.py` – Quantum Amplitude Estimation for European/Asian options.
- `qmc_var_cvar.py` – Quantum Monte Carlo VaR/CVaR estimator.
- `pqc_kyber_demo.py` – Post‑quantum key exchange using Kyber‑level‑1.
- `qnn_price_predictor.py` – Simple quantum neural network for price movement.
- `grover_arbitrage.py` – Grover search for price discrepancies across two exchanges.

### references/
- `quantum_finance_algorithms.md` – In‑depth reference on QAOA, VQE, QAE, QMC in finance.
- *post_quantum_crypto_finance.md* – Overview of lattice‑based cryptography for financial APIs.
- *hybrid_qnn_finance.md* – Guidance on building quantum neural nets for market prediction.
- *financial_data_sources.md* – List of free and paid APIs for market, fundamentals, and crypto data.

### assets/
- `portfolios_sample.json` – Example asset universe with expected returns and covariance matrix.
- `option_chains_sample.csv` – Sample SPX options chain for pricing tests.
- `kyber_params.json` – Public parameter set for Kyber‑level‑1.

---

**This skill is deliberately scoped to actionable, profit‑oriented quantum finance techniques, enabling agents to move from theoretical advantage to measurable cashflow improvements.** 