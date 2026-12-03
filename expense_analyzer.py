# Course: Computational Thinking and Programming (2026CSAE100)
# Project: Personal Expense and Budget Analyzer
# Team Leader: Swayam (S26CSEU3364)
# Team Members: Rajiv Ranjan (S26CSEU3340), Sourav Balhara (S26CSEU3354), Abhav Thapar (S26CSEU3356)

import csv
import os

FILE_NAME = "expenses.csv"
MONTHLY_BUDGET = 15000.0
CATEGORIES = ["Food", "Transport", "Academics", "Shopping", "Utilities"]
CATEGORY_BUDGETS = {
    "Food": 4500.0,
    "Transport": 2500.0,
    "Academics": 2500.0,
    "Shopping": 3000.0,
    "Utilities": 2500.0,
}

SAMPLE_DATA = [
    {"id": 101, "date": "2026-11-03", "category": "Food", "description": "Hostel Canteen & Snacks", "amount": 850.0},
    {"id": 102, "date": "2026-11-05", "category": "Transport", "description": "Scooter Petrol Refill", "amount": 620.0},
    {"id": 103, "date": "2026-11-08", "category": "Academics", "description": "Engineering Books & Lab", "amount": 1800.0},
    {"id": 104, "date": "2026-11-12", "category": "Shopping", "description": "Sneakers & Daily Wear", "amount": 2650.0},
    {"id": 105, "date": "2026-11-15", "category": "Food", "description": "Groceries & Mess Add-on", "amount": 2100.0},
    {"id": 106, "date": "2026-11-18", "category": "Utilities", "description": "Mobile Recharge & Wi-Fi", "amount": 799.0},
    {"id": 107, "date": "2026-11-21", "category": "Transport", "description": "Scooter Service Check", "amount": 950.0},
    {"id": 108, "date": "2026-11-25", "category": "Food", "description": "Dinner Out with Friends", "amount": 1750.0},
]


def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "date", "category", "description", "amount"])
        for item in expenses:
            writer.writerow([item["id"], item["date"], item["category"], item["description"], item["amount"]])


def load_expenses():
    if not os.path.exists(FILE_NAME):
        save_expenses(SAMPLE_DATA)

    expenses = []
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)  # Skip header row
        for row in reader:
            expenses.append({
                "id": int(row[0]),
                "date": row[1],
                "category": row[2],
                "description": row[3],
                "amount": float(row[4]),
            })
    return expenses


def get_status(used_percent):
    if used_percent >= 100:
        return "Over-Budget"
    elif used_percent >= 80:
        return "Warning"
    elif used_percent >= 60:
        return "Moderate"
    return "Safe"


def is_valid_date(date_text):
    parts = date_text.split("-")
    if len(parts) != 3:
        return False
    try:
        year = int(parts[0])
        month = int(parts[1])
        day = int(parts[2])
        return len(parts[0]) == 4 and 1 <= month <= 12 and 1 <= day <= 31
    except ValueError:
        return False


def get_valid_date():
    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        if is_valid_date(date_text):
            return date_text
        print("Invalid date! Use YYYY-MM-DD.")


def get_valid_category():
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        category = input("Enter category: ").strip().title()
        if category in CATEGORIES:
            return category
        print("Invalid category! Try again.")


def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount (Rs.): "))
            if amount > 0:
                return amount
            print("Amount must be greater than 0.")
        except ValueError:
            print("Invalid input! Enter a number.")


def add_expense(expenses):
    print("\n--- Add New Expense ---")
    try:
        exp_id = int(input("Enter Expense ID: "))
        if exp_id <= 0:
            print("ID must be positive.")
            return
    except ValueError:
        print("Invalid ID! Enter a number.")
        return

    for item in expenses:
        if item["id"] == exp_id:
            print("Expense ID already exists!")
            return

    date_text = get_valid_date()
    category = get_valid_category()
    description = input("Enter description: ").strip()
    while description == "":
        description = input("Description cannot be empty. Enter again: ").strip()
    amount = get_valid_amount()

    expenses.append({
        "id": exp_id,
        "date": date_text,
        "category": category,
        "description": description,
        "amount": amount,
    })
    save_expenses(expenses)
    print("Expense added successfully!")


