# 2018_04_03_20_51_15

import sys
import math

# Inputs:
# - line_t
# - line_a
# - line_b

line_t = float(sys.argv[1])
line_a = float(sys.argv[2])
line_b = float(sys.argv[3])

point_n_x = line_a*line_t/(math.sqrt(line_a**2+line_b**2+line_t**2-2*line_t*line_b))
point_n_y = (line_b-line_t)*line_t/math.sqrt(line_a**2+line_b**2+line_t**2-2*line_t*line_b)

rotation = math.asin((point_n_y**2+line_t**2-point_n_x**2)/(2*point_n_y*line_t))*180/math.pi

translation = 0.25/math.sin(math.radians(90-rotation))-0.25

sys.stdout.write("%s %s" % (rotation, translation))
