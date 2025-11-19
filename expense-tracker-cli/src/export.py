"""Export functionality for expense data"""

import csv


class ExportManager:
    """Handles data export operations"""

    def __init__(self, database):
        self.db = database

    def export_to_csv(self, filename, month=None, year=None):
        """Export expenses to CSV file"""
        query = 'SELECT * FROM expenses'
        params = []

        if month and year:
            query += ' WHERE strftime("%m", date) = ? AND strftime("%Y", date) = ?'
            params.extend([f'{month:02d}', str(year)])
        elif month or year:
            raise ValueError("Both month and year must be specified together")

        query += ' ORDER BY date DESC'

        expenses = self.db.fetchall(query, params)

        if not expenses:
            print("No expenses to export.")
            return

        # Write to CSV
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['id', 'date', 'description', 'category', 'amount', 'created_at']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for expense in expenses:
                writer.writerow(dict(expense))

        print(f"✓ Exported {len(expenses)} expense(s) to {filename}")
