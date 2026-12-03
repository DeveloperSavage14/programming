with open("data.txt","r") as f:
    data = []
    for line in f:
        data.append(line.strip())

    count = 0
    maxlength = len(data[0])
    maxheight = len(data)
    for x in range(maxlength):
        for y in range(maxheight):
            if data[y][x] == "#":
                for q in range(maxheight):
                    for w in range(maxlength):
                        if data[q][w] == "#":
                            k = w-x
                            l = q-y
                            if k > 0 or (k == 0 and l > 0):
                                o = w - l
                                i = q + k
                                u = x - l
                                t = y + k
                                if 0 <= o < maxlength and 0 <= i < maxheight and 0 <= u < maxlength and 0 <= t < maxheight:
                                    if data[i][o] == "#" and data[t][u] == "#":
                                        count += 1
    print(count/2)
