import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y)
plt.title("Sine Wave")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.savefig("line_custom.png")
plt.close()

categories = ["A", "B", "C", "D"]
values = [4, 7, 1, 8]

plt.bar(categories, values)
plt.title("Category Values")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.savefig("bar_custom.png")
plt.close()

plt.scatter(x, np.cos(x))
plt.title("Cosine Points")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.savefig("scatter_custom.png")
plt.close()
