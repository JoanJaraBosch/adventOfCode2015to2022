def puzzle1():
    total = 0
    with open("input/day2.txt", "r") as f:
        for package in f:
            l, w, h = sorted(int(d) for d in package.strip().split("x"))
            total = total + 2 * l*w + 2 * w*h + 2 * h*l + l*w

    print("The elves need: ", total, " square feet of wrapping paper.")


def puzzle2():
    total = 0
    with open("input/day2.txt", "r") as f:
        for package in f:
            l, w, h = sorted(int(d) for d in package.strip().split("x"))
            perimeter = 2 * (l + w)   # two smallest sides
            bow = l * w * h           # volume
            total += perimeter + bow

    print("The elves need: ", total, " feet of ribbon.")
