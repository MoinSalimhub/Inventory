# Accounting & Inventory Management System

A comprehensive web application for managing accounting and inventory operations.

## Features

### Inventory Management
- Product catalog management
- Stock tracking and movements
- Purchase orders
- Supplier management
- Categories and product organization

### Accounting
- Customer management
- Sales and invoicing
- Purchase tracking
- Chart of accounts
- Journal entries
- Expense tracking

### Reporting
- Financial statements
- Inventory reports
- Sales analytics
- Purchase summaries

## Installation

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set up environment variables in `.env`
6. Run setup: `python setup.py`
7. Start development server: `flask run`

## Configuration

Copy `.env.example` to `.env` and configure:
- Database URL
- Secret key
- Email settings
- Other application settings

## Development

- Run tests: `pytest`
- Create migrations: `flask db migrate`
- Apply migrations: `flask db upgrade`

## License

MIT License
