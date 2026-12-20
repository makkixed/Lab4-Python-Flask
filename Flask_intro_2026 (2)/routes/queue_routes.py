from flask import Blueprint, render_template, request
from queue_ds import LinkedListQueue

queue_bp = Blueprint('queue', __name__, url_prefix='/works')
my_queue = LinkedListQueue()

@queue_bp.route('/queue', methods=['GET', 'POST'])
def queue_view():
    message = None
    message_type = "info"

    if request.method == 'POST':
        action = request.form.get('action')
        item = request.form.get('item', '').strip()

        if action == 'enqueue':
            if item:
                success, msg = my_queue.enqueue(item)
                message, message_type = msg, "info" if success else "danger"
            else:
                message, message_type = "Please enter a value to enqueue.", "danger"
        elif action == 'dequeue':
            success, msg = my_queue.dequeue()
            message, message_type = msg, "info" if success else "danger"
        elif action == 'clear':
            success, msg = my_queue.clear()
            message, message_type = msg, "info"

    items = my_queue.to_list()
    return render_template('queue.html', items=items, size=len(items), message=message, message_type=message_type)