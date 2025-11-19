# Expense Tracker CLI

A powerful command-line tool for tracking and managing personal expenses, built with Python and SQLite.

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Features

- **Add Expenses**: Quickly log expenses with description, amount, and category
- **List & Filter**: View expenses with filtering by category
- **Update & Delete**: Modify or remove existing expenses
- **Categories**: Organize expenses into customizable categories
- **Summary Reports**: Get detailed summaries with category breakdowns
- **Visual Charts**: ASCII bar charts for expense distribution
- **Export to CSV**: Export your expense data for further analysis
- **SQLite Database**: Reliable, file-based data storage
- **Beautiful Tables**: Clean, formatted output using tabulate

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd expense-tracker-cli
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Make the script executable (optional, Unix/Linux/Mac)**
   ```bash
   chmod +x expense_tracker.py
   ```

## Usage

### Add an Expense

```bash
python expense_tracker.py add "Grocery shopping" 85.50 --category "Food"
python expense_tracker.py add "Movie ticket" 12.00 --category "Entertainment"
python expense_tracker.py add "Electric bill" 95.30 --category "Utilities" --date "2024-01-15"
```

### List Expenses

```bash
# List all expenses (default: last 20)
python expense_tracker.py list

# Filter by category
python expense_tracker.py list --category "Food"

# Show more results
python expense_tracker.py list --limit 50
```

### Update an Expense

```bash
# Update description
python expense_tracker.py update 1 --description "Updated description"

# Update amount
python expense_tracker.py update 1 --amount 45.99

# Update category
python expense_tracker.py update 1 --category "Food"

# Update multiple fields
python expense_tracker.py update 1 --description "Coffee" --amount 5.50 --category "Food"
```

### Delete an Expense

```bash
python expense_tracker.py delete 1
```

### View Summary

```bash
# Overall summary
python expense_tracker.py summary

# Monthly summary
python expense_tracker.py summary --month 12 --year 2024
```

### Generate Report

```bash
# Detailed report with top expenses
python expense_tracker.py report

# Monthly report
python expense_tracker.py report --month 12 --year 2024

# Report with visual chart
python expense_tracker.py report --chart
python expense_tracker.py report --month 12 --year 2024 --chart
```

### List Categories

```bash
python expense_tracker.py categories
```

### Export to CSV

```bash
# Export all expenses
python expense_tracker.py export all_expenses.csv

# Export specific month
python expense_tracker.py export december_2024.csv --month 12 --year 2024
```

## Project Structure

```
expense-tracker-cli/
├── expense_tracker.py     # Main CLI application
├── src/
│   ├── __init__.py
│   ├── database.py        # Database management
│   ├── expense.py         # Expense CRUD operations
│   ├── report.py          # Report generation and analytics
│   └── export.py          # Data export functionality
├── requirements.txt       # Python dependencies
├── .gitignore
└── README.md
```

## Command Reference

| Command | Description | Example |
|---------|-------------|---------|
| `add` | Add a new expense | `add "Coffee" 4.50 --category "Food"` |
| `list` | List expenses | `list --category "Food" --limit 20` |
| `update` | Update an expense | `update 1 --amount 5.00` |
| `delete` | Delete an expense | `delete 1` |
| `summary` | Show expense summary | `summary --month 12 --year 2024` |
| `report` | Generate detailed report | `report --chart` |
| `categories` | List all categories | `categories` |
| `export` | Export to CSV | `export expenses.csv` |

## Common Categories

Here are some suggested categories to organize your expenses:

- Food & Dining
- Transportation
- Utilities
- Entertainment
- Healthcare
- Shopping
- Housing
- Education
- Travel
- Other

## Examples

### Example Output: List Expenses

```
Recent Expenses
================================================================================
╒══════╤════════════╤═══════════════════════════════════╤═══════════════╤══════════╕
│   ID │ Date       │ Description                       │ Category      │   Amount │
╞══════╪════════════╪═══════════════════════════════════╪═══════════════╪══════════╡
│    5 │ 2024-01-15 │ Grocery shopping                  │ Food          │   $85.50 │
├──────┼────────────┼───────────────────────────────────┼───────────────┼──────────┤
│    4 │ 2024-01-14 │ Movie ticket                      │ Entertainment │   $12.00 │
├──────┼────────────┼───────────────────────────────────┼───────────────┼──────────┤
│    3 │ 2024-01-13 │ Electric bill                     │ Utilities     │   $95.30 │
╘══════╧════════════╧═══════════════════════════════════╧═══════════════╧══════════╛
```

### Example Output: Summary Report

```
============================================================
EXPENSE SUMMARY - January 2024
============================================================

Total Expenses: $542.80
Number of Transactions: 15
Average Transaction: $36.19

Expense by Category:
------------------------------------------------------------
╒═══════════════╤══════════╤═════════╤═════════════╕
│ Category      │   Amount │   Count │ % of Total  │
╞═══════════════╪══════════╪═════════╪═════════════╡
│ Food          │  $215.30 │       8 │ 39.7%       │
├───────────────┼──────────┼─────────┼─────────────┤
│ Utilities     │  $185.50 │       3 │ 34.2%       │
├───────────────┼──────────┼─────────┼─────────────┤
│ Entertainment │   $95.00 │       3 │ 17.5%       │
├───────────────┼──────────┼─────────┼─────────────┤
│ Other         │   $47.00 │       1 │  8.7%       │
╘═══════════════╧══════════╧═════════╧═════════════╛
```

### Example Output: Chart

```
Expense Distribution Chart:
--------------------------------------------------------------------------------
Food            ██████████████████████████████████████████ $215.30
Utilities       ████████████████████████████████ $185.50
Entertainment   ████████████████ $95.00
Other           ████████ $47.00
--------------------------------------------------------------------------------
```

## Data Storage

The application uses SQLite to store all expense data in a file called `expenses.db`. This file is created automatically in the same directory as the script when you add your first expense.

**Database Schema:**

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
```

## Tips & Best Practices

1. **Use Consistent Categories**: Stick to a set of category names to make reporting more meaningful
2. **Add Expenses Regularly**: Log expenses as they occur for better tracking
3. **Review Monthly**: Use the summary and report commands to review your spending monthly
4. **Export for Backup**: Regularly export your data to CSV for backup purposes
5. **Date Format**: Always use YYYY-MM-DD format when specifying dates

## Future Enhancements

- Budget limits and alerts
- Recurring expenses
- Multiple currency support
- Import from bank statements
- Web interface
- Mobile app sync
- Machine learning for category prediction
- Graphical charts (matplotlib)
- Receipt image storage
- Multi-user support

## Troubleshooting

**Database locked error:**
- Close any other instances of the application
- Make sure you have write permissions in the directory

**Module not found:**
- Install dependencies: `pip install -r requirements.txt`

**Permission denied (Unix/Linux):**
- Make script executable: `chmod +x expense_tracker.py`

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## License

MIT License - feel free to use this project for learning and portfolio purposes!

## Author

Built as a portfolio project to demonstrate Python CLI development, database management, and clean code practices.
