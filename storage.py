import json
import os
import uuid
import csv

DATA_FILE = "expenses.json"

def load_expenses() -> list:
    """Load expenses from the JSON file and attach missing IDs."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            expenses = json.load(f)
            
            # Migration: add IDs to legacy data
            modified = False
            for exp in expenses:
                if 'id' not in exp:
                    exp['id'] = str(uuid.uuid4())
                    modified = True
            
            if modified:
                save_expenses(expenses)
                
            return expenses
    except (json.JSONDecodeError, IOError):
        return []

def save_expenses(expenses: list):
    """Save the expenses list to the JSON file."""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(expenses, f, indent=4)

def add_expense(amount: float, date: str, description: str, category: str):
    """Utility to append a single expense to the store."""
    expenses = load_expenses()
    exp_id = str(uuid.uuid4())
    expenses.append({
        "id": exp_id,
        "amount": amount,
        "date": date,
        "description": description,
        "category": category
    })
    save_expenses(expenses)
    return exp_id

def delete_expense(exp_id: str) -> bool:
    """Delete an expense by ID. Returns True if deleted."""
    expenses = load_expenses()
    original_len = len(expenses)
    expenses = [e for e in expenses if e.get('id') != exp_id]
    if len(expenses) < original_len:
        save_expenses(expenses)
        return True
    return False

def export_to_csv(filepath: str) -> bool:
    """Exports all expenses to a CSV file."""
    expenses = load_expenses()
    if not expenses:
        return False
        
    try:
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Date', 'Description', 'Category', 'Amount', 'ID']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for exp in expenses:
                writer.writerow({
                    'Date': exp.get('date', ''),
                    'Description': exp.get('description', ''),
                    'Category': exp.get('category', ''),
                    'Amount': f"${float(exp.get('amount', 0)):.2f}",
                    'ID': exp.get('id', '')
                })
        return True
    except Exception:
        return False
