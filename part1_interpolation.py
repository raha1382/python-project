import numpy as np
import matplotlib.pyplot as plt

x_points = np.array([1, 2, 3, 4, 5, 6])
y_points = np.array([1, 3, 5, 8, 5, 2])

def lagrange_interpolation(x_points, y_points, x):
    n = len(x_points)
    result = 0.0
    
    for i in range(n):
        term = y_points[i]
        for j in range(n):
            if i != j:
                term = term * (x - x_points[j]) / (x_points[i] - x_points[j])
        result += term
    
    return result

def lagrange_polynomial_coefficients(x_points, y_points):
    n = len(x_points)
    coeffs = np.zeros(n)
    
    for i in range(n):
        poly = np.array([y_points[i]])
        
        for j in range(n):
            if i != j:
                new_poly = np.zeros(len(poly) + 1)
                for k in range(len(poly)):
                    new_poly[k] += poly[k] * (-x_points[j])
                    new_poly[k+1] += poly[k]
                poly = new_poly
        
        denominator = 1.0
        for j in range(n):
            if i != j:
                denominator *= (x_points[i] - x_points[j])
        
        poly = poly / denominator
        coeffs += poly
    
    return coeffs[::-1]

def cubic_spline_interpolation(x_points, y_points, x):
    n = len(x_points)
    
    h = np.zeros(n-1)
    for i in range(n-1):
        h[i] = x_points[i+1] - x_points[i]
    
    alpha = np.zeros(n)
    for i in range(1, n-1):
        alpha[i] = (3.0 / h[i]) * (y_points[i+1] - y_points[i]) - (3.0 / h[i-1]) * (y_points[i] - y_points[i-1])
    
    l = np.zeros(n)
    mu = np.zeros(n)
    z = np.zeros(n)
    c = np.zeros(n)
    
    l[0] = 1.0
    mu[0] = 0.0
    z[0] = 0.0
    
    for i in range(1, n-1):
        l[i] = 2.0 * (x_points[i+1] - x_points[i-1]) - h[i-1] * mu[i-1]
        mu[i] = h[i] / l[i]
        z[i] = (alpha[i] - h[i-1] * z[i-1]) / l[i]
    
    l[n-1] = 1.0
    z[n-1] = 0.0
    c[n-1] = 0.0
    
    for i in range(n-2, -1, -1):
        c[i] = z[i] - mu[i] * c[i+1]
    
    b = np.zeros(n-1)
    d = np.zeros(n-1)
    for i in range(n-1):
        b[i] = (y_points[i+1] - y_points[i]) / h[i] - h[i] * (c[i+1] + 2.0 * c[i]) / 3.0
        d[i] = (c[i+1] - c[i]) / (3.0 * h[i])
    
    for i in range(n-1):
        if x_points[i] <= x <= x_points[i+1]:
            dx = x - x_points[i]
            return y_points[i] + b[i] * dx + c[i] * dx**2 + d[i] * dx**3
    
    if x < x_points[0]:
        return y_points[0]
    else:
        return y_points[-1]

def get_spline_coefficients(x_points, y_points):
    n = len(x_points)
    
    h = np.zeros(n-1)
    for i in range(n-1):
        h[i] = x_points[i+1] - x_points[i]
    
    alpha = np.zeros(n)
    for i in range(1, n-1):
        alpha[i] = (3.0 / h[i]) * (y_points[i+1] - y_points[i]) - (3.0 / h[i-1]) * (y_points[i] - y_points[i-1])
    
    l = np.zeros(n)
    mu = np.zeros(n)
    z = np.zeros(n)
    c = np.zeros(n)
    
    l[0] = 1.0
    mu[0] = 0.0
    z[0] = 0.0
    
    for i in range(1, n-1):
        l[i] = 2.0 * (x_points[i+1] - x_points[i-1]) - h[i-1] * mu[i-1]
        mu[i] = h[i] / l[i]
        z[i] = (alpha[i] - h[i-1] * z[i-1]) / l[i]
    
    l[n-1] = 1.0
    z[n-1] = 0.0
    c[n-1] = 0.0
    
    for i in range(n-2, -1, -1):
        c[i] = z[i] - mu[i] * c[i+1]
    
    b = np.zeros(n-1)
    d = np.zeros(n-1)
    for i in range(n-1):
        b[i] = (y_points[i+1] - y_points[i]) / h[i] - h[i] * (c[i+1] + 2.0 * c[i]) / 3.0
        d[i] = (c[i+1] - c[i]) / (3.0 * h[i])
    
    coefficients = []
    for i in range(n-1):
        coefficients.append({
            'a': y_points[i],
            'b': b[i],
            'c': c[i],
            'd': d[i],
            'interval': [x_points[i], x_points[i+1]]
        })
    
    return coefficients

x_smooth = np.linspace(1, 6, 100)

y_lagrange = [lagrange_interpolation(x_points, y_points, x) for x in x_smooth]

y_spline = [cubic_spline_interpolation(x_points, y_points, x) for x in x_smooth]

lagrange_coeffs = lagrange_polynomial_coefficients(x_points, y_points)
print("LAGRANGE INTERPOLATION:")
print("Polynomial coefficients (from highest degree to lowest):")
for i, coeff in enumerate(lagrange_coeffs):
    degree = len(lagrange_coeffs) - i - 1
    print(f"  x^{degree}: {coeff:.6f}")

print("\nPolynomial:")
poly_str = ""
for i, coeff in enumerate(lagrange_coeffs):
    degree = len(lagrange_coeffs) - i - 1
    if coeff != 0:
        if poly_str:
            if coeff > 0:
                poly_str += " + "
            else:
                poly_str += " - "
                coeff = -coeff
        if degree == 0:
            poly_str += f"{coeff:.4f}"
        elif degree == 1:
            poly_str += f"{coeff:.4f}x"
        else:
            poly_str += f"{coeff:.4f}x^{degree}"
print(f"P(x) = {poly_str}")

print("CUBIC SPLINE INTERPOLATION:")
spline_coeffs = get_spline_coefficients(x_points, y_points)
print("Spline coefficients for each interval (S_i(x) = a + b*(x-x_i) + c*(x-x_i)^2 + d*(x-x_i)^3):")
for i, coeff in enumerate(spline_coeffs):
    print(f"\nInterval [{coeff['interval'][0]}, {coeff['interval'][1]}]:")
    print(f"  a = {coeff['a']:.6f}")
    print(f"  b = {coeff['b']:.6f}")
    print(f"  c = {coeff['c']:.6f}")
    print(f"  d = {coeff['d']:.6f}")

plt.figure(figsize=(12, 6))
plt.plot(x_points, y_points, 'ro', label='Data Points', markersize=8)
plt.plot(x_smooth, y_lagrange, 'b-', label='Lagrange Interpolation', linewidth=2)
plt.plot(x_smooth, y_spline, 'g--', label='Cubic Spline Interpolation', linewidth=2)
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Interpolation of Given Data Points')
plt.legend()
plt.grid(True)
plt.savefig('figures/interpolation_plot.png', dpi=300, bbox_inches='tight')
plt.show()