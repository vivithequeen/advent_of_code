from turtle import distance


def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day3.csv")



a = 0
tree_distances = []
for i in range(len(input)):
    #print(input[i])

    for j in range(len(input[i])):

        if(input[i][j]=="#"):
            for y in range(len(input)-i):
                for x in range(len(input[i])-j):

                    print(f"({j}, {i}), ({j+x}, {i+y}), {input[i+y][j+x]}")
                    if(not(x==0 and y == 0) and input[i+y][j+x] == "#"):
                        distance_x = x
                        distance_y = y
                        if(j-distance_y < 0 or  # x1
                            j-distance_y > len(input[0])-1 or
                            i+distance_x < 0 or
                            i+distance_x > len(input)-1 or# y2
                            i+distance_x+distance_y > len(input[0])-1 or  #x2
                            j-distance_y+distance_x > len(input)-1 or
                            distance_x ==0) : continue
                        if(input[i+distance_x][j-distance_y] +input[i+distance_x+distance_y][j-distance_y+distance_x] == "##"):
                            print("SQUARE")
                            a+=1


print(a)
