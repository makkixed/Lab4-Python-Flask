from flask import Blueprint, render_template, request

works_bp = Blueprint('works', __name__, url_prefix='/works')

@works_bp.route('/')
def works_index():
    return render_template('works.html')

@works_bp.route('/uppercase', methods=['GET', 'POST'])
def works():
    result = None
    if request.method == 'POST':
        input_string = request.form.get('inputString', '')
        result = input_string.upper()
    return render_template('touppercase.html', result=result)

@works_bp.route('/area/circle', methods=['GET', 'POST'])
def acircle():
    result = None
    error = None
    if request.method == 'POST':
        try:
            radius = float(request.form.get('radius', 0))
            result = 3.14159 * (radius ** 2)
        except ValueError:
            error = "Please enter a valid numeric radius."
    return render_template('circle.html', result=result, error=error)

@works_bp.route('/area/triangle', methods=['GET', 'POST'])
def atriangle():
    result = None
    error = None
    if request.method == 'POST':
        try:
            base = float(request.form.get('base', 0))
            height = float(request.form.get('height', 0))
            result = 0.5 * base * height
        except ValueError:
            error = "Please enter valid numbers for base and height."
    return render_template('triangle.html', result=result, error=error)