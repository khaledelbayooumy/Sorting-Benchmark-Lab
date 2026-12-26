import random
import sys
import time
import matplotlib.pyplot as plt

sys.setrecursionlimit(200000)


def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def generate_data(n, data_type):
    if data_type == "sorted":
        return list(range(n))
    elif data_type == "reversed":
        return list(range(n, 0, -1))
    else:  # random
        return [random.randint(0, n * 10) for _ in range(n)]


def measure_time(func, data):
    start = time.perf_counter()
    func(data)
    end = time.perf_counter()
    return (end - start) * 1000  # milliseconds


def run_benchmark():
    sizes = [100, 500, 1000, 5000, 10000]
    data_types = ["sorted", "reversed", "random"]
    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Python sorted()": sorted,
    }

    results = {dt: {name: [] for name in algorithms} for dt in data_types}

    for dt in data_types:
        print(f"\n=== Testing {dt.upper()} data ===")
        for n in sizes:
            data = generate_data(n, dt)
            print(f"n = {n}:")
            for name, func in algorithms.items():
                if name == "Insertion Sort" and n > 5000 and dt != "sorted":
                    results[dt][name].append(None)
                    print(f"  {name}: skipped")
                    continue
                t = measure_time(func, data)
                results[dt][name].append(t)
                print(f"  {name}: {t:.3f} ms")

    plot_results(sizes, data_types, results)


def plot_results(sizes, data_types, results):
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    for ax, dt in zip(axes, data_types):
        for name, times in results[dt].items():
            valid_sizes = [s for s, t in zip(sizes, times) if t is not None]
            valid_times = [t for t in times if t is not None]
            ax.plot(valid_sizes, valid_times, marker="o", label=name)
        ax.set_title(f"{dt.capitalize()} Data")
        ax.set_xlabel("Input Size (n)")
        ax.set_ylabel("Time (ms)")
        ax.legend()
        ax.grid(True)

    plt.tight_layout()
    plt.savefig("benchmark_results.png")
    print("\nSaved plot to benchmark_results.png")


if __name__ == "__main__":
    run_benchmark()
