import json
import random
from datetime import datetime, timedelta

def create_samples():
    sample_data = []
    
    categories_and_items = {
        'Food': [('McDonalds', 12.50), ('Pizza Hut', 25.00), ('Groceries', 60.50), ('Coffee Shop', 4.50)],
        'Travel': [('Uber Ride', 15.00), ('Train Ticket', 20.00), ('Petrol', 40.00)],
        'Shopping': [('Amazon', 45.99), ('Clothes', 120.00), ('Shoes', 80.00)],
        'Entertainment': [('Movie Ticket', 15.50), ('Netflix Subscription', 10.99)],
        'Utilities': [('Electricity Bill', 65.00), ('Internet', 50.00)],
        'Health': [('Pharmacy', 22.00), ('Gym Membership', 35.00)]
    }
    
    base_date = datetime.now()
    
    # Generate 15 random expenses over the last 30 days
    for _ in range(15):
        cat = random.choice(list(categories_and_items.keys()))
        item, max_amount = random.choice(categories_and_items[cat])
        
        amount = round(random.uniform(5.0, max_amount), 2)
        days_ago = random.randint(0, 30)
        date_str = (base_date - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        sample_data.append({
            'amount': amount,
            'date': date_str,
            'description': item,
            'category': cat
        })
        
    # Sort by date
    sample_data.sort(key=lambda x: x['date'])
    
    with open('expenses.json', 'w', encoding='utf-8') as f:
        json.dump(sample_data, f, indent=4)
        
    print(f"Successfully generated {len(sample_data)} sample records in 'expenses.json'.")

if __name__ == '__main__':
    create_samples()
