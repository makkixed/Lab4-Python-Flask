class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListQueue:
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def enqueue(self, item):
        new_node = Node(item)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return True, f"Enqueued '{item}' at the tail."

    def dequeue(self):
        if self.is_empty():
            return False, "Queue Underflow: Cannot dequeue from an empty queue."
        removed_data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return True, f"Dequeued '{removed_data}' from the head."

    def clear(self):
        self.head = None
        self.tail = None
        return True, "Queue cleared successfully."

    def to_list(self):
        items = []
        current = self.head
        while current:
            items.append(current.data)
            current = current.next
        return items