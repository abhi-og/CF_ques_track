#helloworld("print")

t = int(input())

for i in range(t):
    n = int(input())
    red = list(map(int,input().split()))
    m = int(input())
    blue = list(map(int,input().split()))
    
    curr = 0
    max_red = 0
    for x in red:
        curr = curr + x
        if curr > max_red:
            max_red = curr
    
    car = 0 
    max_blue = 0
    for y in blue:
        car = car + y
        if car > max_blue:
            max_blue = car
    
    print(max_red + max_blue)
