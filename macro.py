import AOTV as a
import LockOnAndKill as l
from system.lib import minescript as m
import smoothlook as s
import aotvlook as al
import time
m.echo("running")

#al.look(102.2,19.5)
def teleport(x,y):
    al.look(x,y)
    a.aotv()

a.GetToStart()


while True:
    teleport(102.2,19.5)
    l.kill()
    time.sleep(1)
    teleport(87.6,4)
    l.kill()
    time.sleep(1)
    teleport(44.9,11)
    l.kill()


    time.sleep(1)
    teleport(-151.6,-7.7)
    time.sleep(1)
    teleport(134.1,15.6)


    time.sleep(1)
    teleport(151.6,24.4)
    l.kill()
    time.sleep(1)
    teleport(44.9,11)
    l.kill()
    time.sleep(1)
    teleport(81.4,4)
    l.kill()


    time.sleep(1)
    teleport(44.9,11)

    time.sleep(1)
    teleport(-129.2,-0.3)
    l.kill()
    time.sleep(1)
    teleport(-129.2,-0.3)
    l.kill()
    time.sleep(1)
    teleport(-45.5,-6.8)
    l.kill()
    time.sleep(1)
    teleport(-87.8,0.5)

    time.sleep(1)