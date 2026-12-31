expenses = []

def add_expense(item, amount):
    expenses.append({"item": item, "amount": float(amount)})

def total_spent():
    return sum(entry["amount"] for entry in expenses)

if __name__ == "__main__":
    add_expense("Canteen Lunch", 60)
    add_expense("Notebook", 45.5)
    print(f"Total spent: ₹{total_spent():.2f}")
