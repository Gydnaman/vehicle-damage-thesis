import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 100)
y = np.maximum(0, x)

plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('ReLU Function')
plt.grid(True)
plt.show()