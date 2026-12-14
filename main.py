import random

data = random.sample(range(1, 100), 25)
#print("Random list:", data)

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
    