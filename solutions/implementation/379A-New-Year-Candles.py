#helloworld("print") 

a,b = map(int,input().split())

hours = a
burnt = a

while burnt >= b:            #make a new candle
    new_candle = burnt // b  #total candle // kinti candle me se new banegi
    hours = hours + new_candle
    burnt = new_candle + (burnt % b)
print(hours)