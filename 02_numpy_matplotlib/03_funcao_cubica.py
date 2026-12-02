import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 2, 71)
y = x**3 - 3 * x**2 + 100

plt.plot(x, y)
plt.title(r"$y = x^3 - 3x^2 + 100$")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.show()
