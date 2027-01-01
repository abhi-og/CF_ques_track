#helloworld("print") 

q = int(input())
for i in range(q):
    a,b,n,S = map(int,input().split())
    
    if (a*n) + (b*1) >= S and S % n <= b:
        print("YES")
    else:
        print("NO")
    