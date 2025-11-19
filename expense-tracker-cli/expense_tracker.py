#!/usr/bin/env python3
"""
Expense Tracker - A command-line tool for managing personal expenses
"""

import argparse
import sys
from src.database import Database
from src.expense import ExpenseManager
from src.report import ReportGenerator
from src.export import ExportManager


def main():
    parser = argparse.ArgumentParser(
        description='Expense Tracker - Manage your personal expenses',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Add an expense
  python expense_tracker.py add "Coffee" 4.50 --category "Food"

  # List all expenses
  python expense_tracker.py list

  # Show summary
  python expense_tracker.py summary

  # Generate monthly report
  python expense_tracker.py report --month 12 --year 2024

  # Export to CSV
  python expense_tracker.py export expenses.csv
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add expense
    add_parser = subparsers.add_parser('add', help='Add a new expense')
    add_parser.add_argument('description', help='Expense description')
    add_parser.add_argument('amount', type=float, help='Expense amount')
    add_parser.add_argument('--category', default='Other', help='Expense category')
    add_parser.add_argument('--date', help='Expense date (YYYY-MM-DD), defaults to today')

    # List expenses
    list_parser = subparsers.add_parser('list', help='List all expenses')
    list_parser.add_argument('--category', help='Filter by category')
    list_parser.add_argument('--limit', type=int, default=20, help='Number of expenses to show')

    # Update expense
    update_parser = subparsers.add_parser('update', help='Update an expense')
    update_parser.add_argument('id', type=int, help='Expense ID')
    update_parser.add_argument('--description', help='New description')
    update_parser.add_argument('--amount', type=float, help='New amount')
    update_parser.add_argument('--category', help='New category')

    # Delete expense
    delete_parser = subparsers.add_parser('delete', help='Delete an expense')
    delete_parser.add_argument('id', type=int, help='Expense ID to delete')

    # Show summary
    summary_parser = subparsers.add_parser('summary', help='Show expense summary')
    summary_parser.add_argument('--month', type=int, help='Month (1-12)')
    summary_parser.add_argument('--year', type=int, help='Year')

    # Generate report
    report_parser = subparsers.add_parser('report', help='Generate expense report')
    report_parser.add_argument('--month', type=int, help='Month (1-12)')
    report_parser.add_argument('--year', type=int, help='Year')
    report_parser.add_argument('--chart', action='store_true', help='Generate visual chart')

    # List categories
    categories_parser = subparsers.add_parser('categories', help='List all categories')

    # Export data
    export_parser = subparsers.add_parser('export', help='Export expenses to CSV')
    export_parser.add_argument('filename', help='Output CSV filename')
    export_parser.add_argument('--month', type=int, help='Month (1-12)')
    export_parser.add_argument('--year', type=int, help='Year')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Initialize database and managers
    db = Database()
    expense_manager = ExpenseManager(db)
    report_generator = ReportGenerator(db)
    export_manager = ExportManager(db)

    try:
        if args.command == 'add':
            expense_manager.add_expense(
                args.description,
                args.amount,
                args.category,
                args.date
            )

        elif args.command == 'list':
            expense_manager.list_expenses(
                category=args.category,
                limit=args.limit
            )

        elif args.command == 'update':
            expense_manager.update_expense(
                args.id,
                description=args.description,
                amount=args.amount,
                category=args.category
            )

        elif args.command == 'delete':
            expense_manager.delete_expense(args.id)

        elif args.command == 'summary':
            report_generator.show_summary(
                month=args.month,
                year=args.year
            )

        elif args.command == 'report':
            report_generator.generate_report(
                month=args.month,
                year=args.year,
                chart=args.chart
            )

        elif args.command == 'categories':
            expense_manager.list_categories()

        elif args.command == 'export':
            export_manager.export_to_csv(
                args.filename,
                month=args.month,
                year=args.year
            )

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    finally:
        db.close()


if __name__ == '__main__':
    main()
