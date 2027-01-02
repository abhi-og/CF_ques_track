#helloworld("print")
import math
t = int(input())
for i in range(t):
    a,b = map(int,input().split())
    
    if a == b:
        print("0")
        continue
    
    if a > b: 
        a,b = b,a 
        
    if b % a != 0:
        print("-1")
        continue 
    
    r = b // a
    
    count = 0
    while r % 2 == 0:
        r = r // 2     # 2 ki kitni power tak, 
        count = count + 1
    
    if r != 1:
        print("-1")
    else:
         print((count + 2)//3)