#helloworld("print")

n,m = map(int,input().split())

move = (n+1) // 2

while move % m != 0:
    move = move + 1
    
if move <= n:
    print(move)
else:
    print("-1")