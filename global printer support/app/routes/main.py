from flask import Blueprint, render_template, request, flash, redirect, url_for

main = Blueprint('main', __name__)

BRANDS = {
    'hp': {
        'name': 'HP',
        'logo': 'https://www.hp.com/h20195/v2/getpdf.aspx/hp-logo.png',
        'color': 'blue'
    },
    'canon': {
        'name': 'Canon',
        'logo': 'https://logo.clearbit.com/canon.com',
        'color': 'red'
    },
    'epson': {
        'name': 'Epson',
        'logo': 'https://logo.clearbit.com/epson.com',
        'color': 'cyan'
    },
    'brother': {
        'name': 'Brother',
        'logo': 'https://logo.clearbit.com/brother.com',
        'color': 'gray'
    }
}

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/hp')
def hp():
    brand = BRANDS['hp']
    return render_template('brands/brand.html', brand=brand['name'], logo=brand['logo'])

@main.route('/canon')
def canon():
    brand = BRANDS['canon']
    return render_template('brands/brand.html', brand=brand['name'], logo=brand['logo'])

@main.route('/epson')
def epson():
    brand = BRANDS['epson']
    return render_template('brands/brand.html', brand=brand['name'], logo=brand['logo'])

@main.route('/brother')
def brother():
    brand = BRANDS['brother']
    return render_template('brands/brand.html', brand=brand['name'], logo=brand['logo'])

@main.route('/submit-ticket', methods=['POST'])
def submit_ticket():
    name = request.form.get('name')
    phone = request.form.get('phone')
    email = request.form.get('email')
    brand = request.form.get('brand')
    printer_model = request.form.get('printer_model')
    computer_model = request.form.get('computer_model')
    issue_type = request.form.get('issue_type')
    description = request.form.get('description')

    flash(f'Thank you {name}! Your {brand} support ticket has been submitted. We will contact you at {email} shortly.', 'success')
    return redirect(url_for('main.index'))