def puzzle1():
    f = open("input/day1.txt", "r").read()
    print("We are on the floor: ", f.count('(') - f.count(')'))


def puzzle2():
    f = open("input/day1.txt", "r").read()
    cont = 1
    inici = 0
    for letter in f:
        if letter == '(':
            inici = inici + 1
        else:
            inici = inici -1
        if inici == -1:
            break
        else:
            cont = cont + 1
    print("We are on position: ", cont)