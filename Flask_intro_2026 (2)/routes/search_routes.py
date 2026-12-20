from flask import Blueprint, render_template, request
from search_algo import SearchVisualizer

search_bp = Blueprint("search", __name__, url_prefix="/works")


@search_bp.route("/search", methods=["GET", "POST"])
def search_view():
    raw_array = "2, 5, 8, 12, 16, 23, 38, 56, 72, 91"
    raw_target = "23"
    algo = "binary"
    index = None
    steps = []
    error = None
    meta = SearchVisualizer.COMPLEXITIES[algo]

    if request.method == "POST":
        raw_array = request.form.get("elements", "").strip()
        raw_target = request.form.get("target", "").strip()
        algo = request.form.get("algorithm", "linear")
        meta = SearchVisualizer.COMPLEXITIES.get(algo, SearchVisualizer.COMPLEXITIES["linear"])

        try:
            arr = [int(x.strip()) for x in raw_array.replace(",", " ").split() if x.strip()]
            target = int(raw_target)
            if not arr:
                raise ValueError("Array cannot be empty.")

            if meta["requires_sorted"] and arr != sorted(arr):
                arr = sorted(arr)
                steps.append(f"Auto-sorted array for {meta['name']}: {arr}")

            dispatch = {
                "linear": SearchVisualizer.linear_search,
                "binary": SearchVisualizer.binary_search,
                "ternary": SearchVisualizer.ternary_search,
                "exponential": SearchVisualizer.exponential_search,
                "interpolation": SearchVisualizer.interpolation_search,
                "jump": SearchVisualizer.jump_search,
            }
            fn = dispatch.get(algo, SearchVisualizer.linear_search)
            idx, algo_steps = fn(arr, target)
            steps.extend(algo_steps)
            index = idx
        except ValueError as exc:
            error = f"Invalid input: {exc}"

    return render_template(
        "search.html",
        raw_array=raw_array,
        raw_target=raw_target,
        algo=algo,
        meta=meta,
        index=index,
        steps=steps,
        error=error,
    )