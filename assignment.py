import json
from math import floor


def parse_line(line):
    """Read one delivery line and return (material, kg)."""
    parts = line.rstrip("\n").split(",")

    if len(parts) != 2:
        raise ValueError("expected 2 values")

    material = parts[0].strip().lower()
    kg_text = parts[1].strip()

    if not kg_text.isdigit():
        raise ValueError("kg must be a whole number")

    kg = int(kg_text)
    if kg < 1 or kg > 100:
        raise ValueError("kg must be from 1 to 100")

    return material, kg


def coupons_earned(kg):
    """One coupon for every full 10 kg."""
    return floor(kg / 10)


def load_totals(filename):
    """Return the totals dictionary, or an empty one if the file is missing."""
    try:
        with open(filename, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


# Tests from the assignment
assert parse_line("plastic,24\n") == ("plastic", 24)
assert parse_line(" Paper , 41 ") == ("paper", 41)
assert coupons_earned(25) == 2
assert coupons_earned(20) == 2
assert coupons_earned(9) == 0
assert load_totals("no_such_file.json") == {}


# 1. Load the totals
totals = load_totals("totals.json")

# 2. Read today.csv
lines = []
found = True

try:
    with open("today.csv", encoding="utf-8") as file:
        file.readline()                 # skip the header
        lines = file.readlines()
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    # 3. Counters
    accepted = 0
    rejected = 0
    today_kg = 0
    errors = []

    # 4. Go through the lines: the header is line 1
    for number, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue

        try:
            material, kg = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {number}: {error}")
        else:
            totals[material] = totals.get(material, 0) + kg
            today_kg += kg
            accepted += 1

    # 5. Write the errors
    with open("errors.txt", "w", encoding="utf-8") as file:
        for error in errors:
            file.write(error + "\n")

    # 6. Save the totals
    with open("totals.json", "w", encoding="utf-8") as file:
        json.dump(totals, file, indent=2)

    # 7. Add one line to the history
    with open("history.txt", "a", encoding="utf-8") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_kg} kg\n")

    # 8. Print the report
    print(f"Accepted deliveries: {accepted}")
    print(f"Rejected deliveries: {rejected}")
    print(f"Kilograms today: {today_kg}")
    print(f"Coupons earned: {coupons_earned(today_kg)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for material, kg in totals.items():
            print(f"  {material}: {kg}")

        top_material = ""
        top_kg = -1
        for material, kg in totals.items():
            if kg > top_kg:
                top_material = material
                top_kg = kg

        print(f"Top material: {top_material} ({top_kg} kg)")
