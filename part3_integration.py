import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs('figures', exist_ok=True)

def f(x):
    return np.exp(x**2)

def simpson_rule(f, a, b, n=1000):
    if n % 2 == 1:
        n += 1
    
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = f(x)
    
    integral = y[0] + y[-1]
    integral += 4.0 * np.sum(y[1:-1:2])
    integral += 2.0 * np.sum(y[2:-2:2])
    
    return (h / 3.0) * integral

def trapezoidal_rule(f, a, b, n=1000):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = f(x)
    
    integral = y[0] + y[-1]
    integral += 2.0 * np.sum(y[1:-1])
    
    return (h / 2.0) * integral

def legendre_polynomial(n, x):
    if n == 0:
        return 1.0
    elif n == 1:
        return x
    else:
        P_prev = 1.0
        P_curr = x
        for i in range(1, n):
            P_next = ((2*i + 1) * x * P_curr - i * P_prev) / (i + 1)
            P_prev = P_curr
            P_curr = P_next
        return P_curr

def legendre_polynomial_derivative(n, x):
    if n == 0:
        return 0.0
    elif n == 1:
        return 1.0
    else:
        P_n = legendre_polynomial(n, x)
        P_n_minus_1 = legendre_polynomial(n-1, x)
        return n * (x * P_n - P_n_minus_1) / (x**2 - 1)

def legendre_roots(n, tol=1e-12, max_iter=100):
    roots = []
    
    for i in range(1, n+1):
        x0 = np.cos(np.pi * (i - 0.25) / (n + 0.5))
        
        for _ in range(max_iter):
            P = legendre_polynomial(n, x0)
            dP = legendre_polynomial_derivative(n, x0)
            
            if abs(dP) < 1e-15:
                break
                
            x_new = x0 - P / dP
            
            if abs(x_new - x0) < tol:
                break
                
            x0 = x_new
        
        roots.append(x0)
    
    return np.array(roots)

def gauss_legendre_weights(n):
    roots = legendre_roots(n)
    weights = np.zeros(n)
    
    for i in range(n):
        x = roots[i]
        P_n = legendre_polynomial(n, x)
        P_n_minus_1 = legendre_polynomial(n-1, x)
        weights[i] = 2.0 / ((1 - x**2) * (P_n_minus_1)**2)
    
    return roots, weights

def gaussian_quadrature(f, a, b, n=10):
    x, w = gauss_legendre_weights(n)
    
    t = 0.5 * (x + 1) * (b - a) + a
    weights = 0.5 * (b - a) * w
    
    return np.sum(weights * f(t))

def adaptive_simpson(f, a, b, tol=1e-6, max_depth=15):
    def simpson(f, a, b):
        return (b - a) / 6.0 * (f(a) + 4.0 * f((a + b) / 2.0) + f(b))
    
    def recursive_simpson(f, a, b, S, tol, depth):
        c = (a + b) / 2.0
        S_left = simpson(f, a, c)
        S_right = simpson(f, c, b)
        
        if depth <= 0 or abs(S_left + S_right - S) <= 15.0 * tol:
            return S_left + S_right + (S_left + S_right - S) / 15.0
        
        return (recursive_simpson(f, a, c, S_left, tol/2.0, depth-1) +
                recursive_simpson(f, c, b, S_right, tol/2.0, depth-1))
    
    S = simpson(f, a, b)
    return recursive_simpson(f, a, b, S, tol, max_depth)

a, b = 0, 1
n_intervals = 1000
n_gauss = 10

simpson_result = simpson_rule(f, a, b, n_intervals)

trapezoidal_result = trapezoidal_rule(f, a, b, n_intervals)

gaussian_result = gaussian_quadrature(f, a, b, n_gauss)

reference_result = adaptive_simpson(f, a, b, tol=1e-10)

print("NUMERICAL INTEGRATION RESULTS:")
print(f"Simpson's Rule (n={n_intervals}):       {simpson_result:.10f}")
print(f"Trapezoidal Rule (n={n_intervals}):     {trapezoidal_result:.10f}")
print(f"Gaussian Quadrature (n={n_gauss}):      {gaussian_result:.10f}")
print(f"Adaptive Simpson (reference):           {reference_result:.10f}")

print("ERROR ANALYSIS:")
print(f"Simpson Error:      {abs(reference_result - simpson_result):.2e}")
print(f"Trapezoidal Error:  {abs(reference_result - trapezoidal_result):.2e}")
print(f"Gaussian Error:     {abs(reference_result - gaussian_result):.2e}")

print("COMPARISON OF METHODS:")
print("Method          , Result        , Error")
print(f"Simpson         , {simpson_result:.10f} , {abs(reference_result - simpson_result):.2e}")
print(f"Trapezoidal     , {trapezoidal_result:.10f} , {abs(reference_result - trapezoidal_result):.2e}")
print(f"Gaussian        , {gaussian_result:.10f} , {abs(reference_result - gaussian_result):.2e}")
print(f"Adaptive Simpson, {reference_result:.10f} , (reference)")

with open('integration_results.txt', 'w') as file:
    file.write("NUMERICAL INTEGRATION RESULTS:\n")
    file.write(f"Simpson's Rule (n={n_intervals}):       {simpson_result:.10f}\n")
    file.write(f"Trapezoidal Rule (n={n_intervals}):     {trapezoidal_result:.10f}\n")
    file.write(f"Gaussian Quadrature (n={n_gauss}):      {gaussian_result:.10f}\n")
    file.write(f"Adaptive Simpson (reference):           {reference_result:.10f}\n")
    file.write("ERROR ANALYSIS:\n")
    file.write(f"Simpson Error:      {abs(reference_result - simpson_result):.2e}\n")
    file.write(f"Trapezoidal Error:  {abs(reference_result - trapezoidal_result):.2e}\n")
    file.write(f"Gaussian Error:     {abs(reference_result - gaussian_result):.2e}\n")
    file.write("COMPARISON OF METHODS:\n")
    file.write(f"Simpson:         {simpson_result:.10f} (error: {abs(reference_result - simpson_result):.2e})\n")
    file.write(f"Trapezoidal:     {trapezoidal_result:.10f} (error: {abs(reference_result - trapezoidal_result):.2e})\n")
    file.write(f"Gaussian:        {gaussian_result:.10f} (error: {abs(reference_result - gaussian_result):.2e})\n")
    file.write(f"Adaptive Simpson: {reference_result:.10f} (reference)\n")

x_plot = np.linspace(0, 1, 100)
y_plot = f(x_plot)

plt.figure(figsize=(10, 6))
plt.plot(x_plot, y_plot, 'b-', linewidth=2, label='f(x) = e^(x^2)')
plt.fill_between(x_plot, y_plot, alpha=0.3, label='Area under curve')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Function f(x) = e^(x^2) on [0,1]')
plt.legend()
plt.grid(True)
plt.savefig('figures/integration_function.png', dpi=300, bbox_inches='tight')
plt.show()


print("CONVERGENCE ANALYSIS:")

n_values = [10, 100, 1000, 10000]
print("n     , Simpson        , Trapezoidal   , Gaussian")
for n in n_values:
    s = simpson_rule(f, a, b, n)
    t = trapezoidal_rule(f, a, b, n)
    g = gaussian_quadrature(f, a, b, min(n, 10))
    print(f"{n:<5} , {s:.10f} , {t:.10f} , {g:.10f}")

print("\nResults saved to 'integration_results.txt'")