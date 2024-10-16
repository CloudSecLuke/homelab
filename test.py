def some_function():
    i = 0
    x = 0
    y = 0

    while i < 3:
        x = x + 5
        i += 1

    return x, i, y
print(some_function())