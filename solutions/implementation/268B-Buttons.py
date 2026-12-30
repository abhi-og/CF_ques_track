#helloworld("print")

n = int(input())

total = n

for i in range(1,n):
    total = total + i*(n-i)
print(total)