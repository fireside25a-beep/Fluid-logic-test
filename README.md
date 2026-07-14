# 🌊 LLM Logic Benchmark: Fluid Vector Engine

An open-source **D2Q9 Lattice Boltzmann Method (LBM)** fluid vector simulation built to test and benchmark the deterministic reasoning capabilities of Large Language Models (LLMs).

## 🧠 The Experiment
When asked to solve 3D fluid equations directly in a text chat, LLMs frequently hallucinate mathematical steps. However, by enforcing an **executable specification constraint**, we can bypass linguistic pattern-matching and force the model to behave like a strict logician. This script is the exact compiled output of that experiment.

## 🚀 How to Run (Directly on Python or Google Colab)

### Dependencies
Ensure you have `numpy` installed:
```bash
pip install numpy
```

### Execution
Run the script using your terminal or local environment:
```bash
python fluid_sim.py
```

### Expected Output
The script maps out a 10x10x9 matrix tracking particle distributions across 5 execution steps. Because the grid is frictionless and uniform, the final scalar velocity at the center node `(5,5)` maintains the perfect physical invariant:
```text
Final velocity at node (5,5): 0.1
```

## 🔒 Safety Note
This repository contains pure, open-source academic physics formulas. It contains zero application infrastructure, proprietary engines, or custom security credentials.
