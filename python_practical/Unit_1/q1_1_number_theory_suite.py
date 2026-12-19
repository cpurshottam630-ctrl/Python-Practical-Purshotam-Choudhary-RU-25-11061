# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 1 | Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def get_positive_int(prompt):
    """Keep asking until the user enters a valid positive integer (explicit type casting)."""
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value <= 0:
            print("  Please enter a number greater than 0.")
            continue
        return value


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def option_prime():
    n = get_positive_int("Enter a number: ")
    factors = prime_factors(n)
    print(f"Prime factors of {n}: {factors if n > 1 else 'none'}")
    print(f"{n} is {'a prime' if n > 1 and len(factors) == 1 else 'not a prime'} number.")


def option_armstrong_palindrome():
    n = get_positive_int("Enter a number: ")
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    print(f"{n} is {'an Armstrong' if total == n else 'not an Armstrong'} number.")
    print(f"{n} is {'a Palindrome' if digits == digits[::-1] else 'not a Palindrome'}.")


def option_gcd_lcm():
    a = get_positive_int("Enter first number: ")
    b = get_positive_int("Enter second number: ")
    x, y = a, b
    while y != 0:          # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")


def option_pyramid():
    rows = get_positive_int("Number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("Invalid choice, try again.")
            continue                      # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break                         # exit the loop
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        else:
            pass                          # placeholder for a future feature


if __name__ == "__main__":
    main()
