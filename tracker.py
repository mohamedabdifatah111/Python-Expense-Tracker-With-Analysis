import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

DATA_FILE = 'expenses.csv'

def initialize_file():
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=['Name', 'Category', 'Amount', 'Date'])
        df.to_csv(DATA_FILE, index=False)

def add_expense(name, category, amount):
    # We ensure the date format is consistent for easy analysis later
    date = datetime.now().strftime("%Y-%m-%d")
    new_row = pd.DataFrame([[name, category, amount, date]], 
                            columns=['Name', 'Category', 'Amount', 'Date'])
    
    df = pd.read_csv(DATA_FILE)
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)
    print(f"\n✅ Added {name} (${amount}) to {category}.")

def show_analysis():
    if not os.path.exists(DATA_FILE):
        return
    
    df = pd.read_csv(DATA_FILE)
    if df.empty:
        print("No data to analyze.")
        return

    # Convert Date column to actual datetime objects so pandas understands time
    df['Date'] = pd.to_datetime(df['Date'])
    
    print("\n--- Summary Statistics ---")
    category_totals = df.groupby('Category')['Amount'].sum()
    print(category_totals)

    # Simple visualization
    # 
    category_totals.plot(kind='bar', color='teal')
    plt.title('Spending by Category')
    plt.xlabel('Category')
    plt.ylabel('Amount ($)')
    plt.tight_layout()
    print("\n📊 Close the chart window to return to the menu.")
    plt.show()

def main():
    initialize_file()
    budget = 1000  # Default budget
    
    while True:
        print("\n--- Smart Expense Tracker ---")
        print(f"Current Monthly Budget: ${budget}")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Run Analysis & Charts")
        print("4. Set Budget")
        print("5. Exit")
        
        choice = input("\nSelect an option: ")
        
        if choice == '1':
            name = input("Expense name: ")
            cat = input("Category (Food, Transport, Rent, Utilities, Others): ")
            try:
                amt = float(input("Amount: "))
                add_expense(name, cat, amt)
                
                # Immediate Budget Check
                df = pd.read_csv(DATA_FILE)
                if df['Amount'].sum() > budget:
                    print(f"⚠️  ALERT: You've exceeded your ${budget} budget!")
            except ValueError:
                print("❌ Invalid amount. Use numbers only.")
        
        elif choice == '2':
            df = pd.read_csv(DATA_FILE)
            print("\n", df if not df.empty else "No expenses yet.")
            
        elif choice == '3':
            show_analysis()
            
        elif choice == '4':
            try:
                budget = float(input("Enter new monthly budget: "))
            except ValueError:
                print("Invalid number.")
                
        elif choice == '5':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()