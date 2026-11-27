def puzzle1():
    x = 0
    y = 0
    map = {(0, 0)}

    with open("input/day3.txt", "r") as f:
        for houses in f:
            for movement in houses:
                if movement == '^':
                    y = y + 1
                elif movement == '>':
                    x = x + 1
                elif movement == '<':
                    x = x - 1
                else:
                    y = y - 1

                map.add((x, y))

    print("Santa visited: ", len(map), " houses.")


def puzzle2():
    x = 0
    y = 0
    x2 = 0
    y2 = 0
    map = {(0, 0)}
    initial = 1
    with open("input/day3.txt", "r") as f:
        for houses in f:
            for movement in houses:
                if initial % 2 != 0:
                    if movement == '^':
                        y = y + 1
                    elif movement == '>':
                        x = x + 1
                    elif movement == '<':
                        x = x - 1
                    else:
                        y = y - 1

                    map.add((x, y))
                else:
                    if movement == '^':
                        y2 = y2 + 1
                    elif movement == '>':
                        x2 = x2 + 1
                    elif movement == '<':
                        x2 = x2 - 1
                    else:
                        y2 = y2 - 1

                    map.add((x2, y2))
                initial = initial + 1


    print("Santa visited and robo santa: ", len(map), " houses.")
