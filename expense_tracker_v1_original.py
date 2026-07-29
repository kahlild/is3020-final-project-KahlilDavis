{
  "metadata": {
    "kernelspec": {
      "name": "xpython",
      "display_name": "Python 3.13 (XPython)",
      "language": "python"
    },
    "language_info": {
      "codemirror_mode": {
        "name": "ipython",
        "version": 3
      },
      "file_extension": ".py",
      "mimetype": "text/x-python",
      "name": "python",
      "nbconvert_exporter": "python",
      "pygments_lexer": "ipython3",
      "version": "3.13.1"
    }
  },
  "nbformat_minor": 5,
  "nbformat": 4,
  "cells": [
    {
      "id": "a3fd4d23-83ea-41ab-a747-8848cecc6924",
      "cell_type": "code",
      "source": "import csv\n\nFILENAME = \"expenses.csv\"\nexpenses = []",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 1
    },
    {
      "id": "7050f8f3-aa09-46d4-8c75-18853e5d900f",
      "cell_type": "code",
      "source": "def load_expenses():\n    try:\n        file = open(FILENAME, \"r\")\n        reader = csv.DictReader(file)\n        for row in reader:\n            expenses.append(row)\n        file.close()\n    except FileNotFoundError:\n        print(\"No existing expense file found. Starting fresh.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 2
    },
    {
      "id": "97035cd4-297b-4a17-b69f-5c89e7bbb7d0",
      "cell_type": "code",
      "source": "def save_expenses():\n    file = open(FILENAME, \"w\", newline=\"\")\n    writer = csv.DictWriter(file, fieldnames=[\"amount\", \"description\", \"category\", \"date\"])\n    writer.writeheader()\n    for expense in expenses:\n        writer.writerow(expense)\n    file.close()",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 3
    },
    {
      "id": "2eacacab-2e3b-42b0-9209-2f2d0a85cbdf",
      "cell_type": "code",
      "source": "def add_expense():\n    try:\n        amount = float(input(\"Enter amount: \"))\n    except ValueError:\n        print(\"That is not a valid number. Expense not added.\")\n        return\n\n    description = input(\"Enter description: \")\n    category = input(\"Enter category: \")\n    date = input(\"Enter date (MM/DD/YYYY): \")\n\n    new_expense = {\n        \"amount\": amount,\n        \"description\": description,\n        \"category\": category,\n        \"date\": date\n    }\n    expenses.append(new_expense)\n    save_expenses()\n    print(\"Expense added.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 4
    },
    {
      "id": "00ad0c56-8849-4966-9c51-2b4d893b1f97",
      "cell_type": "code",
      "source": "def view_expenses():\n    if len(expenses) == 0:\n        print(\"No expenses recorded yet.\")\n        return\n\n    count = 1\n    for expense in expenses:\n        print(str(count) + \". $\" + str(expense[\"amount\"]) + \" - \" + expense[\"description\"] +\n              \" (\" + expense[\"category\"] + \") on \" + expense[\"date\"])\n        count = count + 1",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 5
    },
    {
      "id": "ea59ea42-476c-4402-bcb8-9f6995ff9b5b",
      "cell_type": "code",
      "source": "def delete_expense():\n    view_expenses()\n    if len(expenses) == 0:\n        return\n\n    try:\n        choice = int(input(\"Enter the number of the expense to delete: \"))\n        if choice < 1 or choice > len(expenses):\n            print(\"Invalid number.\")\n            return\n        expenses.pop(choice - 1)\n        save_expenses()\n        print(\"Expense deleted.\")\n    except ValueError:\n        print(\"That is not a valid number.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 6
    },
    {
      "id": "fe6b1c88-c0a8-49d0-9374-637b23c88d6e",
      "cell_type": "code",
      "source": "def total_by_category():\n    category = input(\"Enter category to total: \")\n    total = 0\n    for expense in expenses:\n        if expense[\"category\"].lower() == category.lower():\n            total = total + float(expense[\"amount\"])\n    print(\"Total for \" + category + \": $\" + str(total))",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 7
    },
    {
      "id": "3bdbe8da-1e28-4769-a76e-44e01d0417a4",
      "cell_type": "code",
      "source": "def total_all_expenses():\n    total = 0\n    for expense in expenses:\n        total = total + float(expense[\"amount\"])\n    print(\"Total of all expenses: $\" + str(total))",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 8
    },
    {
      "id": "e55a0fcb-bd01-402a-a8c7-e244732a5561",
      "cell_type": "code",
      "source": "def main_menu():\n    load_expenses()\n\n    while True:\n        print(\"\\n--- Simple Expense Tracker ---\")\n        print(\"1. Add expense\")\n        print(\"2. View expenses\")\n        print(\"3. Delete expense\")\n        print(\"4. Total by category\")\n        print(\"5. Total of all expenses\")\n        print(\"6. Exit\")\n\n        choice = input(\"Choose an option (1-6): \")\n\n        if choice == \"1\":\n            add_expense()\n        elif choice == \"2\":\n            view_expenses()\n        elif choice == \"3\":\n            delete_expense()\n        elif choice == \"4\":\n            total_by_category()\n        elif choice == \"5\":\n            total_all_expenses()\n        elif choice == \"6\":\n            print(\"Goodbye!\")\n            break\n        else:\n            print(\"Please enter a number from 1 to 6.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 9
    },
    {
      "id": "18e0a99a-282b-4d27-be6f-939bf53923af",
      "cell_type": "code",
      "source": "main_menu()",
      "metadata": {
        "trusted": true
      },
      "outputs": [
        {
          "name": "stdout",
          "output_type": "stream",
          "text": "No existing expense file found. Starting fresh.\n\n--- Simple Expense Tracker ---\n1. Add expense\n2. View expenses\n3. Delete expense\n4. Total by category\n5. Total of all expenses\n6. Exit\n"
        }
      ],
      "execution_count": null
    }
  ]
}