def display_expenses(expenses):
    if len(expenses) == 0:
        print("\nNo expense records found.")
        return

    print("\nID | Date | Category | Description | Amount")
    print("-" * 55)
    total = 0.0
    for item in expenses:
        total += item["amount"]
        print(item["id"], "|", item["date"], "|", item["category"], "|", item["description"], "| Rs.", item["amount"])

    percent = round((total / MONTHLY_BUDGET) * 100, 2)
    savings = round(MONTHLY_BUDGET - total, 2)
    print("-" * 55)
    print("Monthly Budget   : Rs.", MONTHLY_BUDGET)
    print("Total Spent      : Rs.", round(total, 2), f"({percent}%)")
    print("Remaining Savings: Rs.", savings)
    print("Overall Status   :", get_status(percent))


def search_by_category(expenses):
    print("\n--- Search by Category ---")
    category = get_valid_category()
    total = 0.0
    found = False

    for item in expenses:
        if item["category"] == category:
            print(item["id"], "|", item["date"], "|", item["description"], "| Rs.", item["amount"])
            total += item["amount"]
            found = True

    if not found:
        print("No expenses found in", category)
        return

    limit = CATEGORY_BUDGETS[category]
    percent = round((total / limit) * 100, 2)
    print("Category Total :", "Rs.", round(total, 2), "/ Rs.", limit, f"({percent}%)")
    print("Category Status:", get_status(percent))


def category_ranking(expenses):
    if len(expenses) == 0:
        print("\nNo expense records found.")
        return

    totals = {}
    for cat in CATEGORIES:
        totals[cat] = 0.0

    grand_total = 0.0
    for item in expenses:
        totals[item["category"]] += item["amount"]
        grand_total += item["amount"]

    # Put [amount, category] in a list so sort(reverse=True) sorts highest to lowest
    ranking = []
    for cat in CATEGORIES:
        ranking.append([totals[cat], cat])
    ranking.sort(reverse=True)

    print("\n--- Category Ranking (Highest to Lowest) ---")
    rank = 1
    for entry in ranking:
        spent = entry[0]
        cat = entry[1]
        share = round((spent / grand_total) * 100, 2)
        status = get_status((spent / CATEGORY_BUDGETS[cat]) * 100)
        print(f"Rank {rank}: {cat} - Rs. {round(spent, 2)} ({share}% of total) [{status}]")
        rank += 1

    print("Highest Spending Category:", ranking[0][1], "- Rs.", round(ranking[0][0], 2))
    print("Average Spend per Category: Rs.", round(grand_total / len(CATEGORIES), 2))


def budget_alerts(expenses):
    totals = {}
    for cat in CATEGORIES:
        totals[cat] = 0.0

    for item in expenses:
        totals[item["category"]] += item["amount"]

    print("\n--- Budget Comparison & Alerts ---")
    any_alert = False
    for cat in CATEGORIES:
        spent = totals[cat]
        limit = CATEGORY_BUDGETS[cat]
        percent = round((spent / limit) * 100, 2)
        status = get_status(percent)
        print(f"{cat}: Rs. {round(spent, 2)} / Rs. {limit} ({percent}%) -> {status}")

        if status == "Over-Budget":
            any_alert = True
            extra = round(spent - limit, 2)
            print(f"  [ALERT] Exceeded {cat} budget by Rs. {extra}. Pause extra spending in {cat}.")
        elif status == "Warning":
            any_alert = True
            left = round(limit - spent, 2)
            print(f"  [WATCH] Only Rs. {left} left in {cat} budget. Avoid non-essential orders.")

    if not any_alert:
        print("All categories are within safe/moderate budget limits!")


def delete_expense(expenses):
    try:
        target_id = int(input("\nEnter Expense ID to delete: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        return

    for i in range(len(expenses)):
        if expenses[i]["id"] == target_id:
            removed = expenses.pop(i)
            save_expenses(expenses)
            print("Deleted record:", removed["id"], "-", removed["description"])
            return

    print("Expense record not found!")


def main():
    expenses = load_expenses()

    while True:
        print("\nPERSONAL EXPENSE AND BUDGET ANALYZER")
        print("1. Add Expense")
        print("2. Display Expenses")
        print("3. Search Expenses by Category")
        print("4. Category Expenditure Analysis and Ranking")
        print("5. Budget Comparison and Alerts")
        print("6. Delete Expense")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            display_expenses(expenses)
        elif choice == "3":
            search_by_category(expenses)
        elif choice == "4":
            category_ranking(expenses)
        elif choice == "5":
            budget_alerts(expenses)
        elif choice == "6":
            delete_expense(expenses)
        elif choice == "7":
            save_expenses(expenses)
            print("Data saved to expenses.csv. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-7.")


if __name__ == "__main__":
    main()
