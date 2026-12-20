# Name: Aman kumar
# Roll Number: 11751    
# Unit: 2
# Question Number: 2.3

import math
import operator


class NegativeSqrtError(Exception):
    pass


def square_root(x):
    if x < 0:
        raise NegativeSqrtError("Square root requires a non-negative number.")
    return math.sqrt(x)


binary = {"+": operator.add, "-": operator.sub, "*": operator.mul,
          "/": operator.truediv, "^": math.pow}
unary = {"sqrt": square_root, "log": math.log, "sin": math.sin,
         "cos": math.cos, "tan": math.tan}
history = []

while True:
    op = input("+ - * / ^ sqrt log sin cos tan (radians), history or exit: ").strip()
    if op == "exit":
        break
    if op == "history":
        print(*history, sep="\n")
        continue
    status = "Failed"
    try:
        if op not in binary and op not in unary:
            raise ValueError("Unknown operator")
        args = [float(input("First number: "))]
        if op in binary:
            args.append(float(input("Second number: ")))
            result = binary[op](*args)
        else:
            result = unary[op](*args)
        if not all(map(math.isfinite, args + [result])):
            raise OverflowError("Non-finite value")
    except (NegativeSqrtError, ValueError, ZeroDivisionError, OverflowError) as error:
        print("Error:", error)
    else:
        history.append(f"{op} {args} = {result}")
        print("Result:", result)
        status = "Success"
    finally:
        print("Audit:", status, "| Valid calculations:", len(history))
