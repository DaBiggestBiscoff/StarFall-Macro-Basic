import math
import random
from system.lib import minescript
import time

CONFIRM_YAW_PITCH = False  # Snap to exact angle at the end

def get_yaw_pitch(px, py, pz, tx, ty, tz):
    dx = tx - px
    dy = ty - py
    dz = tz - pz

    yaw = math.degrees(math.atan2(-dx, dz))
    distance_xz = math.sqrt(dx*dx + dz*dz)
    pitch = math.degrees(math.atan2(dy, distance_xz))

    return yaw, pitch

def look(target_yaw, target_pitch, duration=0.22, steps=70):
    sy, sp = minescript.player_orientation()

    def angle_diff(a, b):
        return (b - a + 180) % 360 - 180

    dy = angle_diff(sy, target_yaw)
    dp = target_pitch - sp

    if abs(dy) < 1.0 and abs(dp) < 1.0:
        minescript.player_set_orientation(target_yaw, target_pitch)
        return

    step_time = duration / steps

    power = 5

def look_at(tx, ty, tz, duration=0.22, steps=70):
    # Get player position
    px, py, pz = minescript.player_position()

    # Compute target yaw/pitch
    target_yaw, target_pitch = get_yaw_pitch(px, py, pz, tx, ty, tz)

    # Call your existing smooth look function
    look(target_yaw, target_pitch, duration, steps)
    sy, sp = minescript.player_orientation()

    def angle_diff(a, b):
        return (b - a + 180) % 360 - 180

    dy = angle_diff(sy, target_yaw)
    dp = target_pitch - sp


    step_time = duration / steps
    power = 5

    for i in range(1, steps + 1):
        t = i / steps

        if t < 0.5:
            s = 0.5 * (2 * t) ** power
        else:
            s = 1 - 0.5 * (2 * (1 - t)) ** power

        jy = (1 - abs(0.5 - t) * 2) * 0.2

        minescript.player_set_orientation(
            sy + dy * s + random.uniform(-jy, jy),
            sp + dp * s + random.uniform(-jy * 0.7, jy * 0.7)
        )



