import random

def generate_data(size):
    choice = input("want to input data? (y/n): ")
    if choice == "y":
        data = []
        print("Enter data:")
        for _ in range(size):
            data.append(int(input()))
        return data
    else:
        return random.sample(range(1, 100), size)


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
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    for i in range(1, n):
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                j -= 1
            else:
                break
    return arr, comparisons, swaps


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
    while True:
        size = input("how manny data numbers you want or exit if you quit, click how many nums you have if you have your own data: ")
        if size.lower() == 'exit':
            print("Exiting the program.")
            return
        if int(size) <= 0:
            print("Please enter a positive integer for the size.")
            continue
        if int(size) >= 100:
            print("Please enter a size less than or equal to 100.")
            continue
        else:
            size = int(size)
            data = generate_data(size)
            print(f"Original Data: {data}")
            results = compare_algorithms(data)

            max_ = max(r['comparisons'] for r in results.values()) or 1
            max_width = 50
            for name, result in results.items():
                comp = result['comparisons']
                swap = result['swaps']
                print(f"Sorted Data: {result['sorted_data']}")
                comparison = "█" * int(comp / max_ * max_width)
                swapy = "▒" * int(swap / max_ * max_width)
                print(f"\n{name} Comparisons: {comparison} ({comp})")
                print(f"{name} Swaps: {swapy} ({swap})")


if __name__ == "__main__":
    main()
