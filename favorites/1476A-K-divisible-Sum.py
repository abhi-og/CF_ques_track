#helloworld("print") 

t = int(input())

for i in range(t):
    n,k = map(int,input().split())
    
    c = (n + k - 1) // k
    s = c * k
    ans = (s + n - 1) // n
    
    print(ans)