# 2018_11_18_08_38_10

import bpy
import math
from roof_tiles.roof_tiles import roof_tiles
from roof_tiles.roof_tiles_first import roof_tiles_first

# This script lays the tiles up the x axis.
#
# When the script is run, the cursor should be at the point of rotation for
# the first tile row.

# ----------
# Configuration
# ----------

# ----------
# First rung descriptor variables.
# ----------
#
# The horizontal line from the upper point of the top rafter and the bottom
# rafter.
first_line_a = 1
# The vertical line from the top of the top rafter to the top of the bottom
# rafter.
first_line_b = 0.25

# ----------
# Tile descriptor variables.
# ----------
tile_top_thickness = 0.25
tile_notch_thickness = 0.25
tile_length_minus_notch_length = 1.5

# ----------
# Normal rung descriptor variables.
# ----------
#
# The distance horizontally from the upper tile rung, g, to the lower tile
# rung, h.
rung_separation = 1.25

# ----------
# Pitch rung descriptor variables.
# ----------
# The distance horizontally from the upper tile rung, g, to the pitch pivot, e.
line_de = 1.25
# The distance horizontally from the pitch pivot, e, to the lower tile rung, h.
line_ef = 0.5

# [Number of normals rungs, pitch change, ...]
#
# FIXME:
# There is a point where the difference in tile rotation tends to 0,
# at which point it should just have the same rotation as the previous tile,
# otherwise roof_tiles.py will bug out. The 9 below should be 13.
# If this is not fixed then cannot have an arbitrary number of pitches,
# only one.
tile_sequence = [4, 155.83, 9]

# ----------

data = bpy.data
scene = bpy.context.scene
obj = scene.objects.active
selected = bpy.context.selected_objects


# ----------
# Some functions.
# ----------


# Do some pythagoras and trigonometry to move the tile to the right
# position. Could use the 3D cursor for this, but changing context is a pain.
def rotate_around_cursor(obj, rotation, cursor_location):
    point_x = obj.location.x
    point_z = obj.location.z
    pivot_x = cursor_location.x
    pivot_z = cursor_location.z

    sin_rotation = math.sin(math.radians(rotation))
    cos_rotation = math.cos(math.radians(rotation))

    # Translate point back to origin.
    point_x -= pivot_x
    point_z -= pivot_z

    # Rotate the point.
    x_new = point_x * cos_rotation - point_z * sin_rotation
    z_new = point_x * sin_rotation + point_z * cos_rotation

    # Translate point back.
    obj.location.x = x_new + pivot_x
    obj.location.z = z_new + pivot_z

    # FIXME Why do I need to do this? Will it always work? …
    obj.location.z = -obj.location.z


def duplicate_linked_odd_even(number, odd_obj, even_obj):
    # If 'counter_2' is even.
    if number % 2 == 0:
        # Duplicate 'tile_row_2'.
        obj = even_obj.copy()
    else:
        # Duplicate 'tile_row_1'.
        obj = odd_obj.copy()
    obj = scene.objects.link(obj)
    obj.select = False
    scene.update()
    return obj.object


# ----------


# TODO Will this always work? …
tile_row_1 = obj
tile_row_2 = selected[0]

# Make sure both tile rows are in the same place for later.
tile_row_2.location = tile_row_1.location


def round_to_base(number, precision, base):
    return round(base * round(float(number) / base), precision)


# Round to the nearest grid increment.
scene.cursor_location.x = round_to_base(scene.cursor_location.x, 2, 0.25)
scene.cursor_location.y = round_to_base(scene.cursor_location.y, 2, 0.25)
scene.cursor_location.z = round_to_base(scene.cursor_location.z, 2, 0.25)

cursor_location = scene.cursor_location

abs_cursor_tile_difference_x = abs(tile_row_1.location.x - cursor_location.x)
rel_cursor_tile_difference_x = abs_cursor_tile_difference_x
if tile_row_1.location.x > cursor_location.x:
    rel_cursor_tile_difference_x = -rel_cursor_tile_difference_x

abs_cursor_tile_difference_z = abs(tile_row_1.location.z - cursor_location.z)
rel_cursor_tile_difference_z = abs_cursor_tile_difference_z
if tile_row_1.location.z > cursor_location.z:
    rel_cursor_tile_difference_z = -rel_cursor_tile_difference_z

# ----------
# Do the first rung.
# ----------

(rotation, translation) = roof_tiles_first(
    first_line_a, first_line_b, tile_notch_thickness
)

print("Rotation: " + str(rotation) + " Translation: " + str(translation))

# Duplicate 'tile_row_1'.
current_tile_row = tile_row_1.copy()
current_tile_row = scene.objects.link(current_tile_row)
current_tile_row.select = False
current_tile_row = current_tile_row.object
scene.update()
# Rotate the tile row.
current_tile_row.rotation_euler.y = math.radians(rotation)

previous_tile_x = current_tile_row.location.x

rotate_around_cursor(current_tile_row, rotation, cursor_location)

current_tile_row.location.z = current_tile_row.location.z - translation

# ----------

# ----------
# Do the rest of the rungs.
# ----------
counter = 1
counter_2 = 1
for rung_type_iter in tile_sequence:
    counter += 1
    print("This is the counter: " + str(counter))
    # If 'counter' is even.
    if counter % 2 == 0:
        for rung_iter in range(rung_type_iter):
            (rotation, translation) = roof_tiles(
                180,
                rotation,
                rung_separation / 2,
                rung_separation / 2,
                tile_top_thickness,
                tile_notch_thickness,
                tile_length_minus_notch_length,
            )
            print(
                "Rotation: "
                + str(rotation)
                + " Translation: "
                + str(translation)
            )

            if rotation is False:
                break

            # Make sure we are using the right tile row.
            counter_2 += 1

            current_tile_row = duplicate_linked_odd_even(
                counter_2, tile_row_1, tile_row_2
            )

            # Rotate the tile row.
            current_tile_row.rotation_euler.y = math.radians(rotation)

            current_tile_row.location.x = previous_tile_x + rung_separation
            previous_tile_x = current_tile_row.location.x
            cursor_location.x = cursor_location.x + rung_separation

            print(str(cursor_location.x) + " " + str(cursor_location.z))
            rotate_around_cursor(current_tile_row, rotation, cursor_location)

            current_tile_row.location.z = (
                current_tile_row.location.z - translation
            )

    # If the counter is odd.
    else:
        (rotation, translation) = roof_tiles(
            rung_type_iter,
            rotation,
            line_de,
            line_ef,
            tile_top_thickness,
            tile_notch_thickness,
            tile_length_minus_notch_length,
        )
        print(
            "Rotation: " + str(rotation) + "° Translation: " + str(translation)
        )

        if rotation is False:
            # TODO Use the values from the previous tile row.
            break

        # Make sure we are using the right tile row.
        counter_2 += 1

        current_tile_row = duplicate_linked_odd_even(
            counter_2, tile_row_1, tile_row_2
        )

        # Rotate the tile row.
        current_tile_row.rotation_euler.y = math.radians(rotation)

        current_tile_row.location.x = previous_tile_x + line_de + line_ef
        previous_tile_x = current_tile_row.location.x
        cursor_location.x = cursor_location.x + line_de + line_ef

        rotate_around_cursor(current_tile_row, rotation, cursor_location)

        current_tile_row.location.z = current_tile_row.location.z - translation

# Delete the original tile rows because they are no longer needed. This
# deletes everything that is selected in the scene.
bpy.ops.object.delete()
