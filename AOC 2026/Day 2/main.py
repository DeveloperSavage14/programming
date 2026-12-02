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
    start = Waypoint.r.value
    count = 0
    for char in f:
        nexts = Waypoint[char].value
        if nexts > start:
            count += nexts-start
        else:
            count += 6 - start + nexts
        start = nexts
    print(count)
    
    
