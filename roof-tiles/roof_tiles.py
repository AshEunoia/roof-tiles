# 2018_04_02_22_09_36

import math
import os
import sys
import numpy

# ==========
# Inputs:
# ==========
#
# - angle_def:
# The angle of the change in pitch of the roof where no change would be
# 180°.
# TODO What about angles greater than 180°? …
#
# - angle_theta:
# The angle of the lower tile.
#
# - line_de
# The distance horizontally from the upper tile rung, g, to the pitch pivot, e.
#
# - line_ef:
# The distance horizontally from the pitch pivot, e, to the lower tile rung, h.
#
# Note:
# Where there would be no change in pitch, lines de and ef just need to add
# up to the distance from g to h, but they both must be above 0.
#
# - line_kh:
# The thickness of the tile not including the notch.
#
# - side_a
# The thickness of the notch.
#
# - side_b
# The length of the tile minus the length of the notch.
#
# ==========
# Example:
# ==========
# For a tile with no pitch:
# python roof_tiles.py 180 14.036243467926479 0.5 0.75 0.25 0.5 1.5
#
# ==========
# Outputs:
# ==========
# Rotation in degrees and the vertical translation.


def roof_tiles(angle_def, angle_theta, line_de, line_ef, line_kh, side_a,
               side_b):

    angle_def = float(angle_def)
    angle_theta = float(angle_theta)

    side_a = float(side_a)
    side_b = float(side_b)

    # point_g_x = 0
    # point_g_y = 0

    # line_gd = line_hf = 1

    # point_d_x = 0
    point_d_y = -1  # point_e_y

    line_de = float(line_de)  # = point_e_x
    line_ef = float(line_ef)

    angle_fei = 180 - angle_def  # = angle_jhf
    angle_efi = 180 - angle_fei - 90  # = angle_hfj

    point_f_x = line_de + line_ef * math.sin(math.radians(angle_efi))
    point_f_y = point_d_y + line_ef * math.sin(math.radians(angle_fei))

    point_h_x = point_f_x - math.sin(math.radians(angle_fei))
    point_h_y = point_f_y + math.sin(math.radians(angle_efi))

    angle_phi = angle_theta + angle_fei
    angle_khl = 180 - angle_phi - 90
    # line_kh = line_kh

    point_k_x = point_h_x - line_kh * math.sin(math.radians(angle_phi))
    point_k_y = point_h_y + line_kh * math.sin(math.radians(angle_khl))

    point_m_x = point_k_x - (point_k_y / math.sin(math.radians(angle_phi))) * \
                math.sin(math.radians(angle_khl))  # = x_intercept.

    # sys.stdout.write('\n' + str(point_m_x) + ' ')

    if (point_m_x > 1.5) or (point_m_x < 0):
        sys.exit(
            "The x intercept is %s, which is not between 0 and 1.5, so this will "
            "not work." % (
                point_m_x))

    w = -(point_m_x / math.sin(math.radians(angle_khl)) * math.sin(
        math.radians(angle_phi)))  # = point_o_y = y_intercept

    u = math.tan(math.radians(angle_phi))  # = slope

    v = -1

    coef_1 = v ** 2
    coef_2 = -2 * (side_a * u + side_b * v) * v
    coef_3 = (side_a * u + side_b * v) ** 2 - w ** 2
    coef_4 = 2 * side_b * w ** 2
    coef_5 = -w ** 2 * (side_a ** 2 + side_b ** 2)

    roots = numpy.roots([coef_1, coef_2, coef_3, coef_4, coef_5])
    side_t = max(roots)

    if (side_t > 1.5) or (side_t < 0):
        # sys.ext(
        print("t = %s, which is not between 0 and 1.5, so this will not "
              "work." % (side_t))
        return False, False

    point_n_x = side_a * side_t / (
        math.sqrt(side_a ** 2 + side_b ** 2 + side_t ** 2 - 2 * side_t * side_b))
    point_n_y = (side_b - side_t) * side_t / math.sqrt(
        side_a ** 2 + side_b ** 2 + side_t ** 2 - 2 * side_t * side_b)

    # Angle of the tile.
    rotation = math.asin((point_n_y ** 2 + side_t ** 2 - point_n_x ** 2) / (
                2 * point_n_y * side_t)) * 180 / math.pi

    # Vertical translation of the tile.
    translation = 0.25 / math.sin(math.radians(90 - rotation)) - 0.25

    # sys.stdout.write('\n')
    # sys.stdout.write("Rotation: %s° Translation: %s" % (rotation, translation))
    # sys.stdout.write('\n')

    return rotation, translation

# DELETED Debug output:
# sys.stdout.write('\n')
# sys.stdout.write(str(angle_phi) + ' ')
# sys.stdout.write(str(angle_fei) + ' ')
# sys.stdout.write(str(side_t) + ' ')
# sys.stdout.write("t = %s" % (side_t))
# sys.stdout.write("u=%s, v=-1, w=%s, paste into Wolfram Alpha:\n\n%s*\\frac{0.25*t}{\sqrt{0.25^2+1.5^2+t^2-2*t*1.5}}-\\frac{(1.5-t)*t}{\sqrt{0.25^2+1.5^2+t^2-2*t*1.5}}%s=0" % (u, w, u, w))
# sys.stdout.write(str(side_t))
# sys.stdout.write('\n\n')


# If the file is run as a command.
if __name__ == "__main__":
    import sys

    # TODO
    # if "--" not in sys.argv:
    #     argv = []  # as if no args are passed
    # else:
    #     argv = sys.argv[sys.argv.index("--") + 1:]  # get all args after "--"

    roof_tiles(sys.argv[1],
               sys.argv[2],
               sys.argv[3],
               sys.argv[4],
               sys.argv[5],
               sys.argv[6],
               sys.argv[7])
