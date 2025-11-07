from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, DecimalField, IntegerField, SelectField, DateField, DateTimeField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError, Optional
from models import User

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=64)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=64)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=64)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already exists. Please choose a different one.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already registered. Please use a different one.')

class ProductForm(FlaskForm):
    sku = StringField('SKU', validators=[DataRequired(), Length(max=50)])
    name = StringField('Product Name', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description')
    category_id = SelectField('Category', coerce=int, validators=[DataRequired()])
    supplier_id = SelectField('Supplier', coerce=int, validators=[DataRequired()])
    cost_price = DecimalField('Cost Price', validators=[DataRequired()])
    selling_price = DecimalField('Selling Price', validators=[DataRequired()])
    current_stock = IntegerField('Current Stock', default=0)
    min_stock_level = IntegerField('Minimum Stock Level', default=10)
    max_stock_level = IntegerField('Maximum Stock Level', default=100)
    unit = StringField('Unit', default='pcs')
    submit = SubmitField('Save Product')

class CustomerForm(FlaskForm):
    name = StringField('Customer Name', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[Optional(), Email(), Length(max=120)])
    phone = StringField('Phone', validators=[Optional(), Length(max=20)])
    address = TextAreaField('Address', validators=[Optional()])
    tax_id = StringField('Tax ID', validators=[Optional(), Length(max=50)])
    credit_limit = DecimalField('Credit Limit', default=0.0)
    submit = SubmitField('Save Customer')

class SaleForm(FlaskForm):
    customer_id = SelectField('Customer', coerce=int, validators=[Optional()])
    sale_date = DateTimeField('Sale Date', validators=[DataRequired()])
    total_amount = DecimalField('Total Amount', validators=[DataRequired()])
    tax_amount = DecimalField('Tax Amount', default=0.0)
    discount_amount = DecimalField('Discount Amount', default=0.0)
    status = SelectField('Status', choices=[
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], validators=[DataRequired()])
    payment_status = SelectField('Payment Status', choices=[
        ('paid', 'Paid'),
        ('unpaid', 'Unpaid'),
        ('partial', 'Partial')
    ], validators=[DataRequired()])
    notes = TextAreaField('Notes')
    submit = SubmitField('Save Sale')

class AccountForm(FlaskForm):
    code = StringField('Account Code', validators=[DataRequired(), Length(max=20)])
    name = StringField('Account Name', validators=[DataRequired(), Length(max=100)])
    account_type = SelectField('Account Type', choices=[
        ('Asset', 'Asset'),
        ('Liability', 'Liability'),
        ('Equity', 'Equity'),
        ('Revenue', 'Revenue'),
        ('Expense', 'Expense')
    ], validators=[DataRequired()])
    normal_balance = SelectField('Normal Balance', choices=[
        ('debit', 'Debit'),
        ('credit', 'Credit')
    ], validators=[DataRequired()])
    description = TextAreaField('Description')
    submit = SubmitField('Save Account')

class JournalEntryForm(FlaskForm):
    entry_date = DateTimeField('Entry Date', validators=[DataRequired()])
    description = TextAreaField('Description', validators=[DataRequired()])
    debit_account_id = SelectField('Debit Account', coerce=int, validators=[DataRequired()])
    credit_account_id = SelectField('Credit Account', coerce=int, validators=[DataRequired()])
    amount = DecimalField('Amount', validators=[DataRequired()])
    reference = StringField('Reference', validators=[Optional(), Length(max=100)])
    submit = SubmitField('Save Journal Entry')
    
class SupplierForm(FlaskForm):
    name = StringField('Supplier Name', validators=[DataRequired(), Length(max=100)])
    contact_person = StringField('Contact Person', validators=[Optional(), Length(max=100)])
    email = StringField('Email', validators=[Optional(), Email(), Length(max=120)])
    phone = StringField('Phone', validators=[Optional(), Length(max=20)])
    address = TextAreaField('Address', validators=[Optional()])
    tax_id = StringField('Tax ID', validators=[Optional(), Length(max=50)])
    submit = SubmitField('Save Supplier')