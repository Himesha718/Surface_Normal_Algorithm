import numpy as np
import math

# Function 1 - Calculating the direction that the laser is pointing

def get_laser_direction(sensor_angle, sensor_tilt):  
    # Need angle in radians
    
   angle_rad = math.radians(sensor_angle)      # Sensor angle is the angle when viwed from above (flat along the xy plane)
   tilt_rad = math.radians(sensor_tilt)      # sensor tilt si the angle dorm the drill axis (Z)

# In context, Sensor 1 = 0 degress, Sensor 2 = 120 degrees, Sensor 3 = 240 degrees

# Deriving the unit vector for the laser beam

   x_direction = -math.sin(tilt_rad)*math.cos(angle_rad)
   y_direction = -math.sin(tilt_rad) * math.sin(angle_rad)
   z_direction = math.cos(tilt_rad)

# Putting it into one vector (unit vector):

   direction = np.array([x_direction,y_direction,z_direction])
   return direction

# Function 2 - Calculating where the laser hits the workpiece

def get_surface_point(sensor_position, distance, laser_direction):
   
   # Using the equaiton P = E + d*u, where u is the unit vector and E the sensor position
   surface_point = sensor_position + distance*laser_direction
   return surface_point

#Function 3 - Calculating the workpiece surface normal measurement

def get_surface_normal(P1, P2, P3):

   # making 2 vectors that lie along the workpiece surface plane
   vector_1 = P2-P1
   vector_2 = P3-P1

   normal = np.cross(vector_1, vector_2)     # Cross product gives the surface normal

   # Finding the length of the normal vector

   normal_length = np.linalg.norm(normal)

   # First error message oppertunity

   if normal_length == 0:
      print("ERROR: Surface normal can't be calculated.")
      return None

   # Making the normal into unit vector

   normal = normal/normal_length

   # Cross product produces the normal vector, but it can point in + or - Z direction depending on order of points in the cross product
   # Going for +Z direction (same direction as drill)

   if normal[2] < 0:
      normal = -normal

      return normal

# Function 4 - Calculating the drill misalignment

   def get_drill_misalignment(surface_normal):
      
       # note to self. Drill direction is x=0, y=0, z=1
       drill_direction = np.array([0.0,0.0,1.0])

       # Dot product here should give the angle between the drill axis and the surface normal

       dot_product = np.dot(surface_normal,drill_direction)
       
       # Prevent any rounding errors:
       dot_product = np.clip(dot_product, -1.0, 1.0)

       #calculating the angle of misalignment
       angle_rad = math.acos(dot_product)    # Rads first :)
       angle_deg = math.degrees(angle_rad)

       ######   Working out tilt direction
       x_normal = surface_normal[0]
       y_normal = surface_normal[1]

       # using atan2 to show direction around the drill axis by looing at x and y

       tilt_direction = math.degrees(math.atan2(y_normal,x_normal))

       if tilt_direction < 0:

          tilt_direction = tilt_direction + 360   # Converts any negative angles to positive

    ## Deriving axis the drill should rotate around (correction axis)
       correction_axis = np.cross(drill_direction,surface_normal)
       correction_length = np.linalg.norm(correction_axis)

       #for the case when the drill is not misaligned:
       if correction_length != 0:

        correction_axis = (correction_axis/correction_length)

       else:

        correction_axis = np.array([0.0,0.0,0.0])


       return angle_deg, tilt_direction, correction_axis
   
   
   


    



