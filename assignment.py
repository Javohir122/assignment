def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 6:
        raise ValueError("amount must be from 1 to 6")
    return amount


def sell(stock, product, amount):
    left = stock[product]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[product] = left - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'product: amount'")
    product = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, product, amount)
    return (product, amount)


assert read_amount(" 3 ") == 3
assert read_amount("6") == 6

test = {"racket": 5, "gloves": 6}
sell(test, "racket", 2)
assert test == {"racket": 3, "gloves": 6}

test = {"racket": 5, "gloves": 6}
assert handle_line(test, " Racket : 3") == ("racket", 3)
assert test == {"racket": 2, "gloves": 6}

stock = {"racket": 5, "gloves": 6, "cap": 8, "bottle": 4}
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        product, amount = handle_line(stock, line)
        sold[product] = sold.get(product, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown product {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")
    for name, pieces in sold.items():
        print(f"  {name}: {pieces}")
    best = None
    for name, pieces in sold.items():
        if best is None or pieces > sold[best]:
            best = name
    print(f"Best seller: {best} ({sold[best]} pieces)")
else:
    print("Sold: none")

empty = [name for name, pieces in stock.items() if pieces == 0]
if empty:
    print(f"Out of stock: {', '.join(empty)}")
else:
    print("Out of stock: none")