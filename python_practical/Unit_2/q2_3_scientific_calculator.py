# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 2 | Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


to_radians = lambda deg: math.radians(deg)      # global lambda

history = []                                     # list of valid calculations
memory = {"last_result": None}                   # memory dictionary
status = {"ok": 0, "failed": 0}


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b                             # may raise ZeroDivisionError
    if op == "pow":
        return math.pow(a, b)                    # may raise OverflowError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":
        return math.log(a)                       # ValueError for a <= 0
    if op == "sin":
        return math.sin(to_radians(a))
    if op == "cos":
        return math.cos(to_radians(a))
    if op == "tan":
        return math.tan(to_radians(a))
    raise ValueError(f"Unknown operation '{op}'")


BINARY = {"add", "sub", "mul", "div", "pow"}
UNARY = {"sqrt", "log", "sin", "cos", "tan"}


def run(op):
    try:
        a = float(input("Enter number: "))
        b = float(input("Enter second number: ")) if op in BINARY else None
        result = calculate(op, a, b)
    except ZeroDivisionError:
        print("  Error: division by zero.")
        status["failed"] += 1
    except NegativeSqrtError as e:
        print(f"  Error: {e}")
        status["failed"] += 1
    except OverflowError:
        print("  Error: result too large.")
        status["failed"] += 1
    except ValueError as e:
        print(f"  Error: invalid input/domain ({e}).")
        status["failed"] += 1
    else:
        entry = f"{op}({a}{', ' + str(b) if b is not None else ''}) = {result}"
        history.append(entry)
        memory["last_result"] = result
        status["ok"] += 1
        print("  Result:", result)
    finally:
        print(f"  [Audit] successful={status['ok']} failed={status['failed']}")


def main():
    ops = sorted(BINARY | UNARY)
    while True:
        print("\nOperations:", ", ".join(ops))
        print("Special: history, memory, exit")
        op = input("Enter operation: ").strip().lower()
        if op == "exit":
            break
        elif op == "history":
            print("\n".join(history) if history else "No calculations yet.")
        elif op == "memory":
            print("Last result:", memory["last_result"])
        elif op in BINARY or op in UNARY:
            run(op)
        else:
            print("Unknown operation.")
    print(f"Final audit -> OK: {status['ok']}, Failed: {status['failed']}")


if __name__ == "__main__":
    main()
