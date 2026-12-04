
def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day4\\day4.csv")

print(input)



for code in input:
    l = len(code)
    print(code)
    for n in range(len(code)):
        guess = (code[:n+1] *int(len(code) / (n+1)) + code[:n+1])[:len(code)]
        print(guess, n)
        if(guess == code):
            if(n+1 < l): l = n+1
    print(l)
