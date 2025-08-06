"""
Lab14_wrosecohen_q1.py
Willa Rose-Cohen
This program plots the sine function from 0° to 360°, using two lists for x and y values
08-06-2025
"""

import math
import matplotlib.pyplot as plt

# Create x and y lists
x_vals = list(range(0, 361))  # Degrees from 0 to 360
y_vals = [math.sin(math.radians(deg)) for deg in x_vals]

# Plot
plt.plot(x_vals, y_vals, label='y = sin(x)', color='blue', linewidth=2)
plt.title('Sine Wave (Degrees)')
plt.xlabel('Degrees')
plt.ylabel('sin(x)')
plt.grid(True)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.legend()
plt.show()
