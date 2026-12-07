# Task 5.5.5: Apply np.sin and np.cos to 100 evenly spaced angles from 0 to 2π. Verify that sin²(x) + cos²(x) ≈ 1 for all values. 

import numpy as np

angles = np.linspace(0, 2 * np.pi, 100)

sin_values = np.sin(angles)
cos_values = np.cos(angles)

result = sin_values**2 + cos_values**2

verification = np.allclose(result, 1.0)

print("Total Angles:", len(angles))

print("\nFirst 5 Sine Values:")
print(sin_values[:5])

print("\nFirst 5 Cosine Values:")
print(cos_values[:5])

print("\nFirst 5 Identity Results:")
print(result[:5])

print("\nVerification:", verification)
print("Maximum Absolute Error:", np.max(np.abs(result - 1)))