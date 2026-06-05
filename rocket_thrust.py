import numpy as np
import matplotlib.pyplot as plt

g = 9.81
dt = 0.01
air_density = 1.225

dry_mass = float(input("Dry mass of rocket (kg): "))
fuel_mass = float(input("Fuel mass (kg): "))
thrust = float(input("Thrust (N): "))
burn_time = float(input("Burn time (s): "))
angle = float(input("Launch angle (degrees): "))
diameter = float(input("Rocket diameter (m): "))
Cd = float(input("Drag coefficient Cd (try 0.3-0.75): "))

area = np.pi * (diameter / 2) ** 2
fuel_burn_rate = fuel_mass / burn_time

angle_rad = np.radians(angle)

vx = 0
vy = 0
x = 0
y = 0
time = 0

x_list = []
y_list = []
mass_list = []
velocity_list = []

while y >= 0:
    if time <= burn_time:
        current_fuel = max(fuel_mass - fuel_burn_rate * time, 0)
        current_mass = dry_mass + current_fuel
        thrust_force = thrust
    else:
        current_mass = dry_mass
        thrust_force = 0

    speed = np.sqrt(vx**2 + vy**2)

    if speed > 0:
        drag_force = 0.5 * air_density * Cd * area * speed**2
        drag_x = -drag_force * (vx / speed) / current_mass
        drag_y = -drag_force * (vy / speed) / current_mass
    else:
        drag_x = 0
        drag_y = 0

    thrust_x = (thrust_force * np.cos(angle_rad)) / current_mass
    thrust_y = (thrust_force * np.sin(angle_rad)) / current_mass

    ax = thrust_x + drag_x
    ay = thrust_y + drag_y - g

    vx += ax * dt
    vy += ay * dt

    x += vx * dt
    y += vy * dt

    x_list.append(x)
    y_list.append(max(y, 0))
    mass_list.append(current_mass)
    velocity_list.append(speed)

    time += dt

max_altitude = max(y_list)
range_distance = x_list[-1]
flight_time = time
max_velocity = max(velocity_list)

print("\n----- FLIGHT REPORT -----")
print("Max Altitude:", round(max_altitude, 2), "m")
print("Range:", round(range_distance, 2), "m")
print("Flight Time:", round(flight_time, 2), "s")
print("Max Velocity:", round(max_velocity, 2), "m/s")
print("Final Mass:", round(dry_mass, 2), "kg")

plt.plot(x_list, y_list)
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Rocket Trajectory with Real Drag and Fuel Burn")
plt.grid(True)
plt.show()