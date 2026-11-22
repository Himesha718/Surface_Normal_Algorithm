#Initial Plan of Action:

# 1. Talk to technitian for intial guidance

# 2. Establishing the Coordinate system before coding: Currently thinking of:    Very important to remember that the coordinate system is attached to the end effector so moves with it
# Origin (o) = centre of drilling axis
# +Z = Along drill axis towards the workpiece
# +X = From drill centre to Sensor 1
# +Y = right angle to X

# 3. How am i defining the positions of the sensors:
# Just use test positions for intial algorhtm testing
# Just replace these with CAD measurement or adjusted ones after calibration.

# 4. Going to use made up sensor distances initially for algorithm confirmation
# Am going to replace this later with the ILD1220 sensors distance data inputs

# 5. Work on the surface normal calculation algorthm - have figured out the math so just need to put this in code

# 6. Compare the drill axis to the normal to get th emisalignment angle , direction of tilt and the axis the drill needs to rotate around

# 7. Test this algorithm before Testing/calibration on test rig or pressure foot design

# 8. Additions after testing:
# live sensor input intergration - data logging
# calibration value outputs - need to decide rates here

import numpy as np

from Surface_Normal import(get_laser_direction,get_surface_point,get_surface_normal,get_drill_misalignment)

sensor_radius = 60.0     # Established with Pressure foot design & smae for all sensors  

sensor_tilt = 20.0         # degrees - established after testing/calibration on the best inclincation & same for all sensors


# Position of each sensor around the drill axis when viewed from top down:

sensor_1_angle = 0.0
sensor_2_angle = 120.0
sensor_3_angle = 240.0

# Using a starting sensor (sensor 1) which lies directly along +X - easier to work with the coordinate system using this as a starting point

E1 = np.array([sensor_radius,0.0,0.0])


# Sensor 2 is 120 degrees around the drill axis.

E2 = np.array([sensor_radius*np.cos(np.radians(sensor_2_angle)),sensor_radius*np.sin(np.radians(sensor_2_angle)),0.0])


# Sensor 3 is 240 degrees around the drill axis.

E3 = np.array([sensor_radius*np.cos(np.radians(sensor_3_angle)),sensor_radius*np.sin(np.radians(sensor_3_angle)),0.0])


# LASER DIRECTIONS:


u1 = get_laser_direction(sensor_1_angle,sensor_tilt)

u2 = get_laser_direction(sensor_2_angle,sensor_tilt)

u3 = get_laser_direction(sensor_3_angle,sensor_tilt)


# Temporary sensor distances
# Need to replace distances with data input from the ILD1220 Sensors through IF2004/USB
# For now using placeholder distances to test the algorithm:

d1 = 83.567705
d2 = 84.783822
d3 = 86.984366


# Calculating the 3 work piece points (P)

P1 = get_surface_point(E1,d1,u1)

P2 = get_surface_point(E2,d2,u2)

P3 = get_surface_point(E3,d3,u3)


# Displaying the point positions:

print("-----------------------------------")
print("Calculated Surface Points:")
print("-----------------------------------")
print("P1 =", P1)
print("P2 =", P2)
print("P3 =", P3)


# Surface Normal Calculation:

normal = get_surface_normal(P1,P2,P3)

if normal is not None:
    print()
    print("-----------------------------------")
    print("Surface normal:")
    print("-----------------------------------")

    print(normal)


    
    # Calculating the drill misalignment: 

    angle, tilt_direction, correction_axis = (get_drill_misalignment(normal))

    print()
    print("-----------------------------------")
    print("Drill Misalignment results:")
    print("-----------------------------------")


    print("Drill misalignment angle =",round(angle, 4),"degrees")
    print("Surface tilt direction =",round(tilt_direction, 4),"degrees from +X")

    print("Drill correction axis =",correction_axis)