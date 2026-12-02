
def get_walkies(input):
        
    pat = "roygbv"

    path = "oygbv"
    pos = 1

    for n in input:
        if(len(path) < len(pat)):
            path=path+pat

        count = 1
        for c in range(6):
            if(path[c] == n):
                count = c
                break

        pos+=count+1

        path=path[count+1:]  
    return pos-1




def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day2\\day2.csv")[0]



counts = {
    "r" : 0,
    "o" : 0,
    "y" : 0,
    "g" : 0,
    "b" : 0,
    "v" : 0,
}

for n in input:
    counts[n]+=1

new_input = ""
for n in "rvbgyo": #roygbv backwards besdies r
    new_input += (n * counts[n])

print(new_input)
print(get_walkies(new_input))
