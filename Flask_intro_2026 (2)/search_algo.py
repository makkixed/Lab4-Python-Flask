import math


class SearchVisualizer:
    COMPLEXITIES = {
        "linear": {
            "name": "Linear Search",
            "best": "O(1)",
            "avg": "O(n)",
            "worst": "O(n)",
            "space": "O(1)",
            "requires_sorted": False,
        },
        "binary": {
            "name": "Binary Search",
            "best": "O(1)",
            "avg": "O(log2 n)",
            "worst": "O(log2 n)",
            "space": "O(1)",
            "requires_sorted": True,
        },
        "ternary": {
            "name": "Ternary Search",
            "best": "O(1)",
            "avg": "O(log3 n)",
            "worst": "O(log3 n)",
            "space": "O(1)",
            "requires_sorted": True,
        },
        "exponential": {
            "name": "Exponential Search",
            "best": "O(1)",
            "avg": "O(log2 n)",
            "worst": "O(log2 n)",
            "space": "O(1)",
            "requires_sorted": True,
        },
        "interpolation": {
            "name": "Interpolation Search",
            "best": "O(1)",
            "avg": "O(log2(log2 n))",
            "worst": "O(n)",
            "space": "O(1)",
            "requires_sorted": True,
        },
        "jump": {
            "name": "Jump Search",
            "best": "O(1)",
            "avg": "O(sqrt(n))",
            "worst": "O(sqrt(n))",
            "space": "O(1)",
            "requires_sorted": True,
        },
    }

    @staticmethod
    def linear_search(arr, target):
        steps = []
        for i, val in enumerate(arr):
            steps.append(f"Step {i + 1}: Compare arr[{i}] = {val} with target {target}")
            if val == target:
                steps.append(f"Found {target} at index {i}.")
                return i, steps
        steps.append(f"Target {target} not found.")
        return -1, steps

    @staticmethod
    def _binary_range(arr, target, low, high, steps, step_num):
        while low <= high:
            step_num += 1
            mid = (low + high) // 2
            steps.append(f"Step {step_num}: range [{low}, {high}], mid={mid} (val={arr[mid]})")
            if arr[mid] == target:
                steps.append(f"Found {target} at index {mid}.")
                return mid, step_num
            if arr[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1, step_num

    @classmethod
    def binary_search(cls, arr, target):
        steps = []
        idx, _ = cls._binary_range(arr, target, 0, len(arr) - 1, steps, 0)
        if idx == -1:
            steps.append(f"Target {target} not found.")
        return idx, steps

    @classmethod
    def ternary_search(cls, arr, target):
        steps = []
        low, high = 0, len(arr) - 1
        step_num = 0
        while low <= high:
            step_num += 1
            mid1 = low + (high - low) // 3
            mid2 = high - (high - low) // 3
            steps.append(
                f"Step {step_num}: [{low}, {high}], mid1={mid1} ({arr[mid1]}), mid2={mid2} ({arr[mid2]})"
            )
            if arr[mid1] == target:
                steps.append(f"Found {target} at index {mid1}.")
                return mid1, steps
            if arr[mid2] == target:
                steps.append(f"Found {target} at index {mid2}.")
                return mid2, steps
            if target < arr[mid1]:
                high = mid1 - 1
            elif target > arr[mid2]:
                low = mid2 + 1
            else:
                low = mid1 + 1
                high = mid2 - 1
        steps.append(f"Target {target} not found.")
        return -1, steps

    @classmethod
    def exponential_search(cls, arr, target):
        steps = []
        n = len(arr)
        if n == 0:
            return -1, ["Array is empty."]
        if arr[0] == target:
            return 0, [f"Found {target} at index 0."]

        i = 1
        step_num = 0
        while i < n and arr[i] <= target:
            step_num += 1
            steps.append(f"Step {step_num}: Galloping check at index {i} (val={arr[i]})")
            i *= 2

        low = i // 2
        high = min(i, n - 1)
        steps.append(f"Binary search window: [{low}, {high}]")
        idx, _ = cls._binary_range(arr, target, low, high, steps, step_num)
        if idx == -1:
            steps.append(f"Target {target} not found.")
        return idx, steps

    @staticmethod
    def interpolation_search(arr, target):
        steps = []
        low, high = 0, len(arr) - 1
        step_num = 0
        while low <= high and arr[low] <= target <= arr[high]:
            step_num += 1
            if low == high:
                steps.append(f"Step {step_num}: Narrowed to index {low} ({arr[low]})")
                if arr[low] == target:
                    return low, steps
                break
            denom = arr[high] - arr[low]
            if denom == 0:
                break
            pos = low + ((target - arr[low]) * (high - low)) // denom
            steps.append(f"Step {step_num}: Estimated pos={pos} (val={arr[pos]})")
            if arr[pos] == target:
                steps.append(f"Found {target} at index {pos}.")
                return pos, steps
            if arr[pos] < target:
                low = pos + 1
            else:
                high = pos - 1
        steps.append(f"Target {target} not found.")
        return -1, steps

    @staticmethod
    def jump_search(arr, target):
        steps = []
        n = len(arr)
        if n == 0:
            return -1, ["Array is empty."]
        step_size = int(math.sqrt(n))
        prev = 0
        step_num = 0

        while prev < n and arr[min(step_size, n) - 1] < target:
            step_num += 1
            steps.append(f"Step {step_num}: Jump block [{prev}, {min(step_size, n) - 1}]")
            prev = step_size
            step_size += int(math.sqrt(n))
            if prev >= n:
                steps.append(f"Target {target} not found.")
                return -1, steps

        for i in range(prev, min(step_size, n)):
            step_num += 1
            steps.append(f"Step {step_num}: Linear check arr[{i}] = {arr[i]}")
            if arr[i] == target:
                steps.append(f"Found {target} at index {i}.")
                return i, steps

        steps.append(f"Target {target} not found.")
        return -1, steps