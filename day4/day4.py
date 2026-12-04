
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
        a = ""
        for new in code[:n+1]:
            if(new == "?"):
                
                result = code[::n+1]
               # print(result)
                result = result.replace("?","")
                print(f"resuts: {result}")
                if(result == ""):
                    a+="r"
                    continue
                if(len(set(result))==1):
                    a+=result[0]
                    continue
                else:
                    continue
            else:
                a+=new
        print(f"newstring: {a}")


        guess = (a[:n+1] *int(len(a) / (n+1)) + a[:n+1])[:len(code)]
       # print(guess, n)
        if(guess == a):
            if(n+1 < l): l = n+1
    print(l)
