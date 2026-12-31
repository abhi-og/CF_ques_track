#helloworld("print") 

t = int(input())

for i in range(t):
    x,y = map(int,input().split())
    a,b = map(int,input().split())
    
    cost_1 = (x+y)*a # the ek ke karke, ek hold and ek -1 or +1
    cost_2 = min(x,y)*b + abs(x-y)*a #(tarika 2 me 1st we find out ki minmum 
                                     #kitni term hai jo ek sath -1 or +1 ho satke
                                     #hai, ab ek 0 ho gaya and ek non-zero toh ab
                                     #ekek wala tarika vo x-y kiya and a se 
                                     #multiply.)
    print(min(cost_1,cost_2))