"""Expense management operations"""

from datetime import datetime
from tabulate import tabulate


class ExpenseManager:
    """Manages expense CRUD operations"""

    def __init__(self, database):
        self.db = database

    def add_expense(self, description, amount, category='Other', date=None):
        """Add a new expense"""
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')
        else:
            # Validate date format
            try:
                datetime.strptime(date, '%Y-%m-%d')
            except ValueError:
                raise ValueError("Date must be in YYYY-MM-DD format")

        self.db.execute(
            'INSERT INTO expenses (description, amount, category, date) VALUES (?, ?, ?, ?)',
            (description, amount, category, date)
        )

        print(f"✓ Expense added successfully!")
        print(f"  Description: {description}")
        print(f"  Amount: ${amount:.2f}")
        print(f"  Category: {category}")
        print(f"  Date: {date}")

    def list_expenses(self, category=None, limit=20):
        """List expenses with optional filtering"""
        query = 'SELECT * FROM expenses'
        params = []

        if category:
            query += ' WHERE category = ?'
            params.append(category)

        query += ' ORDER BY date DESC, id DESC LIMIT ?'
        params.append(limit)

        expenses = self.db.fetchall(query, params)

        if not expenses:
            print("No expenses found.")
            return

        # Prepare data for tabulate
        headers = ['ID', 'Date', 'Description', 'Category', 'Amount']
        data = []

        for expense in expenses:
            data.append([
                expense['id'],
                expense['date'],
                expense['description'][:40],
                expense['category'],
                f"${expense['amount']:.2f}"
            ])

        print(f"\n{'Recent Expenses' if not category else f'Expenses - {category}'}")
        print("=" * 80)
        print(tabulate(data, headers=headers, tablefmt='grid'))
        print(f"\nShowing {len(expenses)} expense(s)")

    def update_expense(self, expense_id, description=None, amount=None, category=None):
        """Update an existing expense"""
        # Check if expense exists
        expense = self.db.fetchone('SELECT * FROM expenses WHERE id = ?', (expense_id,))
        if not expense:
            raise ValueError(f"Expense with ID {expense_id} not found")

        updates = []
        params = []

        if description:
            updates.append('description = ?')
            params.append(description)

        if amount is not None:
            if amount <= 0:
                raise ValueError("Amount must be greater than 0")
            updates.append('amount = ?')
            params.append(amount)

        if category:
            updates.append('category = ?')
            params.append(category)

        if not updates:
            print("No updates specified")
            return

        params.append(expense_id)
        query = f"UPDATE expenses SET {', '.join(updates)} WHERE id = ?"

        self.db.execute(query, params)
        print(f"✓ Expense {expense_id} updated successfully!")

    def delete_expense(self, expense_id):
        """Delete an expense"""
        expense = self.db.fetchone('SELECT * FROM expenses WHERE id = ?', (expense_id,))
        if not expense:
            raise ValueError(f"Expense with ID {expense_id} not found")

        self.db.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
        print(f"✓ Expense {expense_id} deleted successfully!")

    def list_categories(self):
        """List all unique categories with expense counts"""
        categories = self.db.fetchall('''
            SELECT category, COUNT(*) as count, SUM(amount) as total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
        ''')

        if not categories:
            print("No categories found.")
            return

        headers = ['Category', 'Count', 'Total Amount']
        data = [[c['category'], c['count'], f"${c['total']:.2f}"] for c in categories]

        print("\nCategories Summary")
        print("=" * 60)
        print(tabulate(data, headers=headers, tablefmt='grid'))
