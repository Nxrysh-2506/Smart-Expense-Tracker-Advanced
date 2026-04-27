CATEGORY_KEYWORDS = {
    'Food': ['food', 'restaurant', 'mcdonalds', 'kfc', 'pizza', 'burger', 'swiggy', 'zomato', 'grocery', 'supermarket', 'mart', 'coffee', 'cafe'],
    'Travel': ['travel', 'uber', 'ola', 'taxi', 'cab', 'flight', 'train', 'bus', 'fuel', 'petrol', 'diesel', 'metro', 'auto'],
    'Shopping': ['shopping', 'amazon', 'flipkart', 'clothes', 'shoes', 'mall', 'myntra', 'apparel', 'electronics'],
    'Entertainment': ['movie', 'netflix', 'spotify', 'cinema', 'games', 'steam', 'concert', 'club'],
    'Utilities': ['bill', 'electricity', 'water', 'internet', 'wifi', 'recharge', 'rent', 'maintenance'],
    'Health': ['hospital', 'pharmacy', 'medicine', 'doctor', 'clinic', 'medical', 'gym']
}

def predict_category(description: str) -> str:
    """
    Predicts the category of an expense based on keywords in the description.
    """
    desc_lower = description.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
         if any(keyword in desc_lower for keyword in keywords):
             return category
    return 'Miscellaneous'
