# ASSIGNMENT 2 – Lists, Loops & Conditions
# Expense Tracker

expenses = []
budget = float(input("Enter your budget for the day (e.g., 5000): "))

print("\nEnter your daily expenses one by one.")
print("Type 'done' when you are finished.\n")

while True:
    entry = input("Enter an expense (or 'done'): ").strip().lower()

    if entry == "done":
        break

    try:
        amount = float(entry)

        if amount < 0:
            print("Expense cannot be negative. Try again.")
            continue

        expenses.append(amount)

    except ValueError:
        print("Invalid input. Enter a number like 1500 or type 'done'.")

if len(expenses) == 0:
    print("\nNo expenses entered.")
else:
    total = 0.0
    highest = expenses[0]
    lowest = expenses[0]

    for x in expenses:
        total += x
        if x > highest:
            highest = x
        if x < lowest:
            lowest = x

    average = total / len(expenses)

    print("\n--- Expense Summary ---")
    print(f"Expenses: {expenses}")
    print(f"Total: {total:.2f}")
    print(f"Average: {average:.2f}")
    print(f"Highest: {highest:.2f}")
    print(f"Lowest: {lowest:.2f}")

    print("\n--- Budget Check ---")
    if total > budget:
        print(f"Warning: You exceeded your budget by {(total - budget):.2f}")
    elif total == budget:
        print("You spent exactly your budget.")
    else:
        print(f"Good job: You are under budget by {(budget - total):.2f}")