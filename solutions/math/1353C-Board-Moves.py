#helloworld("print") 

t = int(input())

for _ in range(t):
    n = int(input())
    k = n // 2
    
    total = 0
    for i in range(1,k+1):
        total = total + 8*i*i
    print(total)