import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Create data
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

# Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, cmap='viridis')
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 1. Create grid points
x = np.arange(-3, 3, 0.1)
y = np.arange(-3, 3, 0.1)
X, Y = np.meshgrid(x, y)

# 2. Define surface function
Z = X**2 + Y**2  # Paraboloid

# 3. Create figure and 3D axes
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

# 4. Plot surface
surf = ax.plot_surface(X, Y, Z, cmap='coolwarm')

# 5. Add labels
ax.set_xlabel('X Label')
ax.set_ylabel('Y Label')
ax.set_zlabel('Z Label')
ax.set_title('3D Surface Plot')

# 6. Add color bar
plt.colorbar(surf)

plt.show()

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Create grid
x = np.linspace(-3, 3, 40)
y = np.linspace(-3, 3, 40)
X, Y = np.meshgrid(x, y)

# Example 1: Sine wave
Z1 = np.sin(X) * np.cos(Y)

# Example 2: Gaussian peak
Z2 = np.exp(-(X**2 + Y**2))

# Example 3: Saddle shape
Z3 = X**2 - Y**2

# Plot all three
fig = plt.figure(figsize=(15, 4))

# Sine wave
ax1 = fig.add_subplot(131, projection='3d')
ax1.plot_surface(X, Y, Z1, cmap='plasma')
ax1.set_title('sin(X)cos(Y)')

# Gaussian
ax2 = fig.add_subplot(132, projection='3d')
ax2.plot_surface(X, Y, Z2, cmap='viridis')
ax2.set_title('Gaussian Peak')

# Saddle
ax3 = fig.add_subplot(133, projection='3d')
ax3.plot_surface(X, Y, Z3, cmap='coolwarm')
ax3.set_title('Saddle (X² - Y²)')

plt.tight_layout()
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Create data
x = np.linspace(-2, 2, 50)
y = np.linspace(-2, 2, 50)
X, Y = np.meshgrid(x, y)
Z = np.sin(3*X) * np.cos(3*Y)

# Create plot with customizations
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Surface with custom styling
surf = ax.plot_surface(X, Y, Z, 
                       cmap='RdYlBu_r',
                       edgecolor='none',
                       alpha=0.9)

# Set viewing angle
ax.view_init(elev=30, azim=45)

# Add labels with padding
ax.set_xlabel('X', labelpad=10)
ax.set_ylabel('Y', labelpad=10)
ax.set_zlabel('Z', labelpad=10)
ax.set_title('Customized 3D Surface', pad=20)

# Color bar
cbar = plt.colorbar(surf, shrink=0.6, pad=0.1)
cbar.set_label('Value')

plt.show()

# Essential imports
from mpl_toolkits.mplot3d import Axes3D

# Basic syntax
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, cmap='colormap_name')

# Common parameters
ax.plot_surface(X, Y, Z,
    cmap='viridis',      # Color scheme
    alpha=0.8,           # Transparency
    edgecolor='none',    # Remove grid lines
    linewidth=0)         # Line thickness

# Problem: Surface looks blocky
# Solution: Increase resolution
x = np.linspace(-3, 3, 100)  # More points = smoother surface
y = np.linspace(-3, 3, 100)

# Problem: Too slow
# Solution: Reduce resolution or use stride
ax.plot_surface(X, Y, Z, rstride=2, cstride=2)  # Plot every 2nd point

# Problem: Can't see surface details
# Solution: Adjust viewing angle
ax.view_init(elev=20, azim=60)  # elevation, azimuth