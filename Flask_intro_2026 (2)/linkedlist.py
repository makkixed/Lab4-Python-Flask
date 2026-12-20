class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at(self, index, data):
        if index < 0:
            return False, "Index cannot be negative."
        if index == 0:
            self.prepend(data)
            return True, f"Inserted '{data}' at index 0."
        
        new_node = Node(data)
        current = self.head
        count = 0
        while current and count < index - 1:
            current = current.next
            count += 1

        if not current:
            return False, f"Index {index} is out of bounds."

        new_node.next = current.next
        current.next = new_node
        return True, f"Inserted '{data}' at index {index}."

    def delete(self, data):
        if not self.head:
            return False, "List is empty."
        if self.head.data == data:
            self.head = self.head.next
            return True, f"Deleted '{data}' from the list."

        current = self.head
        while current.next and current.next.data != data:
            current = current.next

        if current.next:
            current.next = current.next.next
            return True, f"Deleted '{data}' from the list."
        
        return False, f"Value '{data}' not found."

    def pop_head(self):
        if not self.head:
            return False, "List is empty."
        removed_val = self.head.data
        self.head = self.head.next
        return True, f"Removed first node ('{removed_val}')."

    def pop_tail(self):
        if not self.head:
            return False, "List is empty."
        if not self.head.next:
            removed_val = self.head.data
            self.head = None
            return True, f"Removed last node ('{removed_val}')."

        current = self.head
        while current.next.next:
            current = current.next
        removed_val = current.next.data
        current.next = None
        return True, f"Removed last node ('{removed_val}')."

    def search(self, data):
        current = self.head
        index = 0
        while current:
            if current.data == data:
                return True, f"Value '{data}' found at index {index}."
            current = current.next
            index += 1
        return False, f"Value '{data}' not found in the list."

    def clear(self):
        self.head = None
        return True, "Cleared the entire linked list."

    def get_size(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result