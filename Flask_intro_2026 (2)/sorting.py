class SortingVisualizer:
    @staticmethod
    def bubble_sort(arr):
        a = list(arr)
        n = len(a)
        steps = [f"Initial array: {a}"]
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
                    swapped = True
                    steps.append(f"Swapped {a[j+1]} and {a[j]} -> {a}")
            if not swapped:
                break
        steps.append(f"Sorted array: {a}")
        return a, steps

    @staticmethod
    def selection_sort(arr):
        a = list(arr)
        n = len(a)
        steps = [f"Initial array: {a}"]
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if a[j] < a[min_idx]:
                    min_idx = j
            if min_idx != i:
                a[i], a[min_idx] = a[min_idx], a[i]
                steps.append(f"Selected minimum, swapped with index {i} -> {a}")
        steps.append(f"Sorted array: {a}")
        return a, steps

    @staticmethod
    def insertion_sort(arr):
        a = list(arr)
        steps = [f"Initial array: {a}"]
        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0 and key < a[j]:
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key
            steps.append(f"Inserted {key} into sorted position -> {a}")
        steps.append(f"Sorted array: {a}")
        return a, steps

    @staticmethod
    def merge_sort(arr):
        a = list(arr)
        steps = [f"Initial array: {a}"]

        def merge_sort_rec(sub_arr):
            if len(sub_arr) > 1:
                mid = len(sub_arr) // 2
                left_half = sub_arr[:mid]
                right_half = sub_arr[mid:]

                merge_sort_rec(left_half)
                merge_sort_rec(right_half)

                i = j = k = 0
                while i < len(left_half) and j < len(right_half):
                    if left_half[i] < right_half[j]:
                        sub_arr[k] = left_half[i]
                        i += 1
                    else:
                        sub_arr[k] = right_half[j]
                        j += 1
                    k += 1

                while i < len(left_half):
                    sub_arr[k] = left_half[i]
                    i += 1
                    k += 1

                while j < len(right_half):
                    sub_arr[k] = right_half[j]
                    j += 1
                    k += 1
                steps.append(f"Merged halves -> {sub_arr}")

        merge_sort_rec(a)
        steps.append(f"Sorted array: {a}")
        return a, steps

    @staticmethod
    def quick_sort(arr):
        a = list(arr)
        steps = [f"Initial array: {a}"]

        def partition(low, high):
            pivot = a[high]
            i = low - 1
            for j in range(low, high):
                if a[j] <= pivot:
                    i += 1
                    a[i], a[j] = a[j], a[i]
            a[i + 1], a[high] = a[high], a[i + 1]
            steps.append(f"Partitioned around pivot {pivot} -> {a}")
            return i + 1

        def quick_sort_rec(low, high):
            if low < high:
                pi = partition(low, high)
                quick_sort_rec(low, pi - 1)
                quick_sort_rec(pi + 1, high)

        if len(a) > 1:
            quick_sort_rec(0, len(a) - 1)
        steps.append(f"Sorted array: {a}")
        return a, steps