import numpy as np
import matplotlib.pyplot as plt

# Function to calculate V3(k) for odd values of k
def V3(k, y):
    if k % 2 == 1:
        return ((-1)**((k-1)//2)) * (y**k) / np.math.factorial(k)
    else:
        raise ValueError("k must be an odd integer.")

# Define the delta function
def delta(n):
    return 1 if n == 0 else 0

# Calculate V2(k) using the recursive formula provided
def V2(k, V2_values, V3_values):
    sum_term1 = sum(delta(r-1) * (k-r+1) * V3_values[k-r+1] if (k-r+1) < len(V3_values) else 0 for r in range(k+1))
    sum_term2 = sum(delta(r-1) * V3_values[k-r] if (k-r) < len(V3_values) else 0 for r in range(k+1))
    
    V2_k_plus_1 = (1/(k+1)) * (sum_term1 + V2_values[k] - sum_term2 + (V3_values[k] if k < len(V3_values) else 0))
    
    return V2_k_plus_1

# Calculate V1(k+1) using the provided formula
def V1(k, V1_values, V2_values, V3_values):
    sum_term1 = sum(delta(r-1) * (k-r+1) * V2_values[k-r+1] if (k-r+1) < len(V2_values) else 0 for r in range(k+1))
    sum_term2 = sum(delta(r-2) * (k-r+1) * V3_values[k-r+1] if (k-r+1) < len(V3_values) else 0 for r in range(k+1))
    sum_term3 = sum(delta(r-1) * V2_values[k-r] if (k-r) < len(V2_values) else 0 for r in range(k+1))
    sum_term4 = sum(delta(r-2) * V3_values[k-r] if (k-r) < len(V3_values) else 0 for r in range(k+1))
    sum_term5 = sum(delta(r-1) * V3_values[k-r] if (k-r) < len(V3_values) else 0 for r in range(k+1))
    
    V1_k_plus_1 = (1/(k+1)) * (sum_term1 - sum_term2 - V1_values[k] + sum_term3 + V2_values[k] - sum_term4 - 2 * sum_term5)
    
    return V1_k_plus_1

# Define the exact solution functions for comparison
def dtm_exact_solution1(x):
    return np.exp(-x) + x * np.exp(x)

def dtm_exact_solution2(x):
    return np.exp(x) + x * np.sin(x)

# Approximate solutions using V1 and V2
def v1approximate(x):
    return 1 + 0*x + 1.5*x**2 + 0.3333333333333333*x**3 + 0.20833333333333337*x**4 + \
           0.03333333333333332*x**5 + 0.009722222222222219*x**6 + 0.0011904761904761886*x**7 + \
           0.00022321428571428557*x**8

def v2approximate(x):
    return 1*x**0 + 1.0*x**1 + 1.5*x**2 + 0.16666666666666666*x**3 - 0.125*x**4 + \
           0.008333333333333331*x**5 + 0.00972222222222222*x**6 + 0.0001984126984126982*x**7 + \
           2.4801587301587274e-05*x**8 + 2.755731922398586e-06*x**9

# Initial values for V2 and V3
V2_values = [1]  # V2(0) = 1
V3_values = [0, 1, 0, -1/6, 0, 1/120]  # V3(0), V3(1), ..., V3(5)

# Calculate V2(k) for k = 0 to 9
for k in range(9):
    V2_next = V2(k, V2_values, V3_values)
    V2_values.append(V2_next)

# Initial values for V1
V1_values = [1]  # V1(0) = 1

# Calculate V1(k) for k = 0 to 8
for k in range(8):
    V1_next = V1(k, V1_values, V2_values, V3_values)
    V1_values.append(V1_next)

# Define x values
x_values = np.arange(0.1, 1.1, 0.1)

# Calculate exact and approximate values
v1_exact_values = [dtm_exact_solution1(x) for x in x_values]
v1_approx_values = [v1approximate(x) for x in x_values]
v2_exact_values = [dtm_exact_solution2(x) for x in x_values]
v2_approx_values = [v2approximate(x) for x in x_values]

# Calculate absolute errors
v1_errors = [abs(exact - approx) for exact, approx in zip(v1_exact_values, v1_approx_values)]
v2_errors = [abs(exact - approx) for exact, approx in zip(v2_exact_values, v2_approx_values)]

# Print values
print("V1 values:")
for i, value in enumerate(V1_values):
    print(f"V1({i}) = {value:.10f}")

print("\nV2 values:")
for i, value in enumerate(V2_values):
    print(f"V2({i}) = {value:.10f}")

print("\nV3 values:")
for i, value in enumerate(V3_values):
    print(f"V3({i}) = {value:.10f}")

# Create the figure and axis
fig, axs = plt.subplots(2, 1, figsize=(12, 10))

# Create the table for v1
table_v1 = axs[0].table(cellText=[
    [f"{x:.1f}", f"{exact:.10f}", f"{approx:.10f}", f"{error:.10f}"]
    for x, exact, approx, error in zip(x_values, v1_exact_values, v1_approx_values, v1_errors)
], colLabels=["x", "v1_exact", "v1_approx", "Absolute Error"], cellLoc='center', loc='center')

# Style the table for v1
table_v1.auto_set_font_size(False)
table_v1.set_fontsize(10)
table_v1.scale(1.2, 1.2)
axs[0].axis('off')
axs[0].set_title("v1 Exact vs Approximate Values and Absolute Error")

# Create the table for v2
table_v2 = axs[1].table(cellText=[
    [f"{x:.1f}", f"{exact:.10f}", f"{approx:.10f}", f"{error:.10f}"]
    for x, exact, approx, error in zip(x_values, v2_exact_values, v2_approx_values, v2_errors)
], colLabels=["x", "v2_exact", "v2_approx", "Absolute Error"], cellLoc='center', loc='center')

# Style the table for v2
table_v2.auto_set_font_size(False)
table_v2.set_fontsize(10)
table_v2.scale(1.2, 1.2)
axs[1].axis('off')
axs[1].set_title("v2 Exact vs Approximate Values and Absolute Error")

# Define the exact and approximate solution functions
def v1exact(x):
    return np.exp(-x) + x * np.exp(x)

def v2exact(x):
    return np.exp(x) + x * np.sin(x)

# Define the polynomial approximations for v1 and v2
def v1approx_polynomial(x):
    return 1 + 0 * x + 1.5 * x**2 + 0.3333333333333333 * x**3 + \
           0.20833333333333337 * x**4 + 0.03333333333333332 * x**5 + \
           0.009722222222222219 * x**6 + 0.0011904761904761886 * x**7 + \
           0.00022321428571428557 * x**8

def v2approx_polynomial(x):
    return 1 + 1.0 * x + 1.5 * x**2 + 0.16666666666666666 * x**3 + \
           -0.125 * x**4 + 0.008333333333333331 * x**5 + \
           0.00972222222222222 * x**6 + 0.0001984126984126982 * x**7 + \
           2.4801587301587274e-05 * x**8 + 2.755731922398586e-06 * x**9

# x values
x_values = np.arange(0.1, 1.1, 0.1)

# Exact values
v1_exact_values = [v1exact(x) for x in x_values]
v2_exact_values = [v2exact(x) for x in x_values]

# Approximate values
v1_approx_values = [v1approx_polynomial(x) for x in x_values]
v2_approx_values = [v2approx_polynomial(x) for x in x_values]

# Absolute errors
v1_absolute_errors = [abs(v1_exact - v1_approx) for v1_exact, v1_approx in zip(v1_exact_values, v1_approx_values)]
v2_absolute_errors = [abs(v2_exact - v2_approx) for v2_exact, v2_approx in zip(v2_exact_values, v2_approx_values)]

# Plot v1 exact vs. approximate
plt.figure(figsize=(12, 6))

plt.subplot(2, 2, 1)
plt.plot(x_values, v1_exact_values, label='v1 Exact', marker='o')
plt.plot(x_values, v1_approx_values, label='v1 Approximate', linestyle='--', marker='x')
plt.title('v1 Exact vs. Approximate')
plt.xlabel('x')
plt.ylabel('v1')
plt.legend()
plt.grid(True)

# Plot absolute error for v1
plt.subplot(2, 2, 2)
plt.plot(x_values, v1_absolute_errors, label='v1 Absolute Error', color='red', marker='o')
plt.title('v1 Absolute Error')
plt.xlabel('x')
plt.ylabel('Absolute Error')
plt.legend()
plt.grid(True)

# Plot v2 exact vs. approximate
plt.subplot(2, 2, 3)
plt.plot(x_values, v2_exact_values, label='v2 Exact', marker='o')
plt.plot(x_values, v2_approx_values, label='v2 Approximate', linestyle='--', marker='x')
plt.title('v2 Exact vs. Approximate')
plt.xlabel('x')
plt.ylabel('v2')
plt.legend()
plt.grid(True)

# Plot absolute error for v2
plt.subplot(2, 2, 4)
plt.plot(x_values, v2_absolute_errors, label='v2 Absolute Error', color='red', marker='o')
plt.title('v2 Absolute Error')
plt.xlabel('x')
plt.ylabel('Absolute Error')
plt.legend()
plt.grid(True)


plt.tight_layout()

plt.show()
