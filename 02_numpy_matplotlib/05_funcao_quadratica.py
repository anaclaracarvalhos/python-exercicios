import numpy as np
import matplotlib.pyplot as plt

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

x = np.arange(0, 10, 1)
y = a * x**2 + b * x + c
print(y)

plt.plot(x, y, "o-")
plt.title(f"y = {a}x² + {b}x + {c}")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.show()
