from system.lib import minescript as m
import math
import time
import smoothlook as s



def kill():
    def get_nearest_enemy():
        local_pos = m.player().position
        enemies = m.entities(sort='nearest', limit=1, min_distance=0.1)  # Exclude self if possible
        if enemies:
            return enemies[0]
        return None




    while True:
        enemy = get_nearest_enemy()
        if enemy:
            x, y, z = enemy.position
            x2, y2, z2 = m.player_position()
            if abs(x2 - x) <= 4 and abs(z2 - z) <= 4:
                s.look_at(x, y+1, z,duration=1, steps=20)

                m.player_press_attack(True)
                m.player_press_attack(False)
                time.sleep(1)
                break



            else:
                pass
            time.sleep(0.05)

kill()