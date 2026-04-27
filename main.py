import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import datetime
from datetime import timedelta
from collections import defaultdict
import storage
import categorizer
import visualizer

class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Expense Tracker Advanced")
        self.root.geometry("1150x650")
        self.root.configure(bg="#F0F4F8", padx=25, pady=25)
        
        # --- Premium UI Styling ---
        style = ttk.Style()
        if 'clam' in style.theme_names():
            style.theme_use('clam')
            
        style.configure('TFrame', background="#F0F4F8")
        style.configure('DarkFrame.TFrame', background="#2B303A")
        style.configure('Default.TLabel', background="#F0F4F8", font=("Segoe UI", 11), foreground="#333333")
        style.configure('Title.TLabel', background="#F0F4F8", font=("Segoe UI", 22, "bold"), foreground="#1a1a1a")
        
        # KPI styling
        style.configure('KPI.TLabel', font=("Segoe UI", 16, "bold"), foreground="#1a1a1a", background="#F0F4F8")
        style.configure('KPITitle.TLabel', font=("Segoe UI", 10), foreground="#666666", background="#F0F4F8")
        
        # Colorful buttons
        style.configure('Primary.TButton', font=("Segoe UI", 11, "bold"), background="#2196F3", foreground="white", padding=6, borderwidth=0)
        style.map('Primary.TButton', background=[('active', '#1E88E5')])
        
        style.configure('Danger.TButton', font=("Segoe UI", 10, "bold"), background="#EF5350", foreground="white", padding=6, borderwidth=0)
        style.map('Danger.TButton', background=[('active', '#E53935')])
        
        style.configure('Secondary.TButton', font=("Segoe UI", 10, "bold"), background="#78909C", foreground="white", padding=6, borderwidth=0)
        style.map('Secondary.TButton', background=[('active', '#607D8B')])
        
        # Treeview styling
        style.configure('Treeview', font=("Segoe UI", 10), rowheight=28, borderwidth=0)
        style.configure('Treeview.Heading', font=("Segoe UI", 11, "bold"), background="#E0E0E0", foreground="#333")
        
        # --- Variables ---
        self.amount_var = tk.StringVar()
        self.date_var = tk.StringVar(value=datetime.date.today().strftime("%Y-%m-%d"))
        self.desc_var = tk.StringVar()
        self.filter_var = tk.StringVar(value="All Time")
        
        self.canvas_widget = None
        
        # --- UI Setup ---
        self.setup_ui()
        self.refresh_data()
        
    def setup_ui(self):
        # Master container for splitting left and right
        master_frame = ttk.Frame(self.root)
        master_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left Panel Configuration
        left_panel = ttk.Frame(master_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 20))
        
        # Right Panel Configuration
        self.right_panel = ttk.Frame(master_frame)
        self.right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # --- LEFT PANEL CONTENTS ---
        title_lbl = ttk.Label(left_panel, text="Smart Expense Tracker", style='Title.TLabel')
        title_lbl.pack(pady=(0, 20))
        
        # Form Frame
        form_frame = ttk.Frame(left_panel)
        form_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(form_frame, text="Amount ($):", style='Default.TLabel').grid(row=0, column=0, sticky=tk.W, pady=8)
        ttk.Entry(form_frame, textvariable=self.amount_var, width=18, font=("Segoe UI", 11)).grid(row=0, column=1, padx=15, pady=8)
        
        ttk.Label(form_frame, text="Date (YYYY-MM-DD):", style='Default.TLabel').grid(row=1, column=0, sticky=tk.W, pady=8)
        ttk.Entry(form_frame, textvariable=self.date_var, width=18, font=("Segoe UI", 11)).grid(row=1, column=1, padx=15, pady=8)
        
        ttk.Label(form_frame, text="Description:", style='Default.TLabel').grid(row=2, column=0, sticky=tk.W, pady=8)
        desc_entry = ttk.Entry(form_frame, textvariable=self.desc_var, width=35, font=("Segoe UI", 11))
        desc_entry.grid(row=2, column=1, columnspan=2, padx=15, pady=8, sticky=tk.W)
        
        add_btn = ttk.Button(form_frame, text="+ Add Expense", style='Primary.TButton', command=self.add_expense)
        add_btn.grid(row=3, column=0, columnspan=2, pady=15)
        
        # List Frame
        list_frame = ttk.Frame(left_panel)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview (id hidden)
        columns = ("ID", "Date", "Description", "Category", "Amount")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=12, displaycolumns=("Date", "Description", "Category", "Amount"))
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.column("Date", width=90, anchor=tk.W)
        self.tree.column("Description", width=120, anchor=tk.W)
        self.tree.column("Category", width=100, anchor=tk.W)
        self.tree.column("Amount", anchor=tk.E, width=80)
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Action Buttons under list
        action_frame = ttk.Frame(left_panel)
        action_frame.pack(fill=tk.X, pady=(10, 0))
        
        del_btn = ttk.Button(action_frame, text="Remove Selected", style='Danger.TButton', command=self.delete_expense)
        del_btn.pack(side=tk.LEFT)
        
        # --- RIGHT PANEL CONTENTS ---
        # Controls Frame (Filter & Export)
        controls_frame = ttk.Frame(self.right_panel)
        controls_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(controls_frame, text="Timeframe:", style='Default.TLabel').pack(side=tk.LEFT, padx=(0, 10))
        filter_cb = ttk.Combobox(controls_frame, textvariable=self.filter_var, values=["All Time", "This Month", "Last 7 Days"], state="readonly", font=("Segoe UI", 10), width=15)
        filter_cb.pack(side=tk.LEFT)
        filter_cb.bind("<<ComboboxSelected>>", lambda e: self.refresh_data())
        
        export_btn = ttk.Button(controls_frame, text="Export CSV", style='Secondary.TButton', command=self.export_csv)
        export_btn.pack(side=tk.RIGHT)
        
        # KPI Frame
        self.kpi_frame = ttk.Frame(self.right_panel)
        self.kpi_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.lbl_total_val = ttk.Label(self.kpi_frame, text="$0.00", style='KPI.TLabel')
        self.lbl_total_title = ttk.Label(self.kpi_frame, text="TOTAL SPENT", style='KPITitle.TLabel')
        self.lbl_total_val.grid(row=0, column=0, padx=(0, 30), sticky=tk.W)
        self.lbl_total_title.grid(row=1, column=0, padx=(0, 30), sticky=tk.W)
        
        self.lbl_avg_val = ttk.Label(self.kpi_frame, text="$0.00", style='KPI.TLabel')
        self.lbl_avg_title = ttk.Label(self.kpi_frame, text="DAILY AVERAGE", style='KPITitle.TLabel')
        self.lbl_avg_val.grid(row=0, column=1, padx=30, sticky=tk.W)
        self.lbl_avg_title.grid(row=1, column=1, padx=30, sticky=tk.W)

        self.lbl_top_val = ttk.Label(self.kpi_frame, text="-", style='KPI.TLabel')
        self.lbl_top_title = ttk.Label(self.kpi_frame, text="TOP CATEGORY", style='KPITitle.TLabel')
        self.lbl_top_val.grid(row=0, column=2, padx=30, sticky=tk.W)
        self.lbl_top_title.grid(row=1, column=2, padx=30, sticky=tk.W)
        
        # Chart Frame
        self.chart_frame = ttk.Frame(self.right_panel)
        self.chart_frame.pack(fill=tk.BOTH, expand=True)

    def add_expense(self):
        try:
            amount = float(self.amount_var.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric amount.")
            return
            
        date = self.date_var.get().strip()
        desc = self.desc_var.get().strip()
        
        if not date or not desc:
            messagebox.showerror("Invalid Input", "Date and Description must not be empty.")
            return
            
        category = categorizer.predict_category(desc)
        storage.add_expense(amount, date, desc, category)
        
        self.amount_var.set("")
        self.desc_var.set("")
        self.date_var.set(datetime.date.today().strftime("%Y-%m-%d"))
        
        self.refresh_data()

    def delete_expense(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an expense to delete.")
            return
            
        for item in selected:
            values = self.tree.item(item, "values")
            exp_id = values[0]
            storage.delete_expense(exp_id)
            
        self.refresh_data()

    def export_csv(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if filepath:
            success = storage.export_to_csv(filepath)
            if success:
                messagebox.showinfo("Export Successful", f"Data exported successfully to\n{filepath}")
            else:
                messagebox.showerror("Export Failed", "Failed to export data. No expenses found or permission denied.")

    def _get_filtered_expenses(self):
        expenses = storage.load_expenses()
        time_filter = self.filter_var.get()
        
        if time_filter == "All Time":
            return expenses
            
        today = datetime.date.today()
        filtered = []
        
        for exp in expenses:
            try:
                exp_date = datetime.datetime.strptime(exp['date'], "%Y-%m-%d").date()
                if time_filter == "This Month":
                    if exp_date.year == today.year and exp_date.month == today.month:
                        filtered.append(exp)
                elif time_filter == "Last 7 Days":
                    if (today - exp_date).days <= 7 and (today - exp_date).days >= 0:
                        filtered.append(exp)
            except ValueError:
                filtered.append(exp) # fallback if date string malformed
                
        return filtered

    def refresh_data(self):
        expenses = self._get_filtered_expenses()
        
        # 1. Update List
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        for exp in reversed(expenses):
            self.tree.insert("", tk.END, values=(
                exp.get('id', ''),
                exp.get('date', ''),
                exp.get('description', ''),
                exp.get('category', ''),
                f"${float(exp.get('amount', 0)):.2f}"
            ))
            
        # 2. Update KPIs
        total_spent = sum(float(e.get('amount', 0)) for e in expenses)
        self.lbl_total_val.config(text=f"${total_spent:,.2f}")
        
        if len(expenses) > 0:
            dates = []
            categories = defaultdict(float)
            for e in expenses:
                categories[e.get('category', 'Miscellaneous')] += float(e.get('amount', 0))
                try:
                    dates.append(datetime.datetime.strptime(e['date'], "%Y-%m-%d").date())
                except ValueError:
                    pass
            
            # Avg Daily
            if dates:
                days_span = max(1, (max(dates) - min(dates)).days + 1)
                avg_daily = total_spent / days_span
            else:
                avg_daily = total_spent
            self.lbl_avg_val.config(text=f"${avg_daily:,.2f}")
            
            # Top Category
            if categories:
                top_cat = max(categories.items(), key=lambda x: x[1])[0]
                self.lbl_top_val.config(text=top_cat)
            else:
                self.lbl_top_val.config(text="-")
        else:
            self.lbl_avg_val.config(text="$0.00")
            self.lbl_top_val.config(text="-")

        # 3. Update Chart
        if self.canvas_widget:
            self.canvas_widget.destroy()
            
        fig = visualizer.get_summary_figure(expenses)
        if not fig:
            lbl = ttk.Label(self.chart_frame, text="No Data Available for Chart", font=("Segoe UI", 12), style='Default.TLabel')
            lbl.pack(expand=True)
            self.canvas_widget = lbl
            return
            
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        self.canvas_widget = canvas.get_tk_widget()
        self.canvas_widget.pack(fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()
