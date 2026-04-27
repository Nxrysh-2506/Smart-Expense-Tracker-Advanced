# Smart-Expense-Tracker-Advanced
An advanced desktop-based Smart Expense Tracker built with Python and Tkinter. Features automatic expense categorization, a responsive modern UI, data visualization with Matplotlib, time-based filtering, and CSV exporting. Privacy-first with local JSON storage.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-orange?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Analytics-green?style=for-the-badge)

An elegant, advanced desktop application built in Python that helps you track, categorize, and visualize your daily expenses locally without needing an internet connection.

## ✨ Features
- **Smart Categorization:** Automatically predicts the category of an expense based on the item description.
- **Rich User Interface:** Uses advanced Tkinter styling with a premium design, including custom colors and fonts reminiscent of modern web applications.
- **Dynamic Dashboards:** Real-time Key Performance Indicators (KPIs) showing **Total Spent**, **Daily Average**, and **Top Category**.
- **Data Visualization:** Built-in charting via Matplotlib to see a beautifully presented summary of your expenses.
- **Data Management:** Add, delete, and filter expenses effortlessly (All Time, This Month, Last 7 Days).
- **Export Capabilities:** Easily export all your financial records to a CSV file for further analysis.
- **Local Storage:** Privacy-first design; all data is saved securely on your device as a JSON file.

## 🛠️ Project Structure

- `main.py`: The entry point. Handles the Tkinter UI and primary application loop.
- `storage.py`: Manages reading from and writing to `expenses.json` and exporting to CSV.
- `categorizer.py`: Contains logic to automatically determine the expense category from descriptions.
- `visualizer.py`: Configures the Matplotlib charts embedded in the UI.
- `expenses.json`: (Auto-generated) Your local database.

## 🚀 Getting Started

### Prerequisites
Make sure you have Python 3.x installed on your operating system.

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/smart-expense-tracker.git
   cd smart-expense-tracker
   ```

2. **Install requirements**
   ```bash
   pip install matplotlib
   ```
   *(Note: `tkinter`, `datetime`, and `collections` are standard Python libraries)*

3. **Run the application**
   ```bash
   python main.py
   ```

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/yourusername/smart-expense-tracker/issues).

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
