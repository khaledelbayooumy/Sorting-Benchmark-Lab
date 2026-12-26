# Sorting Benchmark Lab

A Python mini-project comparing the performance of classic sorting algorithms against Python's built-in `sorted()` (Timsort) across **sorted**, **reversed**, and **random** datasets.

## Algorithms Compared
- **Insertion Sort**
- **Merge Sort**
- **Quick Sort**
- **Python `sorted()`** (Timsort)

## Time & Space Complexity
| Algorithm | Best Case | Average Case | Worst Case | Space Complexity |
| :--- | :--- | :--- | :--- | :--- |
| Insertion Sort | O(n) | O(n^2) | O(n^2) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick Sort | O(n log n) | O(n log n) | O(n^2) | O(log n) |
| Python `sorted()` | O(n) | O(n log n) | O(n log n) | O(n) |

## Project Structure
- `benchmark.py` — Implementations, timing using `time.perf_counter()`, and chart generation using `matplotlib`.
- `test_sorting.py` — Unit tests validating all sorting implementations.
- `requirements.txt` — Python dependencies.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run unit tests:
   ```bash
   python -m unittest test_sorting.py
   ```
3. Run the benchmark:
   ```bash
   python benchmark.py
   ```
   This prints the timing results (in ms) and saves a comparison plot to `benchmark_results.png`.
