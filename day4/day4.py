
def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day4.csv")

new = input

input = [""]
for n in new:
    input[0]+=n

print(input)

def dothething(col):
    for s in col:
         if len(set(s.replace("?", ""))) > 1:
             return False
    return True

total= 0
for code in input:
    l = len(code)
    #print(code)

    for n in range(len(code)):
        size = n + 1
        c = [code[i:i+size] for i in range(0, len(code), size)]
        c[-1] += "?" * (size - len(c[-1]))
        #if(len(c) == 1):
        #    continue

        col = [""] * len(c[0])
        for i in c:

            for j in range(len(i)):
                col[j]+=i[j]
        if(dothething(col) and l >n+1):
            l = n+1
    total+=l


    #print(f"best:{l}")


print(total)
