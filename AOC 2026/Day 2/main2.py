from enum import Enum

class Waypoint(Enum):
    r = 1
    o = 2
    y = 3
    g = 4
    b = 5
    v = 6

with open("data.txt","r") as f:
    f = f.read().strip()
    temp = [1]
    data = []
    for char in f:
        data.append(char)
    running = True
    tick = -1
    current = Waypoint.r.value
    while running == True:
        for i in range(len(data)):
            if Waypoint[data[i]].value == current:
                temp.append(current)
        tick += 1
        current = 6 - tick
        if current == 1:
            running = False
                
    
    start = temp[0]
    count = 0
    for i in range(1,len(temp)):
        nexts = temp[i]
        if nexts > start:
            count += nexts-start
        else:
            count += 6 - start + nexts
        start = nexts
    print(count)
    
    
