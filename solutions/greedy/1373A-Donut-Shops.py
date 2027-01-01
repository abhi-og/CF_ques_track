#helloworld("print")

t = int(input())
for i in range(t):
    a,b,c = map(int,input().split())
    
    if a < c:
        x = 1
    else:
        x = -1
    
    if c < a*b:
        y = b
    else:
        y = -1
        
    print(x,y)