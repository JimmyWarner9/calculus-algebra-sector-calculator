"""Lantern artwork and drifting gold sparks."""
from pathlib import Path
import random
import tkinter as tk


class NightSky:
    def __init__(self, canvas):
        self.c = canvas
        self.paused = False
        self.stars = []
        image = Path(__file__).parent / "sector-calculator" / "lantern.png"
        self.original = tk.PhotoImage(file=str(image))
        self.small = self.original.subsample(2)
        self.animate()

    def draw(self, w, h):
        self.width, self.height = w, h
        self.c.create_image(w/2, 0, anchor="n", image=self.small if w <= 768 else self.original)
        rng = random.Random(143)
        self.stars = []
        for _ in range(58):
            x, y = rng.random()*w, rng.random()*h
            size = rng.choice([1, 2, 3])
            star = self.c.create_oval(x, y, x+size, y+size, fill="#ffcc76", outline="")
            self.stars.append((star, size))

    def animate(self):
        if not self.paused:
            for star, size in self.stars:
                self.c.move(star, .12, -size*.26)
                x, y, *_ = self.c.coords(star)
                if y < 0:
                    self.c.move(star, -self.width if x > self.width else 0, self.height)
        self.c.after(50, self.animate)
