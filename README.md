# **High-Frequency Monte Carlo Options Pricer (C++ / Python Hybrid)**

**Tags:** _C++ Python Multithreading Finance High-Performance Computing_

## Summary

_"A high-performance derivative pricing engine capable of executing 220+ Million simulations per second on Apple Silicon M1 Pro."_

## Technical Highlights

- Hybrid Architecture: Engineered a C++ backend with ctypes bindings to a Python data analytics layer, optimizing for both performance and usability.
- Parallel Computing: Implemented std::thread task parallelism to fully utilize 10-core architecture, achieving linear scalability.
- Memory Optimization: Designed an $O(1)$ space complexity accumulator pattern to minimize memory overhead during massive simulation runs.
- Cross-Architecture Compatibility: Solved ARM64 vs x86_64 linking issues to ensure seamless deployment on Apple Silicon environments.

# Visualization: Convergence & Scalability

The graph below demonstrates the Law of Large Numbers convergence (left) and linear time complexity (right) across 100 million simulations.

![alt text](monte_carlo_dashboard.png)
