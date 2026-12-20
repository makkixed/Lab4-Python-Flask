from flask import Blueprint, render_template, request
from infix_postfix import InfixPostfixConverter

infix_bp = Blueprint('infix', __name__, url_prefix='/works')

@infix_bp.route('/infix-to-postfix', methods=['GET', 'POST'])
def infix_to_postfix_view():
    result = None
    steps = []
    expression = ""
    error = None

    if request.method == 'POST':
        expression = request.form.get('expression', '').strip()
        if expression:
            try:
                converter = InfixPostfixConverter(expression)
                result, steps = converter.convert()
            except Exception as e:
                error = f"An error occurred during conversion: {str(e)}"
        else:
            error = "Please enter a valid infix expression."

    return render_template('infix_postfix.html', result=result, steps=steps, expression=expression, error=error)