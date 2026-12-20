from flask import Flask
from routes.main_routes import main_bp
from routes.works_routes import works_bp
from routes.linkedlist_routes import linkedlist_bp
from routes.stack_routes import stack_bp 
from routes.infix_routes import infix_bp
from routes.queue_routes import queue_bp 
from routes.deque_routes import deque_bp
from routes.sorting_routes import sorting_bp
from routes.binarytree_routes import binarytree_bp
from routes.search_routes import search_bp
from routes.graph_routes import graph_bp

app = Flask(__name__)

app.register_blueprint(main_bp)
app.register_blueprint(works_bp)
app.register_blueprint(linkedlist_bp)
app.register_blueprint(stack_bp)
app.register_blueprint(infix_bp)
app.register_blueprint(queue_bp)
app.register_blueprint(deque_bp)
app.register_blueprint(sorting_bp)
app.register_blueprint(binarytree_bp)
app.register_blueprint(search_bp)
app.register_blueprint(graph_bp)

if __name__ == "__main__":
    app.run(debug=True)