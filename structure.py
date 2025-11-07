import os
import sys

def create_structure():
    """Create the complete directory structure for the Accounting & Inventory App"""
    
    # Define the base directory
    base_dir = "accounting_inventory_app"
    
    # Define the complete directory structure
    structure = {
        '': [
            'app.py',
            'config.py', 
            'models.py',
            'forms.py',
            'requirements.txt',
            'setup.py',
            '.env',
            '.gitignore',
            'README.md'
        ],
        
        'static/css': [
            'style.css',
            'dashboard.css',
            'reports.css'
        ],
        
        'static/js': [
            'main.js',
            'dashboard.js',
            'inventory.js',
            'accounting.js',
            'reports.js'
        ],
        
        'static/images': [
            'logo.png',
            'favicon.ico',
            'placeholder-product.png'
        ],
        
        'static/vendors/bootstrap': [],
        'static/vendors/fontawesome': [],
        'static/vendors/chart.js': [],
        
        'templates/layout': [
            'header.html',
            'sidebar.html',
            'footer.html',
            'navigation.html'
        ],
        
        'templates/auth': [
            'login.html',
            'register.html',
            'forgot_password.html',
            'profile.html'
        ],
        
        'templates/dashboard/widgets': [
            'stats_cards.html',
            'recent_activities.html',
            'low_stock_alerts.html'
        ],
        
        'templates/dashboard/charts': [
            'sales_chart.html',
            'inventory_chart.html'
        ],
        
        'templates/dashboard': [
            'index.html'
        ],
        
        'templates/inventory/products': [
            'list.html',
            'view.html',
            'add.html',
            'edit.html',
            '_product_card.html'
        ],
        
        'templates/inventory/categories': [
            'list.html',
            'add.html',
            'edit.html'
        ],
        
        'templates/inventory/suppliers': [
            'list.html',
            'view.html',
            'add.html',
            'edit.html'
        ],
        
        'templates/inventory/stock': [
            'movements.html',
            'adjustments.html',
            'transfer.html',
            'receiving.html'
        ],
        
        'templates/inventory/purchase_orders': [
            'list.html',
            'view.html',
            'create.html',
            'edit.html',
            '_po_items.html'
        ],
        
        'templates/accounting/customers': [
            'list.html',
            'view.html',
            'add.html',
            'edit.html',
            'statements.html'
        ],
        
        'templates/accounting/sales': [
            'list.html',
            'view.html',
            'create.html',
            'edit.html',
            'invoice.html'
        ],
        
        'templates/accounting/purchases': [
            'list.html',
            'view.html',
            'create.html',
            'edit.html'
        ],
        
        'templates/accounting/chart_of_accounts': [
            'list.html',
            'add.html',
            'edit.html'
        ],
        
        'templates/accounting/journal_entries': [
            'list.html',
            'view.html',
            'create.html',
            'edit.html'
        ],
        
        'templates/accounting/expenses': [
            'list.html',
            'add.html',
            'edit.html'
        ],
        
        'templates/reports/financial': [
            'balance_sheet.html',
            'income_statement.html',
            'cash_flow.html',
            'trial_balance.html',
            'general_ledger.html'
        ],
        
        'templates/reports/inventory': [
            'stock_summary.html',
            'inventory_valuation.html',
            'stock_movement.html',
            'low_stock.html',
            'reorder_report.html'
        ],
        
        'templates/reports/sales': [
            'sales_summary.html',
            'sales_by_product.html',
            'sales_by_customer.html',
            'sales_trends.html'
        ],
        
        'templates/reports/purchases': [
            'purchase_summary.html',
            'purchase_by_supplier.html',
            'purchase_trends.html'
        ],
        
        'templates/reports/templates': [
            'report_base.html',
            'print_layout.html',
            'export_options.html'
        ],
        
        'templates/components/forms': [
            'form_fields.html',
            'search_filter.html',
            'pagination.html'
        ],
        
        'templates/components/tables': [
            'data_table.html',
            'action_buttons.html',
            'status_badges.html'
        ],
        
        'templates/components/modals': [
            'confirm_delete.html',
            'quick_add.html',
            'view_details.html'
        ],
        
        'templates/components/cards': [
            'stat_card.html',
            'info_card.html',
            'chart_card.html'
        ],
        
        'templates/errors': [
            '404.html',
            '500.html',
            '403.html',
            'maintenance.html'
        ],
        
        'blueprints/auth': [
            '__init__.py',
            'routes.py',
            'utils.py'
        ],
        
        'blueprints/inventory': [
            '__init__.py',
            'routes.py',
            'products_routes.py',
            'categories_routes.py',
            'suppliers_routes.py',
            'stock_routes.py',
            'purchase_routes.py'
        ],
        
        'blueprints/accounting': [
            '__init__.py',
            'routes.py',
            'customers_routes.py',
            'sales_routes.py',
            'purchases_routes.py',
            'accounts_routes.py',
            'journal_routes.py',
            'expenses_routes.py'
        ],
        
        'blueprints/reports': [
            '__init__.py',
            'routes.py',
            'financial_reports.py',
            'inventory_reports.py',
            'sales_reports.py',
            'purchase_reports.py'
        ],
        
        'blueprints/api/v1': [
            '__init__.py',
            'inventory.py',
            'accounting.py',
            'reports.py'
        ],
        
        'blueprints/api': [
            '__init__.py',
            'utils.py'
        ],
        
        'blueprints': [
            '__init__.py'
        ],
        
        'utils': [
            '__init__.py',
            'helpers.py',
            'validators.py',
            'calculations.py',
            'export_utils.py',
            'report_utils.py',
            'security.py'
        ],
        
        'migrations/versions': [],
        'migrations': [
            'env.py',
            'script.py.mako'
        ],
        
        'tests/fixtures/sample_images': [],
        'tests/fixtures': [
            'test_data.json'
        ],
        
        'tests': [
            '__init__.py',
            'conftest.py',
            'test_models.py',
            'test_auth.py',
            'test_inventory.py',
            'test_accounting.py',
            'test_reports.py'
        ],
        
        'docs/user_guide': [
            'getting_started.md',
            'inventory_management.md',
            'accounting_guide.md',
            'reporting_guide.md'
        ],
        
        'docs/api_documentation': [
            'inventory_api.md',
            'accounting_api.md',
            'reports_api.md'
        ],
        
        'docs/deployment': [
            'production_setup.md',
            'nginx_config.conf',
            'gunicorn_config.py'
        ],
        
        'instance/uploads/product_images': [],
        'instance/uploads/documents': [],
        'instance/uploads/exports': [],
        'instance/uploads': [],
        'instance': [
            'config.py',
            'database.db'
        ],
        
        'scripts': [
            'backup_database.py',
            'import_data.py',
            'export_data.py',
            'cleanup_old_data.py',
            'generate_sample_data.py'
        ],
        
        'logs': [
            'app.log',
            'error.log',
            'audit.log'
        ]
    }
    
    # Create base directory
    os.makedirs(base_dir, exist_ok=True)
    print(f"📁 Created base directory: {base_dir}")
    
    # Create all directories and files
    for directory, files in structure.items():
        # Create directory path
        dir_path = os.path.join(base_dir, directory)
        
        # Create directory if it doesn't exist
        if directory:  # Skip empty string (base dir already created)
            os.makedirs(dir_path, exist_ok=True)
            print(f"📁 Created directory: {dir_path}")
        
        # Create files in the directory
        for file in files:
            file_path = os.path.join(base_dir, directory, file)
            
            # Create empty file
            with open(file_path, 'w', encoding='utf-8') as f:
                # Add basic content for certain file types
                if file.endswith('.py'):
                    f.write('"""Module docstring"""\n\n')
                elif file.endswith('.html'):
                    f.write('<!-- Template file -->\n')
                elif file.endswith('.css'):
                    f.write('/* CSS file */\n')
                elif file.endswith('.js'):
                    f.write('// JavaScript file\n')
                elif file.endswith('.md'):
                    f.write('# Documentation\n\n')
                # For empty files, just create them
                pass
            
            print(f"📄 Created file: {file_path}")
    
    # Create additional empty __init__.py files that might be needed
    additional_init_files = [
        'static/__init__.py',
        'templates/__init__.py',
        'templates/dashboard/__init__.py',
        'templates/inventory/__init__.py',
        'templates/accounting/__init__.py',
        'templates/reports/__init__.py',
        'templates/components/__init__.py',
        'docs/__init__.py',
        'logs/__init__.py',
        'scripts/__init__.py'
    ]
    
    for init_file in additional_init_files:
        file_path = os.path.join(base_dir, init_file)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write('')
        print(f"📄 Created file: {file_path}")
    
    print(f"\n✅ Project structure created successfully!")
    print(f"📁 Location: {os.path.abspath(base_dir)}")
    print(f"\n📋 Next steps:")
    print(f"   1. cd {base_dir}")
    print(f"   2. Set up virtual environment: python -m venv venv")
    print(f"   3. Activate virtual environment")
    print(f"   4. Install dependencies: pip install -r requirements.txt")
    print(f"   5. Run setup: python setup.py")

