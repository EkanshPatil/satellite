import pgzrun,random

WIDTH = 600
HEIGHT = 600

satellites = []

def place_satellites():
    for i in range(8):
        satellite = Actor("satellite")
        satellite.pos = random.randint(50,450),random.randint(50,450)
        satellites.append(satellite)
    
def draw():
    screen.blit("background",(0,0))
    num = 1
    for i in satellites:
        i.draw()
        screen.draw.text(str(num),(i.pos[0],i.pos[1]+20))
        num +=1
place_satellites()
pgzrun.go()