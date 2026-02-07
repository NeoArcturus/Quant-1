from scipy.stats import norm
import ctypes
import os
import time
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------------------------------------------
# 1. Load the Parallel Library
# -----------------------------------------------------------------------------
lib_path = os.path.abspath("./src/libmontecarlo.so")
montecarlo = ctypes.CDLL(lib_path)

montecarlo.price_european_call.argtypes = [
    ctypes.c_double, ctypes.c_double, ctypes.c_double,
    ctypes.c_double, ctypes.c_double, ctypes.c_int
]
montecarlo.price_european_call.restype = ctypes.c_double

# -----------------------------------------------------------------------------
# 2. Benchmark & Plotting
# -----------------------------------------------------------------------------
S0, K, r, sigma, T = 100.0, 100.0, 0.05, 0.2, 1.0

# Theoretical Black-Scholes Price (for comparison)
# Using scipy to calculate it exactly
d1 = (np.log(S0/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
d2 = d1 - sigma*np.sqrt(T)
bs_price = S0 * norm.cdf(d1) - K * np.exp(-r*T) * norm.cdf(d2)

print(f"Black-Scholes Theoretical Price: {bs_price:.4f}")

# Simulation Sizes: 1k, 10k, ..., 1M
sim_sizes = np.logspace(3, 6, num=1000, dtype=int)
prices = []
times = []

print("Running convergence test...")

for N in sim_sizes:
    start = time.time()
    p = montecarlo.price_european_call(S0, K, r, sigma, T, int(N))
    end = time.time()
    prices.append(p)
    times.append(end - start)

# -----------------------------------------------------------------------------
# 3. Visualization
# -----------------------------------------------------------------------------
plt.figure(figsize=(12, 6))

# Plot 1: Convergence
plt.subplot(1, 2, 1)
plt.axhline(y=bs_price, color='r', linestyle='--',
            label='Black-Scholes Analytical')
plt.plot(sim_sizes, prices, marker='o',
         alpha=0.6, label='Monte Carlo Estimate')
plt.xscale('log')
plt.title(f"Monte Carlo Convergence (Target: {bs_price:.2f})")
plt.xlabel("Number of Simulations (Log Scale)")
plt.ylabel("Option Price")
plt.legend()
plt.grid(True, which="both", ls="-", alpha=0.2)

# Plot 2: Speed
plt.subplot(1, 2, 2)
plt.plot(sim_sizes, times, color='green', marker='x')
plt.xscale('log')
plt.yscale('log')
plt.title("Execution Time vs Simulations")
plt.xlabel("Number of Simulations")
plt.ylabel("Time (seconds) - Log Scale")
plt.grid(True, which="both", ls="-", alpha=0.2)

plt.tight_layout()
plt.savefig("monte_carlo_dashboard.png")
print("Dashboard saved as 'monte_carlo_dashboard.png'")
plt.show()
