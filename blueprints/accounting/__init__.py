from flask import Blueprint

accounting_bp = Blueprint('accounting', __name__, url_prefix='/accounting')

from blueprints.accounting import routes