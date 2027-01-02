#helloworld("print") 
 
n,m,a = map(int,input().split())
 
kitne_tile_n = (n+(a-1)) // a
kitne_tile_m = (m+(a-1)) // a
 
total_tile = (kitne_tile_n * kitne_tile_m)
print(total_tile)