def create_requirements_txt():
    """Create a basic requirements.txt file"""
    requirements_content = """Flask==2.3.3
Flask-SQLAlchemy==3.0.5
Flask-WTF==1.1.1
Flask-Login==0.6.3
Flask-Migrate==4.0.5
Werkzeug==2.3.7
Jinja2==3.1.2
WTForms==3.0.1
SQLAlchemy==2.0.23
python-dotenv==1.0.0
email-validator==2.1.0
reportlab==4.0.4
openpyxl==3.1.2
chardet==5.2.0
"""

    with open(os.path.join("accounting_inventory_app", "requirements.txt"), 'w') as f:
        f.write(requirements_content)
    print("📄 Created requirements.txt with dependencies")

def create_gitignore():
    """Create a .gitignore file"""
    gitignore_content = """# Flask
instance/
.webassets-cache

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Database
*.db
*.sqlite3

# Instance
instance/uploads/

# Environment variables
.env
"""

    with open(os.path.join("accounting_inventory_app", ".gitignore"), 'w') as f:
        f.write(gitignore_content)
    print("📄 Created .gitignore file")

def create_readme():
    """Create a basic README.md file"""
    readme_content = """# Accounting & Inventory Management System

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
   - Windows: `venv\\Scripts\\activate`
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
"""

    with open(os.path.join("accounting_inventory_app", "README.md"), 'w') as f:
        f.write(readme_content)
    print("📄 Created README.md file")

if __name__ == "__main__":
    print("🚀 Creating Accounting & Inventory App Structure...")
    print("=" * 50)
    
    create_structure()
    create_requirements_txt()
    create_gitignore()
    create_readme()
    
    print("\n" + "=" * 50)
    print("🎉 Project structure completed!")
    print(f"📁 Total structure size: {len(structure)} directories")