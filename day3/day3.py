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
    print(input[i])

    for j in range(len(input[i])):
        
        if(input[i][j]=="#"):
            
            for k in range(len(input[i])-j):
                
                if(input[i][k+j] == "#"):
                    distance = k
                    print(j,k+j)
                    
                    if(distance>0 and i+distance<len(input)):
                        print(input[i+distance][j+k])
                        if(input[i+distance][j]=="#" and input[i+distance][j+k]=="#"):
                            a+=1
                            print("SQUARE")


print(a)
