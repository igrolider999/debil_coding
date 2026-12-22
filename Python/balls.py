from effects import *
use(hide_cursor)

x,y = 10, 1
speed = 1
g = 1

#fucking useless piece of shit 
e = 0.8
#fucking useless piece of shit
iterations = 0

def bounce_height(speed):
    return round((e**2)*(speed**2) / (2*g))

while speed > 0:
    while y <= height: # type: ignore
        iterations += 1

        speed += g #acceleration
        y += speed #delta y

        s(0.1)
        cls()
        printat(x, y, "●")
    bounce_speed = speed
    t = 0
    while y > bounce_height(speed): # type: ignore
        speed = bounce_speed - g*t
        y -= speed #delta y
        
        s(0.1)
        cls()
        printat(x, y, "●")
        t += 1

eh = bounce_height(speed)
printat(1, height, f"v: {speed} | h: {height} | eh: {eh} | iterations: {iterations}")