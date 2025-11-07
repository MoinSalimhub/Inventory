from flask import render_template, request, jsonify, flash, redirect, url_for
from flask_login import login_required, current_user
from models import db, Customer, Sale, Account, JournalEntry, SaleItem, Product
from forms import SaleForm, CustomerForm
from datetime import datetime
from blueprints.accounting import accounting_bp

@accounting_bp.route('/customers')
@login_required
def customers():
    customers = Customer.query.all()
    return render_template('accounting/customers/list.html', customers=customers)

@accounting_bp.route('/customers/add', methods=['GET', 'POST'])
@login_required
def add_customer():
    form = CustomerForm()
    
    if form.validate_on_submit():
        customer = Customer(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            address=form.address.data,
            tax_id=form.tax_id.data,
            credit_limit=form.credit_limit.data
        )
        db.session.add(customer)
        db.session.commit()
        flash('Customer added successfully!', 'success')
        return redirect(url_for('accounting.customers'))
    
    return render_template('accounting/customers/add.html', form=form)

@accounting_bp.route('/customers/<int:customer_id>')
@login_required
def view_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    return render_template('accounting/customers/view.html', customer=customer)

@accounting_bp.route('/customers/<int:customer_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    form = CustomerForm(obj=customer)
    
    if form.validate_on_submit():
        customer.name = form.name.data
        customer.email = form.email.data
        customer.phone = form.phone.data
        customer.address = form.address.data
        customer.tax_id = form.tax_id.data
        customer.credit_limit = form.credit_limit.data
        
        db.session.commit()
        flash('Customer updated successfully!', 'success')
        return redirect(url_for('accounting.view_customer', customer_id=customer.id))
    
    return render_template('accounting/customers/edit.html', form=form, customer=customer)

# Sales Routes
@accounting_bp.route('/sales')
@login_required
def sales():
    sales = Sale.query.order_by(Sale.created_at.desc()).all()
    return render_template('accounting/sales/list.html', sales=sales)

@accounting_bp.route('/sales/create', methods=['GET', 'POST'])
@login_required
def create_sale():
    form = SaleForm()
    # Populate customer choices
    form.customer_id.choices = [('', 'Walk-in Customer')] + [(c.id, c.name) for c in Customer.query.all()]
    
    if form.validate_on_submit():
        # Generate invoice number
        today = datetime.now()
        invoice_number = f"INV-{today.strftime('%Y%m%d')}-{Sale.query.count() + 1:04d}"
        
        sale = Sale(
            invoice_number=invoice_number,
            customer_id=form.customer_id.data if form.customer_id.data else None,
            sale_date=form.sale_date.data,
            total_amount=form.total_amount.data,
            tax_amount=form.tax_amount.data,
            discount_amount=form.discount_amount.data,
            status=form.status.data,
            payment_status=form.payment_status.data,
            notes=form.notes.data,
            created_by=current_user.id
        )
        db.session.add(sale)
        db.session.commit()
        flash('Sale created successfully!', 'success')
        return redirect(url_for('accounting.sales'))
    
    # Set default values
    form.sale_date.data = datetime.now()
    form.status.data = 'completed'
    form.payment_status.data = 'paid'
    
    return render_template('accounting/sales/create.html', form=form)

@accounting_bp.route('/sales/<int:sale_id>')
@login_required
def view_sale(sale_id):
    sale = Sale.query.get_or_404(sale_id)
    return render_template('accounting/sales/view.html', sale=sale)

@accounting_bp.route('/sales/<int:sale_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_sale(sale_id):
    sale = Sale.query.get_or_404(sale_id)
    form = SaleForm(obj=sale)
    form.customer_id.choices = [('', 'Walk-in Customer')] + [(c.id, c.name) for c in Customer.query.all()]
    
    if form.validate_on_submit():
        sale.customer_id = form.customer_id.data if form.customer_id.data else None
        sale.sale_date = form.sale_date.data
        sale.total_amount = form.total_amount.data
        sale.tax_amount = form.tax_amount.data
        sale.discount_amount = form.discount_amount.data
        sale.status = form.status.data
        sale.payment_status = form.payment_status.data
        sale.notes = form.notes.data
        
        db.session.commit()
        flash('Sale updated successfully!', 'success')
        return redirect(url_for('accounting.view_sale', sale_id=sale.id))
    
    return render_template('accounting/sales/edit.html', form=form, sale=sale)

@accounting_bp.route('/sales/<int:sale_id>/invoice')
@login_required
def sale_invoice(sale_id):
    sale = Sale.query.get_or_404(sale_id)
    return render_template('accounting/sales/invoice.html', sale=sale)

@accounting_bp.route('/chart-of-accounts')
@login_required
def chart_of_accounts():
    accounts = Account.query.order_by(Account.code).all()
    return render_template('accounting/chart_of_accounts/list.html', accounts=accounts)

@accounting_bp.route('/journal-entries')
@login_required
def journal_entries():
    entries = JournalEntry.query.order_by(JournalEntry.entry_date.desc()).all()
    return render_template('accounting/journal_entries/list.html', entries=entries)

@accounting_bp.route('/purchases')
@login_required
def purchases():
    return render_template('accounting/purchases/list.html')