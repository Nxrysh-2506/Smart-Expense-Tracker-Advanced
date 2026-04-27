import matplotlib.pyplot as plt
from matplotlib.figure import Figure

def get_summary_figure(expenses: list) -> Figure:
    """
    Returns a matplotlib Figure pie chart of expenses.
    Returns None if no data to display.
    """
    categories_totals = {}
    for exp in expenses:
        cat = exp.get('category', 'Miscellaneous')
        try:
            amount = float(exp.get('amount', 0.0))
        except ValueError:
            amount = 0.0
            
        categories_totals[cat] = categories_totals.get(cat, 0) + amount
    
    # Filter out categories with 0 amounts
    categories_totals = {k: v for k, v in categories_totals.items() if v > 0}
    
    if not categories_totals:
        return None
        
    labels = list(categories_totals.keys())
    values = list(categories_totals.values())
    
    fig = Figure(figsize=(5, 4), dpi=100)
    fig.patch.set_facecolor('#F0F4F8')  # match ui background
    ax = fig.add_subplot(111)
    
    wedges, texts, autotexts = ax.pie(
        values, labels=labels, autopct='%1.1f%%', startangle=140, 
        wedgeprops={'linewidth': 1.5, 'edgecolor': 'white'}
    )
    
    for text in autotexts:
        text.set_size(10)
        text.set_weight("bold")
    for text in texts:
        text.set_size(11)
    
    ax.set_title("Expense Summary", fontsize=14, fontweight='bold', pad=20)
    fig.tight_layout()
    return fig
