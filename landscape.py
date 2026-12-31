"""Original mountain landscape drawn with Tk canvas primitives."""
import math
import random


class NightSky:
    def __init__(self, canvas):
        self.c = canvas
        self.paused = False
        self.frame = 0
        self.stars = []
        self.animate()

    def draw(self, w, h):
        c = self.c
        rng = random.Random(143)
        self.width = w
        for i in range(100):
            t = (i / 99) ** 2
            rgb = [round(a + (b-a)*t) for a, b in zip((12, 24, 57), (102, 127, 183))]
            c.create_rectangle(0, h*i/100, w, h*(i+1)/100+1,
                               fill="#%02x%02x%02x" % tuple(rgb), outline="")
        self.stars = []
        for i in range(85):
            x, y = rng.random()*w, rng.uniform(.01, .78)*h
            size = rng.choice([1, 1, 2, 3])
            star = c.create_polygon(x, y-size*2, x+.5, y-.5, x+size, y,
                                    x+.5, y+.5, x, y+size*2, x-.5, y+.5,
                                    x-size, y, x-.5, y-.5, fill="#d1edff")
            self.stars.append((star, x, size))
        x, y = w-44, 56
        c.create_oval(x-18, y-18, x+18, y+18, fill="#ffe6b0", outline="")
        c.create_oval(x-10, y-23, x+24, y+11, fill="#0d1a3c", outline="")
        for layer, color in enumerate(("#52669d", "#334878", "#172d51")):
            points = [0, h]
            for i in range(21):
                u = i/20
                v = .64 + .11*layer + .19*math.sin(math.pi*u) + rng.uniform(-.08, .07)
                points.extend((u*w, h*v))
            c.create_polygon(*points, w, h, fill=color)
        for i in range(58):
            x = rng.random()*w
            height = (abs(x/w-.5)**2*0.9 + .035)*h*rng.uniform(.5, 1.1)
            for j in range(3):
                y = h-height+j*height*.22
                s = height*(.11+j*.035)
                c.create_polygon(x, y, x-s, y+.57*height, x+s, y+.57*height, fill="#0b1c34")
        c.create_rectangle(0, h-42, w, h, fill="#0b1c34", outline="")

    def animate(self):
        if not self.paused:
            self.frame += 1
            for i, (star, x, size) in enumerate(self.stars):
                shift = (x + self.frame*size*.13) % self.width - x
                self.c.moveto(star, x+shift-size, "")
                if self.frame % 3 == 0:
                    light = int(180+70*math.sin(self.frame*.08+i))
                    self.c.itemconfigure(star, fill=f"#{light:02x}{light:02x}ff")
        self.c.after(50, self.animate)
