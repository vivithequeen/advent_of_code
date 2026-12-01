def read_csv(file):
    with open(file,mode='r', encoding='utf-8') as file:
        master_array = []
        lines = file.readlines()
        for line in lines:
            l = line.strip()
            master_array.append(l)
    return master_array

input = read_csv("day1.csv")

print(input)
amount_each = {}
for n in input:
    amount_each[n] = 0
for n in input:
    amount_each[n] +=1

print(amount_each)
max_3 = []

for n in range(3):
    max_3.append(int(min(amount_each, key=amount_each.get)))

    amount_each.pop(min(amount_each, key=amount_each.get))
print(max_3)

product = max_3[0] * max_3[1] * max_3[2]

print(product)