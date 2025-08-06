
def personal_budget_tracker():
    print("==== Personal Budget Tracker ====")

    # Step 1: Accept user income
    income = float(input("Enter your monthly income: $"))

    # Step 2: Allow user to enter a saving goal
    saving_goal = float(input("Enter your monthly saving goal: $"))

    # Step 3: Input expenses
    expenses = {}
    while True:
        category = input("Enter an expense category (or type 'done' to finish): ")
        if category.lower() == 'done':
            break
        amount = float(input(f"Enter amount for {category}: $"))
        expenses[category] = expenses.get(category, 0) + amount

    # Step 4: Calculate total expenses and remaining balance
    total_expenses = sum(expenses.values())
    remaining_balance = income - total_expenses

    # Step 5: Display summary
    print("\n==== Budget Summary ====")
    print(f"Total Income: ${income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Balance: ${remaining_balance:.2f}")

    # Step 6: Warning if expenses exceed income
    if total_expenses > income:
        print("⚠️ Warning: Your expenses exceed your income!")

    # Step 7: Display percentage of each category
    print("\nExpense Breakdown:")
    for category, amount in expenses.items():
        percentage = (amount / income) * 100
        print(f"{category}: ${amount:.2f} ({percentage:.2f}%)")

    # Step 8: Check saving goal
    print("\n==== Saving Goal ====")
    if remaining_balance >= saving_goal:
        print(f"✅ Congratulations! You met your saving goal of ${saving_goal:.2f}.")
    else:
        shortfall = saving_goal - remaining_balance
        print(f"❌ You did not meet your saving goal. You are short by ${shortfall:.2f}.")

    print("\nThank you for using Personal Budget Tracker!")


# Run the program
personal_budget_tracker()
