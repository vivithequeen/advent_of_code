from codeop import CommandCompiler
from profile import run
import re
import sys

sys.setrecursionlimit(10**6)
def parse_command(command, currentdisplay):
    numbers = re.findall(r"\d+", command)
    command = re.compile(rf"{command}")

    print(currentdisplay, numbers)
    if  command.search(r"\*"):
        print("muti")
        if(currentdisplay*int(numbers[0])>9999):
            return currentdisplay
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
        if(len(str(currentdisplay))==4):
            return currentdisplay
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

def run_all_commands(c):
    if(c in found_numbers or c > 9999):
        return
    found_numbers.append(c)
    presses = commands


    for press in presses:
        run_all_commands(parse_command(press, c))




run_all_commands(0)
print(found_numbers)

sum = 0
for i in found_numbers:
    sum+=i

print(sum)
