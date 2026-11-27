import numpy as np

def main():
    n = int(input().strip())

    if not (2 <= n <= 100):
        raise ValueError("n must be between 2 and 100.")

    elements = list(map(int, input().strip().split()))

    if len(elements) != n:
        raise ValueError(f"Expected {n} integers, got {len(elements)}.")

    arr = np.array(elements, dtype=int)

    maximum = np.max(arr)
    minimum = np.min(arr)
    mean_val = np.mean(arr)

    odd_indexed = arr[1::2]
    added_five = arr + 5

    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Elements at odd indices (1, 3, 5, ...): {odd_indexed}")
    print(f"Array after adding 5: {added_five}")


if __name__ == "__main__":
    main()