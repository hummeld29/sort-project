import random


def generate_data(size):
    return random.sample(range(1, 1000000000), size)


def bubble_sort(data):
    n = len(data)
    comparisons = 0
    swaps = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swaps += 1
    return data, comparisons, swaps


def selection_sort(data):
    n = len(data)
    comparisons = 0
    swaps = 0
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if data[j] < data[min_idx]:
                min_idx = j
        if min_idx != i:
            data[i], data[min_idx] = data[min_idx], data[i]
            swaps += 1
    return data, comparisons, swaps


def insertion_sort(data):
    n = len(data)
    comparisons = 0
    swaps = 0
    for i in range(1, n):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            comparisons += 1
            data[j + 1] = data[j]
            swaps += 1
            j -= 1
        data[j + 1] = key
    return data, comparisons, swaps


def compare_algorithms(data):
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
    }

    results = {}
    for name, algorithm in algorithms.items():
        sorted_data, comparisons, swaps = algorithm(data.copy())
        results[name] = {
            "sorted_data": sorted_data,
            "comparisons": comparisons,
            "swaps": swaps,
        }

    return results


def main():

    size = 20
    data = generate_data(size)
    print(f"Original Data: {data}")

    results = compare_algorithms(data)

    for name, result in results.items():
        print(f"\n{name}:")
        print(f"Sorted Data: {result['sorted_data']}")
        print(f"Comparisons: {result['comparisons']}")
        print(f"Swaps: {result['swaps']}")


if __name__ == "__main__":
    main()
