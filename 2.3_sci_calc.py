# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 2
# Question Number: 2.3

import math


class NegativeSqrtError(ValueError):
    pass


def calc(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        if b == 0:
            raise ZeroDivisionError("Division by zero.")
        return a / b
    if op == "pow":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Negative square root.")
        return math.sqrt(a)
    if op == "log":
        if a <= 0:
            raise NegativeSqrtError("Log needs positive number.")
        return math.log10(a)
    if op == "sin":
        return math.sin(math.radians(a))
    if op == "cos":
        return math.cos(math.radians(a))
    raise ValueError("Invalid operation.")


history = []

while True:
    op = input("Op (add/sub/mul/div/pow/sqrt/log/sin/cos/history/exit): ").strip().lower()
    if op == "exit":
        break
    if op == "history":
        print(history)
        continue

    status = "FAIL"
    try:
        a = float(input("First number: "))
        b = float(input("Second number: ")) if op in {"add", "sub", "mul", "div", "pow"} else None
        res = calc(op, a, b)
        if math.isinf(res) or math.isnan(res):
            raise OverflowError("Result overflow.")
    except (ValueError, ZeroDivisionError, OverflowError) as e:
        print("Error:", e)
    else:
        status = "OK"
        history.append((op, a, b, res))
        print("Result:", res)
    finally:
        print("Audit:", op, "->", status)
