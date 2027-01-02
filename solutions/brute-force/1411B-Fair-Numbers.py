import sys
 
def solve():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
 
    for i in range(1, t + 1):
        n = int(data[i])
        while True:
            x = n
            ok = True
            while x:
                d = x % 10
                if d and n % d:
                    ok = False
                    break
                x //= 10
            if ok:
                out.append(str(n))
                break
            n += 1
 
    sys.stdout.write("\n".join(out) + "\n")
 
solve()
