t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    c = [0, 0, 0]
    for x in a:
        c[x % 3] += 1

    target = n // 3
    moves = 0

    while c[0] != target or c[1] != target or c[2] != target:
        for i in range(3):
            if c[i] > target:
                extra = c[i] - target
                c[i] -= extra
                c[(i + 1) % 3] += extra
                moves += extra

    print(moves)
