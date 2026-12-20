from flask import Blueprint, render_template, request
from binary_tree import BinaryTree

binarytree_bp = Blueprint('binarytree', __name__, url_prefix='/works')

# Start with an empty tree (None root)
tree = BinaryTree(None)

def find_node(current_node, key):
    if current_node is None:
        return None
    if str(current_node.value) == str(key):
        return current_node
    left_res = find_node(current_node.left, key)
    if left_res:
        return left_res
    return find_node(current_node.right, key)

@binarytree_bp.route('/binary-tree', methods=['GET', 'POST'])
def binary_tree_view():
    global tree
    message = None
    search_result = None

    if request.method == 'POST':
        action = request.form.get('action')
        key = request.form.get('key', '').strip()
        val = request.form.get('value', '').strip()
        
        if action == 'search':
            if key and tree.root:
                found = tree.search(tree.root, key)
                search_result = f"Node '{key}' found in tree!" if found else f"Node '{key}' not found."
            else:
                message = "Tree is empty or key not provided."
                
        elif action == 'insert_root':
            if val:
                if tree.root is None:
                    tree.root = BinaryTree.Node(val) if hasattr(BinaryTree, 'Node') else __import__('binary_tree').Node(val)
                    message = f"Root node '{val}' created successfully."
                else:
                    message = "Root already exists! Use Insert Left/Right or Reset Tree."
            else:
                message = "Please provide a value for the root node."

        elif action == 'insert_left':
            if key and val:
                if tree.root is None:
                    message = "Tree is empty! Create a root node first."
                else:
                    parent = find_node(tree.root, key)
                    if parent:
                        tree.insert_left(parent, val)
                        message = f"Inserted '{val}' as left child of '{key}'."
                    else:
                        message = f"Parent node '{key}' not found."
            else:
                message = "Please provide both parent key and child value."
                
        elif action == 'insert_right':
            if key and val:
                if tree.root is None:
                    message = "Tree is empty! Create a root node first."
                else:
                    parent = find_node(tree.root, key)
                    if parent:
                        tree.insert_right(parent, val)
                        message = f"Inserted '{val}' as right child of '{key}'."
                    else:
                        message = f"Parent node '{key}' not found."
            else:
                message = "Please provide both parent key and child value."
                
        elif action == 'delete':
            if key and tree.root:
                tree.delete_node(tree.root, key)
                message = f"Attempted deletion of node '{key}'."
            else:
                message = "Tree is empty or key not provided."
                
        elif action == 'reset':
            tree = BinaryTree(None)
            message = "Tree cleared / reset."

    preorder = tree.preorder_traversal(tree.root, "") if tree.root else ""
    inorder = tree.inorder_traversal(tree.root, "") if tree.root else ""
    postorder = tree.postorder_traversal(tree.root, "") if tree.root else ""

    return render_template('binary_tree.html', 
                           tree_obj=tree,
                           preorder=preorder, 
                           inorder=inorder, 
                           postorder=postorder, 
                           message=message, 
                           search_result=search_result)