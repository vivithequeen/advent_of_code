from codeop import CommandCompiler
import re

def parse_command(command, currentdisplay):
    numbers = re.findall(r"\d+", command)
    command = re.compile(rf"{command}")

    print(numbers)
    if  command.search(r"\*"):
        print("muti")
        currentdisplay*=int(numbers[0])
    elif  command.search(r"/"):
        print("divide")
        currentdisplay/=int(numbers[0])
        currentdisplay=int(currentdisplay)
    elif  command.search(r"->"):
        print("replace")
        currentdisplay = str(currentdisplay).replace(numbers[0],numbers[1])

    elif  command.search(r"oct"):
        print("oct")
        currentdisplay = format(currentdisplay, 'o')
    elif  command.search(r"bksp"):
        print("bksp")
        currentdisplay = int(currentdisplay/10)
    else:
        print("append")
        currentdisplay=str(currentdisplay)
        currentdisplay+=numbers[0]
        currentdisplay=int(currentdisplay)
    return int(currentdisplay)


def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day5.csv")[0]

commands = input.split(" ")



print(commands)
print(parse_command("[bksp]", 173))

found_numbers = []
operations = 0


presses = []
for a in commands:
    for b in commands:
        for c in commands:
            presses.append([a,b,c])

for press in presses:
    c = 0
    for i in press:
        c = parse_command(i, c)
    if(c not in found_numbers):
        found_numbers.append(c)

print(found_numbers)

sum = 0
for i in found_numbers:
    sum+=i

print(sum)
