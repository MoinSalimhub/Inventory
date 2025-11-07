#!/usr/bin/env python3
"""
Setup script for Accounting & Inventory Management System
"""

import os
import sys

def setup_database():
    """Initialize the database with default data"""
    try:
        from app import app, db
        from models import User, Category, Account
        
        with app.app_context():
            # Create all tables
            db.create_all()
            print("✓ Database tables created")
            
            # Create default admin user
            if not User.query.filter_by(username='admin').first():
                admin = User(
                    username='admin',
                    email='admin@inventory.com',
                    first_name='System',
                    last_name='Administrator',
                    role='admin'
                )
                admin.set_password('admin123')
                db.session.add(admin)
                print("✓ Default admin user created (admin/admin123)")
            
            # Create default categories
            default_categories = [
                'Electronics', 'Clothing', 'Books', 'Home & Garden', 
                'Sports', 'Toys', 'Health & Beauty', 'Automotive'
            ]
            
            for cat_name in default_categories:
                if not Category.query.filter_by(name=cat_name).first():
                    category = Category(name=cat_name)
                    db.session.add(category)
            print("✓ Default categories created")
            
            # Create chart of accounts
            default_accounts = [
                # Assets
                {'code': '1001', 'name': 'Cash', 'type': 'Asset', 'normal_balance': 'debit'},
                {'code': '1002', 'name': 'Accounts Receivable', 'type': 'Asset', 'normal_balance': 'debit'},
                {'code': '1003', 'name': 'Inventory', 'type': 'Asset', 'normal_balance': 'debit'},
                {'code': '1004', 'name': 'Equipment', 'type': 'Asset', 'normal_balance': 'debit'},
                
                # Liabilities
                {'code': '2001', 'name': 'Accounts Payable', 'type': 'Liability', 'normal_balance': 'credit'},
                {'code': '2002', 'name': 'Loans Payable', 'type': 'Liability', 'normal_balance': 'credit'},
                
                # Equity
                {'code': '3001', 'name': 'Owner\'s Capital', 'type': 'Equity', 'normal_balance': 'credit'},
                {'code': '3002', 'name': 'Retained Earnings', 'type': 'Equity', 'normal_balance': 'credit'},
                
                # Revenue
                {'code': '4001', 'name': 'Sales Revenue', 'type': 'Revenue', 'normal_balance': 'credit'},
                
                # Expenses
                {'code': '5001', 'name': 'Cost of Goods Sold', 'type': 'Expense', 'normal_balance': 'debit'},
                {'code': '5002', 'name': 'Rent Expense', 'type': 'Expense', 'normal_balance': 'debit'},
                {'code': '5003', 'name': 'Utilities Expense', 'type': 'Expense', 'normal_balance': 'debit'},
                {'code': '5004', 'name': 'Salaries Expense', 'type': 'Expense', 'normal_balance': 'debit'},
            ]
            
            for acc_data in default_accounts:
                if not Account.query.filter_by(code=acc_data['code']).first():
                    account = Account(
                        code=acc_data['code'],
                        name=acc_data['name'],
                        account_type=acc_data['type'],
                        normal_balance=acc_data['normal_balance']
                    )
                    db.session.add(account)
            print("✓ Chart of accounts created")
            
            db.session.commit()
            print("✓ Database setup completed successfully!")
            
    except Exception as e:
        print(f"✗ Database setup failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

def create_directories():
    """Create necessary directories"""
    directories = [
        'static/css',
        'static/js',
        'static/images',
        'templates/auth',
        'templates/dashboard',
        'templates/inventory',
        'templates/accounting',
        'templates/reports',
        'templates/errors',
        'blueprints/auth',
        'blueprints/inventory', 
        'blueprints/accounting',
        'blueprints/reports',
        'blueprints/api/v1',
        'instance'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Directory created: {directory}")

if __name__ == '__main__':
    print("Setting up Accounting & Inventory Management System...")
    print("-" * 50)
    
    create_directories()
    setup_database()
    
    print("-" * 50)
    print("Setup completed! You can now run the application:")
    print("python app.py")
    print("\nDefault login: admin / admin123")