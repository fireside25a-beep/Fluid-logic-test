# 🌊 LLM Logic Benchmark: Fluid Vector Engine

An open-source **D2Q9 Lattice Boltzmann Method (LBM)** fluid simulation built to explore and benchmark the deterministic reasoning capabilities of Large Language Models (LLMs).

## 🧠 The Experiment

When asked to solve 3D fluid equations directly in a text conversation, LLMs can produce mathematically inconsistent intermediate steps. By instead enforcing an **executable specification constraint**, the model is guided to generate a complete program whose correctness can be verified by compilation and execution. This repository contains the generated implementation used in that experiment.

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

The script allocates a **10×10 D2Q9 lattice**, where each lattice node stores **nine particle distribution functions** corresponding to the discrete velocity directions of the D2Q9 model. The simulation executes **5 time steps**.

Because the lattice is initialized with a uniform velocity field on a frictionless, periodic domain, the velocity remains invariant. The expected output is:

```text
Final velocity at node (5,5): 0.1
```

## 🔒 Safety Note

This repository contains a small educational implementation of the D2Q9 Lattice Boltzmann Method for benchmarking LLM-generated code. It contains no application infrastructure, proprietary engines, confidential datasets, or security credentials.

License

MIT
