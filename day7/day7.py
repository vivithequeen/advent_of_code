import re

def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day7.csv")

print(input)

commands = []


for n in input:
    c = [0] * 5
    if(re.search(r"at", n)):

        split = n.split()
        c[0] = split[0]
        c[1] = split[2]


        a = str(split[3]).split(",")

        c[2] = a[0]
        c[3] = a[1]


    if(re.search(r"from", n)):

        split = n.split()
        c[0] = split[0]

        c[1] = split[3]
        c[2] = split[4]

        a = str(split[2]).split(",")

        c[3] = a[0]
        c[4] = a[1]

    if(re.search(r"between", n)):
        print(n[0])

        split = n.split()
        c[0] = split[0]
        c[1] = split[2]
        c[2] = split[3]
        c[3] = split[5]
    commands.append(c)


print(commands)

queue = commands

dict = {

}
depth = 0
for n in queue:
    if(depth == 99999):
        print("ran out of depth")
        break
    if(n[1] == "at"):
        dict[n[0]] = (int(n[2]), int(n[3]))
    if(n[1] == "from"):
        if(n[2] not in dict):
            queue.append(n)
            depth+=1
            continue
        dict[n[0]] = (int(n[3]) + dict[n[2]][0], int(n[4])+dict[n[2]][1])
    if(n[1] == "between"):
        if(n[2] not in dict or n[3] not in dict):
            queue.append(n)
            depth+=1
            continue
        dict[n[0]] = (int((dict[n[2]][0] + dict[n[3]][0])/2), int((dict[n[2]][1] + dict[n[3]][1])/2))


print(dict)

print(dict["X"])
