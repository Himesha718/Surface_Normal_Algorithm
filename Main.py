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
