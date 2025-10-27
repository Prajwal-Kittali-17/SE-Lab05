import json
from datetime import datetime


# Global variable for inventory data
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """
    Add an item to the inventory with the given quantity.
    Creates the item if it does not exist.
    """
    if logs is None:
        logs = []

    # Validate types
    if not isinstance(item, str) or not isinstance(qty, (int, float)):
        print(f"[Error] Invalid item or quantity: {item}, {qty}")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    """
    Remove a specific quantity of an item.
    Deletes the item if the resulting quantity is zero or negative.
    """
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        print(f"[Warning] Tried to remove non-existent item '{item}'")
    except TypeError:
        print(f"[Warning] Invalid quantity type for item '{item}'")


def get_qty(item):
    """Return the quantity of the given item."""
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """Load inventory data from a JSON file."""
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
    except FileNotFoundError:
        print(f"[Info] File '{file}' not found. Starting with empty inventory.")
        stock_data = {}
    except json.JSONDecodeError:
        print(f"[Error] File '{file}' is not valid JSON. Starting fresh.")
        stock_data = {}


def save_data(file="inventory.json"):
    """Save current inventory data to a JSON file."""
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=4)


def print_data():
    """Print all items and their quantities."""
    print("\n=== Items Report ===")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")
    print("====================\n")


def check_low_items(threshold=5):
    """Return a list of items below a given stock threshold."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main function to demonstrate inventory operations."""
    add_item("apple", 10)
    add_item("banana", 2)
    add_item("cherry", 7)
    remove_item("apple", 3)
    remove_item("orange", 1)

    print(f"Apple stock: {get_qty('apple')}")
    print(f"Low items: {check_low_items()}")

    save_data()
    load_data()
    print_data()

    # eval() removed for safety
    print("Eval removed. Safe print used instead.")


if __name__ == "__main__":
    main()
