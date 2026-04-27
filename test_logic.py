import storage
import categorizer
import os

def run_tests():
    print("Testing categorizer...")
    assert categorizer.predict_category("uber ride") == "Travel"
    assert categorizer.predict_category("pizza hut") == "Food"
    assert categorizer.predict_category("random stuff") == "Miscellaneous"
    print("Categorizer works!")

    print("Testing storage...")
    if os.path.exists("expenses.json"):
        os.remove("expenses.json")
    
    storage.add_expense(10.5, "2023-01-01", "uber", "Travel")
    expenses = storage.load_expenses()
    assert len(expenses) == 1
    assert expenses[0]["amount"] == 10.5
    print("Storage works!")
    
    # cleanup
    if os.path.exists("expenses.json"):
        os.remove("expenses.json")

if __name__ == "__main__":
    run_tests()
