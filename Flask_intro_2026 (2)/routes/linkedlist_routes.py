from flask import Blueprint, render_template, request
from linkedlist import LinkedList

linkedlist_bp = Blueprint('linkedlist', __name__, url_prefix='/works')

# Initialize the linked list instance for this module
my_ll = LinkedList()

@linkedlist_bp.route('/linkedlist', methods=['GET', 'POST'])
def linked_list_view():
    message = None
    message_type = "info"  
    
    if request.method == 'POST':
        action = request.form.get('action')
        item = request.form.get('item', '').strip()
        index_val = request.form.get('index', '').strip()

        if action == 'append':
            if item:
                my_ll.append(item)
                message = f"Appended '{item}' to the end."
            else:
                message = "Please enter a value to append."
                message_type = "danger"

        elif action == 'prepend':
            if item:
                my_ll.prepend(item)
                message = f"Prepended '{item}' to the beginning."
            else:
                message = "Please enter a value to prepend."
                message_type = "danger"

        elif action == 'insert':
            if item and index_val.isdigit():
                success, msg = my_ll.insert_at(int(index_val), item)
                message = msg
                message_type = "info" if success else "danger"
            else:
                message = "Please enter both a value and a valid index."
                message_type = "danger"

        elif action == 'delete':
            if item:
                success, msg = my_ll.delete(item)
                message = msg
                message_type = "info" if success else "danger"
            else:
                message = "Please enter a value to delete."
                message_type = "danger"

        elif action == 'pop_head':
            success, msg = my_ll.pop_head()
            message = msg
            message_type = "info" if success else "danger"

        elif action == 'pop_tail':
            success, msg = my_ll.pop_tail()
            message = msg
            message_type = "info" if success else "danger"

        elif action == 'search':
            if item:
                success, msg = my_ll.search(item)
                message = msg
                message_type = "info" if success else "danger"
            else:
                message = "Please enter a value to search."
                message_type = "danger"

        elif action == 'clear':
            success, msg = my_ll.clear()
            message = msg

    items = my_ll.to_list()
    size = my_ll.get_size()

    return render_template('linkedlist.html', items=items, size=size, message=message, message_type=message_type)