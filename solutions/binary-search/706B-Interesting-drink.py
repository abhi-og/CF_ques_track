##TEST##
import sys

input = sys.stdin.read
data = input().split()

n = int(data[0])
prices = list(map(int, data[1 : n + 1]))
prices.sort()

q = int(data[n + 1])
out = []

for i in range(q):
    m = int(data[n + 2 + i])

    left = 0
    right = n

    while left < right:
        mid = (left + right) // 2
        if prices[mid] <= m:
            left = mid + 1
        else:
            right = mid

    out.append(str(left))

print("\n".join(out))
##TEST##