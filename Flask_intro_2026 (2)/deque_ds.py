class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class LinkedListDeque:
    def __init__(self):
        self.head = None  # Front
        self.tail = None  # Rear

    def is_empty(self):
        return self.head is None

    def add_front(self, item):
        new_node = DNode(item)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        return True, f"Added '{item}' to the front."

    def add_rear(self, item):
        new_node = DNode(item)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        return True, f"Added '{item}' to the rear."

    def remove_front(self):
        if self.is_empty():
            return False, "Deque Underflow: Cannot remove from an empty deque."
        removed_data = self.head.data
        self.head = self.head.next
        if self.head is not None:
            self.head.prev = None
        else:
            self.tail = None
        return True, f"Removed '{removed_data}' from the front."

    def remove_rear(self):
        if self.is_empty():
            return False, "Deque Underflow: Cannot remove from an empty deque."
        removed_data = self.tail.data
        self.tail = self.tail.prev
        if self.tail is not None:
            self.tail.next = None
        else:
            self.head = None
        return True, f"Removed '{removed_data}' from the rear."

    def clear(self):
        self.head = None
        self.tail = None
        return True, "De-Que cleared successfully."

    def to_list(self):
        items = []
        current = self.head
        while current:
            items.append(current.data)
            current = current.next
        return items