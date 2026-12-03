def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day3\\day3.csv")



a = 0
tree_distances = []
for i in range(len(input)):
    #print(input[i])

    for j in range(len(input[i])):
        
        if(input[i][j]=="#"):
            for y in range(len(input)-i):
                for x in range(len(input[i])-j):
                
                    print(f"({i}, {j}), ({j+x}, {i+y}), {input[i+y][j+x]}")
                    if(input[i+y][j+x] == "#"):
                        distance_x = x
                        distance_y = y
                        print(x,y)
                        if(distance_y>=0 and distance_x>=0):
                            if(input[i-distance_x][j-distance_y]=="#" and input[i-distance_x*2][j-distance_y*2]=="#"):
                                a+=1
                                print("SQUARE")


print(a)
