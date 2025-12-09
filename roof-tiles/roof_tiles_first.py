# 2018_11_17_17_07_15

import math
import sys

# ==========
# Inputs:
# ==========
# - line_a:
# # The horizontal line from the upper point of the top rafter and the bottom
# # rafter.
# #
# # - line_b:
# # The vertical line from the top of the top rafter to the top of the bottom
# # rafter.
# #
# # - tile_notch_hegiht:
# # Height of the tile notch.
#
# ==========
# Example:
# ==========
# python roof_tiles_first.py 1 0.25 0.25
#
# ==========
# Outputs:
# ==========
# Rotation in degrees and the vertical translation.


def roof_tiles_first(line_a, line_b, tile_notch_height):

    line_a = float(line_a)
    line_b = float(line_b)
    tile_notch_height = float(tile_notch_height)

    line_c = math.sqrt(line_a ** 2 + line_b ** 2)

    # Angle of the tile.
    rotation = math.degrees(math.asin((math.sin(math.radians(90)) / line_c)
                                           * line_b))

    # Vertical translation of the tile.
    translation = (tile_notch_height / math.sin(math.radians(
        90 - rotation)) * math.sin(math.radians(90)) - tile_notch_height)

    # sys.stdout.write('\n')
    # sys.stdout.write("Rotation: %s° Translation: %s" % (rotation,
    #                                                     translation))
    # sys.stdout.write('\n')

    return rotation, translation


# If the file is run as a command.
if __name__ == "__main__":
    import sys

    # TODO
    # if "--" not in sys.argv:
    #     argv = []  # as if no args are passed
    # else:
    #     argv = sys.argv[sys.argv.index("--") + 1:]  # get all args after "--"

    roof_tiles_first(sys.argv[1],
                     sys.argv[2],
                     sys.argv[3])
