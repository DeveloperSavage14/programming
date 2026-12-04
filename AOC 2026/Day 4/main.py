from enum import Enum
import math

class Waypoint(Enum):
    r = 1
    o = 2
    y = 3
    g = 4
    b = 5
    v = 6

def Patterns(p):
    length = len(p)
    for i in range(1, length + 1):
        repeats = math.ceil(length / i)
        if (p[:i] * repeats)[:length] == p:
            return i

def Switch(c,m,n):
    word =[]
    for i in c:
        word.append(i)
    word[m] = n
    string = ""
    for i in word:
        string = string + str(i)
    return string


with open("data.txt","r") as f:
    counts = 0
    output = 0
    data = []
    lines = []
    index = []
    for line in f:
        count = 0
        norm = 0
        line = line.strip()
        lines.append(line)
        indexs = []
        for i in range(len(line)):
            if line[i] == "?":
                count += 1
                indexs.append(i)
            else:
                norm += 1
        if norm > 1:
            if count == 0:
                output += Patterns(line)
            if count == 1:
                points = []
                for x in range(1,7):
                    s = Switch(line,indexs[0],Waypoint(x).name)
                    points.append(Patterns(s))
                output += min(points)
            data.append(count)
        else:
            data.append(-1)
            output += 1
        index.append(indexs)
    for i in range(len(lines)):
        match data[i]:
            case 2:
                points = []
                for x in range(1,7):
                    for y in range(1,7):
                        base = lines[i]
                        s = Switch(base,index[i][0],Waypoint(x).name)
                        s1 = Switch(s,index[i][1],Waypoint(y).name)
                        points.append(Patterns(s1))
                output += min(points)
            case 3:
                points = []
                for x in range(1,7):
                    for y in range(1,7):
                        for a in range(1,7):
                            base = lines[i]
                            s = Switch(base,index[i][0],Waypoint(x).name)
                            s1 = Switch(s,index[i][1],Waypoint(y).name)
                            s2 = Switch(s1,index[i][2],Waypoint(a).name)
                            points.append(Patterns(s2))
                output += min(points)
            case 4:
                points = []
                for x in range(1,7):
                    for y in range(1,7):
                        for a in range(1,7):
                            for b in range(1,7):
                                base = lines[i]
                                s = Switch(base,index[i][0],Waypoint(x).name)
                                s1 = Switch(s,index[i][1],Waypoint(y).name)
                                s2 = Switch(s1,index[i][2],Waypoint(a).name)
                                s3 = Switch(s2,index[i][3],Waypoint(b).name)
                                points.append(Patterns(s3))
                output += min(points)
            case 5:
                points = []
                for x in range(1,7):
                    for y in range(1,7):
                        for c in range(1,7):
                            for a in range(1,7):
                                for b in range(1,7):
                                    base = lines[i]
                                    s = Switch(base,index[i][0],Waypoint(x).name)
                                    s1 = Switch(s,index[i][1],Waypoint(y).name)
                                    s2 = Switch(s1,index[i][2],Waypoint(a).name)
                                    s3 = Switch(s2,index[i][3],Waypoint(b).name)
                                    s4 = Switch(s3,index[i][4],Waypoint(c).name)
                                    points.append(Patterns(s4))
                output += min(points)
            case 6:
                points = []
                for x in range(1,7):
                    for y in range(1,7):
                        for c in range(1,7):
                            for a in range(1,7):
                                for b in range(1,7):
                                    for d in range(1,7):
                                        base = lines[i]
                                        s = Switch(base,index[i][0],Waypoint(x).name)
                                        s1 = Switch(s,index[i][1],Waypoint(y).name)
                                        s2 = Switch(s1,index[i][2],Waypoint(a).name)
                                        s3 = Switch(s2,index[i][3],Waypoint(b).name)
                                        s4 = Switch(s3,index[i][4],Waypoint(c).name)
                                        s5 = Switch(s4,index[i][5],Waypoint(d).name)
                                        points.append(Patterns(s5))
                output += min(points)
print(output)
                    
            
