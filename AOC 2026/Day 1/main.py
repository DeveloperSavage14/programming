
with open("data.txt","r") as f:
    data = []
    value = []
    first = True
    for line in f:
        try:
           index = data.index(line)
           value[index] += 1
        except:
            data.append(line)
            value.append(1)

def search():
    high = -1
    for i in range(len(data)):
        if value[i] > high:
            high = value[i]
            ind = i
    x = int(data[ind].strip())
    data.pop(ind)
    value.pop(ind)
    return x
    
print(search() * search() * search())
