with open("data.txt","r") as f:
    data = []
    for line in f:
        count = 0
        data.append(line.strip())
    maxlength = len(data[0])
    maxheight = len(data)
    for x in range(maxlength):
        for y in range(maxheight):
            if data[y][x] == "#":
                if maxheight - y > maxlength - x:
                    for p in range(1,maxlength-x):
                        if data[y][x+p] == "#" and data[y+p][x] == "#" and data[y+p][x+p] == "#":
                             count += 1
                else:
                    for p in range(1,maxheight-y):
                        if data[y+p][x] == "#" and data[y][x+p] == "#" and data[y+p][x+p] == "#":
                             count += 1
    print(count)
