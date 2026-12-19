# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 2 | Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operation_count = 0     # global variable tracking total operations executed


def track():
    """Uses the global keyword to update the module-level counter."""
    global operation_count
    operation_count += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"


def scope_demo():
    x = "local x"                      # local variable shadows the global one
    print("  Inside function :", x)
    print("  Total operations so far (global):", operation_count)


# ---------- helpers ----------
def read_numbers(prompt):
    while True:
        try:
            return [float(v) for v in input(prompt).split(",")]
        except ValueError:
            print("  Enter comma-separated numbers, e.g. 4, -2, 7.5")


def part_a():
    print("a) Fibonacci  b) Factorial  c) Recursive list sum  d) Binary search")
    ch = input("Choice: ").strip().lower()
    track()
    if ch == "a":
        n = int(input("n: "))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
    elif ch == "b":
        print("Factorial:", factorial(int(input("n: "))))
    elif ch == "c":
        nums = read_numbers("Numbers (comma separated): ")
        print("Sum:", list_sum(nums))
    elif ch == "d":
        nums = sorted(int(v) for v in input("Integers (comma separated): ").split(","))
        target = int(input("Search for: "))
        idx = binary_search(nums, target, 0, len(nums) - 1)
        print("Sorted list:", nums)
        print(f"Found at index {idx}" if idx != -1 else "Not found")
    else:
        print("Invalid sub-option.")


def part_b():
    track()
    print(greet("Asha"))                                   # defaults
    print(greet("Ravi", "Welcome"))                        # positional override
    print(greet(punctuation="?", name="Meera"))            # keyword arguments
    scope_demo()


def part_c():
    track()
    data = read_numbers("List of numbers: ")
    cleaned = list(filter(lambda v: v >= 0, data))         # remove negatives
    evens = list(filter(lambda v: v % 2 == 0, cleaned))    # extract evens
    discounted = list(map(lambda v: round(v * 0.9, 2), cleaned))  # 10% discount
    squared = list(map(lambda v: v ** 2, cleaned))
    print("Cleaned (no negatives):", cleaned)
    print("Evens                 :", evens)
    print("10% discounted        :", discounted)
    print("Squared               :", squared)


def main():
    while True:
        print("\n===== Functional & Recursive Toolkit =====")
        print("1. Recursive functions")
        print("2. Default/keyword args & scope")
        print("3. Data transformation pipeline (filter/map/lambda)")
        print("0. Exit")
        c = input("Choose: ").strip()
        try:
            if c == "1":
                part_a()
            elif c == "2":
                part_b()
            elif c == "3":
                part_c()
            elif c == "0":
                print(f"Total operations executed: {operation_count}")
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid numeric input.")


if __name__ == "__main__":
    main()
