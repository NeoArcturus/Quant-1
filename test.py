import ctypes
import time
import os

# 1. Load the Shared Library
# We get the absolute path to ensure Python finds it
lib_path = os.path.abspath("./src/libmontecarlo.so")
montecarlo = ctypes.CDLL(lib_path)

# 2. Define Argument Types (Crucial for ctypes)
# C++ signature: double, double, double, double, double, int
# We must tell Python that these match ctypes.c_double and ctypes.c_int
montecarlo.price_european_call.argtypes = [
    ctypes.c_double,  # S0
    ctypes.c_double,  # K
    ctypes.c_double,  # r
    ctypes.c_double,  # sigma
    ctypes.c_double,  # T
    ctypes.c_int     # num_sims
]

# 3. Define Return Type
montecarlo.price_european_call.restype = ctypes.c_double

# 4. Run the Simulation
S0 = 100.0
K = 100.0
r = 0.05
sigma = 0.2
T = 1.0
num_sims = 100_000_000

print(f"Running {num_sims} simulations on ALL CORES...")

start = time.time()
price = montecarlo.price_european_call(S0, K, r, sigma, T, num_sims)
end = time.time()

print("------------------------------------------------")
print(f"Option Price: {price:.4f}")
print(f"Time Taken:   {end - start:.4f} seconds")
print(
    f"Throughput:   {num_sims / (end - start) / 1_000_000:.2f} Million sims/sec")
print("------------------------------------------------")
