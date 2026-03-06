import pgzrun,random

WIDTH = 1000
HEIGHT = 700

satellites = []
lines = []
next = 0
n = 8

def place_satellites():
    for i in range(n):
        satellite = Actor("satellite")
        satellite.pos = random.randint(50,950),random.randint(50,650)
        satellites.append(satellite)
    
def draw():
    screen.blit("background",(0,0))
    num = 1
    for i in satellites:
        i.draw()
        screen.draw.text(str(num),(i.pos[0],i.pos[1]+20))
        num +=1
    for line in lines:
        screen.draw.line(line[0],line[1],(255,255,255))
    # if next < n:

def update():
    pass

def on_mouse_down(pos):
    global next,lines
    if next < n:
        if satellites[next].collidepoint(pos):
            if next:
                lines.append((satellites[next-1].pos,satellites[next].pos))
                next = next + 1
        else:
            lines = []
            next = 0


place_satellites()
pgzrun.go()
