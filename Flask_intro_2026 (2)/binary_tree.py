class Node:
    """A node in a binary tree."""
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


class BinaryTree:
    """A binary tree data structure with traversal, search, and deletion capabilities."""
    def __init__(self, root_value=None):
        self.root = Node(root_value) if root_value is not None else None

    def insert_left(self, current_node, value):
        """Insert a node as the left child of the current node."""
        if current_node is None:
            return
        if current_node.left is None:
            current_node.left = Node(value)
        else:
            new_node = Node(value)
            new_node.left = current_node.left
            current_node.left = new_node

    def insert_right(self, current_node, value):
        """Insert a node as the right child of the current node."""
        if current_node is None:
            return
        if current_node.right is None:
            current_node.right = Node(value)
        else:
            new_node = Node(value)
            new_node.right = current_node.right
            current_node.right = new_node

    def preorder_traversal(self, start, traversal=""):
        """Traverse the tree in preorder (root, left, right)[cite: 114, 118]."""
        if start:
            traversal += (str(start.value) + " ")
            traversal = self.preorder_traversal(start.left, traversal)
            traversal = self.preorder_traversal(start.right, traversal)
        return traversal.strip()

    def inorder_traversal(self, start, traversal=""):
        """Traverse the tree in inorder (left, root, right)[cite: 113, 118]."""
        if start:
            traversal = self.inorder_traversal(start.left, traversal)
            traversal += (str(start.value) + " ")
            traversal = self.inorder_traversal(start.right, traversal)
        return traversal.strip()

    def postorder_traversal(self, start, traversal=""):
        """Traverse the tree in postorder (left, right, root)[cite: 115, 118]."""
        if start:
            traversal = self.postorder_traversal(start.left, traversal)
            traversal = self.postorder_traversal(start.right, traversal)
            traversal += (str(start.value) + " ")
        return traversal.strip()

    def search(self, root, key):
        """Search for a key value in the binary tree."""
        if root is None:
            return False
        if str(root.value) == str(key):
            return True
        return self.search(root.left, key) or self.search(root.right, key)

    def delete_node(self, root, key):
        """Delete a node containing the key from the binary tree."""
        if root is None:
            return None

        if root.left is None and root.right is None:
            if str(root.value) == str(key):
                return None
            return root

        key_node = None
        q = [root]
        target_node = None
        last_node = None

        # Level order traversal to find key node and the deepest/rightmost node
        while q:
            temp = q.pop(0)
            if str(temp.value) == str(key):
                key_node = temp
            if temp.left:
                last_node = temp
                q.append(temp.left)
            if temp.right:
                last_node = temp
                q.append(temp.right)

        if key_node:
            # Find the deepest node value to replace with
            deepest_val = self._get_deepest_and_delete(root)
            key_node.value = deepest_val

        return root

    def _get_deepest_and_delete(self, root):
        """Helper to get and remove the deepest/rightmost node in the tree."""
        if root is None:
            return None
        q = [root]
        deepest = None
        parent = None
        while q:
            temp = q.pop(0)
            deepest = temp
            if temp.left:
                parent = temp
                q.append(temp.left)
            if temp.right:
                parent = temp
                q.append(temp.right)

        if parent:
            if parent.right is deepest:
                parent.right = None
            else:
                parent.left = None
        elif root is deepest:
            self.root = None

        return deepest.value

    def to_dict(self):
        """Convert tree nodes to dictionary format for frontend visualization."""
        def _to_dict_rec(node):
            if not node:
                return None
            return {
                "value": node.value,
                "left": _to_dict_rec(node.left),
                "right": _to_dict_rec(node.right)
            }
        return _to_dict_rec(self.root)