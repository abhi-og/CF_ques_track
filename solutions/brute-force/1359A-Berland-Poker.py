t = int(input())

for _ in range(t):
    n, m, k = map(int, input().split())

    c = n // k
    x = min(m, c)
    rem = m - x
    y = (rem + (k - 1) - 1) // (k - 1)

    print(x - y)
