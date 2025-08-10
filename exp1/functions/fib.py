def fibonacci(n):
    if n < 0:
        return None
    elif n == 0:
        return [0]
    elif n == 1:
        return [0, 1]
    else:
        fiblist = [0, 1]
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
            fiblist.append(b)
        return fiblist
