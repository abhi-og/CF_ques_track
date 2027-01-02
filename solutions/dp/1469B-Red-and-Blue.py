#helloworld("print")

t = int(input())

for i in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    m = int(input())
    b = list(map(int,input().split()))
    
    curr = 0
    max_a = 0
    for x in a:
        curr = curr + x
        if curr > max_a:
            max_a = curr
    
    car = 0 
    max_b = 0
    for y in b:
        car = car + y
        if car > max_b:
            max_b = car
    
    print(max_a + max_b)