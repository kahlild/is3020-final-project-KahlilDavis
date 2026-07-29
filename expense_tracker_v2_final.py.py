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
      "id": "e84c70e7-3d0f-4fa3-a69c-09c2a3f487f6",
      "cell_type": "code",
      "source": "\"\"\"\nSimple Expense Tracker\nKahlil Davis - IS 3020 W01\n\nSo basically I attempted to create a really simple and easy\ncommand-line application that lets any kind of user log daily expenses,\nor just straight up view them, or literally delete mistakes, and see totals by category or overall!\nI also made sure that all the data is saved to and loaded from expenses.csv so nothing is\nlost between sessions! \n\"\"\"\n\nimport csv\n\nFILENAME = \"expenses.csv\"\nexpenses = []",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 1
    },
    {
      "id": "fa86269b-36f1-4d74-95d0-d2ec4db982d5",
      "cell_type": "code",
      "source": "def load_expenses():\n    \"\"\"Load saved expenses from the CSV file into the expenses list.\"\"\"\n    try:\n        with open(FILENAME, \"r\", newline=\"\") as file:\n            reader = csv.DictReader(file)\n            for row in reader:\n                expenses.append(row)\n        print(\"Loaded \" + str(len(expenses)) + \" saved expense(s).\")\n    except FileNotFoundError:\n        print(\"No existing expense file found. Starting fresh.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 2
    },
    {
      "id": "9da0a5cd-7df2-4ca3-a1ac-00129089bc1a",
      "cell_type": "code",
      "source": "def save_expenses():\n    \"\"\"Write the current expenses list to the CSV file.\"\"\"\n    with open(FILENAME, \"w\", newline=\"\") as file:\n        fieldnames = [\"amount\", \"description\", \"category\", \"date\"]\n        writer = csv.DictWriter(file, fieldnames=fieldnames)\n        writer.writeheader()\n        for expense in expenses:\n            writer.writerow(expense)",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 3
    },
    {
      "id": "fc7edcab-152e-4033-806c-1caf50698e1f",
      "cell_type": "code",
      "source": "def get_valid_amount():\n    \"\"\"Ask the user for a dollar amount and keep asking until it is valid.\"\"\"\n    while True:\n        try:\n            amount = float(input(\"Enter amount: $\"))\n            if amount <= 0:\n                print(\"Amount must be greater than 0. Try again.\")\n                continue\n            return amount\n        except ValueError:\n            print(\"That is not a valid number. Please try again.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 4
    },
    {
      "id": "171d3286-ee11-41eb-b667-d5c2f9ba7ebc",
      "cell_type": "code",
      "source": "def add_expense():\n    \"\"\"Collect one new expense from the user and save it to the file.\"\"\"\n    amount = get_valid_amount()\n    description = input(\"Enter description: \").strip()\n    category = input(\"Enter category: \").strip()\n    date = input(\"Enter date (MM/DD/YYYY): \").strip()\n\n    new_expense = {\n        \"amount\": amount,\n        \"description\": description,\n        \"category\": category,\n        \"date\": date\n    }\n\n    expenses.append(new_expense)\n    save_expenses()\n    print(\"Expense added and saved.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 5
    },
    {
      "id": "b4060af5-fead-41cb-ab50-f55ce97bef32",
      "cell_type": "code",
      "source": "def view_expenses():\n    \"\"\"Display every recorded expense in a numbered, readable list.\"\"\"\n    if len(expenses) == 0:\n        print(\"No expenses recorded yet.\")\n        return\n\n    print(\"\\n{:<4}{:<10}{:<20}{:<15}{:<10}\".format(\"#\", \"Amount\", \"Description\", \"Category\", \"Date\"))\n    print(\"-\" * 59)\n\n    for index, expense in enumerate(expenses, start=1):\n        amount_display = \"${:.2f}\".format(float(expense[\"amount\"]))\n        print(\"{:<4}{:<10}{:<20}{:<15}{:<10}\".format(\n            index,\n            amount_display,\n            expense[\"description\"],\n            expense[\"category\"],\n            expense[\"date\"]\n        ))",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 6
    },
    {
      "id": "17b1749d-d33b-49c2-bd41-87496fba0c35",
      "cell_type": "code",
      "source": "def delete_expense():\n    \"\"\"Let the user remove one expense by its number in the list.\"\"\"\n    view_expenses()\n\n    if len(expenses) == 0:\n        return\n\n    try:\n        choice = int(input(\"Enter the number of the expense to delete: \"))\n\n        if choice < 1 or choice > len(expenses):\n            print(\"Invalid number. Nothing was deleted.\")\n            return\n\n        removed = expenses.pop(choice - 1)\n        save_expenses()\n\n        print(\"Deleted: \" + removed[\"description\"] + \" ($\" + str(removed[\"amount\"]) + \")\")\n\n    except ValueError:\n        print(\"That is not a valid number. Nothing was deleted.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 7
    },
    {
      "id": "5566cf1d-b42a-4a9f-9a00-ae0aff553820",
      "cell_type": "code",
      "source": "def total_by_category():\n    \"\"\"Add up and display the total spent in one category.\"\"\"\n    category = input(\"Enter category to total: \").strip()\n\n    total = 0\n    matches = 0\n\n    for expense in expenses:\n        if expense[\"category\"].lower() == category.lower():\n            total = total + float(expense[\"amount\"])\n            matches = matches + 1\n\n    if matches == 0:\n        print(\"No expenses found in that category.\")\n    else:\n        print(\"Total for \" + category + \": ${:.2f}\".format(total) +\n              \" across \" + str(matches) + \" expense(s).\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 8
    },
    {
      "id": "4f21d506-8523-4fbb-b6bc-a808cba4ebb7",
      "cell_type": "code",
      "source": "def total_all_expenses():\n    \"\"\"Add up and display the total of every recorded expense.\"\"\"\n    if len(expenses) == 0:\n        print(\"No expenses recorded yet.\")\n        return\n\n    total = 0\n\n    for expense in expenses:\n        total = total + float(expense[\"amount\"])\n\n    print(\"Total of all expenses: ${:.2f}\".format(total))",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 9
    },
    {
      "id": "39fc17c1-dc8d-4f4b-9d0e-690c505cef15",
      "cell_type": "code",
      "source": "def monthly_summary():\n    \"\"\"Optional improvement: group expenses by month and show a total for each.\"\"\"\n    if len(expenses) == 0:\n        print(\"No expenses recorded yet.\")\n        return\n\n    monthly_totals = {}\n\n    for expense in expenses:\n        parts = expense[\"date\"].split(\"/\")\n\n        if len(parts) == 3:\n            month = parts[0]\n        else:\n            month = \"Unknown\"\n\n        if month in monthly_totals:\n            monthly_totals[month] += float(expense[\"amount\"])\n        else:\n            monthly_totals[month] = float(expense[\"amount\"])\n\n    print(\"\\nMonthly Summary:\")\n\n    for month in monthly_totals:\n        print(\"Month \" + month + \": ${:.2f}\".format(monthly_totals[month]))",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 10
    },
    {
      "id": "d754cf30-9184-42ba-a13d-4c499de866b6",
      "cell_type": "code",
      "source": "def main_menu():\n    \"\"\"Display the menu, route the user's choice, and repeat until exit.\"\"\"\n    load_expenses()\n\n    while True:\n        print(\"\\n--- Simple Expense Tracker ---\")\n        print(\"1. Add expense\")\n        print(\"2. View expenses\")\n        print(\"3. Delete expense\")\n        print(\"4. Total by category\")\n        print(\"5. Total of all expenses\")\n        print(\"6. Monthly summary\")\n        print(\"7. Exit\")\n\n        choice = input(\"Choose an option (1-7): \")\n\n        if choice == \"1\":\n            add_expense()\n        elif choice == \"2\":\n            view_expenses()\n        elif choice == \"3\":\n            delete_expense()\n        elif choice == \"4\":\n            total_by_category()\n        elif choice == \"5\":\n            total_all_expenses()\n        elif choice == \"6\":\n            monthly_summary()\n        elif choice == \"7\":\n            print(\"Goodbye!\")\n            break\n        else:\n            print(\"Please enter a number from 1 to 7.\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 11
    },
    {
      "id": "176e7a6b-6725-46ee-b567-902f1ddeecb1",
      "cell_type": "code",
      "source": "if __name__ == \"__main__\":\n    main_menu()",
      "metadata": {
        "trusted": true
      },
      "outputs": [
        {
          "name": "stdout",
          "output_type": "stream",
          "text": "Loaded 2 saved expense(s).\n\n--- Simple Expense Tracker ---\n1. Add expense\n2. View expenses\n3. Delete expense\n4. Total by category\n5. Total of all expenses\n6. Monthly summary\n7. Exit\n"
        },
        {
          "output_type": "stream",
          "name": "stdin",
          "text": "Choose an option (1-7):  1\nEnter amount: $ 60\nEnter description:  Gas station\nEnter category:  Snack\nEnter date (MM/DD/YYYY):  07/28/2026\n"
        },
        {
          "name": "stdout",
          "output_type": "stream",
          "text": "Expense added and saved.\n\n--- Simple Expense Tracker ---\n1. Add expense\n2. View expenses\n3. Delete expense\n4. Total by category\n5. Total of all expenses\n6. Monthly summary\n7. Exit\n"
        },
        {
          "output_type": "stream",
          "name": "stdin",
          "text": "Choose an option (1-7):  7\n"
        },
        {
          "name": "stdout",
          "output_type": "stream",
          "text": "Goodbye!\n"
        }
      ],
      "execution_count": 12
    }
  ]
}