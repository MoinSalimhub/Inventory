def setup_database():
    """Initialize the database with default data"""
    try:
        from app import app, db
        from models import User, Category, Account, Supplier
        
        with app.app_context():
            # ... existing code ...
            
            # Create default suppliers
            default_suppliers = [
                {
                    'name': 'Global Electronics Ltd.',
                    'contact_person': 'John Smith',
                    'email': 'john@globalelectronics.com',
                    'phone': '+1-555-0101',
                    'address': '123 Tech Street, Silicon Valley, CA'
                },
                {
                    'name': 'Office Supplies Inc.',
                    'contact_person': 'Sarah Johnson',
                    'email': 'sarah@officesupplies.com',
                    'phone': '+1-555-0102',
                    'address': '456 Business Ave, New York, NY'
                },
                {
                    'name': 'Fashion Wholesalers',
                    'contact_person': 'Mike Davis',
                    'email': 'mike@fashionwholesale.com',
                    'phone': '+1-555-0103',
                    'address': '789 Fashion Blvd, Los Angeles, CA'
                }
            ]
            
            for supplier_data in default_suppliers:
                if not Supplier.query.filter_by(name=supplier_data['name']).first():
                    supplier = Supplier(
                        name=supplier_data['name'],
                        contact_person=supplier_data['contact_person'],
                        email=supplier_data['email'],
                        phone=supplier_data['phone'],
                        address=supplier_data['address']
                    )
                    db.session.add(supplier)
            print("✓ Default suppliers created")
            
            db.session.commit()
            print("✓ Database setup completed successfully!")
            
    except Exception as e:
        print(f"✗ Database setup failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)