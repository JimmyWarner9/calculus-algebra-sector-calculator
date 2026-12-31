"""Interactive sector calculator. Run with Python 3 and Tkinter."""
import math
import tkinter as tk
from sector import sector_area
from landscape import NightSky

NAVY = "#102042"
TEAL = "#00786e"
GRAY = "#506780"
BG = "#0c1839"


def label(parent, text, size=11, color=NAVY, bold=False, **kwargs):
    return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
                    font=("Segoe UI", size, "bold" if bold else "normal"), **kwargs)


class Calculator:
    def __init__(self, root):
        self.root = root
        root.title("Smart Geometry Calculator | Area of a Sector")
        root.configure(bg=BG)
        root.geometry("920x600")
        root.minsize(790, 560)
        menu = tk.Menu(root)
        actions = tk.Menu(menu, tearoff=False)
        actions.add_command(label="Calculate", command=self.update)
        actions.add_command(label="Reset example", command=self.reset)
        actions.add_separator()
        actions.add_command(label="Exit", command=root.destroy)
        menu.add_cascade(label="Calculator", menu=actions)
        root.config(menu=menu)
        header = tk.Frame(root, bg=NAVY, padx=26, pady=15)
        header.pack(fill="x")
        label(header, "Area of a sector", 20, "white", True).pack(side="left")
        label(header, "DBM10143   /   SMART GEOMETRY", 10, "#9ae7da", True).pack(side="right")
        panel = tk.Frame(root, bg="white", padx=22, pady=18)
        panel.pack(side="left", fill="y", padx=(20, 12), pady=20)
        self.radius = tk.StringVar(value="10")
        self.angle = tk.StringVar(value="120")
        for caption, var in [("Radius (units)", self.radius), ("Central angle (0–360°)", self.angle)]:
            label(panel, caption, 11, NAVY, True).pack(anchor="w")
            field = tk.Entry(panel, textvariable=var, width=21, font=("Segoe UI", 15),
                             bg="#f2f6fa", fg=NAVY, relief="flat", highlightthickness=1,
                             highlightbackground="#cddbe6", highlightcolor=TEAL)
            field.pack(fill="x", ipady=6, pady=(5, 14))
            var.trace_add("write", self.update)
        tk.Button(panel, text="Calculate area", command=self.update, bg=TEAL, fg="white",
                  relief="flat", font=("Segoe UI", 12, "bold"), pady=7).pack(fill="x")
        label(panel, "SECTOR AREA", 10, GRAY, True).pack(anchor="w", pady=(20, 0))
        self.answer = label(panel, "", 21, TEAL, True)
        self.answer.pack(anchor="w")
        label(panel, "A = (θ / 360°) × π × r²", 13).pack(anchor="w", pady=(8, 2))
        self.steps = label(panel, "", 10, GRAY, wraplength=245, justify="left")
        self.steps.pack(anchor="w")
        tk.Button(panel, text="Reset example", command=self.reset, bg="white", fg=TEAL,
                  relief="flat", font=("Segoe UI", 10, "bold")).pack(side="bottom")
        self.canvas = tk.Canvas(root, bg="white", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=(0, 20), pady=20)
        self.sky = NightSky(self.canvas)
        self.motion = tk.Button(header, text="Pause sky", command=self.toggle_motion,
                                bg="#244265", fg="white", relief="flat", padx=10)
        self.motion.pack(side="right", padx=16)
        self.canvas.bind("<Configure>", self.update)
        root.bind("<Return>", self.update)
        root.after_idle(self.update)

    def toggle_motion(self):
        self.sky.paused = not self.sky.paused
        self.motion.config(text="Play sky" if self.sky.paused else "Pause sky")

    def reset(self):
        self.radius.set("10")
        self.angle.set("120")

    def update(self, *_):
        c = self.canvas
        c.delete("all")
        w, h = c.winfo_width(), c.winfo_height()
        x, y = w / 2, h / 2
        self.sky.draw(w, h)
        try:
            r = float(self.radius.get())
            if not math.isfinite(r) or r <= 0:
                raise ValueError
            a = float(self.angle.get())
            if not 0 <= a <= 360:
                raise ValueError
        except ValueError:
            self.answer.config(text="—")
            self.steps.config(text="Enter a positive radius and an angle from 0° to 360°.")
            return
        area = sector_area(r, a)
        if not math.isfinite(area) or (a > 0 and area == 0):
            self.answer.config(text="Out of range")
            self.steps.config(text="Try a different unit for the radius.")
            return
        value = f"{area:,.2f}" if 0.005 <= area < 1e6 else f"{area:.5g}"
        self.answer.config(text=value + " units²")
        self.steps.config(text=f"({a:g} / 360) × π × {r:g}²")
        if min(w, h) < 150:
            return
        # Fit the circle to the window. Tk angles start at the right and increase counterclockwise.
        d = min(w / 2 - 40, h / 2 - 62)
        box = (x-d, y-d, x+d, y+d)
        for offset, color in [(12, "#365281"), (6, "#749bbb")]:
            c.create_oval(x-d-offset, y-d-offset, x+d+offset, y+d+offset, fill=color, outline="")
        c.create_oval(*box, fill="#f1f6fb", outline="#aec1d3", width=2)
        if a == 360:
            c.create_oval(*box, fill="#80dfcd", outline=TEAL, width=2)
        elif a > 0:
            c.create_arc(*box, start=0, extent=a, style=tk.PIESLICE,
                         fill="#80dfcd", outline=TEAL, width=2)
        c.create_line(x, y, x+d, y, fill=NAVY, width=2)
        c.create_oval(x-4, y-4, x+4, y+4, fill=NAVY, outline="")
        c.create_text(x+d/2, y+17, text=f"r = {r:g}", fill=NAVY, font=("Segoe UI", 11, "bold"))
        c.create_text(x, 29, text=f"θ = {a:g}°   ·   {a/360:.2%} of a circle",
                      fill="#9df6e4", font=("Segoe UI", 13, "bold"))
        c.create_text(x, h-27, text="Shaded sector  •  Diagram scaled to fit",
                      fill="#c8deef", font=("Segoe UI", 10))


if __name__ == "__main__":
    window = tk.Tk()
    Calculator(window)
    window.mainloop()

