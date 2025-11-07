from flask import render_template, request, jsonify, flash, redirect, url_for
from flask_login import login_required, current_user
from models import db, Product, Category, Supplier, StockMovement
from forms import ProductForm,SupplierForm
from blueprints.inventory import inventory_bp

@inventory_bp.route('/products')
@login_required
def products():
    products = Product.query.all()
    return render_template('inventory/products/list.html', products=products)

@inventory_bp.route('/products/add', methods=['GET', 'POST'])
@login_required
def add_product():
    form = ProductForm()
    # Populate category and supplier choices
    form.category_id.choices = [(c.id, c.name) for c in Category.query.all()]
    form.supplier_id.choices = [(s.id, s.name) for s in Supplier.query.all()]
    
    if form.validate_on_submit():
        product = Product(
            sku=form.sku.data,
            name=form.name.data,
            description=form.description.data,
            category_id=form.category_id.data,
            supplier_id=form.supplier_id.data,
            cost_price=form.cost_price.data,
            selling_price=form.selling_price.data,
            current_stock=form.current_stock.data,
            min_stock_level=form.min_stock_level.data,
            max_stock_level=form.max_stock_level.data,
            unit=form.unit.data
        )
        db.session.add(product)
        db.session.commit()
        flash('Product added successfully!', 'success')
        return redirect(url_for('inventory.products'))
    
    return render_template('inventory/products/add.html', form=form)

@inventory_bp.route('/categories')
@login_required
def categories():
    categories = Category.query.all()
    return render_template('inventory/categories/list.html', categories=categories)

@inventory_bp.route('/suppliers')
@login_required
def suppliers():
    suppliers = Supplier.query.all()
    return render_template('inventory/suppliers/list.html', suppliers=suppliers)

@inventory_bp.route('/suppliers/add', methods=['GET', 'POST'])
@login_required
def add_supplier():
    form = SupplierForm()
    
    if form.validate_on_submit():
        supplier = Supplier(
            name=form.name.data,
            contact_person=form.contact_person.data,
            email=form.email.data,
            phone=form.phone.data,
            address=form.address.data,
            tax_id=form.tax_id.data
        )
        db.session.add(supplier)
        db.session.commit()
        flash('Supplier added successfully!', 'success')
        return redirect(url_for('inventory.suppliers'))
    
    return render_template('inventory/suppliers/add.html', form=form)

@inventory_bp.route('/suppliers/<int:supplier_id>')
@login_required
def view_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    return render_template('inventory/suppliers/view.html', supplier=supplier)

@inventory_bp.route('/suppliers/<int:supplier_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    form = SupplierForm(obj=supplier)
    
    if form.validate_on_submit():
        supplier.name = form.name.data
        supplier.contact_person = form.contact_person.data
        supplier.email = form.email.data
        supplier.phone = form.phone.data
        supplier.address = form.address.data
        supplier.tax_id = form.tax_id.data
        
        db.session.commit()
        flash('Supplier updated successfully!', 'success')
        return redirect(url_for('inventory.view_supplier', supplier_id=supplier.id))
    
    return render_template('inventory/suppliers/edit.html', form=form, supplier=supplier)

@inventory_bp.route('/suppliers/<int:supplier_id>/delete', methods=['POST'])
@login_required
def delete_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    
    # Check if supplier has products
    if supplier.products:
        flash('Cannot delete supplier with associated products!', 'danger')
        return redirect(url_for('inventory.suppliers'))
    
    db.session.delete(supplier)
    db.session.commit()
    flash('Supplier deleted successfully!', 'success')
    return redirect(url_for('inventory.suppliers'))
    
@inventory_bp.route('/stock-movements')
@login_required
def stock_movements():
    movements = StockMovement.query.order_by(StockMovement.created_at.desc()).all()
    return render_template('inventory/stock/movements.html', movements=movements)