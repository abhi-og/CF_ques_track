#helloworld("print")
import math
q = int(input())
for i in range(q):
    s = str(input())
    t = str(input())
    
    a = len(s)  # str ki lenth nikal li
    b = len(t)
    
    L = (a*b) // math.gcd(a,b) # lcm nikal liya, 
    
    barabar_1 = L // a  # kitne se multiply kar ki barabar ho jaye
    barabar_2 = L // b
    
    s_rep = s * barabar_1   #multiply karke baraba kiya      
    t_rep = t * barabar_2
    
    if s_rep == t_rep: # agar dono str same hai to print
        print(s_rep)
    else:
        print("-1")
    
    