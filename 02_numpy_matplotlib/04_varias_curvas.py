import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-10, 11, 1)
y1 = x * x
y2 = -x * x
y3 = x

plt.plot(x, y1, "b", label="trajetória")
plt.plot(x, y2, "r", label="reflexo")
plt.plot(x, y3, "g", label="reta")

plt.title("parábola, reflexo e reta")
plt.xlabel("tempo")
plt.ylabel("posição")
plt.grid()
plt.legend()
plt.show()
