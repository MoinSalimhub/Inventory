import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Product, Category, Supplier, Customer, Account, StockMovement, Sale, PurchaseOrder, JournalEntry
from config import Config
from datetime import datetime
import sqlite3

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    
    # Login manager
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    return app

app = create_app()

# Import and register blueprints (will be created in next phases)

# Remove these lines:
# from auth import auth_bp
# from inventory import inventory_bp
# from accounting import accounting_bp
# from reports import reports_bp

# Add this instead:
from blueprints.auth import auth_bp
from blueprints.inventory import inventory_bp
from blueprints.accounting import accounting_bp
from blueprints.reports import reports_bp

app.register_blueprint(auth_bp)
app.register_blueprint(inventory_bp)
app.register_blueprint(accounting_bp)
app.register_blueprint(reports_bp)

# Basic Routes
@app.route('/')
@login_required
def index():
    # Basic dashboard stats
    total_products = Product.query.count()
    low_stock_products = Product.query.filter(Product.current_stock <= Product.min_stock_level).count()
    total_customers = Customer.query.count()
    total_suppliers = Supplier.query.count()
    
    # Recent activities
    recent_sales = Sale.query.order_by(Sale.created_at.desc()).limit(5).all()
    recent_purchases = PurchaseOrder.query.order_by(PurchaseOrder.created_at.desc()).limit(5).all()
    
    return render_template('dashboard/index.html',
                         total_products=total_products,
                         low_stock_products=low_stock_products,
                         total_customers=total_customers,
                         total_suppliers=total_suppliers,
                         recent_sales=recent_sales,
                         recent_purchases=recent_purchases)

@app.route('/dashboard')
@login_required
def dashboard():
    return redirect(url_for('index'))

# Error handlers
@app.errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Create default admin user if not exists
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
            db.session.commit()
            print("Default admin user created: admin/admin123")
    
    app.run(debug=True)