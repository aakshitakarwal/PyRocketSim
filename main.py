import numpy as np
import matplotlib.pyplot as plt

g = 9.81

v0 = float(input("Enter launch velocity in m/s: "))

angles = [30, 45, 75]

for angle in angles:
    angle_rad = np.radians(angle)

    flight_time = (2 * v0 * np.sin(angle_rad)) / g
    max_altitude = (v0**2 * np.sin(angle_rad)**2) / (2 * g)
    range_distance = (v0**2 * np.sin(2 * angle_rad)) / g

    t = np.linspace(0, flight_time, 500)

    x = v0 * np.cos(angle_rad) * t
    y = v0 * np.sin(angle_rad) * t - 0.5 * g * t**2

    print(angle, "degrees")
    print("Flight Time:", round(flight_time, 2), "s")
    print("Max Altitude:", round(max_altitude, 2), "m")
    print("Range:", round(range_distance, 2), "m")
    print("-------------------")

    plt.plot(x, y, label=str(angle) + "°")

plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Trajectory Comparison")
plt.legend()
plt.grid()
plt.show()
plt.grid()
plt.show()