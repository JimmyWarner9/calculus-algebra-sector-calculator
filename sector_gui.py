"""Interactive sector calculator. Run with Python 3 and Tkinter."""
import math
import tkinter as tk
from sector import sector_area, sector_percent
from landscape import NightSky

NAVY = "#ffedca"
TEAL = "#efbb69"
GRAY = "#dcc7ab"
BG = "#090b0d"


def label(parent, text, size=11, color=NAVY, bold=False, **kwargs):
    return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
                    font=("Segoe UI", size, "bold" if bold else "normal"), **kwargs)


class Calculator:
    def __init__(self, root):
        self.root = root
        root.title("Smart Geometry Calculator | Area of a Sector")
        root.configure(bg=BG)
        root.geometry("960x680")
        root.minsize(820, 640)
        menu = tk.Menu(root)
        actions = tk.Menu(menu, tearoff=False)
        actions.add_command(label="Calculate", command=self.update)
        actions.add_command(label="Reset example", command=self.reset)
        actions.add_separator()
        actions.add_command(label="Exit", command=root.destroy)
        menu.add_cascade(label="Calculator", menu=actions)
        root.config(menu=menu)
        header = tk.Frame(root, bg="#11191d", padx=26, pady=15)
        header.pack(fill="x")
        label(header, "Area of a sector", 20, "white", True).pack(side="left")
        label(header, "DBM10143   /   SMART GEOMETRY", 10, "#efbb69", True).pack(side="right")
        frame = tk.Frame(root, bg="#151c20", padx=7, pady=7)
        panel = tk.Frame(frame, bg="#151c20", padx=19, pady=14, highlightthickness=1,
                         highlightbackground="#ad844a")
        panel.pack(fill="both", expand=True)
        frame.pack(side="left", fill="y", padx=(20, 12), pady=20)
        self.radius = tk.StringVar(value="10")
        self.angle = tk.StringVar(value="120")
        for caption, var in [("Radius (units)", self.radius), ("Central angle (0–360°)", self.angle)]:
            label(panel, caption, 11, NAVY, True).pack(anchor="w")
            inset = tk.Frame(panel, bg="#090e12", padx=11, highlightthickness=1,
                             highlightbackground="#886738")
            inset.pack(fill="x", pady=(5, 13))
            field = tk.Entry(inset, textvariable=var, width=21, font=("Segoe UI", 15),
                             bg="#090e12", fg=NAVY, insertbackground=NAVY, relief="flat", highlightthickness=0,
                             highlightbackground="#cddbe6", highlightcolor=TEAL)
            field.pack(fill="x", ipady=7)
            field.bind("<FocusIn>", lambda e: e.widget.master.config(highlightbackground=TEAL))
            field.bind("<FocusOut>", lambda e: e.widget.master.config(highlightbackground="#886738"))
            var.trace_add("write", self.update)
        tk.Button(panel, text="Calculate area", command=self.update, bg=TEAL, fg="#211608",
                  relief="flat", font=("Segoe UI", 12, "bold"), pady=7).pack(fill="x")
        result = tk.Frame(panel, bg="#27231c", padx=13, pady=10,
                          highlightthickness=1, highlightbackground="#996f36")
        result.pack(fill="x", pady=(16, 5))
        label(result, "SECTOR AREA", 10, TEAL, True).pack(anchor="w")
        self.answer = label(result, "", 19, TEAL, True)
        self.answer.pack(anchor="w")
        label(result, "A = (θ / 360°) × π × r²", 13).pack(anchor="w", pady=(8, 2))
        self.steps = label(result, "", 10, GRAY, wraplength=245, justify="left")
        self.steps.pack(anchor="w")
        tk.Button(panel, text="Reset example", command=self.reset, bg="#151c20", fg=TEAL,
                  relief="flat", font=("Segoe UI", 10, "bold")).pack(side="bottom")
        self.canvas = tk.Canvas(root, bg="#151c20", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=(0, 20), pady=20)
        self.sky = NightSky(self.canvas)
        self.motion = tk.Button(header, text="Pause sparks", command=self.toggle_motion,
                                bg="#51391f", fg="white", relief="flat", padx=10)
        self.motion.pack(side="right", padx=16)
        self.canvas.bind("<Configure>", self.update)
        root.bind("<Return>", self.update)
        root.after_idle(self.update)

    def toggle_motion(self):
        self.sky.paused = not self.sky.paused
        self.motion.config(text="Play sparks" if self.sky.paused else "Pause sparks")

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
        if a == 0:
            a = 0.0  # Keep signed zero out of the result, formula and diagram.
        area = sector_area(r, a)
        if not math.isfinite(area) or (a > 0 and area == 0):
            self.answer.config(text="Out of range")
            self.steps.config(text="Try a different unit for the radius.")
            return
        value = f"{area:,.2f}" if 0.005 <= area < 1e6 else f"{area:.5g}"
        self.answer.config(text=value + " units²")
        self.steps.config(text=f"({a} / 360) × π × {r}²")
        if min(w, h) < 150:
            return
        # Fit the circle to the window. Tk angles start at the right and increase counterclockwise.
        y = h * .65
        d = min(w / 2 - 40, h * .35 - 54)
        box = (x-d, y-d, x+d, y+d)
        for offset, color in [(12, "#23190d"), (6, "#956932")]:
            c.create_oval(x-d-offset, y-d-offset, x+d+offset, y+d+offset, fill=color, outline="")
        c.create_oval(*box, fill="#142931", outline="#ffda94", width=2)
        if a == 360:
            c.create_oval(*box, fill="#e8ad55", outline=TEAL, width=2)
        elif a > 0:
            c.create_arc(*box, start=0, extent=a, style=tk.PIESLICE,
                         fill="#e8ad55", outline=TEAL, width=2)
        c.create_line(x, y, x+d, y, fill=NAVY, width=2)
        c.create_oval(x-4, y-4, x+4, y+4, fill=NAVY, outline="")
        c.create_rectangle(x+d/4-14, y+5, x+3*d/4+14, y+29, fill="#11191d", outline="")
        c.create_text(x+d/2, y+17, text=f"r = {r:g}", fill=NAVY, font=("Segoe UI", 11, "bold"))
        # Fit the label to the rendered text, including inequality signs.
        angle = f"= {a:g}"
        if a < 360 and angle == "= 360":
            angle = "<360"
        caption = c.create_text(x, y-d-34, text=f"θ {angle}°   ·   {sector_percent(a)} of a circle",
                                fill="#ffda94", font=("Segoe UI", 13, "bold"))
        left, top, right, bottom = c.bbox(caption)
        backing = c.create_rectangle(left-8, top-4, right+8, bottom+4, fill="#11191d", outline="#886738")
        c.tag_lower(backing, caption)
        c.create_text(x, h-27, text="Shaded sector  •  Diagram scaled to fit",
                      fill="#ffda94", font=("Segoe UI", 10))


if __name__ == "__main__":
    window = tk.Tk()
    Calculator(window)
    window.mainloop()



