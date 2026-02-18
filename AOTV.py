from system.lib import minescript as m
import time



def aotv():
    m.player_press_sneak(True)
    m.player_press_use(True)
    time.sleep(0.5)
    m.player_press_sneak(False)
    m.player_press_use(False)


def GetToStart(): # goes to the start of the route
    m.player_look_at(-24.6,148,5)
    aotv()
    m.player_look_at(-7.3,165.5,-6.3)
    aotv()
    m.player_look_at(-24.5,181.5,-28.5)
    aotv()
    m.player_look_at(-61.5,205.5,-29.3)
    aotv()
    m.player_look_at(-77,207.5,-58.3)

