#helloworld("print") 

q = int(input())
for i in range(q):
    a,b,n,S = map(int,input().split())
    
    if (a*n) + (b*1) >= S and S % n <= b: #(jitna dena hai usse jada/equal hone chahiye hamare pass and then
        print("YES")                      # let n = note and 1,1 ke coin, soo we do s%n bade note dedeiye and then kitne coin dene hai.)
    else:
        print("NO")
    
