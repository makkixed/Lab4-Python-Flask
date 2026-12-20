from flask import Blueprint, render_template, request
from deque_ds import LinkedListDeque

deque_bp = Blueprint('deque', __name__, url_prefix='/works')
my_deque = LinkedListDeque()

@deque_bp.route('/deque', methods=['GET', 'POST'])
def deque_view():
    message = None
    message_type = "info"

    if request.method == 'POST':
        action = request.form.get('action')
        item = request.form.get('item', '').strip()

        if action == 'add_front':
            if item:
                success, msg = my_deque.add_front(item)
                message, message_type = msg, "info" if success else "danger"
            else:
                message, message_type = "Please enter a value to add.", "danger"
        elif action == 'add_rear':
            if item:
                success, msg = my_deque.add_rear(item)
                message, message_type = msg, "info" if success else "danger"
            else:
                message, message_type = "Please enter a value to add.", "danger"
        elif action == 'remove_front':
            success, msg = my_deque.remove_front()
            message, message_type = msg, "info" if success else "danger"
        elif action == 'remove_rear':
            success, msg = my_deque.remove_rear()
            message, message_type = msg, "info" if success else "danger"
        elif action == 'clear':
            success, msg = my_deque.clear()
            message, message_type = msg, "info"

    items = my_deque.to_list()
    return render_template('deque.html', items=items, size=len(items), message=message, message_type=message_type)