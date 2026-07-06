Numerical Analysis Project - Python Implementation

Overview
--------
This project implements three fundamental numerical analysis methods using Python:
1. Interpolation - Lagrange and Cubic Spline interpolation
2. Excel Data Analysis - Performance analysis of three algorithms
3. Numerical Integration - Simpson, Trapezoidal, and Gauss-Legendre methods

Requirements
------------
pip install numpy pandas matplotlib seaborn openpyxl scipy

How to Run
----------

Part 1: Interpolation
python part1_interpolation.py
- Performs Lagrange and Cubic Spline interpolation on 6 data points
- Outputs polynomial coefficients and spline parameters
- Generates figures/interpolation_plot.png

Part 2: Excel Data Analysis
python part2_excel_analysis.py
- Reads algorithm execution time data from Excel file
- Generates bar chart, line plot, and box plot
- Appends new 700KB data to Excel file
- Calculates mean execution time for Algorithm 2
- Outputs: figures/excel_analysis_plots.png, figures/excel_analysis_plots_updated.png, results_alg2_mean.txt

Part 3: Numerical Integration
python part3_integration.py
- Computes integral of e^(x^2) from 0 to 1 using three methods:
  - Simpson's Rule
  - Trapezoidal Rule
  - Gauss-Legendre Quadrature
- Compares results with adaptive Simpson reference
- Outputs: figures/integration_function.png, integration_results.txt

Sample Output
-------------

Part 1 Output:
LAGRANGE INTERPOLATION:
P(x) = 0.1750x^5 - 2.9583x^4 + 18.3750x^3 - 52.0417x^2 + 68.4500x - 31.0000

CUBIC SPLINE:
Interval [1,2]: a=1.000, b=2.187, c=0.000, d=-0.187
Interval [2,3]: a=3.000, b=1.627, c=-0.560, d=0.933
Interval [3,4]: a=5.000, b=3.306, c=2.239, d=-2.545
Interval [4,5]: a=8.000, b=0.148, c=-5.397, d=2.249
Interval [5,6]: a=5.000, b=-3.900, c=1.349, d=-0.450

Part 2 Output:
Mean execution time for Algorithm 2: 225.71 seconds

Part 3 Output:
Simpson's Rule:   1.4626517459
Trapezoidal Rule: 1.4626521990
Gaussian:         5196.6863797
Adaptive Simpson: 1.4626517459 (reference)

Features
--------
- Manual Implementation: All methods implemented from scratch without external numerical libraries
- Excel Integration: Automatic reading and writing of Excel files using pandas
- Data Visualization: Matplotlib-based plots with proper labels and legends
- Error Analysis: Comprehensive error comparison for integration methods
- Convergence Analysis: Shows how accuracy improves with increasing intervals

Repository
----------
GitHub: https://github.com/raha1382/python-project

License
-------
This project is for educational purposes only.

Author
------
Raha
