import turtle as t
import random

class Animation(object):
    def __init__(self, speed=0, bg_color='black'):
        self.colors = ['blue', 'white', 'green']
        self.speed = speed
        self.bg_color = t.bgcolor(bg_color)

    def animation(self, x=0, y=-200):
        running = True
        t.speed(self.speed)
        t.pensize(1)
        t.hideturtle()

        while running:
            t.penup()
            t.setpos(x, y)
            t.color(random.choice(self.colors))
            t.write('Downloading...', False, 'center', font=('Arial', 18, 'normal'))
            t.setposition(0, 0)
            for distance in range(100):
                t.pendown()
                t.pencolor(random.choice(self.colors))
                t.forward(distance)
                t.right(100)
            t.clear()

obj = Animation()
obj.animation()