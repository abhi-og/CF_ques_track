t = int(input())

for _ in range(t):
    n, m = map(int, input().split())

    total_sum = 0
    neg_count = 0
    min_abs = float('inf')

    for _ in range(n):
        row = list(map(int, input().split()))
        for x in row:
            total_sum += abs(x)
            if x < 0:
                neg_count += 1
            if abs(x) < min_abs:
                min_abs = abs(x)

    if neg_count % 2 == 0:
        print(total_sum)
    else:
        print(total_sum - 2 * min_abs)