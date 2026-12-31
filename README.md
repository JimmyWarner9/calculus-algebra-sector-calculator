# Area of a Sector

DBM10143 Calculus & Algebra class side project built with Python and Tkinter.

Enter a positive radius and a central angle from 0° to 360°. The shaded sector, circle percentage and area update as you type. The circle scales to fit the window. Use **Pause sky** to freeze the animated stars during a presentation.

## Run

With Python 3.9+ and Tkinter installed, run `python sector_gui.py` or double-click **Run Calculator.bat** on Windows. For the menu-driven terminal version, run `python sector.py`.

## Demonstration

A sector occupies θ / 360° of a circle, so its area is **A = (θ / 360°) × π × r²**.

| Radius | Angle | Area in square units |
| --- | --- | --- |
| 10 | 90° | 78.54 |
| 10 | 120° | 104.72 |
| 10 | 270° | 235.62 |
| 10 | 360° | 314.16 |

The original landscape in `landscape.py` uses Tkinter canvas shapes. No external artwork or third-party Python packages are required.
