import numpy as np
import matplotlib.pyplot as plt

g = 9.81
dt = 0.01

v0 = float(input("Launch velocity (m/s): "))
angle = float(input("Launch angle (degrees): "))
k = float(input("Drag coefficient (try 0.001 to 0.05): "))

vx = v0 * np.cos(np.radians(angle))
vy = v0 * np.sin(np.radians(angle))

x = 0
y = 0

x_list = []
y_list = []

k = 0.01  # drag constant

while y >= 0:

    speed = np.sqrt(vx**2 + vy**2)

    ax = -k * speed * vx
    ay = -g - k * speed * vy

    vx += ax * dt
    vy += ay * dt

    x += vx * dt
    y += vy * dt

    x_list.append(x)
    y_list.append(y)

plt.plot(x_list, y_list)
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Trajectory with Drag")
plt.grid()
plt.show()