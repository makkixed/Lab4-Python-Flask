from flask import Blueprint, render_template, request
from stack import Stack

stack_bp = Blueprint('stack', __name__, url_prefix='/works')

# Initialize a global stack instance for demonstration
my_stack = Stack()

@stack_bp.route('/stack', methods=['GET', 'POST'])
def stack_view():
    message = None
    message_type = "info"
    
    if request.method == 'POST':
        action = request.form.get('action')
        item = request.form.get('item', '').strip()

        if action == 'push':
            if item:
                success, msg = my_stack.push(item)
                message = msg
                message_type = "info" if success else "danger"
            else:
                message = "Please enter a value to push."
                message_type = "danger"

        elif action == 'pop':
            success, msg = my_stack.pop()
            message = msg
            message_type = "info" if success else "danger"

        elif action == 'peek':
            success, msg = my_stack.peek()
            message = msg
            message_type = "info" if success else "danger"

        elif action == 'clear':
            success, msg = my_stack.clear()
            message = msg

    items = my_stack.to_list()
    size = my_stack.get_size()

    return render_template('stack.html', items=items, size=size, message=message, message_type=message_type)