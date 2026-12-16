import matplotlib.pyplot as plt

categories = ["A", "B", "C", "D"]
values = [4, 7, 1, 8]

plt.bar(categories, values)
plt.savefig("bar.png")
plt.close()
