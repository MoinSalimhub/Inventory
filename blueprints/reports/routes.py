from flask import render_template, request, jsonify
from flask_login import login_required, current_user
from datetime import datetime
from models import db, Product, Sale, Account
from blueprints.reports import reports_bp

@reports_bp.route('/financial')
@login_required
def financial_reports():
    current_date = datetime.now()
    return render_template('reports/financial/balance_sheet.html', current_date=current_date)

@reports_bp.route('/inventory')
@login_required
def inventory_reports():
    products = Product.query.all()
    total_stock_value = sum(product.stock_value for product in products)
    low_stock_products = [p for p in products if p.is_low_stock]
    
    return render_template('reports/inventory/stock_summary.html', 
                         products=products,
                         total_stock_value=total_stock_value,
                         low_stock_products=low_stock_products)

@reports_bp.route('/sales')
@login_required
def sales_reports():
    sales = Sale.query.all()
    total_sales = sum(sale.total_amount for sale in sales)
    current_date = datetime.now()
    return render_template('reports/sales/sales_summary.html', 
                         sales=sales, 
                         total_sales=total_sales,
                         current_date=current_date)

@reports_bp.route('/income-statement')
@login_required
def income_statement():
    current_date = datetime.now()
    return render_template('reports/financial/income_statement.html', current_date=current_date)