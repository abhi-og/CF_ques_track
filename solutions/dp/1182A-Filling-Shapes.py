#helloworld("print") 

n = int(input())

if n % 2 != 0: # matlab even nahi hai or (n % 2 == 1)
    print("0") # odd ke case me ek tile bach jayega
else:
    print(2**(n//2)) 