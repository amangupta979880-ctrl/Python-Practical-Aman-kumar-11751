# Name: Aman kumar
# Roll Number: 11751
# Unit: 2
# Question Number: 2.2

operations = 0


def fibonacci(n, a=0, b=1):
    return [] if n == 0 else [a] + fibonacci(n-1, b, a+b)


def factorial(n):
    return 1 if n == 0 else n * factorial(n-1)


def list_sum(values):
    return 0 if not values else values[0] + list_sum(values[1:])


def search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if values[mid] < target:
        return search(values, target, mid+1, high)
    return search(values, target, low, mid-1)


def transform(values, discount=0.1):
    clean = list(filter(lambda x: x >= 0, values))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    print("Non-negative:", clean, "Even:", evens)
    print("Discounted:", list(map(lambda x: round(x*(1-discount), 2), evens)))
    print("Squares:", list(map(lambda x: x*x, evens)))


def run(choice):
    global operations
    if choice in ("1", "2"):
        n = int(input("Enter n (0-500): "))
        if not 0 <= n <= 500:
            raise ValueError("Outside range")
        print(fibonacci(n) if choice == "1" else factorial(n))
    elif choice in ("3", "4", "5"):
        values = list(map(int, input("Space-separated integers: ").split()))
        if choice == "3":
            print("Sum:", list_sum(values))
        elif choice == "4":
            values.sort()
            print("Sorted:", values)
            print("Index (-1 if absent):", search(values, int(input("Target: ")), 0, len(values)-1))
        else:
            transform(values, discount=0.15)
    else:
        raise ValueError("Unknown option")
    operations += 1


while True:
    choice = input("1 Fibonacci  2 Factorial  3 Sum  4 Search  5 Transform  0 Exit: ")
    if choice == "0":
        break
    try:
        run(choice)
    except (ValueError, RecursionError, OverflowError) as error:
        print(error)
    print("Completed operations:", operations)
