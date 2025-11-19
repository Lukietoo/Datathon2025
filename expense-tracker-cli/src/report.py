"""Report generation and analytics"""

from datetime import datetime
from tabulate import tabulate
import sys


class ReportGenerator:
    """Generates various expense reports"""

    def __init__(self, database):
        self.db = database

    def show_summary(self, month=None, year=None):
        """Show expense summary"""
        query = 'SELECT SUM(amount) as total, COUNT(*) as count, AVG(amount) as average FROM expenses'
        params = []

        if month and year:
            query += ' WHERE strftime("%m", date) = ? AND strftime("%Y", date) = ?'
            params.extend([f'{month:02d}', str(year)])
        elif month or year:
            raise ValueError("Both month and year must be specified together")

        result = self.db.fetchone(query, params)

        if not result or result['total'] is None:
            print("No expenses found for the specified period.")
            return

        print("\n" + "=" * 60)
        if month and year:
            print(f"EXPENSE SUMMARY - {datetime(year, month, 1).strftime('%B %Y')}")
        else:
            print("EXPENSE SUMMARY - All Time")
        print("=" * 60)

        print(f"\nTotal Expenses: ${result['total']:.2f}")
        print(f"Number of Transactions: {result['count']}")
        print(f"Average Transaction: ${result['average']:.2f}")

        # Category breakdown
        category_query = '''
            SELECT category, SUM(amount) as total, COUNT(*) as count
            FROM expenses
        '''

        if month and year:
            category_query += ' WHERE strftime("%m", date) = ? AND strftime("%Y", date) = ?'

        category_query += ' GROUP BY category ORDER BY total DESC'

        categories = self.db.fetchall(category_query, params)

        if categories:
            print("\n\nExpense by Category:")
            print("-" * 60)
            headers = ['Category', 'Amount', 'Count', '% of Total']
            data = []

            for cat in categories:
                percentage = (cat['total'] / result['total']) * 100
                data.append([
                    cat['category'],
                    f"${cat['total']:.2f}",
                    cat['count'],
                    f"{percentage:.1f}%"
                ])

            print(tabulate(data, headers=headers, tablefmt='grid'))

        print("=" * 60 + "\n")

    def generate_report(self, month=None, year=None, chart=False):
        """Generate detailed expense report"""
        self.show_summary(month, year)

        # Top expenses
        query = 'SELECT description, amount, category, date FROM expenses'
        params = []

        if month and year:
            query += ' WHERE strftime("%m", date) = ? AND strftime("%Y", date) = ?'
            params.extend([f'{month:02d}', str(year)])

        query += ' ORDER BY amount DESC LIMIT 10'

        top_expenses = self.db.fetchall(query, params)

        if top_expenses:
            print("\nTop 10 Expenses:")
            print("-" * 80)
            headers = ['Description', 'Category', 'Date', 'Amount']
            data = []

            for expense in top_expenses:
                data.append([
                    expense['description'][:30],
                    expense['category'],
                    expense['date'],
                    f"${expense['amount']:.2f}"
                ])

            print(tabulate(data, headers=headers, tablefmt='grid'))

        # Generate ASCII chart if requested
        if chart:
            self._generate_chart(month, year)

    def _generate_chart(self, month=None, year=None):
        """Generate simple ASCII bar chart"""
        query = '''
            SELECT category, SUM(amount) as total
            FROM expenses
        '''
        params = []

        if month and year:
            query += ' WHERE strftime("%m", date) = ? AND strftime("%Y", date) = ?'
            params.extend([f'{month:02d}', str(year)])

        query += ' GROUP BY category ORDER BY total DESC'

        categories = self.db.fetchall(query, params)

        if not categories:
            return

        print("\n\nExpense Distribution Chart:")
        print("-" * 80)

        max_amount = max(cat['total'] for cat in categories)
        max_bar_length = 50

        for cat in categories:
            bar_length = int((cat['total'] / max_amount) * max_bar_length)
            bar = '█' * bar_length
            print(f"{cat['category']:15s} {bar} ${cat['total']:.2f}")

        print("-" * 80 + "\n")
