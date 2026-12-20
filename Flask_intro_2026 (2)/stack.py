class Stack:
    def __init__(self):
        self.stack = []

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, item):
        self.stack.append(item)
        return True, f"Pushed '{item}' onto the stack."

    def pop(self):
        if not self.is_empty():
            removed = self.stack.pop()
            return True, f"Popped '{removed}' from the stack."
        return False, "Stack Underflow: Cannot pop from an empty stack."

    def peek(self):
        if not self.is_empty():
            return True, f"Top element is '{self.stack[-1]}'."
        return False, "Stack is empty. Nothing to peek."

    def clear(self):
        self.stack.clear()
        return True, "Stack cleared successfully."

    def get_size(self):
        return len(self.stack)

    def to_list(self):
        return list(self.stack)