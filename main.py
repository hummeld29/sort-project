import random
def generate_data(size):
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




def main():
    input_choice = input("Enter '1' for random list or '2' for custom list: ")
    pass