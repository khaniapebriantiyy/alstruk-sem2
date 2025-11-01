import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = sp.Symbol('x')
y = sp.sqrt(x)  
a, b = 0, 4     

# Metode cakram (diputar terhadap sumbu-x)
volume_disk = sp.pi * sp.integrate(y**2, (x, a, b))
print(f"Volume dengan metode cakram: {volume_disk:.2f} satuan^3")

# Visualisasi grafik fungsi
x_vals = np.linspace(a, b, 400)
y_vals = np.sqrt(x_vals)

fig = plt.figure(figsize=(12, 5))

# Grafik fungsi 2D
ax1 = fig.add_subplot(1, 2, 1)
ax1.plot(x_vals, y_vals, label=r'$y = \sqrt{x}$', color='blue')
ax1.fill_between(x_vals, y_vals, alpha=0.3)
ax1.set_title('Grafik Fungsi')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.legend()
ax1.grid(True)

# Visualisasi 3D (hasil benda putar)
theta = np.linspace(0, 2*np.pi, 100)
X, T = np.meshgrid(x_vals, theta)
Y = np.sqrt(X)
Z = Y * np.sin(T)
Y_ = Y * np.cos(T)

ax2 = fig.add_subplot(1, 2, 2, projection='3d')
ax2.plot_surface(X, Y_, Z, cmap='viridis', alpha=0.8)
ax2.set_title('Benda Hasil Putaran (3D)')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('z')

plt.tight_layout()
plt.show()
