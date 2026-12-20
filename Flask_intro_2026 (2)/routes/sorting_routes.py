from flask import Blueprint, render_template, request
from sorting import SortingVisualizer

sorting_bp = Blueprint('sorting', __name__, url_prefix='/works')

@sorting_bp.route('/sorting', methods=['GET', 'POST'])
def sorting_view():
    result = None
    steps = []
    algo_name = "Bubble Sort"
    raw_input = "4, 3, 7, 1, 5"
    error = None
    complexity_info = {}

    complexities = {
        "bubble": {"best": "O(n)", "avg": "O(n^2)", "worst": "O(n^2)", "space": "O(1)"},
        "selection": {"best": "O(n^2)", "avg": "O(n^2)", "worst": "O(n^2)", "space": "O(1)"},
        "insertion": {"best": "O(n)", "avg": "O(n^2)", "worst": "O(n^2)", "space": "O(1)"},
        "merge": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n log n)", "space": "O(n)"},
        "quick": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n^2)", "space": "O(log n)"}
    }

    if request.method == 'POST':
        raw_input = request.form.get('elements', '').strip()
        algo = request.form.get('algorithm', 'bubble')

        try:
            elements = [int(x.strip()) for x in raw_input.replace(',', ' ').split() if x.strip()]
            if not elements:
                raise ValueError("No valid numbers provided.")

            if algo == 'bubble':
                algo_name = "Bubble Sort"
                result, steps = SortingVisualizer.bubble_sort(elements)
                complexity_info = complexities["bubble"]
            elif algo == 'selection':
                algo_name = "Selection Sort"
                result, steps = SortingVisualizer.selection_sort(elements)
                complexity_info = complexities["selection"]
            elif algo == 'insertion':
                algo_name = "Insertion Sort"
                result, steps = SortingVisualizer.insertion_sort(elements)
                complexity_info = complexities["insertion"]
            elif algo == 'merge':
                algo_name = "Merge Sort"
                result, steps = SortingVisualizer.merge_sort(elements)
                complexity_info = complexities["merge"]
            elif algo == 'quick':
                algo_name = "Quick Sort"
                result, steps = SortingVisualizer.quick_sort(elements)
                complexity_info = complexities["quick"]
        except ValueError as e:
            error = f"Invalid input format: {str(e)}. Please enter numbers separated by commas or spaces."

    return render_template('sorting.html', result=result, steps=steps, algo_name=algo_name, raw_input=raw_input, error=error, complexity_info=complexity_info)