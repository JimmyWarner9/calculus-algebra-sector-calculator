"""DBM10143 Smart Geometry Calculator - Area of a Sector."""

import math


def read_number(prompt, valid, message):
    while True:
        try:
            number = float(input(prompt))
            if math.isfinite(number) and valid(number):
                return number
        except ValueError:
            pass
        print(message)


def sector_area(radius, angle):
    # The sector covers angle / 360 of the full circle.
    # Dividing a tiny angle first can erase a representable result.
    # Keep powers of two separate until the final rounding step.
    r, radius_exp = math.frexp(radius)
    a, angle_exp = math.frexp(angle)
    coefficient = (a / 360) * math.pi * r * r
    try:
        return math.ldexp(coefficient, angle_exp + 2 * radius_exp)
    except OverflowError:
        return math.copysign(math.inf, coefficient)


def sector_percent(angle):
    """Keep the endpoints distinct even when a partial sector rounds to one."""
    percent = f"{angle / 360:.2%}"
    if angle > 0 and percent == "0.00%":
        return "<0.01%"
    if angle < 360 and percent == "100.00%":
        return ">99.99%"
    return percent


def calculate():
    radius = read_number("Radius: ", lambda r: r > 0,
                         "Enter a positive number for the radius.")
    angle = read_number("Central angle in degrees: ", lambda a: 0 <= a <= 360,
                        "Enter an angle from 0 to 360 degrees.")

    if angle == 0:
        angle = 0.0  # Normalize signed zero for the formula and result.
    area = sector_area(radius, angle)
    if not math.isfinite(area) or (area == 0 and angle > 0):
        print("Result outside the supported range. Try a different unit.")
        return

    print(f"A = ({angle} / 360) x pi x {radius}^2")
    print(f"Share of circle = {sector_percent(angle)}")
    result = f"{area:.2f}" if 0.005 <= area < 1e12 else f"{area:.6g}"
    print(f"Sector area = {result} square units")


def main():
    while True:
        print("\nSmart Geometry Calculator | Area of a Sector")
        print("1. Calculate sector area")
        print("2. Explain the formula")
        print("3. Exit")
        choice = input("Choose 1, 2 or 3: ").strip()

        if choice == "1":
            calculate()
        elif choice == "2":
            print("A = (angle / 360) x pi x radius^2")
            print("A full circle has 360 degrees and area pi x radius^2.")
            print("A 90-degree sector covers one quarter of that area.")
            print("If the radius is in cm, the area is in square cm.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\nGoodbye!")
    except KeyboardInterrupt:
        print("\nCalculation cancelled.")
        raise SystemExit(130) from None
